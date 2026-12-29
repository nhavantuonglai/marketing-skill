"""Portable marketing workspace. Python 3.9+, standard library, no network."""
import argparse
import csv
from datetime import datetime, timezone
import hashlib
import io
import json
import os
from pathlib import Path
import re
import sys
import unicodedata
from uuid import uuid4

ROOT = Path(__file__).resolve().parent
SEO = 'skill-marketing/seo'
DATA = SEO + '/data'
LOG = 'history/events.jsonl'
VIEWS = {'STATUS.md', 'tracking/content.csv', DATA + '/INDEX.md'}
STATES = {'planned': 'Chưa làm', 'active': 'Đang làm', 'review': 'Chờ duyệt',
          'blocked': 'Bị chặn', 'hold': 'Tạm gác', 'done': 'Đã xong'}
KINDS = ('skill', 'data', 'brief', 'draft', 'qa', 'report', 'decision', 'workflow', 'task')
ARTICLE = ['group', 'slug', 'title', 'writing', 'tags', 'role', 'source', 'url']
KEYWORD = ['group', 'intent', 'keyword', 'source', 'period', 'market', 'clicks',
           'impressions', 'ctr', 'position', 'planner_estimate']


def require(ok, message):
    if not ok:
        raise ValueError(message)


def managed(name):
    parts = Path(name).parts
    return (bool(parts) and name not in VIEWS and name != LOG
            and parts[0] not in ('.git', '.seo-cache', '.marketing-local')
            and not any(p in ('..', '__pycache__') or p.startswith('.env') for p in parts)
            and not name.endswith(('.pyc', '.pyo', '.tmp')))


def local(name):
    name = name.replace('\\', '/')
    p = ROOT / name
    require(not Path(name).is_absolute() and managed(name)
            and p.resolve().is_relative_to(ROOT) and not p.is_symlink(),
            'Đường dẫn ngoài phạm vi: ' + name)
    return p.relative_to(ROOT).as_posix()


def digest(name):
    raw = (ROOT / name).read_bytes()
    if Path(name).suffix in {'.md', '.csv', '.py', '.json', '.jsonc', '.txt'} and not name.endswith('source-promt-seo.txt'):
        raw = raw.replace(b'\r\n', b'\n')
    return hashlib.sha256(raw).hexdigest()


def files():
    for root, dirs, names in os.walk(ROOT):
        dirs[:] = sorted(d for d in dirs if d not in {'.git', '.seo-cache', '.marketing-local',
                                                       '__pycache__', 'node_modules', '.venv'})
        for f in sorted(names):
            name = (Path(root) / f).relative_to(ROOT).as_posix()
            if managed(name):
                yield local(name)


def events():
    rows = []
    seen = set()
    for n, line in enumerate((ROOT / LOG).read_text(encoding='utf-8').splitlines(), 1):
        e = json.loads(line)
        require(e['event'] not in seen and e['state'] in STATES and e['kind'] in KINDS
                and e['summary'].strip() and e['next'].strip() and e['id']
                and isinstance(e['items'], list) and isinstance(e['files'], dict),
                f'Sự kiện lỗi hoặc trùng tại dòng {n}')
        datetime.fromisoformat(e['at'])
        seen.add(e['event'])
        rows.append(e)
    require(rows, 'Nhật ký rỗng')
    return rows


def differences(rows):
    tracked = {}
    for e in rows:
        for name, value in e['files'].items():
            if value is None:
                tracked.pop(name, None)
            else:
                tracked[name] = value
    current = {n: digest(n) for n in files()}
    return sorted(n for n in current.keys() | tracked.keys() if current.get(n) != tracked.get(n))


def table(path, fields):
    with path.open(encoding='utf-8-sig', newline='') as f:
        reader = csv.DictReader(f)
        require(reader.fieldnames == fields, f'Sai cấu trúc {path.name}')
        for i, item in enumerate(reader, 2):
            require(None not in item and None not in item.values() and item['group'],
                    f'Hàng lỗi {path.name}:{i}')
            yield item


def catalog():
    entries, indexes = {}, []
    for folder, fields in [('articles', ARTICLE), ('keywords', KEYWORD)]:
        for p in sorted((ROOT / DATA / folder).glob('*.csv')):
            records = list(table(p, fields))
            require(records and len({x['group'] for x in records}) == 1, 'Cụm trống hoặc lẫn nhóm: '+p.name)
            indexes.append((folder, p.name, records))
            for r in records:
                if folder == 'articles':
                    slug = r['slug']
                    require(slug and slug not in entries and r['title'] and r['source']
                            and r['url'].endswith('/bai-viet/'+slug), 'Slug trùng hoặc sai: '+slug)
                    entries[slug] = (p.name, r)
                else:
                    require(r['source'] and r['period'] and r['keyword'], 'Thiếu nguồn: '+p.name)
    require(entries, 'Thiếu danh mục bài')
    return entries, indexes


def line(e):
    items = ' · '+', '.join(e['items']) if e['items'] else ''
    return f"- `{e['id']}`{items} · {STATES[e['state']]} · {e['summary']} → **{e['next']}**"


def render(rows):
    entries, indexes = catalog()
    latest, by_item = {}, {}
    for e in rows:
        if not e['items']:
            latest[e['id']] = e
        for slug in e['items']:
            by_item[slug] = e
    buf = io.StringIO(newline='')
    writer = csv.writer(buf, lineterminator='\n')
    writer.writerow(['slug', 'group_file', 'classification', 'work_state', 'task', 'event',
                     'updated_at', 'next', 'evidence'])
    for slug, (name, r) in sorted(entries.items()):
        e = by_item.get(slug)
        data = [e['state'], e['id'], e['event'], e['at'], e['next'], ' | '.join(e['files'])] if e else [
            'classified', '', '', '', 'Đọc bài trước khi xác nhận phân loại', '']
        writer.writerow([slug, name, r['role'], *data])
    idx = ['# SEO · Chọn đúng nhóm dữ liệu', '',
           'Tệp bài: một slug một hàng, tags cách nhau bằng `|`. Phân loại metadata là sơ bộ. '
           'Nguồn `src/content/van/` tính từ repo website. URL theo quy ước, chưa xác nhận HTTP.',
           'Tệp từ khóa: một nhóm ý định mỗi tệp. GSC Web toàn thị trường và Planner Việt Nam tiếng Việt '
           'khác kỳ, khác thước đo. Ô trống là thiếu/không áp dụng. Không cộng biến thể, không suy KD. '
           'Dữ liệu lịch sử không thay cho snapshot mới. Không nối từ khóa với URL bằng suy đoán.', '']
    for folder, title in [('articles', 'Bài viết'), ('keywords', 'Nhóm ý định')]:
        idx += ['## '+title, '', '| Tệp | Cụm | Dòng |', '|---|---|---:|']
        for kind, name, records in indexes:
            if kind == folder:
                idx.append(f"| [{name}]({folder}/{name}) | {records[0]['group']} | {len(records)} |")
        idx.append('')
    last = rows[-1]
    status = ['# Tiếp nhận marketing-skill', '',
              f"Mốc `{last['event']}` · {last['at']} · {len(rows)} sự kiện. Bản xem tự sinh từ [nhật ký]({LOG}).",
              '', f"**Lần ghi cuối:** {last['summary']} → {last['next']}", '',
              f"Đã phân loại sơ bộ {len(entries):,} bài; {len(set(entries) & set(by_item))} bài có lịch sử xử lý riêng. "
              f"{sum(len(rs) for k, _, rs in indexes if k=='keywords'):,} dòng từ khóa theo nguồn.",
              '',f'[Quy trình và menu](README.md) · [SEO]({SEO}/SKILL.md) · [Cụm]({DATA}/INDEX.md) · [Theo dõi bài](tracking/content.csv)',
              '', '## Đang làm, chờ duyệt và bị chặn', '']
    current = {e['event'] for e in [*latest.values(), *by_item.values()]}
    recent = [e for e in reversed(rows) if e['event'] in current]
    status += [line(e) for e in recent if e['state'] in ('active','review','blocked')] or ['- Không có.']
    status += ['', '## Chưa làm hoặc tạm gác', '']
    status += [line(e) for e in recent if e['state'] in ('planned','hold')] or ['- Không có.']
    status += ['', '## Đã xong gần nhất', ''] + [line(e) for e in recent if e['state']=='done'][:10]
    status += ['', '## Bàn giao theo việc đang mở', '']
    for e in recent:
        if e['state'] in ('done','hold'):
            continue
        links = [f'[{Path(n).name}]({n})' for n,v in e['files'].items() if v and
                 n.startswith(SEO+'/') and ('/work/' in n or '/reports/' in n) and (ROOT/n).is_file()]
        if links:
            status.append(f"- `{e['id']}` {' '.join(e['items'])}: " + ' · '.join(links))
    return {'STATUS.md': '\n'.join(status).rstrip()+'\n',
            DATA+'/INDEX.md': '\n'.join(idx).rstrip()+'\n', 'tracking/content.csv':buf.getvalue()}


def replace(name, text):
    path = ROOT/name
    path.parent.mkdir(parents=True,exist_ok=True)
    tmp = path.with_name(path.name+'.tmp')
    with tmp.open('w', encoding='utf-8', newline='\n') as f:
        f.write(text)
    tmp.replace(path)


def fold(text):
    return ' '.join(''.join(c if c.isalnum() else ' ' for c in
                    unicodedata.normalize('NFD',text.casefold().replace('đ','d'))
                    if not unicodedata.combining(c)).split())


def find(args):
    query = fold(re.split(r'/(?:article|van|bai-viet)/',args.text)[-1].split('?')[0].split('#')[0])
    require(query, 'Từ khóa rỗng')
    hits = []
    for folder, fields in [('articles',ARTICLE), ('keywords',KEYWORD)]:
        if args.scope not in ('all',folder):
            continue
        for p in sorted((ROOT/DATA/folder).glob('*.csv')):
            if args.group and p.stem != args.group:
                continue
            for r in table(p, fields):
                key = r.get('slug') or r['keyword']
                label = r.get('title') or r['source']
                keys = [fold(x) for x in [key,label,r.get('writing',''),r['group'],r.get('intent',''),
                                           *r.get('tags','').split('|')]]
                if any(query in k for k in keys):
                    score = 0 if keys[0]==query else 1 if query in keys else 2 if query in keys[0]+' '+keys[1] else 3
                    hits.append((score, f'{folder}/{p.name} · {key} · {label}'))
    print(f'{len(hits)} kết quả')
    for _, result in sorted(hits)[:args.limit]:
        print(result)


def main():
    parser = argparse.ArgumentParser(description='Tiếp nhận và ghi lịch sử marketing-skill ngoại tuyến.')
    sub = parser.add_subparsers(dest='cmd',required=True)
    for command in ('status','check','changes','rebuild'):
        sub.add_parser(command)
    f = sub.add_parser('find')
    f.add_argument('text')
    f.add_argument('--group',help='Tên tệp cụm, bỏ .csv')
    f.add_argument('--scope',choices=['all','articles','keywords'],default='all')
    f.add_argument('--limit',type=int,default=12)
    h = sub.add_parser('history')
    for arg in ('id','item','kind','file'):
        h.add_argument('--'+arg)
    r = sub.add_parser('record')
    for arg in ('id','summary','next'):
        r.add_argument('--'+arg,required=True)
    r.add_argument('--kind',required=True,choices=KINDS)
    r.add_argument('--state',required=True,choices=STATES)
    for arg in ('file','removed','item'):
        r.add_argument('--'+arg,action='append',default=[])
    a = parser.parse_args()
    if a.cmd == 'find':
        return find(a)
    if a.cmd == 'status':
        text = (ROOT/'STATUS.md').read_text(encoding='utf-8')
        from collections import deque
        with (ROOT/LOG).open(encoding='utf8') as log:
            last = json.loads(deque(log,1).pop())
        require(last['event'] in text, 'Bản xem cũ: chạy rebuild rồi check')
        print(text)
        return
    if a.cmd!='record':
        rows = events()
    if a.cmd == 'history':
        for e in rows:
            if ((not a.id or a.id==e['id']) and (not a.item or a.item in e['items'])
                    and (not a.kind or a.kind==e['kind']) and (not a.file or a.file in e['files'])):
                print(e['at'],e['event'],line(e),', '.join(e['items']),', '.join(e['files']))
        return
    if a.cmd in ('changes','check'):
        diffs = differences(rows)
        print('Chưa ghi: '+', '.join(diffs) if diffs else 'Không có thay đổi tệp ngoài nhật ký.')
        if a.cmd=='changes':
            return
        views = render(rows)
        stale = [p for p,s in views.items() if not (ROOT/p).is_file() or (ROOT/p).read_text(encoding='utf-8')!=s]
        require(not stale,'Bản xem cần rebuild: '+', '.join(stale))
        require(not diffs,'Ghi nhận các thay đổi bằng record trước khi bàn giao.')
        print('OK · nhật ký, dữ liệu và bản xem khớp.')
        return
    lock = ROOT/'history/.write.tmp'
    lock.parent.mkdir(exist_ok=True)
    with lock.open('x',encoding='utf8') as f:
        f.write(str(os.getpid()))
    try:
        rows = events() if (ROOT/LOG).exists() else []
        if a.cmd=='record':
            require(re.fullmatch('[a-z0-9][a-z0-9-]*',a.id),'Mã việc cần dùng kebab-case')
            require(all(x.strip() and '\n' not in x for x in [a.summary,a.next]),'Cần nội dung và bước tiếp theo trên một dòng')
            names = [local(n) for n in a.file]
            removed = [local(n) for n in a.removed]
            require(all(not (ROOT/n).exists() for n in removed),'Tệp chưa bị loại')
            require(a.kind not in ('skill','draft','report') or names or removed,'Thiếu tệp bằng chứng')
            require(a.kind!='qa' or a.state!='done' or any('/reports/' in n for n in names),'QA hoàn tất cần có tệp báo cáo')
            entries,_ = catalog()
            for slug in a.item:
                require(slug in entries, 'Slug chưa phân loại: '+slug)
            hashes = {n:digest(n) for n in names}
            hashes.update({n:None for n in removed})
            e = dict(event=uuid4().hex[:12],at=datetime.now(timezone.utc).isoformat(timespec='seconds'),
                     id=a.id,kind=a.kind,state=a.state,summary=a.summary,next=a.next,
                     items=list(dict.fromkeys(a.item)),files=hashes)
            rows.append(e)
        views = render(rows)
        if a.cmd=='record':
            old = (ROOT/LOG).read_text(encoding='utf8') if rows[:-1] else ''
            if old and not old.endswith('\n'):
                old += '\n'
            replace(LOG,old+json.dumps(e,ensure_ascii=False)+'\n')
            print('Đã ghi',e['event'])
        for name,text in views.items():
            replace(name,text)
    finally:
        lock.unlink()


if __name__ == '__main__':
    for stream in (sys.stdout,sys.stderr):
        if hasattr(stream,'reconfigure'):
            stream.reconfigure(encoding='utf-8')
    try:
        main()
    except (ValueError, OSError, KeyError, csv.Error) as exc:
        sys.exit('Lỗi: '+str(exc))
