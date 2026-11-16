"""ALN-EXP-138 — so máy (BOX / KHỐI) với GPT trên CÙNG box (Andy Tin #1874). Chỉ đọc kết quả đã lưu, 0 USD, không gọi GPT.
GPT: A0_cũ = tên GPT tự do RPT-030 → quy đổi DT04 (`ten_lop.quy_doi`) · EXP-134 v2 A / B (prompt lớp đóng, 16/11).
Chỉ box GPT từng gọi (box gốc RPT-030); 122 box vòng 1–3 (RF-DETR) không có kết quả GPT → không vào bảng này.
    python experiments/ALN-EXP-138_…/so_gpt.py → runs/ALN-EXP-138/so_gpt.json"""
import csv, json, sys
from collections import Counter
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[1]; sys.path.insert(0, str(ROOT / "src")); sys.path.insert(0, str(HERE))
from autoline.ten_lop import quy_doi  # noqa: E402
import goi_lop_khoi as G  # noqa: E402
d = json.loads((ROOT / "runs/ALN-EXP-138/du_doan.json").read_text(encoding="utf-8"))
y = dict(zip(d["ids"], d["y"])); vid = dict(zip(d["ids"], d["video"]))
nguon = {}
gpt = {"A0_cu_ten_tu_do": {x["ID"]: quy_doi(x["ten_gpt_goc"]) for x in csv.DictReader(open(ROOT / "docs/records/reports/ALN-RPT-030_20261106_BANG_QUAN_SAT_TEN_GPT/danh_dau_andy_v3_20261107.csv", encoding="utf-8-sig"))}}
for nh in ("A", "B"):
    gpt[f"EXP134_{nh}"] = {}
for l in (ROOT / "runs/ALN-EXP-134/v11/ket.jsonl").read_text(encoding="utf-8").splitlines():
    r = json.loads(l)
    for cid, v in r["ket"].items():
        gpt[f"EXP134_{r['nhanh']}"][r["box_map"][cid]] = v["lop"]
chung = sorted(set(y) & set(gpt["A0_cu_ten_tu_do"]) & set(gpt["EXP134_A"]))
yy = [y[i] for i in chung]
nguon_bo = {**{t: [dict(zip(d["ids"], d[t]))[i] for i in chung] for t in ("C2_BOX", "C3_BOX", "C2_KHOI", "C3_KHOI")},
            **{t: [g[i] for i in chung] for t, g in gpt.items()}}
kq = {"n_box": len(chung), "lop": dict(Counter(yy)), "bo": {t: G.bang(yy, p) for t, p in nguon_bo.items()},
      "ktc_video": G.ktc(yy, {**nguon_bo, "C3_KHOI": nguon_bo["C3_KHOI"], "C3_BOX": nguon_bo["C3_BOX"]}, [vid[i] for i in chung])}
(ROOT / "runs/ALN-EXP-138/so_gpt.json").write_text(json.dumps(kq, ensure_ascii=False, indent=1), encoding="utf-8")
print("box chung:", len(chung), dict(Counter(yy)))
for t, b in kq["bo"].items():
    print(f"{t:16s} macro-F1 {b['macro_f1']:.3f} {kq['ktc_video'].get(t)} · " + " · ".join(f"{L[:5]} {b[L]['recall']:.2f}" for L in G.LOP))
