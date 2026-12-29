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


def markdown(text):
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
            lines[i] = capitalize(line)
    return '\n'.join(lines)
