"""Chuẩn hóa chữ sau dấu hai chấm trong phần trình bày Markdown."""
import re

TOKEN = re.compile(
    r"`+[^`\n]*`+|<!--.*?-->|<[^>\n]+>|\]\([^)\n]*\)|"
    r"(?:https?://|www\.|mailto:)\S+|[\w.+-]+@[\w.-]+|"
    r"(?:[A-Za-z]:[\\/]|(?:[\w.-]+/)+)[^\s`]*|"
    r"[\w-]+\.[\w-]+(?:\.[\w-]+)*\b|"
    r"(?P<lead>:(?:[ \t]*[“‘\"'«(_*\[])*[ \t]*)(?P<letter>[^\W\d_])")


def capitalize(text):
    def convert(match):
        if not match['letter']:
            return match[0]
        word = text[match.start('letter'):].split(maxsplit=1)[0]
        if re.match(r'(?:https?://|mailto:|www\.|[\w.+-]+@|[\w.-]+[/\\]|[\w-]+\.\w|[\w-]+_[\w-]+)', word):
            return match[0]
        return match['lead'] + match['letter'].upper()
    return TOKEN.sub(convert, text)


NUMBER = r'(?:một|hai|ba|bốn|năm|sáu|bảy|tám|chín|mười)'
QUANTITY = re.compile(
    rf'\b(?:{NUMBER} (?:trăm|mươi|nghìn|ngàn|triệu|tỷ|phần trăm)|'
    rf'mười (?:một|hai|ba|bốn|lăm|sáu|bảy|tám|chín)|ba bảy|\d+ phần trăm)\b', re.I)
CENTURY = re.compile(rf'\bthế k[ỷỉ]\s+(?:\d+|{NUMBER})\b',re.I)
ORDINAL = re.compile(r'\bthứ\s+\d+\b',re.I)
INLINE = re.compile(r'`+[^`\n]*`+|<!--.*?-->|<[^>\n]+>|\]\([^)\n]*\)|(?:https?://|mailto:|www\.)\S+|(?:\bL|:)\d+(?:[–,]\d+)+')


def number_issues(text):
    if CENTURY.search(text):
        yield 'Viết thế kỷ bằng số La Mã'
    if ORDINAL.search(text):
        yield 'Viết số thứ tự bằng chữ'
    if QUANTITY.search(text) and not CENTURY.search(text):
        yield 'Kiểm tra số đếm, năm hoặc tỷ lệ cần viết bằng chữ số'


def sentence_issue(text):
    for m in re.finditer(r'(?:^|(?<=[.!?])\s+)(?:#{1,6}\s+|–\s+)?[_“"]?([^\W\d_])([\w/@-]*(?:\.\w+)*)',text):
        if m[1].islower() and not re.search(r'[-./@_]',m[2]):
            return True
    return False


def format_line(line):
    keep = []
    def protect(match):
        keep.append(match[0])
        return f'\ue000{len(keep)-1}\ue001'
    text = INLINE.sub(protect,line)
    text = re.sub(r'“([^“”\n]+)”|"([^"\n]+)"',lambda m:'_'+(m[1] or m[2])+'_',text)
    text = re.sub(r'(?<!\w)_([^_\n]+)_([.,;:!?…]+)',r'_\1\2_',text)
    text = re.sub(r'(?<=\s)--?(?=\s)|—','–',text.replace('...','…'))
    text = re.sub(r'(?<![\w:/-])(\d+)[–-](\d+)(?![\w/-])',r'\1 – \2',text)
    text = re.sub(r'\ue000(\d+)\ue001',lambda m:keep[int(m[1])],text)
    return capitalize(text).rstrip()


def markdown(text, report=None):
    lines = text.split('\n')
    yaml = lines[0] == '---'
    fence = None
    for i, line in enumerate(lines):
        if yaml:
            if i and line == '---':
                yaml = False
            continue
        mark = re.match(r'^\s*(`{3,}|~{3,})', line)
        if mark and not fence:
            fence = mark[1]
        elif fence:
            if line.strip().startswith(fence):
                fence = None
        elif not re.match(r'^\s*\[[^]]+\]:|^image: ', line):
            if report:
                prose=INLINE.sub('~',line)
                for finding in number_issues(prose):
                    report(i+1,finding)
                if sentence_issue(prose):
                    report(i+1,'Kiểm tra chữ đầu câu và tên riêng')
                if line.startswith('#'):
                    words=re.findall(r'[^\W\d_]+',prose)
                    if len(words)>=4 and sum(w.istitle() for w in words)>=.75*len(words):
                        report(i+1,'Kiểm tra tiêu đề viết hoa từng chữ, giữ tên riêng')
            lines[i] = format_line(line)
    return '\n'.join(lines)
