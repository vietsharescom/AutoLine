"""ALN-EXP-118 — cổng lớp scratch / deposit / abrasion (README §3, QĐ 303). DINOv2-small patch-mean + kNN / logistic / logistic + đặc tính,
chia bỏ-1-video. Nhãn: nhóm Andy v5, ghi đè bằng nhãn Andy 14/11 (EXP-072 40 ô + tấm mở rộng 34 ô).

  python experiments/ALN-EXP-118_20261114_CONG_LOP_3_LOP/cong_lop.py
Ra: runs/ALN-EXP-118/ket_qua.json · figs/f1_theo_bo.png · figs/nham_3_lop.png. GPU RTX 2060 / CPU, 0 USD.
"""
import ast
import csv
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
E65 = ROOT / "experiments/ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT"
E72 = ROOT / "experiments/ALN-EXP-072_20261110_VUNG_SCRATCH_DAY_DAC"
for p in (E65, E72, ROOT / "src"):
    sys.path.insert(0, str(p))
import quet_nau_do as Q  # noqa: E402
import nhom_andy as N  # noqa: E402
import vung_day_dac as V  # noqa: E402
from autoline import be_rong_soi as BR  # noqa: E402

OUT = ROOT / "runs/ALN-EXP-118"
FIG = HERE / "figs"
SEED = 20261114
LOP = ("scratch", "deposit", "abrasion")
V5 = {"long_scratch": "scratch", "gouge_nick": "scratch", "deposit": "deposit", "abrasion": "abrasion"}
CAM = ("inspection_09", "inspection_14")


def nhan_andy_1411():
    """id → lớp theo nhãn Andy 14/11 (None = Andy nói không thuộc 3 lớp → loại)."""
    out = {}
    g = {int(r["o"]): int(r["nhom_andy_1522"]) for r in csv.DictReader(open(E72 / "figs/andy_nhom_scratch_20261114.csv", encoding="utf-8"))}
    for r in csv.DictReader(open(E72 / "figs/andy_cham_vung_roi.csv", encoding="utf-8")):
        o = int(r["o"])
        if o in (9, 20, 29, 36, 27):
            out[r["id"]] = None                     # nhô / OTHER / rộp nhô
        elif g.get(o) in (1, 2, 3, 6):
            out[r["id"]] = "scratch"
        elif g.get(o) == 4:
            out[r["id"]] = None                     # chưa gọi lỗi
    for r in csv.DictReader(open(E72 / "figs/tam_mo_rong_ket_qua.csv", encoding="utf-8-sig")):
        out[r["id"]] = {"V": "scratch", "R": "scratch", "R_gop": "scratch", "DEP": "deposit", "ABR": "abrasion"}.get(r["andy"])
    return out


def iou(a, b):
    ix = max(0, min(a[0] + a[2], b[0] + b[2]) - max(a[0], b[0]))
    iy = max(0, min(a[1] + a[3], b[1] + b[3]) - max(a[1], b[1]))
    i = ix * iy
    return i / (a[2] * a[3] + b[2] * b[3] - i + 1e-9)


def tap():
    bang = json.loads((ROOT / "experiments/ALN-EXP-044_20261107_BE_RONG_SOI_LUAT_GOP_VET_DAI/soi_px.json").read_text(encoding="utf-8"))["video"]
    e3, q4 = Q.tap_cam()
    kho = N._kho()
    de = nhan_andy_1411()
    X = []
    for r in csv.DictReader(open(E65 / "nhom_andy_v5_20261113.csv", encoding="utf-8-sig")):
        lop = V5.get(r["nhom_andy"])
        if r["id"] in de:
            lop = de[r["id"]]
        a = r["anh_goc"]
        vid = BR.khoa_video(a)
        if lop is None or a in e3 or a in q4 or vid in CAM:
            continue
        box = [float(v) for v in ast.literal_eval(r["box"])]
        if any(x["anh"] == a and iou(x["box"], box) > 0 for x in X):
            continue
        p = (ROOT / "data/raw/linevue" / a) if r["nguon"].startswith("EXP-045") else (kho / a)
        X.append({"id": r["id"], "anh": a, "path": str(p), "video": vid, "box": box, "lop": lop, "soi": (bang.get(vid) or {}).get("soi_px", 69.3),
                  "nguon_nhan": "andy_1411" if r["id"] in de else "v5"})
    return X


def dac_tinh(x):
    stem = Path(x["anh"]).stem
    px, _ = V.tim_px("Li_" + stem, stem)
    bx, by, bw, bh = x["box"]
    s = x["soi"]
    f = {"rong": min(bw, bh) / s, "dai": max(bw, bh) / s, "dt": bw * bh / s ** 2}
    if px:
        v = [u for u in px["vet"] if bx <= u["tam_xy"][0] <= bx + bw and by <= u["tam_xy"][1] <= by + bh and u["ti_le_tuong_phan"] >= V.TL]
        t = [u for u in v if u["loai"] == "toi"]
        sg = [u for u in v if u["loai"] == "sang"]
        f |= {"n_toi": len(t), "n_sang": len(sg), "tp_toi": max([u["ti_le_tuong_phan"] for u in t], default=0.0),
              "tp_sang": max([u["ti_le_tuong_phan"] for u in sg], default=0.0),
              "px_toi": sum(u["so_px"] for u in t) / s ** 2, "px_sang": sum(u["so_px"] for u in sg) / s ** 2}
    return f


def nhung(X):
    import torch
    from transformers import AutoModel
    dev = "cuda" if torch.cuda.is_available() else "cpu"
    m = AutoModel.from_pretrained(str(ROOT / "models/dinov2_small")).eval().to(dev)
    mu, sd = torch.tensor([0.485, 0.456, 0.406]).view(3, 1, 1), torch.tensor([0.229, 0.224, 0.225]).view(3, 1, 1)
    E = []
    for x in X:
        im = Image.open(x["path"]).convert("RGB")
        bx, by, bw, bh = x["box"]
        p = 0.5 * x["soi"]
        c = im.crop((int(max(0, bx - p)), int(max(0, by - p)), int(min(im.width, bx + bw + p)), int(min(im.height, by + bh + p))))
        w, h = c.size
        q = Image.new("RGB", (max(w, h), max(w, h)), (0, 0, 0))
        q.paste(c, ((max(w, h) - w) // 2, (max(w, h) - h) // 2))
        q = q.resize((224, 224))
        t = ((torch.tensor(np.asarray(q), dtype=torch.float32).permute(2, 0, 1) / 255 - mu) / sd).unsqueeze(0).to(dev)
        with torch.no_grad():
            o = m(pixel_values=t).last_hidden_state[0, 1:].mean(0)
        E.append(o.cpu().numpy())
    return np.stack(E)


def macro_f1(y, p):
    from sklearn.metrics import f1_score
    return float(f1_score(y, p, labels=list(LOP), average="macro", zero_division=0))


def main():
    from sklearn.linear_model import LogisticRegression
    from sklearn.metrics import confusion_matrix, precision_score, recall_score
    from sklearn.preprocessing import StandardScaler
    OUT.mkdir(parents=True, exist_ok=True)
    FIG.mkdir(exist_ok=True)
    X = tap()
    print("box:", Counter(x["lop"] for x in X), "· video", len({x["video"] for x in X}), "· nhãn Andy 14/11", sum(x["nguon_nhan"] == "andy_1411" for x in X), flush=True)
    E = nhung(X)
    F = [dac_tinh(x) for x in X]
    ten_f = ["rong", "dai", "dt", "n_toi", "n_sang", "tp_toi", "tp_sang", "px_toi", "px_sang"]
    Fm = np.array([[f.get(k, np.nan) for k in ten_f] for f in F], float)
    Fm = np.where(np.isfinite(Fm), Fm, np.nanmedian(Fm, axis=0))
    y = np.array([x["lop"] for x in X])
    vid = np.array([x["video"] for x in X])
    En = E / np.linalg.norm(E, axis=1, keepdims=True)
    pred = {k: np.empty(len(X), dtype=object) for k in ("C1_kNN", "C2_logistic", "C3_logistic_dac_tinh", "K0_hinh_hoc", "luon_scratch")}
    tin = {k: np.zeros(len(X)) for k in pred}
    for v in sorted(set(vid)):
        te, tr = vid == v, vid != v
        if len(set(y[tr])) < 3:
            continue
        s = En[te] @ En[tr].T
        for i, row in zip(np.nonzero(te)[0], s):
            nn = np.argsort(-row)[:5]
            c = Counter(y[tr][nn])
            pred["C1_kNN"][i], tin["C1_kNN"][i] = c.most_common(1)[0][0], c.most_common(1)[0][1] / 5
        for k, A in (("C2_logistic", E), ("C3_logistic_dac_tinh", np.hstack([E, Fm])), ("K0_hinh_hoc", Fm[:, :3])):
            sc = StandardScaler().fit(A[tr])
            lr = LogisticRegression(C=1.0, class_weight="balanced", max_iter=3000).fit(sc.transform(A[tr]), y[tr])
            pr = lr.predict_proba(sc.transform(A[te]))
            pred[k][te] = lr.classes_[pr.argmax(1)]
            tin[k][te] = pr.max(1)
        pred["luon_scratch"][te] = "scratch"
        tin["luon_scratch"][te] = 1.0
    ok = np.array([p is not None for p in pred["C1_kNN"]])
    rng = np.random.default_rng(SEED)
    vids = sorted(set(vid[ok]))
    ket = {"n": dict(Counter(y[ok])), "video": len(vids), "bo": {}}
    for k, p in pred.items():
        yy, pp = y[ok], p[ok].astype(str)
        bs = []
        for _ in range(1000):
            sel = np.concatenate([np.nonzero(vid[ok] == v)[0] for v in rng.choice(vids, size=len(vids))])
            bs.append(macro_f1(yy[sel], pp[sel]))
        # phủ ở ngưỡng tin cho P ≥ 0,90 (mô tả trên OOF)
        tt = tin[k][ok]
        phu = None
        for t in np.unique(tt)[::-1]:
            m = tt >= t
            if m.sum() >= 10 and (pp[m] == yy[m]).mean() >= 0.90:
                phu = {"nguong_tin": round(float(t), 3), "phu_%": round(float(m.mean() * 100), 1), "P": round(float((pp[m] == yy[m]).mean()), 3)}
        ket["bo"][k] = {"macro_f1": round(macro_f1(yy, pp), 3), "ktc95": [round(float(np.percentile(bs, 2.5)), 3), round(float(np.percentile(bs, 97.5)), 3)],
                        "recall": {c: round(float(recall_score(yy, pp, labels=[c], average="macro", zero_division=0)), 3) for c in LOP},
                        "precision": {c: round(float(precision_score(yy, pp, labels=[c], average="macro", zero_division=0)), 3) for c in LOP},
                        "nham": confusion_matrix(yy, pp, labels=list(LOP)).tolist(), "phu_P90": phu}
    tot = max((k for k in ket["bo"] if k.startswith("C")), key=lambda k: ket["bo"][k]["macro_f1"])
    b = ket["bo"][tot]
    ket["tot_nhat"] = tot
    ket["ket_luan"] = ("ĐẠT" if b["macro_f1"] >= 0.80 and min(b["recall"].values()) >= 0.70 and b["macro_f1"] - ket["bo"]["K0_hinh_hoc"]["macro_f1"] >= 0.10
                       else "ĐẠT CÓ CỜ" if b["macro_f1"] >= 0.70 else "KHÔNG ĐẠT")
    ket["theo_video"] = {v: {"n": int((vid[ok] == v).sum()), "dung_%": round(float((pred[tot][ok][vid[ok] == v] == y[ok][vid[ok] == v]).mean() * 100), 1)} for v in vids}
    (OUT / "ket_qua.json").write_text(json.dumps({"ket": ket, "box": [x | {"du_doan": str(pred[tot][i]), "tin": float(tin[tot][i])} for i, x in enumerate(X)]},
                                                 ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    print(json.dumps(ket, ensure_ascii=False, indent=1))
    ve(ket)


def ve(ket):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    ks = list(ket["bo"])
    f, ax = plt.subplots(1, 2, figsize=(13, 4.5))
    m = [ket["bo"][k]["macro_f1"] for k in ks]
    lo = [m[i] - ket["bo"][k]["ktc95"][0] for i, k in enumerate(ks)]
    hi = [ket["bo"][k]["ktc95"][1] - m[i] for i, k in enumerate(ks)]
    ax[0].bar(range(len(ks)), m, yerr=[lo, hi], color=["tab:blue" if k.startswith("C") else "tab:gray" for k in ks], capsize=4)
    ax[0].axhline(0.80, ls="--", c="g", label="ĐẠT 0,80")
    ax[0].axhline(0.70, ls=":", c="orange", label="có cờ 0,70")
    ax[0].set_xticks(range(len(ks))); ax[0].set_xticklabels(ks, rotation=15, fontsize=8)
    ax[0].set_ylabel("macro-F1 3 lớp (bỏ-1-video)"); ax[0].legend(fontsize=8)
    ax[0].set_title("macro-F1 · vạch = KTC 95 % theo video", fontsize=9)
    cm = np.array(ket["bo"][ket["tot_nhat"]]["nham"])
    ax[1].imshow(cm, cmap="Blues")
    for i in range(3):
        for j in range(3):
            ax[1].text(j, i, cm[i, j], ha="center", va="center")
    ax[1].set_xticks(range(3)); ax[1].set_xticklabels(LOP); ax[1].set_yticks(range(3)); ax[1].set_yticklabels(LOP)
    ax[1].set_xlabel("máy"); ax[1].set_ylabel("Andy")
    ax[1].set_title(f"ma trận nhầm — {ket['tot_nhat']} · {ket['ket_luan']}", fontsize=9)
    f.tight_layout()
    f.savefig(FIG / "f1_theo_bo.png", dpi=90)


if __name__ == "__main__":
    main()
