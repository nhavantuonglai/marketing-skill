"""Mở giao diện Planner trong Microsoft Edge ngoài ứng dụng, không gọi API."""
import os
from pathlib import Path
import shutil
import subprocess
import argparse
from planner_archive import terms_of, save_rows, capture

URL = "https://ads.google.com/aw/keywordplanner/home"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--terms', required=True, help='Danh sách cụm nhập, cách nhau bằng dấu phẩy')
    parser.add_argument('--reuse', action='store_true', help='Dùng tab Edge đang hiển thị kết quả')
    args = parser.parse_args()
    terms = terms_of(args.terms)
    if not args.reuse:
        launch()
        print('Đã mở Edge. Tra đúng cụm đã khai báo. Đang chờ bảng kết quả tối đa 10 phút.', flush=True)
    script = Path(__file__).with_name('planner_rows.ps1')
    proc = subprocess.run(['powershell.exe', '-NoProfile', '-NonInteractive', '-File', str(script),
                           ','.join(terms), '0' if args.reuse else '600'],
                          check=True, stdout=subprocess.PIPE, timeout=640)
    lines = proc.stdout.decode('utf-8-sig').splitlines()
    print(save_rows(capture(terms, lines)))


def launch():
    edge = shutil.which("msedge.exe") or next(
        (str(p) for key in ("ProgramFiles(x86)", "ProgramFiles", "LOCALAPPDATA")
         if os.environ.get(key)
         for p in [Path(os.environ[key]) / "Microsoft/Edge/Application/msedge.exe"]
         if p.is_file()), None)
    if not edge:
        raise SystemExit("Không tìm thấy Edge. Mở bằng Microsoft Edge bên ngoài: " + URL)
    subprocess.Popen([edge, URL])


if __name__ == "__main__":
    main()
