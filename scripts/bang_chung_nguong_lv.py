"""Andy Tin #2231 / #2232: DT15 (ngưỡng 'là lỗi' LineVue) phải hiện ĐỦ bằng chứng, không chỉ 1 con số.

Gom số ĐÃ CÓ (0 USD, không đo mới) → configs/ref018_v3/nguong_la_loi_bang_chung.yaml (Sổ V3 sinh DT15 từ đây + chuan_v02_khoa.yaml):
  1 bước "khác nền": chỉ tiêu tách vết ↔ nền tốt nhất mỗi lớp LineVue (configs/ref018_v3/ma_tran_chuan.yaml)
  2 bước "lớp gì": bộ gọi lớp v0.5 (runs/ALN-EXP-140/goi_lop_full.json) = DINOv2 + 17 chỉ tiêu Sổ
  3 bước "là lỗi": mọi chỉ tiêu đã thử — AUC mức ẢNH theo thư mục khách (runs/ALN-EXP-140/nguong_v5.xlsx, 917 ảnh)
     + AUC mức BOX theo Andy giữ ↔ bỏ (vet_X113V1/V2.json × verify_ket_qua.json lô 1 / lô 2) → vì sao chọn cạnh
  4 theo loại cáp LineVue (A / B / C — EXP-044) × số ảnh good / anomaly (vet_full.json)
    python scripts/bang_chung_nguong_lv.py
"""
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
import yaml

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "configs/ref018_v3/nguong_la_loi_bang_chung.yaml"
R140 = ROOT / "runs/ALN-EXP-140"
CAP = {"A": ["inspection_04", "inspection_05", "inspection_15", "inspection_19", "inspection_20", "inspection_22", "inspection_29",
             "inspection_40", "inspection_46", "inspection_47", "inspection_49"],
       "B": ["old_old_video_2", "old_old_video_3", "old_old_video_4"], "C": ["old_old_video_1"]}   # EXP-044 / EXP-122 §2 (~69 · 56 · 44 px / sợi)
TEN = {"d_canh": "năng lượng cạnh − vành", "d_nham": "độ nhám − vành", "d_L_p10": "tối nhất (ΔL* p10)", "d_ti_toi": "tỉ lệ pixel tối − vành",
       "d_ti_sang": "tỉ lệ pixel sáng − vành", "d_L_tb": "ΔL* trung bình", "d_L_p90": "sáng nhất (ΔL* p90)", "d_C": "độ màu C* − vành",
       "d_coh": "structure tensor: coh − vành", "d_lech_huong": "structure tensor: lệch hướng − vành", "d_cham": "chấm", "d_dai_toi": "dải tối",
       "d_rong_dai": "rộng dải", "rong_p90": "bề rộng p90 (sợi)", "rong": "bề rộng trung vị (sợi)", "dt": "diện tích (sợi²)", "dai": "chiều dài (sợi)"}


def auc(p, n):
    p, n = np.asarray(p, float), np.asarray(n, float)
    if len(p) == 0 or len(n) == 0:
        return None
    return float(np.mean([(x > y) + 0.5 * (x == y) for x in p for y in n]))


def muc_box():
    out = {}
    for lo in ("V1", "V2"):
        v = json.loads((R140 / f"vet_X113{lo}.json").read_text(encoding="utf-8"))["vet"]
        k = json.loads((ROOT / f"runs/ALN-EXP-113/verify_{lo.lower()}/verify_ket_qua.json").read_text(encoding="utf-8"))["roi"]
        qd = {p["id"]: p.get("qd") for r in k.values() for p in r["de_xuat"]}
        box = defaultdict(lambda: defaultdict(lambda: -1e9))
        for e in v:
            for f in TEN:
                if e.get(f) is not None:
                    box[e["box"]][f] = max(box[e["box"]][f], abs(e[f]) if f.startswith("d_") and f not in ("d_canh", "d_nham") else e[f])
        nhan = {b: qd.get(f"{b.split('#')[0]}-p{b.split('#')[1]}") for b in box}
        giu = [b for b, q in nhan.items() if q == "giu"]
        bo = [b for b, q in nhan.items() if q == "bo"]
        out[lo] = {"n_giu": len(giu), "n_bo": len(bo),
                   "auc": {f: (round(a, 3) if (a := auc([box[b][f] for b in giu if box[b][f] > -1e8], [box[b][f] for b in bo if box[b][f] > -1e8])) is not None else None)
                           for f in TEN}}
    return out


def muc_anh():
    import openpyxl
    ws = openpyxl.load_workbook(R140 / "nguong_v5.xlsx", read_only=True)["nguong"]
    rows = list(ws.iter_rows(values_only=True))
    h = rows[0]
    out = defaultdict(dict)
    for r in rows[1:]:
        d = dict(zip(h, r))
        out[d["lop"]][d["ts"]] = round(float(d["auc_anh"]), 3) if d["auc_anh"] is not None else None
    return dict(out)


def main():
    mt = yaml.safe_load((ROOT / "configs/ref018_v3/ma_tran_chuan.yaml").read_text(encoding="utf-8"))
    ten_ct = {c["ma"]: c["ten"] for g in mt["nhom"] for c in g["chi_tieu"]}
    khac_nen = {}
    for c in mt["cot"]:
        if c["nguon"] != "LineVue":
            continue
        tot = sorted([(o["auc"], k, o) for k, o in c["o"].items() if isinstance(o, dict) and o.get("auc") is not None], key=lambda t: -t[0])[:4]
        khac_nen[c["node"]] = {"n_vet": c["n_vet"], "top": [{"chi_tieu": f"{k} — {ten_ct.get(k, k)}", "auc_vet_nen": round(a, 3), "chieu": o.get("chieu"),
                                                             "dung_tach_nen": bool(o.get("tach_nen"))} for a, k, o in tot]}
    gl = json.loads((R140 / "goi_lop_full.json").read_text(encoding="utf-8"))
    vf = json.loads((R140 / "vet_full.json").read_text(encoding="utf-8"))
    dem = Counter((a["video"], a["thu_muc"]) for a in vf["anh"])
    cap = {k: {"video": len(vs), "anh_good": sum(dem[(v, "good")] for v in vs), "anh_anomaly": sum(dem[(v, "anomaly")] for v in vs)} for k, vs in CAP.items()}
    box = muc_box()
    anh = muc_anh()
    bang3 = []
    for f, ten in TEN.items():
        bang3.append({"chi_tieu": f"{f} — {ten}", "auc_box_lo2": box["V2"]["auc"].get(f), "auc_box_lo1": box["V1"]["auc"].get(f)})
    bang3.sort(key=lambda r: -(r["auc_box_lo2"] or 0))
    kq = {"nguon": "scripts/bang_chung_nguong_lv.py (Andy Tin #2231 / #2232) — gom số đã có, 0 USD; Sổ V3 DT15 sinh từ tệp này + configs/chuan_v02_khoa.yaml",
          "buoc_1_khac_nen": {"nguon": "configs/ref018_v3/ma_tran_chuan.yaml (cột LineVue)", "theo_lop": khac_nen},
          "buoc_2_lop_gi": {"nguon": "runs/ALN-EXP-140/goi_lop_full.json (EXP-138 C3_BOX)", "n_box_hoc": gl["n_box"], "lop": gl["lop"],
                            "n_dac_trung": gl["n_dac_trung"], "gom": "DINOv2-small (384) + 17 chỉ tiêu Sổ V3 (sáng / tối · màu · nhám · cạnh · coh · lệch hướng · chấm · dải tối …)",
                            "cau_hinh": gl["cau_hinh"], "do_dung": "tên lớp máy ~70 % đúng (lô 1, 94 box) — người kiểm tên (chuan_v02_khoa han_che)"},
          "buoc_3_la_loi": {"chon": "d_canh ≥ 88 (QĐ 372) — AUC box lô 2 cao nhất; luật 2 chỉ tiêu (cạnh ≥ 120 hoặc nhám ≥ 10) khớp 94 / 118 ≈ cạnh một mình 91 / 118 (RPT-049 §7) → giữ 1 chỉ tiêu vì chỉ có 118 box nhãn",
                            "nhan_box": {"lo2": f"{box['V2']['n_giu']} giữ / {box['V2']['n_bo']} bỏ (chuẩn khách, ngưỡng chọn trên lô này → lạc quan)",
                                         "lo1": f"{box['V1']['n_giu']} giữ / {box['V1']['n_bo']} bỏ (chuẩn vết cũ)"},
                            "muc_box": bang3, "muc_box_ghi_chu": "AUC Andy giữ ↔ bỏ trên giá trị lớn nhất mỗi box (chỉ tiêu ΔL* / tỉ lệ lấy |giá trị|, không theo chiều) — RPT-049 §7 tính theo chiều: tối nhất 0,76 · tỉ lệ tối 0,74",
                            "muc_anh_thu_muc_khach": anh,
                            "khong_dung": {"structure tensor (coh · lệch hướng)": "không tách vùng abrasion đúng / sai (QĐ 372 hạn chế); Hydro: coh đổi chiều theo cáp (QĐ 298)",
                                           "cỡ (rộng / diện tích / dài)": "mức box không nằm nhóm đầu; luật cỡ QĐ 369 chỉ bắt 5 / 32 box Andy giữ (RPT-049 §7) → chỉ còn thông tin",
                                           "thư mục khách mức ảnh": "scratch / abrasion AUC ≈ 0,4–0,6 mọi chỉ tiêu (không tách); deposit ≈ 0,74 (RPT-049 §6, RPT-052)"}},
          "theo_cap_linevue": {"cap": cap, "ghi_chu": "cáp B / C chỉ có ảnh good → chưa đặt được ngưỡng lỗi riêng theo cáp; hiện chuẩn hoá cỡ theo bề rộng sợi (EXP-044)"}}
    OUT.write_text("# SINH MÁY — không sửa tay. " + kq["nguon"] + "\n" + yaml.safe_dump(kq, allow_unicode=True, sort_keys=False, width=200), encoding="utf-8")
    print("ghi", OUT.relative_to(ROOT))
    for r in bang3[:8]:
        print(" ", r)
    return 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
