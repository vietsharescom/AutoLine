"""ALN-EXP-029 — hình cho báo cáo thử nghiệm (sau DONE v1.0). Chỉ đọc ket_qua.json · du_doan_thuoc.json · hydro_tang_A.json;
ảnh ví dụ lấy từ Q4 (đọc nhãn Q4 ghi sổ runs/ALN-EXP-029/so_doc_q4.jsonl) — KHÔNG đọc gold E3, không chấm số mới.

    python experiments/ALN-EXP-029_20261104_GOI_TEN_LOP_GOLD_E3/make_bao_cao.py
"""
import hashlib
import json
import time
from pathlib import Path

import matplotlib
import numpy as np
from PIL import Image, ImageDraw

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
RUNS = ROOT / "runs" / "ALN-EXP-029"
FIGS = HERE / "figs"
INK, INK2, GRID = "#0b0b0b", "#52514e", "#e4e3df"
MAU = {"E3": "#2a78d6", "Q4": "#eb6834"}
CL = ("crushed", "long scratch")
TEN = {"moc": "Baseline (majority class)", "A1": "A1 DINOv2 kNN", "A2": "A2 linear probe", "A3": "A3 prototype", "K3": "K3 RF-DETR 4-class",
       "R7k": "R7k RF-DETR Hydro-7", "K5": "K5 box shape only"}


def _r(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def _truc(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.grid(axis="x", color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)


def f3_cap(cs):
    """Cặp crushed ↔ long scratch: đúng khi tách 2 lớp vs đúng khi gộp cặp (trên vết thuộc cặp)."""
    eng = ["A1", "A2", "R7k"]
    fig, axs = plt.subplots(1, 2, figsize=(9.6, 3.6), dpi=150, sharey=True)
    for ax, th in zip(axs, ("E3", "Q4")):
        tach, gop = [], []
        for e in eng:
            cf = cs[f"pilot|{e}|{th}"]["confusion"]
            n = sum(sum(cf.get(l, {}).values()) for l in CL)
            tach.append(sum(cf.get(l, {}).get(l, 0) for l in CL) / n)
            gop.append(sum(cf.get(l, {}).get(p, 0) for l in CL for p in CL) / n)
        y = np.arange(len(eng))
        ax.barh(y - 0.19, tach, height=0.36, color="#86b6ef", edgecolor="white", linewidth=2, label="split: crushed vs long scratch")
        ax.barh(y + 0.19, gop, height=0.36, color=MAU[th], edgecolor="white", linewidth=2, label="merged: one 'surface' class")
        for a, b in zip(y - 0.19, tach):
            ax.text(b + 0.01, a, f"{b:.0%}", va="center", fontsize=8, color=INK)
        for a, b in zip(y + 0.19, gop):
            ax.text(b + 0.01, a, f"{b:.0%}", va="center", fontsize=8, color=INK)
        ax.set_yticks(y, [TEN[e] for e in eng], fontsize=9)
        ax.invert_yaxis()
        ax.set_xlim(0, 1.12)
        ax.set_title(f"{th} — crushed + long scratch marks", fontsize=9, loc="left", color=INK)
        _truc(ax)
    h, l = axs[1].get_legend_handles_labels()
    fig.legend(h, l, frameon=False, fontsize=8, loc="lower center", ncol=2)
    fig.suptitle("The engines know it is surface damage; they cannot split crushed from long scratch", fontsize=10, x=0.01, ha="left")
    fig.tight_layout(rect=(0, 0.07, 1, 1))
    fig.savefig(FIGS / "f3_cap_crushed_long_scratch.png")
    plt.close(fig)


def f4_thao_tac(cs):
    """% box phải sửa lớp (QĐ 136: điền sai = 1 thao tác, như để trống)."""
    eng = ["moc", "K5", "R7k", "A2", "A1"]
    fig, ax = plt.subplots(figsize=(8.4, 3.6), dpi=150)
    y = np.arange(len(eng))
    for i, th in enumerate(("E3", "Q4")):
        v = []
        for e in eng:
            c = cs[f"pilot|{e}|{th}"]
            cf = c["confusion"]
            v.append(1 - sum(cf.get(l, {}).get(l, 0) for l in cf) / c["n"])
        yy = y + (i - 0.5) * 0.38
        ax.barh(yy, v, height=0.34, color=MAU[th], edgecolor="white", linewidth=2, label=th)
        for a, b in zip(yy, v):
            ax.text(b + 0.01, a, f"{b:.0%}", va="center", fontsize=8, color=INK)
    ax.set_yticks(y, [TEN[e] for e in eng], fontsize=9)
    ax.invert_yaxis()
    ax.set_xlim(0, 1)
    ax.set_xlabel("share of boxes the reviewer must re-class (lower is better)", fontsize=9, color=INK2)
    ax.set_title("Operational cost of each class-fill option (descriptive, after seeing the rulers)", fontsize=10, loc="left", color=INK)
    _truc(ax)
    ax.legend(frameon=False, fontsize=8, loc="lower right")
    fig.tight_layout()
    fig.savefig(FIGS / "f4_thao_tac_sua_lop.png")
    plt.close(fig)


def f5_mien(cs, hy):
    """Cùng engine DINOv2: Hydro (chuyên gia) vs LineVue (E3 / Q4)."""
    eng = ["A1", "A2", "A3"]
    hv = [max(hy["ket_qua"][f"{e}|s10"]["macro_f1"], hy["ket_qua"][f"{e}|s50"]["macro_f1"]) for e in eng]
    fig, ax = plt.subplots(figsize=(8.0, 3.4), dpi=150)
    y = np.arange(len(eng))
    for i, (ten, v, mau) in enumerate((("Hydro (expert labels, 7 classes)", hv, "#1baf7a"),
                                        ("LineVue E3", [cs[f"pilot|{e}|E3"]["macro_f1"] for e in eng], MAU["E3"]),
                                        ("LineVue Q4", [cs[f"pilot|{e}|Q4"]["macro_f1"] for e in eng], MAU["Q4"]))):
        yy = y + (i - 1) * 0.27
        ax.barh(yy, v, height=0.25, color=mau, edgecolor="white", linewidth=2, label=ten)
        for a, b in zip(yy, v):
            ax.text(b + 0.01, a, f"{b:.2f}", va="center", fontsize=8, color=INK)
    ax.axvline(0.579, color=INK2, linestyle="--", linewidth=1)
    ax.text(0.585, 2.45, "GPT M1 zero-shot\non Hydro 0.579", fontsize=8, color=INK2, va="center")
    ax.set_yticks(y, [TEN[e] for e in eng], fontsize=9)
    ax.invert_yaxis()
    ax.set_xlim(0, 1)
    ax.set_xlabel("macro-F1", fontsize=9, color=INK2)
    ax.set_title("Same DINOv2 features: good on Hydro expert labels, weak on LineVue labels", fontsize=10, loc="left", color=INK)
    _truc(ax)
    h, l = ax.get_legend_handles_labels()
    fig.legend(h, l, frameon=False, fontsize=8, loc="lower center", ncol=3)
    fig.tight_layout(rect=(0, 0.08, 1, 1))
    fig.savefig(FIGS / "f5_mien_hydro_linevue.png")
    plt.close(fig)


def f6_vi_du(rows):
    """Ảnh Q4: vết bị A1 đảo cặp (crushed ↔ long scratch) + vết đúng để so. Q4 đọc ghi sổ."""
    nhan_p = ROOT / "runs/ALN-135/cvat/q4_khoa_20261104.json"
    with open(RUNS / "so_doc_q4.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps({"at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "buoc": "ALN-EXP-029 make_bao_cao f6 (hình, không chấm)",
                            "q4_nhan_sha256": hashlib.sha256(nhan_p.read_bytes()).hexdigest()}) + "\n")
    nhan = _r(nhan_p)["anh"]
    ds = {a["ma"]: a for a in _r(ROOT / "runs/ALN-EXP-032/lo_quyet_dinh.json")["anh"]}
    a1 = [r for r in rows if r["engine"] == "A1" and r["bo_hoc"] == "pilot" and r["thuoc"] == "Q4"]
    nhom = {("crushed", "long scratch"): [], ("long scratch", "crushed"): [], ("crushed", "crushed"): [], ("long scratch", "long scratch"): []}
    for r in a1:
        if (r["that"], r["du"]) in nhom:
            nhom[(r["that"], r["du"])].append(r)
    fig, axs = plt.subplots(4, 4, figsize=(9.6, 10.4), dpi=130)
    for i, (k, rs) in enumerate(nhom.items()):
        rs = sorted(rs, key=lambda r: r["id"])[:4]
        for j in range(4):
            ax = axs[i, j]
            ax.axis("off")
            if j >= len(rs):
                continue
            _, ma, b = rs[j]["id"].split(":")
            bx = nhan[ma]["box"][int(b[1:])]["bbox"]
            im = Image.open(ROOT / "data/raw/linevue" / ds[ma]["path"]).convert("RGB")
            x, y_, w, h = bx
            cx, cy, s = x + w / 2, y_ + h / 2, max(w, h) * 1.5 + 20
            c = (int(max(0, cx - s / 2)), int(max(0, cy - s / 2)), int(min(im.width, cx + s / 2)), int(min(im.height, cy + s / 2)))
            o = im.crop(c)
            ImageDraw.Draw(o).rectangle([x - c[0], y_ - c[1], x + w - c[0], y_ + h - c[1]], outline=(255, 210, 0), width=max(3, int(s / 120)))
            ax.imshow(o)
            ax.set_title(f"{ma} · {int(w)}×{int(h)} px", fontsize=7, color=INK2)
        axs[i, 0].text(-0.08, 0.5, f"ref: {k[0]}\nA1: {k[1]}", transform=axs[i, 0].transAxes, ha="right", va="center", fontsize=8,
                       color="#e34948" if k[0] != k[1] else "#008300")
    fig.suptitle("Q4 examples — rows 1–2: A1 swapped the pair · rows 3–4: A1 correct (yellow = reference box)", fontsize=10, x=0.01, ha="left")
    fig.tight_layout(rect=(0.08, 0, 1, 0.97))
    fig.savefig(FIGS / "f6_vi_du_q4.jpg")
    plt.close(fig)


def main():
    kq = _r(HERE / "ket_qua.json")
    cs = kq["chi_so"]
    f3_cap(cs)
    f4_thao_tac(cs)
    f5_mien(cs, _r(HERE / "hydro_tang_A.json"))
    f6_vi_du(_r(RUNS / "du_doan_thuoc.json")["rows"])
    print("hình:", sorted(p.name for p in FIGS.glob("f*")))


if __name__ == "__main__":
    main()
