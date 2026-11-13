"""ALN-278 (Andy Tin #1156): khảo sát ĐỦ một lớp Hydro — ghi TỪNG ẢNH · TỪNG VẾT · TỪNG BOX rồi thống kê (không kết luận từ vài ảnh rời).
Đầu vào: runs/ALN-278/<lop>_hydro_day_du.json (scripts/do_lop_day_du.py — mọi khung, box + mask chuyên gia, 6 cửa sổ nền / box)
         runs/ALN-278/goc_truc_vet.json (scripts/goc_truc_vet.py — góc trục mask so hướng sợi).
z = (giá trị − trung vị nền CÙNG VIDEO) ÷ MAD nền cùng video — nền lấy từ chính lượt đo đủ này.
Đầu ra: docs/records/Andy_Note/KHAO_SAT_<TEN>_HYDRO/ — <ten>_hydro.xlsx (sheet tung_box · tung_vet · thong_ke · cach_doc) + 3 csv + README.md
    python scripts/bang_khao_sat_lop.py "long scratch" SCRATCH
"""
import csv, json, sys
from collections import defaultdict
from datetime import datetime
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
M = ["L_tb", "L_p10", "L_p90", "ti_toi", "ti_sang", "b", "C", "dai_toi", "rong_dai", "nham", "canh", "coh", "lech_huong", "cham"]
TEN = {"L_tb": "L* tb", "L_p10": "L* p10 (tối nhất)", "L_p90": "L* p90 (sáng nhất)", "ti_toi": "tỉ lệ pixel tối", "ti_sang": "tỉ lệ pixel sáng",
       "b": "b* (vàng)", "C": "C* độ màu", "dai_toi": "dải tối dọc sợi", "rong_dai": "bề rộng dải tối", "nham": "độ nhám", "canh": "năng lượng cạnh",
       "coh": "coh đồng hướng vân", "lech_huong": "hướng vân lệch sợi", "cham": "chấm tối nhỏ"}


def auc(p, n):
    p, n = np.asarray(p, float), np.asarray(n, float)
    return float((p[:, None] > n[None]).mean() + 0.5 * (p[:, None] == n[None]).mean()) if len(p) and len(n) else np.nan


def pct(x):
    x = np.asarray([v for v in x if v is not None and np.isfinite(v)], float)
    return (round(float(np.percentile(x, 10)), 2), round(float(np.median(x)), 2), round(float(np.percentile(x, 90)), 2), len(x)) if len(x) else (None, None, None, 0)


def main():
    lop, ten = sys.argv[1], sys.argv[2]
    R = json.loads((ROOT / f"runs/ALN-278/{lop.replace(' ', '_')}_hydro_day_du.json").read_text(encoding="utf-8"))
    G = [g for g in json.loads((ROOT / "runs/ALN-278/goc_truc_vet.json").read_text(encoding="utf-8")) if g["lop"] == lop]
    goc = defaultdict(list)
    for g in G:
        goc[(g["anh"], g["vet"])].append(g)
    # chuẩn hoá theo video từ cửa sổ nền của chính lượt đo
    nv = defaultdict(lambda: defaultdict(list))
    for r in R:
        for w in r["nen"]:
            for m in M:
                if w.get(m) is not None:
                    nv[r["video"]][m].append(w[m])
    CH = {v: {m: (np.median(x), max(np.median(np.abs(np.asarray(x) - np.median(x))), 0.5 * np.std(x), 1e-6)) for m, x in d.items()} for v, d in nv.items()}
    z = lambda v, m, x: None if x is None or m not in CH[v] else round(float((x - CH[v][m][0]) / CH[v][m][1]), 3)  # noqa: E731
    out = ROOT / f"docs/records/Andy_Note/KHAO_SAT_{ten}_HYDRO"; out.mkdir(parents=True, exist_ok=True)
    # ---- từng box
    hang, dem = [], defaultdict(int)
    for r in sorted(R, key=lambda r: (r["vet"], r["anh"])):
        anh = Path(r["anh"]).name; vet = r["vet"].replace(":", "_"); dem[(anh, vet)] += 1
        gg = goc.get((anh, vet), [])
        g = gg[dem[(anh, vet)] - 1] if len(gg) >= dem[(anh, vet)] else (gg[0] if gg else None)
        h = {"anh": anh, "video": r["video"], "vet": vet, "box_so": dem[(anh, vet)], "muc": r["muc"], "soi_px": round(r["soi"], 1),
             "rong_box_soi": round(r["vung"]["rong_box"], 2), "dai_box_soi": round(r["vung"]["dai_box"], 2), "co_mask": int(bool(r.get("seg"))),
             "dien_tich_mask_soi2": round(r["seg"]["dien_tich"], 2) if r.get("seg") else None,
             "goc_truc_vet_lech_soi_do": round(g["lech"], 1) if g else None, "mask_dai_rong": round(g["dai_rong"], 2) if g else None,
             "huong_van_lech_do_box": round(r["vung"]["lech_huong"], 1)}
        for m in M:
            h[f"z_{m}_box"] = z(r["video"], m, r["vung"].get(m))
            h[f"z_{m}_mask"] = z(r["video"], m, r["seg"].get(m)) if r.get("seg") else None
        h["_nen"] = {m: [z(r["video"], m, w.get(m)) for w in r["nen"]] for m in M}
        hang.append(h)
    cot_box = [k for k in hang[0] if k != "_nen"]
    # ---- từng vết
    theo_vet = defaultdict(list)
    for h in hang:
        theo_vet[h["vet"]].append(h)
    vet_rows = []
    for v, L in sorted(theo_vet.items()):
        d = {"vet": v, "muc": L[0]["muc"], "so_box": len(L), "so_anh": len({h["anh"] for h in L}), "so_video": len({h["video"] for h in L}),
             "so_mask": sum(h["co_mask"] for h in L), "rong_box_soi_tv": pct([h["rong_box_soi"] for h in L])[1], "dai_box_soi_tv": pct([h["dai_box_soi"] for h in L])[1],
             "goc_truc_vet_tv": pct([h["goc_truc_vet_lech_soi_do"] for h in L if (h["mask_dai_rong"] or 0) >= 2])[1]}
        for m in M:
            d[f"z_{m}_box_tv"] = pct([h[f"z_{m}_box"] for h in L])[1]
            d[f"z_{m}_mask_tv"] = pct([h[f"z_{m}_mask"] for h in L])[1]
        vet_rows.append(d)
    # ---- thống kê
    tk = []
    for m in M:
        bx = [h[f"z_{m}_box"] for h in hang]; mk = [h[f"z_{m}_mask"] for h in hang]
        nen = [x for h in hang for x in h["_nen"][m] if x is not None]
        vb = [d[f"z_{m}_box_tv"] for d in vet_rows]; vm = [d[f"z_{m}_mask_tv"] for d in vet_rows]
        a_b, a_m = auc([x for x in bx if x is not None], nen), auc([x for x in mk if x is not None], nen)
        chieu = ">" if np.nanmedian([x for x in mk if x is not None] or [0]) >= np.median(nen) else "<"
        p90n, p10n = np.percentile(nen, 90), np.percentile(nen, 10)
        vuot = lambda xs: round(100 * float(np.mean([(x > p90n) if chieu == ">" else (x < p10n) for x in xs if x is not None])), 0) if any(x is not None for x in xs) else None  # noqa: E731
        p = pct(bx); q = pct(mk); n_ = pct(nen); pv = pct(vb); qv = pct(vm)
        tk.append({"chi_tieu": TEN[m], "ma": m, "chieu_vet_so_nen": chieu,
                   "nen_p10": n_[0], "nen_p50": n_[1], "nen_p90": n_[2], "n_nen": n_[3],
                   "box_p10": p[0], "box_p50": p[1], "box_p90": p[2], "n_box": p[3], "auc_box": round(1 - a_b if chieu == "<" else a_b, 3), "box_vuot_nen_pct": vuot(bx),
                   "mask_p10": q[0], "mask_p50": q[1], "mask_p90": q[2], "n_mask": q[3], "auc_mask": round(1 - a_m if chieu == "<" else a_m, 3), "mask_vuot_nen_pct": vuot(mk),
                   "vet_box_p50": pv[1], "vet_mask_p50": qv[1], "vet_mask_dung_chieu_pct": round(100 * float(np.mean([(x > 0) if chieu == ">" else (x < 0) for x in vm if x is not None])), 0) if any(x is not None for x in vm) else None})
    gm = [h["goc_truc_vet_lech_soi_do"] for h in hang if (h["mask_dai_rong"] or 0) >= 2]
    gp = pct(gm)
    tk.append({"chi_tieu": "góc trục vết lệch sợi (độ, mask thuôn ≥ 2)", "ma": "goc_truc", "chieu_vet_so_nen": ">", "mask_p10": gp[0], "mask_p50": gp[1], "mask_p90": gp[2], "n_mask": gp[3],
               "mask_vuot_nen_pct": round(100 * float(np.mean(np.asarray(gm) > 10)), 0), "vet_mask_p50": pct([d["goc_truc_vet_tv"] for d in vet_rows])[1],
               "vet_mask_dung_chieu_pct": round(100 * float(np.mean([x > 10 for x in [d["goc_truc_vet_tv"] for d in vet_rows] if x is not None])), 0)})
    for k in ("rong_box_soi", "dai_box_soi", "dien_tich_mask_soi2"):
        p = pct([h[k] for h in hang]); tk.append({"chi_tieu": k, "ma": k, "box_p10": p[0], "box_p50": p[1], "box_p90": p[2], "n_box": p[3]})
    cot_tk = list(dict.fromkeys(k for t in tk for k in t))
    # ---- ghi
    for tenf, rows, cols in ((f"{ten.lower()}_tung_box.csv", hang, cot_box), (f"{ten.lower()}_tung_vet.csv", vet_rows, list(vet_rows[0])), (f"{ten.lower()}_thong_ke.csv", tk, cot_tk)):
        with open(out / tenf, "w", newline="", encoding="utf-8-sig") as f:
            w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore"); w.writeheader(); w.writerows(rows)
    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill
    wb = Workbook(); ws0 = wb.active; ws0.title = "cach_doc"
    for line in [f"Khảo sát ĐỦ lớp {lop} — Hydro (ALN-278, Andy Tin #1156) · sinh {datetime.now():%Y-%m-%d %H:%M} · scripts/bang_khao_sat_lop.py",
                 f"{len(hang)} box · {len({h['anh'] for h in hang})} ảnh · {len(vet_rows)} vết · {sum(h['co_mask'] for h in hang)} box có mask chuyên gia · {len(CH)} video",
                 "z = (giá trị − trung vị nền cùng video) ÷ MAD nền cùng video; nền = 6 cửa sổ cùng cỡ / box trên cáp lành, cách box > 2 sợi.",
                 "box = lõi box co 15 % ∩ dải cáp · mask = mask chuyên gia Hydro (đúng hình vết).",
                 "thong_ke: AUC vết ↔ nền theo chiều ghi ở cột chieu (0,5 = không tách · 1 = tách hẳn); vuot_nen_pct = % box ngoài p90 (hoặc p10) của nền.",
                 "vet_*_p50 = trung vị các vết (mỗi vết = trung vị các box) — đơn vị chống trùng khung (QĐ 227).",
                 "góc trục vết = trục PCA mask so hướng sợi tại chỗ (scripts/goc_truc_vet.py); chỉ mask dài / rộng ≥ 2.",
                 "Không train, không gold, 0 USD."]:
        ws0.append([line])
    for tenws, rows, cols in (("thong_ke", tk, cot_tk), ("tung_vet", vet_rows, list(vet_rows[0])), ("tung_box", hang, cot_box)):
        ws = wb.create_sheet(tenws); ws.append(cols)
        for c in ws[1]:
            c.font = Font(bold=True); c.fill = PatternFill("solid", fgColor="DDEBF7")
        for r in rows:
            ws.append([r.get(c) for c in cols])
        ws.freeze_panes = "B2"
    wb.move_sheet("thong_ke", offset=-wb.index(wb["thong_ke"]))
    wb.save(out / f"{ten.lower()}_hydro.xlsx")
    print(f"{lop}: {len(hang)} box · {len(vet_rows)} vết → {out}")
    for t in tk:
        print(t)


if __name__ == "__main__":
    main()
