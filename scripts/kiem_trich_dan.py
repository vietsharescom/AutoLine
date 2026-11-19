#!/usr/bin/env python3
"""N6 — kiểm trích dẫn + bằng chứng ngược + cờ GT + 6 dòng gate (RPT-056 §E G3 · §F.3 · GĐ 3 · ALN-370 · QĐ 394).

    python scripts/kiem_trich_dan.py <README.md | notebook.ipynb>   → in lỗi; mã thoát 1 nếu có lỗi

Một báo cáo / notebook kết luận phải có:
  (1) mỗi dòng trong mục "Kết luận" có nguồn: link `](…)` · đường dẫn trong `…/…` · mã SC- / EXP- / RPT- / QĐ / CONS- / Tin # / T##
  (2) mục "Bằng chứng ngược" hoặc "Giả thuyết khác" (không rỗng)
  (3) cờ GT: ghi rõ GT "độc lập" hay "tự chứng" (hoặc "không áp dụng")
  (4) 6 dòng gate G1–G6, mỗi dòng có trạng thái: đạt / chưa / không áp dụng (RPT-056 §E — không còn một chữ "DONE")
Giới hạn (ghi thật): chỉ kiểm CÓ trích dẫn / CÓ mục — không kiểm nguồn trích có chứng minh được kết luận không (G4 = người).
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

NGUON = re.compile(r"\]\(|`[^`]*[/\\][^`]*`|`[^`]+\.(py|json|yaml|xlsx|ipynb|md)`|\b(SC-\d{8}-\d+|EXP-\d+|RPT-\d+|CONS-\d+|CA-\d+|"
                   r"QĐ \d+|Tin #\d+|T\d{2}[a-z]?|ALN-\d+|FID-\d+)\b")
DAU_KET_LUAN = re.compile(r"^#{1,4}\s.*(kết luận|ket luan|conclusion)", re.I)
DAU_NGUOC = re.compile(r"^#{1,4}\s.*(bằng chứng ngược|giả thuyết khác|counter.?evidence|alternative)", re.I)
CO_GT = re.compile(r"GT[^\n]{0,40}(độc lập|tự chứng|không áp dụng)|(độc lập|tự chứng)[^\n]{0,20}GT", re.I)
GATE = re.compile(r"\bG([1-6])\b[^\n]*?\b(đạt|chưa|không áp dụng|N/A)\b", re.I)


def doc(p: Path) -> str:
    if p.suffix == ".ipynb":
        nb = json.loads(p.read_text(encoding="utf-8"))
        return "\n".join("".join(c.get("source") or []) for c in nb.get("cells", []) if c.get("cell_type") == "markdown")
    return p.read_text(encoding="utf-8")


def _muc(t: str, dau: re.Pattern) -> list[list[str]]:
    """Các mục có tiêu đề khớp `dau` → danh sách dòng nội dung (tới tiêu đề cùng hoặc cao cấp hơn)."""
    ra, dong = [], t.splitlines()
    for i, l in enumerate(dong):
        if dau.match(l):
            cap = len(l) - len(l.lstrip("#"))
            noi = []
            for x in dong[i + 1:]:
                if x.startswith("#") and len(x) - len(x.lstrip("#")) <= cap:
                    break
                noi.append(x)
            ra.append(noi)
    return ra


def kiem(t: str) -> list[str]:
    loi = []
    kl = _muc(t, DAU_KET_LUAN)
    if not kl:
        loi.append("thiếu mục 'Kết luận'")
    for noi in kl:
        for l in noi:
            s = l.strip()
            if not s or s.startswith(("|---", "<!--", ">")) or re.match(r"^\|\s*[-:| ]+\|?$", s):
                continue
            if re.match(r"^(\d+[.)]|[-*•]|\|)", s) and not NGUON.search(s):
                loi.append(f"kết luận thiếu nguồn: {s[:90]}")
    ng = _muc(t, DAU_NGUOC)
    if not ng or not any(x.strip() for noi in ng for x in noi):
        loi.append("thiếu mục 'Bằng chứng ngược / giả thuyết khác' (hoặc mục rỗng)")
    if not CO_GT.search(t):
        loi.append("thiếu cờ GT: ghi rõ GT 'độc lập' / 'tự chứng' / 'không áp dụng'")
    co = {m.group(1) for m in GATE.finditer(t)}
    thieu = [f"G{i}" for i in range(1, 7) if str(i) not in co]
    if thieu:
        loi.append(f"thiếu dòng gate có trạng thái: {', '.join(thieu)} (đạt / chưa / không áp dụng)")
    return loi


def main(argv: list[str]) -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    p = Path(argv[0])
    loi = kiem(doc(p))
    print(f"KIỂM TRÍCH DẪN (G3) — {p}: {'ĐẠT' if not loi else f'{len(loi)} lỗi'}")
    for x in loi:
        print(f"  ✗ {x}")
    return 1 if loi else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
