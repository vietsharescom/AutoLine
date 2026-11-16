"""ALN-EXP-137 v1.0 (QĐ 347) — bộ gọi lớp MÁY trên 236 vết Hydro 7 lớp, chia theo fold khoá EXP-017 (cụm khung không tách học / thử).
C1 logistic DINOv2 · C2 logistic 17 chỉ tiêu z (+ 3 cỡ box theo sợi) · C3 cả hai. So GPT M1 / M2 cùng vết (EXP-017 don_vi.jsonl).
Đầu vào dùng lại: số đo runs/ALN-EXP-095/do.json (vùng = lõi box, KHÔNG dùng mask seg — khách mới chỉ có box) · box từ data/raw/cableinspect_ad/cable_n.json.
0 USD, GPU RTX 2060.   python experiments/ALN-EXP-137_…/goi_lop_may.py → runs/ALN-EXP-137/ket_qua.json
"""
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = ROOT / "runs/ALN-EXP-137"
HY = ROOT / "data/raw/cableinspect_ad"
LOP = ["spaced strand", "deposit", "broken strand", "crushed", "long scratch", "welded strand", "bent strand"]
SEED = 20261115


def box_hydro():
    """(tên tệp, vet 'C{cap}:{anomaly_id}', lớp) → bbox xywh."""
    out = {}
    for cap in (1, 2, 3):
        d = json.loads((HY / f"cable_{cap}.json").read_text(encoding="utf-8"))
        cat = {c["id"]: c["name"] for c in d["categories"]}
        im = {i["id"]: Path(i["file_name"]).name for i in d["images"]}
        for a in d["annotations"]:
            at = a.get("attributes", {})
            at = at if isinstance(at, dict) else eval(at)  # noqa: S307 — định dạng tệp gốc Hydro (như EXP-095 _attr)
            out[(im[a["image_id"]], f"C{cap}:{at.get('anomaly_id')}", cat[a["category_id"]])] = [float(v) for v in a["bbox"]]
    return out


def chuan(rec):
    """z = (x − trung vị nền cùng video) ÷ MAD nền (như scripts/feature_card.py)."""
    nen = defaultdict(lambda: defaultdict(list))
    for r in rec:
        for w in r["nen"]:
            for m, x in w.items():
                if isinstance(x, (int, float)):
                    nen[r["video"]][m].append(x); nen["*"][m].append(x)
    C = {k: {m: (float(np.median(v)), max(float(np.median(np.abs(np.asarray(v) - np.median(v)))), 0.5 * float(np.std(v)), 1e-6), len(v))
             for m, v in dd.items()} for k, dd in nen.items()}

    def zf(video, m, x):
        c = C.get(video, {}).get(m)
        if not c or c[2] < 10:
            c = C["*"].get(m)
        return 0.0 if (c is None or x is None) else (x - c[0]) / c[1]
    return zf


def nhung(items):
    import torch
    from transformers import AutoModel
    dev = "cuda" if torch.cuda.is_available() else "cpu"
    m = AutoModel.from_pretrained(str(ROOT / "models/dinov2_small")).eval().to(dev)
    mu, sd = torch.tensor([0.485, 0.456, 0.406]).view(3, 1, 1), torch.tensor([0.229, 0.224, 0.225]).view(3, 1, 1)
    E = []
    for x in items:                              # cùng cách cắt EXP-118 nhung(): lề 0,5 sợi, vuông, 224
        im = Image.open(x["path"]).convert("RGB")
        bx, by, bw, bh = x["box"]; p = 0.5 * x["soi"]
        c = im.crop((int(max(0, bx - p)), int(max(0, by - p)), int(min(im.width, bx + bw + p)), int(min(im.height, by + bh + p))))
        w, h = c.size; q = Image.new("RGB", (max(w, h), max(w, h)), (0, 0, 0)); q.paste(c, ((max(w, h) - w) // 2, (max(w, h) - h) // 2))
        t = ((torch.tensor(np.asarray(q.resize((224, 224))), dtype=torch.float32).permute(2, 0, 1) / 255 - mu) / sd).unsqueeze(0).to(dev)
        with torch.no_grad():
            E.append(m(pixel_values=t).last_hidden_state[0, 1:].mean(0).cpu().numpy())
    return np.stack(E)


def wilson(k, n, z=1.96):
    if not n:
        return [0.0, 0.0]
    p = k / n; d = 1 + z * z / n; c = p + z * z / (2 * n); r = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return [round((c - r) / d, 3), round((c + r) / d, 3)]


def bang(y, p):
    out = {}
    for L in LOP:
        tp = sum(a == L and b == L for a, b in zip(y, p)); n = sum(a == L for a in y); pp = sum(b == L for b in p)
        r = tp / n if n else 0.0; pr = tp / pp if pp else 0.0
        out[L] = {"n": n, "dung": tp, "recall": round(r, 3), "precision": round(pr, 3), "f1": round(2 * pr * r / (pr + r), 3) if pr + r else 0.0,
                  "wilson": wilson(tp, n)}
    out["macro_f1"] = round(float(np.mean([out[L]["f1"] for L in LOP])), 3)
    out["macro_recall"] = round(float(np.mean([out[L]["recall"] for L in LOP])), 3)
    return out


def mcnemar(a_dung, b_dung):
    """p hai phía (nhị thức chính xác) trên cặp lệch; a_dung / b_dung = list bool cùng vết."""
    from scipy.stats import binomtest
    b = sum(x and not y for x, y in zip(a_dung, b_dung)); c = sum(y and not x for x, y in zip(a_dung, b_dung))
    return {"chi_a_dung": b, "chi_b_dung": c, "p": round(float(binomtest(b, b + c, 0.5).pvalue), 4) if b + c else 1.0}


def main():
    from sklearn.linear_model import LogisticRegression
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import StandardScaler
    ids, y, XE, XF, dv = tai()
    fold = np.array([dv[i]["fold"] for i in ids]); cum = [dv[i]["cum"] for i in ids]
    BO = {"C1_dinov2": XE, "C2_chi_tieu": XF, "C3_ca_hai": np.hstack([XE, XF])}
    du = {}
    _phan_con(ids, y, XE, XF, dv, BO, du, fold, cum, LogisticRegression, make_pipeline, StandardScaler)


def tai():
    """Dữ liệu §8 (dùng lại ở v1.2): ids vết · y · XE (DINOv2 trung bình theo vết) · XF (17 z + 3 cỡ box, trung vị) · dv (EXP-017)."""
    OUT.mkdir(parents=True, exist_ok=True)
    dv ={json.loads(l)["id"]: json.loads(l) for l in (ROOT / "runs/ALN-EXP-017/chinh/don_vi.jsonl").read_text(encoding="utf-8").splitlines()}
    rec = [r for r in json.loads((ROOT / "runs/ALN-EXP-095/do.json").read_text(encoding="utf-8"))["vet"] if r["bo"] == "Hydro"]
    BX = box_hydro()
    zf = chuan(rec)
    ZK = [k for k in rec[0]["vung"] if k in rec[0]["nen"][0]]               # 17 chỉ tiêu có nền
    BK = ["rong_box", "dai_box", "dai_rong_box"]                            # cỡ box theo sợi (tuyệt đối)
    theo_vet = defaultdict(list); thieu_box = 0
    for r in rec:
        b = BX.get((Path(r["anh"]).name, r["vet"], r["lop"]))
        if b is None:
            thieu_box += 1; continue
        f = [zf(r["video"], k, r["vung"].get(k)) for k in ZK] + [float(r["vung"].get(k) or 0) for k in BK]
        theo_vet[f"{r['vet']}|{r['lop']}"].append({"path": r["anh"], "box": b, "soi": r["soi"], "f": f})
    ids = sorted(set(theo_vet) & set(dv))
    print(f"vết: {len(ids)} / {len(dv)} · bản ghi thiếu box {thieu_box} · chỉ tiêu z {len(ZK)} + cỡ box {len(BK)}", flush=True)
    items = [x for i in ids for x in theo_vet[i]]
    f_emb = OUT / "nhung.npy"
    if f_emb.exists() and np.load(f_emb).shape[0] == len(items):
        E = np.load(f_emb)
    else:
        E = nhung(items); np.save(f_emb, E)
    k = 0; XE, XF = [], []
    for i in ids:
        n = len(theo_vet[i]); XE.append(E[k:k + n].mean(0)); XF.append(np.median([x["f"] for x in theo_vet[i]], axis=0)); k += n
    XE, XF = np.array(XE), np.array(XF)
    y = [dv[i]["lop"] for i in ids]
    return ids, y, XE, XF, dv


def _phan_con(ids, y, XE, XF, dv, BO, du, fold, cum, LogisticRegression, make_pipeline, StandardScaler):
    for ten, X in BO.items():
        p = np.empty(len(ids), dtype=object); pr = np.zeros(len(ids))
        for f in sorted(set(fold)):
            hoc, thu = fold != f, fold == f
            mdl = make_pipeline(StandardScaler(), LogisticRegression(class_weight="balanced", C=1.0, max_iter=5000, random_state=SEED))
            mdl.fit(X[hoc], np.array(y)[hoc])
            p[thu] = mdl.predict(X[thu]); pr[thu] = mdl.predict_proba(X[thu]).max(1)
        du[ten] = list(p); du[ten + "_tin"] = list(pr)
    du["GPT_M1"] = [dv[i]["m1"] or "uncertain" for i in ids]; du["GPT_M2"] = [dv[i]["m2"] or "uncertain" for i in ids]   # M2 không gọi tên = sai (EXP-017 §2.3)
    du["doan_spaced"] = ["spaced strand"] * len(ids)
    kq = {"n_vet": len(ids), "lop": dict(Counter(y)), "chi_tieu_z": "17 z (vung ∩ nen, do.json)", "co_box": ["rong_box", "dai_box", "dai_rong_box"], "bo": {}, "ktc_cum": {}, "may_vs_gpt_m1": {}}
    for ten in ("C1_dinov2", "C2_chi_tieu", "C3_ca_hai", "GPT_M1", "GPT_M2", "doan_spaced"):
        kq["bo"][ten] = bang(y, du[ten])
        kq["bo"][ten]["da_xem"] = {s: bang([a for a, i in zip(y, ids) if dv[i]["da_xem"] == s], [b for b, i in zip(du[ten], ids) if dv[i]["da_xem"] == s])["macro_f1"]
                                   for s in (True, False)}
        kq["bo"][ten]["ma_tran"] = {f"{a}→{b}": n for (a, b), n in sorted(Counter(zip(y, du[ten])).items())}
    # KTC 95 % bootstrap theo cụm
    C = defaultdict(list)
    for j, c in enumerate(cum):
        C[c].append(j)
    K = list(C); rng = np.random.default_rng(SEED)
    bs = defaultdict(list)
    for _ in range(2000):
        js = [j for c in rng.choice(K, len(K)) for j in C[c]]
        yy = [y[j] for j in js]
        for ten in ("C1_dinov2", "C2_chi_tieu", "C3_ca_hai", "GPT_M1"):
            bs[ten].append(bang(yy, [du[ten][j] for j in js])["macro_f1"])
        bs["C3-M1"].append(bs["C3_ca_hai"][-1] - bs["GPT_M1"][-1])
    kq["ktc_cum"] = {t: [round(float(np.percentile(v, 2.5)), 3), round(float(np.percentile(v, 97.5)), 3)] for t, v in bs.items()}
    kq["so_cum"] = len(K)
    # máy (C3) ↔ GPT M1 theo lớp, ghép cặp cùng vết
    for L in LOP:
        js = [j for j in range(len(ids)) if y[j] == L]
        a = [du["C3_ca_hai"][j] == L for j in js]; b = [du["GPT_M1"][j] == L for j in js]
        kq["may_vs_gpt_m1"][L] = {"n": len(js), "may": sum(a), "gpt_m1": sum(b), "chenh_recall": round((sum(a) - sum(b)) / len(js), 3), "mcnemar": mcnemar(a, b)}
    # tiêu chí ghi trước (README §4)
    c3 = kq["bo"]["C3_ca_hai"]
    goi_y_manh = [L for L in LOP if c3[L]["n"] >= 15 and c3[L]["recall"] >= 0.80 and c3[L]["wilson"][0] >= 0.65]
    hon_gpt = [L for L, v in kq["may_vs_gpt_m1"].items() if v["chenh_recall"] >= 0.10 and v["mcnemar"]["p"] < 0.05]
    kq["tieu_chi"] = {"lop_goi_y_manh_C3": goi_y_manh, "lop_may_hon_gpt_m1": hon_gpt, "macro_f1_C3": c3["macro_f1"],
                      "DAT": c3["macro_f1"] >= 0.70 or bool(set(hon_gpt) & {"bent strand", "crushed"})}
    (OUT / "ket_qua.json").write_text(json.dumps(kq, ensure_ascii=False, indent=1), encoding="utf-8")
    (OUT / "du_doan.json").write_text(json.dumps({"ids": ids, "y": y, **{k: v for k, v in du.items()}}, ensure_ascii=False, default=float), encoding="utf-8")
    for ten in ("C1_dinov2", "C2_chi_tieu", "C3_ca_hai", "GPT_M1", "GPT_M2"):
        b = kq["bo"][ten]
        print(f"{ten:12s} macro-F1 {b['macro_f1']:.3f} · recall " + " · ".join(f"{L.split()[0]} {b[L]['recall']:.2f}" for L in LOP), flush=True)
    print("KTC cụm:", kq["ktc_cum"]); print("máy vs M1:", {L: (v["may"], v["gpt_m1"], v["n"], v["mcnemar"]["p"]) for L, v in kq["may_vs_gpt_m1"].items()})
    print("tiêu chí:", kq["tieu_chi"])


if __name__ == "__main__":
    main()
