"""Ghi bằng chứng Planner cục bộ. Không kết nối Google hoặc gửi truy vấn."""
import argparse
import csv
from datetime import datetime, timedelta, timezone
import io
from pathlib import Path
import re
import time

HOME = Path(__file__).resolve().parents[3] / 'data/seo/google keyword planner'
VN = timezone(timedelta(hours=7))
FIELDS = ['ngay_tra_vn', 'thi_truong', 'ngon_ngu', 'mang', 'ky', 'truy_van',
          'hang_google', 'trung_binh_thang', 'trang_thai', 'nguon', 'bang_chung']


def terms_of(value):
    terms = list(dict.fromkeys(t.strip() for t in value.split(',') if t.strip()))
    if not terms or any(c in value for c in '|\r\n'):
        raise ValueError('Cần các từ khóa cách nhau bằng dấu phẩy, không có | hoặc xuống dòng.')
    return terms


def archive(terms, payload, folder=HOME):
    terms = terms_of(', '.join(terms))
    if not payload.strip():
        raise ValueError('Không có dữ liệu Planner.')
    folder.mkdir(parents=True, exist_ok=True)
    while True:
        path = folder / (datetime.now(VN).strftime('%Y%m%d-%H%M%S') + '.csv')
        try:
            stream = path.open('xb')
            break
        except FileExistsError:
            time.sleep(0.15)
    try:
        with stream:
            stream.write(payload)
        if path.read_bytes() != payload:
            raise OSError('Sai dữ liệu sau khi lưu.')
        with (folder / 'truy-van.txt').open('a', encoding='utf-8', newline='') as index:
            index.write(', '.join(terms) + ' | ' + path.name + '\n')
    except BaseException:
        path.unlink(missing_ok=True)
        raise
    return path


def save_rows(rows, folder=HOME):
    buf = io.StringIO(newline='')
    writer = csv.DictWriter(buf, fieldnames=FIELDS)
    writer.writeheader()
    writer.writerows(rows)
    return archive([row['truy_van'] for row in rows], buf.getvalue().encode('utf-8-sig'), folder)


def capture(terms, lines):
    """Chỉ chấp nhận đúng lượt tra, giữ nguyên hàng đọc được từ Edge."""
    settings = ['Việt Nam', 'Vietnamese', 'Google', 'Chỉnh sửa phạm vi ngày, 12 tháng trước']
    if not all(x in lines for x in settings):
        raise ValueError('Chưa xác nhận đủ thị trường, ngôn ngữ, mạng và kỳ.')
    found = {}
    for line in lines:
        m = re.match(r'^Chọn hàng "([^"]+)" .*?do bạn cung cấp\.\s+(.+)$', line)
        if m:
            name, rest = m.groups()
            volume = re.match(r'[\d.,]+(?:\s*[A-Za-z]+)?\s*[–-]\s*[\d.,]+(?:\s*[A-Za-z]+)?|[\d.,]+(?=\s)', rest)
            found[name.casefold()] = (name, volume[0] if volume else '', line)
    requested = {t.casefold() for t in terms}
    if not found or not found.keys() <= requested:
        raise ValueError('Hàng khác lượt hoặc chưa có kết quả. Kiểm tra và lưu CSV xuất từ Google.')
    rows = []
    for term in terms:
        label, volume, raw = found.get(term.casefold(), ('', '', ''))
        rows.append(dict(zip(FIELDS, [datetime.now(VN).date().isoformat(), *settings[:3],
            '12 tháng trước', term, label, volume,
            'Có hàng' if volume else 'Cần đọc lại' if raw else 'Không thấy hàng trên màn hình',
            'Edge UI Automation – hàng truy vấn hiển thị', raw])))
    return rows


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--terms', required=True)
    parser.add_argument('--csv', type=Path, required=True)
    args = parser.parse_args()
    if args.csv.suffix.lower() != '.csv':
        parser.error('Cần tệp CSV của Planner.')
    print(archive(terms_of(args.terms), args.csv.read_bytes()))
