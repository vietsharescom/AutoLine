"""ALN-EXP-097 (README §3, QĐ 263) — chữ ký 7 lớp Hydro theo cáp → "vùng giống lớp nào nhất".
Đầu vào: runs/ALN-278/<lop>_hydro_day_du.json (đo đủ mọi khung, vùng = mask chuyên gia 'seg', nền = cửa sổ cáp lành cùng video)
         + runs/ALN-EXP-097/hinh_mask.json (góc trục · thuôn · độ đặc · cạnh box).
Chỉ tiêu: bề mặt = z so nền CÙNG VIDEO (trung vị / MAD nền) · hình = log / thô (chuẩn hoá bằng độ phân tán của chữ ký).
Chữ ký lớp × cáp = trung vị + độ phân tán (1,4826·MAD, sàn 0,25 · 0,5·sd) từng chỉ tiêu trên tập dựng.
Khoảng cách = căn trung bình bình phương lệch chuẩn hoá trên chỉ tiêu có mặt (nền: chỉ chỉ tiêu bề mặt).
Quyết: d1 / d2 ≤ BIEN → tự nhận lớp gần nhất; > BIEN → báo người (gợi 2 lớp đầu). BIEN cố định 0,80 (đặt trước khi chạy), độ nhạy 0,70 / 0,90 ghi kèm.
Kiểm (a) trong cáp: chia VẾT 3 phần (vết kiểm không dựng chữ ký) · (b) bỏ-1-cáp: chữ ký của cáp gần nhất theo B1 (đặc tính nền video).
→ experiments/ALN-EXP-097_…/ket_qua.json
    python experiments/ALN-EXP-097_20261112_CHU_KY_7_LOP_THEO_CAP/chu_ky.py
"""
import json, sys
from collections import defaultdict
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[1]
RUN = ROOT / "runs"
LOP7 = ["long scratch", "deposit", "crushed", "welded strand", "spaced strand", "bent strand", "broken strand"]
NEN = "nền"
FS = ["L_tb", "L_p10", "L_p90", "ti_toi", "ti_sang", "b", "C", "nham", "canh", "coh", "lech_huong", "vien"]
FH = ["goc", "thuon", "lom", "dai_soi", "dien_tich"]
F = FS + FH
CAP = ("C1", "C2", "C3")
BIEN = 0.80


def nap():
    H = []
    for l in LOP7:
        H += json.loads((RUN / f"ALN-278/{l.replace(' ', '_')}_hydro_day_du.json").read_text(encoding="utf-8"))
    hm = {(g["anh"], g["vet"], g["lop"]): g for g in json.loads((RUN / "ALN-EXP-097/hinh_mask.json").read_text(encoding="utf-8"))}
    nv = defaultdict(lambda: defaultdict(list))
    for r in H:
        for w in r.get("nen", []):
            for m in FS:
                if w.get(m) is not None:
                    nv[r["video"]][m].append(w[m])
    C = {v: {m: (np.median(x), max(np.median(np.abs(np.asarray(x) - np.median(x))), 0.5 * np.std(x), 1e-6)) for m, x in d.items() if len(x) >= 10} for v, d in nv.items()}
    V, N, khong_khop = [], [], 0
    seen_nen = set()
    for r in H:
        c = C.get(r["video"])
        if not c:
            continue
        s = r.get("seg")
        vet = r["vet"].replace(":", "_"); anh = Path(r["anh"]).name
        if s:
            x = {m: (s[m] - c[m][0]) / c[m][1] if (s.get(m) is not None and m in c) else np.nan for m in FS}
            g = hm.get((anh, vet, r["lop"]))
            if g is None:
                khong_khop += 1
            dr = g["dai_rong"] if g else None
            x["goc"] = g["lech"] if (g and g["lech"] is not None and dr and dr >= 2) else np.nan
            x["thuon"] = np.log(dr) if dr else np.nan
            x["lom"] = 1 - g["dac"] if (g and g["dac"] is not None) else np.nan
            x["dai_soi"] = np.log(max(g["box_w"], g["box_h"]) / r["soi"]) if (g and r.get("soi")) else np.nan
            x["dien_tich"] = np.log(s["dien_tich"]) if s.get("dien_tich") else np.nan
            V.append({"lop": r["lop"], "vet": vet, "cap": vet[:2], "video": r["video"], "anh": anh, "x": np.array([x[m] for m in F], float)})
        # nền: mỗi ảnh lấy 1 lần (một ảnh có thể chứa nhiều vết cùng cửa sổ nền)
        if anh in seen_nen:
            continue
        seen_nen.add(anh)
        for w in r.get("nen", []):
            x = [(w[m] - c[m][0]) / c[m][1] if (w.get(m) is not None and m in c) else np.nan for m in FS] + [np.nan] * len(FH)
            N.append({"lop": NEN, "vet": f"{r['video']}_nen", "cap": r["video"][:2], "video": r["video"], "anh": anh, "x": np.array(x, float)})
    return V, N, khong_khop


def chu_ky(items):
    X = np.array([i["x"] for i in items])
    med = np.nanmedian(X, 0)
    mad = 1.4826 * np.nanmedian(np.abs(X - med), 0)
    sd = np.nanstd(X, 0)
    return med, np.maximum(np.nan_to_num(np.maximum(mad, 0.5 * sd), nan=1.0), 0.25)


def khoang_cach(x, sig):
    med, sp = sig
    d = (x - med) / sp
    ok = ~np.isnan(d)
    return float(np.sqrt(np.mean(d[ok] ** 2))) if ok.any() else np.inf


def du_doan(items, SIG, bien):
    out = []
    for it in items:
        ds = sorted(((khoang_cach(it["x"], s), l) for l, s in SIG.items()), key=lambda t: t[0])
        (d1, l1), (d2, l2) = ds[0], ds[1]
        out.append({"that": it["lop"], "vet": it["vet"], "l1": l1, "l2": l2, "bao": d1 / max(d2, 1e-9) > bien})
    return out


def dung_sig(tr_v, tr_n):
    SIG = {}
    for l in LOP7:
        L = [v for v in tr_v if v["lop"] == l]
        if len(L) >= 3:
            SIG[l] = chu_ky(L)
    if tr_n:
        SIG[NEN] = chu_ky(tr_n)
    return SIG


def chi_so(kq):
    """P / R theo box cho 7 lớp + nền; R_bao = tự nhận đúng hoặc báo người có lớp thật trong 2 gợi ý."""
    m = {}
    for l in LOP7 + [NEN]:
        tn = [k for k in kq if not k["bao"] and k["l1"] == l]
        th = [k for k in kq if k["that"] == l]
        m[l] = {"n": len(th), "n_tu_nhan": len(tn),
                "P": float(np.mean([k["that"] == l for k in tn])) if tn else float("nan"),
                "R": float(np.mean([(not k["bao"]) and k["l1"] == l for k in th])) if th else float("nan"),
                "R_bao": float(np.mean([((not k["bao"]) and k["l1"] == l) or (k["bao"] and l in (k["l1"], k["l2"])) for k in th])) if th else float("nan")}
    vet = [k for k in kq if k["that"] != NEN]
    m["_bao_nguoi"] = float(np.mean([k["bao"] for k in vet])) if vet else float("nan")
    m["_vet_thanh_nen"] = float(np.mean([(not k["bao"]) and k["l1"] == NEN for k in vet])) if vet else float("nan")
    nen = [k for k in kq if k["that"] == NEN]
    m["_nen_thanh_loi"] = float(np.mean([(not k["bao"]) and k["l1"] != NEN for k in nen])) if nen else float("nan")
    return m


def ma_tran(kq):
    lab = LOP7 + [NEN]
    M = np.zeros((len(lab), len(lab) + 1), int)  # cột cuối = báo người
    for k in kq:
        i = lab.index(k["that"])
        M[i, -1 if k["bao"] else lab.index(k["l1"])] += 1
    return M.tolist()


def trung_binh(ds):
    out = {}
    for l in LOP7 + [NEN]:
        out[l] = {k: float(np.nanmean([d[l][k] for d in ds])) if any(not np.isnan(d[l][k]) for d in ds) else float("nan") for k in ("P", "R", "R_bao")}
        out[l]["n"] = int(sum(d[l]["n"] for d in ds))
    for k in ("_bao_nguoi", "_vet_thanh_nen", "_nen_thanh_loi"):
        out[k] = float(np.nanmean([d[k] for d in ds]))
    return out


def ket_luan(tb):
    s = tb["long scratch"]
    Ps = [tb[l]["P"] for l in LOP7]
    if s["P"] >= 0.90 and s["R_bao"] >= 0.85 and all(p >= 0.75 for p in Ps if not np.isnan(p)) and not any(np.isnan(p) for p in Ps):
        return "ĐẠT"
    if 0.80 <= s["P"] < 0.90 or sum(p >= 0.75 for p in Ps if not np.isnan(p)) >= 4 or s["P"] >= 0.90:
        return "MỘT PHẦN"
    return "KHÔNG ĐẠT"


def nhan_dang_cap_video():
    cap = [c for c in json.loads((ROOT / "experiments/ALN-EXP-095_20261112_BAN_DO_DAC_TRUNG_DEPOSIT_HYDRO/thong_ke.json").read_text(encoding="utf-8"))["dac_tinh_cap"] if c["bo"] == "Hydro"]
    X = np.array([[c["L_med"], c["C_med"], c["nham_med"], c["coh_toan"], c["soi_px"]] for c in cap])
    Z = (X - X.mean(0)) / (X.std(0) + 1e-9)
    vid = [c["video"] for c in cap]
    return vid, Z


def cap_gan_nhat_khac(cap_bo, vid, Z):
    """Mỗi video của cáp bị bỏ → cáp của video gần nhất trong 2 cáp còn lại; lấy đa số."""
    phieu = []
    for i, v in enumerate(vid):
        if v[:2] != cap_bo:
            continue
        d = [(np.linalg.norm(Z[i] - Z[j]), vid[j][:2]) for j in range(len(vid)) if vid[j][:2] != cap_bo]
        phieu.append(min(d)[1])
    return max(set(phieu), key=phieu.count) if phieu else None


def main():
    V, N, kk = nap()
    rng = np.random.default_rng(20261112)
    print(f"{len(V)} mask vết · {len(N)} cửa sổ nền · {kk} mask không ghép được hình dạng", flush=True)
    dem = {c: {l: (sum(v["cap"] == c and v["lop"] == l for v in V), len({v['vet'] for v in V if v["cap"] == c and v["lop"] == l})) for l in LOP7} for c in CAP}
    KQ = {"bien": BIEN, "chi_tieu": F, "so_luong": {c: {l: {"box": a, "vet": b} for l, (a, b) in d.items()} for c, d in dem.items()},
          "n_nen": {c: sum(n["cap"] == c for n in N) for c in CAP}, "khong_khop_hinh": kk}
    # (a) theo vết trong cáp
    tat_ca = {b: [] for b in (0.70, 0.80, 0.90)}; theo_cap = {b: {} for b in tat_ca}; mt = defaultdict(lambda: np.zeros((8, 9), int))
    for c in CAP:
        Vc = [v for v in V if v["cap"] == c]; Nc = [n for n in N if n["cap"] == c]
        vets = sorted({v["vet"] for v in Vc}); rng.shuffle(vets); phan = [set(vets[i::3]) for i in range(3)]
        # nền chia theo VIDEO-ảnh để nền kiểm không trùng ảnh nền dựng
        anhs = sorted({n["anh"] for n in Nc}); rng.shuffle(anhs); nphan = [set(anhs[i::3]) for i in range(3)]
        kq = {b: [] for b in tat_ca}
        for i in range(3):
            tr_v = [v for v in Vc if v["vet"] not in phan[i]]; te_v = [v for v in Vc if v["vet"] in phan[i]]
            tr_n = [n for n in Nc if n["anh"] not in nphan[i]]; te_n = [n for n in Nc if n["anh"] in nphan[i]]
            if len(te_n) > 4 * max(len(te_v), 1):
                te_n = [te_n[j] for j in rng.permutation(len(te_n))[:4 * max(len(te_v), 1)]]
            SIG = dung_sig(tr_v, tr_n)
            for b in kq:
                kq[b] += du_doan(te_v + te_n, SIG, b)
        for b in kq:
            theo_cap[b][c] = chi_so(kq[b]); tat_ca[b] += kq[b]
        mt[c] = ma_tran(kq[BIEN])
    KQ["a_trong_cap"] = {str(b): {"theo_cap": theo_cap[b], "trung_binh_3_cap": trung_binh([theo_cap[b][c] for c in CAP]), "gop_box": chi_so(tat_ca[b])} for b in theo_cap}
    KQ["a_ma_tran"] = {c: mt[c] for c in CAP}
    KQ["a_ma_tran_gop"] = ma_tran(tat_ca[BIEN])
    KQ["ket_luan"] = ket_luan(KQ["a_trong_cap"][str(BIEN)]["trung_binh_3_cap"])
    # theo VẾT (đa số box tự nhận) — ghi kèm
    tv = defaultdict(list)
    for k in tat_ca[BIEN]:
        if k["that"] != NEN:
            tv[(k["vet"], k["that"])].append(k)
    vet_kq = []
    for (vet, that), ks in tv.items():
        tn = [k["l1"] for k in ks if not k["bao"]]
        du = max(set(tn), key=tn.count) if tn else None
        vet_kq.append({"vet": vet, "that": that, "du": du, "bao_het": not tn})
    KQ["a_theo_vet"] = {l: {"n_vet": sum(v["that"] == l for v in vet_kq), "dung": sum(v["that"] == l and v["du"] == l for v in vet_kq),
                            "bao_het": sum(v["that"] == l and v["bao_het"] for v in vet_kq)} for l in LOP7}
    # (b) bỏ-1-cáp
    vid, Z = nhan_dang_cap_video(); KQ["b_bo_1_cap"] = {}
    bo = []
    for c in CAP:
        cg = cap_gan_nhat_khac(c, vid, Z)
        SIG = dung_sig([v for v in V if v["cap"] == cg], [n for n in N if n["cap"] == cg])
        te_v = [v for v in V if v["cap"] == c]; te_n = [n for n in N if n["cap"] == c]
        te_n = [te_n[j] for j in rng.permutation(len(te_n))[:4 * len(te_v)]]
        k = du_doan(te_v + te_n, SIG, BIEN)
        bo.append(chi_so(k)); KQ["b_bo_1_cap"][c] = {"dung_chu_ky_cap": cg, **bo[-1]}
    KQ["b_trung_binh"] = trung_binh(bo)
    (HERE / "ket_qua.json").write_text(json.dumps(KQ, ensure_ascii=False, indent=1, default=float), encoding="utf-8")
    tb = KQ["a_trong_cap"][str(BIEN)]["trung_binh_3_cap"]
    print("KẾT LUẬN:", KQ["ket_luan"])
    for l in LOP7 + [NEN]:
        print(f"{l:15s} n={tb[l]['n']:5d}  P={tb[l]['P']:.2f}  R={tb[l]['R']:.2f}  R_bao={tb[l]['R_bao']:.2f}   | bỏ-1-cáp P={KQ['b_trung_binh'][l]['P']:.2f} R={KQ['b_trung_binh'][l]['R']:.2f}")
    print({k: round(tb[k], 3) for k in ("_bao_nguoi", "_vet_thanh_nen", "_nen_thanh_loi")})
    for b in ("0.7", "0.9"):
        t = KQ["a_trong_cap"][b]["trung_binh_3_cap"]
        print("biên", b, "scratch P", round(t["long scratch"]["P"], 2), "R_bao", round(t["long scratch"]["R_bao"], 2), "báo", round(t["_bao_nguoi"], 2))


if __name__ == "__main__":
    main()
