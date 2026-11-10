"""ALN-223 — ghép phiếu Andy (tam_kiem_223_phieu.csv) với khoá số đo → ngưỡng "thấy" + đặc trưng tách "lỗi".
Ra: runs/ALN-EXP-065/tam_kiem_223/ghep.json + figs/tam_kiem_223/ket_qua.png. CPU, 0 USD.
"""
import csv
import json
from pathlib import Path

import numpy as np

EXP = Path(__file__).resolve().parent
ROOT = EXP.parents[1]
OUT = ROOT / "runs/ALN-EXP-065/tam_kiem_223"
_FS = EXP / "tam_kiem_223_sua.json"
SUA = json.loads(_FS.read_text(encoding="utf-8"))["sua"] if _FS.exists() else {}


def auc(pos, neg):
    pos, neg = np.asarray(pos, float), np.asarray(neg, float)
    if len(pos) == 0 or len(neg) == 0:
        return None
    return float(((pos[:, None] > neg[None, :]).mean() + 0.5 * (pos[:, None] == neg[None, :]).mean()))


def main():
    khoa = {v["o"]: v for v in json.loads((OUT / "khoa.json").read_text(encoding="utf-8"))["o"]}
    rows = []
    with open(EXP / "tam_kiem_223_phieu.csv", encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            v = khoa[r["o"]]
            thay_raw, loi_raw = r["thay (ro / mo / khong)"].strip(), r["loi (co / khong / khong_chac)"].strip()
            thay = thay_raw.split()[0]
            loi = loi_raw.split()[0]
            ghi = (thay_raw[len(thay):] + " " + loi_raw[len(loi):] + " " + r.get("ghi_chu", "")).strip()
            if r["o"] in SUA:   # Andy sửa sau khi xem ô lệch (tam_kiem_223_sua.json)
                s_ = SUA[r["o"]]
                thay, loi, ghi = s_["thay"], s_["loi"], (ghi + " [Andy sửa: " + s_["ghi"] + "]").strip()
            # cặp tối–sáng: có vết sáng (cùng ảnh) tâm cách tâm vết tối ≤ 0,3 sợi
            k = json.loads((OUT / "pixel" / f"{v['nguon']}.json").read_text(encoding="utf-8"))
            cx, cy = v["tam_xy"]
            sang = [s for s in k["vet"] if s["loai"] == "sang"]
            dmin = min((np.hypot(s["tam_xy"][0] - cx, s["tam_xy"][1] - cy) for s in sang), default=1e9) / v["soi_px"]
            bx, by, bw, bh = v["x"]
            rows.append({"o": r["o"], "thay": thay, "loi": loi, "ghi": ghi, "nguon": v["nguon"],
                         "tl": v["ti_le_tuong_phan"], "z": v["z_tb"], "dai_soi": v["dai_soi"], "so_px": v["so_px"],
                         "mep_soi": v["mep_soi"], "cap_sang_soi": round(float(dmin), 3), "doc_ngang": round(bh / max(1, bw), 2)})
    ro = [r for r in rows if r["thay"] == "ro"]
    khong_ro = [r for r in rows if r["thay"] != "ro"]
    ket = {"n": len(rows), "dem_thay": {t: sum(r["thay"] == t for r in rows) for t in ("ro", "mo", "khong")},
           "dem_loi": {t: sum(r["loi"] == t for r in rows) for t in ("co", "khong", "khong_chac")}}
    # (1) THẤY: rõ vs (mờ + không) theo tl / |z|
    ket["thay_auc"] = {f: round(auc([abs(r[f]) for r in ro], [abs(r[f]) for r in khong_ro]), 3) for f in ("tl", "z", "dai_soi", "so_px")}
    tls = sorted({r["tl"] for r in rows})
    best = None
    for t in tls:
        dung = sum((r["tl"] >= t) == (r["thay"] == "ro") for r in rows)
        if best is None or dung > best[1]:
            best = (t, dung)
    ket["nguong_tl_ro"] = {"tl": round(best[0], 3), "dung": best[1], "tren": len(rows)}
    ket["tl_theo_thay"] = {t: [round(float(np.min(x)), 3), round(float(np.median(x)), 3), round(float(np.max(x)), 3)]
                           for t in ("ro", "mo", "khong") if (x := [r["tl"] for r in rows if r["thay"] == t])}
    # (2) LỖI trong nhóm RÕ: co vs khong (bỏ khong_chac + ô Andy ghi "khe")
    co = [r for r in ro if r["loi"] == "co" and "khe" not in r["ghi"]]
    kh = [r for r in ro if r["loi"] == "khong"]
    ket["loi_trong_ro"] = {"co": len(co), "khong": len(kh),
                           "auc": {f: (round(a, 3) if (a := auc([abs(r[f]) for r in co], [abs(r[f]) for r in kh])) is not None else None)
                                   for f in ("tl", "z", "dai_soi", "so_px", "mep_soi", "doc_ngang")},
                           "auc_gan_cap_sang": (round(a, 3) if (a := auc([-r["cap_sang_soi"] for r in co], [-r["cap_sang_soi"] for r in kh])) is not None else None),
                           "co_cap_sang_0_3": {"co": sum(r["cap_sang_soi"] <= 0.3 for r in co), "khong": sum(r["cap_sang_soi"] <= 0.3 for r in kh)}}
    ket["o"] = rows
    (OUT / "ghep.json").write_text(json.dumps(ket, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({x: y for x, y in ket.items() if x != "o"}, ensure_ascii=False, indent=1))
    for r in sorted(rows, key=lambda r: r["tl"]):
        print(r["o"], r["thay"], r["loi"], f"tl {r['tl']:.2f} z {r['z']:.2f} dài {r['dai_soi']:.2f} cặp {r['cap_sang_soi']:.2f} mép {r['mep_soi']:.2f}", r["ghi"])
    ve(rows, ket)


def ve(rows, ket):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(1, 2, figsize=(14, 5.5))
    mau = {"ro": "tab:red", "mo": "tab:orange", "khong": "tab:gray"}
    yv = {"ro": 2, "mo": 1, "khong": 0}
    rng = np.random.default_rng(0)
    for r in rows:
        ax[0].scatter(r["tl"], yv[r["thay"]] + rng.uniform(-0.15, 0.15), color=mau[r["thay"]], s=40)
        ax[0].annotate(r["o"], (r["tl"], yv[r["thay"]]), fontsize=6, xytext=(2, 6), textcoords="offset points")
    t = ket["nguong_tl_ro"]["tl"]
    ax[0].axvline(t, ls=":", color="k")
    ax[0].set_yticks([0, 1, 2]); ax[0].set_yticklabels(["không thấy", "mờ", "rõ"])
    ax[0].set_xlabel("tỉ lệ tương phản (nền − vết) / nền")
    ax[0].set_title(f"Andy thấy ↔ tỉ lệ tương phản (35 ô)\nngưỡng tách rõ tốt nhất ≈ {t:.2f} · đúng {ket['nguong_tl_ro']['dung']}/{ket['nguong_tl_ro']['tren']} · AUC {ket['thay_auc']['tl']}")
    m2 = {"co": "tab:green", "khong": "tab:gray", "khong_chac": "tab:purple"}
    for r in rows:
        if r["thay"] != "ro":
            continue
        mk = "x" if "khe" in r["ghi"] or "biên" in r["ghi"] else "o"
        ax[1].scatter(r["tl"], min(r["cap_sang_soi"], 1.2), color=m2[r["loi"]], marker=mk, s=50,
                      label=r["loi"] if mk == "o" else None)
        ax[1].annotate(r["o"], (r["tl"], min(r["cap_sang_soi"], 1.2)), fontsize=6, xytext=(3, 3), textcoords="offset points")
    h, l_ = ax[1].get_legend_handles_labels()
    u = dict(zip(l_, h))
    ax[1].legend(u.values(), [{"co": "lỗi", "khong": "không lỗi", "khong_chac": "không chắc"}[k] for k in u], fontsize=8)
    ax[1].set_xlabel("tỉ lệ tương phản"); ax[1].set_ylabel("khoảng cách tới vết sáng gần nhất (sợi; ≥ 1,2 = không có)")
    ax[1].set_title("Trong nhóm RÕ: lỗi ↔ không lỗi\n× = Andy ghi khe giữa sợi / vết trên biên cáp")
    fig.suptitle("ALN-223 — ghép tấm kiểm Andy (phiên 33) với số đo pixel v3", fontsize=11)
    fig.tight_layout()
    fig.savefig(EXP / "figs/tam_kiem_223/ket_qua.png", dpi=100)


if __name__ == "__main__":
    main()
