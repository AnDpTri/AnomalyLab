"""Theo dõi job GPU (Kaggle + file điểm trên Drive) và thoát khi có sự kiện cần xử lý.

Thoát (in một dòng JSON) khi: một kernel Kaggle chuyển sang COMPLETE/ERROR/CANCEL, số file điểm
trên Drive thay đổi, hoặc hết thời gian chờ. Dùng để điều phối chạy qua đêm.

    python scripts/watch_jobs.py --kernels datn-fastflow-mvtec-ad datn-efficient-ad-mvtec-ad --timeout 7200
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
import time
from pathlib import Path

KAGGLE = str(Path(sys.executable).with_name("kaggle.exe" if sys.platform == "win32" else "kaggle"))
SCORES = Path("G:/My Drive/DATN/scores")


def kernel_status(ref: str) -> str:
    r = subprocess.run([KAGGLE, "kernels", "status", ref], capture_output=True, text=True, encoding="utf-8",
                       errors="replace")
    out = (r.stdout + r.stderr).strip().splitlines()
    s = out[-1] if out else ""
    for k in ("COMPLETE", "ERROR", "CANCEL", "RUNNING", "QUEUED"):
        if k in s:
            return k
    return s[-60:]


def score_files() -> list[str]:
    return sorted(str(p.relative_to(SCORES)) for p in SCORES.rglob("*.npz") if not p.name.endswith(".tmp.npz"))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--kernels", nargs="*", default=[])
    ap.add_argument("--user", default="annghong")
    ap.add_argument("--timeout", type=int, default=7200)
    ap.add_argument("--interval", type=int, default=60)
    a = ap.parse_args()
    t0 = time.time()
    status = {k: kernel_status(f"{a.user}/{k}") for k in a.kernels}
    files = score_files()
    while time.time() - t0 < a.timeout:
        time.sleep(a.interval)
        now = {k: kernel_status(f"{a.user}/{k}") for k in a.kernels}
        new_files = score_files()
        changed = {k: (status[k], v) for k, v in now.items() if v != status[k]}
        done = [k for k, v in now.items() if v in ("COMPLETE", "ERROR", "CANCEL") and status[k] != v]
        added = sorted(set(new_files) - set(files))
        if done or added or changed:
            print(json.dumps({"event": "change", "minutes": round((time.time() - t0) / 60, 1), "kernels": now,
                              "finished": done, "new_scores": added, "status_changed": changed}, ensure_ascii=False))
            return
    print(json.dumps({"event": "timeout", "kernels": status, "n_scores": len(files)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
