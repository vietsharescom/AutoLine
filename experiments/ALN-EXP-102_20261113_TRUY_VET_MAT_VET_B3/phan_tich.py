"""EXP-102 — tổng hợp từ vet_mat.csv / box_lifecycle.csv / ket_qua.json → tong_hop.json + hình. Không đổi số đo."""
import json
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
BUOC = ("tho", "gate", "nms", "top7", "u2", "dai_cap", "gop_dai")
TEN = {"tho": "RF thô", "gate": "gate cả ảnh", "nms": "NMS IoU", "top7": "top-7", "u2": "U2", "dai_cap": "dải cáp", "gop_dai": "gộp dài",
       "": "còn tới cuối"}


def main():
    v = pd.read_csv(HERE / "vet_mat.csv", encoding="utf-8-sig")
    b = pd.read_csv(HERE / "box_lifecycle.csv", encoding="utf-8-sig")
    k = json.loads((HERE / "ket_qua.json").read_text(encoding="utf-8"))
    v["buoc_mat_dau_tien"] = v["buoc_mat_dau_tien"].fillna("")
    v["mat_05"] = v["mat_05"].fillna("")
    out = {}
    for tap, g in v.groupby("tap"):
        ns = g["seed"].nunique()
        vet = len(g) / ns
        mat = g[g["buoc_mat_dau_tien"] != ""]
        d = {"vet": vet, "seed": ns, "video": int(g["video"].nunique()), "anh": int(g["anh"].nunique())}
        d["proposal_recall_03"] = round(float((g["iou_tot"] >= 0.3).mean()), 3)
        d["proposal_recall_05"] = round(float((g["iou_tot"] >= 0.5).mean()), 3)
        d["con_phu_cuoi"] = round(float((g["phu_gop_dai"] > 0).mean()), 3)
        d["khong_mat_lan_nao"] = round(float((g["buoc_mat_dau_tien"] == "").mean()), 3)
        d["mat_dau_tien_vet_tb_seed"] = {TEN[s]: round(float((g["buoc_mat_dau_tien"] == s).sum() / ns), 1) for s in BUOC}
        d["L_s_tren_tong_mat"] = {TEN[s]: round(float((mat["buoc_mat_dau_tien"] == s).mean()), 3) for s in BUOC}
        d["mat_dau_tien_iou05_vet_tb_seed"] = {TEN[s]: round(float((g["mat_05"] == s).sum() / ns), 1) for s in BUOC}
        d["loai_khong_phu_tho"] = {x: round(float((g["loai_khong_phu"] == x).sum() / ns), 1) for x in ("khong_gan", "gan_iou_thap")}
        d["phu_lai_sau_gop_tb_seed"] = round(float(g["phu_lai_sau_gop"].sum() / ns), 1)
        # theo seed
        d["theo_seed"] = {int(s): {TEN[x]: int((gg["buoc_mat_dau_tien"] == x).sum()) for x in BUOC} for s, gg in g.groupby("seed")}
        # theo cỡ (dài theo sợi)
        g = g.assign(nhom=pd.cut(g["dai_soi"], [0, 3, 10, 1e9], labels=["< 3 sợi", "3–10 sợi", "≥ 10 sợi"], right=False))
        d["theo_co"] = {str(n): {"vet_tb_seed": round(len(gg) / ns, 1), **{TEN[s]: round(float((gg["buoc_mat_dau_tien"] == s).sum() / ns), 1)
                                                                          for s in BUOC}, "con": round(float((gg["buoc_mat_dau_tien"] == "").sum() / ns), 1)}
                        for n, gg in g.groupby("nhom", observed=True)}
        # theo video
        d["theo_video"] = {str(vd): {"vet_tb_seed": round(len(gg) / ns, 1), "proposal_03": round(float((gg["iou_tot"] >= 0.3).mean()), 2),
                                     "khong_mat": round(float((gg["buoc_mat_dau_tien"] == "").mean()), 2),
                                     "mat_nhieu_nhat": TEN[gg.loc[gg["buoc_mat_dau_tien"] != "", "buoc_mat_dau_tien"].mode().iloc[0]]
                                     if (gg["buoc_mat_dau_tien"] != "").any() else "—"} for vd, gg in g.groupby("video")}
        # top-7: box bị loại vì top-7 — có ghép vết không; điểm
        bt = b[(b["tap"] == tap)]
        nb = bt.groupby(["seed", "anh"]).size()
        d["box_tho_moi_anh_tb"] = round(float(nb.mean()), 1)
        tk = bt[bt["ly_do"] == "topk"]
        d["box_bi_top7_moi_anh_tb"] = round(float(tk.groupby(["seed", "anh"]).size().reindex(nb.index, fill_value=0).mean()), 1)
        d["anh_tong"] = int(bt["anh"].nunique())
        d["box_bi_top7_ghep_vet_03_ti_le"] = round(float(tk["ghep_vet_03"].mean()), 3) if len(tk) else None
        gt = bt[bt["ly_do"] == "gate"]
        d["anh_bi_gate_tb_seed"] = round(gt.groupby(["seed"])["anh"].nunique().sum() / ns, 1) if len(gt) else 0
        d["box_bi_gate_ghep_vet_03_ti_le"] = round(float(gt["ghep_vet_03"].mean()), 3) if len(gt) else None
        d["diem_max_anh_bi_gate"] = round(float(gt.groupby(["seed", "anh"])["diem"].max().median()), 3) if len(gt) else None
        # vết mất ở top-7: hạng điểm của box phủ tốt nhất
        mt = g[g["buoc_mat_dau_tien"] == "top7"]
        d["vet_mat_top7_diem_rf_tot_trung_vi"] = round(float(mt["diem_rf_tot"].median()), 3) if len(mt) else None
        d["final_R"] = k[tap]["final_R_tb"]
        d["final_R_EXP092"] = k[tap]["final_R_EXP092"]
        out[tap] = d
    (HERE / "tong_hop.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    ve(out)
    print(json.dumps(out, ensure_ascii=False, indent=1)[:6000])


def ve(out):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    FIG = HERE / "figs"
    FIG.mkdir(exist_ok=True)
    fig, ax = plt.subplots(1, 2, figsize=(12, 4.2))
    for a, tap in zip(ax, ("pilot", "q4")):
        d = out[tap]
        con = d["vet"]
        x, y, mau = [], [], []
        for s in BUOC:
            m = d["mat_dau_tien_vet_tb_seed"][TEN[s]]
            x.append(TEN[s])
            y.append(m)
        conlai = [con]
        for m in y:
            conlai.append(conlai[-1] - m)
        a.bar(range(len(BUOC)), y, bottom=conlai[1:], color=["#b42318" if m >= 0.2 * sum(y) else "#e4a39c" for m in y])
        a.plot(range(len(BUOC)), conlai[1:], "k.-", lw=1)
        for i, m in enumerate(y):
            if m:
                a.text(i, conlai[i + 1] + m / 2, f"−{m:g}", ha="center", va="center", fontsize=9, color="white" if m >= 3 else "black")
        a.axhline(con, color="#888", lw=0.8, ls="--")
        a.set_xticks(range(len(BUOC)), x, rotation=25, fontsize=9)
        a.set_ylim(0, con * 1.08)
        a.set_title(f"{tap}: {con:g} vết · còn phủ cuối {conlai[-1]:.1f} (TB seed, IoU 0,3)", fontsize=10)
        a.set_ylabel("số vết còn phủ")
    fig.suptitle("EXP-102 — vết thật mất ở bước nào của Hạng 1 (đỏ đậm = bước làm mất ≥ 20 % số vết mất)", fontsize=11)
    fig.tight_layout()
    fig.savefig(FIG / "thac_nuoc.png", dpi=130)
    plt.close(fig)


if __name__ == "__main__":
    main()
