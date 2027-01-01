import argparse
import csv
import difflib
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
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


def body_words(raw):
    text=raw.decode('utf-8-sig').replace('\r\n','\n')
    head=text.partition('\n---\n')[0]
    text=re.sub(r'\A---\n.*?\n---(?:\n|$)','',text,count=1,flags=re.S)
    if re.search(r'(?m)^(?:  - |writing: )(?:dsm v|chan doan thong ke roi loan tam than|nghien cuu do thai|ky uc cong dong thieu so va bao ton van hoa ban dia trong thoi dai moi|di san song va su bien doi van hoa trong doi song duong dai)$',head) or '## Về dự án nghiên cứu lịch sử và văn minh Do Thái' in text or '## Đọc tiếp trong dự án\n' in text:
        # Only exclude terminal back matter; a later research section ends the exclusion.
        tail=r'(?m)^(?:## Tài liệu (?:tham khảo|đọc thêm)|_Tài liệu (?:tham khảo|đối chiếu)\._|_Về dự án\._|## Về (?:dự án|nghiên cứu|sổ tay)(?: .*)?|## Đọc tiếp trong dự án(?: .*)?)$'
        for section in re.finditer(tail,text):
            if not re.search(r'(?m)^## (?!Danh mục nguồn tham khảo |Về (?:dự án|nghiên cứu|sổ tay)\b|Đọc tiếp trong dự án\b|Tài liệu (?:tham khảo|đọc thêm)$)',text[section.end():]):
                text=text[:section.start()]
                break
        text=re.sub(r'(?m)^_Đọc thêm trong sổ tay\._\n(?:\n|– \[.*\]\(.*\)\.?\n|image: .*\n)*','',text)
    text=re.sub(r'(?m)^(?:image:|#{1,6}\s).*$', '', text)
    text=re.sub(r'(?im)^_?Đọc thêm[.:]?_?\s*\n(?:\s*[–-] \[.*?\]\([^)]+\)\s*)+\Z','',text)
    text=re.sub(r'!\[[^\]]*\]\([^)]+\)|https?://[^\s)]+','',text)
    return sum(bool(re.search(r'[^\W_]',word)) for word in text.split())


def check_cut(old,new,exception=None):
    a,b=body_words(old),body_words(new)
    if 5*b<4*a:
        need(b>0 and isinstance(exception,dict) and exception.get('category') in ('lan man','lặp lại','sai thông tin khoa học','khác có căn cứ')
             and all(isinstance(exception.get(k),str) and exception[k].strip() for k in ('location','reason')),
             f'Cắt quá 20% thân bài: {a} → {b}. Cần chỉ rõ vị trí và căn cứ ngoại lệ')
        if 10*b<7*a or exception['category']=='khác có căn cứ':
            need(all(isinstance(exception.get(k),str) and exception[k].strip()
                     for k in ('evidence','preserved')),
                 f'Cần căn cứ và vị trí giữ ý cho ngoại lệ: {a} → {b}')
        if exception['category']=='sai thông tin khoa học':
            need(isinstance(exception.get('source'),str) and exception['source'].strip(),
                 'Thiếu nguồn đối chiếu thông tin khoa học sai')
    return dict(before=a,after=b,exception=exception if 5*b<4*a else None)


def check_baseline(name,sid,new,exception):
    need(isinstance(sid,str) and re.fullmatch(STAMP,sid),'Sai mã phiên gốc')
    original=load(H/(sid+'.json'))['articles'][name]
    raw=(T/sid/name).read_bytes()
    need(sha(raw)==original['before'],'Sai SHA gốc '+name)
    return dict(session_id=sid,sha256=sha(raw),**check_cut(raw,new,exception))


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
                if doc.get('rounds')==2:
                    need(item['decision'].get('critique') and item['before']==item['blind']['sha256'], sid+name)
                    need((item['edit'],name) in edits and item['historical_after']==edits[item['edit'],name], sid+name)
                    if item['state']=='qa-passed':
                        need(item['after']==item['decision']['final_sha256'], sid+name)
                    else:
                        need(item['before']==item['after'], sid+name)
                    if item['before']!=item['after']:
                        p=T/sid/name
                        expected.add(p)
                        need(p.is_file() and not p.is_symlink() and p.resolve().is_relative_to(T), str(p))
                        raw=p.read_bytes()
                        need(sha(raw)==item['before'] and sha(restore_bytes(raw,item['delta']))==item['after'], sid+name)
                elif item['state']=='qa-passed':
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
        subprocess.run([sys.executable,'-X','utf8',str(ROOT/'marketing.py'),'record','--kind','report',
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


def queue(van, requested=()):
    """Only expose filenames, never earlier findings or edit summaries."""
    completed=set()
    for path in H.glob('*.json'):
        if re.fullmatch(STAMP,path.stem):
            doc=load(path)
            if doc.get('rounds')==2 and doc['kind']=='qa':
                completed.update(n for n,i in doc['articles'].items() if i['state']=='qa-passed')
    for line in (H/'history.txt').read_text('utf8').splitlines():
        title,state,_,_=line.rsplit(' | ',3)
        name=title.split(' – ',1)[0]
        if state=='editing' or (requested and name not in requested):
            continue
        if not requested and (name in completed or state not in ('qa-required','version-changed','revise','recovered-review')):
            continue
        source(van,name)
        yield name


def qa_points():
    """Load the closed editorial handoff only after the blind round."""
    folder=ROOT/'data/seo/review'
    ledger=folder/'tham-dinh-20270101-210139.csv'
    updates=folder/'uu-tien-9-20270101-213343.json'
    need(sha(ledger.read_bytes())=='22f92d6fedfeda212dce789a17bc6acf04872d04debd40930969843c0993ed5d'
         and sha(updates.read_bytes())=='418e68c188d938b7c786e5ea5fa5d1a6a24db21040fc2355e46ea6bbf86d6a63',
         'Hồ sơ bàn giao thay đổi, cần đối chiếu lại mốc trước khi phản biện')
    extra=load(updates)['doi_chieu_19']
    by_file={}
    with ledger.open(encoding='utf-8-sig',newline='') as stream:
        for row in csv.DictReader(stream):
            point=dict(source_line=row['dong_073321'],hint=row['dong_doi_chieu'],
                       location_type=row['dinh_vi'],previous=row['quyet_dinh'],check=row['qa'])
            by_file.setdefault(row['tep'],{})[row['id']]=point
    for r in extra:
        point=by_file[r['tep']][r['id']]
        point.update(hint=r['dong_xem'],location_type=r['tinh_trang'])
    return by_file


def confirm_qa_scope(name,note,scope):
    need(note.get('scope_id')==scope['scope_id'],'Chưa xác nhận đúng phạm vi phản biện: '+name)
    entries=note.get('points',[])
    need(isinstance(entries,list) and all(isinstance(e,dict) and isinstance(e.get('id'),str)
         for e in entries),'Sai định dạng points: '+name)
    ids=[e['id'] for e in entries]
    need(len(ids)==len(set(ids)) and set(ids)==set(scope['points']),
         'Thiếu, trùng hoặc sai ID đối chiếu: '+name+'; cần '+', '.join(scope['points']))
    for e in entries:
        need(e.get('decision') in ('giữ','sửa','không khôi phục','gộp')
             and all(isinstance(e.get(k),str) and e[k].strip() for k in ('location','evidence','reason')),
             'Thiếu vị trí, quyết định, bằng chứng hoặc lý do: '+name+' ID '+e['id'])


def validate_final(path, note):
    cmd=[sys.executable,'-X','utf8',str(ROOT/'skil/seo/scripts/validate_nhavan_md.py'),
         '--mode',note.get('mode','auto')]
    if note.get('keyword'):
        cmd.extend(['--keyword',note['keyword']])
    need(subprocess.run(cmd+[str(path)]).returncode==0,'Validator không đạt: '+path.name)


def replace_article(van, name, expected, data):
    with tempfile.NamedTemporaryFile(dir=van,delete=False) as out:
        tmp=Path(out.name)
        out.write(data)
    try:
        need(source(van,name)==expected,'Bản hiện hành vừa đổi: '+name)
        tmp.replace(van/name)
    finally:
        tmp.unlink(missing_ok=True)


def close_qa(van, doc, changes):
    sid=doc['session_id']
    folder=T/sid
    need(not (H/(sid+'.json')).exists() and not folder.exists(),'Trùng mã phiên, thử lại')
    saved=[]
    written=[]
    try:
        if changes:
            folder.mkdir()
        for name,(old,new) in changes.items():
            with (folder/name).open('xb') as out:
                saved.append(name)
                out.write(old)
            need((folder/name).read_bytes()==old,'Sai bản sao '+name)
            replace_article(van,name,old,new)
            written.append(name)
            validate_final(van/name,doc['articles'][name]['decision'])
        for name,item in doc['articles'].items():
            need(sha(source(van,name))==item['after'],'Bản cuối vừa đổi: '+name)
        publish(doc,True)
    except Exception:
        path=H/(sid+'.json')
        # Once the event exists, retain its evidence even if rebuilding views failed.
        if path.exists() and sha(path.read_bytes()) in (ROOT/'events.jsonl').read_text('utf8'):
            raise
        for name in reversed(written):
            old,new=changes[name]
            replace_article(van,name,new,old)
        if path.exists() and load(path)==doc:
            path.unlink()
        for name in saved:
            (folder/name).unlink()
        if saved:
            folder.rmdir()
        raise


def main(argv):
    parser = argparse.ArgumentParser()
    commands=parser.add_subparsers(dest='cmd',required=True)
    for cmd in ('start','finish','checkpoint','queue','first','review','decide','resume','trim-eof','align'):
        p=commands.add_parser(cmd)
        if cmd!='resume':
            p.add_argument('--van',type=Path,required=True)
        if cmd in ('first','finish','checkpoint','decide'):
            p.add_argument('--input',type=Path,required=True)
        if cmd in ('queue','first'):
            p.add_argument('--recheck',nargs='+',default=[])
            p.add_argument('--approval',default='')
        if cmd in ('finish','checkpoint','review','decide','trim-eof','align'):
            p.add_argument('sid')
        if cmd=='review':
            p.add_argument('--only',nargs='+')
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
    if a.cmd in ('queue','first'):
        need(not a.recheck or a.approval.strip(),'Cần yêu cầu QA lại của chủ biên')
        eligible=set(queue(van,a.recheck))
        if a.cmd=='queue':
            for name in sorted(eligible):
                print(name)
            return
    if hasattr(a,'sid'):
        need(re.fullmatch(STAMP,a.sid), 'Sai mã phiên')
    if hasattr(a,'input'):
        notes=load(a.input)
        need(isinstance(notes,dict) and notes,'Cần bảng theo tên tệp')
    t=now()
    sid=t.strftime('%Y%m%d-%H%M%S')
    doc=dict(session_id=sid,started=t.isoformat(),version=version(),actor=actor(),articles={})
    if a.cmd=='first':
        need(notes.keys()<=eligible,'Có bài ngoài hàng đợi QA')
        need(len({os.path.normcase(n) for n in notes})==len(notes),'Trùng tệp trong danh sách QA')
        for name, note in notes.items():
            raw=source(van,name)
            need(note.get('finding') and note.get('sha256')==sha(raw), 'Thiếu kết luận độc lập hoặc lệch phiên bản '+name)
        doc.update(blind=notes,approval=a.approval if a.recheck else None,van=str(van))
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
            item['body_review']=check_cut(old,new,note.get('cut_exception'))
            if 'baseline_session' in note or 'baseline_review' in item:
                sid=note.get('baseline_session',item.get('baseline_review',{}).get('session_id'))
                item['baseline_review']=check_baseline(name,sid,new,note.get('cut_exception'))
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
            item['body_review']=check_cut((T/a.sid/name).read_bytes(),source(van,name),
                                          item.get('body_review',{}).get('exception'))
            if 'baseline_review' in item:
                ref=item['baseline_review']
                need(check_baseline(name,ref['session_id'],source(van,name),ref['exception'])==ref,
                     'Sai đối chiếu đầu đợt '+name)
            item['state']='qa-required' if item['before']!=item['after'] else 'unchanged'
        doc.update(closed=t.isoformat(),next='QA độc lập các tệp đã sửa')
        publish(doc)
        return
    first=load(ROOT/'.marketing-local'/('first-'+a.sid+'.json'))
    need(first['actor']==actor() and first['version']==version(),'Khác phiên QA hoặc phiên bản quy tắc')
    need(first.get('van')==str(van),'Khác thư mục đã kiểm độc lập')
    scope=set(first['blind'])
    if a.cmd=='review' and a.only:
        scope=set(a.only)
        need(scope<=first['blind'].keys(),'Ngoài phạm vi QA')
    if a.cmd=='decide':
        need(notes.keys()<=first['blind'].keys(),'Ngoài phạm vi QA')
        scope=set(notes)
        # A blocked article can be resolved later in the same QA conversation.
        snapshot=load(ROOT/'.marketing-local'/('review-'+a.sid+'.json'))
        need(notes.keys()<=snapshot.keys(),'Thiếu đối chiếu')
    changes={}
    targets=set()
    review_path=ROOT/'.marketing-local'/('review-'+a.sid+'.json')
    reviewed={}
    points=qa_points()
    history_hashes={}
    for name,blind in first['blind'].items():
        if name not in scope:
            continue
        ids=selected(name)
        edit,item=latest(name,ids)
        previous=load(H/(ids[-1]+'.json'))
        prior=previous['articles'][name]
        if previous.get('qa_first')==a.sid and prior['state']=='qa-passed':
            need(a.cmd=='review','Đã chốt bài '+name)
            continue
        need(first.get('approval') or prior['state']!='qa-passed','Cần chủ biên yêu cầu QA lại')
        targets.add(edit['session_id'])
        need(not actor() or edit.get('actor')!=actor(),'Cần phiên QA khác phiên viết')
        raw=source(van,name)
        need(item['state']!='editing' and blind['sha256']==sha(raw), 'Khác bản đã đọc '+name)
        need(sha((T/edit['session_id']/name).read_bytes())==item['before'],'Sai bản lưu '+name)
        unmatched=item.get('after')!=blind['sha256']
        if unmatched:
            print('Ưu tiên bản trong /van, giải trình khác biệt:',name)
        reviewed[name]=[ids[-1],sha((H/(edit['session_id']+'.json')).read_bytes()),
                        sha((H/(ids[-1]+'.json')).read_bytes()),sha(json.dumps(blind,sort_keys=True).encode())]
        for key in ids:
            need(re.fullmatch(STAMP,key),'Sai mã lịch sử: '+key)
            if key not in history_hashes:
                history_hashes[key]=sha((H/(key+'.json')).read_bytes())
        context=dict(file=name,first=a.sid,rule=first['version'],sha256=sha(raw),
                     edit=edit['session_id'],edit_rule=edit.get('version'),historical_after=item.get('after'),
                     history=ids,points=points.get(name,{}))
        binding=[context,reviewed[name],[history_hashes[key] for key in ids]]
        context['scope_id']=sha(json.dumps(binding,sort_keys=True).encode())
        reviewed[name].append(context['scope_id'])
        if a.cmd=='review':
            print('Phạm vi phản biện:',json.dumps(context,ensure_ascii=False))
            if context['points']:
                print('Đọc theo ID trong data/seo/review/tham-dinh-20270101-210139.csv, nguồn tracking/20270101-073321 và phiếu qa-20270101-213343.md. Dòng gợi ý không phải bằng chứng.')
            print(name,ids[-1],edit['session_id'],json.dumps({k:v for k,v in item.items() if k!='delta'},ensure_ascii=False))
            if ids[-1]!=edit['session_id']:
                print(load(H/(ids[-1]+'.json'))['articles'][name])
            continue
        note=notes[name]
        need(isinstance(note.get('comparison'),str) and note['comparison'].strip(),'Thiếu đánh giá đối chiếu lịch sử: '+name)
        state=note['state']
        need(str(note.get('critique') or '').strip(),'Thiếu phản biện vòng hai: '+name)
        need(not unmatched or str(note.get('drift') or '').strip(),'Thiếu đối chiếu bản /van: '+name)
        need(state in ('qa-passed','revise','blocked') and note['decision'] and note['evidence'] and note['next'],name)
        need(state!='qa-passed' or (type(note.get('validator')) is int and note['validator']==0 and note.get('manual') is True and note.get('conflict') is False),name)
        result=dict(summary='QA '+note['decision'],blind=blind,state=state,next=note['next'],
                    decision=note,edit=edit['session_id'],previous=ids[-1],historical_after=item.get('after'),
                    before=sha(raw),after=sha(raw))
        if state=='qa-passed':
            confirm_qa_scope(name,note,context)
            result['review_scope']=context
            need(re.fullmatch('[0-9a-f]{64}',note.get('final_sha256') or ''),'Thiếu SHA bản cuối '+name)
            if prior['state']=='blocked':
                need(str(note.get('resolution') or '').strip(),'Thiếu căn cứ gỡ chặn '+name)
            final_path=van/name
            if note.get('final_sha256')!=sha(raw):
                final_path=ROOT/'.marketing-local'/('final-'+a.sid)/name
                need(final_path.is_file() and not final_path.is_symlink(),'Thiếu bản cuối '+name)
                final=final_path.read_bytes()
                need(sha(final)==note.get('final_sha256') and final and final==final.rstrip(b' \t\r\n'),'Sai SHA hoặc EOF '+name)
                result.update(after=sha(final),delta=delta(raw,final))
                changes[name]=(raw,final)
            validate_final(final_path,note)
        doc['articles'][name]=result
    if a.cmd=='review':
        if a.only and review_path.exists():
            reviewed={**load(review_path),**reviewed}
        write(review_path,reviewed)
        return
    need(all(snapshot[n]==v for n,v in reviewed.items()),'Cần đối chiếu lại sau vòng độc lập')
    doc.update(kind='qa',rounds=2,qa_first=a.sid,approval=first.get('approval'),started=first['started'],
               closed=t.isoformat(),task='QA hai vòng '+a.sid,next='Xem kết luận từng tệp trong history.txt')
    if len(targets)==1:
        target=targets.pop()
        all_names={n for n,i in load(H/(target+'.json'))['articles'].items() if i['state']!='unchanged'}
        if set(doc['articles'])==all_names:
            doc['target']=target
    close_qa(van,doc,changes)