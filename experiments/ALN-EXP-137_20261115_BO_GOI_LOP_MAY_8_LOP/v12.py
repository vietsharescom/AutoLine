"""ALN-EXP-137 v1.2 (QĐ 348) — §10 bỏ-1-cáp · §11 hình dạng khe (C4 / C5) · §12 luật ô 17 `o17_v1`. 0 USD, không gọi GPT.
Đầu vào (đã lưu): goi_lop_may.tai() (DINOv2 + 17 z + cỡ box, 236 vết) · G1–G8: runs/ALN-EXP-070/ket_qua.json (156 vết) + runs/ALN-EXP-137/khe_bu.json (đo bù)
· GPT M1 / cáp / fold / cụm: runs/ALN-EXP-017/chinh/don_vi.jsonl · LineVue: runs/ALN-EXP-118/ket_qua.json (máy) + RPT-030 csv (GPT cũ, quy đổi DT04).
Mọi tham số = §3 (logistic cân lớp, C = 1, chuẩn hoá + điền thiếu trung vị TRONG phần học). Luật ô 17 khoá ở README §12.2 trước khi chạy.
    python experiments/ALN-EXP-137_…/v12.py → runs/ALN-EXP-137/v12.json + du_doan_v12.json
"""
import csv
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(ROOT / "src"))
import goi_lop_may as G  # noqa: E402

OUT = ROOT / "runs/ALN-EXP-137"
LOP = G.LOP
GS = ["G1", "G1_p90", "G2", "G3", "G4", "G5", "G6", "G7", "G7b", "G8"]
NHOM_MAY = {"spaced strand", "broken strand", "welded strand", "crushed", "deposit"}   # §12.2 o17_v1
R_SUA = (1, 2, 3); C_XN = 0.2                                                            # §12.5


def mo_hinh():
    from sklearn.impute import SimpleImputer
    from sklearn.linear_model import LogisticRegression
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import StandardScaler
    return make_pipeline(SimpleImputer(strategy="median"), StandardScaler(),
                         LogisticRegression(class_weight="balanced", C=1.0, max_iter=5000, random_state=G.SEED))


def chay_chia(X, y, nhom):
    y = np.array(y); p = np.empty(len(y), dtype=object)
    for g in sorted(set(nhom)):
        hoc, thu = nhom != g, nhom == g
        m = mo_hinh().fit(X[hoc], y[hoc]); p[thu] = m.predict(X[thu])
    return list(p)


def hai_tang(XC3, XG, y, nhom):
    """C5: C3 trước; vết C3 gọi SPACED / BENT / BROKEN → tầng 2 chỉ G1–G8 học trên 3 lớp đó (trong phần học)."""
    y = np.array(y); p = np.array(chay_chia(XC3, y, nhom), dtype=object); T = {"spaced strand", "bent strand", "broken strand"}
    for g in sorted(set(nhom)):
        hoc, thu = nhom != g, nhom == g
        h3 = hoc & np.isin(y, list(T))
        m2 = mo_hinh().fit(XG[h3], y[h3])
        j = np.where(thu & np.isin(p, list(T)))[0]
        if len(j):
            p[j] = m2.predict(XG[j])
    return list(p)


def ktc(y, p, cum, n=2000):
    C = defaultdict(list)
    for j, c in enumerate(cum):
        C[c].append(j)
    K = list(C); rng = np.random.default_rng(G.SEED); v = []
    for _ in range(n):
        js = [j for c in rng.choice(K, len(K)) for j in C[c]]
        v.append(G.bang([y[j] for j in js], [p[j] for j in js])["macro_f1"])
    return [round(float(np.percentile(v, 2.5)), 3), round(float(np.percentile(v, 97.5)), 3)]


def ktc_chenh(y, a, b, cum, n=2000):
    C = defaultdict(list)
    for j, c in enumerate(cum):
        C[c].append(j)
    K = list(C); rng = np.random.default_rng(G.SEED); v = []
    for _ in range(n):
        js = [j for c in rng.choice(K, len(K)) for j in C[c]]
        yy = [y[j] for j in js]
        v.append(G.bang(yy, [a[j] for j in js])["macro_f1"] - G.bang(yy, [b[j] for j in js])["macro_f1"])
    return [round(float(np.percentile(v, 2.5)), 3), round(float(np.percentile(v, 97.5)), 3)]


def luat(ten, m, g, nhom_may=NHOM_MAY, lop_gpt="long scratch"):
    if ten == "khong_dien":
        return None
    if ten == "chi_GPT":
        return g if g not in (None, "uncertain", "UNCERTAIN") else None
    if ten == "chi_may":
        return m
    if ten == "chi_khi_may_bang_GPT":
        return m if m == g else None
    if ten == "o17_v1":
        if m in nhom_may:
            return m
        if g == lop_gpt:
            return g
        return None
    raise ValueError(ten)


def cham_luat(y, M, Gp, nhom_may, lop_gpt):
    out = {}
    for t in ("khong_dien", "chi_GPT", "chi_may", "chi_khi_may_bang_GPT", "o17_v1"):
        p = [luat(t, m, g, nhom_may, lop_gpt) for m, g in zip(M, Gp)]
        n = len(y); dung = sum(1 for a, b in zip(y, p) if b == a); trong = sum(b is None for b in p); sai = n - dung - trong
        cong = {f"r{r}": round(sai * r + trong * 1 + dung * C_XN, 1) for r in R_SUA}
        out[t] = {"n": n, "dung": dung, "sai": sai, "trong": trong, "pct_dung": round(dung / n, 3), "pct_sai": round(sai / n, 3),
                  "pct_trong": round(trong / n, 3), "cong_uoc_tinh": cong,
                  "theo_lop": {L: {"n": sum(a == L for a in y), "dung": sum(a == L and b == L for a, b in zip(y, p)),
                                   "sai": sum(a == L and b is not None and b != L for a, b in zip(y, p)),
                                   "trong": sum(a == L and b is None for a, b in zip(y, p))} for L in sorted(set(y))}}
    return out


def main():
    ids, y, XE, XF, dv = G.tai()
    gk = json.loads((ROOT / "runs/ALN-EXP-070/ket_qua.json").read_text(encoding="utf-8"))["vet"]
    gk |= json.loads((OUT / "khe_bu.json").read_text(encoding="utf-8"))["vet"]
    XG = np.array([[(gk.get(i, {}).get("f") or {}).get(g, np.nan) for g in GS] for i in ids], dtype=float)
    thieu_G = int(np.isnan(XG).all(1).sum())
    cap = np.array([dv[i]["cap"] for i in ids]); fold = np.array([dv[i]["fold"] for i in ids]); cum = [dv[i]["cum"] for i in ids]
    XC3 = np.hstack([XE, XF]); XC4 = np.hstack([XC3, XG])
    gpt = [dv[i]["m1"] or "uncertain" for i in ids]
    kq = {"n_vet": len(ids), "vet_khong_co_G": thieu_G, "lop_theo_cap": {int(c): dict(Counter(a for a, b in zip(y, cap) if b == c)) for c in sorted(set(cap))},
          "chia": {}}
    du = {"ids": ids, "y": y, "GPT_M1": gpt, "cap": cap.tolist()}
    for ten_chia, nhom in (("cum", fold), ("bo1cap", cap)):
        pred = {"C1_dinov2": chay_chia(XE, y, nhom), "C2_chi_tieu": chay_chia(XF, y, nhom), "C3_ca_hai": chay_chia(XC3, y, nhom),
                "C4_C3_khe": chay_chia(XC4, y, nhom), "C5_hai_tang": hai_tang(XC3, np.nan_to_num(XG, nan=np.nanmedian(XG, 0)) if False else XG, y, nhom),
                "GPT_M1": gpt}
        R = {}
        for t, p in pred.items():
            b = G.bang(y, p); b["ktc_cum"] = ktc(y, p, cum)
            b["ma_tran"] = {f"{a}→{c}": n for (a, c), n in sorted(Counter(zip(y, p)).items())}
            if ten_chia == "bo1cap":
                b["theo_cap"] = {int(c): G.bang([a for a, k in zip(y, cap) if k == c], [q for q, k in zip(p, cap) if k == c])["macro_f1"] for c in sorted(set(cap))}
            R[t] = b
            du[f"{ten_chia}:{t}"] = p
        R["C3-GPT_M1_ktc"] = ktc_chenh(y, pred["C3_ca_hai"], gpt, cum)
        R["C4-C3_ktc"] = ktc_chenh(y, pred["C4_C3_khe"], pred["C3_ca_hai"], cum)
        kq["chia"][ten_chia] = R
    # §10 tiêu chí (C3 bỏ-1-cáp)
    c3 = kq["chia"]["bo1cap"]["C3_ca_hai"]; lo = kq["chia"]["bo1cap"]["C3-GPT_M1_ktc"][0]
    hon_lop = sum(c3[L]["recall"] > kq["chia"]["bo1cap"]["GPT_M1"][L]["recall"] for L in LOP)
    kq["tieu_chi_10"] = {"C3_bo1cap": c3["macro_f1"], "C3_cum": kq["chia"]["cum"]["C3_ca_hai"]["macro_f1"], "ktc_C3-M1": kq["chia"]["bo1cap"]["C3-GPT_M1_ktc"],
                         "so_lop_may_hon_GPT": hon_lop,
                         "ket_luan": "CHUYỂN ĐƯỢC" if c3["macro_f1"] >= 0.65 and lo > 0 else
                                     ("CHUYỂN MỘT PHẦN" if c3["macro_f1"] >= 0.55 or hon_lop >= 3 else "KHÔNG CHUYỂN")}
    # §11 tiêu chí (cách chia cụm; bỏ-1-cáp báo kèm)
    t11 = {}
    for ten_chia in ("cum", "bo1cap"):
        R = kq["chia"][ten_chia]; base = R["C3_ca_hai"]
        for t in ("C4_C3_khe", "C5_hai_tang"):
            b = R[t]; db = b["bent strand"]["recall"] - base["bent strand"]["recall"]; ds = base["spaced strand"]["recall"] - b["spaced strand"]["recall"]
            kl = ("CẢI THIỆN BENT" if b["bent strand"]["recall"] >= 0.60 and ds <= 0.05 and b["macro_f1"] >= base["macro_f1"] else
                  "MỘT PHẦN" if db >= 0.15 or 0.05 < ds <= 0.10 else "KHÔNG")
            t11[f"{ten_chia}:{t}"] = {"bent": b["bent strand"]["recall"], "bent_C3": base["bent strand"]["recall"], "spaced_giam": round(ds, 3),
                                      "macro": b["macro_f1"], "macro_C3": base["macro_f1"], "ket_luan": kl}
    kq["tieu_chi_11"] = t11
    bent_dat = t11["cum:C4_C3_khe"]["ket_luan"] == "CẢI THIỆN BENT" or t11["cum:C5_hai_tang"]["ket_luan"] == "CẢI THIỆN BENT"
    # §12 luật ô 17 — Hydro dùng dự đoán BỎ-1-CÁP; máy = C4 nếu §11 đạt, không thì C3
    may_hy = du["bo1cap:C4_C3_khe"] if bent_dat else du["bo1cap:C3_ca_hai"]
    nm = NHOM_MAY | ({"bent strand"} if bent_dat else set())
    o17 = {"may_hydro": "C4 bỏ-1-cáp" if bent_dat else "C3 bỏ-1-cáp", "phien_ban": "o17_v2" if bent_dat else "o17_v1",
           "hydro": cham_luat(y, may_hy, gpt, nm, "long scratch")}
    # LineVue: máy EXP-118 (bỏ-1-video) · GPT cũ RPT-030 → DT04
    from autoline.ten_lop import quy_doi
    V5 = {"long scratch": "LONG_SCRATCH", "scratch": "LONG_SCRATCH", "deposit": "DEPOSIT", "abrasion": "ABRASION"}
    M118 = {"scratch": "LONG_SCRATCH", "deposit": "DEPOSIT", "abrasion": "ABRASION"}
    gc = {x["ID"]: quy_doi(x["ten_gpt_goc"]) for x in csv.DictReader(open(ROOT / "docs/records/reports/ALN-RPT-030_20261106_BANG_QUAN_SAT_TEN_GPT/danh_dau_andy_v3_20261107.csv", encoding="utf-8-sig"))}
    mb = {b["id"]: (M118.get(b["du_doan"], b["du_doan"]), V5.get(b["lop"], b["lop"])) for b in json.loads((ROOT / "runs/ALN-EXP-118/ket_qua.json").read_text(encoding="utf-8"))["box"]}
    lv = sorted(set(gc) & set(mb))
    o17["linevue"] = cham_luat([mb[i][1] for i in lv], [mb[i][0] for i in lv], [gc[i] for i in lv], {"DEPOSIT"}, "LONG_SCRATCH")
    o17["linevue_n"] = len(lv)
    # §12.6 tiêu chí: ở cả 2 nguồn, o17 công ước tính (r = 2) ≤ luật tốt nhất khác VÀ % sai ≤ 15 %
    def dat(src):
        L = o17[src]; c = {t: v["cong_uoc_tinh"]["r2"] for t, v in L.items()}
        return c["o17_v1"] <= min(v for t, v in c.items() if t != "o17_v1") and L["o17_v1"]["pct_sai"] <= 0.15
    o17["tieu_chi_12"] = {"hydro": dat("hydro"), "linevue": dat("linevue"), "DUOC_CHON": dat("hydro") and dat("linevue")}
    kq["o17"] = o17
    (OUT / "v12.json").write_text(json.dumps(kq, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    (OUT / "du_doan_v12.json").write_text(json.dumps(du, ensure_ascii=False, default=str), encoding="utf-8")
    for ten_chia in ("cum", "bo1cap"):
        print(f"== {ten_chia}")
        for t, b in kq["chia"][ten_chia].items():
            if isinstance(b, dict) and "macro_f1" in b:
                print(f"  {t:12s} {b['macro_f1']:.3f} {b['ktc_cum']} · " + " ".join(f"{L.split()[0][:5]} {b[L]['recall']:.2f}" for L in LOP)
                      + (f" · cáp {b.get('theo_cap')}" if b.get("theo_cap") else ""))
        print("  C3−M1", kq["chia"][ten_chia]["C3-GPT_M1_ktc"], "· C4−C3", kq["chia"][ten_chia]["C4-C3_ktc"])
    print("§10:", kq["tieu_chi_10"]); print("§11:", json.dumps(t11, ensure_ascii=False)); print("vết thiếu G:", thieu_G)
    for src in ("hydro", "linevue"):
        print(f"§12 {src}:", {t: (v["dung"], v["sai"], v["trong"], v["cong_uoc_tinh"]) for t, v in o17[src].items()})
    print("§12 tiêu chí:", o17["tieu_chi_12"], o17["phien_ban"])


if __name__ == "__main__":
    main()
