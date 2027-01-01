import argparse
from collections import Counter
from datetime import datetime
import json
from pathlib import Path
import re
import sys
import unicodedata
from urllib.parse import urlsplit
from editorial_case import capitalize, number_issues, sentence_issue

FLAG = "[CẦN KIỂM CHỨNG]"
ALLOW = set("SEO ADN AI".split())
WORD = re.compile(r"[^\W_]+(?:[.,](?=\d)\d+)*", re.UNICODE)
UPPER = "A-ZĐÀÁÂÃÈÉÊÌÍÒÓÔÕÙÚÝĂĨŨƠƯ" + "".join(chr(i) for i in range(0x1EA0, 0x1EFA, 2))
ABBR = re.compile(rf"(?<!\w)(?:[{UPPER}]{{2,}}(?:\.[{UPPER}]+)*|H[1-6]|"
                  r"(?:[A-ZĐ]\.){2,}|ThS|Tp|v\.v\.?|v\.d\.?|đ/c|ko|khg|đc|t\.p\.)(?!\w)")
TAG = re.compile(r"""</?[A-Za-z][\w:.-]*(?:\s+(?:"[^"]*"|'[^']*'|\{[^{}]*\}|[^"'<>])*)?/?>""")
IMAGE = re.compile(r"""!\[[^\]]*\]\(\s*<?([^\s)>]+)|<(?:img|Image)\b[^>]*?\bsrc\s*=\s*\{?\s*["']([^"']+)""", re.I)
INLINE = re.compile(r"(`+)(.+?)\1")
LINK = re.compile(r"\[([^\]]+)\]\([^)\n]*\)")
URL = re.compile(r"""(?:https?://|www\.)[^\s<>]+""", re.I)
FILE_PATH = re.compile(r"(?<!\w)(?:[A-Za-z]:[\\/]|\.{0,2}[\\/]|[\w.-]+[\\/])(?:[\w.-]+[\\/])*[\w.-]+")


def scalar(value):
    if value.startswith('"'):
        data, end = json.JSONDecoder().raw_decode(value)
        if value[end:].strip() and not value[end:].lstrip().startswith("#"):
            raise ValueError("sau chuỗi có ký tự thừa")
        return data
    if value.startswith("'"):
        match = re.fullmatch(r"'((?:[^']|'')*)'(?:\s+#.*)?", value)
        if not match:
            raise ValueError("dấu nháy đơn không khớp")
        return match[1].replace("''", "'")
    value = re.split(r"\s+#", value, maxsplit=1)[0].strip()
    if not value or value[0] in "[{&*!|>@`" or ": " in value or value.endswith(":"):
        raise ValueError("giá trị YAML trống, sai hoặc ngoài tập hỗ trợ")
    return value


def tag_item(row):
    match = re.fullmatch(r"  - (\S.*)", row)
    if not match:
        raise ValueError("mỗi thẻ cần hai khoảng trắng, dấu - và một khoảng trắng")
    raw = match[1]
    value = scalar(raw)
    if not value.strip() or raw.startswith(("#", "- ", "? ")) or raw == "-":
        raise ValueError("thẻ rỗng hoặc lồng danh sách")
    if raw[0] not in "\"'" and (value.lower() in {"true", "false", "null", "~"}
                               or re.fullmatch(r"[+-]?\d+(\.\d+)?", value)):
        raise ValueError("giá trị thẻ phải là chuỗi")
    return value


def frontmatter(lines, issue, image):
    fields = {}
    if not lines or lines[0].strip() != "---":
        issue(1, "thiếu YAML frontmatter")
        return fields, 0
    end = next((i for i in range(1, len(lines)) if lines[i].strip() == "---"), None)
    if end is None:
        issue(1, "thiếu dấu đóng YAML")
        return fields, len(lines)
    parent = None
    child_indent = None
    for n, row in enumerate(lines[1:end], 2):
        if not row.strip() or row.lstrip().startswith("#"):
            continue
        if parent == "tags" and (row[0].isspace() or row.startswith("-")):
            try:
                fields["tags"].append(tag_item(row))
            except ValueError as exc:
                issue(n, f"tags: {exc}")
            continue
        match = re.fullmatch(r"( *)([\w-]+):(?:\s+(.*))?", row)
        if not match:
            issue(n, "YAML sai cú pháp hoặc ngoài tập hỗ trợ")
            continue
        indent, key, raw = match.groups()
        raw = (raw or "").strip()
        if indent:
            if parent != "metadata" or key not in ("canonical", "noindex", "nofollow"):
                issue(n, "YAML thụt lề hoặc khóa con sai")
                continue
            if child_indent and child_indent != indent:
                issue(n, "YAML metadata không thẳng hàng")
            child_indent = indent
            key = "metadata." + key
        else:
            parent = key
        if key in fields:
            issue(n, f"YAML lặp {key}")
        fields[key] = ""
        try:
            if key == "tags":
                fields[key] = []
                if raw:
                    issue(n, "tags: dùng danh sách YAML nhiều dòng, không đặt thẻ cùng dòng với khóa")
                elif n >= end or not lines[n].startswith("  - "):
                    issue(n, "tags: cần ít nhất một dòng thẻ ngay dưới khóa")
                continue
            if key == "metadata":
                if raw not in ("", "{}"):
                    issue(n, "metadata cần object YAML dạng khối")
                if not raw and (n >= end or not lines[n].startswith(" ")):
                    issue(n, "metadata trống")
                continue
            value = scalar(raw)
            fields[key] = value
            norm = key.lower().replace("_", "").replace("-", "")
            if norm in ('title','description','metatitle','metadescription','seotitle','seodescription'):
                if re.search(r'''[:()"'“”‘’]''',value):
                    issue(n, "Giá trị meta chứa dấu hai chấm, ngoặc hoặc dấu nháy")
                if re.search(r"(?<!^)(?<! )–|–(?! )",re.sub(r'(?<=[^\W\d_])–(?=\w)', '', URL.sub('',value))):
                    issue(n, "Cần khoảng trắng quanh –")
                if re.search(r'[-‐‑—]|&#(?:8209|x2011);', URL.sub('',value), re.I):
                    issue(n, "Dùng gạch dài – ở chữ hiển thị")
            if norm in ('qa','qastatus','qastate','status','workstate','sessionid','tracking','history'):
                issue(n,'Trạng thái chỉ lưu trong history')
            if key == "pubDatetime":
                datetime.fromisoformat(value.replace("Z", "+00:00"))
            elif key in ("metadata.noindex", "metadata.nofollow"):
                if raw.split()[0] not in ("true", "false"):
                    issue(n, f"{key} cần boolean")
            elif key == "image":
                image(n, value)
            elif norm in ("title", "metatitle", "seotitle"):
                if not value.strip() or len(value) > 46:
                    issue(n, f"Meta Title {len(value)} ký tự, cần 1 – 46")
            elif norm in ("description", "metadescription", "seodescription"):
                if not 150 <= len(value) <= 160:
                    issue(n, f"Meta Description {len(value)} ký tự, cần 150–160")
            if key != "pubDatetime" and not key.startswith("metadata.") and (
                    raw.lower() in ("true", "false", "null", "~") or re.fullmatch(r"[-+]?\d+(\.\d+)?", raw)):
                issue(n, f"{key} cần chuỗi YAML")
        except ValueError as exc:
            issue(n, f"{key}: {exc}")
    for key in ("pubDatetime", "title","description"):
        if key not in fields:
            issue(1, f"thiếu {key}")
    return fields, end + 1


def numeric_notes(text, start, refs, issue):
    """Find orphan prose references without editing literals or numerical data."""
    for n, row in enumerate(text.splitlines(), start + 1):
        row = re.sub(r"!?\[[^]\n]*\]\([^)]+\)", " ", TAG.sub(" ", row))
        row = URL.sub(" ", row)
        for m in re.finditer(r"(?<![\\!])\[(\^?\d+)\]", row):
            left, right = row[:m.start()], row[m.end():]
            if m[1] in refs or (not left.strip() and right.startswith(":")):
                continue
            label = re.match(r"\[([^]]*)\]", right)
            if label and (label[1] or m[1]).casefold() in refs:
                continue
            if not m[1].startswith("^"):
                if (not re.search(r"[^\W\d_]", row) or
                    (re.search(r"(?:^|[\s(])\w+$", left) and re.match(r"\s*[=+*/]", right))):
                    continue
                if left.endswith("]") and not re.search(r"\[\d+\]$", left):
                    continue
            issue(n, f"Kiểm tra chú thích số không có đích: {m[0]}", not m[1].startswith("^"))


def prose(lines, start, image, issue):
    clean, fence = [], None
    for n, line in enumerate(lines[start:], start + 1):
        if fence:
            if re.fullmatch(r"\s*" + fence + r"\s*", line):
                fence = None
            line = ""
        else:
            mark = re.match(r"^ {0,3}(`{3,}|~{3,})", line)
            if mark:
                fence = mark[1][0] + "{%d,}" % len(mark[1])
                line = ""
            elif line.startswith(("    ", "\t")):
                line = ""
        clean.append(INLINE.sub(" ", line))
    text = "\n".join(clean)

    def mask(match):
        return " " + "\n" * match[0].count("\n")

    text = re.sub(r"<!--.*?-->|<(script|style|pre|code)\b[^>]*>.*?</\1>", mask, text, flags=re.S | re.I)
    for match in IMAGE.finditer(text):
        image(start + 1 + text.count("\n", 0, match.start()), match[1] or match[2])
    refs = {m[1].casefold(): m[2] for m in re.finditer(r"(?m)^ {0,3}\[([^]]+)\]:\s*<?([^\s>]+)", text)}
    numeric_notes(text, start, refs, issue)
    for match in re.finditer(r"!\[([^]]*)\]\[([^]]*)\]", text):
        image(start + 1 + text.count("\n", 0, match.start()),
              refs.get((match[2] or match[1]).casefold(), ""))
    for match in re.finditer(r'''(?i)<a\b[^>]*?\bhref\s*=\s*["']([^"']+)|<((?:https?:)?//[^>]+)>''',text):
        target=match[1] or match[2]
        if re.match(r'(?i)(?:https?:)?//',target) and urlsplit(target).netloc.lower()!='nhavan.vn':
            issue(start+1+text.count('\n',0,match.start()),"Liên kết ngoài trong HTML hoặc autolink")
    text = TAG.sub(mask, text)
    text = re.sub(r"\{[^{}]*\}", mask, text)
    references = False
    for n, line in enumerate(text.split("\n"), start + 1):
        if re.match(r"^#{1,6} |^_.*\._$", line):
            references = bool(re.fullmatch(r"(?:#{1,6} |_)Tài liệu tham khảo(?:\._)?", line))
        # Multiple authors plus a research consortium can exceed 180 characters.
        apa = references and re.match(r"^[^#|\n]{2,1024}?\. \((?:\d{4}[a-z]?|n\.d\.(?:[–-][a-z])?)(?:, [^()]+)?\)\. \S", line)
        if apa:
            if not line.endswith(('.', '._', '?_', '!_')) or re.search(r'_[.,;:!?]',line):
                issue(n, "Kiểm tra dấu kết thúc và dấu câu trong vùng nhấn APA")
            if re.search(r'[-‐‑—]', URL.sub('',line)):
                issue(n, "Dùng gạch dài – trong chữ hiển thị của thư mục")
            if not re.search(r"\S\s+\S",line[apa.end()-1:]):
                issue(n, "Kiểm tra nhan đề và xuất xứ APA", True)
            if re.search(r"\bet al\.",line):
                issue(n, "Đối chiếu danh sách tác giả APA", True)
            if FLAG in line or re.search(r"\*\*|__|\[(?:QA|PASS|BLOCKED)|qa-required|qa-passed", line):
                issue(n, "Kiểm tra dấu nhấn và cờ nội bộ trong thư mục")
            if not re.search(r"\]\(|<[^>]+>|https?://(?!doi\.org/)",line):
                continue
        elif references and line.strip() and not line.startswith(('image:', '#')):
            issue(n, "Kiểm tra mẫu APA: Tác giả. (Năm). Nhan đề. Nguồn.", True)
        line = re.sub(r"!\[[^]]*\](?:\([^)]*\)|\[[^]]*\])", " ", line)
        if re.match(r'^\s*\[[^]]+\]:',line):
            continue
        targets=[refs.get((m[2] or m[1]).casefold(),'') for m in re.finditer(r'\[([^]]+)\](?:\[([^]]*)\])?(?!\()',line)]
        targets.extend(m[1] for m in re.finditer(r'(?i)((?:https?:)?//[^\s<>)]+|www\.[^\s<>)]+)',line))
        for target in targets:
            if re.match(r'(?i)(?:https?:)?//|www\.',target) and urlsplit(target).netloc.lower()!='nhavan.vn':
                if not (line.lstrip().startswith('image: ') and target.startswith('https://nhavan.org/')):
                    issue(n,'Không chèn URL ngoài vào văn xuôi')
        if line.startswith('image: '):
            image(n,line[7:].strip())
            continue
        line = LINK.sub(r"\1", line)
        line = FILE_PATH.sub(" ", URL.sub(" ", line))
        yield n, line


NOTE_YEAR = r"\d{1,4}\??(?: (?:TCN|SCN))?"
NOTE_DATE = rf"{NOTE_YEAR}(?: – {NOTE_YEAR})?"
NOTE_AUTHOR = r"[A-ZÀ-ỸĐ][^\d_()[\]\n:;!?]{0,145}"
FIRST_NOTE = re.compile(
    rf"(?:(?P<work>_[^_\n]+_) \((?P<book>{NOTE_DATE}|{NOTE_AUTHOR}(?:, {NOTE_DATE})?)\)"
    rf"|(?P<person>[^\W\d_][\w’'–]*) \((?P<life>{NOTE_DATE})\))"
)


def heading_audit(rows, issue, pillar=False):
    # H1 do giao diện dựng từ title. Tính theo cây, không cộng nhan đề.
    root = dict(level=1, line=1, title="H1", words=0, lead=0, children=0)
    stack, nodes = [root], [root]
    last_content = max((n for n, line in rows if re.match(r"^##\s+", line)
                        and not re.fullmatch(r"## (?:Tài liệu (?:tham khảo|đọc thêm)|Về (?:dự án|nghiên cứu|sổ tay)(?: .*)?|Đọc tiếp(?: .*)?)", line)), default=0)
    for n, line in rows:
        m = re.match(r"^ {0,3}(#{1,6})\s+(.+)", line)
        if m:
            level, title = len(m[1]), m[2].strip()
            if level > 4:
                issue(n, "Đề mục nội dung chỉ dùng H2 đến H4")
            if level == 2 and n > last_content:
                break
            if level == 1:
                root["line"] = n
                continue
            while stack[-1]["level"] >= level:
                stack.pop()
            stack[-1]["children"] += 1
            node = dict(level=level, line=n, title=title, words=0, lead=0, children=0)
            nodes.append(node)
            stack.append(node)
        elif not line.startswith("image:"):
            count = sum(bool(re.search(r"[^\W_]", w)) for w in line.split())
            for node in stack:
                node["words"] += count
            if not stack[-1]["children"] and not re.match(r"^\s*(?:\||[–*+-] )", line) and not line.endswith(":"):
                stack[-1]["lead"] += count
    for node in nodes:
        n, level = node["line"], node["level"]
        if node["children"] == 1:
            issue(n, f"H{level} chỉ có một heading con")
        minimum = 200 if pillar and level == 2 else 150
        if node["children"] and node["lead"] < minimum:
            issue(n, f"H{level} có {node['lead']} chữ dẫn trước mục con, cần ít nhất {minimum}")
        if level > 1 and node["words"] < 450:
            issue(n, f"H{level} có {node['words']} chữ, xét mạch ý trước khi gộp hoặc làm giàu mục", True)
    return nodes


def inspect(path, args):
    content = path.read_text(encoding="utf-8-sig")
    lines = unicodedata.normalize("NFC", content).splitlines()
    counts, examples = Counter(), []

    def issue(n, message, warn=False):
        level = "W" if warn else "E"
        counts[level] += 1
        if level == "E" or len(examples) < getattr(args, "max_examples", 30):
            examples.append(f"  {level} L{n}: {message[:150]}")

    if content.endswith(("\n", "\r", " ", "\t")):
        issue(len(lines), "Không để khoảng trắng, CR hoặc LF sau ký tự cuối bài")

    def image(n, url):
        try:
            parsed = urlsplit(url)
            ok = parsed.scheme == "https" and parsed.netloc.lower() == "nhavan.org" and parsed.path.strip("/")
        except ValueError:
            ok = False
        if not ok:
            issue(n, "ảnh cần https://nhavan.org/ và đường dẫn hợp lệ")

    fields, start = frontmatter(lines, issue, image)
    for n, row in enumerate(lines, 1):
        if row.rstrip() != row:
            issue(n, "khoảng trắng cuối dòng")
    total, flags, h1 = 0, 0, 0
    for n, row in enumerate(lines[:start], 1):
        if FLAG in row:
            flags += row.count(FLAG)
            issue(n, FLAG)
    previous = 1 if fields.get("title") else 0
    sections, body = [], []
    h2 = h3 = None
    visible = list(prose(lines, start, image, issue))
    heading_audit(visible, issue, args.mode == "pillar-academic")
    seen_notes = set()
    for n, line in visible:
        if re.fullmatch(r"\s*\|(?:\s*:?-{3,}:?\s*\|){2,}\s*", line):
            continue
        if capitalize(line) != line:
            # Giữ cách xuống dòng và chữ thường khi trích thơ liên tiếp.
            verse = all(1 <= j <= len(lines) and re.fullmatch(r"_[^_]{1,120}_", lines[j-1])
                        for j in (n-2, n, n+2))
            literary = verse or (re.fullmatch(r"tuyen-tap-van-\d{4}", path.stem)
                                 and line[:1].islower())
            issue(n, "Đối chiếu chữ thường trong nguyên tác" if literary else
                  "Viết hoa chữ đầu tiên sau dấu hai chấm", bool(literary))
        for finding in number_issues(line):
            issue(n, finding, True)
        if sentence_issue(INLINE.sub('~', lines[n-1])):
            issue(n, 'Kiểm tra chữ đầu câu và tên riêng', True)
        if re.search(r'[—‐‑]|&#(?:8209|x2011);', line, re.I):
            issue(n, "Dùng gạch ngang – trong văn xuôi")
        if FLAG in line:
            flags += line.count(FLAG)
            issue(n, FLAG)
            line = line.replace(FLAG, "")
        if not line.strip() or re.fullmatch(r"\s*([-*_])(?:\s*\1){2,}\s*", line):
            continue
        heading = re.match(r"^ {0,3}(#{1,6})\s+(.+)", line)
        if heading:
            level, line = len(heading[1]), heading[2]
            if level > previous + 1:
                issue(n, f"heading nhảy H{previous} → H{level}")
            previous = level
            if level == 1:
                h1 += 1
                h2 = h3 = None
                if h1 > 1:
                    issue(n, "nhiều H1")
                elif fields.get("title"):
                    issue(n, "kiểm tra trùng H1 do Hero", True)
            elif level in (2, 3):
                section = {"level": level, "line": n, "words": 0, "children": 0}
                sections.append(section)
                if level == 2:
                    h2, h3 = section, None
                else:
                    h3 = section
                    if h2:
                        h2["children"] += 1
            words = WORD.findall(line)
            if len(words) >= 4 and sum(w.istitle() for w in words) >= .75 * len(words):
                issue(n, "có thể Title Case; kiểm tra tên riêng", True)
        else:
            words = WORD.findall(line)
            total += len(words)
            body.extend(w.casefold() for w in words)
            for section in (h2, h3):
                if section:
                    section["words"] += len(words)
        line = re.sub(r"^\s*-\s+", "", line)
        if "..." in line:
            issue(n, "dùng … thay ...")
        if "-" in line:
            issue(n, "kiểm tra - hoặc --, dùng – trong văn xuôi")
        # L'Avare, l'art và One’s Own: Dấu lược âm trong từ không mở hoặc đóng lời dẫn.
        unquoted = re.sub(r"(?<=[^\W\d_])['’](?=[^\W\d_])", "", line)
        unquoted = re.sub(r"\bMothers['’] Union\b", "Mothers Union", unquoted)
        unquoted = re.sub(r"√\([a-zA-Z0-9²³]+(?:\s*[+−×÷]\s*[a-zA-Z0-9²³]+)+\)", "√", unquoted)
        for note in FIRST_NOTE.finditer(line):
            identity = (("work", note["work"].casefold()) if note["work"] else
                        (note["person"].casefold(), note["life"].casefold()))
            if identity in seen_notes:
                issue(n, "Đối chiếu ghi chú tác giả hoặc tác phẩm có thể lặp", True)
            seen_notes.add(identity)
        unquoted = FIRST_NOTE.sub(lambda m:m["work"] or m["person"], unquoted)
        if re.search(r'''[()"'“”‘’]''',unquoted):
            issue(n, 'Không dùng ngoặc hoặc dấu nháy trong văn xuôi')
        if re.search(r'(?<!^)(?<! )–|–(?! )| –  |  –',re.sub(r'(?<=[^\W\d_])–(?=\w)', '', line)):
            issue(n,'Gạch ngang cần một khoảng trắng mỗi phía, trừ đầu câu')
        if re.search(r'\*\*|__|(?<!\*)\*[^*\n]+\*',line):
            issue(n,'Chỉ nhấn bằng _…_')
        if re.search(r'\[(?:QA[- :\]]|PASS\]|BLOCKED\]|REVISE\])|(?:qa-required|qa-passed)\b',line,re.I):
            issue(n,'Không đưa trạng thái vào bài')
        if re.search(r"(?<!\w)_[^_\n]+_[.,;:!?…]", line):
            issue(n, "đưa dấu câu vào trong _…_")
        without_centuries = re.sub(r"(?i:thế k[ỷỉ])\s+[IVXLCDM]+\b", "", line)
        for token in sorted(set(ABBR.findall(without_centuries)) - ALLOW):
            issue(n, f"kiểm tra thuật ngữ có thông dụng: {token}", True)
    mode = args.mode
    if mode == "auto":
        mode = "refresh-existing"
    if mode == "pillar-academic":
        if total < 5000:
            issue(1, "pillar dưới 5.000 chữ; xem xét bổ sung chứng cứ", True)
        major = [s for s in sections if s["level"] == 2]
        if len(major) < 5:
            issue(1, "pillar cần ít nhất 5 H2", True)
        for i, s in enumerate(major):
            edge = i in (0, len(major) - 1)
            if (edge and s["children"]) or (not edge and s["children"] < 3):
                issue(s["line"], "số H3 chưa đúng khung pillar", True)
    density = ""
    if args.keyword:
        phrase = " ".join(WORD.findall(unicodedata.normalize("NFC", args.keyword).casefold()))
        hits = len(re.findall(r"(?<!\S)" + re.escape(phrase) + r"(?!\S)", " ".join(body)))
        rate = hits * 100 / total if total else 0
        density = f" · cụm chính {hits}/{total} ({rate:.2f}%)"
        if rate > 2:
            issue(1, "cụm chính vượt 2%, xem lại tính tự nhiên", True)
    summary = (f"{path} · {mode} · {total} chữ · cờ {flags}{density}"
               f" · E={counts['E']} W={counts['W']}")
    if sections:
        summary += "\n  Chữ (H2 gồm H3): " + " ".join(
            f"H{s['level']}@{s['line']}={s['words']}" for s in sections)
    return summary, examples, counts


def main():
    parser = argparse.ArgumentParser(
        description="Kiểm tra .md/.mdx Astro van, chỉ đọc. YAML đơn giản, không thay thế build.",
        epilog="0: không lỗi (W cần xem); 1: lỗi E; 2: đầu vào hoặc đọc tệp lỗi. "
               "Đếm chữ thân bài, loại heading và mã. Auto ưu tiên bài hiện có.")
    parser.add_argument("path", type=Path, nargs="+", help="Tệp hoặc thư mục (quét đệ quy)")
    parser.add_argument("--mode", choices=["pillar-academic", "refresh-existing", "auto"], default="auto")
    parser.add_argument("--keyword", help="Cụm chính, không phân biệt hoa thường, không tính biến thể")
    args = parser.parse_args()
    if args.keyword is not None and not WORD.search(args.keyword):
        parser.error("từ khóa cần có chữ hoặc số")
    files = set()
    for root in args.path:
        candidates = root.rglob("*") if root.is_dir() else [root]
        found = {p for p in candidates if p.is_file() and p.suffix.lower() in (".md", ".mdx")}
        if not found:
            parser.error(f"không có bài .md/.mdx: {root}")
        files.update(found)
    reports, details, totals = [], [], Counter()
    for path in sorted(files):
        summary, samples, counts = inspect(path, args)
        totals.update(counts)
        if len(reports) < 15:
            reports.append(summary)
            details.append(samples)
    rows = [row for report in reports for row in report.splitlines()]
    if len(files) > len(reports):
        rows.append(f"Còn {len(files)-len(reports)} bài đã quét; chia lô để xem chi tiết.")
    for i in range(30):
        for j, samples in enumerate(details):
            if i < len(samples) and len(rows) < 47:
                rows.append(f"[{j+1}]{samples[i]}")
    count = totals["E"] + totals["W"]
    shown = sum(row.startswith("[") for row in rows)
    rows.append(f"{len(files)} bài · {totals['E']} lỗi · {totals['W']} cảnh báo · "
                f"{max(0, count-shown)} ghi chú ẩn. [n] = bài thứ n.")
    print("\n".join(rows))
    return int(bool(totals["E"]))


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    try:
        sys.exit(main())
    except (OSError, UnicodeError) as exc:
        print(f"Lỗi đọc: {exc}", file=sys.stderr)
        sys.exit(2)
