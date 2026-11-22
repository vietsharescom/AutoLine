"""GỌI TÊN TẦNG 2 (QĐ 406 vai phụ · QĐ 408 · Andy Tin #2858 — ALN-393): luật riêng gợi ý dạng con / lớp hiếm cho box máy trên trang lô.
Chỉ ĐIỀN SẴN gợi ý cho người xác nhận — KHÔNG lọc box, KHÔNG tự kết luận. Ngưỡng đọc từ `configs/ref018_v3/defect_spec.yaml` (không viết cứng):
  WELDED  — `thang_muc[WELDED_STRAND].dac_tinh_linevue_v2`: ô 1,5 sợi nứt ngắn ≥ nut_ngan_min + L* ≥ sang_L_min + chói ≥ choi_pct_min
            + b* p90 < mau_b_p90_max (luat_chat_v2, Andy đồng ý Tin #2849)
  BĂNG KEO — `thang_muc[DEPOSIT].bang_keo_deposit2`: đai ngang 1 sợi % tối ≥ den_pct_min (đen) · % cam đỏ ≥ cam_pct_min (chảy đỏ)
    from goi_ten_tang2 import Tang2; t = Tang2(); g = t.anh(path, (x0, x1)); t.box(g, [x0, y0, x1, y1]) → {"lop": …, "goi_y": "…"} | None
"""
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))


def _khoi(node, khoa):
    d = yaml.safe_load((ROOT / "configs/ref018_v3/defect_spec.yaml").read_text(encoding="utf-8"))
    return next(r[khoa] for r in d["thang_muc"] if r["node"] == node and khoa in r)


class Tang2:
    def __init__(self):
        self.w = _khoi("WELDED_STRAND", "dac_tinh_linevue_v2")
        self.k = _khoi("DEPOSIT", "bang_keo_deposit2")

    def anh(self, p: Path, band) -> dict:
        import khao_sat_deposit2 as K2
        import khao_sat_welded as KW
        w = self.w
        o = [t for t in KW.o_anh((p, band, "lo"))
             if t["nut"] >= w["nut_ngan_min"] and t["L_tb"] >= w["sang_L_min"] and t["bong"] >= w["choi_pct_min"] and t["b_p90"] < w["mau_b_p90_max"]]
        r = K2.do((p, band, "lo"))
        h = int(K2.SOI)
        dai = []
        if r["den_max"] >= self.k["den_pct_min"]:
            dai.append(("băng keo ĐEN", r["y_den"], r["den_max"]))
        if r["cam_max"] >= self.k["cam_pct_min"]:
            dai.append(("băng keo CHẢY ĐỎ", r["y_cam"], r["cam_max"]))
        return {"welded_o": [(t["x"], t["y"], KW.O) for t in o], "bang_keo": [(ten, y, y + h, v) for ten, y, v in dai]}

    @staticmethod
    def box(g: dict, xyxy) -> dict | None:
        x0, y0, x1, y1 = xyxy
        for x, y, s in g["welded_o"]:                       # ô luật chạm box ≥ ½ diện tích ô
            ix = max(0, min(x1, x + s) - max(x0, x)) * max(0, min(y1, y + s) - max(y0, y))
            if ix >= 0.5 * s * s:
                return {"lop": "WELDED_STRAND", "goi_y": "nghi WELDED (nứt ngắn + sáng chói + trắng xám — QĐ 408)"}
        for ten, ya, yb, v in g["bang_keo"]:
            if min(y1, yb) - max(y0, ya) > 0:
                return {"lop": "DEPOSIT", "goi_y": f"dạng {ten} ({v:.0f} %)"}
        return None
