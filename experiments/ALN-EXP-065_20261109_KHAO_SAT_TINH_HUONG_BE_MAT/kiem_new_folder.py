"""ALN-224 (Andy phiên 33): kiểm 5 ảnh Andy tách từ deposit vào cat_chuan/deposit/New folder —
"vết dơ giữa cáp hay vết mốc đen?" (A2-029 · A5-004 · F079 · F118 · F137).

Mỗi ảnh (box gốc trên ảnh gốc, đo pixel v3, ứng viên z ≥ 2,0, mask dải cáp):
(a) VẾT TỐI TRÊN MẶT SỢI (ngoài khe): số vết rõ (tương phản ≥ 0,30, QĐ 217), vết lớn nhất (sợi²), rộng → áp T2-S16 (QĐ 219):
    ≥ 0,014 sợi² → deposit · < 0,01 hoặc rộng < 0,07 → cảnh báo mốc / bụi · giữa → xét màu.
(b) DƠ TRONG KHE (giữa 2 sợi): độ sáng TRUNG VỊ pixel khe trong box so với pixel khe CÙNG ẢNH ngoài box (vùng ±3 sợi)
    → chênh (mức xám) và tỉ lệ khe tối hơn p10 khe ngoài box. Khe trong box tối hơn rõ → dơ / bụi bám khe (khe_bui).
(c) vị trí: khoảng cách box tới mép mask dải cáp (sợi).
V0, 5 ảnh, chỉ mô tả để Andy xác nhận. CPU, 0 USD. Ra: runs/ALN-EXP-065/kiem_new_folder.json
"""
import csv
import json
import sys
from pathlib import Path

import numpy as np
from scipy import ndimage as ndi

EXP = Path(__file__).resolve().parent
ROOT = EXP.parents[1]
sys.path.insert(0, str(EXP))
sys.path.insert(0, str(ROOT / "src"))
import nen_theo_soi_v3 as V3  # noqa: E402
import deposit_mau as DM  # noqa: E402

IDS = ["A2-029", "A5-004", "F079", "F118", "F137"]


def main():
    V3.K = 2.0
    with open(EXP / "nhom_andy_v2_20261110.csv", encoding="utf-8-sig") as f:
        rows = {r["id"]: r for r in csv.DictReader(f)}
    kq = []
    for i in IDS:
        r = rows[i]
        box = json.loads(r["box"])
        soi = float(r["soi_px_goc"])
        mk = V3.mask_cap(r["anh_goc"])
        x, y, w, h = box
        rong = [x - 3 * soi, y - 3 * soi, w + 6 * soi, h + 6 * soi]          # vùng rộng để có khe tham chiếu ngoài box
        k, M = V3.do("nf_" + i, {"path": r["anh_goc"], "box": rong, "soi": soi}, mask=mk,
                     out=ROOT / "runs/ALN-EXP-065/kiem_new_folder_px", ve_hinh=False, tra_mang=True)
        x0, y0 = M["o0"]
        G, khe = M["G"], M["khe"]
        H, W = G.shape
        mk_c = mk[y0:y0 + H, x0:x0 + W]
        trong = np.zeros((H, W), bool)
        trong[max(0, int(y) - y0):int(y + h) - y0, max(0, int(x) - x0):int(x + w) - x0] = True
        k_in, k_out = khe & trong & mk_c, khe & ~trong & mk_c
        g_in, g_out = G[k_in], G[k_out]
        p10 = float(np.percentile(g_out, 10)) if g_out.size else np.nan
        vet = [v for v in k["vet"] if v["loai"] == "toi" and x <= v["tam_xy"][0] <= x + w and y <= v["tam_xy"][1] <= y + h]
        ro = [v for v in vet if v["ti_le_tuong_phan"] >= 0.30]
        lon = max(ro, key=lambda v: v["so_px"]) if ro else None
        dmep = ndi.distance_transform_edt(mk)
        yy, xx = int(min(mk.shape[0] - 1, y + h / 2)), int(min(mk.shape[1] - 1, x + w / 2))
        if lon:
            dt = lon["so_px"] / soi ** 2
            rg = min(lon["x"][2], lon["x"][3]) / soi
            if dt >= 0.014 and rg >= 0.07:
                t16 = "deposit"
            elif dt < 0.01 or rg < 0.07:
                t16 = "canh_bao_moc_bui"
            else:
                m = DM.do(ROOT / "data/raw/linevue" / r["anh_goc"], lon["x"], soi) or {}
                t16 = "nghieng_deposit" if (m.get("dL", 0) <= -35 and m.get("C_vet", 99) <= 6) else (
                    "nghieng_moc" if m.get("C_vet", 0) >= 10 else "nguoi_xem")
        else:
            dt = rg = None
            t16 = "khong_co_vet_toi_ro"
        kq.append({"id": i, "anh": r["anh_goc"], "nhom_v1": r.get("nhom_andy_v1"), "lop_rpt030": r.get("lop_andy"),
                   "vet_toi": len(vet), "vet_toi_ro": len(ro),
                   "vet_lon_nhat_soi2": None if dt is None else round(dt, 4), "rong_soi": None if rg is None else round(rg, 3),
                   "T2_S16": t16,
                   "khe_px_trong_box": int(k_in.sum()),
                   "khe_trong_trung_vi": round(float(np.median(g_in)), 1) if g_in.size else None,
                   "khe_ngoai_trung_vi": round(float(np.median(g_out)), 1) if g_out.size else None,
                   "khe_chenh": round(float(np.median(g_in) - np.median(g_out)), 1) if g_in.size and g_out.size else None,
                   "khe_ti_le_toi_hon_p10_ngoai": round(float((g_in < p10).mean()), 3) if g_in.size else None,
                   "cach_mep_soi": round(float(dmep[yy, xx]) / soi, 2)})
        print(json.dumps(kq[-1], ensure_ascii=False), flush=True)
    (ROOT / "runs/ALN-EXP-065/kiem_new_folder.json").write_text(json.dumps(kq, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
