"""EXP-078 — thống kê TP / FP / FN theo NGUỒN box (GPT · RF · cả hai) + việc người phải làm + sơ đồ luồng có số
(Andy phiên 35: "vẽ sơ đồ … nhìn vào hình ảnh gpt chẩn đoán thế nào, bao nhiêu tp fn fp, bảng thống kê, bao nhiêu box phải xoá, bao nhiêu box vẽ lại").
B0 = stage1_nhap.yaml hiện hành, pilot OOF 2 seed + Q4 3 seed, IoU 0,3 (QĐ 161), ghép 1–1 Hungarian; trung bình seed.
Người làm (như gv.thao_tac): GIỮ (TP) · KÉO SỬA = box lệch chứa tâm vết chưa khớp (vẽ lại cho đúng) · XOÁ = box thừa · VẼ THÊM = vết không có box.
→ runs/ALN-EXP-078/thong_ke_nguon.json · figs/so_do_luong.png · figs/tp_fp_fn_nguon.png. CPU, 0 USD.
"""
import importlib.util
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))


def _mod(glob, ten):
    sp = importlib.util.spec_from_file_location(ten, next((ROOT / "experiments").glob(glob)))
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


def nguon(q):
    g = any(c.startswith("G") for c in q["merge_parent_ids"])
    r = any(c.startswith("R") for c in q["merge_parent_ids"])
    return "ca_hai" if g and r else ("gpt" if g else "rf")


def main():
    G6 = _mod("ALN-EXP-046_*/g.py", "g046")
    from autoline import score
    from autoline import tim_vung as tv
    cf, _ = G6._cau_hinh()
    bang = G6._bang_soi(cf)
    rcf = {"gate": cf["rf"]["gate"], "iom": cf["rf"]["iom"], "top_k": cf["rf"]["top_k"]}
    ket = {}
    for tap in ("pilot", "q4"):
        anh, refs, bd, G, raw, mdir, seeds, no = G6.nap_tap(tap)
        masks = {a["ma"]: G6._mask_gian(mdir / f"{a['ma']}.png", cf["loc_dai_cap_k_px"]) for a in anh}
        khe = {a["ma"]: G6._khe(a, cf, bang, mdir)[0] for a in anh}
        S = []
        for s in seeds:
            R = raw(s)
            c = Counter()
            for a in anh:
                m = a["ma"]
                gp = [{"id": f"G{i}", "box": list(b)} for i, b in enumerate(G.get(m, []))]
                rf = [{"id": f"R{i}", "box": list(b["box"]), "score": b["score"]} for i, b in enumerate(R.get(m, []))]
                c["gpt_tho"] += len(gp)
                c["rf_tho"] += len(rf)
                t = G6.truy_vet_anh(gp, rf, rcf, mask=masks[m], khe_px=khe[m], u2="iomin")
                for st in ("gate", "iom_topk", "u2", "mask", "gop_dai"):
                    if st in t["buoc"]:
                        c[f"buoc_{st}"] += len(t["buoc"][st])
                fin = t["final"]
                ub = [tuple(q["final_xywh"]) for q in fin]
                c["vet"] += len(refs[m])
                mt = score.match([score.Pred(f"u{i}", "a", "x", b) for i, b in enumerate(ub)],
                                 [score.GoldBox(r["id"], "a", "x", tuple(r["box"])) for r in refs[m]], iou=0.3, by_class=False)
                khop = {p for p, _, _ in mt.pairs}
                vkhop = {g for _, g, _ in mt.pairs}
                vkeo = set()
                con = [(i, b) for i, b in enumerate(ub) if f"u{i}" not in khop]
                con.sort(key=lambda x: -max((score.iou(x[1], r["box"]) for r in refs[m]), default=0))
                loai = {}
                for i in range(len(ub)):
                    if f"u{i}" in khop:
                        loai[i] = "giu"
                for i, b in con:
                    if any(tv.tam_trong(b, x, *no) for x in bd[m]):
                        loai[i] = "bo_qua"
                        continue
                    tvt = [r for r in refs[m] if tv.tam_trong(b, r["box"], *no) and r["id"] not in vkhop and r["id"] not in vkeo]
                    if tvt:
                        vkeo.add(max(tvt, key=lambda r: score.iou(b, r["box"]))["id"])
                        loai[i] = "keo"
                    else:
                        loai[i] = "xoa"
                for i, q in enumerate(fin):
                    c[f"{nguon(q)}|{loai[i]}"] += 1
                    c[f"tat_ca|{loai[i]}"] += 1
                c["ve_them"] += sum(r["id"] not in vkhop and r["id"] not in vkeo for r in refs[m])
                c["anh"] += 1
            S.append(c)
        tb = {k: float(np.mean([x.get(k, 0) for x in S])) for k in set().union(*S)}
        n = tb["anh"]
        bang_ng = {}
        for ng in ("gpt", "rf", "ca_hai", "tat_ca"):
            tp = tb.get(f"{ng}|giu", 0)
            fp = sum(tb.get(f"{ng}|{x}", 0) for x in ("keo", "xoa"))
            bang_ng[ng] = {"box": round(tp + fp + tb.get(f"{ng}|bo_qua", 0), 1), "TP": round(tp, 1), "FP": round(fp, 1),
                           "trong_FP_keo": round(tb.get(f"{ng}|keo", 0), 1), "trong_FP_xoa": round(tb.get(f"{ng}|xoa", 0), 1),
                           "bo_qua": round(tb.get(f"{ng}|bo_qua", 0), 1), "P03": round(tp / max(tp + fp, 1e-9), 3)}
        tp = bang_ng["tat_ca"]["TP"]
        fn = tb["vet"] - tp
        P = tp / max(bang_ng["tat_ca"]["TP"] + bang_ng["tat_ca"]["FP"], 1e-9)
        Rr = tp / max(tb["vet"], 1e-9)
        ket[tap] = {"anh": int(n), "seeds": list(seeds), "vet_GT": round(tb["vet"], 1), "nguon": bang_ng,
                    "FN": round(fn, 1), "trong_FN_keo_duoc": round(bang_ng["tat_ca"]["trong_FP_keo"], 1), "trong_FN_ve_them": round(tb["ve_them"], 1),
                    "P03": round(P, 3), "R03": round(Rr, 3), "F1_03": round(2 * P * Rr / max(P + Rr, 1e-9), 3),
                    "nguoi": {"giu": round(tp, 1), "keo_sua": round(bang_ng["tat_ca"]["trong_FP_keo"], 1), "xoa": round(bang_ng["tat_ca"]["trong_FP_xoa"], 1),
                              "ve_them": round(tb["ve_them"], 1), "thao_tac_anh": round((bang_ng["tat_ca"]["trong_FP_keo"] + bang_ng["tat_ca"]["trong_FP_xoa"] + tb["ve_them"]) / n, 3)},
                    "luong": {"gpt_tho": round(tb["gpt_tho"], 1), "rf_tho": round(tb["rf_tho"], 1),
                              **{k.replace("buoc_", ""): round(v, 1) for k, v in tb.items() if k.startswith("buoc_")}}}
    out = ROOT / "runs/ALN-EXP-078"
    out.mkdir(parents=True, exist_ok=True)
    (out / "thong_ke_nguon.json").write_text(json.dumps(ket, ensure_ascii=False, indent=1), encoding="utf-8")
    (HERE / "thong_ke_nguon.json").write_text(json.dumps(ket, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(ket, ensure_ascii=False, indent=1))
    ve(ket)


def ve(ket):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import FancyBboxPatch
    (HERE / "figs").mkdir(exist_ok=True)
    # sơ đồ luồng
    f, axs = plt.subplots(2, 1, figsize=(18, 9))
    for ax, tap in zip(axs, ("pilot", "q4")):
        k = ket[tap]
        L = k["luong"]
        o = [("Ảnh", f"{k['anh']} ảnh\n{k['vet_GT']:.0f} vết người vẽ", "#e7e6e6"),
             ("GPT (VLM)", f"{L['gpt_tho']:.0f} box", "#f8cbad"), ("RF-DETR", f"{L['rf_tho']:.0f} box thô", "#bdd7ee"),
             ("Ngưỡng + top-7\n+ trùng (NMS)", f"{L.get('iom_topk', L.get('gate', 0)):.0f} box RF", "#bdd7ee"),
             ("Ghép GPT ∪ RF (U2)", f"{L.get('u2', 0):.0f} box", "#ddebf7"), ("Lọc dải cáp", f"{L.get('mask', 0):.0f} box", "#ddebf7"),
             ("Gộp vết dài", f"{L.get('gop_dai', 0):.0f} box máy\n(chưa lớp · chưa mask)", "#c5e0b4"),
             ("NGƯỜI sửa", f"giữ {k['nguoi']['giu']:.0f} · kéo {k['nguoi']['keo_sua']:.0f}\nxoá {k['nguoi']['xoa']:.0f} · vẽ thêm {k['nguoi']['ve_them']:.0f}", "#ffe699")]
        ax.axis("off")
        for i, (a, b, c) in enumerate(o):
            ax.add_patch(FancyBboxPatch((i * 2.25, 0), 1.95, 1.3, boxstyle="round,pad=0.05", fc=c, ec="k"))
            ax.text(i * 2.25 + 0.97, 0.92, a, ha="center", va="center", fontsize=10, weight="bold")
            ax.text(i * 2.25 + 0.97, 0.38, b, ha="center", va="center", fontsize=9)
            if i < len(o) - 1:
                ax.annotate("", (i * 2.25 + 2.2, 0.65), (i * 2.25 + 1.98, 0.65), arrowprops=dict(arrowstyle="->", lw=1.5))
        ax.set_xlim(-0.2, len(o) * 2.25)
        ax.set_ylim(-0.3, 1.6)
        ax.set_title(f"{tap.upper()} — P {k['P03']} · R {k['R03']} · F1 {k['F1_03']} @IoU 0,3 · thao tác người {k['nguoi']['thao_tac_anh']} / ảnh (tổng {len(k['seeds'])} seed, trung bình)", fontsize=11)
    f.suptitle("EXP-078 — Sơ đồ luồng nháp B0 hiện hành, số box qua từng bước (pilot OOF · Q4)", fontsize=13)
    f.tight_layout()
    f.savefig(HERE / "figs" / "so_do_luong.png", dpi=75)
    plt.close(f)
    # TP / FP theo nguồn
    f, axs = plt.subplots(1, 2, figsize=(14, 5))
    for ax, tap in zip(axs, ("pilot", "q4")):
        N = ket[tap]["nguon"]
        ten = ["gpt", "rf", "ca_hai"]
        x = np.arange(3)
        ax.bar(x - 0.27, [N[t]["TP"] for t in ten], 0.27, label="TP (giữ)", color="tab:green")
        ax.bar(x, [N[t]["trong_FP_keo"] for t in ten], 0.27, label="FP lệch (kéo sửa)", color="gold")
        ax.bar(x + 0.27, [N[t]["trong_FP_xoa"] for t in ten], 0.27, label="FP thừa (xoá)", color="tab:red")
        ax.set_xticks(x)
        ax.set_xticklabels([f"chỉ GPT\nP {N['gpt']['P03']}", f"chỉ RF\nP {N['rf']['P03']}", f"GPT + RF\nP {N['ca_hai']['P03']}"])
        ax.set_title(f"{tap} — số box cuối theo nguồn (FN = {ket[tap]['FN']:.0f}, trong đó vẽ thêm {ket[tap]['trong_FN_ve_them']:.0f})", fontsize=10)
        ax.legend(fontsize=8)
    f.suptitle("EXP-078 — TP / FP theo nguồn box (IoU 0,3)", fontsize=12)
    f.tight_layout()
    f.savefig(HERE / "figs" / "tp_fp_fn_nguon.png", dpi=75)
    plt.close(f)


if __name__ == "__main__":
    main()
