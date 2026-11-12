"""Tin #1048 — (1) kéo lại task 60, áp lựa chọn 2: CVAT2 crushed → abrasion (lời Andy Tin #1033 / #1035; project chưa có nhãn abrasion),
bỏ CVAT1 trùng CVAT4 → đáp án v1 (a420_dap_an_v1.json + hình). (2) Máy dò thêm vết NGOÀI v1 theo bảng tiêu chuẩn: vết rõ đo pixel v3
(tương phản ≥ 0,30, QĐ 217) → gom cụm nới 0,25 sợi → bỏ bóng mép (T2-S15) → đặc tính so nền → tra T2-S1 / S9 / B1 / D1 / S16.
Không đổi CVAT. 0 USD, CPU."""
import importlib.util, json, sys
from pathlib import Path
import cv2
import numpy as np
from scipy import ndimage as ndi
ROOT = Path(r"D:\AutoLine"); HERE = Path(__file__).parent
sys.path.insert(0, str(ROOT / "src")); sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "experiments/ALN-EXP-067_20261110_DAC_TINH_VET_TRONG_BOX_CHUYEN_GIA"))
import do_vet_box as DV  # noqa: E402
DV.OUT_TMP = ROOT / "runs" / "tin1032"
ANH = Path(r"D:\Auto_Lable_temp\Test\420andy.jpg"); SOI = 69.3; MX0, MX1 = 852, 1138
# ---- (1) kéo lại + lựa chọn 2
sp = importlib.util.spec_from_file_location("stage1_lo", ROOT / "scripts" / "stage1_lo.py")
L = importlib.util.module_from_spec(sp); sp.loader.exec_module(L)
st = json.loads((HERE / "a420_cvat.json").read_text(encoding="utf-8"))
with L._client() as cl:
    p, t = cl.projects.retrieve(st["project_id"]), cl.tasks.retrieve(st["task_id"])
    lab = {x.to_dict()["id"]: x.to_dict()["name"] for x in p.get_labels()}
    sh = [s for s in t.get_annotations().to_dict().get("shapes", []) if s["type"] == "rectangle"]
cv = [{"lop": lab[s["label_id"]], "box": [s["points"][0], s["points"][1], s["points"][2] - s["points"][0], s["points"][3] - s["points"][1]]} for s in sh]
def iou(a, b):
    iw = max(0, min(a[0]+a[2], b[0]+b[2])-max(a[0], b[0])); ih = max(0, min(a[1]+a[3], b[1]+b[3])-max(a[1], b[1]))
    i = iw*ih; return i / (a[2]*a[3]+b[2]*b[3]-i+1e-9)
v1 = []
for c in cv:                                   # bỏ box trùng (IoU ≥ 0,8, giữ box lớn hơn)
    tr = [d for d in v1 if iou(d["box"], c["box"]) >= 0.8]
    if tr:
        if c["box"][2] * c["box"][3] > tr[0]["box"][2] * tr[0]["box"][3]: tr[0]["box"] = c["box"]
        continue
    v1.append(dict(c))
for d in v1:
    if d["lop"] == "crushed" and iou(d["box"], [865.6, 266.2, 66.1, 30.1]) >= 0.8:   # CHỈ box U1 (lựa chọn 2); crushed khác giữ nguyên
        d["lop"] = "abrasion"; d["muc"] = "nhe"; d["ghi_chu"] = "CVAT ghi crushed vì task thiếu nhãn abrasion; Andy Tin #1033 / #1035 = abrasion nhẹ (lựa chọn 2, Tin #1048)"
    d["box"] = [round(v, 1) for v in d["box"]]
for i, d in enumerate(v1): d["id"] = f"V1-{i+1}"
print("shape CVAT:", len(cv), "→ v1:", len(v1)); [print(" ", d) for d in v1]
(HERE / "a420_dap_an_v1.json").write_text(json.dumps({"nguon": "CVAT task 60 kéo lại (Tin #1048) + lựa chọn 2", "box": v1}, ensure_ascii=False, indent=1), encoding="utf-8")
# ---- (2) dò thêm
im = cv2.imread(str(ANH)); H, W = im.shape[:2]
kq = json.loads(next((ROOT / "runs/tin1032/px").glob("*.json")).read_text(encoding="utf-8"))
vet = [v for v in kq["vet"] if v["ti_le_tuong_phan"] >= 0.30]
def trong(v, b, pad):
    cx, cy = v["tam_xy"]; x, y, w, h = b; return x - pad <= cx <= x + w + pad and y - pad <= cy <= y + h + pad
ngoai = [v for v in vet if not any(trong(v, d["box"], 0.25 * SOI) for d in v1)]
M = np.zeros((H, W), np.int32)
for i, v in enumerate(ngoai, 1):
    x, y, w, h = v["x"]; M[y:y+h, x:x+w] = i
lb, n = ndi.label(ndi.binary_dilation(M > 0, iterations=int(0.25 * SOI)))
mk = np.zeros((H, W), bool); mk[:, MX0:MX1] = True
cam = np.zeros((H, W), bool)
for d in v1:
    x, y, w, h = [int(t) for t in d["box"]]; cam[max(0, y-35):y+h+35, max(0, x-35):x+w+35] = True
ok = mk & ~cam; rng = np.random.default_rng(20261112)
p_img = ROOT / "runs/tin1032/a420_do.png"
cum = []
for j in range(1, n + 1):
    mem = [ngoai[i-1] for i in set(np.unique(M[(lb == j) & (M > 0)])) - {0}]
    xs = [v["x"][0] for v in mem] + [v["x"][0] + v["x"][2] for v in mem]; ys = [v["x"][1] for v in mem] + [v["x"][1] + v["x"][3] for v in mem]
    b = [min(xs), min(ys), max(xs) - min(xs), max(ys) - min(ys)]
    rong, dai = min(b[2], b[3]) / SOI, max(b[2], b[3]) / SOI
    sat_mep = min(b[0] - MX0, MX1 - (b[0] + b[2])) < 0.25 * SOI
    toi = [v for v in mem if v["loai"] == "toi"]; sang = [v for v in mem if v["loai"] != "toi"]
    c = {"box": b, "so_vet": len(mem), "toi": len(toi), "sang": len(sang), "tl_max": round(max(v["ti_le_tuong_phan"] for v in mem), 2),
         "rong_soi": round(rong, 2), "dai_soi": round(dai, 2), "sat_mep": bool(sat_mep)}
    # T2-S15: bóng liền dọc mép
    if sat_mep and dai >= 0.5 and dai / max(rong, 1e-6) >= 4:
        c["ket_luan"], c["dong"] = "bỏ — bóng mép cáp", "T2-S15"; cum.append(c); continue
    f = DV.dac_tinh(im, b, SOI, path=p_img); nen = []
    yy, xx = np.nonzero(ok)
    for _ in range(80):
        if len(nen) >= 3: break
        i = rng.integers(len(yy)); nx, ny = int(xx[i] - b[2] / 2), int(yy[i] - b[3] / 2)
        if nx < 0 or ny < 0 or nx + b[2] > W or ny + b[3] > H or not ok[ny:ny+b[3], nx:nx+b[2]].mean() > 0.9: continue
        g = DV.dac_tinh(im, [nx, ny, b[2], b[3]], SOI, path=p_img)
        if g: nen.append(g)
    nb = {k: float(np.mean([z[k] for z in nen if k in z])) for k in ("coh", "do_sang_noi", "canh", "bong_min", "C_vet")} if nen else {}
    c["dac_tinh"] = {k: f.get(k) for k in ("coh", "do_sang_noi", "canh", "bong_min", "C_vet", "do_toi_lom")}
    c["nen"] = {k: round(v, 3) for k, v in nb.items()}
    coh, sn, ca, bm, cc = (f.get(k) for k in ("coh", "do_sang_noi", "canh", "bong_min", "C_vet"))
    if coh is not None and coh <= 0.98 and sn and nb and sn > nb.get("do_sang_noi", 9) and bm is not None and bm >= 0.05:
        c["ket_luan"], c["dong"] = "abrasion (cờ)", "T2-S1"
    elif not sang and dai < 1.0 and dai / max(rong, 1e-6) < 3.5:
        c["ket_luan"], c["dong"] = ("mốc / bụi — không box" if (cc or 0) >= 10 else "chấm đen — không box"), "T2-D1 / S16"
    elif dai / max(rong, 1e-6) >= 3.5 and (rong < 0.25 or dai < 1.0):
        c["ket_luan"], c["dong"] = "vạch sát ngưỡng — cờ, không box", "T2-B1"
    elif dai / max(rong, 1e-6) >= 3.5 and ca is not None and ca >= 1.3 and bm is not None and bm <= 0.05:
        c["ket_luan"], c["dong"] = "SCRATCH — đề xuất box mới", "T2-S9 + T2-01"
    else:
        c["ket_luan"], c["dong"] = "chưa rõ — bat_dinh", "—"
    cum.append(c)
for c in cum: print({k: c[k] for k in ("box", "so_vet", "toi", "sang", "tl_max", "rong_soi", "dai_soi", "sat_mep", "ket_luan", "dong")})
(HERE / "a420_v2_them.json").write_text(json.dumps({"v1": v1, "vet_ro_ngoai_v1": len(ngoai), "cum": cum}, ensure_ascii=False, indent=1, default=float), encoding="utf-8")
# hình v1 + v2
from PIL import Image, ImageDraw, ImageFont
I = Image.open(ANH).convert("RGB"); dr = ImageDraw.Draw(I)
try: F = ImageFont.truetype("arial.ttf", 20)
except Exception: F = ImageFont.load_default()
mau = {"SCRATCH": (0, 220, 0), "abrasion": (0, 220, 0), "bat_dinh": (255, 200, 0), "sát ngưỡng": (255, 200, 0), "không box": (255, 60, 60), "bóng mép": (255, 60, 60)}
for d in v1:
    x, y, w, h = d["box"]; dr.rectangle([x, y, x+w, y+h], outline=(255, 255, 255), width=4); dr.text((x+3, y+3), f"{d['id']} {d['lop']}", fill=(255, 255, 255), font=F)
for k, c in enumerate(cum, 1):
    col = next((v for kk, v in mau.items() if kk in c["ket_luan"]), (255, 200, 0))
    x, y, w, h = c["box"]; dr.rectangle([x-2, y-2, x+w+2, y+h+2], outline=col, width=3); dr.text((x+w+4, y), f"N{k}", fill=col, font=F)
c2 = I.crop((780, 0, 1220, H)); hd = Image.new("RGB", (c2.width, 60), (20, 20, 20))
ImageDraw.Draw(hd).text((6, 6), "trang = v1 (Andy CVAT) | them: xanh = loi, vang = co / bat_dinh, do = khong loi", fill=(255, 255, 255), font=ImageFont.truetype("arial.ttf", 15))
o = Image.new("RGB", (c2.width, c2.height+60)); o.paste(hd, (0, 0)); o.paste(c2, (0, 60)); o.save(HERE / "a420_v2_them.png")
Iv = Image.open(ANH).convert("RGB"); d2 = ImageDraw.Draw(Iv)
for d in v1:
    x, y, w, h = d["box"]; d2.rectangle([x, y, x+w, y+h], outline=(0, 220, 0), width=4); d2.text((x+3, y+3), f"{d['id']} {d['lop']}", fill=(0, 220, 0), font=F)
Iv.crop((780, 0, 1220, H)).save(HERE / "a420_dap_an_v1.png"); print("ok", len(cum), "cum")
