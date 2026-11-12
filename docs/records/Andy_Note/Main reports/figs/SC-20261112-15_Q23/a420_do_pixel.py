"""Tin #1031 / #1032 — đo pixel chẩn đoán U1 (và T1–T3, U2, U3, 2 chấm tối) trên 420andy.jpg bằng ĐÚNG code đo pixel v3
(EXP-065 nen_theo_soi_v3.do, K = 2,0; bóng T1-15 deposit_andy1011.bong_anh; đặc tính dac_tinh của EXP-067). 0 USD, CPU.
Mask dải = chữ nhật x 852–1138 (không có mask SAM 3 cho ảnh này). Sợi 69,3 px (cáp A)."""
import json, sys
from pathlib import Path
import cv2
import numpy as np
ROOT = Path(r"D:\AutoLine"); HERE = Path(__file__).parent
E67 = ROOT / "experiments/ALN-EXP-067_20261110_DAC_TINH_VET_TRONG_BOX_CHUYEN_GIA"
sys.path.insert(0, str(E67))
import do_vet_box as DV  # noqa: E402  (nạp V3 / DA / DM / BM như EXP-067)
OUT = ROOT / "runs" / "tin1032"; OUT.mkdir(parents=True, exist_ok=True)
DV.OUT_TMP = OUT
ANH = Path(r"D:\Auto_Lable_temp\Test\420andy.jpg")
SOI = 69.3
im = cv2.imread(str(ANH)); H, W = im.shape[:2]
mk = np.zeros((H, W), bool); mk[:, 852:1138] = True
co, tl_bong, _, im2, rg = DV.DA.bong_anh(im, mk, SOI)
im_do = im2 if co else im
p = OUT / "a420_do.png"; cv2.imwrite(str(p), im_do)
DV.V3.K = 2.0
kq = DV.V3.do("a420", {"path": str(p), "box": None, "soi": SOI}, mask=mk, out=OUT / "px", ve_hinh=False)
vet = [v for v in kq["vet"] if v["ti_le_tuong_phan"] >= DV.TL]
if co:
    vet = [v for v in vet if not rg[v["x"][1]:v["x"][1] + v["x"][3], v["x"][0]:v["x"][0] + v["x"][2]].any()]
print("co_bong:", co, "| vet ung vien:", len(kq["vet"]), "| vet ro (tl >= 0,30):", len(vet))
J = json.loads((HERE / "a420_claude_theo_tieu_chuan.json").read_text(encoding="utf-8"))
O = [{"id": b["id"], "box": b["box"]} for b in J["box"]] + [{"id": "D1_cham", "box": [944, 334, 27, 37]}, {"id": "D2_cham", "box": [972, 404, 47, 30]}]
rng = np.random.default_rng(20261112)
# nền: cửa sổ trong dải, ngoài mọi box
cam = np.zeros((H, W), bool); pp = int(0.5 * SOI)
for o in O:
    x, y, w, h = [int(v) for v in o["box"]]; cam[max(0, y - pp):y + h + pp, max(0, x - pp):x + w + pp] = True
ok = mk & ~cam
ket = []
for o in O:
    tv = [v for v in vet if DV.trong(v, o["box"], SOI, 0.0)]   # tâm vết trong đúng box (không nới — tránh lẫn box bên cạnh)
    toi = [v for v in tv if v["loai"] == "toi"]; sang = [v for v in tv if v["loai"] != "toi"]
    r = {"id": o["id"], "box_soi": [round(o["box"][2] / SOI, 2), round(o["box"][3] / SOI, 2)], "vet_ro": len(tv), "vet_toi": len(toi), "vet_sang": len(sang)}
    if tv:
        r["tl_max"] = round(max(v["ti_le_tuong_phan"] for v in tv), 2)
        r["dai_max_soi"] = round(max(max(v["x"][2], v["x"][3]) for v in tv) / SOI, 2)
        r["rong_max_soi"] = round(max(min(v["x"][2], v["x"][3]) for v in tv) / SOI, 2)
        r["toi_soi2"] = round(sum(v["so_px"] for v in toi) / SOI ** 2, 4)
        r["sang_soi2"] = round(sum(v["so_px"] for v in sang) / SOI ** 2, 4)
        kh = DV.khoi(toi or tv, SOI, H, W, bo_vach=False)
        if kh:
            xx, yy, ww, hh = kh["x"]
            r["khoi_soi"] = [round(ww / SOI, 2), round(hh / SOI, 2)]
            r["dac_tinh"] = DV.dac_tinh(im_do, kh["x"], SOI, path=p)
            ys, xs = np.nonzero(ok); nen = []
            for _ in range(80):
                if len(nen) >= 3: break
                i = rng.integers(len(ys)); nx, ny = int(xs[i] - ww / 2), int(ys[i] - hh / 2)
                if nx < 0 or ny < 0 or nx + ww > W or ny + hh > H or not ok[ny:ny + hh, nx:nx + ww].mean() > 0.9: continue
                f = DV.dac_tinh(im_do, [nx, ny, ww, hh], SOI, path=p)
                if f: nen.append(f)
            if nen:
                r["nen_tb"] = {k: round(float(np.mean([n[k] for n in nen if k in n])), 3) for k in r["dac_tinh"] if any(k in n for n in nen)}
    ket.append(r)
print(json.dumps(ket, ensure_ascii=False, indent=1))
(HERE / "a420_do_pixel.json").write_text(json.dumps({"co_bong": co, "so_vet_ro": len(vet), "box": ket}, ensure_ascii=False, indent=1), encoding="utf-8")
# hình: vết rõ (đỏ = tối, xanh lơ = sáng) + box
v = im.copy()
for x in vet:
    a, b, c, d = x["x"]; cv2.rectangle(v, (a, b), (a + c, b + d), (0, 0, 255) if x["loai"] == "toi" else (255, 255, 0), 1)
for o in O:
    a, b, c, d = [int(t) for t in o["box"]]; cv2.rectangle(v, (a, b), (a + c, b + d), (0, 200, 255), 2)
    cv2.putText(v, o["id"], (a + 2, b + 18), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 200, 255), 2)
cv2.imwrite(str(HERE / "a420_do_pixel.png"), v[:, 780:1220])
z = cv2.resize(v[200:330, 840:940], None, fx=4, fy=4, interpolation=cv2.INTER_NEAREST)
cv2.imwrite(str(HERE / "a420_do_pixel_U1.png"), z)
print("ok")
