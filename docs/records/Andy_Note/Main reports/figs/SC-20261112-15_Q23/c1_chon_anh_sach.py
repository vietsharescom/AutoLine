"""Tin #1019 / CA-045 — máy chọn NGẪU NHIÊN 1 ảnh Q4 chưa lộ trong phiên 39, có vết dày (≥ 3 vết, điều kiện chạy ngầm, không in).
Loại: Q04 · Q10 · Q19 · Q21 · Q23 + mọi ảnh trong runs/ALN-EXP-065/kho_ve/chi_muc.csv. In ra CHỈ mã ảnh; lưu ảnh trơn (không box).
Cắt theo mask dải cáp (không phải đáp án)."""
import csv, importlib.util, json, random, sys
from pathlib import Path
import numpy as np
from PIL import Image
ROOT = Path(r"D:\AutoLine"); HERE = Path(__file__).parent
sys.path.insert(0, str(ROOT / "src"))
def _nap(p, ten):
    sp = importlib.util.spec_from_file_location(ten, p); m = importlib.util.module_from_spec(sp)
    sys.path.insert(0, str(Path(p).parent)); sp.loader.exec_module(m); return m
X82 = _nap(next((ROOT / "experiments").glob("ALN-EXP-082_*/gop_moi.py")), "x082")
G6 = X82._mod("ALN-EXP-046_*/g.py", "g046")
anh, refs, bd, G, raw, mdir, seeds, no = G6.nap_tap("q4")
lo = {r["anh_goc"].split("/")[-1] for r in csv.DictReader(open(ROOT / "runs/ALN-EXP-065/kho_ve/chi_muc.csv", encoding="utf-8"))}
loai = {"Q04", "Q10", "Q19", "Q21", "Q23"}
ung = [a for a in anh if a["ma"] not in loai and Path(a["path"]).name not in lo and len(refs[a["ma"]]) >= 3]
random.seed(20261112)
a = random.choice(ung)
(HERE / "c_anh_chon.json").write_text(json.dumps({"ma": a["ma"], "seed": 20261112, "so_ung_vien": len(ung)}), encoding="utf-8")
im = Image.open(ROOT / "data/raw/linevue" / a["path"]).convert("RGB")
mk = np.array(Image.open(mdir / f"{a['ma']}.png").convert("L")) > 0
xs = np.where(mk.any(axis=0))[0]
x0, x1 = max(0, int(xs.min()) - 150), min(im.width, int(xs.max()) + 150)
im.crop((x0, 0, x1, im.height)).save(HERE / "c_anh_tron.png")
(HERE / "c_cat.json").write_text(json.dumps({"x0": x0, "x1": x1}), encoding="utf-8")
print("ma:", a["ma"], "| so anh ung vien:", len(ung), "| cat x:", x0, x1)
