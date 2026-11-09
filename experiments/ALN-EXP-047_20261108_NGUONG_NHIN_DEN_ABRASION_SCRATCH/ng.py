"""ALN-EXP-047 v0.6 (QĐ 181 / 182) — Visual Defect Ontology v0: bước kiem_ke + do. 0 USD, không GPU, không GPT, không train.

    python scripts/run_exp.py ALN-EXP-047 -- python experiments/ALN-EXP-047_20261108_NGUONG_NHIN_DEN_ABRASION_SCRATCH/ng.py --buoc kiem_ke
    ... --buoc do

Phần thuần (do_o · loc_dev · nhom_cua) có test: tests/test_nguong_nhin.py — không đọc tệp.
Bước trang / anh_xa / chon / nhanh_d / do_may / kiem_q4: viết sau (README §2.5), test kèm.

Vùng đo (QĐ 181 Q1): box máy CHỈ để tìm đốm; số đo trên cửa sổ cố định theo bề rộng sợi tại tâm đốm, xoay theo trục sợi.
Mọi mức số dưới đây là GIẢ THUYẾT CHỌN TAY (README §2.4) — không phải chuẩn đã xác nhận.
"""
import argparse
import hashlib
import json
import math
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
RUNS = ROOT / "runs" / "ALN-EXP-047"
ANH = ROOT / "data" / "raw" / "linevue"

K_MAD = 3.0          # đốm = điểm lệch nền > k MAD (chọn tay; báo thêm 2,5 / 4 ở bước sau)
CUA_SOI = 1.0        # cửa sổ đo 1 × 1 sợi (chọn tay; độ nhạy 0,5 / 2 ở bước sau)
VANH_SOI = 0.5       # vành nền 0,5 sợi quanh cửa sổ / quanh box
NEN_MIN = 50         # điểm nền tối thiểu
DOM_KHAC_MIN = 10    # đốm khác ≥ 10 px trong vành nền → loại khỏi nền (không cắt đuôi nhiễu thường)
MEP_SOI = 0.25       # dải sát đốm để tìm mép ngược sáng / tối
MEP_MIN = 5          # ≥ 5 px mép ngược → co_mep_nguoc
NHOM = {"a": {"mold", "den_chua_dinh_nghia", "khe_bui", "vet_doc_bien"},
        "b": {"abrasion_nhe", "abrasion", "phan_sang"},
        "c": {"nho_duoi_nguong"}}
CHIEU = {"a": "toi", "b": "sang", "c": "hai"}


# ============================================================ phần thuần (có test, không đọc tệp)
def nhom_cua(the, ma_n):
    """Nhóm EXP-047 của một ô theo thẻ ghi chú + mã N (README §2.2). Một ô có thể thuộc nhiều nhóm."""
    t = set(the or [])
    out = [g for g, s in NHOM.items() if t & s or (g == "a" and ma_n == "N01")]
    return sorted(out)


def loc_dev(o, cam_ma, du_train):
    """Dev = ô bộ pilot / l01, mã ảnh không cấm, leak_guard cho train. Q4 → chỉ kiểm 1 lần (không chọn). Trả (dev, ngoài + lý do)."""
    dev, ngoai = [], []
    for x in o:
        if x["bo"] == "q4":
            ngoai.append({**x, "ly_do": "bo_q4_chi_kiem"})
        elif x["ma"] in cam_ma:
            ngoai.append({**x, "ly_do": "cam_ma"})
        elif du_train.get(x["ma"]) != "train_eligible":
            ngoai.append({**x, "ly_do": f"leak_guard: {du_train.get(x['ma'], 'khong_ro')}"})
        else:
            dev.append(x)
    return dev, ngoai


def _mad(v):
    m = float(np.median(v))
    return m, float(np.median(np.abs(v - m)))


def _khung(shape, box, le):
    x0, y0 = max(0, int(math.floor(box[0] - le))), max(0, int(math.floor(box[1] - le)))
    x1, y1 = min(shape[1], int(math.ceil(box[0] + box[2] + le)) + 1), min(shape[0], int(math.ceil(box[1] + box[3] + le)) + 1)
    return x0, y0, x1, y1


def do_o(xam, mask, box, soi, goc, chieu):
    """Số đo T1 của MỘT box (README §2.4). xam = ảnh xám float · mask = dải cáp bool · box = xywh · soi = bề rộng sợi (px)
    · goc = góc sợi so trục dọc ảnh (độ, quy ước be_rong_soi.goc_soi) · chieu = toi | sang | hai. Không đo được → {"khong_do_duoc": lý do}."""
    from scipy import ndimage as ndi
    if soi is None or not soi > 0:
        return {"khong_do_duoc": "khong_soi"}
    if goc is None:
        return {"khong_do_duoc": "khong_goc"}
    le = (CUA_SOI / 2 + VANH_SOI) * soi + max(box[2], box[3])
    x0, y0, x1, y1 = _khung(xam.shape, box, le)
    A = np.asarray(xam[y0:y1, x0:x1], dtype=np.float64)
    M = np.asarray(mask[y0:y1, x0:x1], dtype=bool)
    yy, xx = np.mgrid[y0:y1, x0:x1]
    trong_box = (xx >= box[0]) & (xx < box[0] + box[2]) & (yy >= box[1]) & (yy < box[1] + box[3])
    B = trong_box & M
    if not B.any():
        return {"khong_do_duoc": "ngoai_mask"}
    gian = int(round(VANH_SOI * soi))
    vanh_box = ndi.binary_dilation(trong_box, iterations=max(1, gian)) & ~trong_box & M
    if vanh_box.sum() < NEN_MIN:
        return {"khong_do_duoc": "it_nen_box"}
    med_b, mad_b = _mad(A[vanh_box])
    if mad_b <= 1e-9:
        return {"khong_do_duoc": "mad_0"}
    lech = (A - med_b) / mad_b
    ung = {"toi": [("toi", B & (lech < -K_MAD))], "sang": [("sang", B & (lech > K_MAD))],
           "hai": [("toi", B & (lech < -K_MAD)), ("sang", B & (lech > K_MAD))]}[chieu]
    tot = None
    for ch, cand in ung:
        lab, n = ndi.label(cand, structure=np.ones((3, 3)))
        if n == 0:
            continue
        sz = np.bincount(lab.ravel())[1:]
        i = int(np.argmax(sz))
        if tot is None or sz[i] > tot[2]:
            tot = (ch, lab == i + 1, int(sz[i]))
    if tot is None:
        return {"khong_do_duoc": "khong_dot"}
    ch, D, n_dot = tot
    cy, cx = (float(v) for v in ndi.center_of_mass(D))
    t = math.radians(goc)
    ux, uy, vx, vy = math.sin(t), math.cos(t), math.cos(t), -math.sin(t)
    du, dv = (xx - (cx + x0)) * ux + (yy - (cy + y0)) * uy, (xx - (cx + x0)) * vx + (yy - (cy + y0)) * vy
    nua = CUA_SOI * soi / 2
    W = (np.abs(du) <= nua) & (np.abs(dv) <= nua)
    ngoai = (np.abs(du) <= nua + VANH_SOI * soi) & (np.abs(dv) <= nua + VANH_SOI * soi) & ~W & M
    # loại đốm khác (≥ DOM_KHAC_MIN px, lệch > k MAD cả 2 chiều) khỏi nền — không cắt đuôi nhiễu thường
    lab2, n2 = ndi.label((np.abs(lech) > K_MAD) & M, structure=np.ones((3, 3)))     # chỉ trong dải cáp
    if n2:
        sz2 = np.bincount(lab2.ravel())
        to = np.isin(lab2, np.flatnonzero(sz2 >= DOM_KHAC_MIN)) & (lab2 > 0)
        ngoai &= ~(to | D)
    if ngoai.sum() < NEN_MIN:
        return {"khong_do_duoc": "it_nen"}
    med_n, mad_n = _mad(A[ngoai])
    if mad_n <= 1e-9:
        return {"khong_do_duoc": "mad_0"}
    P = D & W
    if not P.any():
        return {"khong_do_duoc": "dot_ngoai_cua_so"}
    tp = (float(np.median(A[P])) - med_n) / mad_n
    pu, pv = du[D], dv[D]
    dai, rong = (pu.max() - pu.min() + 1) / soi, (pv.max() - pv.min() + 1) / soi
    huong = None
    if n_dot >= 3:
        c = np.cov(np.vstack([xx[D] - xx[D].mean(), yy[D] - yy[D].mean()]))
        w, v = np.linalg.eigh(c)
        e = v[:, int(np.argmax(w))]
        huong = round(math.degrees(math.acos(min(1.0, abs(e[0] * ux + e[1] * uy)))), 1)
    ru = np.round(pu).astype(int)
    lien = len(set(ru.tolist())) / (ru.max() - ru.min() + 1)
    gy, gx = np.gradient(A)
    vien = D & ~ndi.binary_erosion(D)
    sac = float(np.median(np.hypot(gx, gy)[vien])) / mad_n if vien.any() else None
    quanh = ndi.binary_dilation(D, iterations=max(1, int(round(MEP_SOI * soi)))) & ~D & M
    nguoc = (A > med_n + K_MAD * mad_n) if ch == "toi" else (A < med_n - K_MAD * mad_n)
    co_mep = bool((quanh & nguoc).sum() >= MEP_MIN)
    # vị trí khe: cực tiểu profile ngang sợi (|du| ≤ 1 sợi, |dv| ≤ 1,5 sợi) — khoảng cách tới khe gần nhất ÷ sợi
    vi_khe = None
    dai_khe = (np.abs(du) <= soi) & (np.abs(dv) <= 1.5 * soi) & M & ~D
    if dai_khe.sum() >= NEN_MIN:
        from scipy.ndimage import gaussian_filter1d
        from scipy.signal import find_peaks
        bv = np.round(dv[dai_khe]).astype(int)
        lo = bv.min()
        tong, dem = np.bincount(bv - lo, weights=A[dai_khe]), np.bincount(bv - lo)
        ok = dem > 0
        if ok.sum() >= 5:
            prof = np.interp(np.arange(len(dem)), np.flatnonzero(ok), tong[ok] / dem[ok])
            pk, _ = find_peaks(-gaussian_filter1d(prof, 1.5), distance=max(1, int(0.5 * soi)))
            if pk.size:
                vi_khe = round(float(np.min(np.abs(pk + lo))) / soi, 3)
    bien = ndi.distance_transform_edt(np.pad(M, 1))[1:-1, 1:-1]
    kcb = float(bien[int(round(cy)), int(round(cx))]) / soi
    return {"chieu": ch, "tuong_phan": round(tp, 3), "dai_soi": round(float(dai), 3), "rong_soi": round(float(rong), 3),
            "ti_le_dai_rong": round(float(dai / rong), 3) if rong > 0 else None, "dien_tich_soi2": round(n_dot / soi ** 2, 4),
            "huong_so_soi": huong, "do_lien_tuc": round(float(lien), 3), "do_sac_mep": round(sac, 3) if sac is not None else None,
            ("co_mep_sang" if ch == "toi" else "co_mep_toi"): co_mep, "vi_tri_khe": vi_khe, "khoang_cach_bien": round(kcb, 3),
            "tam_dot": [round(cx + x0, 1), round(cy + y0, 1)], "n_dot_px": n_dot, "n_nen": int(ngoai.sum()), "mad_nen": round(mad_n, 3)}


TIM_SOI = 2.0        # v0.7: cửa sổ tìm 2 × 2 sợi quanh neo (chọn tay)
MO_RONG_SOI = 6.0    # v0.7: đốm lan tối đa 6 sợi quanh neo (chọn tay)
NEO_XA_SOI = 0.5     # v0.7: tâm đốm cách neo > 0,5 sợi → cờ neo_xa
CHAM_BIEN = 0.5      # v0.7: < 50 % cửa sổ đo trong dải cáp → cờ cham_bien


def do_o_v07(xam, mask, box, soi, goc, chieu):
    """README §2.4b (QĐ 189) — phép đo ĐỘC LẬP cỡ box: box chỉ cho neo P0 = tâm box. Đặc trưng cùng định nghĩa §2.4.
    Không thay đốm im lặng: luôn trả n_dot_cua_so · dot_lon_nhat_khac · kc_neo_soi (+ cờ neo_xa · cham_bien · cham_gioi_han)."""
    from scipy import ndimage as ndi
    if soi is None or not soi > 0:
        return {"khong_do_duoc": "khong_soi"}
    if goc is None:
        return {"khong_do_duoc": "khong_goc"}
    px, py = box[0] + box[2] / 2, box[1] + box[3] / 2
    R = (MO_RONG_SOI + 1.0) * soi
    x0, y0 = max(0, int(math.floor(px - R))), max(0, int(math.floor(py - R)))
    x1, y1 = min(xam.shape[1], int(math.ceil(px + R)) + 1), min(xam.shape[0], int(math.ceil(py + R)) + 1)
    if x1 <= x0 or y1 <= y0:
        return {"khong_do_duoc": "ngoai_anh"}
    A = np.asarray(xam[y0:y1, x0:x1], dtype=np.float64)
    M = np.asarray(mask[y0:y1, x0:x1], dtype=bool)
    yy, xx = np.mgrid[y0:y1, x0:x1]
    t = math.radians(goc)
    ux, uy, vx, vy = math.sin(t), math.cos(t), math.cos(t), -math.sin(t)
    du, dv = (xx - px) * ux + (yy - py) * uy, (xx - px) * vx + (yy - py) * vy
    nua_t = TIM_SOI * soi / 2
    T = (np.abs(du) <= nua_t) & (np.abs(dv) <= nua_t)
    vanh_t = (np.abs(du) <= nua_t + VANH_SOI * soi) & (np.abs(dv) <= nua_t + VANH_SOI * soi) & ~T & M
    if vanh_t.sum() < NEN_MIN:
        return {"khong_do_duoc": "it_nen_tim"}
    med0, mad0 = _mad(A[vanh_t])
    if mad0 <= 1e-9:
        return {"khong_do_duoc": "mad_0"}
    lab0, n0 = ndi.label((np.abs((A - med0) / mad0) > K_MAD) & vanh_t, structure=np.ones((3, 3)))
    sach = vanh_t.copy()
    if n0:
        sz0 = np.bincount(lab0.ravel())
        sach &= ~(np.isin(lab0, np.flatnonzero(sz0 >= DOM_KHAC_MIN)) & (lab0 > 0))
    if sach.sum() < NEN_MIN:
        return {"khong_do_duoc": "it_nen_tim"}
    med_b, mad_b = _mad(A[sach])
    if mad_b <= 1e-9:
        return {"khong_do_duoc": "mad_0"}
    lech = (A - med_b) / mad_b
    trong_r = M & (np.hypot(xx - px, yy - py) <= MO_RONG_SOI * soi)
    ung = {"toi": [("toi", trong_r & (lech < -K_MAD))], "sang": [("sang", trong_r & (lech > K_MAD))],
           "hai": [("toi", trong_r & (lech < -K_MAD)), ("sang", trong_r & (lech > K_MAD))]}[chieu]
    cac = []                                              # (khoảng cách tâm–neo, -cỡ, chiều, mask đốm, cỡ)
    for ch, cand in ung:
        lab, n = ndi.label(cand, structure=np.ones((3, 3)))
        if n == 0:
            continue
        sz = np.bincount(lab.ravel())
        for i in np.unique(lab[T & cand]):
            if i == 0 or sz[i] < DOM_KHAC_MIN:
                continue
            Di = lab == i
            cy_, cx_ = ndi.center_of_mass(Di)
            cac.append((math.hypot(cx_ + x0 - px, cy_ + y0 - py), -int(sz[i]), ch, Di, int(sz[i])))
    if not cac:
        return {"khong_do_duoc": "khong_dot"}
    cac.sort(key=lambda c: (c[0], c[1], c[2]))
    kc, _, ch, D, n_dot = cac[0]
    lon = max(cac, key=lambda c: (c[4], -c[0]))
    cy, cx = (float(v) for v in ndi.center_of_mass(D))
    gx_, gy_ = cx + x0, cy + y0
    du2, dv2 = (xx - gx_) * ux + (yy - gy_) * uy, (xx - gx_) * vx + (yy - gy_) * vy
    nua = CUA_SOI * soi / 2
    W = (np.abs(du2) <= nua) & (np.abs(dv2) <= nua)
    W_day = (2 * nua + 1) ** 2                             # cỡ cửa sổ đầy đủ (kể phần ngoài ảnh)
    ti_le_trong = float((W & M).sum()) / W_day
    ngoai = (np.abs(du2) <= nua + VANH_SOI * soi) & (np.abs(dv2) <= nua + VANH_SOI * soi) & ~W & M
    lab2, n2 = ndi.label((np.abs(lech) > K_MAD) & M, structure=np.ones((3, 3)))
    if n2:
        sz2 = np.bincount(lab2.ravel())
        ngoai &= ~((np.isin(lab2, np.flatnonzero(sz2 >= DOM_KHAC_MIN)) & (lab2 > 0)) | D)
    if ngoai.sum() < NEN_MIN:
        return {"khong_do_duoc": "it_nen"}
    med_n, mad_n = _mad(A[ngoai])
    if mad_n <= 1e-9:
        return {"khong_do_duoc": "mad_0"}
    P = D & W
    if not P.any():
        return {"khong_do_duoc": "dot_ngoai_cua_so"}
    tp = (float(np.median(A[P])) - med_n) / mad_n
    pu, pv = du2[D], dv2[D]
    dai, rong = (pu.max() - pu.min() + 1) / soi, (pv.max() - pv.min() + 1) / soi
    huong = None
    if n_dot >= 3:
        c = np.cov(np.vstack([xx[D] - xx[D].mean(), yy[D] - yy[D].mean()]))
        w, v = np.linalg.eigh(c)
        e = v[:, int(np.argmax(w))]
        huong = round(math.degrees(math.acos(min(1.0, abs(e[0] * ux + e[1] * uy)))), 1)
    ru = np.round(pu).astype(int)
    lien = len(set(ru.tolist())) / (ru.max() - ru.min() + 1)
    gy, gx = np.gradient(A)
    vien = D & ~ndi.binary_erosion(D)
    sac = float(np.median(np.hypot(gx, gy)[vien])) / mad_n if vien.any() else None
    quanh = ndi.binary_dilation(D, iterations=max(1, int(round(MEP_SOI * soi)))) & ~D & M
    nguoc = (A > med_n + K_MAD * mad_n) if ch == "toi" else (A < med_n - K_MAD * mad_n)
    bien = ndi.distance_transform_edt(np.pad(M, 1))[1:-1, 1:-1]
    kcb = float(bien[min(int(round(cy)), M.shape[0] - 1), min(int(round(cx)), M.shape[1] - 1)]) / soi
    r_xa = np.hypot(xx[D] - px, yy[D] - py).max() >= MO_RONG_SOI * soi - 1.5
    return {"phien": "v07", "chieu": ch, "tuong_phan": round(tp, 3), "dai_soi": round(float(dai), 3), "rong_soi": round(float(rong), 3),
            "ti_le_dai_rong": round(float(dai / rong), 3) if rong > 0 else None, "dien_tich_soi2": round(n_dot / soi ** 2, 4),
            "huong_so_soi": huong, "do_lien_tuc": round(float(lien), 3), "do_sac_mep": round(sac, 3) if sac is not None else None,
            ("co_mep_sang" if ch == "toi" else "co_mep_toi"): bool((quanh & nguoc).sum() >= MEP_MIN),
            "khoang_cach_bien": round(kcb, 3), "tam_dot": [round(gx_, 1), round(gy_, 1)], "neo": [round(px, 1), round(py, 1)],
            "n_dot_px": n_dot, "n_nen": int(ngoai.sum()), "mad_nen": round(mad_n, 3),
            "n_dot_cua_so": len(cac), "dot_lon_nhat_khac": bool(lon[3] is not D), "kc_neo_soi": round(kc / soi, 3),
            "neo_xa": bool(kc / soi > NEO_XA_SOI), "ti_le_cua_so_trong_cap": round(ti_le_trong, 3), "cham_bien": bool(ti_le_trong < CHAM_BIEN),
            "cham_gioi_han": bool(r_xa), "_dot_x": sorted(set((xx[D]).tolist()))}


def box_quanh_tam(box, tam, he_so):
    """QĐ 186 — box co / giãn × he_so, đặt GIỮA tại tâm đốm (luôn chứa tâm): W− (he_so < 1) / W+ (he_so > 1)."""
    w, h = box[2] * he_so, box[3] * he_so
    return [tam[0] - w / 2, tam[1] - h / 2, w, h]


def chon_phan_tang(ung_vien, quota, tran_video, seed):
    """QĐ 185 — chọn ngẫu nhiên PHÂN TẦNG (nhóm × nguồn), rải video: mỗi video ≤ floor(tran_video × quota nhóm).
    Chỉ đọc id / nhom / tang / video — KHÔNG đọc nhãn (test 15). Thiếu ứng viên → chọn được bao nhiêu báo bấy nhiêu."""
    import random
    tong_nhom = defaultdict(int)
    for (g, _), n in quota.items():
        tong_nhom[g] += n
    dem_video = defaultdict(Counter)
    out = []
    for (g, t) in sorted(quota):
        xs = sorted((x for x in ung_vien if x["nhom"] == g and x["tang"] == t), key=lambda x: x["id"])
        rng = random.Random(f"{seed}|{g}|{t}")
        theo_v = defaultdict(list)
        for x in xs:
            theo_v[x["video"]].append(x)
        for v in theo_v.values():
            rng.shuffle(v)
        vids = sorted(theo_v)
        rng.shuffle(vids)
        tran = math.floor(tran_video * tong_nhom[g])
        lay, con = [], True
        while len(lay) < quota[(g, t)] and con:
            con = False
            for v in vids:
                if len(lay) >= quota[(g, t)]:
                    break
                if theo_v[v] and dem_video[g][v] < tran:
                    lay.append(theo_v[v].pop())
                    dem_video[g][v] += 1
                    con = True
        out += lay
    return out


def dot_ung_vien(xam, vung, soi, chieu, tranh, so_max, seed):
    """Ứng viên âm / ranh giới QĐ 185: đốm tối / sáng (lệch > K_MAD MAD so trung vị vùng) trong `vung` (dải cáp hoặc vùng quanh box),
    ≥ 10 px, không chạm box `tranh` (xywh). Box = khung đốm, mỗi cạnh ≥ 0,5 sợi. Chọn ngẫu nhiên ≤ so_max. Không phụ thuộc box máy."""
    import random
    from scipy import ndimage as ndi
    A = np.asarray(xam, dtype=np.float64)
    V = np.asarray(vung, dtype=bool)
    if V.sum() < NEN_MIN:
        return []
    med, mad = _mad(A[V])
    if mad <= 1e-9:
        return []
    lech = (A - med) / mad
    cand = V & ((lech < -K_MAD) if chieu == "toi" else (lech > K_MAD))
    lab, n = ndi.label(cand, structure=np.ones((3, 3)))
    out = []
    for i, sl in enumerate(ndi.find_objects(lab), 1):
        if sl is None or (lab[sl] == i).sum() < DOM_KHAC_MIN:
            continue
        y0, y1, x0, x1 = sl[0].start, sl[0].stop, sl[1].start, sl[1].stop
        cx, cy, w, h = (x0 + x1) / 2, (y0 + y1) / 2, max(x1 - x0, 0.5 * soi), max(y1 - y0, 0.5 * soi)
        b = [cx - w / 2, cy - h / 2, w, h]
        if any(b[0] < t[0] + t[2] and t[0] < b[0] + b[2] and b[1] < t[1] + t[3] and t[1] < b[1] + b[3] for t in tranh):
            continue
        out.append([round(v, 1) for v in b])
    rng = random.Random(seed)
    rng.shuffle(out)
    return out[:so_max]


# ============================================================ phần nạp dữ liệu
def _mod(glob, ten):
    import importlib.util
    sp = importlib.util.spec_from_file_location(ten, next((ROOT / "experiments").glob(glob)))
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


def _j(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def _w(p, o):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(o, ensure_ascii=False, indent=1), encoding="utf-8")


def _sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


R045 = ROOT / "runs/ALN-EXP-045"
CSV045 = R045 / "f1_andy_v1_20261108_sua1.csv"
MASK = {"pilot": ROOT / "runs/ALN-EXP-019/dai_cap/mask", "q4": ROOT / "runs/ALN-EXP-032/q4/dai_cap/mask", "l01": ROOT / "runs/STAGE1/lo_L01/dai_cap/mask"}


def _o_gan():
    """Ô EXP-045 lượt 1 đã gán (CSV sửa theo ghi chú, như tong_hop) + thẻ ghi chú + nhóm EXP-047."""
    f1 = _mod("ALN-EXP-045_*/f1.py", "f1")
    if _sha(R045 / "o.json") != (R045 / "o.sha256").read_text(encoding="utf-8").split()[0]:
        raise SystemExit("DỪNG: o.json lệch sha")
    o = _j(R045 / "o.json")
    bang = _j(R045 / "trang" / "bang_ma.json")["bang"]
    theo = {x["id_noi"]: x for x in o["o_luot1"]}
    nh, _ = f1.sua_theo_ghi_chu(f1.doc_csv(CSV045))
    out = []
    for k, (nhom045, idn) in sorted(bang.items()):
        x, n = theo[idn], nh.get(k)
        if not n or not n["tang1"]:
            continue
        the = sorted(set(f1._tu(n["ghi_chu"])))
        out.append({"ma_o": k, "nhom045": nhom045, "id_noi": idn, "ma": x["ma"], "bo": x["bo"], "video": x["video"], "path": x["path"],
                    "box": x["box"], "soi": x["soi"], "cap": x["cap"], "loai": x["loai"], "tang1": n["tang1"], "ma_n": n["ma_n"],
                    "tang2": n["tang2"], "the": the, "nhom": nhom_cua(the, n["ma_n"])})
    return out, o.get("du_train", {})


def _du_train(mas, du_cu):
    """leak_guard cho từng ảnh (như f1.gom T7) — dùng kết quả đã lưu nếu có."""
    from autoline import leak_guard as LG
    du = dict(du_cu)
    can = sorted(m for m in set(mas) if m not in du)
    if not can:
        return du
    try:
        reg, lin = LG.load_registry(), LG.lineage_bo_nhan()
    except LG.LeakGuardError as e:
        return {**du, **{m: f"khong_kiem_duoc: {e}" for m in can}}
    for m in can:
        try:
            LG.check_train_images([m], reg, lineage=lin)
            du[m] = "train_eligible"
        except LG.LeakGuardError as e:
            du[m] = f"{e.status}: {e}"
    return du


def _rpt030():
    """702 box Andy (RPT-030): chỉ phần LineVue; trạng thái dev theo khoá chia video (vai train) + gold + không Q4."""
    import csv
    rp = ROOT / "docs/records/reports/ALN-RPT-030_20261106_BANG_QUAN_SAT_TEN_GPT"
    HT = _mod("ALN-EXP-039_*/hinh_ten.py", "hinh_ten")
    lv = {b["id"]: b for b in HT.nap_lv()}
    nh = {r["ID"]: r for r in csv.DictReader(open(rp / "danh_dau_andy_v3_20261107.csv", encoding="utf-8-sig"))}
    sp = _j(ROOT / "projects/autoline/split/linevue/split_linevue_v1.json")
    vai = {Path(a["path"]).stem: a["vai"] for a in sp["anh"]}
    q4 = {Path(a["path"]).stem for a in _j(ROOT / "runs/ALN-EXP-032/q4/e1_ds.json")["anh"]}
    from autoline import be_rong_soi as BR
    from autoline import leak_guard as LG
    try:
        lock = LG.gold_lock(LG.load_registry())
    except LG.LeakGuardError as e:
        lock, loi = None, str(e)
    else:
        loi = None
    out = []
    for i, r in sorted(nh.items()):
        if r["bo"] != "LineVue" or i not in lv:
            continue
        b = lv[i]
        st = Path(b["anh"]).stem
        if loi:
            tt = f"khong_kiem_duoc: {loi}"
        elif st in q4:
            tt = "q4"
        elif vai.get(st) != "train":
            tt = f"vai_{vai.get(st, 'khong_co_trong_khoa')}"
        else:
            try:
                g = LG.gold_hit(lock, st, video=BR.khoa_video(b["anh"]))
                tt = f"gold: {g}" if g else "dev"
            except LG.LeakGuardError as e:
                tt = f"{e.status}: {e}"
        out.append({"id": i, "lop_andy": r["lop_andy"], "anh": b["anh"], "video": BR.khoa_video(b["anh"]), "box": [b["x"], b["y"], b["w"], b["h"]],
                    "trang_thai": tt})
    return out


def buoc_kiem_ke():
    o, du_cu = _o_gan()
    du = _du_train([x["ma"] for x in o if x["bo"] != "q4"], du_cu)
    dev, ngoai = loc_dev(o, cam_ma={"P17", "P19"}, du_train=du)
    bang = {}
    for g in ("a", "b", "c"):
        for ten, tap in (("dev", dev), ("q4", [x for x in ngoai if x["ly_do"] == "bo_q4_chi_kiem"])):
            xs = [x for x in tap if g in x["nhom"]]
            dem = Counter(x["tang1"] for x in xs)
            bang[f"{g}|{ten}"] = {"loi": dem["co_vet"], "khong_loi": dem["khong_vet"], "bat_dinh": dem["bat_dinh"], "o": len(xs),
                                  "video": len({x["video"] for x in xs}), "video_co_loi": len({x["video"] for x in xs if x["tang1"] == "co_vet"}),
                                  "video_co_khong_loi": len({x["video"] for x in xs if x["tang1"] == "khong_vet"}),
                                  "theo_the": dict(Counter(t for x in xs for t in x["the"] if t in NHOM[g]) + Counter("N01" for x in xs if x["ma_n"] == "N01")),
                                  "nguon_am_cu_nho_duoi_nguong": sum("nho_duoi_nguong" in x["the"] and x["tang1"] == "khong_vet" for x in xs)}
    kha_thi = {g: {"du_20_20": bang[f"{g}|dev"]["loi"] >= 20 and bang[f"{g}|dev"]["khong_loi"] >= 20,
                   "du_5_video": bang[f"{g}|dev"]["video_co_loi"] >= 5 and bang[f"{g}|dev"]["video_co_khong_loi"] >= 5,
                   "thieu_loi": max(0, 20 - bang[f"{g}|dev"]["loi"]), "thieu_khong_loi": max(0, 20 - bang[f"{g}|dev"]["khong_loi"])} for g in ("a", "b", "c")}
    rp = _rpt030()
    rp_dem = defaultdict(Counter)
    for r in rp:
        rp_dem[r["lop_andy"]][r["trang_thai"].split(":")[0]] += 1
    rp_video = {l: len({r["video"] for r in rp if r["lop_andy"] == l and r["trang_thai"] == "dev"}) for l in rp_dem}
    # provenance dự đoán cho do_may (README §2.5 bước 1)
    pilot_v = {x["video"] for x in o if x["bo"] == "pilot"}
    l01_v = {x["video"] for x in o if x["bo"] == "l01"}
    prov = {"pilot": "RF-DETR Hydro 1 out-of-fold 5 fold (EXP-022 / 026 preds, seed 0 / 1) — ảnh chấm không nằm trong train của fold",
            "q4": "RF-DETR p23_hydro1 s0–s2 (EXP-027) train cả 23 ảnh pilot — Q4 không trong train",
            "l01": "RF-DETR p23_hydro1_s0 (stage1_nhap.yaml) train 23 ảnh pilot — L01 khác ảnh pilot; video chung với pilot: "
                   + str(sorted(pilot_v & l01_v)) + " → không gọi là độc lập theo video",
            "l01_trong_do_may": not (pilot_v & l01_v)}
    out = {"loai": "ALN-EXP-047 v0.6 bước kiem_ke (QĐ 182) — nhãn EXP-045 lượt 1 (CSV sửa theo ghi chú) + RPT-030; không chạy model",
           "csv_sha256": _sha(CSV045), "o_sha256": _sha(R045 / "o.json"), "o_da_gan": len(o), "dev": len(dev),
           "ngoai_dev": dict(Counter(x["ly_do"].split(":")[0] for x in ngoai)), "bang": bang, "kha_thi_N1": kha_thi,
           "rpt030_linevue": {l: dict(v) for l, v in rp_dem.items()}, "rpt030_video_dev": rp_video, "provenance_do_may": prov}
    _w(HERE / "kiem_ke.json", out)
    _w(RUNS / "kiem_ke_o.json", {"dev": dev, "ngoai": ngoai, "rpt030": rp})
    print(json.dumps({k: out[k] for k in ("o_da_gan", "dev", "ngoai_dev", "kha_thi_N1", "rpt030_linevue", "rpt030_video_dev")}, ensure_ascii=False, indent=1))
    for k, v in bang.items():
        print(k, {kk: vv for kk, vv in v.items() if kk != "theo_the"}, v["theo_the"])
    print("provenance:", prov["l01"])


def _anh_mask(bo, ma, path):
    from PIL import Image
    p = MASK.get(bo, Path("/")) / f"{ma}.png"
    if not p.exists():
        return None, None
    xam = np.asarray(Image.open(ANH / path).convert("L"), dtype=np.float64)
    return xam, np.asarray(Image.open(p)) > 0


def buoc_do():
    from autoline import be_rong_soi as BR
    kk = _j(RUNS / "kiem_ke_o.json")
    xs = [x for x in kk["dev"] + [y for y in kk["ngoai"] if y["ly_do"] == "bo_q4_chi_kiem"] if x["nhom"]]
    cache, goc_anh, out = {}, {}, []
    for x in sorted(xs, key=lambda x: (x["bo"], x["ma"], x["ma_o"])):
        key = (x["bo"], x["ma"])
        if key not in cache:
            cache.clear()
            cache[key] = _anh_mask(x["bo"], x["ma"], x["path"])
            xam, mk = cache[key]
            goc_anh[key] = BR.goc_soi(xam, mk) if xam is not None else None
        xam, mk = cache[key]
        for g in x["nhom"]:
            if xam is None:
                r = {"khong_do_duoc": "khong_mask"}
            else:
                r = do_o(xam, mk, x["box"], x["soi"], goc_anh[key], CHIEU[g])
            out.append({"ma_o": x["ma_o"], "bo": x["bo"], "ma": x["ma"], "video": x["video"], "nhom": g, "tang1": x["tang1"], "the": x["the"],
                        "cap": x["cap"], "soi": x["soi"], "goc": goc_anh[key], "dev": x["bo"] != "q4", **r})
    p = RUNS / "do.jsonl"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text("\n".join(json.dumps(r, ensure_ascii=False) for r in out) + "\n", encoding="utf-8")
    tom = defaultdict(Counter)
    for r in out:
        tom[f"{r['nhom']}|{'dev' if r['dev'] else 'q4'}"][r.get("khong_do_duoc", "do_duoc")] += 1
    mo_ta = {}
    for g in ("a", "b", "c"):
        for t1 in ("co_vet", "khong_vet", "bat_dinh"):
            rs = [r for r in out if r["nhom"] == g and r["dev"] and r["tang1"] == t1 and "khong_do_duoc" not in r]
            if rs:
                mo_ta[f"{g}|{t1}"] = {"n": len(rs), **{k: [round(float(np.percentile([r[k] for r in rs], q)), 3) for q in (25, 50, 75)]
                                                         for k in ("tuong_phan", "dai_soi", "dien_tich_soi2", "do_lien_tuc")}}
    kq = {"loai": "ALN-EXP-047 bước do — số đo T1 (README §2.4) trên ô EXP-045 thuộc nhóm a / b / c; mô tả, CHƯA chọn ngưỡng",
          "tham_so_chon_tay": {"K_MAD": K_MAD, "CUA_SOI": CUA_SOI, "VANH_SOI": VANH_SOI, "NEN_MIN": NEN_MIN, "DOM_KHAC_MIN": DOM_KHAC_MIN},
          "do_jsonl_sha256": _sha(p), "so_dong": len(out), "trang_thai": {k: dict(v) for k, v in sorted(tom.items())},
          "anh_khong_goc": sorted(f"{b}|{m}" for (b, m), g in goc_anh.items() if g is None), "mo_ta_dev_p25_50_75": mo_ta}
    _w(HERE / "do_ket_qua.json", kq)
    print(json.dumps(kq["trang_thai"], ensure_ascii=False, indent=1))
    print("ảnh không đo được góc sợi:", len(kq["anh_khong_goc"]), "/", len(goc_anh))
    print(json.dumps(mo_ta, ensure_ascii=False, indent=1))


# ---------------------------------------------------------------- bước trang (QĐ 185)
QUOTA = {("a", "rpt030_deposit"): 12, ("a", "dot_toi"): 13, ("b", "rpt030_abrasion"): 16, ("b", "dot_sang"): 17}   # a ≤ 25 · b ≤ 33 (chọn tay)
TRAN_VIDEO = 0.3     # mỗi video ≤ 30 % số ô của nhóm (chọn tay)
DOT_MOI_ANH = 3      # ≤ 3 đốm ứng viên / ảnh / chiều
VUNG_QUANH_SOI = 3.0 # vùng tìm đốm quanh box RPT-030 (ảnh kho chưa có mask dải cáp)
LOP_TANG = {"deposit": ("a", "rpt030_deposit"), "abrasion (mòn bề mặt)": ("b", "rpt030_abrasion")}


def buoc_trang():
    from PIL import Image
    from autoline import be_rong_soi as BR
    f1 = _mod("ALN-EXP-045_*/f1.py", "f1")
    kk = _j(RUNS / "kiem_ke_o.json")
    soi_v = {k: v["soi_px"] for k, v in _j(next((ROOT / "experiments").glob("ALN-EXP-044_*")) / "soi_px.json")["video"].items()}
    rp = [r for r in kk["rpt030"] if r["trang_thai"] == "dev" and r["video"] in soi_v]
    bo_ra = [r["id"] for r in kk["rpt030"] if r["trang_thai"] == "dev" and r["video"] not in soi_v]   # cách ly / không rõ video
    uv = []
    for r in rp:
        if r["lop_andy"] in LOP_TANG:
            g, t = LOP_TANG[r["lop_andy"]]
            uv.append({"id": f"R:{r['id']}", "nhom": g, "tang": t, "video": r["video"], "path": r["anh"], "box": r["box"], "soi": soi_v[r["video"]]})
    # đốm ứng viên: (1) ảnh RPT-030 dev — vùng quanh box (± 3 sợi), tránh mọi box RPT-030 · (2) ảnh L01 — mask dải cáp, tránh ô EXP-045
    theo_anh = defaultdict(list)
    for r in rp:
        theo_anh[r["anh"]].append(r)
    nguon_dot = [(p, rs[0]["video"], None, [x["box"] for x in rs]) for p, rs in sorted(theo_anh.items())]
    l01 = _j(ROOT / "runs/STAGE1/lo_L01/danh_sach.json")["anh"]
    o_l01 = defaultdict(list)
    for x in kk["dev"]:
        if x["bo"] == "l01":
            o_l01[x["ma"]].append(x["box"])
    for a in l01:
        v = BR.khoa_video(a["path"])
        if v in soi_v and (MASK["l01"] / f"{a['ma']}.png").exists():
            nguon_dot.append((a["path"], v, MASK["l01"] / f"{a['ma']}.png", o_l01[a["ma"]]))
    for i, (p, v, mp, tranh) in enumerate(nguon_dot):
        xam = np.asarray(Image.open(ANH / p).convert("L"), dtype=np.float64)
        s = soi_v[v]
        if mp is not None:
            vung = np.asarray(Image.open(mp)) > 0
        else:
            vung = np.zeros(xam.shape, bool)
            for b in tranh:
                x0, y0 = max(0, int(b[0] - VUNG_QUANH_SOI * s)), max(0, int(b[1] - VUNG_QUANH_SOI * s))
                vung[y0:int(b[1] + b[3] + VUNG_QUANH_SOI * s), x0:int(b[0] + b[2] + VUNG_QUANH_SOI * s)] = True
        for ch, (g, t) in (("toi", ("a", "dot_toi")), ("sang", ("b", "dot_sang"))):
            for j, b in enumerate(dot_ung_vien(xam, vung, s, ch, tranh, DOT_MOI_ANH, seed=f"{i}|{ch}")):
                uv.append({"id": f"D:{Path(p).stem}:{ch}:{j}", "nhom": g, "tang": t, "video": v, "path": p, "box": b, "soi": s,
                           "vung": "mask_dai_cap" if mp is not None else f"quanh_box_{VUNG_QUANH_SOI}_soi"})
    chon = chon_phan_tang(uv, QUOTA, TRAN_VIDEO, seed=0)
    out_dir = RUNS / "trang"
    xs = [{"id_noi": c["id"], "nhom": c["nhom"], "loai": "may", "bo": "kho", "ma": Path(c["path"]).stem, "path": c["path"], "video": c["video"],
           "box": c["box"], "soi": c["soi"], "gt": [], "may": [], "bd": []} for c in chon]     # KHÔNG vẽ box cũ / GPT / RF (gán mù)
    f1.ANH = ANH
    pub, _ = f1._sinh_trang(xs, out_dir, "T", "exp047_trang_v1", seed=0, khung_giua=True)
    h = (out_dir / "trang_t.html").read_text(encoding="utf-8")
    h = h.replace("Lượt 1 — vùng TRONG 4 GÓC XÁM có vết thật không? (chỉ chấm trong khung, không chấm cả ảnh cắt)",
                  "EXP-047 (QĐ 185) — vết TRONG 4 GÓC XÁM là: co_vet = LỖI · khong_vet = KHÔNG LỖI · bat_dinh = BẤT ĐỊNH "
                  "(chấm theo Class Card REF-017 v0.2; chỉ cần lượt 1)")
    (out_dir / "trang_t.html").write_text(h, encoding="utf-8")
    dem = {f"{g}|{t}": {"ung_vien": sum(x["nhom"] == g and x["tang"] == t for x in uv), "chon": sum(x["nhom"] == g and x["tang"] == t for x in chon),
                        "quota": QUOTA[(g, t)]} for (g, t) in QUOTA}
    kq = {"loai": "ALN-EXP-047 bước trang (QĐ 185) — khung ứng viên phân tầng, chọn không nhìn nhãn, trang gán mù 3 trạng thái",
          "tham_so_chon_tay": {"QUOTA": {f"{g}|{t}": n for (g, t), n in QUOTA.items()}, "TRAN_VIDEO": TRAN_VIDEO, "DOT_MOI_ANH": DOT_MOI_ANH,
                               "VUNG_QUANH_SOI": VUNG_QUANH_SOI},
          "dem": dem, "tong_chon": len(chon), "video_theo_nhom": {g: dict(Counter(x["video"] for x in chon if x["nhom"] == g)) for g in ("a", "b")},
          "bo_ra_cach_ly_khong_ro_video": bo_ra, "trang": str((out_dir / "trang_t.html").relative_to(ROOT)), "csv_ten": "exp047_trang_v1"}
    _w(RUNS / "trang" / "ung_vien.json", {"ung_vien": uv, "chon": chon})
    _w(HERE / "trang_ket_qua.json", kq)
    print(json.dumps(kq, ensure_ascii=False, indent=1))


# ---------------------------------------------------------------- bước on_dinh (QĐ 186 — chẩn đoán N5 trên dữ liệu thật)
HE_SO = (0.5, 0.75, 1.25, 1.5)
DAC_TRUNG = ("tuong_phan", "dai_soi", "dien_tich_soi2")


def buoc_on_dinh():
    from scipy.stats import spearmanr
    from autoline import be_rong_soi as BR
    kk = _j(RUNS / "kiem_ke_o.json")
    o = {x["ma_o"]: x for x in kk["dev"]}
    rows = [json.loads(x) for x in (RUNS / "do.jsonl").read_text(encoding="utf-8").splitlines() if x.strip()]
    rows = [r for r in rows if r["dev"] and "khong_do_duoc" not in r]
    cache, out = {}, []
    for r in sorted(rows, key=lambda r: (r["bo"], r["ma"], r["ma_o"], r["nhom"])):
        x = o[r["ma_o"]]
        key = (r["bo"], r["ma"])
        if key not in cache:
            cache.clear()
            cache[key] = _anh_mask(r["bo"], r["ma"], x["path"])
        xam, mk = cache[key]
        dong = {"ma_o": r["ma_o"], "nhom": r["nhom"], "tang1": r["tang1"], "video": r["video"], "box": x["box"], "soi": r["soi"],
                "canh_box_soi": round(max(x["box"][2], x["box"][3]) / r["soi"], 3), "W0": {k: r[k] for k in DAC_TRUNG}}
        for h in HE_SO:
            m = do_o(xam, mk, box_quanh_tam(x["box"], r["tam_dot"], h), r["soi"], r["goc"], CHIEU[r["nhom"]])
            dong[f"W{h}"] = m.get("khong_do_duoc") or {k: m[k] for k in DAC_TRUNG}
        out.append(dong)
    tom = {}
    for h in HE_SO:
        for k in DAC_TRUNG:
            ds = [abs(d[f"W{h}"][k] - d["W0"][k]) / max(abs(d["W0"][k]), 1e-6) for d in out if isinstance(d[f"W{h}"], dict)]
            tom[f"{k}|x{h}"] = {"n": len(ds), "trung_vi_doi": round(float(np.median(ds)), 3) if ds else None,
                                "so_doi_qua_10pt": sum(v > 0.10 for v in ds), "ti_le_doi_qua_10pt": round(sum(v > 0.10 for v in ds) / len(ds), 3) if ds else None}
        tom[f"khong_do_duoc|x{h}"] = dict(Counter(d[f"W{h}"] for d in out if not isinstance(d[f"W{h}"], dict)))
    tq = {}
    for k in ("dai_soi", "dien_tich_soi2"):
        rho, p = spearmanr([d["canh_box_soi"] for d in out], [d["W0"][k] for d in out])
        tq[k] = {"spearman_rho": round(float(rho), 3), "p": round(float(p), 4), "n": len(out)}
    kq = {"loai": "ALN-EXP-047 bước on_dinh (QĐ 186) — box co / giãn quanh tâm đốm; so số đo với W0 (box gốc); chẩn đoán, không chọn gì",
          "he_so": HE_SO, "tom": tom, "tuong_quan_voi_canh_box": tq, "so_o": len(out)}
    _w(RUNS / "on_dinh.json", out)
    _w(HERE / "on_dinh_ket_qua.json", kq)
    print(json.dumps(kq, ensure_ascii=False, indent=1))


# ---------------------------------------------------------------- v0.7: do + cổng N5 (README §2.4b / §2.6b, QĐ 189)
N5A_MIN, N5B_MIN, N5_DOI, N5_KDD = 0.90, 0.80, 0.10, 0.10       # chọn tay, viết trước khi chạy (§2.6b)


def _bo_debug(r):
    return {k: v for k, v in r.items() if not k.startswith("_")}


def buoc_do_v07():
    from autoline import be_rong_soi as BR
    kk = _j(RUNS / "kiem_ke_o.json")
    xs = [x for x in kk["dev"] + [y for y in kk["ngoai"] if y["ly_do"] == "bo_q4_chi_kiem"] if x["nhom"]]
    cache, goc_anh, out = {}, {}, []
    for x in sorted(xs, key=lambda x: (x["bo"], x["ma"], x["ma_o"])):
        key = (x["bo"], x["ma"])
        if key not in cache:
            cache.clear()
            cache[key] = _anh_mask(x["bo"], x["ma"], x["path"])
            xam, mk = cache[key]
            goc_anh[key] = BR.goc_soi(xam, mk) if xam is not None else None
        xam, mk = cache[key]
        for g in x["nhom"]:
            r = {"khong_do_duoc": "khong_mask"} if xam is None else _bo_debug(do_o_v07(xam, mk, x["box"], x["soi"], goc_anh[key], CHIEU[g]))
            out.append({"ma_o": x["ma_o"], "bo": x["bo"], "ma": x["ma"], "video": x["video"], "nhom": g, "tang1": x["tang1"], "the": x["the"],
                        "cap": x["cap"], "soi": x["soi"], "goc": goc_anh[key], "box": x["box"], "path": x["path"], "dev": x["bo"] != "q4", **r})
    p = RUNS / "do_v07.jsonl"
    p.write_text("\n".join(json.dumps(r, ensure_ascii=False) for r in out) + "\n", encoding="utf-8")
    tom = defaultdict(Counter)
    for r in out:
        tom[f"{r['nhom']}|{'dev' if r['dev'] else 'q4'}"][r.get("khong_do_duoc", "do_duoc")] += 1
    co = Counter(k for r in out if "khong_do_duoc" not in r for k in ("neo_xa", "cham_bien", "cham_gioi_han", "dot_lon_nhat_khac") if r.get(k))
    kq = {"loai": "ALN-EXP-047 v0.7 bước do — phép đo độc lập box (§2.4b); mô tả, CHƯA chọn ngưỡng",
          "tham_so_chon_tay": {"K_MAD": K_MAD, "TIM_SOI": TIM_SOI, "MO_RONG_SOI": MO_RONG_SOI, "CUA_SOI": CUA_SOI, "VANH_SOI": VANH_SOI,
                               "NEO_XA_SOI": NEO_XA_SOI, "CHAM_BIEN": CHAM_BIEN, "NEN_MIN": NEN_MIN, "DOM_KHAC_MIN": DOM_KHAC_MIN},
          "so_dong": len(out), "do_jsonl_sha256": _sha(p), "trang_thai": {k: dict(v) for k, v in sorted(tom.items())}, "co": dict(co),
          "so_do_duoc": sum("khong_do_duoc" not in r for r in out), "so_do_duoc_dev": sum("khong_do_duoc" not in r and r["dev"] for r in out)}
    _w(HERE / "do_v07_ket_qua.json", kq)
    print(json.dumps(kq, ensure_ascii=False, indent=1))


def buoc_on_dinh_v07():
    from scipy.stats import spearmanr
    rows = [json.loads(x) for x in (RUNS / "do_v07.jsonl").read_text(encoding="utf-8").splitlines() if x.strip()]
    rows = [r for r in rows if r["dev"] and "khong_do_duoc" not in r]
    cache, out = {}, []
    nhieu = [("N5a", f"x{h}", lambda r, h=h: box_quanh_tam(r["box"], r["tam_dot"], h)) for h in HE_SO] + \
            [("N5b", n, lambda r, dx=dx, dy=dy: [r["box"][0] + dx * r["soi"], r["box"][1] + dy * r["soi"], r["box"][2], r["box"][3]])
             for n, dx, dy in (("phai", 0.25, 0), ("trai", -0.25, 0), ("xuong", 0, 0.25), ("len", 0, -0.25))]
    for r in sorted(rows, key=lambda r: (r["bo"], r["ma"], r["ma_o"], r["nhom"])):
        key = (r["bo"], r["ma"])
        if key not in cache:
            cache.clear()
            cache[key] = _anh_mask(r["bo"], r["ma"], r["path"])
        xam, mk = cache[key]
        d = {"ma_o": r["ma_o"], "nhom": r["nhom"], "video": r["video"], "canh_box_soi": round(max(r["box"][2], r["box"][3]) / r["soi"], 3),
             "W0": {k: r[k] for k in DAC_TRUNG}}
        for phan, ten, f in nhieu:
            m = do_o_v07(xam, mk, f(r), r["soi"], r["goc"], CHIEU[r["nhom"]])
            d[f"{phan}|{ten}"] = m.get("khong_do_duoc") or {k: m[k] for k in DAC_TRUNG}
        out.append(d)
    n0 = len(out)
    tom, dat = {}, {"N5a": True, "N5b": True}
    for phan, ten, _ in nhieu:
        key = f"{phan}|{ten}"
        hl = [d for d in out if isinstance(d[key], dict)]
        kdd = n0 - len(hl)
        tom[key] = {"hop_le": len(hl), "khong_do_duoc": kdd, "kdd_dat": kdd <= N5_KDD * n0}
        dat[phan] &= tom[key]["kdd_dat"]
        for k in DAC_TRUNG:
            ds = [abs(d[key][k] - d["W0"][k]) / max(abs(d["W0"][k]), 1e-6) for d in hl]
            ti = sum(v <= N5_DOI for v in ds) / len(ds) if ds else 0.0
            dat_k = ti >= (N5A_MIN if phan == "N5a" else N5B_MIN)
            tom[key][k] = {"trung_vi_doi": round(float(np.median(ds)), 3) if ds else None, "ti_le_doi_le_10pt": round(ti, 3),
                           "so_doi_qua_10pt": sum(v > N5_DOI for v in ds), "dat": dat_k}
            dat[phan] &= dat_k
    tq = {}
    for k in ("dai_soi", "dien_tich_soi2"):
        rho, p = spearmanr([d["canh_box_soi"] for d in out], [d["W0"][k] for d in out])
        tq[k] = {"spearman_rho": round(float(rho), 3), "p": round(float(p), 4), "n": n0, "ghi_chu": "chỉ báo, không làm cổng (§2.6b)"}
    ket = "PASS" if dat["N5a"] and dat["N5b"] else "FAIL"
    kq = {"loai": "ALN-EXP-047 v0.7 bước on_dinh — cổng N5 (§2.6b, viết trước): N5a cỡ ≥ 90 % · N5b dời neo ≥ 80 % · không đo được ≤ 10 %",
          "so_o_W0": n0, "N5a_dat": dat["N5a"], "N5b_dat": dat["N5b"], "ket_luan_N5": ket, "tom": tom, "tuong_quan_canh_box": tq}
    _w(RUNS / "on_dinh_v07.json", out)
    _w(HERE / "on_dinh_v07_ket_qua.json", kq)
    print(json.dumps(kq, ensure_ascii=False, indent=1))


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--buoc", required=True, choices=("kiem_ke", "do", "trang", "on_dinh"))
    ap.add_argument("--phien", default="v06", choices=("v06", "v07"))
    a = ap.parse_args(argv)
    if a.phien == "v07":
        {"do": buoc_do_v07, "on_dinh": buoc_on_dinh_v07}[a.buoc]()
        return
    {"kiem_ke": buoc_kiem_ke, "do": buoc_do, "trang": buoc_trang, "on_dinh": buoc_on_dinh}[a.buoc]()


if __name__ == "__main__":
    main()
