"""Gỡ các đoạn vá phông TU/lmr (chỉ chạy được với XeLaTeX) khỏi các tệp chương của báo cáo.

Khuôn mẫu ICTU dùng pdfLaTeX + gói vietnam (phông VnNimbus/Times), nên không được đổi bảng mã phông.
    python scripts/fix_tex_fonts.py report/chuong/*.tex report/bia/*.tex
"""

import re
import sys
from pathlib import Path

PATTERNS = [
    (re.compile(r"^\\begingroup[ \t]*\n", re.M), ""),
    (re.compile(r"^\\endgroup[ \t]*\n?", re.M), ""),
    (re.compile(r"^\\renewcommand\{\\encodingdefault\}\{TU\}[ \t]*\n", re.M), ""),
    (re.compile(r"^\\renewcommand\{\\rmdefault\}\{lmr\}[ \t]*\n", re.M), ""),
    (re.compile(r"^\\normalfont[ \t]*\n", re.M), ""),
    # \texorpdfstring{{\protect\usefont{TU}{lmr}{b}{n}TÊN}}{TÊN} -> TÊN
    (re.compile(r"\\texorpdfstring\{\{\\protect\\usefont\{TU\}\{lmr\}\{[a-z]+\}\{[a-z]+\}([^{}]*)\}\}\{[^{}]*\}"), r"\1"),
    (re.compile(r"\\usefont\{TU\}\{lmr\}\{[a-z]+\}\{[a-z]+\}"), ""),
]

for name in sys.argv[1:]:
    p = Path(name)
    s = p.read_text(encoding="utf-8")
    t = s
    for pat, rep in PATTERNS:
        t = pat.sub(rep, t)
    left = [k for k in ("{TU}", "lmr", "encodingdefault") if k in t]
    if t != s:
        p.write_text(t, encoding="utf-8", newline="")
    print(f"{p}: {'đã sửa' if t != s else 'không đổi'}{' | CÒN: ' + ','.join(left) if left else ''}")
