"""EXP-092 (QĐ 250) — gỡ chặn hậu xử lý nháp B0. Biến thể đọc từ luat_hau_xu_ly.yaml (ghi trước khi chạy).
Dự đoán đã lưu: pilot RF OOF 2 seed · Q4 RF 3 seed · GPT v2.3 lượt 0. Cùng chuỗi truy_vet_anh (EXP-046 = stage1_lo.nhap) với tham số:
nms / u2 = iomin | iou · gate = 0,3 | None (bỏ gate cả ảnh) · top_k = 7 | None · gộp vết dài bật | tắt.
Chấm như EXP-082 (IoU 0,3 chính + 0,5; thao tác = kéo + xoá + vẽ thêm) + R tâm (chẩn đoán) + vết mất so a_B0. CPU, 0 USD.
"""
import importlib.util
import json
import sys
from collections import Counter
from pathlib import Path

import numpy as np
import yaml

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))


def _nap(p, ten):
    sp = importlib.util.spec_from_file_location(ten, p)
    m = importlib.util.module_from_spec(sp)
    sys.path.insert(0, str(Path(p).parent))
    sp.loader.exec_module(m)
    return m


def main():
    X82 = _nap(next((ROOT / "experiments").glob("ALN-EXP-082_*/gop_moi.py")), "x082")
    G6 = X82._mod("ALN-EXP-046_*/g.py", "g046")
    from autoline import score
    from autoline import tim_vung as tv
    BT = yaml.safe_load((HERE / "luat_hau_xu_ly.yaml").read_text(encoding="utf-8"))["bien_the"]
    cf, cf_sha = G6._cau_hinh()
    bang = G6._bang_soi(cf)
    ket = {"cau_hinh_sha": cf_sha, "bien_the": BT}
    for tap in ("pilot", "q4"):
        anh, refs, bd, G, raw, mdir, seeds, no = G6.nap_tap(tap)
        masks = {a["ma"]: G6._mask_gian(mdir / f"{a['ma']}.png", cf["loc_dai_cap_k_px"]) for a in anh}
        khe = {a["ma"]: G6._khe(a, cf, bang, mdir)[0] for a in anh}
        S = {v: [] for v in BT}
        S5 = {v: [] for v in BT}
        mat = {v: [] for v in BT}
        for s in seeds:
            R = raw(s)
            C = {v: Counter() for v in BT}
            C5 = {v: Counter() for v in BT}
            mt = Counter()
            for a in anh:
                m = a["ma"]
                gp = [{"id": f"G{i}", "box": list(b)} for i, b in enumerate(G.get(m, []))]
                rf = [{"id": f"R{i}", "box": list(b["box"]), "score": b["score"]} for i, b in enumerate(R.get(m, []))]
                tp_a = None
                for v, c in BT.items():
                    rcf = {"gate": c["gate"], "iom": cf["rf"]["iom"], "top_k": c["top_k"]}
                    ub = [f["final_xywh"] for f in G6.truy_vet_anh(gp if c["gpt"] else [], rf, rcf, mask=masks[m],
                                                                    khe_px=khe[m] if c["gop_dai"] else None, nms=c["nms"], u2=c["u2"])["final"]]
                    k3, vk = X82.cham(ub, refs[m], bd[m], no, score, tv, 0.3)
                    C[v] += k3
                    C[v]["box"] += len(ub)
                    C[v]["tam"] += sum(any(tv.tam_trong(tuple(b), r["box"], *no) for b in ub) for r in refs[m])
                    C5[v] += X82.cham(ub, refs[m], bd[m], no, score, tv, 0.5)[0]
                    if v == "a_B0":
                        tp_a = vk
                    else:
                        mt[v] += len(tp_a - vk)
            for v in BT:
                C[v]["anh"] = C5[v]["anh"] = len(anh)
                S[v].append(C[v])
                S5[v].append(C5[v])
                mat[v].append(mt.get(v, 0))

        def tb(L, k):
            return float(np.mean([x.get(k, 0) for x in L]))

        def chi_so(L):
            tp, fp, vet = tb(L, "TP"), tb(L, "keo") + tb(L, "xoa"), tb(L, "vet")
            P, Rr = tp / max(tp + fp, 1e-9), tp / max(vet, 1e-9)
            return {"box_anh": round(tb(L, "box") / L[0]["anh"], 2), "TP": round(tp, 1), "FP": round(fp, 1), "FN": round(vet - tp, 1),
                    "P": round(P, 3), "R": round(Rr, 3), "F1": round(2 * P * Rr / max(P + Rr, 1e-9), 3),
                    "R_tam": round(tb(L, "tam") / max(vet, 1e-9), 3), "xoa_anh": round(tb(L, "xoa") / L[0]["anh"], 2),
                    "thao_tac_anh": round((tb(L, "keo") + tb(L, "xoa") + tb(L, "ve_them")) / L[0]["anh"], 2)}
        ket[tap] = {"anh": len(anh), "seeds": list(seeds), "vet": round(tb(S["a_B0"], "vet"), 1),
                    "iou03": {v: chi_so(S[v]) | ({"vet_mat_so_B0": round(float(np.mean(mat[v])), 1)} if v != "a_B0" else {}) for v in BT},
                    "iou05": {v: chi_so(S5[v]) for v in BT}}
        for v in BT:
            x = ket[tap]["iou03"][v]
            print(tap, v, {k: x[k] for k in ("box_anh", "TP", "FP", "FN", "P", "R", "F1", "R_tam", "thao_tac_anh")}, flush=True)
    (HERE / "ket_qua.json").write_text(json.dumps(ket, ensure_ascii=False, indent=1), encoding="utf-8")
    out = ROOT / "runs/ALN-EXP-092"
    out.mkdir(parents=True, exist_ok=True)
    (out / "ket_qua.json").write_text(json.dumps(ket, ensure_ascii=False, indent=1), encoding="utf-8")
    ve(ket)


def ve(ket):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    (HERE / "figs").mkdir(exist_ok=True)
    BT = list(ket["bien_the"])
    f, axs = plt.subplots(1, 4, figsize=(22, 5.5))
    x = np.arange(2)
    w = 0.8 / len(BT)
    cm = plt.get_cmap("tab10")
    for j, (k, ten) in enumerate((("P", "Precision @0,3"), ("R", "Recall @0,3"), ("F1", "F1 @0,3"), ("thao_tac_anh", "Thao tác người / ảnh (thấp = tốt)"))):
        ax = axs[j]
        for i, v in enumerate(BT):
            bb = ax.bar(x + (i - (len(BT) - 1) / 2) * w, [ket[t]["iou03"][v][k] for t in ("pilot", "q4")], w, color=cm(i), label=v)
            ax.bar_label(bb, fmt="%.2f", fontsize=6, rotation=90)
        ax.set_xticks(x)
        ax.set_xticklabels(["pilot (2 seed)", "Q4 (3 seed)"])
        ax.set_title(ten)
        if k == "thao_tac_anh":
            ax.set_ylim(0, 10)
            ax.text(0.5, 9.3, "f = 91 / 103 (cắt trục)", ha="center", fontsize=8)
    h, l = axs[0].get_legend_handles_labels()
    f.legend(h, l, loc="lower center", ncol=len(BT), fontsize=9)
    f.suptitle("EXP-092 — gỡ chặn hậu xử lý nháp (a = B0 hiện hành)", fontsize=12)
    f.tight_layout(rect=(0, 0.08, 1, 1))
    f.savefig(HERE / "figs" / "so_sanh.png", dpi=75)
    plt.close(f)


if __name__ == "__main__":
    if sys.argv[1:] == ["ve"]:
        ve(json.loads((HERE / "ket_qua.json").read_text(encoding="utf-8")))
    else:
        main()
