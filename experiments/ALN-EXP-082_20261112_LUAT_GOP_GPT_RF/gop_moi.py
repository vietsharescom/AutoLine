"""EXP-082 (ALN-252, QĐ 240) — luật gộp GPT + RF mới cho nháp B0. Offline, CPU, 0 USD, không gọi GPT, không train, không E3.
Biến thể (khai báo TRƯỚC khi chạy, không sửa sau khi xem số):
  a  U2 hiện tại (GPT ∪ RF, GPT ưu tiên)                       = B0
  b  chỉ RF (sau gate · NMS · top-7)
  c  GPT có RF đồng ý (RF bị U2 chặn vì IoMin ≥ 0,5 với GPT đó) + mọi RF → bỏ box chỉ GPT
  d  xếp hạng: cả hai (3) → chỉ RF (2 + điểm RF) → chỉ GPT (1), giữ K = 5 box / ảnh (K khai báo trước; quét K 1–10 chỉ để chẩn đoán)
  g  chỉ GPT (tham khảo)
Mọi biến thể đi qua cùng chuỗi lọc dải cáp + gộp vết dài của B0 (EXP-046 truy_vet_anh = stage1_lo.nhap).
Chấm: IoU 0,3 số chính (QĐ 161), kèm 0,5; ghép 1–1 Hungarian; box trong vùng bất định bỏ qua; thao tác người = kéo + xoá + vẽ thêm (như EXP-078).
pilot OOF 2 seed · Q4 3 seed → trung bình seed. → ket_qua.json · figs/.
"""
import importlib.util
import json
import sys
from collections import Counter
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
K_CHINH = 5
BIEN = ["a", "b", "c", "d", "g"]
TEN = {"a": "a · U2 hiện tại (B0)", "b": "b · chỉ RF", "c": "c · bỏ box chỉ GPT", "d": f"d · xếp hạng, {K_CHINH} box / ảnh", "g": "g · chỉ GPT"}


def _mod(glob, ten):
    sp = importlib.util.spec_from_file_location(ten, next((ROOT / "experiments").glob(glob)))
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


def cham(ub, refs, bd, no, score, tv, iou):
    """→ Counter TP / keo / xoa / bo_qua / ve_them / vet + tập vết TP."""
    c = Counter()
    mt = score.match([score.Pred(f"u{i}", "a", "x", b) for i, b in enumerate(ub)],
                     [score.GoldBox(r["id"], "a", "x", tuple(r["box"])) for r in refs], iou=iou, by_class=False)
    khop = {p for p, _, _ in mt.pairs}
    vkhop = {g for _, g, _ in mt.pairs}
    vkeo = set()
    con = [(i, b) for i, b in enumerate(ub) if f"u{i}" not in khop]
    con.sort(key=lambda x: -max((score.iou(x[1], r["box"]) for r in refs), default=0))
    c["TP"] = len(khop)
    for i, b in con:
        if any(tv.tam_trong(b, x, *no) for x in bd):
            c["bo_qua"] += 1
            continue
        tvt = [r for r in refs if tv.tam_trong(b, r["box"], *no) and r["id"] not in vkhop and r["id"] not in vkeo]
        if tvt:
            vkeo.add(max(tvt, key=lambda r: score.iou(b, r["box"]))["id"])
            c["keo"] += 1
        else:
            c["xoa"] += 1
    c["ve_them"] = sum(r["id"] not in vkhop and r["id"] not in vkeo for r in refs)
    c["vet"] = len(refs)
    return c, vkhop


def tang(f, rec, dong_y):
    """Hạng box cuối: cả hai 3 · chỉ RF 2 + điểm · chỉ GPT 1."""
    g = [p for p in f["merge_parent_ids"] if p.startswith("G")]
    r = [p for p in f["merge_parent_ids"] if p.startswith("R")]
    if r and g or any(p in dong_y for p in g):
        return 3.0
    if r:
        return 2.0 + max(rec[p]["raw_score"] for p in r)
    return 1.0


def main():
    G6 = _mod("ALN-EXP-046_*/g.py", "g046")
    from autoline import score
    from autoline import tim_vung as tv
    cf, _ = G6._cau_hinh()
    bang = G6._bang_soi(cf)
    rcf = {"gate": cf["rf"]["gate"], "iom": cf["rf"]["iom"], "top_k": cf["rf"]["top_k"]}
    ket, chi_tiet = {}, {}
    for tap in ("pilot", "q4"):
        anh, refs, bd, G, raw, mdir, seeds, no = G6.nap_tap(tap)
        masks = {a["ma"]: G6._mask_gian(mdir / f"{a['ma']}.png", cf["loc_dai_cap_k_px"]) for a in anh}
        khe = {a["ma"]: G6._khe(a, cf, bang, mdir)[0] for a in anh}
        S = {v: [] for v in BIEN + [f"K{k}" for k in range(1, 11)]}
        S5 = {v: [] for v in BIEN}
        mat = {v: [] for v in BIEN}
        dem_dong_y = []
        for s in seeds:
            R = raw(s)
            C = {v: Counter() for v in S}
            C5 = {v: Counter() for v in BIEN}
            mt_v = Counter()
            dy_c = Counter()
            for a in anh:
                m = a["ma"]
                gp = [{"id": f"G{i}", "box": list(b)} for i, b in enumerate(G.get(m, []))]
                rf = [{"id": f"R{i}", "box": list(b["box"]), "score": b["score"]} for i, b in enumerate(R.get(m, []))]
                kw = dict(mask=masks[m], khe_px=khe[m], u2="iomin")
                ta = G6.truy_vet_anh(gp, rf, rcf, **kw)
                rec = {x["source_box_id"]: x for x in ta["box"]}
                dong_y = {x["matched_source_box"] for x in ta["box"]
                          if x["source"] == "rf" and x["after_gate_topk"] and x["after_u2"] is False and str(x["matched_source_box"]).startswith("G")}
                dy_c["gpt"] += len(gp)
                dy_c["gpt_dong_y"] += len(dong_y)
                ub = {"a": [f["final_xywh"] for f in ta["final"]],
                      "b": [f["final_xywh"] for f in G6.truy_vet_anh([], rf, rcf, **kw)["final"]],
                      "c": [f["final_xywh"] for f in G6.truy_vet_anh([g for g in gp if g["id"] in dong_y], rf, rcf, **kw)["final"]],
                      "g": [f["final_xywh"] for f in G6.truy_vet_anh(gp, [], rcf, **kw)["final"]]}
                xh = sorted(ta["final"], key=lambda f: -tang(f, rec, dong_y))
                for k in range(1, 11):
                    ub[f"K{k}"] = [f["final_xywh"] for f in xh[:k]]
                ub["d"] = ub[f"K{K_CHINH}"]
                tp_a = None
                for v in S:
                    c, vk = cham(ub[v], refs[m], bd[m], no, score, tv, 0.3)
                    C[v] += c
                    C[v]["box"] += len(ub[v])
                    if v == "a":
                        tp_a = vk
                    if v in BIEN:
                        C5[v] += cham(ub[v], refs[m], bd[m], no, score, tv, 0.5)[0]
                        if v != "a":
                            mt_v[v] += len(tp_a - vk)
                C["a"]["anh"] += 1
            for v in S:
                C[v]["anh"] = len(anh)
                S[v].append(C[v])
            for v in BIEN:
                C5[v]["anh"] = len(anh)
                S5[v].append(C5[v])
                mat[v].append(mt_v.get(v, 0))
            dem_dong_y.append(dy_c)

        def tb(L, k):
            return float(np.mean([x.get(k, 0) for x in L]))

        def chi_so(L):
            tp, fp = tb(L, "TP"), tb(L, "keo") + tb(L, "xoa")
            vet = tb(L, "vet")
            P = tp / max(tp + fp, 1e-9)
            Rr = tp / max(vet, 1e-9)
            return {"box": round(tb(L, "box"), 1), "TP": round(tp, 1), "FP": round(fp, 1), "FN": round(vet - tp, 1),
                    "keo": round(tb(L, "keo"), 1), "xoa": round(tb(L, "xoa"), 1), "ve_them": round(tb(L, "ve_them"), 1),
                    "P": round(P, 3), "R": round(Rr, 3), "F1": round(2 * P * Rr / max(P + Rr, 1e-9), 3),
                    "thao_tac_anh": round((tb(L, "keo") + tb(L, "xoa") + tb(L, "ve_them")) / L[0]["anh"], 2)}
        ket[tap] = {"anh": len(anh), "seeds": list(seeds), "vet": round(tb(S["a"], "vet"), 1),
                    "gpt_box": round(tb(dem_dong_y, "gpt"), 1), "gpt_co_rf_dong_y": round(tb(dem_dong_y, "gpt_dong_y"), 1),
                    "iou03": {v: chi_so(S[v]) | ({"vet_mat_so_voi_a": round(float(np.mean(mat[v])), 1)} if v != "a" else {}) for v in BIEN},
                    "iou05": {v: chi_so(S5[v]) for v in BIEN},
                    "quet_K": {k: chi_so(S[f"K{k}"]) for k in range(1, 11)}}
    ket["ghi_chu"] = {"rui_ro_gop_u2": "scripts/stage1_lo.py: Gx lập cho MỌI ảnh co_crop (ảnh GPT lỗi = danh sách rỗng) trước S0.gop_u2(Gx, Rx) → vòng `for m in g` không bỏ ảnh nào; rủi ro mất box RF KHÔNG xảy ra ở đường vận hành (đọc code, V1).",
                      "K_chinh": K_CHINH}
    (HERE / "ket_qua.json").write_text(json.dumps(ket, ensure_ascii=False, indent=1), encoding="utf-8")
    out = ROOT / "runs/ALN-EXP-082"
    out.mkdir(parents=True, exist_ok=True)
    (out / "ket_qua.json").write_text(json.dumps(ket, ensure_ascii=False, indent=1), encoding="utf-8")
    for tap in ("pilot", "q4"):
        print(tap, json.dumps({v: {k: ket[tap]["iou03"][v][k] for k in ("box", "TP", "FP", "FN", "P", "R", "F1", "thao_tac_anh")} for v in BIEN}, ensure_ascii=False))
    ve(ket)


def ve(ket):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    (HERE / "figs").mkdir(exist_ok=True)
    mau = {"a": "#7f7f7f", "b": "#4e79a7", "c": "#59a14f", "d": "#f28e2b", "g": "#e15759"}
    f, axs = plt.subplots(1, 3, figsize=(17, 5))
    x = np.arange(2)
    w = 0.16
    for j, (k, ten) in enumerate((("P", "Precision @IoU 0,3"), ("F1", "F1 @IoU 0,3"), ("thao_tac_anh", "Thao tác người / ảnh (thấp = tốt)"))):
        ax = axs[j]
        for i, v in enumerate(BIEN):
            y = [ket[t]["iou03"][v][k] for t in ("pilot", "q4")]
            bb = ax.bar(x + (i - 2) * w, y, w, color=mau[v], label=TEN[v])
            ax.bar_label(bb, fmt="%.2f", fontsize=7)
        ax.set_xticks(x)
        ax.set_xticklabels(["pilot (2 seed)", "Q4 (3 seed)"])
        ax.set_title(ten)
    h, l = axs[0].get_legend_handles_labels()
    f.legend(h, l, loc="lower center", ncol=5, fontsize=9)
    f.suptitle("EXP-082 — luật gộp GPT + RF: so 5 biến thể (a = B0 hiện tại)", fontsize=12)
    f.tight_layout(rect=(0, 0.07, 1, 1))
    f.savefig(HERE / "figs" / "so_sanh.png", dpi=80)
    plt.close(f)
    f, axs = plt.subplots(1, 2, figsize=(13, 4.5))
    for ax, t in zip(axs, ("pilot", "q4")):
        Q = ket[t]["quet_K"]
        ks = sorted(Q, key=int)
        for k, c in (("P", "tab:blue"), ("R", "tab:green"), ("F1", "tab:orange")):
            ax.plot([int(z) for z in ks], [Q[z][k] for z in ks], "o-", color=c, label=k)
        for v, ls in (("a", "--"),):
            ax.axhline(ket[t]["iou03"][v]["F1"], color="gray", ls=ls, label="F1 B0 (a)")
        ax.axvline(K_CHINH, color="k", lw=0.8, ls=":")
        ax.set_xlabel("K = số box tối đa / ảnh (biến thể d)")
        ax.set_title(f"{t} — quét K (chẩn đoán; K = {K_CHINH} khai báo trước)")
        ax.legend(fontsize=8)
    f.tight_layout()
    f.savefig(HERE / "figs" / "quet_K.png", dpi=80)
    plt.close(f)


if __name__ == "__main__":
    if sys.argv[1:] == ["ve"]:
        ve(json.loads((HERE / "ket_qua.json").read_text(encoding="utf-8")))
    else:
        main()
