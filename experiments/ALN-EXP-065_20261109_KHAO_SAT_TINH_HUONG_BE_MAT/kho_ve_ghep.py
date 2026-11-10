"""ALN-224 — ghép phiếu Andy (kho_ve_phieu_v2.csv) với số đo từng vết (khoa_tam_kiem.json).
Chuẩn hoá tên Andy ghi → nhóm loại (giữ nguyên văn trong cột ten_andy). So đặc trưng: lỗi vs không lỗi · mốc đen vs scratch.
Ra: runs/ALN-EXP-065/kho_ve_do/ghep.json + figs/kho_ve/ghep.png. CPU, 0 USD.
"""
import csv
import json
import unicodedata
from collections import Counter
from pathlib import Path

import numpy as np

EXP = Path(__file__).resolve().parent
ROOT = EXP.parents[1]
OUT = ROOT / "runs/ALN-EXP-065/kho_ve_do"
DT = ["ti_le_tuong_phan", "z_abs", "so_px", "dai_soi", "mep_soi", "cap_soi", "nham_cuc_bo"]


def kd(s):
    s = unicodedata.normalize("NFD", s.lower())
    return "".join(c for c in s if unicodedata.category(c) != "Mn").replace("đ", "d").strip()


def loai(ten, loi):
    t = kd(ten)
    if "crush" in t or "hom" in t:
        return "crush"
    if "scratch" in t or "xuoc den" in t or "giong scratch" in t:
        return "scratch" if loi == "co" else "xuoc_doc_khong_chac"
    if "abras" in t:
        return "abrasion"
    if "moc" in t or "bong canh" in t:
        return "moc_den"
    if "sang" in t:
        return "sang_khong_loi"
    return "khac"


def auc(p, n):
    p, n = np.asarray(p, float), np.asarray(n, float)
    if len(p) == 0 or len(n) == 0:
        return None
    return round(float(((p[:, None] > n[None, :]).mean() + 0.5 * (p[:, None] == n[None, :]).mean())), 3)


def main():
    khoa = {v["o"]: v for v in json.loads((OUT / "khoa_tam_kiem.json").read_text(encoding="utf-8"))}
    rows = []
    with open(EXP / "kho_ve_phieu_v2.csv", encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            v = khoa[r["o"]]
            loi = kd(r["loi (co / khong / khong_chac)"]).replace(" ", "_")
            loi = {"co": "co", "khong": "khong"}.get(loi, "khong_chac" if "chac" in loi else loi)
            ten = r["ten_defect (bui / moc / deposit / abrasion / scratch / khac)"].strip()
            rows.append({"o": r["o"], "thay": kd(r["thay (ro / mo / khong)"]), "loi": loi, "ten_andy": ten,
                         "loai": loai(ten, loi), "ghi_chu": r["ghi_chu"], "vet": v["loai"], "nhom_kho_ve": v["nhom"],
                         "ma_o": v["ma_o_goc"], "bo": v["bo"], "ti_le_tuong_phan": v["ti_le_tuong_phan"], "z_abs": abs(v["z_tb"]),
                         "so_px": v["so_px"], "dai_soi": v["dai_soi"], "mep_soi": v["mep_soi"], "cap_soi": min(v["cap_soi"], 3.0),
                         "nham_cuc_bo": v["nham_cuc_bo"]})
    ket = {"n": len(rows), "thay": Counter(r["thay"] for r in rows), "loi": Counter(r["loi"] for r in rows),
           "loai": Counter(r["loai"] for r in rows),
           "loai_x_vet": Counter(f"{r['loai']}|{r['vet']}" for r in rows),
           "loai_x_nhom_kho_ve": Counter(f"{r['loai']}|{r['nhom_kho_ve']}" for r in rows)}
    co = [r for r in rows if r["loi"] == "co"]
    kh = [r for r in rows if r["loi"] == "khong"]
    ket["auc_loi_vs_khong"] = {d: auc([r[d] for r in co], [r[d] for r in kh]) for d in DT}
    sc = [r for r in rows if r["loai"] == "scratch"]
    mo = [r for r in rows if r["loai"] == "moc_den"]
    ket["auc_scratch_vs_moc"] = {d: auc([r[d] for r in sc], [r[d] for r in mo]) for d in DT}
    ket["trung_vi_theo_loai"] = {l: {d: round(float(np.median([r[d] for r in rows if r["loai"] == l])), 3) for d in DT}
                                 for l in sorted({r["loai"] for r in rows})}
    ket["o"] = rows
    (OUT / "ghep.json").write_text(json.dumps(ket, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({k: v for k, v in ket.items() if k != "o"}, ensure_ascii=False, indent=1))
    ve(rows)


def ve(rows):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    mau = {"scratch": "tab:red", "moc_den": "tab:gray", "abrasion": "tab:cyan", "crush": "tab:purple",
           "sang_khong_loi": "gold", "xuoc_doc_khong_chac": "tab:orange", "khac": "k"}
    ten = {"scratch": "scratch (lỗi)", "moc_den": "mốc đen (không lỗi)", "abrasion": "abrasion", "crush": "crush",
           "sang_khong_loi": "sáng nhẹ (không lỗi)", "xuoc_doc_khong_chac": "vết đen xước dọc (không chắc)", "khac": "khác"}
    fig, ax = plt.subplots(1, 2, figsize=(14, 6))
    for l in mau:
        L = [r for r in rows if r["loai"] == l]
        if not L:
            continue
        mk = ["o" if r["vet"] == "toi" else "^" for r in L]
        for r, m in zip(L, mk):
            ax[0].scatter(r["ti_le_tuong_phan"], r["z_abs"], color=mau[l], marker=m, s=55)
            ax[1].scatter(r["dai_soi"], r["nham_cuc_bo"], color=mau[l], marker=m, s=55)
        ax[0].scatter([], [], color=mau[l], label=f"{ten[l]} ({len(L)})")
    for r in rows:
        ax[0].annotate(r["o"], (r["ti_le_tuong_phan"], r["z_abs"]), fontsize=6, xytext=(2, 2), textcoords="offset points")
        ax[1].annotate(r["o"], (r["dai_soi"], r["nham_cuc_bo"]), fontsize=6, xytext=(2, 2), textcoords="offset points")
    ax[0].set_xlabel("tỉ lệ tương phản"); ax[0].set_ylabel("|z| (độ lệch / độ nhám)")
    ax[0].set_title("Loại Andy chấm theo tương phản ↔ |z|  (● vết tối · ▲ vết sáng)")
    ax[1].set_xlabel("độ dài vết (sợi)"); ax[1].set_ylabel("độ nhám cục bộ / độ nhám vùng")
    ax[1].set_title("Loại Andy chấm theo độ dài ↔ độ nhám quanh vết")
    ax[0].legend(fontsize=8)
    fig.suptitle("ALN-224 — 40 vết lỗi khó vẽ, Andy chấm loại (phiên 33)", fontsize=11)
    fig.tight_layout()
    fig.savefig(EXP / "figs/kho_ve/ghep.png", dpi=100)


if __name__ == "__main__":
    main()
