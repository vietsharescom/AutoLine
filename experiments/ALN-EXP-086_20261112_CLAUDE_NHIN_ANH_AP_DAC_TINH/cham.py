"""EXP-086 bước 2 (dùng lại cham.py EXP-085) — chấm box Claude nhìn (box_claude.json, khoá sha) với nhãn pilot; so B0 + chỉ RF trên CÙNG 5 ảnh.
IoU 0,3 số chính (QĐ 161) + tâm trong vết (chẩn đoán, QĐ 94); vùng bất định bỏ qua; lớp so trên box trúng. CPU, 0 USD.
"""
import hashlib
import importlib.util
import json
import sys
from collections import Counter
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
ANH = ["P12", "P14", "P15", "P16"]   # P17 không thuộc 23 ảnh pilot có chấm (Claude chọn nhầm) → box P17 giữ trong tệp, không chấm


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
    BAN = sys.argv[1] if sys.argv[1:] else "v1"   # v1 = box gốc · v2 = sau chinh_luat.py
    p_box = HERE / ("box_claude.json" if BAN == "v1" else "box_claude_v2.json")
    sha = hashlib.sha256(p_box.read_bytes()).hexdigest()
    CL = json.loads(p_box.read_text(encoding="utf-8"))["anh"]
    cf, _ = G6._cau_hinh()
    bang = G6._bang_soi(cf)
    rcf = {"gate": cf["rf"]["gate"], "iom": cf["rf"]["iom"], "top_k": cf["rf"]["top_k"]}
    T, _ = G6._tp()
    anh, refs0, bd, G, raw, mdir, seeds, no = G6.nap_tap("pilot")
    ds, ref, _, _, _ = T.nap_pilot()
    path = {a["ma"]: a["path"] for a in anh}
    lopgt = {}
    for a in ds:
        if a["ma"] in ANH:
            _, r, _, _ = T.E1._anh_lv(dict(a, path=path[a["ma"]]), ref, None)
            lopgt[a["ma"]] = {x["id"]: X81.lop_chuan(x.get("lop")) for x in r}
    masks = {m: G6._mask_gian(mdir / f"{m}.png", cf["loc_dai_cap_k_px"]) for m in ANH}
    khe = {a["ma"]: G6._khe(a, cf, bang, mdir)[0] for a in anh if a["ma"] in ANH}
    C = {v: Counter() for v in ("claude", "B0", "chi_RF")}
    theo_anh, lop, tin = {}, Counter(), Counter()
    rf_ve = {}
    for m in ANH:
        cb = [tuple(b["box"]) for b in CL[m]]
        c, vk = X82.cham(cb, refs0[m], bd[m], no, score, tv, 0.3)
        C["claude"] += c
        C["claude"]["box"] += len(cb)
        mt = score.match([score.Pred(f"u{i}", "a", "x", b) for i, b in enumerate(cb)],
                         [score.GoldBox(r["id"], "a", "x", tuple(r["box"])) for r in refs0[m]], iou=0.3, by_class=False)
        for p, g, _ in mt.pairs:
            i = int(p[1:])
            dl, gl = X81.lop_chuan(CL[m][i]["lop"]), lopgt[m].get(g)
            lop[f"{gl}→{dl}"] += 1
            lop["dung"] += dl == gl
        trung = {int(p[1:]) for p, _, _ in mt.pairs}
        for i, b in enumerate(CL[m]):
            tin[f"{b['tin']}|{'TP' if i in trung else 'FP'}"] += 1
        C["claude"]["tam"] += sum(any(tv.tam_trong(b, r["box"], *no) for r in refs0[m]) for b in cb)
        theo_anh[m] = {"vet": len(refs0[m]), "claude_box": len(cb), "claude_TP": c["TP"]}
        for s in seeds:
            R = raw(s)
            gp = [{"id": f"G{i}", "box": list(b)} for i, b in enumerate(G.get(m, []))]
            rf = [{"id": f"R{i}", "box": list(b["box"]), "score": b["score"]} for i, b in enumerate(R.get(m, []))]
            kw = dict(mask=masks[m], khe_px=khe[m], u2="iomin")
            for ten, ub in (("B0", [f["final_xywh"] for f in G6.truy_vet_anh(gp, rf, rcf, **kw)["final"]]),
                            ("chi_RF", [f["final_xywh"] for f in G6.truy_vet_anh([], rf, rcf, **kw)["final"]])):
                c2, _ = X82.cham(ub, refs0[m], bd[m], no, score, tv, 0.3)
                for k, v in c2.items():
                    C[ten][k] += v / len(seeds)
                C[ten]["box"] += len(ub) / len(seeds)
                if ten == "chi_RF" and s == seeds[0]:
                    rf_ve[m] = ub
            theo_anh[m]["chi_RF_TP_tb"] = None
    out = {"sha_box_claude": sha, "anh": ANH}
    for v, c in C.items():
        tp, fp, vet = c["TP"], c["keo"] + c["xoa"], c["vet"]
        P, Rr = tp / max(tp + fp, 1e-9), tp / max(vet, 1e-9)
        out[v] = {"box": round(c["box"], 1), "TP": round(tp, 1), "FP": round(fp, 1), "FN": round(vet - tp, 1),
                  "P": round(P, 3), "R": round(Rr, 3), "F1": round(2 * P * Rr / max(P + Rr, 1e-9), 3),
                  "thao_tac_anh": round((c["keo"] + c["xoa"] + c["ve_them"]) / len(ANH), 2)}
    out["claude"]["tam_trong_vet"] = C["claude"]["tam"]
    out["lop_tren_TP"] = dict(lop)
    out["tin_cay"] = dict(tin)
    out["theo_anh"] = theo_anh
    out["gt_lop"] = dict(Counter(v for d in lopgt.values() for v in d.values()))
    (HERE / ("ket_qua.json" if BAN == "v1" else "ket_qua_v2.json")).write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(out, ensure_ascii=False))
    ve(CL, refs0, rf_ve, path, out, cv2, BAN)


def ve(CL, refs0, rf_ve, path, out, cv2, BAN="v1"):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    (HERE / "figs").mkdir(exist_ok=True)
    f, axs = plt.subplots(1, len(ANH), figsize=(4 * len(ANH), 10))
    for ax, m in zip(axs, ANH):
        im = cv2.cvtColor(cv2.imread(str(ROOT / "data/raw/linevue" / path[m])), cv2.COLOR_BGR2RGB)
        for r in refs0[m]:
            x, y, w, h = [int(t) for t in r["box"]]
            cv2.rectangle(im, (x, y), (x + w, y + h), (255, 255, 255), 3)
        for b in rf_ve.get(m, []):
            x, y, w, h = [int(t) for t in b]
            cv2.rectangle(im, (x, y), (x + w, y + h), (60, 120, 255), 2)
        for b in CL[m]:
            x, y, w, h = [int(t) for t in b["box"]]
            cv2.rectangle(im, (x, y), (x + w, y + h), (255, 40, 40), 3)
        xs = [r["box"][0] for r in refs0[m]] + [b["box"][0] for b in CL[m]]
        xe = [r["box"][0] + r["box"][2] for r in refs0[m]] + [b["box"][0] + b["box"][2] for b in CL[m]]
        x0, x1 = max(0, int(min(xs, default=800)) - 100), min(im.shape[1], int(max(xe, default=1100)) + 100)
        ax.imshow(im[:, x0:x1])
        ax.set_title(f"{m}: người {len(refs0[m])} · Claude {len(CL[m])} (trúng {out['theo_anh'][m]['claude_TP']})", fontsize=10)
        ax.axis("off")
    c, b0, rf = out["claude"], out["B0"], out["chi_RF"]
    f.suptitle(f"EXP-086 {BAN} — Claude nhìn + áp bảng đặc tính, 4 ảnh pilot: ĐỎ = Claude · TRẮNG = người vẽ · XANH = chỉ RF (seed 0)\n"
               f"@IoU 0,3 — Claude P {c['P']} R {c['R']} F1 {c['F1']} · chỉ RF P {rf['P']} R {rf['R']} F1 {rf['F1']} · B0 P {b0['P']} R {b0['R']} F1 {b0['F1']}", fontsize=11)
    f.tight_layout()
    f.savefig(HERE / "figs" / ("so_sanh.png" if BAN == "v1" else "so_sanh_v2.png"), dpi=70)
    plt.close(f)


if __name__ == "__main__":
    main()
