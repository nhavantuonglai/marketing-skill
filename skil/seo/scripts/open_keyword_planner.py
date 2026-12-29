"""Mở giao diện Planner trong Microsoft Edge ngoài ứng dụng, không gọi API."""
import os
from pathlib import Path
import shutil
import subprocess

URL = "https://ads.google.com/aw/keywordplanner/home"


def main():
    edge = shutil.which("msedge.exe") or next(
        (str(p) for key in ("ProgramFiles(x86)", "ProgramFiles", "LOCALAPPDATA")
         if os.environ.get(key)
         for p in [Path(os.environ[key]) / "Microsoft/Edge/Application/msedge.exe"]
         if p.is_file()), None)
    if not edge:
        raise SystemExit("Không tìm thấy Edge. Mở bằng Microsoft Edge bên ngoài: " + URL)
    subprocess.Popen([edge, URL])
    print("Đã yêu cầu Edge mở Planner. Cần kiểm tra đăng nhập, truy vấn và ghi kết quả thực tế.")


if __name__ == "__main__":
    main()
