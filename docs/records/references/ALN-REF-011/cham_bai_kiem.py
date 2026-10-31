"""ALN-FID-007 §3.6 (T10): cham bai_kiem_andy.json voi dap_an.json. Chi bao, khong diem tong, khong dat / truot.
Chay: python docs/records/references/ALN-REF-011/cham_bai_kiem.py [2]   (2 = bai kiem 2)"""
import collections
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
hau = "_2" if sys.argv[1:] == ["2"] else ""
dap = json.loads((HERE / f"dap_an{hau}.json").read_text(encoding="utf-8"))["bai"]
bai = {x["q"]: x for x in json.loads((HERE / f"bai_kiem_andy{hau}.json").read_text(encoding="utf-8"))}
lop = collections.defaultdict(lambda: [0, 0])
nham, sai_muc = collections.Counter(), []
for i, d in enumerate(dap):
    b = bai[i]
    c = lop[d["lop"]]
    c[1] += 1
    if b["lop"] == d["lop"]:
        c[0] += 1
        if b["muc"] != d["muc"]:
            sai_muc.append((i + 1, d["lop"], d["muc"], b["muc"]))
    else:
        nham[(d["lop"], b["lop"])] += 1
        print(f"cau {i + 1}: dap an {d['lop']} / {d['muc']} — Andy {b['lop']} / {b['muc']} — {d['tep'].split('/')[-1]} {d['ma_vet']}")
print("theo lop (dung / so cau):", {k: tuple(v) for k, v in sorted(lop.items())})
print("nham lop (dap an -> Andy):", dict(nham))
print("dung lop sai muc (cau, lop, dap an, Andy):", sai_muc)
print("khong chac:", sum("khong_chac" in (x["lop"], x["muc"]) for x in bai.values()), "| de trong:", sum(not x["lop"] or not x["muc"] for x in bai.values()))
