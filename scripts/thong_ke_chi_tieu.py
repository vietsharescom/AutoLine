"""ALN-278 (Andy Tin #1174) — KẾT LUẬN THỐNG KÊ từng chỉ tiêu nổi trội, có biểu đồ + lời giải thích, chọn chỉ tiêu tầng 1 / tầng 2, khác nhau theo cáp.
Đầu vào: runs/ALN-278/<lop>_hydro_day_du.json (mọi box, mask chuyên gia + 6 cửa sổ nền / box) · runs/ALN-278/goc_truc_vet.json.
Mỗi chỉ tiêu × nhóm (Chung · C1 · C2 · C3): vết (mask) và nền — n · trung bình μ · độ lệch chuẩn σ · sai số chuẩn SE = σ/√n · KTC 95 % của μ ·
trung vị · p10 / p90 · độ lệch (skew) · độ nhọn (kurtosis) · kiểm phân bố chuẩn (D'Agostino, p) · Cohen d · AUC · P(bắt vết) ở ngưỡng p95 nền.
Luật chọn tầng (khoá trước khi xem kết quả, ghi trong sheet):
  TẦNG 1 = cùng chiều ở cả 3 cáp VÀ AUC ≥ 0,80 ở cả 3 cáp (hoặc chỉ tiêu hình học 100 % vết đạt) — dùng chung, không cần biết cáp.
  TẦNG 2 = AUC chung ≥ 0,70 nhưng KHÔNG đạt tầng 1 (yếu ở 1 cáp / đổi chiều) — hỗ trợ, ngưỡng theo cáp.
  LOẠI   = AUC chung < 0,70.
Đầu ra: sheet `thong_ke_chi_tieu` + `ket_luan_thong_ke` trong docs/records/Andy_Note/KHAO_SAT_<TEN>_HYDRO/<ten>_hydro.xlsx + figs/tk_*.png + README.
    python scripts/thong_ke_chi_tieu.py "long scratch" SCRATCH
"""
import json, sys
from collections import defaultdict
from pathlib import Path
import numpy as np
from scipy import stats as S

ROOT = Path(__file__).resolve().parents[1]
CHI = [("ti_sang", "Tỉ lệ pixel sáng", ">"), ("L_p90", "Độ sáng chỗ sáng nhất (L* p90)", ">"), ("L_tb", "Độ sáng trung bình (L* tb)", ">"),
       ("nham", "Độ nhám", ">"), ("canh", "Năng lượng cạnh", ">"), ("lech_huong", "Hướng vân lệch sợi", ">"), ("b", "Độ vàng b*", "<"),
       ("coh", "Độ đồng hướng vân (coh)", "<"), ("ti_toi", "Tỉ lệ pixel tối", "<")]
NHOM = ["Chung", "C1", "C2", "C3"]


def auc(p, n, chieu):
    p, n = np.asarray(p, float), np.asarray(n, float)
    a = float((p[:, None] > n[None]).mean() + 0.5 * (p[:, None] == n[None]).mean())
    return a if chieu == ">" else 1 - a


def mo_ta(x):
    x = np.asarray(x, float); n = len(x); mu, sd = float(x.mean()), float(x.std(ddof=1)); se = sd / np.sqrt(n)
    p_norm = float(S.normaltest(x).pvalue) if n >= 20 else float("nan")
    return {"n": n, "mu": mu, "sigma": sd, "SE": se, "KTC95_thap": mu - 1.96 * se, "KTC95_cao": mu + 1.96 * se, "trung_vi": float(np.median(x)),
            "p10": float(np.percentile(x, 10)), "p90": float(np.percentile(x, 90)), "skew": float(S.skew(x)), "kurt": float(S.kurtosis(x)), "p_chuan": p_norm}


def main():
    lop, ten = sys.argv[1], sys.argv[2]
    D = ROOT / f"docs/records/Andy_Note/KHAO_SAT_{ten}_HYDRO"; (D / "figs").mkdir(parents=True, exist_ok=True)
    R = json.loads((ROOT / f"runs/ALN-278/{lop.replace(' ', '_')}_hydro_day_du.json").read_text(encoding="utf-8"))
    G = json.loads((ROOT / "runs/ALN-278/goc_truc_vet.json").read_text(encoding="utf-8"))
    nv = defaultdict(lambda: defaultdict(list))
    for r in R:
        for w in r["nen"]:
            for m, _, _ in CHI:
                if w.get(m) is not None:
                    nv[r["video"]][m].append(w[m])
    CH = {v: {m: (np.median(x), max(np.median(np.abs(np.asarray(x) - np.median(x))), 0.5 * np.std(x), 1e-6)) for m, x in d.items()} for v, d in nv.items()}
    z = lambda v, m, x: (x - CH[v][m][0]) / CH[v][m][1]  # noqa: E731
    V, N = defaultdict(lambda: defaultdict(list)), defaultdict(lambda: defaultdict(list))
    for r in R:
        c = r["vet"][:2]
        for m, _, _ in CHI:
            if r.get("seg") and r["seg"].get(m) is not None:
                x = z(r["video"], m, r["seg"][m]); V[m][c].append(x); V[m]["Chung"].append(x)
            for w in r["nen"]:
                if w.get(m) is not None:
                    x = z(r["video"], m, w[m]); N[m][c].append(x); N[m]["Chung"].append(x)
    goc = defaultdict(lambda: defaultdict(list))
    for g in G:
        if g["dai_rong"] >= 2:
            goc[g["lop"]][g["vet"][:2]].append(g["lech"]); goc[g["lop"]]["Chung"].append(g["lech"])
    # ---------- bảng số
    hang, kq = [], {}
    for m, ten_m, ch in CHI:
        kq[m] = {}
        for nh in NHOM:
            v, n = mo_ta(V[m][nh]), mo_ta(N[m][nh])
            d = (v["mu"] - n["mu"]) / np.sqrt((v["sigma"] ** 2 + n["sigma"] ** 2) / 2)
            a = auc(V[m][nh], N[m][nh], ch)
            t = np.percentile(N[m][nh], 95 if ch == ">" else 5)
            pb = float(np.mean([(x > t) if ch == ">" else (x < t) for x in V[m][nh]]))
            kq[m][nh] = {"auc": a, "d": d, "pb": pb, "mu": v["mu"], "sig": v["sigma"], "chieu_ok": (v["trung_vi"] > n["trung_vi"]) == (ch == ">"), "nguong": t}
            hang.append({"chi_tieu": ten_m, "ma": m, "chieu": ch, "nhom": nh, "vet_n": v["n"], "vet_mu": v["mu"], "vet_sigma": v["sigma"], "vet_SE": v["SE"],
                         "vet_KTC95": f"{v['KTC95_thap']:.2f} … {v['KTC95_cao']:.2f}", "vet_trung_vi": v["trung_vi"], "vet_p10": v["p10"], "vet_p90": v["p90"],
                         "vet_skew": v["skew"], "vet_kurt": v["kurt"], "vet_p_chuan": v["p_chuan"], "vet_chuan?": "CÓ" if v["p_chuan"] >= 0.05 else "KHÔNG",
                         "nen_n": n["n"], "nen_mu": n["mu"], "nen_sigma": n["sigma"], "nen_chuan?": "CÓ" if n["p_chuan"] >= 0.05 else "KHÔNG",
                         "Cohen_d": d, "AUC": a, "nguong_p95_nen": t, "P_bat_vet_o_nguong": pb})
    gb = mo_ta(goc["bent strand"]["Chung"]); gs = mo_ta(goc["spaced strand"]["Chung"])
    for nh in NHOM:
        v = mo_ta(goc[lop][nh]); a = auc(goc[lop][nh], goc["bent strand"]["Chung"] + goc["spaced strand"]["Chung"], ">")
        kq.setdefault("goc", {})[nh] = {"auc": a, "pb": float(np.mean(np.asarray(goc[lop][nh]) >= 10)), "mu": v["mu"], "sig": v["sigma"], "chieu_ok": True}
        hang.append({"chi_tieu": "Góc trục vết lệch sợi (°) — so bent + spaced", "ma": "goc", "chieu": ">", "nhom": nh, "vet_n": v["n"], "vet_mu": v["mu"], "vet_sigma": v["sigma"],
                     "vet_SE": v["SE"], "vet_KTC95": f"{v['KTC95_thap']:.2f} … {v['KTC95_cao']:.2f}", "vet_trung_vi": v["trung_vi"], "vet_p10": v["p10"], "vet_p90": v["p90"],
                     "vet_skew": v["skew"], "vet_kurt": v["kurt"], "vet_p_chuan": v["p_chuan"], "vet_chuan?": "CÓ" if v["p_chuan"] >= 0.05 else "KHÔNG",
                     "nen_n": gb["n"] + gs["n"], "nen_mu": float(np.mean(goc["bent strand"]["Chung"] + goc["spaced strand"]["Chung"])),
                     "nen_sigma": float(np.std(goc["bent strand"]["Chung"] + goc["spaced strand"]["Chung"], ddof=1)), "nen_chuan?": "—",
                     "Cohen_d": None, "AUC": a, "nguong_p95_nen": 10.0, "P_bat_vet_o_nguong": kq["goc"][nh]["pb"]})
    for h in hang:
        for k, x in list(h.items()):
            if isinstance(x, float):
                h[k] = round(x, 3)
    # ---------- chọn tầng
    tang = {}
    for m in list(kq):
        k = kq[m]; cap = [k[c] for c in ("C1", "C2", "C3")]
        if all(c["chieu_ok"] for c in cap) and all(c["auc"] >= 0.80 for c in cap):
            tang[m] = "TẦNG 1"
        elif k["Chung"]["auc"] >= 0.70:
            tang[m] = "TẦNG 2"
        else:
            tang[m] = "LOẠI"
    TENM = dict((m, t) for m, t, _ in CHI) | {"goc": "Góc trục vết lệch sợi"}
    # ---------- biểu đồ 1: phân bố vết ↔ nền (Chung) + đường chuẩn
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    ve = ["ti_sang", "L_p90", "nham", "canh", "b", "lech_huong"]
    fig, ax = plt.subplots(2, 3, figsize=(16, 9))
    for a_, m in zip(ax.ravel(), ve):
        v, n = np.asarray(V[m]["Chung"]), np.asarray(N[m]["Chung"])
        lo, hi = np.percentile(np.r_[v, n], [1, 99]); bins = np.linspace(lo, hi, 40)
        a_.hist(n, bins, density=True, alpha=0.45, color="grey", label=f"nền cáp lành (n {len(n)})")
        a_.hist(v, bins, density=True, alpha=0.55, color="tab:red", label=f"vết scratch, mask (n {len(v)})")
        xs = np.linspace(lo, hi, 300)
        for arr, col in ((n, "black"), (v, "darkred")):
            a_.plot(xs, S.norm.pdf(xs, arr.mean(), arr.std(ddof=1)), color=col, lw=1.2, ls="--")
        t = kq[m]["Chung"]["nguong"]; a_.axvline(t, color="blue", lw=1); a_.text(t, a_.get_ylim()[1] * 0.9, " ngưỡng p95 nền", color="blue", fontsize=8)
        a_.set_title(f"{TENM[m]} — AUC {kq[m]['Chung']['auc']:.2f} · d {kq[m]['Chung']['d']:.1f} · {tang[m]}", fontsize=10)
        a_.set_xlabel("z so nền cùng video"); a_.legend(fontsize=7)
    fig.suptitle(f"{lop} Hydro — phân bố vết (đỏ) ↔ nền (xám), nét đứt = đường phân bố chuẩn cùng μ, σ", fontsize=12)
    fig.tight_layout(); fig.savefig(D / "figs/tk_phan_bo_vet_nen.png", dpi=105); plt.close(fig)
    # ---------- biểu đồ 2: μ ± 1,96 SE và AUC theo cáp
    ds = list(kq)
    fig, ax = plt.subplots(1, 2, figsize=(16, 6))
    w = 0.2
    for i, nh in enumerate(["C1", "C2", "C3", "Chung"]):
        ax[0].bar(np.arange(len(ds)) + (i - 1.5) * w, [kq[m][nh]["auc"] for m in ds], w, label=nh)
    ax[0].axhline(0.8, color="red", ls="--", lw=1); ax[0].axhline(0.7, color="orange", ls="--", lw=1); ax[0].set_ylim(0.3, 1.02)
    ax[0].set_xticks(range(len(ds))); ax[0].set_xticklabels([TENM[m] + f"\n[{tang[m]}]" for m in ds], rotation=60, ha="right", fontsize=8)
    ax[0].set_title("AUC vết ↔ nền theo cáp (đỏ 0,80 = tầng 1 · cam 0,70 = tầng 2)"); ax[0].legend()
    mm = [m for m in ds if m != "goc"]
    for i, nh in enumerate(["C1", "C2", "C3"]):
        mu = [kq[m][nh]["mu"] for m in mm]; se = [1.96 * kq[m][nh]["sig"] / np.sqrt(len(V[m][nh])) for m in mm]
        ax[1].errorbar(np.arange(len(mm)) + (i - 1) * 0.2, mu, yerr=se, fmt="o", capsize=3, label=nh)
    ax[1].axhline(0, color="grey", lw=1); ax[1].set_xticks(range(len(mm))); ax[1].set_xticklabels([TENM[m] for m in mm], rotation=60, ha="right", fontsize=8)
    ax[1].set_title("Trung bình z của vết theo cáp (thanh = KTC 95 % = μ ± 1,96 SE; 0 = nền)"); ax[1].legend()
    fig.tight_layout(); fig.savefig(D / "figs/tk_auc_mu_theo_cap.png", dpi=105); plt.close(fig)
    # ---------- lời giải thích
    def loi(m):
        k = kq[m]; c = k["Chung"]
        h0 = next(h for h in hang if h["ma"] == m and h["nhom"] == "Chung")
        cap = " · ".join(f"{nh} μ {k[nh]['mu']:+.1f} (σ {k[nh]['sig']:.1f}), AUC {k[nh]['auc']:.2f}" for nh in ("C1", "C2", "C3"))
        chuan = ("gần chuẩn" if h0["vet_chuan?"] == "CÓ" else f"KHÔNG chuẩn (lệch {h0['vet_skew']:+.1f}, nhọn {h0['vet_kurt']:+.1f}) → dùng trung vị / phân vị, không dùng μ ± 2σ")
        if m == "goc":
            return (f"{TENM[m]}: vết μ {c['mu']:.1f}° σ {c['sig']:.1f}°, KTC95 μ {h0['vet_KTC95']}°; bent + spaced μ {h0['nen_mu']:.1f}°. "
                    f"{c['pb']:.0%} mask ≥ 10°, AUC ↔ bent + spaced {c['auc']:.2f}. Theo cáp: {cap}. Phân bố vết {chuan}. → {tang[m]}.")
        return (f"{TENM[m]} ({'cao hơn' if dict((a, b) for a, _, b in CHI)[m] == '>' else 'thấp hơn'} nền): vết μ {c['mu']:+.2f} σ {c['sig']:.2f} (SE {h0['vet_SE']:.2f}, KTC95 μ {h0['vet_KTC95']}); "
                f"nền μ {h0['nen_mu']:+.2f} σ {h0['nen_sigma']:.2f}. Cohen d {c['d']:.1f}, AUC {c['auc']:.2f}; ở ngưỡng p95 nền (z {c['nguong']:+.2f}) bắt {c['pb']:.0%} vết. "
                f"Phân bố vết {chuan}. Theo cáp: {cap}. → {tang[m]}.")
    kl = [["KẾT LUẬN THỐNG KÊ — chỉ tiêu nổi trội của scratch Hydro (Andy Tin #1174) · sinh bằng scripts/thong_ke_chi_tieu.py"],
          [f"Dữ liệu: vết = {len(V['nham']['Chung'])} box có mask chuyên gia (C1 {len(V['nham']['C1'])} · C2 {len(V['nham']['C2'])} · C3 {len(V['nham']['C3'])}); nền = {len(N['nham']['Chung'])} cửa sổ cáp lành cùng video; z = (giá trị − trung vị nền video) ÷ MAD nền video."],
          ["Cách đọc: μ = trung bình · σ = độ lệch chuẩn · SE = σ/√n (sai số của μ) · KTC95 = μ ± 1,96 SE · Cohen d = (μ vết − μ nền) / σ chung (0,8 lớn · ≥ 2 rất lớn) · AUC: 0,5 = không tách · 1 = tách hẳn · "
           "'chuẩn?' = kiểm D'Agostino p ≥ 0,05."],
          ["Luật chọn tầng (khoá trước): TẦNG 1 = cùng chiều + AUC ≥ 0,80 ở CẢ 3 cáp · TẦNG 2 = AUC chung ≥ 0,70 nhưng yếu / đổi chiều ở ≥ 1 cáp · LOẠI = AUC chung < 0,70."],
          [""], ["GIẢI THÍCH TỪNG CHỈ TIÊU (đọc cùng biểu đồ tk_phan_bo_vet_nen.png và tk_auc_mu_theo_cap.png):"]]
    for m in ["goc"] + [m for m, _, _ in CHI]:
        kl.append([f"• {loi(m)}"])
    t1 = [TENM[m] for m in tang if tang[m] == "TẦNG 1"]; t2 = [TENM[m] for m in tang if tang[m] == "TẦNG 2"]; lo_ = [TENM[m] for m in tang if tang[m] == "LOẠI"]
    kl += [[""], ["KẾT LUẬN CHỌN CHỈ TIÊU:"], [f"  TẦNG 1 (nhận dạng chính, dùng chung mọi cáp): {', '.join(t1) or '—'}"],
           [f"  TẦNG 2 (hỗ trợ / xác nhận, ngưỡng theo cáp): {', '.join(t2) or '—'}"], [f"  LOẠI (không tách được): {', '.join(lo_) or '—'}"],
           [""], ["KHÁC NHAU THEO CÁP (μ z của vết):"]]
    for nh in ("C1", "C2", "C3"):
        top = sorted([m for m in kq if m != "goc"], key=lambda m: -kq[m][nh]["auc"])[:3]
        kl.append([f"  {nh}: chỉ tiêu mạnh nhất " + " · ".join(f"{TENM[m]} AUC {kq[m][nh]['auc']:.2f} (μ {kq[m][nh]['mu']:+.1f})" for m in top)])
    kl += [[""], ["LIÊN KẾT BẢNG ĐẶC TÍNH KỸ THUẬT (Andy Tin #1175): kết luận này đã ghi vào configs/tieu_chuan_ky_thuat.yaml — dòng gốc T2-K1 + bang_loi scratch (góc · z_nham · z_canh = TẦNG 1 chính; "
                       "z_ti_sang · z_L_p90 · z_L_tb · z_lech_huong · z_b = TẦNG 2 phụ; luat_2_trong_5; z_coh LOẠI), trạng thái CHỜ ANDY REVIEW → xem "
                       "docs/records/references/ALN-REF-018/ALN-REF-018_TIEU_CHUAN_KY_THUAT_V2.xlsx sheet '2 Dac tinh loi' (lớp Scratch) và sheet '10 Tat ca dong' (T2-K1)."]]
    kl += [[""], ["Giới hạn: 24 vết / 142 mask (mask chỉ video 01 mỗi cáp); box trong cùng vết tương quan (các khung liền nhau) → SE / KTC lạc quan; nền là cửa sổ cỡ box (lớn hơn mask); "
                  "đo trên mask chuyên gia — chưa kiểm trên vùng máy tạo; chưa kiểm cáp mới (ALN-279 cổng 1)."]]
    # ---------- ghi
    from openpyxl import load_workbook
    from openpyxl.styles import Font, PatternFill, Alignment
    from openpyxl.drawing.image import Image as XImg
    p = D / f"{ten.lower()}_hydro.xlsx"; wb = load_workbook(p)
    for s in ("ket_luan_thong_ke", "thong_ke_chi_tieu"):
        if s in wb.sheetnames:
            del wb[s]
    ws = wb.create_sheet("ket_luan_thong_ke", 0)
    for r in kl:
        ws.append(r)
    ws.column_dimensions["A"].width = 200
    for row in ws.iter_rows():
        for c in row:
            c.alignment = Alignment(wrap_text=True, vertical="top")
    ws["A1"].font = Font(bold=True, size=13)
    y = len(kl) + 2
    for f_ in ("tk_phan_bo_vet_nen.png", "tk_auc_mu_theo_cap.png"):
        im = XImg(str(D / "figs" / f_)); im.width, im.height = 1200, int(1200 * (9 / 16 if "phan_bo" in f_ else 6 / 16)); ws.add_image(im, f"A{y}"); y += 36
    w2 = wb.create_sheet("thong_ke_chi_tieu", 1); cols = list(hang[0]); w2.append(cols)
    for c in w2[1]:
        c.font = Font(bold=True); c.fill = PatternFill("solid", fgColor="DDEBF7")
    for h in hang:
        w2.append([h.get(c) for c in cols])
    w2.freeze_panes = "E2"; w2.auto_filter.ref = w2.dimensions; w2.column_dimensions["A"].width = 34
    try:
        wb.save(p)
    except PermissionError:
        wb.save(D / f"{ten.lower()}_hydro_moi.xlsx"); print("!! tệp chính đang mở → ghi _moi.xlsx")
    (D / "ket_luan_thong_ke.md").write_text("# Kết luận thống kê — scratch Hydro (Andy Tin #1174)\n\n![phân bố](figs/tk_phan_bo_vet_nen.png)\n\n![AUC + μ theo cáp](figs/tk_auc_mu_theo_cap.png)\n\n"
                                            + "\n\n".join(r[0] for r in kl if r[0]) + "\n", encoding="utf-8")
    for r in kl:
        print(r[0])


if __name__ == "__main__":
    main()
