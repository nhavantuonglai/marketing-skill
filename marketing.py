import argparse
import csv
import difflib
from datetime import datetime, timedelta, timezone
from urllib.parse import urlsplit
from skil.seo.scripts.editorial_case import markdown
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
SEO = 'skil/seo'
DATA = 'data/seo'
LOCAL_INPUTS = ('google search console','google keyword planner','briefs','snapshots')
LOG = 'events.jsonl'
VIEWS = {'status.md', DATA+'/content.csv', DATA + '/index.md','history/history.txt'}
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
            and not (parts[:2]==('data','seo') and len(parts)>2 and parts[2] in LOCAL_INPUTS)
            and parts[0] not in ('.git', '.marketing-local','tracking')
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
    if name in ('.editorconfig','.gitignore','.gitattributes') or (Path(name).suffix in {'.md', '.csv', '.py', '.json', '.jsonc', '.txt'} and not name.endswith('source-promt-seo.txt')):
        raw = raw.replace(b'\r\n', b'\n')
    return hashlib.sha256(raw).hexdigest()


def files():
    for root, dirs, names in os.walk(ROOT):
        dirs[:] = sorted(d for d in dirs if d not in {'.git', '.marketing-local',
                                                       '__pycache__', 'node_modules', '.venv'}
                         and not (Path(root)==ROOT/DATA and d in LOCAL_INPUTS)
                         and not (Path(root)==ROOT and d=='tracking'))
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
        if 'scope' in e:
            require(e['scope'] in ('repo','task') and
                    (e['scope']!='repo' or e.get('approval','').strip()) and
                    (e['kind']!='skill' or e['scope']=='repo'), f'Phạm vi ghi nhớ lỗi tại dòng {n}')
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
    # Git on Windows may retain the original case of a renamed README.
    for name in list(current):
        canonical = name.removesuffix('readme.md')+'README.md'
        if (Path(name).name=='readme.md' and name not in tracked
                and canonical in tracked and canonical not in current):
            current[canonical]=current.pop(name)
    for name in (SEO+'/references/new-article/source-promt-seo.txt', SEO+'/scripts/planner_rows.ps1'):
        if name in current and name in tracked and current[name]!=tracked[name]:
            raw=(ROOT/name).read_bytes()
            lf=raw.replace(b'\r\n',b'\n')
            variants=(lf,lf.replace(b'\n',b'\r\n'))
            if raw in variants and any(hashlib.sha256(v).hexdigest()==tracked[name] for v in variants):
                current[name]=tracked[name]
    prompt=SEO+'/references/source-promt-seo.txt'
    if current.get(prompt)=='f0b55ea3bd9daa61b6b255baa1f3d7fe2d5a338e26a13320c6c5ecb5c83a4138' and tracked.get(prompt)=='7439a9665600395ae593e31e1b619844a79312852ce10d907bc807a422f7cd6d':
        print('Lưu ý: prompt lưu trữ checkout LF, đã kiểm đúng bản CRLF theo SHA-256. Không sửa nguồn.')
        require(hashlib.sha256((ROOT/prompt).read_bytes().replace(b'\n',b'\r\n')).hexdigest()==tracked[prompt], 'Sai nguồn')
        current[prompt]=tracked[prompt]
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
    return f"– `{e['id']}`{items} · {STATES[e['state']]} · {e['summary']} → {e['next']}"


def current_path(name):
    name = name.replace('readme.md','README.md')
    for previous, current in [('skill-marketing/seo/reports/', 'reports/seo/'),
                              ('skill-marketing/seo/data/', DATA+'/'),
                              ('skill-marketing/_shared/', 'skil/brand/'),
                              ('skill-marketing/', 'skil/')]:
        if name.startswith(previous):
            return current+name[len(previous):]
    return name


def presentation(text):
    for stem in ('STATUS', 'INDEX'):
        text = text.replace(stem+'.md', stem.lower()+'.md')
    return markdown(text.replace('**', '').replace('readme.md','README.md'))


def readme_information(rows):
    registry = (ROOT/'skil/brand/brand-registry.md').read_text('utf8')
    def field(label):
        values = [line.split('|')[2].strip() for line in registry.splitlines()
                  if line.startswith('| '+label+' |') and '[ĐÃ XÁC MINH:' in line]
        require(len(values)==1 and values[0], 'Thiếu hoặc trùng trường đã duyệt: '+label)
        return values[0]
    host = urlsplit(field('Canonical').split(',')[0]).hostname
    year = field('Năm bản quyền README')
    require(host and re.fullmatch(r'\d{4}',year),'Sai tên miền hoặc năm bản quyền')
    event = next((e for e in reversed(rows) if e['kind']=='skill'),None)
    require(event,'Thiếu sự kiện cập nhật skill')
    date = datetime.fromisoformat(event['at']).astimezone(timezone(timedelta(hours=7)))
    return '\n\n'.join(['### Thông tin',
        f"Vận hành và quản lý bởi: {field('Tên đầy đủ')} ({host}).",
        f"Email liên hệ: {field('Email')}.",
        f"{field('Thông báo bản quyền README')} © {year} {field('Tên ngắn')} ({host}).",
        f"Cập nhật lần cuối: Ngày {date:%d} tháng {date:%m} năm {date:%Y}."])


def synced_readme(text, rows):
    marker = '\n### Thông tin'
    require(text.count(marker)==1,'README cần đúng một mục Thông tin cuối tệp')
    body, tail = text.split(marker)
    require(not re.search(r'(?m)^#{1,6} ',tail),'Mục Thông tin phải ở cuối README')
    require(not re.search(r'(?m)^#{1,6} +\d+[.)] +',body),'Bỏ số thứ tự ở heading README')
    return body.rstrip()+'\n\n'+readme_information(rows)


def check_style():
    errors = []
    for name in [*files(), *VIEWS]:
        path = Path(name)
        if not name.isascii() or any(part != part.lower() and part not in ('AGENTS.md','SKILL.md','README.md')
                                     for part in path.parts):
            errors.append(name)
        if path.suffix == '.py':
            compile((ROOT/name).read_bytes(),name,'exec')
        if path.suffix != '.md':
            continue
        source = (ROOT/name).read_text(encoding='utf8')
        if name not in VIEWS and (not path.name.startswith('seo-article-rules-v') or
                path.name in (ROOT/'skil/brand/brand-registry.md').read_text('utf8')):
            if markdown(source,lambda n,msg:print(f'Cần đọc lại {name}:{n} · {msg}'))!=source:
                errors.append(name+' (kiểm tra viết hoa, dấu câu, gạch ngang và khoảng trắng cuối dòng)')
        if source.endswith('\n'):
            errors.append(name+' (xuống dòng cuối tệp)')
        fenced = False
        frontmatter = source.startswith('---\n')
        previous_item = False
        for n, text in enumerate(source.splitlines(),1):
            if frontmatter:
                if n>1 and text=='---':
                    frontmatter = False
                continue
            item = not fenced and text.lstrip().startswith('– ')
            if not fenced and (text.lstrip().startswith('- ') or (item and previous_item)):
                errors.append(f'{name}:{n} (dấu liệt kê hoặc dòng phân cách)')
            previous_item = item
            if text.lstrip().startswith(('```','~~~')):
                fenced = not fenced
            elif not fenced and ('*' in re.sub(r'`[^`]*`','',text)
                                 or (path.name=='SKILL.md' and re.match(r'^\t* +(?:[–+]|\d+[.)])\s',text))):
                errors.append(f'{name}:{n}')
    require(not errors,'Kiểm tra tên tệp hoặc định dạng Markdown: '+', '.join(errors))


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
        data = [e['state'], e['id'], e['event'], e['at'], e['next'], ' | '.join(map(current_path,e['files']))] if e else [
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
              '', f"Lần ghi cuối: {last['summary']} → {last['next']}", '',
              f"Đã phân loại sơ bộ {len(entries):,} bài; {len(set(entries) & set(by_item))} bài có sự kiện quản trị riêng. "
              f"{sum(len(rs) for k, _, rs in indexes if k=='keywords'):,} dòng từ khóa theo nguồn.",
              '',f'[Quy trình và menu](README.md) · [SEO]({SEO}/SKILL.md) · [Cụm]({DATA}/index.md) · [Lịch sử bài](history/history.txt)',
              '', 'Trạng thái từng bản đang sửa lấy từ history/history.txt. Lô nháp cũ chỉ để đối chiếu, không thay thế trạng thái bản hiện hành.', '',
              '## Đang làm, chờ duyệt và bị chặn', '']
    current = {e['event'] for e in [*latest.values(), *by_item.values()]}
    recent = [e for e in reversed(rows) if e['event'] in current]
    status += [line(e) for e in recent if e['state'] in ('active','review','blocked')] or ['– Không có.']
    status += ['', '## Chưa làm hoặc tạm gác', '']
    status += [line(e) for e in recent if e['state'] in ('planned','hold')] or ['– Không có.']
    status += ['', '## Đã xong gần nhất', ''] + [line(e) for e in recent if e['state']=='done'][:10]
    status += ['', '## Bàn giao theo việc đang mở', '']
    for e in recent:
        if e['state'] in ('done','hold'):
            continue
        links = [f'[{Path(n).name}]({n})' for key,v in e['files'].items() for n in [current_path(key)]
                 if v and n.startswith((SEO+'/work/','reports/')) and (ROOT/presentation(n)).is_file()]
        if links:
            status.append(f"– `{e['id']}` {' '.join(e['items'])}: " + ' · '.join(links))
    body = re.sub(r'\n+(?=– )', '\n\n', '\n'.join(status))
    import sessions
    return {'status.md': presentation(body).rstrip(), 'history/history.txt':sessions.index(rows),
            DATA+'/index.md': presentation('\n'.join(idx)).rstrip(), DATA+'/content.csv':buf.getvalue()}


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


def memory(rows):
    import sessions
    active=sessions.version()
    latest=next(e for e in reversed(rows) if e['kind']=='skill')
    require(latest.get('release')==active,'Phiên bản đang dùng khác nhật ký cập nhật skill')
    stamp=datetime.fromisoformat(latest['at']).astimezone(timezone(timedelta(hours=7)))
    print(f"Bộ nhớ repo · v{active} · {stamp:%d/%m/%Y} · {latest['event']} · Nhật ký {rows[-1]['event']}")
    print('Quy tắc chung: README.md · AGENTS.md · skil/brand/brand-registry.md')
    print('Tự tăng Z, ghi ngày theo giờ Việt Nam. Chỉ tăng X hoặc Y khi chủ biên yêu cầu.')
    tasks={e['id']:e for e in rows}
    pending=[e for e in tasks.values() if e['state']=='review']
    print('Đề xuất đang chờ:',len(pending))
    for e in pending:
        if not e.get('proposal'):
            print(e['id'],'· Cần duyệt rõ ·',e['summary'])
            continue
        p=e['proposal']
        dest=current_path(p['target'])
        ok=(ROOT/dest).is_file() and digest(dest)==p['base']
        print(e['id'],dest,'·', 'Chưa áp dụng' if ok else 'Đích đã đổi, cần đối chiếu lại')
        print(e['summary'])


def skill_target(name):
    name = local(name)
    require(name.startswith('skil/') and name.endswith('/SKILL.md')
            and (ROOT/name).is_file(), 'Cần đường dẫn SKILL.md đang có trong repo.')
    return name


def compare(target, incoming):
    current = ROOT/skill_target(target)
    candidate = Path(incoming)
    texts = []
    for label, path in [('Hiện tại',current),('Đầu vào',candidate)]:
        raw = path.read_bytes()
        print(label, 'SHA-256', hashlib.sha256(raw).hexdigest())
        texts.append(raw.decode('utf-8-sig').splitlines())
    if texts[0] == texts[1]:
        print('Nội dung trùng sau khi chuẩn hóa xuống dòng và BOM.')
    else:
        for line_text in difflib.unified_diff(*texts,fromfile='hien-tai',tofile='de-xuat',lineterm=''):
            print(line_text)


def proposal(a, rows):
    name = skill_target(a.target)
    require(all(s.strip() for s in (a.before,a.after,a.reason)) and a.before!=a.after,
            'Cần nội dung cũ, nội dung mới khác nhau và căn cứ.')
    text = (ROOT/name).read_text(encoding='utf8')
    require(text.count(a.before)==1, 'Đoạn cũ phải khớp đúng một lần.')
    require(name not in differences(rows),'Ghi nhận bản đích hiện tại trước khi đề xuất.')
    code = uuid4().hex[:12]
    return dict(event=code, id='pending-'+code, kind='decision', state='review', scope='task',
                summary=f'Tạm lưu {code} · {name}: {a.reason}',
                next='Xét tin người dùng sau thông báo; chưa áp dụng.',
                files={}, items=[], proposal=dict(target=name, base=digest(name),
                                                  before=a.before, after=a.after))


def resolution(a, rows):
    task = 'pending-'+a.code
    prev = next((r for r in reversed(rows) if r['id']==task),None)
    require(prev and prev.get('proposal') and prev['state']=='review',
            'Mã không tồn tại hoặc đề xuất đã đóng.')
    event = dict(event=uuid4().hex[:12],id=task,kind='decision',state='done',scope='task',
                 summary='Đã đóng đề xuất '+a.code, next='Giữ nguyên skill.', files={},items=[])
    if a.decision=='reject':
        return event, None
    require(a.next_user_turn,'Chưa xác nhận lượt người dùng kế tiếp sau thông báo.')
    p = prev['proposal']
    name = skill_target(p['target'])
    require(digest(name)==p['base'] and name not in differences(rows),
            'Skill đã thay đổi, cần đối chiếu và trình lại.')
    old = (ROOT/name).read_bytes()
    text = old.decode('utf8').replace('\r\n','\n')
    require(text.count(p['before'])==1,'Đoạn đích không còn duy nhất.')
    new = text.replace(p['before'],p['after'],1)
    event.update(kind='skill',scope='repo',summary=f'Đã áp dụng {a.code} vào {name}.',
                 approval='Duyệt tự động: tác nhân xác nhận lượt kế tiếp không từ chối.',
                 next='Dùng phiên bản đã cập nhật.',files={name:hashlib.sha256(new.encode()).hexdigest()})
    return event, (name,old,new)


def intake(skill, source):
    errors=[]
    for label, folder in [('Skill',skill),('Mã nguồn',source)]:
        try:
            base=folder.expanduser().resolve(strict=True)
            require(base.is_dir(),'Không phải thư mục')
            if label=='Skill':
                require(base==ROOT,'Hãy chạy marketing.py tại đúng gốc skill đã chỉ định')
                for file in ('README.md','AGENTS.md',SEO+'/SKILL.md',DATA+'/index.md'):
                    require((base/file).read_text('utf8').strip(),'Tệp trống: '+file)
                import sessions
                print(f'{label}: đọc được {base} · v{sessions.version()}')
            else:
                van=base/'src/content/van'
                if base.parts[-3:]==('src','content','van'):
                    van,base=base,base.parents[2]
                package=json.loads((base/'package.json').read_text('utf-8-sig'))
                require(isinstance(package,dict),'package.json không hợp lệ')
                require((base/'astro.config.mjs').read_text('utf8').strip(),'Thiếu cấu hình Astro')
                config=(base/'src/config.yaml').read_text('utf-8-sig')
                require(re.search(r'''(?m)^[ \t]+site:\s*["']?https://nhavan\.vn/?["']?\s*(?:#.*)?$''',config),'Chưa xác minh đúng website nhavan.vn')
                require(van.is_dir(),'Thiếu src/content/van')
                files=sorted(p for p in van.iterdir() if p.suffix in ('.md','.mdx') and p.is_file() and not p.is_symlink())
                require(files,'Không tìm thấy bài Markdown')
                with files[0].open(encoding='utf-8-sig') as stream:
                    require(stream.readline().strip()=='---','Không nhận diện được khai báo bài')
                print(f"{label}: đọc được {base} · {package.get('name','Astro')} · {van} · {len(files)} bài · đã mở {files[0].name}")
        except (OSError,ValueError,RuntimeError) as exc:
            errors.append(label)
            print(f'{label}: không xác nhận được {folder}: {exc}')
    require(not errors,'Cần kiểm tra: '+', '.join(errors))


def prepare_release(rows, bump, edit, amend=None):
    event = rows[-1]
    previous = next((e['release'] for e in reversed(rows[:-1]) if 'release' in e), '1.3.1')
    x,y,z = map(int,previous.split('.'))
    version = {'patch':f'{x}.{y}.{z+1}', 'minor':f'{x}.{y+1}.0', 'major':f'{x+1}.0.0'}[bump]
    if amend:
        base=next(e for e in reversed(rows[:-1]) if e.get('release'))
        tz=timezone(timedelta(hours=7))
        require(amend==previous and 'v'+amend in event['approval'] and bump=='patch'
                and datetime.fromisoformat(base['at']).astimezone(tz).date()==datetime.fromisoformat(event['at']).astimezone(tz).date(),
                'Chỉ đính chính bản hiện hành trong ngày khi chủ biên chỉ rõ phiên bản.')
        version,bump=previous,'amend'
        event['amends']=base['event']
    event['release'] = version
    event['bump'] = bump
    prior = {k:v for row in rows[:-1] for k,v in row['files'].items()}
    changes = {}
    def stage(name, text):
        p = ROOT/name
        original = p.read_bytes() if p.exists() else None
        if original is not None:
            require(event['files'].get(name,prior.get(name))==digest(name),'Cần ghi thay đổi: '+name)
        changes[name] = (original,text)
        event['files'][name] = hashlib.sha256(text.encode()).hexdigest()
    voice = SEO+'/skills/nhavan-editorial-voice'
    prefix = voice+'/references/seo-article-rules-v'
    old,new = prefix+previous+'.md',prefix+version+'.md'
    if not amend:
        require(digest(old)==prior[old],'Giữ nguyên bản lưu trữ: '+old)
    if not (ROOT/new).exists():
        stage(new,(ROOT/old).read_text('utf8').replace('v'+previous,'v'+version,1))
    else:
        require(new in event['files'],'Cần ghi phiên bản mới: '+new)
    for name in ('skil/brand/brand-registry.md',SEO+'/SKILL.md',voice+'/SKILL.md',
                 SEO+'/agents/nhavan-editor.md',SEO+'/templates/content-brief.md'):
        if edit and edit[0]==name:
            text=edit[2]
            edit=None
            event['files'][name]=prior[name]
        else:
            text=(ROOT/name).read_text('utf8')
        text=text.replace(old,new).replace('editorial_version: "'+previous+'"','editorial_version: "'+version+'"')
        text=text.replace('Quy tắc v'+previous+' |','Quy tắc v'+version+' |')
        require(new in text or 'editorial_version: "'+version+'"' in text,'Lệch phiên bản: '+name)
        if text!=(ROOT/name).read_text('utf8'):
            stage(name,text)
    text=(ROOT/'README.md').read_text('utf8')
    date=datetime.fromisoformat(event['at']).astimezone(timezone(timedelta(hours=7)))
    key='## Lịch sử phiên bản\n'
    require(text.count(key)==1,'Thiếu mục lịch sử phiên bản')
    section=text.split(key)[1].lstrip()
    if not section.startswith('### v'+version+' '):
        heading=f"### v{version} – {date:%d/%m/%Y} – {event['id']}"
        text=text.replace(key,key+'\n'+heading+'\n\n'+markdown(event['summary'])+'\n')
    else:
        heading=section.splitlines()[0]
        title=re.sub(r'^### v[\d.]+ – (?:\d{2}/\d{2}/\d{4} – )?', '', heading)
        text=text.replace(heading,f'### v{version} – {date:%d/%m/%Y} – {title}',1)
    stage('README.md',synced_readme(text,rows))
    return changes,edit


def main():
    if sys.argv[1:2]==['session']:
        import sessions
        return sessions.main(sys.argv[2:])
    parser = argparse.ArgumentParser(description='Tiếp nhận và ghi lịch sử marketing-skill ngoại tuyến.')
    sub = parser.add_subparsers(dest='cmd',required=True)
    access=sub.add_parser('intake',help='Kiểm tra đọc hai gốc cục bộ, không mở lịch sử')
    access.add_argument('--skill',type=Path,required=True)
    access.add_argument('--source',type=Path,required=True)
    for command in ('status','memory','check','changes','rebuild'):
        sub.add_parser(command)
    c = sub.add_parser('compare')
    c.add_argument('target')
    c.add_argument('incoming')
    p = sub.add_parser('propose')
    p.add_argument('target')
    for arg in ('before','after','reason'):
        p.add_argument('--'+arg,required=True)
    d = sub.add_parser('resolve')
    d.add_argument('code')
    d.add_argument('--decision',choices=['auto','reject'],required=True)
    d.add_argument('--next-user-turn',action='store_true')
    f = sub.add_parser('find')
    f.add_argument('text')
    f.add_argument('--group',help='Tên tệp cụm, bỏ .csv')
    f.add_argument('--scope',choices=['all','articles','keywords'],default='all')
    f.add_argument('--limit',type=int,default=12)
    h = sub.add_parser('history')
    h.add_argument('--scope',choices=['repo','task','legacy'])
    for arg in ('id','item','kind','file'):
        h.add_argument('--'+arg)
    r = sub.add_parser('record')
    r.add_argument('--scope',choices=['repo','task'],default='task')
    r.add_argument('--approval',help='Xác nhận phạm vi dùng chung của người dùng')
    r.add_argument('--bump', choices=('patch','minor','major'),default='patch',
                   help='Chỉ dùng minor hoặc major khi chủ biên yêu cầu rõ trong --approval')
    r.add_argument('--amend-version',help='Đính chính trong ngày khi chủ biên chỉ rõ số phiên bản hiện hành')
    for arg in ('id','summary','next'):
        r.add_argument('--'+arg,required=True)
    r.add_argument('--kind',required=True,choices=KINDS)
    r.add_argument('--state',required=True,choices=STATES)
    for arg in ('file','removed','item'):
        r.add_argument('--'+arg,action='append',default=[])
    a = parser.parse_args()
    if a.cmd=='intake':
        return intake(a.skill,a.source)
    if a.cmd=='compare':
        return compare(a.target,a.incoming)
    if a.cmd == 'find':
        return find(a)
    if a.cmd=='memory':
        return memory(events())
    if a.cmd == 'status':
        text = (ROOT/'status.md').read_text(encoding='utf-8')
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
                    and (not a.kind or a.kind==e['kind']) and (not a.scope or a.scope==e.get('scope','legacy'))
                    and (not a.file or any(current_path(a.file.replace('\\','/')).lower()==current_path(n).lower() for n in e['files']))):
                print(e['at'],e['event'],e.get('scope','legacy'),e.get('approval',''),line(e),', '.join(e['files']))
                if 'proposal' in e:
                    print(json.dumps(e['proposal'],ensure_ascii=False))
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
        text=(ROOT/'README.md').read_text('utf8')
        require(text==synced_readme(text,rows),'Thông tin cuối README chưa đồng bộ')
        import sessions
        active=sessions.version()
        require(active==next(e.get('release') for e in reversed(rows) if e['kind']=='skill') and
                text.split('## Lịch sử phiên bản\n')[-1].lstrip().startswith('### v'+active+' '),
                'Lệch phiên bản README, registry hoặc nhật ký')
        for entry in rows:
            if entry.get('release'):
                date=datetime.fromisoformat(entry['at']).astimezone(timezone(timedelta(hours=7)))
                prefix=f"### v{entry['release']} – {date:%d/%m/%Y} – "
                require(text.count(prefix)==1,'Sai ngày hoặc thiếu mục lịch sử: '+prefix)
        check_style()
        import sessions
        sessions.check(rows)
        print('OK · nhật ký, dữ liệu và bản xem khớp.')
        return
    lock = ROOT/'history/.write.tmp'
    lock.parent.mkdir(exist_ok=True)
    with lock.open('x',encoding='utf8') as f:
        f.write(str(os.getpid()))
    try:
        rows = events() if (ROOT/LOG).exists() else []
        edit = None
        if a.cmd=='propose':
            e = proposal(a,rows)
        if a.cmd=='resolve':
            e,edit = resolution(a,rows)
        if a.cmd=='record':
            require(not a.id.startswith('pending-'),'Mã pending- dành cho propose/resolve.')
            require(re.fullmatch('[a-z0-9][a-z0-9-]*',a.id),'Mã việc cần dùng kebab-case')
            require(all(x.strip() and '\n' not in x for x in [a.summary,a.next]),'Cần nội dung và bước tiếp theo trên một dòng')
            names = [local(n) for n in a.file]
            removed = [local(n) for n in a.removed]
            require(all(not (ROOT/n).exists() or (
                any(new.lower()==n.lower() and new!=n for new in names)
                and Path(n).name not in os.listdir((ROOT/n).parent))
                for n in removed),'Tệp chưa bị loại')
            require(a.kind not in ('skill','draft','report') or names or removed,'Thiếu tệp bằng chứng')
            require(a.kind!='skill' or a.scope=='repo','Cần xác nhận phạm vi repo trước khi cập nhật skill.')
            require(a.scope!='repo' or (a.approval or '').strip(),'Thiếu xác nhận dùng chung --approval.')
            require(a.kind!='qa' or a.state!='done' or any(n.startswith('reports/') for n in names),'QA hoàn tất cần có tệp báo cáo')
            entries,_ = catalog()
            for slug in a.item:
                require(slug in entries, 'Slug chưa phân loại: '+slug)
            hashes = {n:digest(n) for n in names}
            hashes.update({n:None for n in removed})
            previous = {n:v for row in rows for n,v in row['files'].items()}
            for name,value in hashes.items():
                rule = (Path(name).name in ('AGENTS.md','SKILL.md','README.md') or
                        name in ('marketing.py','sessions.py') or
                        name.startswith(('skil/brand/', SEO+'/agents/', SEO+'/skills/',
                                         SEO+'/scripts/', SEO+'/templates/')))
                if rule and not name.startswith('reports/') and previous.get(name)!=value:
                    require(a.kind=='skill','Thay đổi quy tắc cần --kind skill và xác nhận dùng chung: '+name)
            e = dict(event=uuid4().hex[:12],at=datetime.now(timezone.utc).isoformat(timespec='seconds'),
                     id=a.id,kind=a.kind,state=a.state,summary=a.summary,next=a.next,scope=a.scope,
                     items=list(dict.fromkeys(a.item)),files=hashes)
            if a.scope=='repo':
                e['approval']=a.approval.strip()
        if a.cmd!='rebuild':
            e['at']=datetime.now(timezone.utc).isoformat(timespec='seconds')
            rows.append(e)
        updates = {}
        if a.cmd!='rebuild' and e['kind']=='skill':
            updates,edit=prepare_release(rows,getattr(a,'bump','patch'),edit,getattr(a,'amend_version',None))
        views = render(rows)
        if a.cmd!='rebuild':
            old = (ROOT/LOG).read_text(encoding='utf8') if rows[:-1] else ''
            if old and not old.endswith('\n'):
                old += '\n'
            try:
                for name,(_,text) in updates.items():
                    replace(name,text)
                if edit:
                    replace(edit[0],edit[2])
                if updates:
                    import sessions
                    require(sessions.version()==e['release'],'Sai phiên bản vận hành')
                    check_style()
                replace(LOG,old+json.dumps(e,ensure_ascii=False)+'\n')
            except Exception:
                for name,(original,_) in updates.items():
                    if original is None:
                        (ROOT/name).unlink(missing_ok=True)
                    else:
                        (ROOT/name).write_bytes(original)
                if edit:
                    (ROOT/edit[0]).write_bytes(edit[1])
                raise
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
    except (ValueError, OSError, KeyError, csv.Error, SyntaxError) as exc:
        sys.exit('Lỗi: '+str(exc))
