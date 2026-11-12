"""Tin #1006 — Q23 (ảnh Q4 vùng dày đặc, bộ khó vẽ EXP-065 F038 / F109 / F124 / F146): RF tự detect bao nhiêu? Chỉ dự đoán đã lưu."""
import importlib.util, json, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(r"D:\AutoLine"); SP = Path(__file__).parent
sys.path.insert(0, str(ROOT / "src"))
def _nap(p, ten):
    sp = importlib.util.spec_from_file_location(ten, p); m = importlib.util.module_from_spec(sp)
    sys.path.insert(0, str(Path(p).parent)); sp.loader.exec_module(m); return m
X82 = _nap(next((ROOT / "experiments").glob("ALN-EXP-082_*/gop_moi.py")), "x082")
G6 = X82._mod("ALN-EXP-046_*/g.py", "g046")
anh, refs, bd, G, raw, mdir, seeds, no = G6.nap_tap("q4")
cf, _ = G6._cau_hinh(); bang = G6._bang_soi(cf)
a = [x for x in anh if x["ma"] == "Q23"][0]; m = "Q23"
mask = G6._mask_gian(mdir / f"{m}.png", cf["loc_dai_cap_k_px"]); khe = G6._khe(a, cf, bang, mdir)[0]

def iou(a, b):
    ax2, ay2, bx2, by2 = a[0]+a[2], a[1]+a[3], b[0]+b[2], b[1]+b[3]
    iw, ih = max(0, min(ax2, bx2)-max(a[0], b[0])), max(0, min(ay2, by2)-max(a[1], b[1]))
    i = iw*ih; return i / (a[2]*a[3]+b[2]*b[3]-i + 1e-9)
def tam(b, r):
    cx, cy = b[0]+b[2]/2, b[1]+b[3]/2; return r[0] <= cx <= r[0]+r[2] and r[1] <= cy <= r[1]+r[3]

GT = [r["box"] for r in refs[m]]
ten_gt = {0: "b0", 1: "b1 (=F146)", 2: "b2 (=F124)", 3: "b3", 4: "b4"}
ket = {"ma": m, "path": a["path"], "gt": GT, "seed": {}}
for s in seeds:
    R = raw(s).get(m, [])
    rf = [{"id": f"R{i}", "box": list(b["box"]), "score": b["score"]} for i, b in enumerate(R)]
    fin = [f["final_xywh"] for f in G6.truy_vet_anh([], rf, {"gate": 0.3, "iom": cf["rf"]["iom"], "top_k": 7}, mask=mask, khe_px=khe, nms="iou", u2="iou")["final"]]
    d = {"rf_tho": len(R), "hang1_box": len(fin)}
    for nguong in (0.0, 0.1, 0.2, 0.3):
        B = [b["box"] for b in R if b["score"] >= nguong]
        d[f"tho>={nguong}"] = {"box": len(B), "vet_tam": sum(any(tam(b, g) for b in B) for g in GT), "vet_iou03": sum(any(iou(b, g) >= 0.3 for b in B) for g in GT)}
    d["hang1"] = {"vet_tam": sum(any(tam(b, g) for b in fin) for g in GT), "vet_iou03": sum(any(iou(b, g) >= 0.3 for b in fin) for g in GT),
                  "box_trung_tam_gt": sum(any(tam(b, g) for g in GT) for b in fin)}
    d["tho_trong_gt"] = sum(any(tam(b["box"], g) for g in GT) for b in R)
    ket["seed"][s] = d
    if s == 0:
        R0, F0 = R, fin
print(json.dumps(ket["seed"], ensure_ascii=False, indent=1))
(SP / "q23_ket_qua.json").write_text(json.dumps(ket, ensure_ascii=False, indent=1), encoding="utf-8")

# hình: trái = RF thô seed 0 (màu theo điểm) · phải = Hạng 1 · trắng = đáp án (người vẽ)
p = Path(a["path"]); p = p if p.is_absolute() else ROOT / "data/raw/linevue" / p
im = Image.open(p).convert("RGB"); W, H = im.size
x0, x1 = 700, 1250
def panel(boxes, tieu_de, mode):
    c = im.copy(); dr = ImageDraw.Draw(c)
    for g in GT:
        dr.rectangle([g[0], g[1], g[0]+g[2], g[1]+g[3]], outline=(255, 255, 255), width=5)
    for b in boxes:
        bb = b["box"] if isinstance(b, dict) else b
        if mode == "tho":
            sc = b["score"]; col = (0, 220, 0) if sc >= 0.3 else (255, 200, 0) if sc >= 0.1 else (255, 60, 60)
            w = 3 if sc >= 0.1 else 1
        else:
            col, w = (0, 160, 255), 5
        dr.rectangle([bb[0], bb[1], bb[0]+bb[2], bb[1]+bb[3]], outline=col, width=w)
    c = c.crop((x0, 0, x1, H)); hd = Image.new("RGB", (c.width, 60), (20, 20, 20))
    try: f = ImageFont.truetype("arial.ttf", 22)
    except Exception: f = ImageFont.load_default()
    ImageDraw.Draw(hd).text((8, 16), tieu_de, fill=(255, 255, 255), font=f)
    out = Image.new("RGB", (c.width, c.height+60)); out.paste(hd, (0, 0)); out.paste(c, (0, 60)); return out
d0 = ket["seed"][0]
A = panel(R0, f"RF raw seed 0: {len(R0)} boxes", "tho")
B = panel(F0, f"Hang 1 (after rules): {len(F0)} boxes", "h1")
g = Image.new("RGB", (A.width*2+10, A.height), (255, 255, 255)); g.paste(A, (0, 0)); g.paste(B, (A.width+10, 0))
g.save(SP / "q23_rf.png")
print("hinh:", SP / "q23_rf.png", im.size)
