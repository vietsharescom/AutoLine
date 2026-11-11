"""EXP-093 bước 2 — chấm (khoá sha quyết định) trên ứng viên đã lưu (runs/ALN-EXP-093/xem/ung_vien.json) với nhãn Q4.
6 cách trên CÙNG ảnh, cùng quyết định Claude: chỉ GPT · chỉ RF · GPT ∪ RF (B0) — mỗi cách có / không Claude duyệt. IoU 0,3 chính + 0,5.
Thêm: đúng / sai từng quyết định theo luật.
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


def _mod(p, ten):
    sp = importlib.util.spec_from_file_location(ten, p)
    m = importlib.util.module_from_spec(sp)
    sys.path.insert(0, str(Path(p).parent))
    sp.loader.exec_module(m)
    return m


def main():
    import cv2
    X82 = _mod(next((ROOT / "experiments").glob("ALN-EXP-082_*/gop_moi.py")), "x082")
    G6 = X82._mod("ALN-EXP-046_*/g.py", "g046")
    from autoline import score
    from autoline import tim_vung as tv
    UV = json.loads((ROOT / "runs/ALN-EXP-093/xem/ung_vien.json").read_text(encoding="utf-8"))
    p = HERE / "quyet_dinh_claude.json"
    sha = hashlib.sha256(p.read_bytes()).hexdigest()
    QD = json.loads(p.read_text(encoding="utf-8"))["anh"]
    anh, refs, bd, _, _, _, _, no = G6.nap_tap("q4")
    A = {a["ma"]: a for a in anh}
    BIEN = {"chi_GPT": "G", "chi_RF": "R", "GPT_RF_B0": "U"}
    C = {(v, cl, iou): Counter() for v in BIEN for cl in (0, 1) for iou in (0.3, 0.5)}
    luat, hang = Counter(), []
    for m, d in UV.items():
        uv = d["ung_vien"]
        q = {x["c"]: x for x in QD[m]}
        assert len(q) == len(uv)
        for i, u in enumerate(uv):
            u.update(quyet=q[f"C{i}"]["quyet"], luat=q[f"C{i}"]["luat"])
            b = tuple(u["box"])
            tt = "bo_qua" if any(tv.tam_trong(b, x, *no) for x in bd[m]) else "TP" if any(score.iou(b, r["box"]) >= 0.3 for r in refs[m]) \
                else "tam" if any(tv.tam_trong(b, r["box"], *no) for r in refs[m]) else "rac"
            luat[f"{u['quyet']}|luat{u['luat']}|{tt}"] += 1
            hang.append(dict(u, ma=m, c=f"C{i}", that=tt))
        for v, k in BIEN.items():
            for cl in (0, 1):
                ub = [u["box"] for u in uv if k in u["thuoc"] and (cl == 0 or u["quyet"] != "gach")]
                for iou in (0.3, 0.5):
                    c, _ = X82.cham(ub, refs[m], bd[m], no, score, tv, iou)
                    C[(v, cl, iou)] += c
                    C[(v, cl, iou)]["box"] += len(ub)
    out = {"sha_quyet_dinh": sha, "anh": list(UV), "rf_seed": 0, "vet": sum(len(refs[m]) for m in UV), "theo_luat": dict(sorted(luat.items()))}
    for (v, cl, iou), c in C.items():
        tp, fp, vet = c["TP"], c["keo"] + c["xoa"], c["vet"]
        P, Rr = tp / max(tp + fp, 1e-9), tp / max(vet, 1e-9)
        out.setdefault(f"iou{str(iou).replace('.', '')}", {})[v + ("_Claude" if cl else "")] = {
            "box": c["box"], "TP": tp, "FP": fp, "FN": vet - tp, "P": round(P, 3), "R": round(Rr, 3), "F1": round(2 * P * Rr / max(P + Rr, 1e-9), 3),
            "thao_tac_anh": round((c["keo"] + c["xoa"] + c["ve_them"]) / len(UV), 2)}
    (HERE / "ket_qua.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(out, ensure_ascii=False))
    ve(hang, refs, A, out, cv2)


def ve(hang, refs, A, out, cv2):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np
    (HERE / "figs").mkdir(exist_ok=True)
    ma = list(dict.fromkeys(h["ma"] for h in hang))
    f, axs = plt.subplots(1, len(ma) + 1, figsize=(4 * (len(ma) + 1), 10), gridspec_kw={"width_ratios": [1] * len(ma) + [1.6]})
    for ax, m in zip(axs, ma):
        im = cv2.cvtColor(cv2.imread(str(ROOT / "data/raw/linevue" / A[m]["path"])), cv2.COLOR_BGR2RGB)
        for r in refs[m]:
            x, y, w, h = [int(t) for t in r["box"]]
            cv2.rectangle(im, (x, y), (x + w, y + h), (255, 255, 255), 3)
        hm = [h for h in hang if h["ma"] == m]
        for h in hm:
            x, y, w, hh = [int(t) for t in h["box"]]
            cv2.rectangle(im, (x, y), (x + w, y + hh), (0, 200, 0) if h["quyet"] != "gach" else (230, 0, 0), 2)
        xs = [r["box"][0] for r in refs[m]] + [h["box"][0] for h in hm]
        xe = [r["box"][0] + r["box"][2] for r in refs[m]] + [h["box"][0] + h["box"][2] for h in hm]
        ax.imshow(im[:, max(0, int(min(xs)) - 80):min(im.shape[1], int(max(xe)) + 80)])
        ax.set_title(f"{m}: người {len(refs[m])} · ứng viên {len(hm)}", fontsize=10)
        ax.axis("off")
    ax = axs[-1]
    ten = ["chi_GPT", "chi_RF", "GPT_RF_B0"]
    x = np.arange(3)
    for j, (cl, mau) in enumerate((("", "#bbbbbb"), ("_Claude", "#2ca02c"))):
        bb = ax.bar(x + (j - 0.5) * 0.38, [out["iou03"][t + cl]["F1"] for t in ten], 0.38, color=mau, label="không duyệt" if not cl else "+ Claude duyệt")
        ax.bar_label(bb, fmt="%.2f", fontsize=9)
    ax.set_xticks(x)
    ax.set_xticklabels(["chỉ GPT", "chỉ RF", "GPT ∪ RF"])
    ax.set_title("F1 @IoU 0,3 — cùng ảnh, cùng bộ luật", fontsize=10)
    ax.legend(fontsize=9)
    f.suptitle("EXP-093 — cùng bộ luật (EXP-088 / 089) cho GPT · RF · GPT + RF: XANH = giữ · ĐỎ = gạch · TRẮNG = người vẽ", fontsize=11)
    f.tight_layout()
    f.savefig(HERE / "figs" / "so_sanh.png", dpi=70)
    plt.close(f)


if __name__ == "__main__":
    main()
