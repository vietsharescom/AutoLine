#!/usr/bin/env python3
"""ALN-RPT-028 — GPT zero-shot (`gpt-6.1-sol`) nhìn thấy gì so với định nghĩa chuyên gia: A. Hydro · B. LineVue (chỉ đọc log, 0 USD).

A. Hydro (lớp chuyên gia): ALN-EXP-017 — 236 vết × 3 lượt: M1 = chọn 1 trong 7 lớp + câu mô tả · M2 = trả lời 8 thuộc tính
   (T1 khe … T8 rãnh dọc sợi), không chọn lớp · ALN-EXP-019 E1 Hydro — tìm vết theo lớp (prompt v2.2, IoU 0,5).
B. LineVue (nhãn Andy chuẩn Hydro): ALN-044 M1 — GPT chọn lớp + câu mô tả trên 90 box Andy (pilot 25 ảnh) × 3 lượt ·
   tìm vết theo lớp prompt v2.3 (pilot + gold E3 + Q4, ghép tâm như E1).

  python docs/records/reports/ALN-RPT-028_20261106_GPT_THAY_GI_SO_DINH_NGHIA/so_dinh_nghia.py"""
import collections
import json
import re
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[4]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts"))

LOP = ("long scratch", "crushed", "broken strand", "deposit", "welded strand", "spaced strand", "bent strand")
# thuộc tính M2 ↔ dấu hiệu định nghĩa lớp (ALN-REF-015 §3: S1 Hydro + luật AutoLine đã kiểm + định nghĩa GPT trùng nghĩa)
THUOC = (("T1_gap", "khe giữa sợi", "spaced strand"), ("T2_lower_layer", "thấy lớp sợi dưới", "spaced strand"),
         ("T3_cut_end", "đầu sợi đứt", "broken strand"), ("T4_off_path", "sợi lệch đường", "bent strand"),
         ("T5_material_on_top", "vật bám phủ trên", "deposit"), ("T6_fused", "sợi chảy dính", "welded strand"),
         ("T7_flattened", "ép bẹp", "crushed"), ("T8_groove_along", "rãnh dọc sợi", "long scratch"))
CHU = (("scratch", r"scratch"), ("abrasion", r"abras|abrad|\bworn\b|\bwear|scuff"), ("gouge", r"goug"), ("groove", r"groov"),
       ("scrape", r"scrap"), ("dent / flatten / crush", r"\bdent|\bcrush|\bflatten|\bpressed\b|\bcompress|\bdeform|\bsquash"),
       ("gap / separate", r"\bgap|separat|spread"), ("broken / cut / sever", r"\bbroken|\bbreak|\bcut\b|sever|snap"),
       ("bent / kink", r"\bbent\b|\bbend|kink|\bcurv|deflect"), ("deposit / coating / residue", r"deposit|coating|residue|buildup|build-up|encrust|crust|material"),
       ("fused / melt / weld", r"fuse|fusion|melt|weld"), ("dark / black", r"\bdark|\bblack"), ("bright / shiny", r"bright|shiny|reflect"))


def _jl(p):
    return [json.loads(x) for x in Path(p).read_text(encoding="utf-8").splitlines() if x.strip()]


def _chu(txt):
    return {h for h, rx in CHU if re.search(rx, txt.lower())}


# ---------------------------------------------------------------- A. Hydro
def phan_a():
    R = ROOT / "runs/ALN-EXP-017/chinh"
    dv = {u["id"]: u for u in _jl(R / "don_vi.jsonl")}
    rows = [x for x in _jl(R / "goi_ten.jsonl") if x.get("parsed") and x["don_vi"] in dv]
    m1 = {l: collections.Counter() for l in LOP}
    chu = {l: collections.Counter() for l in LOP}
    n1 = collections.Counter()
    tt = {l: collections.Counter() for l in LOP}
    n2 = collections.Counter()
    for x in rows:
        l = dv[x["don_vi"]]["lop"]
        p = x["parsed"]
        if x["nhanh"] == "M1":
            n1[l] += 1
            m1[l][p.get("label")] += 1
            for h in _chu(str(p.get("evidence", ""))):
                chu[l][h] += 1
        else:
            n2[l] += 1
            for t, _, _ in THUOC:
                tt[l][t] += (p.get("attributes") or {}).get(t) == "yes"
    hy = json.loads((ROOT / "experiments/ALN-EXP-019_20261102_E1_GPT_TIM_VUNG/ket_qua_hy.json").read_text(encoding="utf-8"))
    tim = hy["cau_hinh"]["x1"]["r_theo_lop"]
    return {"n_vet": len(dv), "m1_luot": dict(n1), "m1_chon": {l: dict(m1[l].most_common()) for l in LOP},
            "m1_dung": {l: m1[l][l] for l in LOP}, "chu": {l: dict(chu[l].most_common()) for l in LOP},
            "m2_luot": dict(n2), "m2_yes": {l: dict(tt[l]) for l in LOP},
            "tim_vet_e1_hydro_iou05": {l: tim.get(l, {"tp": 0, "n": 0}) for l in LOP}}


# ---------------------------------------------------------------- B. LineVue
def phan_b():
    import stage1_lo as SL
    from autoline import tim_vung as tv
    out = {}
    for nhanh in ("m1", "m1_ho_so"):
        dx = json.loads((ROOT / f"runs/ALN-044/{nhanh}/de_xuat.json").read_text(encoding="utf-8"))
        chon = collections.defaultdict(collections.Counter)
        chu = collections.defaultdict(collections.Counter)
        n = collections.Counter()
        for x in _jl(ROOT / f"runs/ALN-044/{nhanh}/goi_ten.jsonl"):
            u = dx.get(x["don_vi"])
            if not u or not x.get("parsed"):
                continue
            a = u.get("andy") or "bat_dinh"
            n[a] += 1
            chon[a][x["parsed"]["label"]] += 1
            for h in _chu(str(x["parsed"].get("evidence", ""))):
                chu[a][h] += 1
        out[nhanh] = {"luot": dict(n), "chon": {a: dict(c.most_common()) for a, c in chon.items()}, "chu": {a: dict(c.most_common()) for a, c in chu.items()}}
    # tìm vết theo lớp — prompt v2.3 ×1 lượt 0, ghép tâm như E1
    S0 = SL._s0()
    E1 = S0.E1
    d = S0.nap()
    cfg = E1.CFG["cham"]
    bo = {"pilot": json.loads((ROOT / E1.CFG["lv"]["tham_chieu"]).read_text(encoding="utf-8"))["anh"], "e3": d["ref_e3"],
          "q4": json.loads((ROOT / "runs/ALN-EXP-032/q4/e1_ref.json").read_text(encoding="utf-8"))["anh"]}
    tep = {"pilot": "runs/ALN-EXP-019/goi_lv_v23.jsonl", "e3": "runs/ALN-EXP-027/goi_e3_v23.jsonl", "q4": "runs/ALN-EXP-032/q4/goi_q4_v23_3luot.jsonl"}
    tim = collections.defaultdict(lambda: [0, 0])
    for tap, f in tep.items():
        rs = {}
        for r in _jl(ROOT / f):
            if r.get("zoom") == 1 and r.get("luot", 0) == 0 and not r.get("error"):
                rs[r["ma"]] = r
        for ma, lab in bo[tap].items():
            rec = rs.get(ma)
            if rec is None:
                continue
            g = [q for bb in (rec.get("parsed") or {}).get("boxes", [])
                 if (q := E1.quy_ve_goc(bb.get("bbox_2d"), rec["crop_xyxy"], rec["wh_gui"][0], rec["wh_gui"][1], rec["zoom"])) is not None]
            for b in lab["box"]:
                tim[b["lop"]][1] += 1
                tim[b["lop"]][0] += any(tv.tam_trong(x, tuple(b["bbox"]), cfg["tam_no_px"], cfg["tam_no_ti_le"]) for x in g)
    out["tim_vet_v23_tam"] = {l: {"tp": v[0], "n": v[1]} for l, v in tim.items()}
    return out


def ve(a, b):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    figs = HERE / "figs"
    figs.mkdir(exist_ok=True)
    # h1 — Hydro M2: thuộc tính GPT trả "yes" theo lớp thật; ô khung đỏ = dấu hiệu định nghĩa của lớp đó
    m = np.array([[a["m2_yes"][l].get(t, 0) / max(1, a["m2_luot"][l]) for t, _, _ in THUOC] for l in LOP])
    fig, ax = plt.subplots(figsize=(10, 4.2))
    ax.imshow(m, cmap="Blues", vmin=0, vmax=1, aspect="auto")
    for i, l in enumerate(LOP):
        for j, (t, ten, lop_dn) in enumerate(THUOC):
            ax.text(j, i, f"{m[i, j]:.0%}", ha="center", va="center", fontsize=8, color="white" if m[i, j] > 0.6 else "black")
            if lop_dn == l:
                ax.add_patch(plt.Rectangle((j - 0.5, i - 0.5), 1, 1, fill=False, ec="red", lw=2))
    ax.set_xticks(range(len(THUOC)), [f"{ten}\n({t.split('_')[0]})" for t, ten, _ in THUOC], fontsize=8)
    ax.set_yticks(range(len(LOP)), [f"{l} ({a['m2_luot'][l]})" for l in LOP], fontsize=8)
    ax.set_title("HYDRO — GPT trả \"có\" cho dấu hiệu nào, theo lớp chuyên gia (ô đỏ = dấu hiệu trong định nghĩa lớp)", fontsize=10)
    fig.tight_layout()
    fig.savefig(figs / "h1_hydro_thuoc_tinh.png", dpi=130)
    plt.close(fig)

    # h2 / h3 — ma trận lớp thật → GPT chọn (Hydro M1 · LineVue ALN-044 có hồ sơ)
    def ma_tran(chon, hang, cot, ten_tep, tieu_de, nhan_hang):
        mm = np.array([[chon.get(h, {}).get(c, 0) for c in cot] for h in hang])
        fig, ax = plt.subplots(figsize=(9, 0.45 * len(hang) + 1.8))
        ax.imshow(mm / np.maximum(1, mm.sum(1, keepdims=True)), cmap="Oranges", vmin=0, vmax=1, aspect="auto")
        for i in range(len(hang)):
            for j in range(len(cot)):
                if mm[i, j]:
                    ax.text(j, i, mm[i, j], ha="center", va="center", fontsize=8)
                if hang[i] == cot[j]:
                    ax.add_patch(plt.Rectangle((j - 0.5, i - 0.5), 1, 1, fill=False, ec="green", lw=2))
        ax.set_xticks(range(len(cot)), cot, rotation=25, ha="right", fontsize=8)
        ax.set_yticks(range(len(hang)), [f"{h} ({mm[i].sum()})" for i, h in enumerate(hang)], fontsize=8)
        ax.set_xlabel("GPT chọn")
        ax.set_ylabel(nhan_hang)
        ax.set_title(tieu_de, fontsize=10)
        fig.tight_layout()
        fig.savefig(figs / ten_tep, dpi=130)
        plt.close(fig)
    ma_tran(a["m1_chon"], LOP, list(LOP), "h2_hydro_goi_ten.png", "HYDRO — chuyên gia → GPT chọn lớp (EXP-017 M1, 236 vết × 3)", "lớp chuyên gia")
    lv = b["m1_ho_so"]["chon"]
    hang = [h for h in ("long scratch", "crushed", "deposit", "welded strand", "bat_dinh:khong_phai_loi", "bat_dinh:ngoai_7_lop") if h in lv]
    cot = sorted({c for v in lv.values() for c in v})
    ma_tran(lv, hang, cot, "h3_linevue_goi_ten.png", "LINEVUE — Andy (chuẩn Hydro) → GPT chọn lớp (ALN-044 M1 có hồ sơ, 25 ảnh pilot × 3)", "Andy vẽ")
    # h4 — tìm vết theo lớp: Hydro vs LineVue
    fig, ax = plt.subplots(figsize=(9, 3.8))
    x = np.arange(len(LOP))
    hy = [a["tim_vet_e1_hydro_iou05"][l]["tp"] / max(1, a["tim_vet_e1_hydro_iou05"][l]["n"]) for l in LOP]
    lvv = [b["tim_vet_v23_tam"].get(l, {"tp": 0, "n": 0}) for l in LOP]
    ax.bar(x - 0.2, hy, 0.4, label="Hydro (E1 v2.2, IoU 0,5)", color="#4c78a8")
    ax.bar(x + 0.2, [v["tp"] / v["n"] if v["n"] else 0 for v in lvv], 0.4, label="LineVue (v2.3, ghép tâm)", color="#f58518")
    for i, l in enumerate(LOP):
        h = a["tim_vet_e1_hydro_iou05"][l]
        ax.text(i - 0.2, hy[i] + 0.02, f"{h['tp']}/{h['n']}", ha="center", fontsize=7)
        if lvv[i]["n"]:
            ax.text(i + 0.2, lvv[i]["tp"] / lvv[i]["n"] + 0.02, f"{lvv[i]['tp']}/{lvv[i]['n']}", ha="center", fontsize=7)
        else:
            ax.text(i + 0.2, 0.02, "không có", ha="center", fontsize=7, color="gray")
    ax.set_xticks(x, LOP, rotation=20, ha="right", fontsize=8)
    ax.set_ylim(0, 1.05)
    ax.set_ylabel("tỉ lệ vết GPT tìm thấy")
    ax.legend(fontsize=8)
    ax.set_title("GPT zero-shot tìm vết theo lớp chuyên gia — Hydro vs LineVue (thước khác nhau: chỉ so hướng)", fontsize=10)
    fig.tight_layout()
    fig.savefig(figs / "h4_tim_vet_theo_lop.png", dpi=130)
    plt.close(fig)


def main():
    a = phan_a()
    b = phan_b()
    kq = {"A_hydro": a, "B_linevue": b}
    (HERE / "ket_qua.json").write_text(json.dumps(kq, ensure_ascii=False, indent=1), encoding="utf-8")
    ve(a, b)
    print(json.dumps(kq, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
