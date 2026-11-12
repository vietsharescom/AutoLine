"""Tin #1021 — ảnh Andy chọn 420andy.jpg (= LineVue anomaly/val_anomaly_new_inspection_19_unspecified_f00006591_000420.jpg,
sha 352eb9bd…; không thuộc pilot / Q4 / E3 / E2 / L01). Chạy RF p23_hydro1_s0 trên máy (0 USD) theo đúng ô cắt của stage1_lo.nhap,
rồi luật Hạng 1 (NMS / U2 IoU · gate 0,3 · top-7 · gộp dài 0,5 sợi). Không có mask SAM 3 cho ảnh này → dải cáp = chữ nhật
x 845–1145 (Claude đo trên ảnh, không phải đáp án). Sợi = loại A 69,3 px (EXP-044, bề rộng cáp ~300 px) → khe 0,5 sợi ≈ 34,7 px."""
import importlib.util, json, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(r"D:\AutoLine"); HERE = Path(__file__).parent
sys.path.insert(0, str(ROOT / "src")); sys.path.insert(0, str(ROOT / "scripts"))
ANH = Path(r"D:\Auto_Lable_temp\Test\420andy.jpg")
CAP = (845, 0, 1145, 1080)
def _nap(p, ten):
    sp = importlib.util.spec_from_file_location(ten, p); m = importlib.util.module_from_spec(sp)
    sys.path.insert(0, str(Path(p).parent)); sp.loader.exec_module(m); return m
X82 = _nap(next((ROOT / "experiments").glob("ALN-EXP-082_*/gop_moi.py")), "x082")
G6 = X82._mod("ALN-EXP-046_*/g.py", "g046")
S0 = _nap(next((ROOT / "experiments").glob("ALN-EXP-027_*/s0.py")), "s0")
A = S0.A
cf, _ = G6._cau_hinh()
im = Image.open(ANH).convert("RGB"); W, H = im.size
out_raw = HERE / "a420_rf_tho.json"
if not out_raw.exists():
    import rfdetr
    info = json.loads((ROOT / cf["rf"]["model"] / "train_info.json").read_text(encoding="utf-8"))
    m = rfdetr.RFDETRSmall(pretrain_weights=str(ROOT / info["last"]))
    got = []
    for t in A.square_tiles(list(CAP), W, H, A.C["tile"]["size"], A.C["tile"]["overlap"]):
        dd = m.predict(im.crop(tuple(int(round(v)) for v in t)), threshold=A.C["predict"]["min_score"])
        for (x1, y1, x2, y2), sc in zip(dd.xyxy, dd.confidence):
            got.append({"box": [float(x1) + t[0], float(y1) + t[1], float(x2 - x1), float(y2 - y1)], "score": float(sc)})
    raw = A.nms_keep(got, A.C["predict"]["nms_iou"])
    out_raw.write_text(json.dumps({"model": cf["rf"]["model"], "anh": str(ANH), "cap": CAP, "box": raw}, indent=1), encoding="utf-8")
raw = json.loads(out_raw.read_text(encoding="utf-8"))["box"]
mask = np.zeros((H, W), bool); mask[:, CAP[0] - 8:CAP[2] + 8] = True
rf = [{"id": f"R{i}", "box": list(b["box"]), "score": b["score"]} for i, b in enumerate(raw)]
h1 = [f["final_xywh"] for f in G6.truy_vet_anh([], rf, {"gate": 0.3, "iom": cf["rf"]["iom"], "top_k": 7}, mask=mask,
                                               khe_px=0.5 * 69.3, nms="iou", u2="iou")["final"]]
CL = json.loads((HERE / "a420_claude_box.json").read_text(encoding="utf-8"))["box"]
def iou(a, b):
    iw = max(0, min(a[0]+a[2], b[0]+b[2])-max(a[0], b[0])); ih = max(0, min(a[1]+a[3], b[1]+b[3])-max(a[1], b[1]))
    i = iw*ih; return i / (a[2]*a[3]+b[2]*b[3]-i+1e-9)
def tam(b, r):
    cx, cy = b[0]+b[2]/2, b[1]+b[3]/2; return r[0] <= cx <= r[0]+r[2] and r[1] <= cy <= r[1]+r[3]
ket = {"rf_tho": len(raw), "rf_tho_>=0.1": sum(b["score"] >= 0.1 for b in raw), "rf_tho_>=0.3": sum(b["score"] >= 0.3 for b in raw),
       "hang1": len(h1), "hang1_box": [[round(v) for v in b] for b in h1],
       "claude_vs_rf": [{"id": c["id"], "chac": c["chac"],
                         "rf_tho_tam_trong": sum(tam(b["box"], c["box"]) for b in raw),
                         "rf_tho_iou_max": round(max([iou(b["box"], c["box"]) for b in raw] or [0]), 2),
                         "diem_max_trong": round(max([b["score"] for b in raw if tam(b["box"], c["box"])] or [0]), 3),
                         "hang1_cham": any(tam(b, c["box"]) or iou(b, c["box"]) > 0 for b in h1)} for c in CL]}
print(json.dumps(ket, ensure_ascii=False, indent=1))
(HERE / "a420_ket_qua.json").write_text(json.dumps(ket, ensure_ascii=False, indent=1), encoding="utf-8")
try: F = ImageFont.truetype("arial.ttf", 22)
except Exception: F = ImageFont.load_default()
x0, x1 = 760, 1230
def panel(B, tieu_de, mode):
    c = im.copy(); dr = ImageDraw.Draw(c)
    for b in B:
        if mode == "tho":
            bb, sc = b["box"], b["score"]; col = (0, 220, 0) if sc >= 0.3 else (255, 200, 0) if sc >= 0.1 else (255, 60, 60); w = 3 if sc >= 0.1 else 1
        elif mode == "cl":
            bb, col, w = b["box"], (255, 140, 0), 4
        else:
            bb, col, w = b, (0, 160, 255), 5
        dr.rectangle([bb[0], bb[1], bb[0]+bb[2], bb[1]+bb[3]], outline=col, width=w)
        if mode == "cl": dr.text((bb[0]+3, bb[1]+3), b["id"], fill=(255, 140, 0), font=F)
    c = c.crop((x0, 0, x1, H)); hd = Image.new("RGB", (c.width, 60), (20, 20, 20))
    ImageDraw.Draw(hd).text((8, 16), tieu_de, fill=(255, 255, 255), font=F)
    o = Image.new("RGB", (c.width, c.height+60)); o.paste(hd, (0, 0)); o.paste(c, (0, 60)); return o
P = [panel(CL, f"Claude: {len(CL)} boxes", "cl"), panel(raw, f"RF raw: {len(raw)} boxes", "tho"), panel(h1, f"Hang 1: {len(h1)} boxes", "h1")]
g = Image.new("RGB", (sum(p.width for p in P)+20, P[0].height), (255, 255, 255)); x = 0
for p in P: g.paste(p, (x, 0)); x += p.width + 10
g.save(HERE / "a420_so_sanh.png"); print("ok")
