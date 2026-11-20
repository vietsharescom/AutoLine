"""Khảo sát vết XƯỚC (LONG_SCRATCH) — Andy Tin #2504 (phiên 65, 2026-11-19).

Câu hỏi Andy: trang Y143 có nhiều xước dài mà máy chỉ "nghi ngờ" (độ sáng 2,1 / 4,9) — vì sao không dùng chiều dài + tính chất
khác; thống kê trên 1 cáp có bao nhiêu vết, cỡ, dài … để xác định ngưỡng phân loại.

Chỉ PHÂN TÍCH LẠI số đã lưu (RPT 0 USD, QĐ 338 / 339) — không đo lại ảnh, không đổi YAML / ngưỡng.
  Nguồn số đo vết : runs/ALN-EXP-140/vet_full.json (EXP-140 v0.5, cohort X140F 917 ảnh; đơn vị `dai` / `rong` = sợi, `dt` = sợi²)
  Nguồn box nháp  : runs/STAGE1/lo_X140F/nhap.json (box_id thứ tự trong frame = chỉ số `#i` của vet)
  Nhãn người      : runs/STAGE1/nhan_tich_luy/{OP04,X141}.json (Andy chấm; lỗi / chấp nhận / bỏ) — KHÔNG phải Gold
  Lô Y143         : runs/STAGE1/lo_Y143/may.json (box máy + vùng 3 vùng)

  python scripts/khao_sat_xuoc.py            → runs/STAGE1/khao_sat_xuoc/{khao_sat_xuoc.xlsx, tom_tat.json} + in bảng
"""
from __future__ import annotations

import json
import math
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
S1 = ROOT / "runs/STAGE1"
OUT = S1 / "khao_sat_xuoc"
LOP = "LONG_SCRATCH"
LO_NHAN = ("OP04", "X141")
# đặc tính box = giá trị lớn nhất các vết trong box (như luật 3 vùng); `tong_dai` = tổng; `thon` = dai / rong
DT = ("dai", "tong_dai", "rong", "rong_p90", "dt", "thon", "sang", "d_canh", "d_L_p90", "d_L_tb", "toi", "v_coh", "n_vet")


def _j(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def dac_tinh(vs: list[dict]) -> dict:
    if not vs:
        return {}
    o = {k: max(float(v.get(k) or 0) for v in vs) for k in ("dai", "rong", "rong_p90", "dt", "sang", "d_canh", "d_L_p90", "d_L_tb", "toi", "v_coh",
                                                            "d_nham", "v_lech_huong", "d_ti_sang", "d_dai_toi")}   # 4 cuối: Andy Tin #2612 (bảng ① đủ chỉ tiêu)
    o["tong_dai"] = sum(float(v.get("dai") or 0) for v in vs)
    big = max(vs, key=lambda v: float(v.get("dai") or 0))
    o["thon"] = float(big.get("dai") or 0) / max(float(big.get("rong") or 0), 1e-3)
    o["n_vet"] = len(vs)
    return o


def auc(pos: list[float], neg: list[float]) -> float:
    """AUC Mann–Whitney (0,5 = không tách; > 0,5 = lỗi có giá trị LỚN hơn)."""
    if not pos or not neg:
        return float("nan")
    s = 0.0
    for p in pos:
        for n in neg:
            s += 1.0 if p > n else 0.5 if p == n else 0.0
    return s / (len(pos) * len(neg))


def _iou(a, b):
    ax0, ay0, ax1, ay1 = a
    bx0, by0, bx1, by1 = b
    iw, ih = max(0, min(ax1, bx1) - max(ax0, bx0)), max(0, min(ay1, by1) - max(ay0, by0))
    u = (ax1 - ax0) * (ay1 - ay0) + (bx1 - bx0) * (by1 - by0) - iw * ih
    return iw * ih / u if u > 0 else 0.0


def _sha(p: Path) -> str:
    import hashlib
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def kiem_dau_vao() -> list[dict]:
    """Andy Tin #2535 — KIỂM ĐẦU VÀO trước khi tính (AIMS §13.2 D6 · CA-052): danh sách ảnh khớp sha registry
    (configs/data_sources.yaml) · số đo vet_full được đo trên ĐÚNG tệp box nháp hiện tại (nhap_sha256) · kho nhãn chấm
    trên đúng danh sách lô. Trả bảng {muc, tep, ky_vong, thuc_te, dat}; nap() dừng nếu có mục không đạt."""
    import yaml
    reg = {s["id"]: s for s in yaml.safe_load((ROOT / "configs/data_sources.yaml").read_text(encoding="utf-8"))["bo_nhan"]}
    vf = _j(ROOT / "runs/ALN-EXP-140/vet_full.json")
    rows = []

    def them(muc, tep, ky_vong, thuc_te):
        rows.append({"muc": muc, "tep": str(tep), "ky_vong": (ky_vong or "")[:12], "thuc_te": (thuc_te or "")[:12],
                     "dat": bool(ky_vong) and ky_vong == thuc_te})

    # RPT-056 §J dòng 7 (phiên 66): sha danh sách ↔ registry dùng CHUNG ho_so_dau_vao.kiem_sha (một hàm cho mọi khảo sát)
    sys.path.insert(0, str(ROOT / "scripts"))
    import ho_so_dau_vao as H
    k = H.kiem_sha("cohort_x140f", H.doc_reg())
    them("Danh sách ảnh cohort X140F ↔ registry CA-LV-c140f", ROOT / k["tep"], k["ky_vong"], k["thuc_te"])
    p = S1 / "lo_X140F/nhap.json"
    them("Số đo vet_full đo trên đúng box nháp hiện tại", p, vf.get("nhap_sha256"), _sha(p))
    for lo, rid in (("OP04", "lo_op04"), ("X141", "pilot_x141")):
        L = _j(S1 / "nhan_tich_luy" / f"{lo}.json")
        p = ROOT / reg[rid]["danh_sach"]
        them(f"Nhãn Andy {lo} chấm trên đúng danh sách lô", p, L.get("danh_sach_sha256"), _sha(p))
    return rows


def nap(kiem: bool = True):
    if kiem:
        sai = [r for r in kiem_dau_vao() if not r["dat"]]
        if sai:
            raise RuntimeError("ĐẦU VÀO KHÔNG KHỚP — dừng, không tính: " + "; ".join(f"{r['muc']} ({r['ky_vong']} ≠ {r['thuc_te']})" for r in sai))
    vf = _j(ROOT / "runs/ALN-EXP-140/vet_full.json")
    VET = defaultdict(list)
    for r in vf["vet"]:
        VET[r["box"]].append(r)
    nh = _j(S1 / "lo_X140F/nhap.json")
    BOX = defaultdict(list)
    for b in nh["box"]:
        BOX[b["frame"]].append(b["points"])
    ds = _j(S1 / "lo_X140F/danh_sach.json")["anh"]
    stem2ma = {a["stem"]: a["ma"] for a in ds}
    return vf, VET, BOX, ds, stem2ma


def loai_cap(ma: str, lo: str = "X140F", cache={}):
    """Loại cáp theo bề rộng mask dải cáp `runs/STAGE1/lo_<lo>/dai_cap/mask/<ma>.png` (cùng luật stage1_trang.py ·
    stage1_nhap.yaml loai_cap). Không có mask → None (không đoán)."""
    if (lo, ma) in cache:
        return cache[(lo, ma)]
    import cv2
    import yaml
    if "lc" not in cache:
        cache["lc"] = yaml.safe_load((ROOT / "configs/stage1_nhap.yaml").read_text(encoding="utf-8"))["gop_vet_dai"]["loai_cap"]
    q = S1 / f"lo_{lo}/dai_cap/mask" / f"{ma}.png"
    m = cv2.imread(str(q), 0) if q.exists() else None
    if m is None or not (m > 0).any():
        # ALN-372 (phiên 67): trước đây không có mask → rong 0 → rơi vào dải đầu (cáp C) — ảnh lô khác (OP04 …) bị gọi C sai
        cache[(lo, ma)] = None
        return None
    rong = int((m > 0).any(0).sum())
    cache[(lo, ma)] = next((r["loai"] for r in cache["lc"] if r["dai_min"] <= rong < r["dai_max"]), None)
    return cache[(lo, ma)]


def nhan_box(lop: str = LOP) -> list[dict]:
    """Box có nhãn người (LO_NHAN) của `lop` → vết dài nhất trong box với ĐỦ trường đo của vet_full + loi (True/False) + muc.
    Khớp box nhãn ↔ box nháp X140F bằng IoU ≥ 0,3 (như main()). Dùng cho notebook notebooks/chi_tieu_xuoc.ipynb."""
    vf, VET, BOX, ds, stem2ma = nap()
    out = []
    for lo in LO_NHAN:
        L = _j(S1 / "nhan_tich_luy" / f"{lo}.json")
        dsl = {a["ma"]: a for a in _j(S1 / f"lo_{lo}/danh_sach.json")["anh"]}
        for a in L["anh"]:
            if not a.get("du"):
                continue
            fx = stem2ma.get(dsl[a["ma"]].get("stem") or Path(dsl[a["ma"]]["path"]).stem)
            if fx is None:
                continue
            cand = BOX.get(fx, [])
            items = [(n["box"], n["muc"], n["lop"]) for n in a["nhan"] if n.get("nguon") == "RF_DETR"]
            items += [(m["box"], "bo", m.get("lop_may")) for m in a["am"]]
            for b, muc, l in items:
                if l != lop:
                    continue
                x, y, w, h = b
                bx = (x, y, x + w, y + h)
                i = max(range(len(cand)), key=lambda j: _iou(bx, cand[j]), default=None)
                if i is None or _iou(bx, cand[i]) < 0.3:
                    continue
                vs = VET.get(f"{fx}#{i}", [])
                if vs:
                    big = max(vs, key=lambda v: float(v.get("dai") or 0))
                    out.append({**big, "lo": lo, "ma_nhan": a["ma"], "cap": a.get("cap"), "muc": muc, "loi": muc == "loi"})
    return out


# ---- ALN-372 (phiên 67): khảo sát lại qua cổng mới — mọi kho nhãn người có số đo cùng phương pháp (EXP-140 v0.5)
KHO_V2 = {   # kho → (lô số đo, tệp số đo, id registry, chuẩn chấm — nghĩa "lỗi" KHÁC nhau giữa các kho, báo riêng)
    "OP04": ("X140F", "runs/ALN-EXP-140/vet_full.json", "lo_op04", "S1 · 3 vùng: lỗi ↔ chấp nhận"),
    "X141": ("X140F", "runs/ALN-EXP-140/vet_full.json", "pilot_x141", "S1 · 3 vùng: lỗi ↔ chấp nhận"),
    "X113V1": ("X113V1", "runs/ALN-EXP-140/vet_X113V1.json", "stage0_lo1", "S0 lô 1 · chuẩn vết: giữ ↔ bỏ"),
    "X113V2": ("X113V2", "runs/ALN-EXP-140/vet_X113V2.json", "stage0_lo2", "S0 lô 2 · chuẩn thư mục khách: giữ ↔ bỏ"),
}
# GE20 (vẽ mù) KHÔNG nạp: tập đánh giá / vẽ mù không vào hiệu chỉnh ngưỡng (CLAUDE.md §5, QĐ 383) + chưa có số đo vết.


def kiem_dau_vao_v2() -> list[dict]:
    """Kiểm đầu vào cho MỌI kho của KHO_V2: danh sách lô ↔ registry · kho chấm trên đúng danh sách · số đo đo trên đúng box nháp."""
    import ho_so_dau_vao as H
    reg = H.doc_reg()
    rows = [r for r in kiem_dau_vao() if not r["muc"].startswith("Nhãn Andy")]
    da_vet = set()
    for kho, (lo, tep_vet, rid, _) in KHO_V2.items():
        k = H.kiem_sha(rid, reg)
        rows.append({"muc": f"Danh sách lô {kho} ↔ registry {rid}", "tep": k["tep"], "ky_vong": (k["ky_vong"] or "")[:12],
                     "thuc_te": (k["thuc_te"] or "")[:12], "dat": k["dat"]})
        L = _j(S1 / "nhan_tich_luy" / f"{kho}.json")
        p = ROOT / reg[rid]["danh_sach"]
        rows.append({"muc": f"Kho nhãn {kho} chấm trên đúng danh sách lô", "tep": str(p), "ky_vong": (L.get("danh_sach_sha256") or "")[:12],
                     "thuc_te": _sha(p)[:12], "dat": L.get("danh_sach_sha256") == _sha(p)})
        if tep_vet not in da_vet and lo != "X140F":
            da_vet.add(tep_vet)
            v, p = _j(ROOT / tep_vet), S1 / f"lo_{lo}/nhap.json"
            rows.append({"muc": f"Số đo {Path(tep_vet).name} đo trên đúng box nháp lô {lo}", "tep": str(p),
                         "ky_vong": (v.get("nhap_sha256") or "")[:12], "thuc_te": _sha(p)[:12], "dat": v.get("nhap_sha256") == _sha(p)})
    return rows


def nhan_box_tat_ca(lop: str = LOP, kiem: bool = True) -> list[dict]:
    """Box người xác nhận của `lop` ở MỌI kho KHO_V2 (chỉ ảnh `du` — đã chấm xong) → đặc tính box (dac_tinh: lớn nhất các vết)
    + kho · chuẩn · cáp · loi. Ghép box kho ↔ box nháp: chỉ số `-p<i>` của id (= thứ tự box nháp trong khung, như lô Y143);
    kiểm lại bằng IoU ≥ 0,3 khi Andy không sửa box. Box Andy vẽ thêm (NGUOI_VE) không có số đo → bỏ, đếm vào `bo_qua`."""
    if kiem:
        sai = [r for r in kiem_dau_vao_v2() if not r["dat"]]
        if sai:
            raise RuntimeError("ĐẦU VÀO KHÔNG KHỚP — dừng: " + "; ".join(f"{r['muc']} ({r['ky_vong']} ≠ {r['thuc_te']})" for r in sai))
    vf_cache, out, bo_qua = {}, [], Counter()
    _, VET_F, BOX_F, ds_f, stem2ma = nap(kiem=False)
    for kho, (lo, tep_vet, rid, chuan) in KHO_V2.items():
        if lo == "X140F":
            VET, BOX = VET_F, BOX_F
        else:
            if tep_vet not in vf_cache:
                VET = defaultdict(list)
                for r in _j(ROOT / tep_vet)["vet"]:
                    VET[r["box"]].append(r)
                BOX = defaultdict(list)
                for b in _j(S1 / f"lo_{lo}/nhap.json")["box"]:
                    BOX[b["frame"]].append(b["points"])
                vf_cache[tep_vet] = (VET, BOX)
            VET, BOX = vf_cache[tep_vet]
        L = _j(S1 / "nhan_tich_luy" / f"{kho}.json")
        dsl = {a["ma"]: a for a in _j(S1 / f"lo_{kho}/danh_sach.json")["anh"]}
        for a in L["anh"]:
            if not a.get("du"):
                bo_qua["anh_chua_cham_xong"] += 1
                continue
            d = dsl[a["ma"]]
            fx = stem2ma.get(d.get("stem") or Path(d["path"]).stem) if lo == "X140F" else a["ma"]
            if fx is None:
                bo_qua["khong_trong_lo_so_do"] += 1
                continue
            cap = a.get("cap") or d.get("cap") or loai_cap(a["ma"], kho)
            items = [(n, n["muc"] == "loi", n["lop"], n.get("nguon")) for n in a["nhan"]]
            items += [(m, False, m.get("lop_may"), m.get("nguon") or "RF_DETR") for m in a["am"]]
            for n, loi, l, nguon in items:
                if l != lop:
                    continue
                if nguon != "RF_DETR":
                    bo_qua[f"nguon_{nguon}"] += 1
                    continue
                x, y, w, h = n["box"]
                bx = (x, y, x + w, y + h)
                cand = BOX.get(fx, [])
                if lo == "X140F":                         # id lô OP04 / X141 không trỏ thẳng box X140F → ghép IoU (như nhan_box)
                    i = max(range(len(cand)), key=lambda j: _iou(bx, cand[j]), default=None)
                    if i is None or _iou(bx, cand[i]) < 0.3:
                        bo_qua["khong_ghep_duoc"] += 1
                        continue
                else:
                    i = int(str(n["id"]).rsplit("-p", 1)[1])
                    if i >= len(cand) or (not n.get("sua_box") and _iou(bx, cand[i]) < 0.3):
                        bo_qua["id_khong_khop_box_nhap"] += 1
                        continue
                f = dac_tinh(VET.get(f"{fx}#{i}", []))
                if not f:
                    bo_qua["box_khong_co_vet_do"] += 1
                    continue
                muc = n.get("muc") or "bo"
                out.append({"kho": kho, "chuan": chuan, "ma": a["ma"], "video": a.get("video"), "thu_muc": a.get("thu_muc"),
                            "cap": cap, "id": n.get("id"), "muc": muc, "loi": loi, "path": a.get("path") or d.get("path"),
                            "box": list(n["box"]), "lo_do": lo, "ma_do": fx, "box_do": f"{fx}#{i}",   # trỏ số đo / mask vết (dac_trung_canh)
                            **f})       # path + box (x, y, w, h): notebook cắt ảnh xem từng vùng
    nhan_box_tat_ca.bo_qua = dict(bo_qua)
    return out


def q(xs, p):
    return float(np.percentile(xs, p)) if xs else float("nan")


def main():
    vf, VET, BOX, ds, stem2ma = nap()
    OUT.mkdir(parents=True, exist_ok=True)

    # ---- A. cohort X140F: xước trên MỖI CÁP (ảnh) — đếm + cỡ, theo thư mục good / anomaly + loại cáp
    anh_rows = []
    vet_x = defaultdict(list)                       # ma → vets LONG_SCRATCH
    for r in vf["vet"]:
        if r.get("lop") == LOP:
            vet_x[r["ma"]].append(r)
    for a in ds:
        vs = vet_x.get(a["ma"], [])
        d = [float(v["dai"]) for v in vs]
        anh_rows.append({"ma": a["ma"], "video": a["run"], "thu_muc": a["thu_muc"], "cap": loai_cap(a["ma"]),
                         "n_xuoc": len(vs), "n_dai_ge3": sum(x >= 3 for x in d), "n_dai_ge5": sum(x >= 5 for x in d),
                         "dai_max": max(d, default=0.0), "tong_dai": sum(d), "rong_max": max((float(v["rong"]) for v in vs), default=0.0),
                         "sang_max": max((float(v["sang"]) for v in vs), default=0.0)})

    # ---- B. nhãn người: đặc tính box ↔ lỗi / không lỗi (chấp nhận + bỏ)
    mau = []
    for lo in LO_NHAN:
        L = _j(S1 / "nhan_tich_luy" / f"{lo}.json")
        dsl = {a["ma"]: a for a in _j(S1 / f"lo_{lo}/danh_sach.json")["anh"]}
        for a in L["anh"]:
            if not a.get("du"):
                continue
            stem = dsl[a["ma"]].get("stem") or Path(dsl[a["ma"]]["path"]).stem
            fx = stem2ma.get(stem)
            if fx is None:
                continue
            cand = BOX.get(fx, [])
            items = [(n, n["muc"] == "loi", n["lop"]) for n in a["nhan"] if n.get("nguon") == "RF_DETR"]
            items += [({"box": m["box"], "id": m["id"]}, False, m.get("lop_may")) for m in a["am"] if m.get("nguon", "RF_DETR") == "RF_DETR"]
            for n, loi, lop in items:
                if lop != LOP:
                    continue
                x, y, w, h = n["box"]
                bx = (x, y, x + w, y + h)
                best = max(range(len(cand)), key=lambda i: _iou(bx, cand[i]), default=None)
                if best is None or _iou(bx, cand[best]) < 0.3:
                    continue
                f = dac_tinh(VET.get(f"{fx}#{best}", []))
                if not f:
                    continue
                mau.append({"lo": lo, "ma": a["ma"], "id": n.get("id"), "video": a.get("video"), "cap": a.get("cap"),
                            "muc": "loi" if loi else ("bo" if "muc" not in n else "chap_nhan"), "loi": loi, **f})

    pos = [m for m in mau if m["loi"]]
    neg = [m for m in mau if not m["loi"]]
    bang_auc = []
    for k in DT:
        p_, n_ = [m[k] for m in pos], [m[k] for m in neg]
        bang_auc.append({"dac_tinh": k, "AUC": round(auc(p_, n_), 3), "loi_trung_vi": round(q(p_, 50), 2),
                         "khong_loi_trung_vi": round(q(n_, 50), 2), "loi_p25": round(q(p_, 25), 2), "khong_loi_p75": round(q(n_, 75), 2)})
    bang_auc.sort(key=lambda r: -abs(r["AUC"] - 0.5))

    # ---- C. Y143: box xước + đặc tính + vùng máy
    may = _j(S1 / "lo_Y143/may.json")
    y143 = []
    for b in may["box"]:
        if b["lop_may"] != LOP:
            continue
        i = int(b["id"].rsplit("-p", 1)[1])
        f = dac_tinh(VET.get(f"{b['ma_goc']}#{i}", []))
        y143.append({"id": b["id"], "anh": b["anh"], "video": b["video"], "thu_muc": b["thu_muc"], "cap": b["cap"],
                     "vung_may": b["vung_ba"], **{k: (round(v, 2) if isinstance(v, float) else v) for k, v in f.items()}})

    # ---- D. thử luật dài: trong nhãn, vết dài ≥ t sợi → tỉ lệ lỗi
    thu_dai = []
    for t in (2, 3, 4, 5, 6, 8, 10):
        g = [m for m in mau if m["dai"] >= t]
        thu_dai.append({"dai_ge_soi": t, "n": len(g), "loi": sum(m["loi"] for m in g),
                        "ti_le_loi": round(sum(m["loi"] for m in g) / len(g), 2) if g else None,
                        "loi_bi_bo_lot_duoi": sum(m["loi"] for m in mau if m["dai"] < t)})

    tom = {"nguon": {"vet": "runs/ALN-EXP-140/vet_full.json", "vet_sha256": vf.get("do_sha256"), "nhan": list(LO_NHAN)},
           "don_vi": "dai / rong = sợi (bề rộng 1 sợi cáp: A 69,3 px · B 56 · C 43,6); dt = sợi²; sang = L* vết − vành",
           "nhan_n": {"loi": len(pos), "khong_loi": len(neg), "theo_muc": dict(Counter(m["muc"] for m in mau))},
           "auc": bang_auc, "thu_dai": thu_dai,
           "cohort_moi_cap": {}, "y143_vung": dict(Counter(r["vung_may"] for r in y143))}
    for (tm, cap), g in sorted(_nhom(anh_rows).items(), key=lambda kv: str(kv[0])):
        n = [r["n_xuoc"] for r in g]
        dm = [r["dai_max"] for r in g if r["n_xuoc"]]
        tom["cohort_moi_cap"][f"{tm}|{cap}"] = {"anh": len(g), "xuoc_tb_moi_anh": round(float(np.mean(n)), 1),
                                                 "xuoc_p50": q(n, 50), "xuoc_p90": q(n, 90),
                                                 "anh_co_vet_dai_ge5": sum(r["n_dai_ge5"] > 0 for r in g),
                                                 "dai_max_p50": round(q(dm, 50), 2), "dai_max_p90": round(q(dm, 90), 2)}
    (OUT / "tom_tat.json").write_text(json.dumps(tom, ensure_ascii=False, indent=1), encoding="utf-8")

    import pandas as pd
    with pd.ExcelWriter(OUT / "khao_sat_xuoc.xlsx") as xw:
        pd.DataFrame(bang_auc).to_excel(xw, "1_AUC_dac_tinh", index=False)
        pd.DataFrame(thu_dai).to_excel(xw, "2_thu_luat_dai", index=False)
        pd.DataFrame(mau).to_excel(xw, "3_box_nhan_nguoi", index=False)
        pd.DataFrame(y143).to_excel(xw, "4_Y143_box_xuoc", index=False)
        pd.DataFrame(anh_rows).to_excel(xw, "5_cohort_moi_cap", index=False)
        pd.DataFrame([{"nhom": k, **v} for k, v in tom["cohort_moi_cap"].items()]).to_excel(xw, "6_tong_cohort", index=False)
    print(json.dumps({k: tom[k] for k in ("nhan_n", "auc", "thu_dai", "cohort_moi_cap", "y143_vung")}, ensure_ascii=False, indent=1))
    return 0


def _nhom(rows):
    g = defaultdict(list)
    for r in rows:
        g[(r["thu_muc"], r["cap"])].append(r)
    return g


if __name__ == "__main__":
    sys.exit(main())
