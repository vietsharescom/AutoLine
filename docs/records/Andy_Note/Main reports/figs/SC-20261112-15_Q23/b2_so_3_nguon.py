"""Tin #1011 bước 2 — Q04 (F100): so Claude (box ghi trước, q04_claude_box.json) · GPT v2.3 lượt 0 · RF thô / Hạng 1 (dự đoán đã lưu). 0 USD."""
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
m = "Q04"; a = [x for x in anh if x["ma"] == m][0]
mask = G6._mask_gian(mdir / f"{m}.png", cf["loc_dai_cap_k_px"]); khe = G6._khe(a, cf, bang, mdir)[0]
GT = [r["box"] for r in refs[m]]
def iou(a, b):
    iw = max(0, min(a[0]+a[2], b[0]+b[2])-max(a[0], b[0])); ih = max(0, min(a[1]+a[3], b[1]+b[3])-max(a[1], b[1]))
    i = iw*ih; return i / (a[2]*a[3]+b[2]*b[3]-i+1e-9)
def tam(b, r):
    cx, cy = b[0]+b[2]/2, b[1]+b[3]/2; return r[0] <= cx <= r[0]+r[2] and r[1] <= cy <= r[1]+r[3]
def dem(B):
    return {"box": len(B), "vet_iou03": sum(any(iou(b, g) >= 0.3 for b in B) for g in GT),
            "vet_iou05": sum(any(iou(b, g) >= 0.5 for b in B) for g in GT),
            "vet_tam": sum(any(tam(b, g) for b in B) for g in GT), "box_ngoai_vet": sum(not any(tam(b, g) for g in GT) for b in B)}
CL = [c["box"] for c in json.loads((HERE / "q04_claude_box.json").read_text(encoding="utf-8"))["box"]]
gpt = [list(b) for b in G.get(m, [])]
R0 = raw(0).get(m, [])
rf = [{"id": f"R{i}", "box": list(b["box"]), "score": b["score"]} for i, b in enumerate(R0)]
h1 = [f["final_xywh"] for f in G6.truy_vet_anh([], rf, {"gate": 0.3, "iom": cf["rf"]["iom"], "top_k": 7}, mask=mask, khe_px=khe, nms="iou", u2="iou")["final"]]
ket = {"anh": a["path"], "so_vet_dap_an": len(GT), "dap_an": GT, "bat_dinh": bd.get(m),
       "Claude": dem(CL), "GPT": dem(gpt), "RF_tho_seed0": dem([b["box"] for b in R0]),
       "RF_tho_seed0_diem>=0.1": dem([b["box"] for b in R0 if b["score"] >= 0.1]), "Hang1_seed0": dem(h1)}
print(json.dumps({k: v for k, v in ket.items() if k not in ("dap_an",)}, ensure_ascii=False, indent=1))
print("dap_an:", GT)
(HERE / "q04_so_3_nguon.json").write_text(json.dumps(ket, ensure_ascii=False, indent=1), encoding="utf-8")

im = Image.open(ROOT / "data/raw/linevue" / a["path"]).convert("RGB"); H = im.size[1]; x0, x1 = 700, 1300
try: F = ImageFont.truetype("arial.ttf", 22)
except Exception: F = ImageFont.load_default()
def panel(B, tieu_de, col, w=5):
    c = im.copy(); dr = ImageDraw.Draw(c)
    for g in GT: dr.rectangle([g[0], g[1], g[0]+g[2], g[1]+g[3]], outline=(255, 255, 255), width=5)
    for b in B: dr.rectangle([b[0], b[1], b[0]+b[2], b[1]+b[3]], outline=col, width=w)
    c = c.crop((x0, 0, x1, H)); hd = Image.new("RGB", (c.width, 60), (20, 20, 20))
    ImageDraw.Draw(hd).text((8, 16), tieu_de, fill=(255, 255, 255), font=F)
    o = Image.new("RGB", (c.width, c.height+60)); o.paste(hd, (0, 0)); o.paste(c, (0, 60)); return o
n = len(GT)
P = [panel(CL, f"Claude: {len(CL)} boxes, hit {ket['Claude']['vet_iou03']}/{n}", (255, 140, 0)),
     panel(gpt, f"GPT: {len(gpt)} boxes, hit {ket['GPT']['vet_iou03']}/{n}", (255, 0, 255)),
     panel([b["box"] for b in R0 if b["score"] >= 0.1], f"RF raw >=0.1: {ket['RF_tho_seed0_diem>=0.1']['box']}, hit {ket['RF_tho_seed0_diem>=0.1']['vet_iou03']}/{n}", (255, 200, 0), 2),
     panel(h1, f"Hang 1: {len(h1)} boxes, hit {ket['Hang1_seed0']['vet_iou03']}/{n}", (0, 160, 255))]
g = Image.new("RGB", (sum(p.width for p in P)+30, P[0].height), (255, 255, 255)); x = 0
for p in P: g.paste(p, (x, 0)); x += p.width + 10
g.save(HERE / "q04_so_3_nguon.png"); print("ok")
