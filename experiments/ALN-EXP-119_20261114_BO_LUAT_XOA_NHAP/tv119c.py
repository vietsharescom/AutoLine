"""ALN-EXP-119 §7 — phân bố HẠNG của box đúng tốt nhất mỗi vết (cấu hình B, xếp theo điểm RF) — Grok P1 (Andy Tin #1588).
Hạng = vị trí trong danh sách box sau NMS IoU 0,5 + lọc tâm trong dải cáp 8 px, sắp điểm RF giảm dần (đúng thứ tự B hiện top-7).
Box đúng = IoU ≥ 0,3 với vết (QĐ 161); hạng của vết = hạng box đúng TỐT NHẤT (nhỏ nhất). Không có box IoU ≥ 0,3 → "không có".
Chạy: python experiments/ALN-EXP-119_20261114_BO_LUAT_XOA_NHAP/tv119c.py → ket_qua_hang.json · figs/hang_vet_dung.png
"""
import json
import sys
from collections import Counter
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import tv119 as V  # noqa: E402

NHOM = [(1, 7, "1–7 (hiện ngay)"), (8, 15, "8–15"), (16, 30, "16–30"), (31, 50, "31–50"), (51, 10 ** 9, "> 50")]


def nhom(h):
    if h is None:
        return "không có box"
    return next(t for a, b, t in NHOM if a <= h <= b)


def chay(G6, cf, tap):
    anh, refs, bd, _G, raw, mdir, seeds, no = G6.nap_tap(tap)
    masks = {a["ma"]: G6._mask_gian(mdir / f"{a['ma']}.png", cf["loc_dai_cap_k_px"]) for a in anh}
    dong = []
    for s in seeds:
        R = raw(s)
        for a in anh:
            m = a["ma"]
            rf0 = [{"id": f"R{i}", "box": list(b["box"]), "score": b["score"]} for i, b in enumerate(R.get(m, []))]
            t = G6.truy_vet_anh([], rf0, {"gate": None, "iom": cf["rf"]["iom"], "top_k": None}, mask=None, khe_px=None, nms="iou", u2="iou")
            ds = t["buoc"]["iom"]                                    # sau NMS, đã sắp điểm RF giảm dần
            mk = masks[m]
            if mk is not None:
                ds = [b for b in ds if 0 <= int(round(b[1] + b[3] / 2)) < mk.shape[0] and 0 <= int(round(b[0] + b[2] / 2)) < mk.shape[1]
                      and mk[int(round(b[1] + b[3] / 2)), int(round(b[0] + b[2] / 2))]]
            nv = len(refs[m])
            for r in refs[m]:
                h = next((i + 1 for i, b in enumerate(ds) if G6._iou(b, r["box"]) >= 0.3), None)
                dong.append({"tap": tap, "seed": s, "anh": m, "video": a["video"], "vet": r["id"], "hang": h, "so_box": len(ds), "vet_anh": nv})
        print(tap, "seed", s, "xong", flush=True)
    return dong


def tom(dong):
    c = Counter(nhom(d["hang"]) for d in dong)
    n = len(dong)
    hs = [d["hang"] for d in dong if d["hang"] is not None]
    return {"n": n, "nhom": {t: round(c.get(t, 0) / n, 3) for _, _, t in NHOM} | {"không có box": round(c.get("không có box", 0) / n, 3)},
            "hang_p50": float(np.median(hs)) if hs else None, "hang_p75": float(np.percentile(hs, 75)) if hs else None}


def main():
    X82 = V.T._nap(next((V.ROOT / "experiments").glob("ALN-EXP-082_*/gop_moi.py")), "x082")
    G6 = X82._mod("ALN-EXP-046_*/g.py", "g046")
    cf, _ = G6._cau_hinh()
    out = {}
    for tap in ("pilot", "q4"):
        d = chay(G6, cf, tap)
        out[tap] = {"tat_ca": tom(d)}
        for ten, f in (("1–2 vết / ảnh", lambda x: x["vet_anh"] <= 2), ("3–5", lambda x: 3 <= x["vet_anh"] <= 5), ("≥ 6", lambda x: x["vet_anh"] >= 6)):
            sub = [x for x in d if f(x)]
            if sub:
                out[tap][ten] = tom(sub)
        out[tap]["dong"] = d
    (HERE / "ket_qua_hang.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    nh = [t for _, _, t in NHOM] + ["không có box"]
    f, ax = plt.subplots(figsize=(9, 4))
    for j, (tap, c) in enumerate((("pilot", "tab:green"), ("q4", "tab:blue"))):
        v = [out[tap]["tat_ca"]["nhom"][t] for t in nh]
        ax.bar([i + j * 0.4 for i in range(len(nh))], v, width=0.4, color=c, label=f"{tap} ({out[tap]['tat_ca']['n']} vết × seed)")
        for i, x in enumerate(v):
            ax.text(i + j * 0.4, x + 0.01, f"{x:.0%}", ha="center", fontsize=7)
    ax.set_xticks([i + 0.2 for i in range(len(nh))]); ax.set_xticklabels(nh, fontsize=8)
    ax.set_ylabel("tỉ lệ vết"); ax.legend(fontsize=8)
    ax.set_title("Hạng của box đúng tốt nhất mỗi vết — cấu hình B, xếp theo điểm RF", fontsize=10)
    f.tight_layout(); f.savefig(HERE / "figs/hang_vet_dung.png", dpi=90)
    for tap in ("pilot", "q4"):
        print(tap, {k: v for k, v in out[tap].items() if k != "dong"})


if __name__ == "__main__":
    main()
