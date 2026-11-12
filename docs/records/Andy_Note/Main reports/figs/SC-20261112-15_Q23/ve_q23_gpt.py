"""Tin #1009 — Q23: GPT (v2.3 lượt 0, dự đoán đã lưu) detect thế nào; so RF thô / Hạng 1 / B0. Không gọi GPT mới (0 USD)."""
import importlib.util, json, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(r"D:\AutoLine"); HERE = Path(__file__).parent
sys.path.insert(0, str(ROOT / "src"))
def _nap(p, ten):
    sp = importlib.util.spec_from_file_location(ten, p); m = importlib.util.module_from_spec(sp)
    sys.path.insert(0, str(Path(p).parent)); sp.loader.exec_module(m); return m
X82 = _nap(next((ROOT / "experiments").glob("ALN-EXP-082_*/gop_moi.py")), "x082")
G6 = X82._mod("ALN-EXP-046_*/g.py", "g046")
anh, refs, bd, G, raw, mdir, seeds, no = G6.nap_tap("q4")
cf, _ = G6._cau_hinh(); bang = G6._bang_soi(cf)
m = "Q23"; a = [x for x in anh if x["ma"] == m][0]
mask = G6._mask_gian(mdir / f"{m}.png", cf["loc_dai_cap_k_px"]); khe = G6._khe(a, cf, bang, mdir)[0]
GT = [r["box"] for r in refs[m]]
def iou(a, b):
    iw = max(0, min(a[0]+a[2], b[0]+b[2])-max(a[0], b[0])); ih = max(0, min(a[1]+a[3], b[1]+b[3])-max(a[1], b[1]))
    i = iw*ih; return i / (a[2]*a[3]+b[2]*b[3]-i+1e-9)
def tam(b, r):
    cx, cy = b[0]+b[2]/2, b[1]+b[3]/2; return r[0] <= cx <= r[0]+r[2] and r[1] <= cy <= r[1]+r[3]
def dem(B):
    return {"box": len(B), "vet_iou03": sum(any(iou(b, g) >= 0.3 for b in B) for g in GT),
            "vet_tam": sum(any(tam(b, g) for b in B) for g in GT), "box_ngoai_gt": sum(not any(tam(b, g) for g in GT) for b in B)}
gpt = [list(b) for b in G.get(m, [])]
R0 = raw(0).get(m, [])
rf = [{"id": f"R{i}", "box": list(b["box"]), "score": b["score"]} for i, b in enumerate(R0)]
gp = [{"id": f"G{i}", "box": b} for i, b in enumerate(gpt)]
b0 = [f["final_xywh"] for f in G6.truy_vet_anh(gp, rf, {"gate": 0.3, "iom": cf["rf"]["iom"], "top_k": 7}, mask=mask, khe_px=khe, nms="iomin", u2="iomin")["final"]]
h1 = [f["final_xywh"] for f in G6.truy_vet_anh([], rf, {"gate": 0.3, "iom": cf["rf"]["iom"], "top_k": 7}, mask=mask, khe_px=khe, nms="iou", u2="iou")["final"]]
ket = {"GPT": dem(gpt), "RF_tho_seed0": dem([b["box"] for b in R0]), "Hang1_seed0": dem(h1), "B0_seed0": dem(b0), "gpt_box": gpt}
print(json.dumps({k: v for k, v in ket.items() if k != "gpt_box"}, ensure_ascii=False, indent=1))
(HERE / "q23_gpt_ket_qua.json").write_text(json.dumps(ket, ensure_ascii=False, indent=1), encoding="utf-8")

im = Image.open(ROOT / "data/raw/linevue" / a["path"]).convert("RGB"); H = im.size[1]; x0, x1 = 700, 1250
try: F = ImageFont.truetype("arial.ttf", 22)
except Exception: F = ImageFont.load_default()
def panel(B, tieu_de, col, w=5):
    c = im.copy(); dr = ImageDraw.Draw(c)
    for g in GT: dr.rectangle([g[0], g[1], g[0]+g[2], g[1]+g[3]], outline=(255, 255, 255), width=5)
    for b in B: dr.rectangle([b[0], b[1], b[0]+b[2], b[1]+b[3]], outline=col, width=w)
    c = c.crop((x0, 0, x1, H)); hd = Image.new("RGB", (c.width, 60), (20, 20, 20))
    ImageDraw.Draw(hd).text((8, 16), tieu_de, fill=(255, 255, 255), font=F)
    o = Image.new("RGB", (c.width, c.height+60)); o.paste(hd, (0, 0)); o.paste(c, (0, 60)); return o
k = ket
P = [panel(gpt, f"GPT: {k['GPT']['box']} boxes, hit {k['GPT']['vet_iou03']}/5", (255, 0, 255)),
     panel(b0, f"B0 GPT+RF: {k['B0_seed0']['box']} boxes, hit {k['B0_seed0']['vet_iou03']}/5", (255, 60, 60)),
     panel(h1, f"Hang 1 RF: {k['Hang1_seed0']['box']} box, hit {k['Hang1_seed0']['vet_iou03']}/5", (0, 160, 255))]
g = Image.new("RGB", (sum(p.width for p in P)+20, P[0].height), (255, 255, 255)); x = 0
for p in P: g.paste(p, (x, 0)); x += p.width + 10
g.save(HERE / "q23_gpt.png"); print("ok")
