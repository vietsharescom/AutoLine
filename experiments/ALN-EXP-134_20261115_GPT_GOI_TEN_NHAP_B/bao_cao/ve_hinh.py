"""ALN-EXP-134 v1.1 — hình cho báo cáo Word (0 USD, chỉ đọc tệp đã lưu).
Đọc: runs/ALN-EXP-134/v11/ket.jsonl + cham.json · nhãn Andy v5 (registry exp118_cong_lop) · feature_card_v2_lovo.json · ảnh data/raw/linevue.
Ghi: bao_cao/figs/*.png + bao_cao/so_lieu_bo_sung.json (số tính thêm: 4b theo trạng thái, NON_DEFECT theo lớp / video, ví dụ).

    python experiments/ALN-EXP-134_20261115_GPT_GOI_TEN_NHAP_B/bao_cao/ve_hinh.py
"""
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

import cv2
import matplotlib
import numpy as np

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
ROOT = EXP.parents[1]
sys.path.insert(0, str(ROOT / "src"))
from autoline.ten_lop import kiem_cheo  # noqa: E402

V11 = ROOT / "runs/ALN-EXP-134/v11"
RAW = ROOT / "data/raw/linevue"
FIG = HERE / "figs"
FIG.mkdir(exist_ok=True)
LOP = ["LONG_SCRATCH", "DEPOSIT", "ABRASION"]
V5 = {"long scratch": "LONG_SCRATCH", "scratch": "LONG_SCRATCH", "deposit": "DEPOSIT", "abrasion": "ABRASION"}
# bảng màu mặc định đã kiểm (skill dataviz, palette.md — thứ tự cố định)
C = {"blue": "#2a78d6", "orange": "#eb6834", "aqua": "#1baf7a", "yellow": "#eda100", "red": "#e34948", "gray": "#9a9994"}
INK, INK2 = "#0b0b0b", "#52514e"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "axes.edgecolor": "#c9c8c3", "axes.labelcolor": INK2,
                     "xtick.color": INK2, "ytick.color": INK2, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.grid": True, "grid.color": "#ecebe7", "grid.linewidth": 0.6, "axes.axisbelow": True})


def luu(fig, ten):
    fig.tight_layout()
    fig.savefig(FIG / ten, dpi=160, facecolor="white")
    plt.close(fig)


def nhan_bar(ax, bars, fmt="{:.0%}"):
    for b in bars:
        h = b.get_height()
        ax.text(b.get_x() + b.get_width() / 2, h + 0.015, fmt.format(h), ha="center", va="bottom", fontsize=7.5, color=INK2)


def main():
    k = json.loads((V11 / "cham.json").read_text(encoding="utf-8"))
    nhan_raw = json.loads((ROOT / "runs/ALN-EXP-118/cvat/exp118_cong_lop_khoa_20261115.json").read_text(encoding="utf-8"))["anh"]
    nhan, bbox, anh_cua = {}, {}, {}
    for anh, a in nhan_raw.items():
        for x in a["box"]:
            if x["vong"] == "goc":
                nhan[x["id"]] = V5[x["lop"]]; bbox[x["id"]] = x["bbox"]; anh_cua[x["id"]] = anh
    fc = json.loads((EXP / "feature_card_v2_lovo.json").read_text(encoding="utf-8"))["the"]
    du = defaultdict(dict)
    for l in (V11 / "ket.jsonl").read_text(encoding="utf-8").splitlines():
        r = json.loads(l)
        for cid, v in r["ket"].items():
            du[r["nhanh"]][r["box_map"][cid]] = {"lop": v["lop"], "mo_ta": v.get("mo_ta", ""), "ly_do": v.get("ly_do", ""),
                                                 "do_tin": v.get("do_tin"), "video": r["video"]}
    ids = sorted(set(du["A"]) & set(du["B"]) & set(nhan))
    bo = {"n_box": len(ids)}

    # H1 recall theo lớp — 4 nguồn
    tk = k["tham_khao"]["A0_cu_va_may_EXP118_218_box"]
    s = [("A0_cũ — GPT cũ (tham khảo)", [tk[x]["gpt_cu"] / tk[x]["n"] for x in LOP], C["gray"]),
         ("A — prompt v2 + Class Card", [k["nhanh"]["A"][x]["recall"] for x in LOP], C["blue"]),
         ("B — A + Feature Card", [k["nhanh"]["B"][x]["recall"] for x in LOP], C["orange"]),
         ("Máy EXP-118 DINOv2 (tham khảo)", [tk[x]["may_exp118"] / tk[x]["n"] for x in LOP], C["aqua"])]
    fig, ax = plt.subplots(figsize=(8.2, 3.8))
    w = 0.2
    for i, (t, v, c) in enumerate(s):
        b = ax.bar([j + (i - 1.5) * w for j in range(3)], v, w - 0.02, label=t, color=c)
        nhan_bar(ax, b)
    ax.set_xticks(range(3)); ax.set_xticklabels([f"{x}\n(n = {k['lop'][x]})" for x in LOP])
    ax.set_ylim(0, 1.08); ax.set_ylabel("Recall — tỉ lệ box gọi đúng lớp Andy v5")
    ax.legend(fontsize=7.5, ncol=2, loc="upper right", frameon=False)
    luu(fig, "H1_recall_theo_lop.png")

    # H2 macro-F1 + KTC 95 % theo video
    ktc = k["ktc95_video"]
    fig, ax = plt.subplots(figsize=(7.2, 2.6))
    hang = [("A — prompt v2", k["nhanh"]["A"]["macro_f1"], ktc["A"], C["blue"]),
            ("B — + Feature Card", k["nhanh"]["B"]["macro_f1"], ktc["B"], C["orange"]),
            ("B − A (chênh)", round(k["nhanh"]["B"]["macro_f1"] - k["nhanh"]["A"]["macro_f1"], 3), ktc["B-A"], INK2)]
    for i, (t, v, (lo, hi), c) in enumerate(hang[::-1]):
        ax.plot([lo, hi], [i, i], color=c, lw=2, solid_capstyle="round")
        ax.plot(v, i, "o", ms=8, color=c, mec="white", mew=1.5)
        ax.text(hi + 0.012, i, f"{v:+.3f}  [{lo:.3f} – {hi:.3f}]" if "chênh" in t else f"{v:.3f}  [{lo:.3f} – {hi:.3f}]",
                va="center", fontsize=8, color=INK)
    ax.axvline(0, color=INK2, lw=0.8); ax.axvline(0.05, color=C["red"], lw=0.8, ls="--")
    ax.text(0.052, 2.45, "ngưỡng ghi trước +0,05", color=C["red"], fontsize=7)
    ax.set_yticks(range(3)); ax.set_yticklabels([h[0] for h in hang[::-1]])
    ax.set_xlim(-0.05, 0.85); ax.set_ylim(-0.5, 2.7); ax.set_xlabel("macro-F1 (3 lớp) · thanh = KTC 95 % bootstrap theo 16 video")
    ax.grid(axis="y", visible=False)
    luu(fig, "H2_macro_f1_ktc.png")

    # H3 ma trận nhầm A / B
    cot = ["LONG_SCRATCH", "DEPOSIT", "ABRASION", "NON_DEFECT", "lớp khác / UNCERTAIN"]
    def mt(nh):
        m = np.zeros((3, len(cot)), int)
        for i in ids:
            p = du[nh][i]["lop"]; j = cot.index(p) if p in cot[:4] else 4
            m[LOP.index(nhan[i]), j] += 1
        return m
    MT = {nh: mt(nh) for nh in ("A", "B")}
    fig, axs = plt.subplots(1, 2, figsize=(10, 3.4))
    for ax, nh in zip(axs, ("A", "B")):
        m = MT[nh]; r = m / m.sum(1, keepdims=True)
        ax.imshow(r, cmap="Blues", vmin=0, vmax=1, aspect="auto")
        for a in range(3):
            for b in range(len(cot)):
                ax.text(b, a, f"{m[a, b]}\n{r[a, b]:.0%}", ha="center", va="center", fontsize=8,
                        color="white" if r[a, b] > 0.55 else INK)
        ax.set_xticks(range(len(cot))); ax.set_xticklabels(["SCRATCH", "DEPOSIT", "ABRASION", "NON_DEFECT", "khác"], fontsize=7.5)
        ax.set_yticks(range(3)); ax.set_yticklabels([f"{x} ({k['lop'][x]})" for x in LOP], fontsize=7.5)
        ax.set_title(f"Nhánh {nh}" + (" — prompt v2 + Class Card" if nh == "A" else " — + Feature Card"), fontsize=9)
        ax.set_xlabel("GPT gọi"); ax.grid(False)
    axs[0].set_ylabel("Nhãn Andy v5")
    luu(fig, "H3_ma_tran_nham.png")

    # H4 NON_DEFECT theo lớp
    nd = {nh: [MT[nh][j, 3] / MT[nh][j].sum() for j in range(3)] for nh in ("A", "B")}
    fig, ax = plt.subplots(figsize=(6.4, 3.2))
    for i, (nh, c) in enumerate((("A", C["blue"]), ("B", C["orange"]))):
        b = ax.bar([j + (i - 0.5) * 0.36 for j in range(3)], nd[nh], 0.34, color=c, label=f"Nhánh {nh} (tổng {k['nhanh'][nh]['non_defect_tren_loi_that']:.0%})")
        nhan_bar(ax, b)
    ax.set_xticks(range(3)); ax.set_xticklabels(LOP); ax.set_ylim(0, 1); ax.set_ylabel("% lỗi thật bị GPT gọi NON_DEFECT")
    ax.legend(frameon=False, fontsize=8)
    luu(fig, "H4_non_defect_theo_lop.png")
    bo["non_defect_theo_lop"] = {nh: {L: [int(MT[nh][j, 3]), int(MT[nh][j].sum())] for j, L in enumerate(LOP)} for nh in ("A", "B")}

    # H5 kiểm chéo 4b: theo trạng thái → % sai thật
    kc = {}
    for nh in ("A", "B"):
        d = defaultdict(lambda: [0, 0])
        for i in ids:
            t = kiem_cheo(du[nh][i]["lop"], du[nh][i]["mo_ta"])["trang_thai"]
            d[t][0] += 1; d[t][1] += du[nh][i]["lop"] != nhan[i]
        kc[nh] = {t: d[t] for t in ("KHOP", "KHONG_RO", "CONFLICT_REVIEW")}
    bo["kiem_cheo_4b"] = kc
    fig, axs = plt.subplots(1, 2, figsize=(9, 3), sharey=True)
    for ax, nh in zip(axs, ("A", "B")):
        tt = ["KHOP", "KHONG_RO", "CONFLICT_REVIEW"]; nn = [kc[nh][t][0] for t in tt]; sai = [kc[nh][t][1] for t in tt]
        ax.bar(range(3), [n - s_ for n, s_ in zip(nn, sai)], 0.6, color=C["aqua"], label="GPT đúng lớp")
        ax.bar(range(3), sai, 0.6, bottom=[n - s_ for n, s_ in zip(nn, sai)], color=C["red"], label="GPT sai lớp")
        for j, (n, s_) in enumerate(zip(nn, sai)):
            ax.text(j, n + 2, f"sai {s_}/{n} = {s_ / n:.0%}" if n else "", ha="center", fontsize=7.5, color=INK)
        ax.set_xticks(range(3)); ax.set_xticklabels(["KHỚP", "KHÔNG RÕ", "CONFLICT"]); ax.set_title(f"Nhánh {nh}", fontsize=9)
    axs[0].set_ylabel("số box"); axs[0].legend(frameon=False, fontsize=7.5)
    luu(fig, "H5_kiem_cheo_4b.png")

    # H6 bị neo theo gợi ý Feature Card
    sai, dung = k["the_goi_sai"], k["the_goi_dung"]
    fig, ax = plt.subplots(figsize=(6.6, 3.1))
    g = [("Thẻ gợi ĐÚNG lớp\n(n = %d)" % dung["n"], dung["A_dung"] / dung["n"], dung["B_dung"] / dung["n"]),
         ("Thẻ gợi SAI lớp\n(n = %d)" % sai["n"], sai["A_dung"] / sai["n"], sai["B_dung"] / sai["n"])]
    for i, (nh, c) in enumerate((("A", C["blue"]), ("B", C["orange"]))):
        b = ax.bar([j + (i - 0.5) * 0.36 for j in range(2)], [x[1 + i] for x in g], 0.34, color=c, label=f"Nhánh {nh} đúng")
        nhan_bar(ax, b)
    ax.set_xticks(range(2)); ax.set_xticklabels([x[0] for x in g]); ax.set_ylim(0, 0.7); ax.set_ylabel("% box GPT gọi đúng")
    ax.legend(frameon=False, fontsize=8)
    luu(fig, "H6_bi_neo.png")

    # H7 NON_DEFECT theo video (nhánh A, B)
    v_n = Counter(du["A"][i]["video"] for i in ids)
    V = sorted(v_n, key=lambda v: -v_n[v])
    fig, ax = plt.subplots(figsize=(9, 3.2))
    for i, (nh, c) in enumerate((("A", C["blue"]), ("B", C["orange"]))):
        r = [sum(du[nh][j]["lop"] == "NON_DEFECT" for j in ids if du[nh][j]["video"] == v) / v_n[v] for v in V]
        ax.bar([j + (i - 0.5) * 0.4 for j in range(len(V))], r, 0.38, color=c, label=f"Nhánh {nh}")
    ax.set_xticks(range(len(V))); ax.set_xticklabels([f"{v.replace('inspection_', 'ins_')}\n{v_n[v]}" for v in V], fontsize=6.8)
    ax.set_ylim(0, 1); ax.set_ylabel("% gọi NON_DEFECT"); ax.set_xlabel("video (số box)"); ax.legend(frameon=False, fontsize=8)
    luu(fig, "H7_non_defect_theo_video.png")
    bo["video_n_box"] = dict(v_n)

    # H8 ví dụ ô cắt
    def chon(dk, n=2):
        return [i for i in ids if dk(i)][:n]
    vd = [("SCRATCH → A, B đều NON_DEFECT", chon(lambda i: nhan[i] == "LONG_SCRATCH" and du["A"][i]["lop"] == du["B"][i]["lop"] == "NON_DEFECT")),
          ("ABRASION: A sai → B đúng", chon(lambda i: nhan[i] == "ABRASION" and du["A"][i]["lop"] != "ABRASION" and du["B"][i]["lop"] == "ABRASION")),
          ("DEPOSIT: A, B đều gọi SCRATCH", chon(lambda i: nhan[i] == "DEPOSIT" and du["A"][i]["lop"] == du["B"][i]["lop"] == "LONG_SCRATCH")),
          ("SCRATCH: A NON_DEFECT → B đúng", chon(lambda i: nhan[i] == "LONG_SCRATCH" and du["A"][i]["lop"] == "NON_DEFECT" and du["B"][i]["lop"] == "LONG_SCRATCH"))]
    fig, axs = plt.subplots(len(vd), 2, figsize=(8, 2.6 * len(vd)))
    bo["vi_du"] = []
    for r_, (t, ds) in enumerate(vd):
        for c_ in range(2):
            ax = axs[r_, c_]; ax.axis("off")
            if c_ >= len(ds):
                continue
            i = ds[c_]
            im = cv2.imdecode(np.fromfile(str(RAW / anh_cua[i]), np.uint8), cv2.IMREAD_COLOR)
            x, y, w_, h_ = map(int, bbox[i]); v = int(max(w_, h_) * 0.35) + 10
            H, W = im.shape[:2]; x0, y0, x1, y1 = max(0, x - v), max(0, y - v), min(W, x + w_ + v), min(H, y + h_ + v)
            o = im[y0:y1, x0:x1].copy()
            cv2.rectangle(o, (x - x0, y - y0), (x - x0 + w_, y - y0 + h_), (52, 104, 235), 2)
            ax.imshow(cv2.cvtColor(o, cv2.COLOR_BGR2RGB))
            ax.set_title(f"{t}\n{i} · Andy: {nhan[i]}\nA: {du['A'][i]['lop']} · B: {du['B'][i]['lop']}", fontsize=7)
            bo["vi_du"].append({"nhom": t, "box": i, "anh": anh_cua[i], "andy": nhan[i],
                                "A": {kk: du["A"][i][kk] for kk in ("lop", "do_tin", "ly_do")},
                                "B": {kk: du["B"][i][kk] for kk in ("lop", "do_tin", "ly_do")}})
    luu(fig, "H8_vi_du_o_cat.png")
    (HERE / "so_lieu_bo_sung.json").write_text(json.dumps(bo, ensure_ascii=False, indent=1), encoding="utf-8")
    print("ok", len(ids), "box")


if __name__ == "__main__":
    main()
