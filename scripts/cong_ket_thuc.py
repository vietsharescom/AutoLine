#!/usr/bin/env python3
"""N7 — cổng kết thúc lượt, hook Stop (RPT-056 §E / §F.3 · GĐ 3 · ALN-370 · QĐ 394).

Chỉ hoạt động khi đang có khảo sát (runs/_phien/khao_sat_dang_lam.json do `nhat_ky_doc.py --bat-dau` tạo) — ngoài khảo
sát không chặn gì (đối trọng RPT-056 §H.7: chặn hẹp, tránh "ngại làm"). Khi lượt kết thúc mà câu trả lời cuối của Claude
tuyên bố xong / kết luận, máy kiểm:
  G2  mọi nguồn hạng đầu đã mở (nhật ký đọc)          — chưa → CHẶN, nêu nguồn chưa mở
  G3  báo cáo / notebook khai trong khảo sát (bao_cao) qua kiem_trich_dan — lỗi → CHẶN, nêu lỗi
Không chặn lần hai liên tiếp (stop_hook_active) để không kẹt vòng. Mỗi lần chặn ghi runs/_phien/chan.jsonl (bias audit).
Giới hạn (ghi thật): chỉ đọc chữ câu trả lời cuối + tệp trạng thái; tuyên bố xong viết khác mẫu có thể lọt.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
TUYEN_BO = re.compile(r"\b(XONG|DONE)\b|đã xong|hoàn thành|kết luận|kết quả khảo sát|đã khảo sát", re.I)


def cau_cuoi(transcript: str | None) -> str:
    if not transcript or not Path(transcript).exists():
        return ""
    cuoi = ""
    for l in Path(transcript).read_text(encoding="utf-8", errors="replace").splitlines():
        try:
            d = json.loads(l)
        except ValueError:
            continue
        if d.get("type") != "assistant":
            continue
        nd = (d.get("message") or {}).get("content")
        if isinstance(nd, list):
            t = "\n".join(c.get("text", "") for c in nd if isinstance(c, dict) and c.get("type") == "text")
        else:
            t = nd if isinstance(nd, str) else ""
        if t.strip():
            cuoi = t
    return cuoi


def quyet(van_ban: str, trang_thai: dict | None, bao_cao_loi: list[str] | None = None) -> str | None:
    """Trả lý do CHẶN hoặc None."""
    if trang_thai is None or not TUYEN_BO.search(van_ban or ""):
        return None
    thieu = []
    if not trang_thai.get("dat", True):
        if trang_thai.get("chua_mo"):
            ds = ", ".join(trang_thai.get("chua_mo", [])[:5])
            thieu.append(f"G2 độ phủ nguồn {trang_thai.get('da_mo')} / {trang_thai.get('hang_dau')} — chưa mở: {ds}")
        if trang_thai.get("kho_chua_nhac"):          # G2b (ALN-372 P2): kho dữ liệu có box của lớp chưa được nhắc
            thieu.append("G2b kho dữ liệu chưa nhắc trong báo cáo (dùng hoặc ghi lý do loại): "
                         + ", ".join(trang_thai["kho_chua_nhac"][:6]))
    if bao_cao_loi:
        thieu.append("G3 báo cáo: " + "; ".join(bao_cao_loi[:4]))
    if not thieu:
        return None
    return ("CỔNG KẾT THÚC (RPT-056 N7): khảo sát đang làm chưa đủ gate máy kiểm được — " + " | ".join(thieu) +
            ". Mở / sửa rồi báo lại; nguồn cố ý không đọc → `python scripts/nhat_ky_doc.py --ket-thuc --ly-do \"…\"`.")


def main() -> int:
    try:
        raw = sys.stdin.buffer.read().decode("utf-8", errors="replace")
        d = json.loads(raw) if raw.strip() else {}
        if d.get("stop_hook_active"):
            return 0
        import nhat_ky_doc as N
        tt = N.trang_thai()
        if tt is None:
            return 0
        loi = None
        if tt.get("bao_cao") and (ROOT / tt["bao_cao"]).exists():
            import kiem_trich_dan as K
            p = ROOT / tt["bao_cao"]
            loi = K.kiem(K.doc(p))
        ly_do = quyet(cau_cuoi(d.get("transcript_path")), tt, loi)
        if ly_do:
            import chan_hanh_dong as C
            C.ghi_nhat_ky_chan("Stop", {"command": "kết thúc lượt"}, ly_do)
            sys.stdout.reconfigure(encoding="utf-8")
            print(json.dumps({"decision": "block", "reason": ly_do}, ensure_ascii=False))
    except Exception:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
