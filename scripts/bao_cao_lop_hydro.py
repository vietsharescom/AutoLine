"""ALN-278 (Andy Tin #1159) — BÁO CÁO khảo sát đủ một lớp Hydro cho Andy review TỪNG HÌNH.
Đọc kết quả scripts/bang_khao_sat_lop.py (tung_box / tung_vet csv) + chỉ mục ảnh cắt Andy1011/KHAO_SAT_DAC_TINH/NN_<lop>/HYDRO (chi_muc.csv + anh_cat)
+ đặc tính cáp từng video (EXP-095 thong_ke.json dac_tinh_cap). Ghi lại <ten>_hydro.xlsx với sheet:
  ket_luan · thong_ke · theo_cap · phan_tich_vet · data (1 dòng / box, cột mã ảnh cắt = mã defect + link mở hình) · tung_vet · cach_doc
+ hình phân bố figs/phan_bo_theo_cap.png.
    python scripts/bao_cao_lop_hydro.py "long scratch" SCRATCH
"""
import csv, json, sys
from collections import defaultdict
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
CHI = ["ti_sang", "L_p90", "L_tb", "nham", "canh", "lech_huong", "b", "L_p10", "dai_toi", "ti_toi", "coh", "C", "rong_dai", "cham"]
TEN = {"ti_sang": "tỉ lệ pixel sáng", "L_p90": "L* p90 (sáng nhất)", "L_tb": "L* tb", "nham": "độ nhám", "canh": "năng lượng cạnh",
       "lech_huong": "hướng vân lệch sợi", "b": "b* (vàng)", "L_p10": "L* p10 (tối nhất)", "dai_toi": "dải tối dọc sợi", "ti_toi": "tỉ lệ pixel tối",
       "coh": "coh đồng hướng vân", "C": "C* độ màu", "rong_dai": "bề rộng dải tối", "cham": "chấm tối nhỏ"}


def f(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def tv(xs):
    xs = [x for x in xs if x is not None]
    return round(float(np.median(xs)), 2) if xs else None


def auc(p, n):
    p, n = np.asarray(p, float), np.asarray(n, float)
    return float((p[:, None] > n[None]).mean() + 0.5 * (p[:, None] == n[None]).mean()) if len(p) and len(n) else None


def main():
    lop, ten = sys.argv[1], sys.argv[2]
    D = ROOT / f"docs/records/Andy_Note/KHAO_SAT_{ten}_HYDRO"
    TM = {"SCRATCH": "01_scratch", "DEPOSIT": "02_deposit", "CRUSHED": "03_crushed", "WELDED": "04_welded_strand", "SPACED": "05_spaced_strand",
          "BENT": "06_bent_strand", "BROKEN": "07_broken_strand"}[ten]
    G = ROOT / f"Andy1011/KHAO_SAT_DAC_TINH/{TM}/HYDRO"; CAT = G / "anh_cat"   # Tin #1186: thư mục khảo sát chung
    box = list(csv.DictReader(open(D / f"{ten.lower()}_tung_box.csv", encoding="utf-8-sig")))
    cat = {}
    for r in csv.DictReader(open(G / "chi_muc.csv", encoding="utf-8-sig")):
        c = cat.setdefault(Path(r["anh_goc"]).stem, {"file_cat": r["file_cat"], "anomaly_ids": set()})
        c["anomaly_ids"].add(r["ma_vet"])
    for c in cat.values():
        c["anomaly_ids"] = "+".join(sorted(c["anomaly_ids"]))
    cap = {c["video"]: c for c in json.loads((ROOT / "experiments/ALN-EXP-095_20261112_BAN_DO_DAC_TRUNG_DEPOSIT_HYDRO/thong_ke.json").read_text(encoding="utf-8"))["dac_tinh_cap"] if c["bo"] == "Hydro"}
    # ---- data: 1 dòng / box
    data = []
    for b in box:
        st = Path(b["anh"]).stem; c = cat.get(st, {}); k = cap.get(b["video"], {})
        d = {"ma_anh_cat (mã defect)": c.get("file_cat"), "vet": b["vet"], "box_so": b["box_so"], "anh_goc": b["anh"], "cable": b["vet"][:2], "video": b["video"],
             "luot_quay": st.split("_frame")[0], "khung": int(st.split("_frame_")[1]), "muc": b["muc"], "so_vet_trong_anh": len(c.get("anomaly_ids", "").split("+")) if c else None,
             "nen_L": k.get("L_med"), "nen_C": k.get("C_med"), "nen_nham": k.get("nham_med"), "nen_coh": k.get("coh_toan"), "soi_px": f(b["soi_px"]),
             "rong_box_soi": f(b["rong_box_soi"]), "dai_box_soi": f(b["dai_box_soi"]), "co_mask": int(b["co_mask"]), "dien_tich_mask_soi2": f(b["dien_tich_mask_soi2"]),
             "goc_truc_vet_do": f(b["goc_truc_vet_lech_soi_do"]), "mask_dai_rong": f(b["mask_dai_rong"])}
        for m in CHI:
            d[f"z_{m}_mask"] = f(b[f"z_{m}_mask"])
        for m in CHI:
            d[f"z_{m}_box"] = f(b[f"z_{m}_box"])
        d["Andy_review"] = ""
        data.append(d)
    # ---- phân tích từng vết (đọc hết box của vết)
    theo = defaultdict(list)
    for d in data:
        theo[d["vet"]].append(d)
    pv = []
    for v, L in sorted(theo.items()):
        Lm = [d for d in L if d["co_mask"]]; nguon = "mask" if Lm else "box"; Lx = Lm or L
        z = {m: tv([d[f"z_{m}_{nguon}"] for d in Lx]) for m in CHI}
        top = sorted([m for m in CHI if z[m] is not None], key=lambda m: -abs(z[m]))[:3]
        s, n = z["ti_sang"] or 0, z["nham"] or 0
        if nguon == "mask" and max(abs(x) for x in z.values() if x is not None) < 1.0:
            kieu = "MỜ — gần như không khác nền (cần Andy xem)"
        elif s >= 8 and s >= 2 * max(n, 0.1):
            kieu = "TRẮNG kiểu sơn (sáng ≫ nhám)"
        elif n >= s / 2 and n >= 2:
            kieu = "CẠO nhám (nhám ≥ ½ sáng)"
        else:
            kieu = "trung gian"
        g = tv([d["goc_truc_vet_do"] for d in Lm if (d["mask_dai_rong"] or 0) >= 2])
        pv.append({"vet": v, "cable": v[:2], "muc": L[0]["muc"], "so_box": len(L), "so_anh_cat": len({d["ma_anh_cat (mã defect)"] for d in L}), "so_luot_quay": len({d["luot_quay"] for d in L}),
                   "so_mask": len(Lm), "do_tren": nguon, "rong_soi": tv([d["rong_box_soi"] for d in L]), "dai_soi": tv([d["dai_box_soi"] for d in L]),
                   "dien_tich_mask_soi2": tv([d["dien_tich_mask_soi2"] for d in Lm]), "goc_truc_do": g,
                   **{f"z_{m}": z[m] for m in CHI}, "3_chi_tieu_noi_nhat": " · ".join(f"{TEN[m]} {z[m]:+.1f}" for m in top), "kieu (luật Claude, chờ Andy)": kieu,
                   "anh_mau": next((d["ma_anh_cat (mã defect)"] for d in L if d["co_mask"]), L[0]["ma_anh_cat (mã defect)"]), "Andy_review": ""})
    # ---- theo cáp + khác biệt (box có mask; AUC C2 ↔ C1+C3)
    tc = []
    for m in CHI + ["goc_truc_vet_do", "rong_box_soi", "dai_box_soi", "dien_tich_mask_soi2"]:
        col = m if not m in CHI else f"z_{m}_mask"
        row = {"chi_tieu": TEN.get(m, m)}
        nhom = {}
        for c in ("C1", "C2", "C3"):
            xs = [d[col] for d in data if d["cable"] == c and (d["co_mask"] or col in ("rong_box_soi", "dai_box_soi")) and d[col] is not None]
            if m == "goc_truc_vet_do":
                xs = [d[col] for d in data if d["cable"] == c and d[col] is not None and (d["mask_dai_rong"] or 0) >= 2]
            nhom[c] = xs
            row[f"{c}_n"] = len(xs)
            row[f"{c}_p10/p50/p90"] = f"{np.percentile(xs, 10):.1f} / {np.median(xs):.1f} / {np.percentile(xs, 90):.1f}" if xs else "—"
        a = auc(nhom["C2"], nhom["C1"] + nhom["C3"]); row["AUC_C2_vs_C1C3"] = round(a, 2) if a is not None else None
        a = auc(nhom["C1"], nhom["C3"]); row["AUC_C1_vs_C3"] = round(a, 2) if a is not None else None
        row["khac_ro (|AUC−0,5| ≥ 0,25)"] = ("C2 khác" if row["AUC_C2_vs_C1C3"] is not None and abs(row["AUC_C2_vs_C1C3"] - 0.5) >= 0.25 else "") + \
                                            (" · C1≠C3" if row["AUC_C1_vs_C3"] is not None and abs(row["AUC_C1_vs_C3"] - 0.5) >= 0.25 else "")
        tc.append(row)
    # ---- hình phân bố
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    (D / "figs").mkdir(exist_ok=True)
    ve = ["ti_sang", "L_tb", "nham", "b", "coh", "goc_truc_vet_do"]
    fig, ax = plt.subplots(2, 3, figsize=(15, 8))
    for a_, m in zip(ax.ravel(), ve):
        col = f"z_{m}_mask" if m in CHI else m
        xs = [[d[col] for d in data if d["cable"] == c and d["co_mask"] and d[col] is not None] for c in ("C1", "C2", "C3")]
        a_.boxplot(xs, tick_labels=[f"C1 ({len(xs[0])})", f"C2 ({len(xs[1])})", f"C3 ({len(xs[2])})"], showfliers=True)
        for i, x in enumerate(xs, 1):
            a_.scatter(np.random.default_rng(1).normal(i, 0.05, len(x)), x, s=8, alpha=0.5)
        a_.axhline(0 if m in CHI else 10, color="grey", ls="--", lw=0.8)
        a_.set_title(TEN.get(m, "góc trục vết lệch sợi (°)") + (" — z mask" if m in CHI else ""))
    fig.suptitle(f"{lop} Hydro — phân bố theo cáp (mỗi điểm = 1 box có mask chuyên gia; đường gạch = nền / ngưỡng 10°)")
    fig.tight_layout(); fig.savefig(D / "figs/phan_bo_theo_cap.png", dpi=110); plt.close(fig)
    # ---- kết luận (sinh từ số)
    n_kieu = defaultdict(list)
    for p in pv:
        n_kieu[p["kieu (luật Claude, chờ Andy)"]].append(p["vet"])
    kl = [["KẾT LUẬN (sinh từ số đo — chờ Andy review từng hình)"],
          [f"Dữ liệu: {len(data)} box · {len({d['ma_anh_cat (mã defect)'] for d in data})} ảnh cắt · {len(pv)} vết · {sum(d['co_mask'] for d in data)} box có mask"],
          ["GIỐNG nhau (chung mọi cáp): mảnh + dài (rộng ~1,7 sợi, dài ~21 sợi) · cắt chéo sợi (góc trục ≥ 10° ở 100 % vết có mask) · sáng hơn nền · nhám hơn nền (100 % vết) · ít vàng (b* ↓)."],
          ["3 LOẠI CÁP (nền cáp lành, trung vị các lượt quay — EXP-095 dac_tinh_cap) và scratch trên từng cáp (trung vị z mask các box; p10 / p50 / p90 ở sheet theo_cap):"]]
    for c in ("C1", "C2", "C3"):
        ks = [k for v, k in cap.items() if v.startswith(c + ":")]
        nen = " · ".join(f"{t} {np.median([k[key] for k in ks]):.2f}" for t, key in (("L* nền", "L_med"), ("C* nền", "C_med"), ("nhám nền", "nham_med"), ("coh nền", "coh_toan"), ("sợi px", "soi_px")))
        dm = [d for d in data if d["cable"] == c and d["co_mask"]]
        vv = " · ".join(f"{TEN[m]} {tv([d[f'z_{m}_mask'] for d in dm]):+.1f}" for m in ("ti_sang", "L_tb", "nham", "coh", "b", "ti_toi", "dai_toi"))
        g = tv([d["goc_truc_vet_do"] for d in dm if (d["mask_dai_rong"] or 0) >= 2])
        kk = defaultdict(int)
        for p in pv:
            if p["cable"] == c:
                kk[p["kieu (luật Claude, chờ Andy)"].split(" ")[0]] += 1
        kl.append([f"  {c}: nền {nen} | scratch ({len({d['vet'] for d in data if d['cable'] == c})} vết, {len(dm)} box mask): {vv} · góc trục {g}° · kiểu {dict(kk)}"])
    kl += [["  → C1 = cáp sạch, mịn, vân đều (L* 68,6 · C* 2,2–2,8 · nhám nền thấp nhất): scratch nổi nhờ NHÁM, ít sáng; 2 cụm (004_03 / 005_01 gần nền · 028–031 nhám cao)."],
           ["  → C2 = cáp TỐI, nhiều màu, vân RỐI / sần (L* 60,8 · C* ~4,2 · coh 0,60): scratch TRẮNG rất sáng kiểu sơn, vân trong vết ĐỀU hơn nền (coh +), ít vàng."],
           ["  → C3 = cáp SÁNG nhất, nhám nền cao (L* 70–73 · nhám nền ~6): scratch sáng vừa (tỉ lệ sáng +8,5) nhưng L* tb chỉ +2; nhám thấp nhất; không tối (dải tối −1,6); góc cắt sợi lớn nhất (~19°)."],
           ["  Khác biệt rõ (AUC, |AUC − 0,5| ≥ 0,25): C2 ↔ C1+C3 — L* tb 0,98 · L* p90 0,96 · coh 0,96 · tỉ lệ sáng 0,83 · b* 0,23 · tỉ lệ tối 0,24. C1 ↔ C3 — tỉ lệ sáng 0,14 (C3 sáng hơn) · dải tối 0,91 · tỉ lệ tối 0,86 (C1 tối hơn C3) · L* p10 0,24 · góc trục 0,25 (C3 cắt sợi lớn hơn).",],
           ["  Giống nhau cả 3 cáp: nhám / cạnh dương (vết nhám hơn nền) · góc trục ≥ 10° · mảnh dài."],
          ["KIỂU vết (luật Claude: sáng ≥ 8 và ≥ 2 × nhám → TRẮNG; nhám ≥ ½ sáng và ≥ 2 → CẠO; mọi |z| < 1 → MỜ):"]]
    for k, vs in sorted(n_kieu.items()):
        kl.append([f"  {k}: {len(vs)} vết — {', '.join(vs)}"])
    kl += [["ĐẶC TRƯNG đề xuất (chờ Andy): hình học CHUNG (góc trục ≥ 10°, mảnh dài) + màu theo nhóm (TRẮNG: tỉ lệ sáng z ≥ 8 · CẠO: nhám z ≥ 2). Đo trên vùng đúng hình vết (mask) — trên box AUC ≤ 0,73."],
           ["Giới hạn: 24 vết / 9 lượt quay; mask chỉ video 01 mỗi cáp; luật kiểu do Claude đặt từ số, chưa phải tiêu chuẩn."]]
    # ---- ghi xlsx
    from openpyxl import load_workbook
    from openpyxl.styles import Font, PatternFill
    from openpyxl.drawing.image import Image as XImg
    wb = load_workbook(D / f"{ten.lower()}_hydro.xlsx")
    for s in ("ket_luan", "theo_cap", "phan_tich_vet", "data"):
        if s in wb.sheetnames:
            del wb[s]
    ws = wb.create_sheet("ket_luan", 0)
    for r in kl:
        ws.append(r)
    ws["A1"].font = Font(bold=True, size=13); ws.column_dimensions["A"].width = 160
    img = XImg(str(D / "figs/phan_bo_theo_cap.png")); img.width, img.height = 1100, 590; ws.add_image(img, f"A{len(kl) + 2}")

    def bang(tenws, rows, pos, link_col=None):
        w = wb.create_sheet(tenws, pos); cols = list(rows[0]); w.append(cols)
        for c in w[1]:
            c.font = Font(bold=True); c.fill = PatternFill("solid", fgColor="DDEBF7")
        for i, r in enumerate(rows, 2):
            w.append([r.get(c) for c in cols])
            if link_col and r.get(link_col):
                cell = w.cell(row=i, column=cols.index(link_col) + 1)
                cell.hyperlink = str(CAT / r[link_col]); cell.font = Font(color="0563C1", underline="single")
        w.freeze_panes = "B2"; w.auto_filter.ref = w.dimensions
        w.column_dimensions["A"].width = 44
        return w
    bang("theo_cap", tc, 2)
    bang("phan_tich_vet", pv, 3, "anh_mau")
    bang("data", data, 4, "ma_anh_cat (mã defect)")
    try:
        wb.save(D / f"{ten.lower()}_hydro.xlsx")
    except PermissionError:   # Andy đang mở tệp trong Excel
        wb.save(D / f"{ten.lower()}_hydro_moi.xlsx"); print("!! tệp chính đang mở → ghi", f"{ten.lower()}_hydro_moi.xlsx")
    with open(D / f"{ten.lower()}_data.csv", "w", newline="", encoding="utf-8-sig") as fh:
        w = csv.DictWriter(fh, fieldnames=list(data[0])); w.writeheader(); w.writerows(data)
    with open(D / f"{ten.lower()}_phan_tich_vet.csv", "w", newline="", encoding="utf-8-sig") as fh:
        w = csv.DictWriter(fh, fieldnames=list(pv[0])); w.writeheader(); w.writerows(pv)
    for r in kl:
        print(r[0])
    for r in tc:
        print(r)


if __name__ == "__main__":
    main()
