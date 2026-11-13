"""Gói gửi AI tư vấn (CLAUDE.md, Andy Tin #386): AI MỚI = ALN-REF-013 (bối cảnh) + §1 phiếu CONS; AI đã tư vấn = chỉ §1.
Sinh 2 tệp dán thẳng vào phiên AI:
  docs/records/consultations/<CONS>/GUI_AI_MOI.md       (REF-013 + §1)
  docs/records/consultations/<CONS>/GUI_AI_DA_TU_VAN.md (chỉ §1)
    python scripts/goi_tu_van.py ALN-CONS-065
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONS_DIR = ROOT / "docs/records/consultations"
REF = ROOT / "docs/records/references/ALN-REF-013_20261101_BOI_CANH_DU_AN_CHO_AI_TU_VAN.md"


def phan_1(text):
    m = re.search(r"^## 1\..*?(?=^## 2\.)", text, flags=re.S | re.M)
    if not m:
        raise SystemExit("không thấy '## 1.' … '## 2.' trong phiếu")
    return m.group(0).strip()


def bo_ghi_chu(text):
    return re.sub(r"<!--.*?-->\s*", "", text, flags=re.S)


def main(ma):
    phieu = next(CONS_DIR.glob(f"{ma}_*_CONSULTATION_REQUEST_*.md"))
    p1 = phan_1(phieu.read_text(encoding="utf-8"))
    ref = bo_ghi_chu(REF.read_text(encoding="utf-8"))
    ref = re.sub(r"^## Lịch sử.*", "", ref, flags=re.S | re.M).strip()   # lịch sử nội bộ không gửi
    out = CONS_DIR / ma
    out.mkdir(exist_ok=True)
    dau = (f"Bạn là chuyên gia tư vấn (computer vision / gán nhãn tự động). Phần A là bối cảnh dự án (chỉ dữ kiện). "
           f"Phần B là phiếu yêu cầu tư vấn {ma} — hãy trả lời theo đúng định dạng phiếu yêu cầu.\n\n")
    (out / "GUI_AI_MOI.md").write_text(dau + "# PHẦN A — BỐI CẢNH DỰ ÁN\n\n" + ref + "\n\n---\n\n# PHẦN B — PHIẾU YÊU CẦU TƯ VẤN\n\n" + p1 + "\n",
                                       encoding="utf-8")
    (out / "GUI_AI_DA_TU_VAN.md").write_text(p1 + "\n", encoding="utf-8")
    for f in ("GUI_AI_MOI.md", "GUI_AI_DA_TU_VAN.md"):
        t = (out / f).read_text(encoding="utf-8")
        print(f, len(t), "ký tự")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "ALN-CONS-065")
