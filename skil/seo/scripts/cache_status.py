import argparse
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
REGISTRY = ROOT / "skil/brand/brand-registry.md"


def load_meta(path, now):
    meta = json.loads(path.read_text(encoding="utf-8-sig"))
    if not isinstance(meta, dict):
        raise ValueError("metadata không phải object")
    name = meta.get("payload")
    if not isinstance(name, str) or not name or Path(name).name != name:
        raise ValueError("payload phải là tên tệp cùng thư mục")
    payload = path.with_name(name)
    if (payload == path or payload.is_symlink() or not payload.is_file()
            or not payload.stat().st_size or payload.name.endswith(".meta.json")):
        raise ValueError("payload thiếu, rỗng hoặc sai")
    expected = meta.get("sha256")
    if expected:
        raw = payload.read_bytes()
        if hashlib.sha256(raw).hexdigest() != expected:
            if payload.suffix != ".csv" or b"\r" in raw or hashlib.sha256(raw.replace(b"\n", b"\r\n")).hexdigest() != expected:
                raise ValueError("SHA-256 không khớp dữ liệu nguồn")
    stamp = datetime.fromisoformat(str(meta.get("fetched_at")).replace("Z", "+00:00"))
    if stamp.tzinfo is None:
        raise ValueError("fetched_at thiếu múi giờ")
    days = (now - stamp).total_seconds() / 86400
    ttl = min(30, float(meta.get("ttl_days", 30)))
    if days < 0 or ttl <= 0:
        raise ValueError("ngày tương lai hoặc TTL sai")
    state = "HẾT HẠN – cần làm mới" if days > ttl else "còn hạn"
    if meta.get("status") != "complete":
        state = "chưa hoàn tất, không dùng"
    elif meta.get("mcp_disabled_confirmed") is not True:
        state += "; chưa xác nhận tắt MCP"
    return payload, f"{days:.2f} ngày · {state}"


def main():
    parser = argparse.ArgumentParser(description="Tuổi snapshot/brief và trường brand còn mở; chỉ đọc.")
    parser.add_argument("--cache", type=Path, default=ROOT / "data" / "seo",
                        help="Thư mục chứa snapshots và briefs (mặc định data/seo)")
    args = parser.parse_args()
    now = datetime.now(timezone.utc)
    for group in ("snapshots", "briefs"):
        folder = args.cache / group
        if not folder.is_dir():
            print(f"{group}: chưa có thư mục")
            continue
        files = sorted(p for p in folder.rglob("*") if p.is_file()
                       and not p.is_symlink() and not p.name.startswith("."))
        print(f"{group}: {len(files)} tệp")
        seen = set()
        if group == "snapshots":
            for path in files:
                if not path.name.endswith(".meta.json"):
                    continue
                seen.add(path)
                try:
                    payload, report = load_meta(path, now)
                    seen.add(payload)
                except (OSError, TypeError, ValueError, OverflowError) as exc:
                    report = f"không dùng: {exc}"
                print(f"  {path.relative_to(folder)}: {report}")
        for path in files:
            if path in seen:
                continue
            age = (now.timestamp() - path.stat().st_mtime) / 86400
            status = "cần làm mới" if age > 30 else "kiểm tra ngày" if age < 0 else "trong 30 ngày"
            if group == "snapshots":
                status += "; thiếu metadata hợp lệ, không dùng"
            print(f"  {path.relative_to(folder)}: {age:.2f} ngày (mtime) · {status}")
    rows = [s for s in REGISTRY.read_text(encoding="utf-8-sig").splitlines()
            if s.lstrip().startswith("|")]
    for label in ("[CẦN XÁC MINH]", "[SUY LUẬN – CẦN DUYỆT:"):
        print(f"Brand {label.rstrip(':').rstrip(']')}]: {sum(label in r for r in rows)} trường")


if __name__ == "__main__":
    for out in (sys.stdout, sys.stderr):
        if hasattr(out, "reconfigure"):
            out.reconfigure(encoding="utf-8")
    try:
        main()
    except (OSError, UnicodeError) as exc:
        sys.exit(f"Không đọc được dữ liệu: {exc}")
