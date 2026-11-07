#!/usr/bin/env python3
"""ALN-RPT-027 Phụ lục B — kiểm giả thuyết Andy "Scratch / Abrasion chính là long scratch Hydro" (và gouge / scraping → crushed)
bằng ảnh HYDRO có lớp chuyên gia (chỉ đọc log, 0 USD).

Nguồn: ALN-EXP-017 nhánh M2 — `gpt-6.1-sol` mô tả TỰ DO (evidence + free_text) + trả lời thuộc tính T1–T11 cho 236 vết Hydro
(box chuyên gia, 3 lượt / vết = 708 lượt), KHÔNG bị bắt chọn tên lớp. Phụ: nhánh M1 (chọn lớp + evidence) — evidence bị neo vào lớp đã chọn.
Hỏi: GPT dùng chữ X thì lớp Hydro thật của vết là gì? (precision theo chữ) · lớp Hydro Y được GPT tả bằng chữ gì? (recall theo lớp).

  python docs/records/reports/ALN-RPT-027_20261106_PARETO_TEN_GPT_LINEVUE/kiem_hydro.py"""
import collections
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
HERE = Path(__file__).resolve().parent
RUN = ROOT / "runs/ALN-EXP-017/chinh"
HO = (("scratch", r"scratch"), ("abrasion", r"abras|abrad|\bworn\b|\bwear|scuff"), ("gouge", r"goug"), ("groove", r"groov"), ("scrape", r"scrap"),
      ("dent / crush / flatten", r"\bdent|\bcrush|\bflatten|\bpressed\b|\bcompress|\bdeform|\bsquash"))
LOP = ("long scratch", "crushed", "broken strand", "deposit", "welded strand", "spaced strand", "bent strand")


def main():
    don_vi = {u["id"]: u for u in map(json.loads, (RUN / "don_vi.jsonl").read_text(encoding="utf-8").splitlines()) if u}
    rows = [json.loads(x) for x in (RUN / "goi_ten.jsonl").read_text(encoding="utf-8").splitlines() if x.strip()]
    kq = {}
    for nhanh in ("M2", "M1"):
        r = [x for x in rows if x["nhanh"] == nhanh and x.get("parsed") and x["don_vi"] in don_vi]
        bang = {lop: {h: 0 for h, _ in HO} | {"n": 0} for lop in LOP}
        thuoc = {lop: collections.Counter() for lop in LOP}
        for x in r:
            lop = don_vi[x["don_vi"]]["lop"]
            p = x["parsed"]
            txt = " ".join(str(p.get(k, "")) for k in ("evidence", "free_text")).lower()
            bang[lop]["n"] += 1
            for h, rx in HO:
                bang[lop][h] += bool(re.search(rx, txt))
            a = p.get("attributes") or {}
            for t in ("T7_flattened", "T8_groove_along"):
                thuoc[lop][f"{t}={a.get(t)}"] += 1
        theo_chu = {}
        for h, _ in HO:
            tong = sum(bang[l][h] for l in LOP)
            theo_chu[h] = {"luot": tong, "theo_lop": {l: bang[l][h] for l in LOP if bang[l][h]}}
        chon = None
        if nhanh == "M1":
            chon = {}
            for h, rx in HO:
                c = collections.Counter()
                for x in r:
                    txt = " ".join(str(x["parsed"].get(k, "")) for k in ("evidence", "free_text")).lower()
                    if re.search(rx, txt):
                        c[(don_vi[x["don_vi"]]["lop"], x["parsed"].get("label"))] += 1
                chon[h] = {f"{a} → GPT chọn {b}": n for (a, b), n in c.most_common(8)}
        kq[nhanh] = {"chu_x_lop_that_x_lop_chon": chon, "luot": len(r), "theo_lop": bang, "theo_chu": theo_chu, "thuoc_tinh": {l: dict(v) for l, v in thuoc.items()} if nhanh == "M2" else None}
    (HERE / "kiem_hydro.json").write_text(json.dumps(kq, ensure_ascii=False, indent=1), encoding="utf-8")
    ve(kq)
    for nh, v in kq.items():
        print("==", nh, v["luot"])
        for l in LOP:
            b = v["theo_lop"][l]
            print(f"  {l:14s} n={b['n']:3d} " + " ".join(f"{h}={b[h]}" for h, _ in HO))
        for h, c in v["theo_chu"].items():
            print("  chữ", h, c)
        if v.get("chu_x_lop_that_x_lop_chon"):
            for h, c in v["chu_x_lop_that_x_lop_chon"].items():
                print("  M1 chữ", h, c)
        if v["thuoc_tinh"]:
            for l, c in v["thuoc_tinh"].items():
                print("  T", l, c)


def ve(kq):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np
    v = kq["M1"]
    fig, axs = plt.subplots(1, 2, figsize=(13, 4.2))
    # trái: lớp Hydro thật → % lượt có chữ
    m = np.array([[v["theo_lop"][l][h] / max(1, v["theo_lop"][l]["n"]) for h, _ in HO] for l in LOP])
    axs[0].imshow(m, cmap="Blues", vmin=0, vmax=1, aspect="auto")
    for i in range(len(LOP)):
        for j in range(len(HO)):
            axs[0].text(j, i, f"{v['theo_lop'][LOP[i]][HO[j][0]]}\n{m[i, j]:.0%}", ha="center", va="center", fontsize=7)
    axs[0].set_xticks(range(len(HO)), [h for h, _ in HO], rotation=20, ha="right", fontsize=8)
    axs[0].set_yticks(range(len(LOP)), [f"{l} ({v['theo_lop'][l]['n']})" for l in LOP], fontsize=8)
    axs[0].set_title("Lớp Hydro thật → % lượt GPT dùng chữ trong câu mô tả (M1)", fontsize=9)
    # phải: chữ → lớp Hydro thật (%)
    m2 = np.array([[v["theo_chu"][h]["theo_lop"].get(l, 0) / max(1, v["theo_chu"][h]["luot"]) for l in LOP] for h, _ in HO])
    axs[1].imshow(m2, cmap="Oranges", vmin=0, vmax=1, aspect="auto")
    for i in range(len(HO)):
        for j in range(len(LOP)):
            c = v["theo_chu"][HO[i][0]]["theo_lop"].get(LOP[j], 0)
            if c:
                axs[1].text(j, i, f"{c}\n{m2[i, j]:.0%}", ha="center", va="center", fontsize=7)
    axs[1].set_xticks(range(len(LOP)), LOP, rotation=25, ha="right", fontsize=8)
    axs[1].set_yticks(range(len(HO)), [f"{h} ({v['theo_chu'][h]['luot']})" for h, _ in HO], fontsize=8)
    axs[1].set_title("GPT dùng chữ → lớp Hydro thật của vết (%)", fontsize=9)
    fig.suptitle("Kiểm trên HYDRO (ALN-EXP-017, 236 vết chuyên gia × 3 lượt, gpt-6.1-sol)", fontsize=10)
    fig.tight_layout()
    fig.savefig(HERE / "figs" / "p5_kiem_hydro.png", dpi=130)
    plt.close(fig)


if __name__ == "__main__":
    main()
