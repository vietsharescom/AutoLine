"""Tin #1055 — đo CÙNG bộ đặc tính cho mọi vùng Andy đã chốt trên 420andy (lỗi + không lỗi) để dựng THANG MỨC có ý nghĩa
(không lỗi / nhẹ / rõ / nặng). Đo pixel v3 (runs/tin1049, mask x 840–1138) + dac_tinh EXP-067 trên đúng box, nền = 5 cửa sổ cùng cỡ
trong dải, ngoài mọi box. 0 USD, CPU. Chỉ mô tả 1 ảnh — ngưỡng đề xuất dựa thêm phân bố mẫu đã có trong bảng (T2-S0 / S12 / S16)."""
import json, sys
from pathlib import Path
import cv2
import numpy as np
ROOT = Path(r"D:\AutoLine"); HERE = Path(__file__).parent
sys.path.insert(0, str(ROOT / "experiments/ALN-EXP-067_20261110_DAC_TINH_VET_TRONG_BOX_CHUYEN_GIA"))
import do_vet_box as DV  # noqa: E402
DV.OUT_TMP = ROOT / "runs/tin1049"
ANH = Path(r"D:\Auto_Lable_temp\Test\420andy.jpg"); SOI = 69.3
im = cv2.imread(str(ANH)); H, W = im.shape[:2]; p = ROOT / "runs/tin1049/a420_do.png"
kq = json.loads(next((ROOT / "runs/tin1049/px").glob("*.json")).read_text(encoding="utf-8"))
v1 = json.loads((HERE / "a420_dap_an_v1.json").read_text(encoding="utf-8"))
VUNG = [(b["id"], b["lop"] + (" nhẹ" if b.get("muc") == "nhe" else ""), "LỖI", b["box"]) for b in v1["box"]]
VUNG += [("V1-5 / D1", "bụi bẩn bám mốc", "KHÔNG", v1["khong_loi"][0]["box"]),
         ("U3", "mốc ít + sáng mép", "KHÔNG", [852, 0, 26, 360]),
         ("D2", "chấm mờ", "KHÔNG", [972, 404, 47, 30]),
         ("U2 trừ T1", "vạch li ti", "KHÔNG", [1000, 360, 56, 720])]
mk = np.zeros((H, W), bool); mk[:, 860:1130] = True
cam = np.zeros((H, W), bool)
for _, _, _, b in VUNG:
    x, y, w, h = [int(t) for t in b]; cam[max(0, y-20):y+h+20, max(0, x-20):x+w+20] = True
ok = mk & ~cam; yy, xx = np.nonzero(ok); rng = np.random.default_rng(20261112)
def nen_cua(w, h):
    out = []
    for _ in range(150):
        if len(out) >= 5: break
        i = rng.integers(len(yy)); nx, ny = int(xx[i] - w/2), int(yy[i] - h/2)
        if nx < 0 or ny < 0 or nx + w > W or ny + h > H or not ok[ny:ny+h, nx:nx+w].mean() > 0.9: continue
        z = DV.dac_tinh(im, [nx, ny, w, h], SOI, path=p)
        if z: out.append(z)
    return out
def tin(v, b):
    cx, cy = v["tam_xy"]; x, y, w, h = b; return x <= cx <= x+w and y <= cy <= y+h
K = ("do_sang_noi", "coh", "canh", "bong_min", "do_toi_lom", "C_vet", "dL")
rows = []
for ten, lop, loai, b in VUNG:
    b = [int(round(t)) for t in b]
    V = [v for v in kq["vet"] if tin(v, b)]
    ro = [v for v in V if v["ti_le_tuong_phan"] >= 0.30]
    s = [v for v in ro if v["loai"] != "toi"]; t = [v for v in ro if v["loai"] == "toi"]
    f = DV.dac_tinh(im, b, SOI, path=p); n = nen_cua(b[2], b[3])
    nb = {k: float(np.mean([z[k] for z in n if k in z])) for k in K} if n else {}
    r = {"vung": ten, "lop": lop, "loai": loai, "rong_soi": round(min(b[2], b[3]) / SOI, 2), "dai_soi": round(max(b[2], b[3]) / SOI, 2),
         "tl_sang_max": round(max([v["ti_le_tuong_phan"] for v in V if v["loai"] != "toi"] or [0]), 2),
         "tl_toi_max": round(max([v["ti_le_tuong_phan"] for v in V if v["loai"] == "toi"] or [0]), 2),
         "vet_ro_sang": len(s), "vet_ro_toi": len(t),
         "toi_soi2": round(sum(v["so_px"] for v in t) / SOI**2, 3)}
    for k in K:
        if k in f and k in nb: r[k] = round(f[k], 2); r[k + "_nen"] = round(nb[k], 2); r[k + "_ti"] = round(f[k] / nb[k], 2) if nb[k] not in (0,) else None
    rows.append(r)
cols = ["vung", "lop", "loai", "rong_soi", "dai_soi", "tl_sang_max", "tl_toi_max", "do_sang_noi", "do_sang_noi_nen", "coh", "coh_nen", "canh", "bong_min", "do_toi_lom", "do_toi_lom_nen", "toi_soi2"]
for r in rows: print(" | ".join(str(r.get(c)) for c in cols))
(HERE / "a420_thang_muc.json").write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")
