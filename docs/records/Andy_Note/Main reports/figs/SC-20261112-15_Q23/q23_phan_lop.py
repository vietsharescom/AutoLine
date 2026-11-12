"""Tin #1061 — Q23 (ảnh Q4 trong q23_gpt.png): đo pixel v3 (mask SAM 3 có sẵn) cho các vùng Andy đã gọi tên ở bộ khó vẽ EXP-065
(F038 Crushed 'crush vừa' QĐ 218 · F109 / F124 / F146 deposit) + 7 box GPT, rồi tra bảng: crushed ↔ scratch ↔ abrasion ↔ deposit.
Chỉ đọc dự đoán / nhãn đã lưu; 0 USD, CPU."""
import importlib.util, json, sys
from pathlib import Path
import cv2
import numpy as np
ROOT = Path(r"D:\AutoLine"); HERE = Path(__file__).parent
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "experiments/ALN-EXP-067_20261110_DAC_TINH_VET_TRONG_BOX_CHUYEN_GIA"))
sys.path.insert(0, str(ROOT / "docs/records/references/ALN-REF-018"))
import do_vet_box as DV  # noqa: E402
import do_noi_dung_crushed as DN  # noqa: E402
def _nap(p, ten):
    sp = importlib.util.spec_from_file_location(ten, p); m = importlib.util.module_from_spec(sp)
    sys.path.insert(0, str(Path(p).parent)); sp.loader.exec_module(m); return m
X82 = _nap(next((ROOT / "experiments").glob("ALN-EXP-082_*/gop_moi.py")), "x082")
G6 = X82._mod("ALN-EXP-046_*/g.py", "g046")
anh, refs, bd, G, raw, mdir, seeds, no = G6.nap_tap("q4")
a = [x for x in anh if x["ma"] == "Q23"][0]
OUT = ROOT / "runs/tin1061"; OUT.mkdir(parents=True, exist_ok=True); DV.OUT_TMP = OUT
SOI = 71.1   # chi_muc kho_ve (EXP-044 bảng video)
im = cv2.imread(str(ROOT / "data/raw/linevue" / a["path"])); H, W = im.shape[:2]
mk = cv2.imread(str(mdir / "Q23.png"), 0) > 0
p = OUT / "q23.png"; cv2.imwrite(str(p), im)
DV.V3.K = 2.0
kq = DV.V3.do("q23", {"path": str(p), "box": None, "soi": SOI}, mask=mk, out=OUT / "px", ve_hinh=False)
VUNG = [("F038", "Andy: crushed vừa", [931.9, 210.6, 43.0, 88.6]),
        ("F109", "Andy: deposit", [899.8, 717.8, 284.4, 284.4]),
        ("F124", "Andy: deposit", [951.2, 562.1, 200.8, 436.1])]
VUNG += [(f"G{i}", "GPT", b) for i, b in enumerate(G.get("Q23", []))]
g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(np.float32)
def tin(v, b):
    cx, cy = v["tam_xy"]; x, y, w, h = b; return x <= cx <= x+w and y <= cy <= y+h
rows = []
for ten, nguon, b in VUNG:
    b = [int(round(t)) for t in b]
    V = [v for v in kq["vet"] if tin(v, b) and v["ti_le_tuong_phan"] >= 0.30]
    s = [v for v in V if v["loai"] != "toi"]; t = [v for v in V if v["loai"] == "toi"]
    f = DV.dac_tinh(im, b, SOI, path=p) or {}
    d = DN.dac_trung(g, b, SOI) or {}
    r = {"vung": ten, "nguon": nguon, "rong_soi": round(min(b[2], b[3]) / SOI, 2), "dai_soi": round(max(b[2], b[3]) / SOI, 2),
         "dai_rong": round(max(b[2], b[3]) / max(1, min(b[2], b[3])), 1), "vet_sang": len(s), "vet_toi": len(t),
         "tl_sang": round(max([v["ti_le_tuong_phan"] for v in s] or [0]), 2), "tl_toi": round(max([v["ti_le_tuong_phan"] for v in t] or [0]), 2),
         "toi_soi2": round(sum(v["so_px"] for v in t) / SOI**2, 3), "sang_soi2": round(sum(v["so_px"] for v in s) / SOI**2, 3),
         "coh": round(d.get("coh", np.nan), 2), "canh": round(d.get("canh", np.nan), 2),
         "sang_noi": f.get("do_sang_noi"), "bong_min": f.get("bong_min"), "lom_toi": f.get("do_toi_lom"), "C": f.get("C_vet"), "dL": f.get("dL")}
    rows.append(r); print(r)
(HERE / "q23_phan_lop.json").write_text(json.dumps(rows, ensure_ascii=False, indent=1, default=float), encoding="utf-8")
v = im.copy()
for ten, nguon, b in VUNG:
    x, y, w, h = [int(t) for t in b]
    col = (0, 0, 255) if ten == "F038" else (0, 165, 255) if ten.startswith("F") else (255, 0, 255)
    cv2.rectangle(v, (x, y), (x+w, y+h), col, 2); cv2.putText(v, ten, (x+2, y+16), cv2.FONT_HERSHEY_SIMPLEX, 0.55, col, 2)
cv2.imwrite(str(HERE / "q23_phan_lop.png"), v[:, 780:1260])
