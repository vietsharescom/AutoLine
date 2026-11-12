"""Tin #1049 — đo pixel V1-8 (crushed Andy vẽ, mép trái, 846–864 × 840–957) + so ngưỡng bảng tiêu chuẩn (T2-02 · G12 · G13 · S15 · S1 · S9 · S16).
Mask chữ nhật mở rộng sang trái x 840 (mép cáp phần dưới ảnh ≈ x 845) — vẫn chưa có mask SAM 3. 0 USD, CPU."""
import json, sys
from pathlib import Path
import cv2
import numpy as np
ROOT = Path(r"D:\AutoLine"); HERE = Path(__file__).parent
sys.path.insert(0, str(ROOT / "experiments/ALN-EXP-067_20261110_DAC_TINH_VET_TRONG_BOX_CHUYEN_GIA"))
import do_vet_box as DV  # noqa: E402
OUT = ROOT / "runs/tin1049"; OUT.mkdir(parents=True, exist_ok=True); DV.OUT_TMP = OUT
ANH = Path(r"D:\Auto_Lable_temp\Test\420andy.jpg"); SOI = 69.3; MX0, MX1 = 840, 1138
im = cv2.imread(str(ANH)); H, W = im.shape[:2]
# mép cáp thật theo hàng: cột đầu tiên có độ sáng cáp (cáp sáng hơn nền nâu)
g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(float)
mep = {y: int(np.argmax(g[y, 800:960] > 120) + 800) for y in range(830, 970, 10)}
print("mép trái cáp (x) theo hàng y 830–960:", mep)
mk = np.zeros((H, W), bool); mk[:, MX0:MX1] = True
p = OUT / "a420_do.png"; cv2.imwrite(str(p), im)
DV.V3.K = 2.0
kq = DV.V3.do("a420v8", {"path": str(p), "box": None, "soi": SOI}, mask=mk, out=OUT / "px", ve_hinh=False)
B = [846.3, 839.5, 17.8, 117.5]
def tin(v, b, pad=0):
    cx, cy = v["tam_xy"]; x, y, w, h = b; return x - pad <= cx <= x + w + pad and y - pad <= cy <= y + h + pad
ung = [v for v in kq["vet"] if tin(v, B)]
ro = [v for v in ung if v["ti_le_tuong_phan"] >= 0.30]
print("ứng viên trong V1-8:", [(round(v["ti_le_tuong_phan"], 2), v["loai"], v["x"], round(v["dai_soi"], 2)) for v in ung])
kh = DV.khoi([v for v in ro if v["loai"] == "toi"] or ro, SOI, H, W, bo_vach=False) if ro else None
r = {"box_soi": [round(B[2] / SOI, 2), round(B[3] / SOI, 2)], "dai_rong": round(B[3] / B[2], 2),
     "cach_mep_px": round(B[0] - mep[min(mep, key=lambda y: abs(y - 900))], 1), "ung_vien": len(ung), "vet_ro": len(ro),
     "toi": sum(v["loai"] == "toi" for v in ro), "sang": sum(v["loai"] != "toi" for v in ro),
     "tl_max": round(max([v["ti_le_tuong_phan"] for v in ung] or [0]), 2)}
f = DV.dac_tinh(im, [int(t) for t in B], SOI, path=p)
cam = np.zeros((H, W), bool); cam[800:1000, 830:900] = True
ok = mk & ~cam; ok[:, :870] = False; ok[:, 1120:] = False
rng = np.random.default_rng(20261112); yy, xx = np.nonzero(ok); nen = []
for _ in range(100):
    if len(nen) >= 5: break
    i = rng.integers(len(yy)); nx, ny = int(xx[i] - B[2] / 2), int(yy[i] - B[3] / 2)
    if nx < 0 or ny < 0 or ny + B[3] > H or not ok[ny:ny + int(B[3]), nx:nx + int(B[2])].mean() > 0.9: continue
    z = DV.dac_tinh(im, [nx, ny, int(B[2]), int(B[3])], SOI, path=p)
    if z: nen.append(z)
r["dac_tinh"] = f; r["nen_tb"] = {k: round(float(np.mean([z[k] for z in nen if k in z])), 3) for k in f}
print(json.dumps(r, ensure_ascii=False, indent=1))
(HERE / "a420_v8_do.json").write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
z = im[810:990, 815:905].copy(); cv2.rectangle(z, (int(B[0]) - 815, int(B[1]) - 810), (int(B[0] + B[2]) - 815, int(B[1] + B[3]) - 810), (255, 255, 255), 1)
for v in ung:
    a, b, c, d = v["x"]; cv2.rectangle(z, (a - 815, b - 810), (a + c - 815, b + d - 810), (0, 0, 255) if v["loai"] == "toi" else (255, 255, 0), 1)
cv2.imwrite(str(HERE / "a420_v8_zoom.png"), cv2.resize(z, None, fx=5, fy=5, interpolation=cv2.INTER_NEAREST))
