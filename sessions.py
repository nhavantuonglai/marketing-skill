import argparse
import difflib
import hashlib
import json
import os
import re
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
H = ROOT/'history'
T = ROOT/'tracking'
TZ = timezone(timedelta(hours=7))
STAMP = r'\d{8}-\d{6}'
ARTICLE = r'[\w][\w.-]*\.mdx?'


def need(ok, message):
    if not ok:
        raise ValueError(message)


def sha(b):
    return hashlib.sha256(b).hexdigest()


def now():
    return datetime.now(TZ)


def version():
    registry = (ROOT/'skil/brand/brand-registry.md').read_text('utf8')
    versions = re.findall(r'seo-article-rules-v(\d+\.\d+(?:\.\d+)?)\.md', registry)
    need(len(versions)==1, 'Registry phải trỏ tới đúng một bản được duyệt')
    v = versions[0]
    name = f'seo-article-rules-v{v}.md'
    ref = ROOT/'skil/seo/skills/nhavan-editorial-voice/references'/name
    need(ref.is_file() and name in (ROOT/'skil/seo/SKILL.md').read_text('utf8'), 'Lệch phiên bản điều phối')
    return v


def load(p):
    return json.loads(p.read_text('utf8'))


def write(p, data, new=False):
    text = json.dumps(data, ensure_ascii=False, indent=2)
    p.parent.mkdir(parents=True, exist_ok=True)
    if new:
        with p.open('x', encoding='utf8', newline='\n') as stream:
            stream.write(text)
    else:
        tmp = p.with_suffix('.json.tmp')
        with tmp.open('x', encoding='utf8', newline='\n') as stream:
            stream.write(text)
        tmp.replace(p)


def delta(old, new):
    a, b = (s.decode('utf8').splitlines(True) for s in (old, new))
    return [[i+1,j-i,b[k:l]] for op,i,j,k,l in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes() if op!='equal']


def restore_bytes(old, changes):
    lines = old.decode('utf8').splitlines(True)
    for first, count, added in reversed(changes):
        lines[first-1:first-1+count] = added
    return ''.join(lines).encode('utf8')


def documents(rows):
    names = {n for e in rows for n in e['files'] if re.fullmatch('history/'+STAMP+r'\.json',n)}
    for name in sorted(names):
        p = ROOT/name
        data = load(p)
        need(p.stem==data['session_id'], name)
        yield data


def index(rows):
    articles = {}
    legacy={slug+'.md':e['summary'] for e in rows if e.get('id')=='seo-batch-001' for slug in e['items']}
    for doc in documents(rows):
        for name, item in doc['articles'].items():
            key = doc['session_id']
            need(re.fullmatch(ARTICLE,name), name)
            if item['state']=='unchanged':
                continue
            entry = articles.setdefault(name, {'texts':[], 'ids':[], 'verified':set(),'observed':set()})
            if doc['kind']=='recovered' and item['summary'].startswith('Sửa '):
                entry['verified'].update(item['summary'][4:].split(', '))
            elif doc['kind']=='recovered' and item['summary'].startswith('Đối chiếu '):
                entry['observed'].update(item['observation']['difference'].split(', '))
            elif item['summary'] not in entry['texts']:
                entry['texts'].append(item['summary'])
            entry['ids'].append(key)
            entry.update(state=item['state'], step=item.get('next',doc['next']))
    lines = []
    for name, item in sorted(articles.items()):
        parts=[]
        if item['verified']:
            parts.append('Sửa '+', '.join(sorted(item['verified'])))
        observed=item['observed']-item['verified']
        if observed:
            parts.append('Khác giữa các mốc: '+', '.join(sorted(observed)))
        if name in legacy:
            parts.append('Hồ sơ riêng seo-batch-001: '+legacy[name])
        text = '; '.join(parts+item['texts']).replace(' | ',' / ')
        step=item['step'].replace(' | ',' / ')
        lines.append(f"{name} – {text} | {item['state']} | {step} | {','.join(item['ids'])}")
    return '\n'.join(' '.join(s.split()) for s in lines)


def check(rows):
    version()
    expected = set()
    edits = {}
    for doc in documents(rows):
        sid = doc['session_id']
        for name, item in doc['articles'].items():
            if doc['kind']=='qa':
                need(item.get('blind') and item.get('decision'), sid+name)
                need(item['state']==item['decision']['state'], sid+name)
                if item['state']=='qa-passed':
                    need(edits.get((item['edit'],name))==item['blind']['sha256'], 'QA sai phiên '+name)
                continue
            edits[sid,name]=item.get('after')
            p = T/sid/name
            expected.add(p)
            need(p.is_file() and not p.is_symlink() and p.resolve().is_relative_to(T), str(p))
            raw = p.read_bytes()
            need(sha(raw)==item['before'], 'Sai bản gốc '+str(p))
            if item.get('delta') is not None:
                need(sha(restore_bytes(raw,item['delta']))==item['after'], 'Lệch diff '+str(p))
    extra = set(T.glob('*/*.md*'))-expected
    need(not extra, 'Bản sao chưa có phiên: '+str(list(extra)[:3]))


def source(van, name):
    need(re.fullmatch(ARTICLE,name) and van.name=='van', 'Cần tệp Markdown trực tiếp trong van')
    p = van/name
    need(not p.is_symlink() and p.is_file(), name)
    return p.read_bytes()


def actor():
    token = os.getenv('OPENCODE_SESSION_ID')
    return sha(token.encode()) if token else None


def publish(doc, new=False):
    sid = doc['session_id']
    p = H/(sid+'.json')
    old=None if new else p.read_bytes()
    write(p,doc,new)
    state = 'active' if not doc.get('closed') else 'review'
    if doc['kind']=='qa' and all(i['state']=='qa-passed' for i in doc['articles'].values()):
        state='done'
    if doc['kind']=='edit' and all(i['state']=='unchanged' for i in doc['articles'].values()):
        state='done'
    try:
        subprocess.run([sys.executable,str(ROOT/'marketing.py'),'record','--kind','report',
                        '--id','van-'+doc.get('target',sid),'--state',state,'--summary',doc['task'],
                        '--next',doc['next'],'--file','history/'+p.name],check=True)
    except subprocess.CalledProcessError:
        if old is not None and sha(p.read_bytes()) not in (ROOT/'events.jsonl').read_text('utf8'):
            p.write_bytes(old)
        raise ValueError('Lỗi ghi phiên. Kiểm tra marketing.py changes trước khi tiếp tục.')
    print(sid)


def selected(name):
    need(re.fullmatch(ARTICLE,name),name)
    for line in (H/'history.txt').read_text('utf8').splitlines():
        if line.startswith(name+' – '):
            return line.rsplit(' | ',1)[1].split(',')
    return []


def latest(name, ids):
    for sid in reversed(ids):
        need(re.fullmatch(STAMP,sid),sid)
        d = load(H/(sid+'.json'))
        if d['kind']!='qa':
            return d,d['articles'][name]
    raise ValueError('Thiếu phiên biên tập '+name)


def main(argv):
    parser = argparse.ArgumentParser()
    commands=parser.add_subparsers(dest='cmd',required=True)
    for cmd in ('start','finish','checkpoint','first','review','decide','resume','trim-eof','align'):
        p=commands.add_parser(cmd)
        if cmd!='resume':
            p.add_argument('--van',type=Path,required=True)
        if cmd in ('first','finish','checkpoint','decide'):
            p.add_argument('--input',type=Path,required=True)
        if cmd in ('finish','checkpoint','review','decide','trim-eof','align'):
            p.add_argument('sid')
        if cmd=='trim-eof':
            p.add_argument('names',nargs='+')
        if cmd=='align':
            p.add_argument('--comparison',required=True)
        if cmd=='start':
            p.add_argument('--task',required=True)
            p.add_argument('names',nargs='+')
        if cmd=='resume':
            p.add_argument('name',nargs='?')
    a=parser.parse_args(argv)
    if a.cmd=='resume':
        print('v'+version())
        lines=(H/'history.txt').read_text('utf8').splitlines()
        if a.name:
            print(next((l for l in lines if l.startswith(a.name+' – ')),'Chưa ghi bài'))
            ids=selected(a.name)
            if ids:
                latest_doc=load(H/(ids[-1]+'.json'))
                current=latest_doc['articles'][a.name]
                print(json.dumps({k:v for k,v in current.items() if k not in ('delta','reported_lines')},ensure_ascii=False))
        else:
            from collections import Counter
            print(Counter(l.rsplit(' | ',3)[1] for l in lines))
            print('\n'.join(sorted(lines,key=lambda s:s[-15:],reverse=True)[:5]))
        return
    van=a.van.resolve()
    if hasattr(a,'sid'):
        need(re.fullmatch(STAMP,a.sid), 'Sai mã phiên')
    if hasattr(a,'input'):
        notes=load(a.input)
        need(isinstance(notes,dict) and notes,'Cần bảng theo tên tệp')
    t=now()
    sid=t.strftime('%Y%m%d-%H%M%S')
    doc=dict(session_id=sid,started=t.isoformat(),version=version(),actor=actor(),articles={})
    if a.cmd=='first':
        for name, note in notes.items():
            raw=source(van,name)
            need(note.get('finding') and note.get('sha256')==sha(raw), 'Thiếu kết luận độc lập hoặc lệch phiên bản '+name)
        doc.update(blind=notes)
        write(ROOT/'.marketing-local'/('first-'+sid+'.json'),doc,True)
        print(sid)
        return
    if a.cmd=='start':
        need(not (H/(sid+'.json')).exists() and not (T/sid).exists(), 'Trùng mã phiên')
        need(a.task.strip() and '\n' not in a.task,'Cần tên nhiệm vụ trên một dòng')
        doc.update(kind='edit',task=a.task,next='Hoàn tất biên tập và tự kiểm')
        originals={n:source(van,n) for n in a.names}
        for name,raw in originals.items():
            ids=selected(name)
            if ids:
                need(latest(name,ids)[1]['state']!='editing','Có phiên chưa đóng: '+name)
            doc['articles'][name]=dict(before=sha(raw),state='editing',summary='Đang biên tập')
        (T/sid).mkdir()
        for name,raw in originals.items():
            with (T/sid/name).open('xb') as f:
                f.write(raw)
            need(raw==(T/sid/name).read_bytes()==source(van,name), 'Lệch bản gốc '+name)
        publish(doc,True)
        return
    if a.cmd in ('align','trim-eof'):
        doc=load(H/(a.sid+'.json'))
        need(doc['kind']=='edit' and not doc.get('closed'),'Cần phiên biên tập đang mở')
        names=doc['articles'] if a.cmd=='align' else dict.fromkeys(a.names)
        for name in names:
            need(name in doc['articles'],'Ngoài phiên: '+name)
            item=doc['articles'][name]
            need(sha((T/a.sid/name).read_bytes())==item['before'],'Sai bản sao '+name)
            data=source(van,name)
            if a.cmd=='align':
                prior=doc.get('alignments',[{}])[-1].get('reviewed',{})
                need(sha(data)==item.get('after',prior.get(name,item['before'])),'Cần kiểm tra thay đổi trước khi nâng chuẩn: '+name)
            else:
                need(doc['version']==version(),'Cần đối chiếu phiên bản')
                clean=data.rstrip(b' \t\r\n')
                need(clean,'Tệp rỗng '+name)
                if clean!=data:
                    need(source(van,name)==data,'Bài vừa thay đổi '+name)
                    with (van/name).open('r+b') as out:
                        out.truncate(len(clean))
                need(source(van,name)==clean,'Sai nội dung '+name)
                print(name,sha(clean))
        if a.cmd=='align':
            need(doc['version']!=version() and a.comparison.strip(),'Cần đối chiếu hai phiên bản khác nhau')
            doc.setdefault('alignments',[]).append(dict(previous=doc['version'],current=version(),
                at=t.isoformat(),comparison=a.comparison,reviewed={n:sha(source(van,n)) for n in names}))
            doc['version']=version()
            for item in doc['articles'].values():
                item.pop('after',None)
            doc['next']='Kiểm tra và chốt lại từng bài theo v'+version()
            publish(doc)
        return
    if a.cmd in ('finish','checkpoint'):
        path=H/(a.sid+'.json')
        doc=load(path)
        need(doc['kind']=='edit' and not doc.get('closed') and notes.keys()<=doc['articles'].keys(),'Sai phiên hoặc tệp')
        need(doc['version']==version(),'Đã đổi quy chuẩn, cần đối chiếu')
        for name,note in notes.items():
            item=doc['articles'][name]
            old=(T/a.sid/name).read_bytes()
            new=source(van,name)
            need(new and new==new.rstrip(b' \t\r\n'),'Chạy session trim-eof rồi tính lại SHA: '+name)
            need(sha(old)==item['before'] and note['summary'] and note['reason'] and note['checks'] and isinstance(note['sources'],list),name)
            need(note['sha256']==sha(new),'Bản giao đã đổi '+name)
            item.update(summary=note['summary'],reason=note['reason'],checks=note['checks'],sources=note['sources'],
                        after=sha(new),delta=delta(old,new),state='editing',saved=t.isoformat())
        if a.cmd=='checkpoint':
            doc['next']='Tiếp tục phiên '+a.sid+' và chốt các tệp còn lại'
            publish(doc)
            return
        for name,item in doc['articles'].items():
            need(item.get('after')==sha(source(van,name)), 'Chưa chốt hoặc tệp đã đổi '+name)
            need(not source(van,name).endswith((b'\r',b'\n',b' ',b'\t')),'Thừa ký tự cuối '+name)
            need(item['before']==sha((T/a.sid/name).read_bytes()),'Sai bản sao '+name)
            item['state']='qa-required' if item['before']!=item['after'] else 'unchanged'
        doc.update(closed=t.isoformat(),next='QA độc lập các tệp đã sửa')
        publish(doc)
        return
    first=load(ROOT/'.marketing-local'/('first-'+a.sid+'.json'))
    need(first['actor']==actor() and first['version']==version(),'Khác phiên QA hoặc phiên bản quy tắc')
    if a.cmd=='decide':
        need(notes.keys()==first['blind'].keys(),'Thiếu kết quả QA')
    targets=set()
    review_path=ROOT/'.marketing-local'/('review-'+a.sid+'.json')
    reviewed={}
    for name,blind in first['blind'].items():
        ids=selected(name)
        edit,item=latest(name,ids)
        targets.add(edit['session_id'])
        need(not actor() or edit.get('actor')!=actor(),'Cần phiên QA khác phiên viết')
        need(item['state']!='editing' and blind['sha256']==sha(source(van,name)), 'Khác bản đã đọc '+name)
        unmatched=item.get('after')!=blind['sha256']
        if unmatched:
            print('Bản hiện hành không có mã sau khớp lịch sử. Chỉ cho phép blocked:',name)
        reviewed[name]=[ids[-1],sha((H/(edit['session_id']+'.json')).read_bytes())]
        if a.cmd=='review':
            print(name,ids[-1],edit['session_id'],json.dumps({k:v for k,v in item.items() if k!='delta'},ensure_ascii=False))
            if ids[-1]!=edit['session_id']:
                print(load(H/(ids[-1]+'.json'))['articles'][name])
            continue
        note=notes[name]
        need(isinstance(note.get('comparison'),str) and note['comparison'].strip(),'Thiếu đánh giá đối chiếu lịch sử: '+name)
        state=note['state']
        need(not unmatched or state=='blocked','Không thể nghiệm thu lệch phiên bản')
        need(state in ('qa-passed','revise','blocked') and note['decision'] and note['evidence'] and note['next'],name)
        need(state!='qa-passed' or (type(note.get('validator')) is int and note['validator']==0 and note.get('manual') is True and note.get('conflict') is False),name)
        doc['articles'][name]=dict(summary='QA '+note['decision'],blind=blind,state=state,next=note['next'],
                                   decision=note,edit=edit['session_id'],previous=ids[-1])
    if a.cmd=='review':
        write(review_path,reviewed)
        return
    need(load(review_path)==reviewed,'Cần đối chiếu lại sau vòng độc lập')
    doc.update(kind='qa',started=first['started'],closed=t.isoformat(),task='QA độc lập '+a.sid,next='Xem kết luận từng tệp trong history.txt')
    if len(targets)==1:
        target=targets.pop()
        all_names={n for n,i in load(H/(target+'.json'))['articles'].items() if i['state']!='unchanged'}
        if set(doc['articles'])==all_names:
            doc['target']=target
    publish(doc,True)
