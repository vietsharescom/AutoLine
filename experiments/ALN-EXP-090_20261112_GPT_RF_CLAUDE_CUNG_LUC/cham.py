"""EXP-090 bước 2 — chấm quyết định Claude (quyet_dinh_claude.json, khoá sha) trên ứng viên hợp B0 + chỉ RF (seed 0), nhãn Q4. IoU 0,3.
Số chính = "GPT + RF + Claude" (hợp mọi ứng viên, giữ theo Claude) — đúng luồng Andy hỏi. So B0 · chỉ RF (không duyệt).
B0 + Claude / RF + Claude = tập con, CHỈ tham khảo: Claude gạch "trùng" so với cả hợp, nên trên tập con có thể mất box.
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
ANH = ["Q07", "Q12", "Q13", "Q14", "Q15"]


def _nap(p, ten):
    sp = importlib.util.spec_from_file_location(ten, p)
    m = importlib.util.module_from_spec(sp)
    sys.path.insert(0, str(Path(p).parent))
    sp.loader.exec_module(m)
    return m


def main():
    import cv2
    X82 = _nap(next((ROOT / "experiments").glob("ALN-EXP-082_*/gop_moi.py")), "x082")
    CB = _nap(HERE / "chuan_bi.py", "cb090")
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
    BIEN = ["B0", "chi_RF", "GPT_RF_Claude", "B0_Claude_thamkhao", "RF_Claude_thamkhao"]
    C = {v: Counter() for v in BIEN}
    nhom, hang = Counter(), []
    for m in ANH:
        uv = CB.ung_vien(G6, A[m], G, R0, cf, bang, rcf, mdir)
        q = {d["c"]: d for d in QD[m]}
        assert len(q) == len(uv), (m, len(q), len(uv))
        for i, u in enumerate(uv):
            u["quyet"] = q[f"C{i}"]["quyet"]
            u["tin"] = q[f"C{i}"]["tin"]
            b = tuple(u["box"])
            if any(tv.tam_trong(b, x, *no) for x in bd[m]):
                tt = "bo_qua"
            elif any(score.iou(b, r["box"]) >= 0.3 for r in refs[m]):
                tt = "TP03"
            elif any(tv.tam_trong(b, r["box"], *no) for r in refs[m]):
                tt = "tam"
            else:
                tt = "rac"
            nhom[f"{u['quyet']}|{tt}"] += 1
            nhom[f"nguon_{u['nguon']}|{u['quyet']}|{tt}"] += 1
            hang.append(dict(u, ma=m, c=f"C{i}", that=tt))
        tap = {"B0": [u for u in uv if u["nguon"] in "gb"], "chi_RF": [u for u in uv if u["nguon"] in "rb"],
               "GPT_RF_Claude": [u for u in uv if u["quyet"] != "gach"],
               "B0_Claude_thamkhao": [u for u in uv if u["nguon"] in "gb" and u["quyet"] != "gach"],
               "RF_Claude_thamkhao": [u for u in uv if u["nguon"] in "rb" and u["quyet"] != "gach"]}
        for v in BIEN:
            ub = [u["box"] for u in tap[v]]
            c, _ = X82.cham(ub, refs[m], bd[m], no, score, tv, 0.3)
            C[v] += c
            C[v]["box"] += len(ub)
    out = {"sha_quyet_dinh": sha, "anh": ANH, "rf_seed": 0, "vet": sum(len(refs[m]) for m in ANH), "vet_theo_anh": {m: len(refs[m]) for m in ANH},
           "quyet_dinh": dict(nhom)}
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
    co = [m for m in ANH if any(h["ma"] == m for h in hang) or refs[m]]
    f, axs = plt.subplots(1, len(co), figsize=(4 * len(co), 10))
    for ax, m in zip(axs, co):
        im = cv2.cvtColor(cv2.imread(str(ROOT / "data/raw/linevue" / A[m]["path"])), cv2.COLOR_BGR2RGB)
        for r in refs[m]:
            x, y, w, h = [int(t) for t in r["box"]]
            cv2.rectangle(im, (x, y), (x + w, y + h), (255, 255, 255), 3)
        hm = [h for h in hang if h["ma"] == m]
        for h in hm:
            x, y, w, hh = [int(t) for t in h["box"]]
            c = (0, 200, 0) if h["quyet"] != "gach" else (230, 0, 0)
            cv2.rectangle(im, (x, y), (x + w, y + hh), c, 3)
            cv2.putText(im, f"{h['c']}{h['nguon']}", (x, max(20, y - 6)), cv2.FONT_HERSHEY_SIMPLEX, 0.8, c, 2)
        xs = [r["box"][0] for r in refs[m]] + [h["box"][0] for h in hm] or [800]
        xe = [r["box"][0] + r["box"][2] for r in refs[m]] + [h["box"][0] + h["box"][2] for h in hm] or [1100]
        x0, x1 = max(0, int(min(xs)) - 100), min(im.shape[1], int(max(xe)) + 100)
        ax.imshow(im[:, x0:x1])
        ax.set_title(f"{m}: người {len(refs[m])} · ứng viên {len(hm)} (giữ {sum(h['quyet'] != 'gach' for h in hm)})", fontsize=10)
        ax.axis("off")
    a, b, c = out["B0"], out["chi_RF"], out["GPT_RF_Claude"]
    f.suptitle(f"EXP-090 — GPT + RF tìm box, Claude áp luật duyệt: XANH = giữ · ĐỎ = gạch · TRẮNG = người vẽ (g = GPT · r = RF · b = cả hai)\n"
               f"F1 @0,3: B0 {a['F1']} · chỉ RF {b['F1']} · GPT + RF + Claude {c['F1']}", fontsize=11)
    f.tight_layout()
    f.savefig(HERE / "figs" / "so_sanh.png", dpi=70)
    plt.close(f)


if __name__ == "__main__":
    main()
