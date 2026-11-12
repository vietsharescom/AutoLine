"""Tin #1023 / #1024 — Andy cho gọi GPT 1 lượt trên 420andy.jpg (khoá API đọc bằng code e1.Goi từ .env theo cấu hình — Claude không đọc .env).
Cấu hình như stage1_lo.nhap: prompt + zoom theo configs/stage1_nhap.yaml, 1 lượt; trần +0,05 USD. Không có mask SAM 3 → dải cắt chữ nhật x 825–1165."""
import importlib.util, json, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(r"D:\AutoLine"); HERE = Path(__file__).parent
sys.path.insert(0, str(ROOT / "src"))
ANH = Path(r"D:\Auto_Lable_temp\Test\420andy.jpg")
CROP = [825, 0, 1165, 1080]
OUT = ROOT / "runs" / "tin1024" / "goi_420andy.jsonl"
def _nap(p, ten):
    sp = importlib.util.spec_from_file_location(ten, p); m = importlib.util.module_from_spec(sp)
    sys.path.insert(0, str(Path(p).parent)); sp.loader.exec_module(m); return m
S0 = _nap(next((ROOT / "experiments").glob("ALN-EXP-027_*/s0.py")), "s0")
X82 = _nap(next((ROOT / "experiments").glob("ALN-EXP-082_*/gop_moi.py")), "x082")
G6 = X82._mod("ALN-EXP-046_*/g.py", "g046")
cf, _ = G6._cau_hinh()
E1 = S0.E1
k = S0.E1_CFG["kham_pha"][cf["gpt"]["prompt"]]
z = cf["gpt"]["zoom"]
goi = E1.Goi(OUT, k["prompt"], k["sha256"])
truoc = goi.usd()
E1.CFG["chi_phi"]["tran_usd"] = truoc + 0.05
arr = np.asarray(Image.open(ANH).convert("RGB"))
jpeg, wg, hg = E1.anh_gui(arr, CROP, z)
rec = goi.mot(f"lv|420andy|x{z}|0", jpeg, {"bo": "lv", "ma": "420andy", "video": "inspection_19", "zoom": z, "luot": 0,
                                           "crop_xyxy": CROP, "wh_gui": [wg, hg], "ly_do": "tin1024"})
print("prompt:", cf["gpt"]["prompt"], "| zoom:", z, "| loi:", rec.get("error"), "| USD lượt này ~", round(goi.usd() - truoc, 4))
boxes = []
for n, bb in enumerate(((rec or {}).get("parsed") or {}).get("boxes", [])):
    g = E1.quy_ve_goc(bb.get("bbox_2d"), CROP, wg, hg, z)
    if g: boxes.append({"id": f"G{n}", "box": [round(v, 1) for v in g], "lop": bb.get("label") or bb.get("lop") or bb.get("class")})
print(json.dumps(boxes, ensure_ascii=False))
(HERE / "a420_gpt.json").write_text(json.dumps({"prompt": cf["gpt"]["prompt"], "zoom": z, "crop": CROP, "box": boxes,
                                                "raw": (rec or {}).get("parsed")}, ensure_ascii=False, indent=1), encoding="utf-8")

# so 3 nguồn
CL = json.loads((HERE / "a420_claude_box.json").read_text(encoding="utf-8"))["box"]
raw = json.loads((HERE / "a420_rf_tho.json").read_text(encoding="utf-8"))["box"]
h1 = json.loads((HERE / "a420_ket_qua.json").read_text(encoding="utf-8"))["hang1_box"]
def iou(a, b):
    iw = max(0, min(a[0]+a[2], b[0]+b[2])-max(a[0], b[0])); ih = max(0, min(a[1]+a[3], b[1]+b[3])-max(a[1], b[1]))
    i = iw*ih; return i / (a[2]*a[3]+b[2]*b[3]-i+1e-9)
def cham(b, c):
    cx, cy = b[0]+b[2]/2, b[1]+b[3]/2
    return iou(b, c) > 0.1 or (c[0] <= cx <= c[0]+c[2] and c[1] <= cy <= c[1]+c[3])
bang = [{"vung_claude": c["id"], "gpt": [g["id"] for g in boxes if cham(g["box"], c["box"])],
         "rf_tho": sum(cham(r["box"], c["box"]) for r in raw), "hang1": sum(cham(b, c["box"]) for b in h1)} for c in CL]
ngoai = [g["id"] for g in boxes if not any(cham(g["box"], c["box"]) for c in CL)]
print(json.dumps({"bang": bang, "gpt_ngoai_vung_claude": ngoai}, ensure_ascii=False, indent=1))
(HERE / "a420_so_3_nguon.json").write_text(json.dumps({"bang": bang, "gpt_ngoai_vung_claude": ngoai}, ensure_ascii=False, indent=1), encoding="utf-8")
im = Image.open(ANH).convert("RGB"); H = im.size[1]; x0, x1 = 760, 1230
try: F = ImageFont.truetype("arial.ttf", 22)
except Exception: F = ImageFont.load_default()
def panel(B, tieu_de, col, w=4, nhan=True):
    c = im.copy(); dr = ImageDraw.Draw(c)
    for b in B:
        bb = b["box"] if isinstance(b, dict) else b
        dr.rectangle([bb[0], bb[1], bb[0]+bb[2], bb[1]+bb[3]], outline=col, width=w)
        if nhan and isinstance(b, dict): dr.text((bb[0]+3, bb[1]+3), b["id"], fill=col, font=F)
    c = c.crop((x0, 0, x1, H)); hd = Image.new("RGB", (c.width, 60), (20, 20, 20))
    ImageDraw.Draw(hd).text((8, 16), tieu_de, fill=(255, 255, 255), font=F)
    o = Image.new("RGB", (c.width, c.height+60)); o.paste(hd, (0, 0)); o.paste(c, (0, 60)); return o
P = [panel(CL, f"Claude: {len(CL)} boxes", (255, 140, 0)), panel(boxes, f"GPT: {len(boxes)} boxes", (255, 0, 255)),
     panel([r["box"] for r in raw if r["score"] >= 0.1], f"RF raw >=0.1: {sum(r['score'] >= 0.1 for r in raw)}", (255, 200, 0), 2),
     panel(h1, f"Hang 1: {len(h1)} boxes", (0, 160, 255), 5)]
g = Image.new("RGB", (sum(p.width for p in P)+30, P[0].height), (255, 255, 255)); x = 0
for p in P: g.paste(p, (x, 0)); x += p.width + 10
g.save(HERE / "a420_so_3_nguon.png"); print("ok")
