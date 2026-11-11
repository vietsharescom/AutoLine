"""EXP-083 (QĐ 241, Andy "chạy ngay") — kiểm từng box GPT bằng RF + 2 cờ bảng đặc tính: GIỮ / GẠCH BỎ / GẮN CỜ người xem.
Luồng (khai báo TRƯỚC khi chạy, không sửa sau khi xem số):
  box GPT có RF đồng ý (RF bị U2 chặn vì IoMin ≥ 0,5 với box GPT đó)      → GIỮ
  box GPT không có RF đồng ý + cờ T2-S15 'khong_thay_vet' hoặc T2-S16 'moc_bui' → GẠCH BỎ
  box GPT không có RF đồng ý + không cờ                                    → GIỮ trong nháp + GẮN CỜ 'nguoi_xem'
  box RF                                                                   → GIỮ
So: a B0 · b chỉ RF · e luồng trên (box gắn cờ vẫn nằm trong nháp) · f = e nhưng ẩn luôn box gắn cờ (= EXP-082 c).
Cờ đo trên box GPT gốc bằng đúng dac_trung / goi_y của EXP-081 (số đọc từ YAML theo mã dòng).
Chấm như EXP-082 (IoU 0,3 chính, 0,5 phụ; thao tác = kéo + xoá + vẽ thêm). pilot OOF 2 seed · Q4 3 seed. CPU, 0 USD.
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
BIEN = ["a", "b", "e", "f"]
TEN = {"a": "a · B0 (GPT ∪ RF)", "b": "b · chỉ RF", "e": "e · gạch + gắn cờ (cờ vẫn trong nháp)", "f": "f · gạch + ẩn box gắn cờ"}


def _nap(p, ten):
    sp = importlib.util.spec_from_file_location(ten, p)
    m = importlib.util.module_from_spec(sp)
    sys.path.insert(0, str(Path(p).parent))
    sp.loader.exec_module(m)
    return m


def main():
    import cv2
    E = ROOT / "experiments"
    X82 = _nap(next(E.glob("ALN-EXP-082_*/gop_moi.py")), "x082")
    X81 = _nap(next(E.glob("ALN-EXP-081_*/ap_tieu_chuan.py")), "x081")
    G6 = X82._mod("ALN-EXP-046_*/g.py", "g046")
    from autoline import score
    from autoline import tim_vung as tv
    L = X81.kiem_bang()
    cf, cf_sha = G6._cau_hinh()
    bang = G6._bang_soi(cf)
    rcf = {"gate": cf["rf"]["gate"], "iom": cf["rf"]["iom"], "top_k": cf["rf"]["top_k"]}
    ket, hang = {"cau_hinh_sha": cf_sha}, []
    for tap in ("pilot", "q4"):
        anh, refs, bd, G, raw, mdir, seeds, no = G6.nap_tap(tap)
        masks = {a["ma"]: G6._mask_gian(mdir / f"{a['ma']}.png", cf["loc_dai_cap_k_px"]) for a in anh}
        khe = {a["ma"]: G6._khe(a, cf, bang, mdir)[0] for a in anh}
        # cờ trên box GPT gốc — không phụ thuộc seed RF
        co_g = {}
        for a in anh:
            m = a["ma"]
            img = cv2.imread(str(ROOT / "data/raw/linevue" / a["path"]))
            g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY).astype(np.float32)
            q = mdir / f"{m}.png"
            mk = (cv2.imread(str(q), cv2.IMREAD_GRAYSCALE) > 0) if q.exists() else None
            so = (khe[m] / cf["gop_vet_dai"]["khe_soi"]) if khe[m] else 69.3
            co_g[m] = [X81.goi_y(X81.dac_trung(img, g, mk, tuple(b), so, cv2, L), L)[1] for b in G.get(m, [])]
        S = {v: [] for v in BIEN}
        S5 = {v: [] for v in BIEN}
        dem_L = []
        for s in seeds:
            R = raw(s)
            C = {v: Counter() for v in BIEN}
            C5 = {v: Counter() for v in BIEN}
            d = Counter()
            for a in anh:
                m = a["ma"]
                gp = [{"id": f"G{i}", "box": list(b)} for i, b in enumerate(G.get(m, []))]
                rf = [{"id": f"R{i}", "box": list(b["box"]), "score": b["score"]} for i, b in enumerate(R.get(m, []))]
                kw = dict(mask=masks[m], khe_px=khe[m], u2="iomin")
                ta = G6.truy_vet_anh(gp, rf, rcf, **kw)
                dong_y = {x["matched_source_box"] for x in ta["box"]
                          if x["source"] == "rf" and x["after_gate_topk"] and x["after_u2"] is False and str(x["matched_source_box"]).startswith("G")}
                quyet = {}
                for i, gb in enumerate(gp):
                    if gb["id"] in dong_y:
                        quyet[gb["id"]] = "giu"
                    elif {"khong_thay_vet", "moc_bui"} & set(co_g[m][i]):
                        quyet[gb["id"]] = "gach"
                    else:
                        quyet[gb["id"]] = "co_xem"
                # đúng / sai của từng box GPT gốc (trúng vết = IoU ≥ 0,3 hoặc tâm trong vết; vùng bất định bỏ qua)
                for gb in gp:
                    b = tuple(gb["box"])
                    if any(tv.tam_trong(b, x, *no) for x in bd[m]):
                        tt = "bo_qua"
                    elif any(score.iou(b, r["box"]) >= 0.3 or tv.tam_trong(b, r["box"], *no) for r in refs[m]):
                        tt = "trung"
                    else:
                        tt = "rac"
                    d[f"{quyet[gb['id']]}|{tt}"] += 1
                    if s == seeds[0]:
                        hang.append({"tap": tap, "ma": m, "box": gb["box"], "quyet": quyet[gb["id"]], "that": tt, "co": co_g[m][int(gb["id"][1:])]})
                ke = G6.truy_vet_anh([x for x in gp if quyet[x["id"]] != "gach"], rf, rcf, **kw)
                xem = {k for k, v in quyet.items() if v == "co_xem"}
                fin_e = ke["final"]
                ub = {"a": [f["final_xywh"] for f in ta["final"]],
                      "b": [f["final_xywh"] for f in G6.truy_vet_anh([], rf, rcf, **kw)["final"]],
                      "e": [f["final_xywh"] for f in fin_e],
                      "f": [f["final_xywh"] for f in G6.truy_vet_anh([x for x in gp if quyet[x["id"]] == "giu"], rf, rcf, **kw)["final"]]}
                # box cuối của e mang cờ người xem = mọi cha là box GPT gắn cờ
                cxe = [f["final_xywh"] for f in fin_e if f["merge_parent_ids"] and all(p in xem for p in f["merge_parent_ids"])]
                d["e_box_co"] += len(cxe)
                for b in cxe:
                    if any(tv.tam_trong(tuple(b), x, *no) for x in bd[m]):
                        continue
                    trung = any(score.iou(tuple(b), r["box"]) >= 0.3 for r in refs[m])
                    d["e_co_TP" if trung else "e_co_FP"] += 1
                for v in BIEN:
                    c, _ = X82.cham(ub[v], refs[m], bd[m], no, score, tv, 0.3)
                    C[v] += c
                    C[v]["box"] += len(ub[v])
                    C5[v] += X82.cham(ub[v], refs[m], bd[m], no, score, tv, 0.5)[0]
            for v in BIEN:
                C[v]["anh"] = C5[v]["anh"] = len(anh)
                S[v].append(C[v])
                S5[v].append(C5[v])
            dem_L.append(d)

        def tb(Ls, k):
            return float(np.mean([x.get(k, 0) for x in Ls]))

        def chi_so(Ls):
            tp, fp, vet = tb(Ls, "TP"), tb(Ls, "keo") + tb(Ls, "xoa"), tb(Ls, "vet")
            P, Rr = tp / max(tp + fp, 1e-9), tp / max(vet, 1e-9)
            return {"box": round(tb(Ls, "box"), 1), "TP": round(tp, 1), "FP": round(fp, 1), "FN": round(vet - tp, 1),
                    "P": round(P, 3), "R": round(Rr, 3), "F1": round(2 * P * Rr / max(P + Rr, 1e-9), 3),
                    "thao_tac_anh": round((tb(Ls, "keo") + tb(Ls, "xoa") + tb(Ls, "ve_them")) / Ls[0]["anh"], 2)}
        q = {k: round(tb(dem_L, k), 1) for k in set().union(*dem_L)}
        nhom = {}
        for qd in ("giu", "gach", "co_xem"):
            tr, rc = q.get(f"{qd}|trung", 0), q.get(f"{qd}|rac", 0)
            nhom[qd] = {"box": round(tr + rc + q.get(f"{qd}|bo_qua", 0), 1), "trung_vet": tr, "rac": rc, "ti_le_rac": round(rc / max(tr + rc, 1e-9), 3)}
        ket[tap] = {"anh": len(anh), "seeds": list(seeds), "vet": round(tb(S["a"], "vet"), 1), "box_gpt": nhom,
                    "e_box_gan_co": q.get("e_box_co", 0), "e_box_gan_co_anh": round(q.get("e_box_co", 0) / len(anh), 2),
                    "e_box_gan_co_TP": q.get("e_co_TP", 0), "e_box_gan_co_FP": q.get("e_co_FP", 0),
                    "iou03": {v: chi_so(S[v]) for v in BIEN}, "iou05": {v: chi_so(S5[v]) for v in BIEN}}
        print(tap, json.dumps({"box_gpt": nhom, **{v: ket[tap]["iou03"][v] for v in BIEN}, "co": [ket[tap]["e_box_gan_co"], ket[tap]["e_box_gan_co_TP"], ket[tap]["e_box_gan_co_FP"]]}, ensure_ascii=False))
    (HERE / "ket_qua.json").write_text(json.dumps(ket, ensure_ascii=False, indent=1), encoding="utf-8")
    out = ROOT / "runs/ALN-EXP-083"
    out.mkdir(parents=True, exist_ok=True)
    (out / "ket_qua.json").write_text(json.dumps(ket, ensure_ascii=False, indent=1), encoding="utf-8")
    (out / "hang_box_gpt.json").write_text(json.dumps(hang, ensure_ascii=False), encoding="utf-8")
    ve(ket)
    ve_anh(hang, cv2)


def ve(ket):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    (HERE / "figs").mkdir(exist_ok=True)
    f, axs = plt.subplots(1, 4, figsize=(20, 5))
    ax = axs[0]
    x = np.arange(2)
    for i, (qd, c, t) in enumerate((("giu", "tab:green", "GIỮ (RF đồng ý)"), ("gach", "tab:red", "GẠCH (cờ bảng)"), ("co_xem", "gold", "GẮN CỜ người xem"))):
        tr = [ket[k]["box_gpt"][qd]["trung_vet"] for k in ("pilot", "q4")]
        rc = [ket[k]["box_gpt"][qd]["rac"] for k in ("pilot", "q4")]
        ax.bar(x + (i - 1) * 0.27, tr, 0.27, color=c, label=f"{t} — trúng vết")
        bb = ax.bar(x + (i - 1) * 0.27, rc, 0.27, bottom=tr, color=c, alpha=0.35, hatch="//", label=f"{t} — rác")
        ax.bar_label(bb, labels=[f"{a:.0f}/{a + b:.0f}" for a, b in zip(tr, rc)], fontsize=7)
    ax.set_xticks(x)
    ax.set_xticklabels(["pilot", "Q4"])
    ax.set_title("Box GPT chia 3 nhóm (nhãn = trúng / tổng)", fontsize=10)
    ax.legend(fontsize=6)
    mau = {"a": "#7f7f7f", "b": "#4e79a7", "e": "#f28e2b", "f": "#59a14f"}
    for j, (k, ten) in enumerate((("P", "Precision @IoU 0,3"), ("F1", "F1 @IoU 0,3"), ("thao_tac_anh", "Thao tác người / ảnh (thấp = tốt)"))):
        ax = axs[j + 1]
        for i, v in enumerate(BIEN):
            bb = ax.bar(x + (i - 1.5) * 0.2, [ket[t]["iou03"][v][k] for t in ("pilot", "q4")], 0.2, color=mau[v], label=TEN[v])
            ax.bar_label(bb, fmt="%.2f", fontsize=7)
        ax.set_xticks(x)
        ax.set_xticklabels(["pilot", "Q4"])
        ax.set_title(ten, fontsize=10)
    h, l = axs[1].get_legend_handles_labels()
    f.legend(h, l, loc="lower center", ncol=4, fontsize=9)
    f.suptitle("EXP-083 — kiểm box GPT bằng RF + 2 cờ bảng đặc tính: giữ / gạch / gắn cờ người xem", fontsize=12)
    f.tight_layout(rect=(0, 0.08, 1, 1))
    f.savefig(HERE / "figs" / "so_sanh.png", dpi=80)
    plt.close(f)


def ve_anh(hang, cv2):
    """3 ảnh pilot có nhiều box GPT nhất: xanh = giữ · đỏ = gạch · vàng = gắn cờ."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    p = [h for h in hang if h["tap"] == "pilot"]
    dem = Counter(h["ma"] for h in p)
    chon = [m for m, _ in dem.most_common(3)]
    path = {x["ma"]: x["path"] for x in json.loads((ROOT / "runs/ALN-044/pilot/danh_sach.json").read_text(encoding="utf-8"))["anh"]}
    mau = {"giu": (0, 200, 0), "gach": (230, 0, 0), "co_xem": (255, 200, 0)}
    f, axs = plt.subplots(1, len(chon), figsize=(5 * len(chon), 9))
    for ax, m in zip(np.atleast_1d(axs), chon):
        im = cv2.cvtColor(cv2.imread(str(ROOT / "data/raw/linevue" / path[m])), cv2.COLOR_BGR2RGB)
        for h in p:
            if h["ma"] != m:
                continue
            x, y, w, hh = [int(v) for v in h["box"]]
            cv2.rectangle(im, (x, y), (x + w, y + hh), mau[h["quyet"]], 4)
            cv2.putText(im, "R" if h["that"] == "rac" else "V", (x, max(20, y - 6)), cv2.FONT_HERSHEY_SIMPLEX, 1.0, mau[h["quyet"]], 3)
        bx = [h["box"] for h in p if h["ma"] == m]
        x0 = max(0, int(min(b[0] for b in bx)) - 150)
        x1 = min(im.shape[1], int(max(b[0] + b[2] for b in bx)) + 150)
        ax.imshow(im[:, x0:x1])
        ax.set_title(m, fontsize=9)
        ax.axis("off")
    f.suptitle("EXP-083 — box GPT: xanh = GIỮ · đỏ = GẠCH · vàng = GẮN CỜ người xem · chữ V = trúng vết thật, R = rác", fontsize=11)
    f.tight_layout()
    f.savefig(HERE / "figs" / "anh.png", dpi=70)
    plt.close(f)


if __name__ == "__main__":
    if sys.argv[1:] == ["ve"]:
        import cv2
        ve(json.loads((HERE / "ket_qua.json").read_text(encoding="utf-8")))
        ve_anh(json.loads((ROOT / "runs/ALN-EXP-083/hang_box_gpt.json").read_text(encoding="utf-8")), cv2)
    else:
        main()
