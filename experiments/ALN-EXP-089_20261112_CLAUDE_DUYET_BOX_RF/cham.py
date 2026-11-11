"""EXP-089 bước 2 — chấm quyết định Claude duyệt box nháp CHỈ RF seed 0 (quyet_dinh_claude.json, khoá sha) với nhãn Q4.
(1) gạch / giữ đúng không (box trúng vết IoU ≥ 0,3 · tâm trong vết · rác; vùng bất định bỏ qua) · (2) chỉ RF trước ↔ sau duyệt · B0 seed 0 tham khảo. IoU 0,3.
"""
import hashlib
import importlib.util
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
ANH = ["Q05", "Q08", "Q09", "Q10", "Q11"]


def _nap(p, ten):
    sp = importlib.util.spec_from_file_location(ten, p)
    m = importlib.util.module_from_spec(sp)
    sys.path.insert(0, str(Path(p).parent))
    sp.loader.exec_module(m)
    return m


def main():
    import cv2
    X82 = _nap(next((ROOT / "experiments").glob("ALN-EXP-082_*/gop_moi.py")), "x082")
    G6 = X82._mod("ALN-EXP-046_*/g.py", "g046")
    from autoline import score
    from autoline import tim_vung as tv
    p = HERE / "quyet_dinh_claude.json"
    sha = hashlib.sha256(p.read_bytes()).hexdigest()
    QD = json.loads(p.read_text(encoding="utf-8"))["anh"]
    cf, _ = G6._cau_hinh()
    bang = G6._bang_soi(cf)
    rcf = {"gate": cf["rf"]["gate"], "iom": cf["rf"]["iom"], "top_k": cf["rf"]["top_k"]}
    anh, refs, bd, G, raw, mdir, seeds, no = G6.nap_tap("q4")
    A = {a["ma"]: a for a in anh}
    R0 = raw(0)
    nhom, hang = Counter(), []
    C = {v: Counter() for v in ("RF_truoc", "RF_sau", "B0_seed0")}
    for m in ANH:
        rf = [{"id": f"R{i}", "box": list(b["box"]), "score": b["score"]} for i, b in enumerate(R0.get(m, []))]
        kw = dict(mask=G6._mask_gian(mdir / f"{m}.png", cf["loc_dai_cap_k_px"]), khe_px=G6._khe(A[m], cf, bang, mdir)[0], u2="iomin")
        rb = [list(f["final_xywh"]) for f in G6.truy_vet_anh([], rf, rcf, **kw)["final"]]
        b0 = [list(f["final_xywh"]) for f in G6.truy_vet_anh([{"id": f"G{i}", "box": list(b)} for i, b in enumerate(G.get(m, []))], rf, rcf, **kw)["final"]]
        q = {d["g"]: d for d in QD[m]}
        assert len(q) == len(rb), (m, len(q), len(rb))
        giu = [b for i, b in enumerate(rb) if q[f"R{i}"]["quyet"] != "gach"]
        for i, b in enumerate(rb):
            if any(tv.tam_trong(tuple(b), x, *no) for x in bd[m]):
                tt = "bo_qua"
            elif any(score.iou(tuple(b), r["box"]) >= 0.3 for r in refs[m]):
                tt = "TP03"
            elif any(tv.tam_trong(tuple(b), r["box"], *no) for r in refs[m]):
                tt = "tam"
            else:
                tt = "rac"
            nhom[f"{q[f'R{i}']['quyet']}|{tt}"] += 1
            hang.append({"ma": m, "g": f"R{i}", "box": b, "quyet": q[f"R{i}"]["quyet"], "that": tt, "tin": q[f"R{i}"]["tin"]})
        for ten, ub in (("RF_truoc", rb), ("RF_sau", giu), ("B0_seed0", b0)):
            c, _ = X82.cham(ub, refs[m], bd[m], no, score, tv, 0.3)
            C[ten] += c
            C[ten]["box"] += len(ub)
    out = {"sha_quyet_dinh": sha, "anh": ANH, "rf_seed": 0, "vet": sum(len(refs[m]) for m in ANH), "box_rf_theo_quyet": dict(nhom),
           "theo_tin": dict(Counter(f"{h['tin']}|{h['quyet']}|{h['that']}" for h in hang))}
    for v, c in C.items():
        tp, fp, vet = c["TP"], c["keo"] + c["xoa"], c["vet"]
        P, Rr = tp / max(tp + fp, 1e-9), tp / max(vet, 1e-9)
        out[v] = {"box": c["box"], "TP": tp, "FP": fp, "FN": vet - tp, "P": round(P, 3), "R": round(Rr, 3),
                  "F1": round(2 * P * Rr / max(P + Rr, 1e-9), 3), "thao_tac_anh": round((c["keo"] + c["xoa"] + c["ve_them"]) / len(ANH), 2)}
    (HERE / "ket_qua.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(out, ensure_ascii=False))
    ve(hang, refs, A, out, cv2)


def ve(hang, refs, A, out, cv2):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    (HERE / "figs").mkdir(exist_ok=True)
    f, axs = plt.subplots(1, len(ANH), figsize=(4 * len(ANH), 10))
    mau = {"giu": (0, 200, 0), "gach": (230, 0, 0)}
    for ax, m in zip(axs, ANH):
        im = cv2.cvtColor(cv2.imread(str(ROOT / "data/raw/linevue" / A[m]["path"])), cv2.COLOR_BGR2RGB)
        for r in refs[m]:
            x, y, w, h = [int(t) for t in r["box"]]
            cv2.rectangle(im, (x, y), (x + w, y + h), (255, 255, 255), 3)
        hm = [h for h in hang if h["ma"] == m]
        for h in hm:
            x, y, w, hh = [int(t) for t in h["box"]]
            cv2.rectangle(im, (x, y), (x + w, y + hh), mau[h["quyet"]], 3)
            cv2.putText(im, h["g"], (x, max(20, y - 6)), cv2.FONT_HERSHEY_SIMPLEX, 0.9, mau[h["quyet"]], 2)
        xs = [r["box"][0] for r in refs[m]] + [h["box"][0] for h in hm]
        xe = [r["box"][0] + r["box"][2] for r in refs[m]] + [h["box"][0] + h["box"][2] for h in hm]
        x0, x1 = max(0, int(min(xs)) - 100), min(im.shape[1], int(max(xe)) + 100)
        ax.imshow(im[:, x0:x1])
        ax.set_title(f"{m}: người {len(refs[m])} · RF {len(hm)} (giữ {sum(h['quyet'] != 'gach' for h in hm)})", fontsize=10)
        ax.axis("off")
    a, b = out["RF_truoc"], out["RF_sau"]
    f.suptitle(f"EXP-089 — Claude duyệt box CHỈ RF (seed 0) bằng bộ luật: XANH = giữ · ĐỎ = gạch · TRẮNG = người vẽ\n"
               f"@IoU 0,3: trước P {a['P']} R {a['R']} F1 {a['F1']} → sau P {b['P']} R {b['R']} F1 {b['F1']}", fontsize=11)
    f.tight_layout()
    f.savefig(HERE / "figs" / "so_sanh.png", dpi=70)
    plt.close(f)


if __name__ == "__main__":
    main()
