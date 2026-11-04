"""ALN-EXP-032 tăng precision nháp (README v0.3 APPROVED, QĐ 122) — chỉ bước 1 audit (bước 2–4 chờ README v0.4).
Dùng lại nguyên hàm đã chạy thật: E1 (pilot b3, GPT v2.3, dải cáp), EXP-021 a.py (nạp), EXP-022 h.py (lấy nháp), EXP-027 s0.py (gộp U2).
Pilot 23 ảnh (25 − P17 / P19), RF-DETR Hydro 1 lớp dự đoán KIỂM CHÉO (seed 0: EXP-022 f1–3 + EXP-026 f4–5), điểm làm việc
EXP-027 (cổng 0,3 · IoMin 0,5 · top 10). 0 USD, không GPU, không đọc gold E3.

    python scripts/run_exp.py ALN-EXP-032 -- python experiments/ALN-EXP-032_20261104_TANG_PRECISION_NHAP/tp.py --buoc audit
    ... --buoc audit_tong     (sau khi Claude gán nhóm mắt vào runs/ALN-EXP-032/nhan_mat_claude.json)
"""
import argparse
import importlib.util
import json
import random
import sys
from collections import Counter
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
from autoline import score  # noqa: E402
from autoline import tim_vung as tv  # noqa: E402

RUNS = ROOT / "runs" / "ALN-EXP-032"
FIGS = HERE / "figs"
sp = importlib.util.spec_from_file_location("s0", next((ROOT / "experiments").glob("ALN-EXP-027_*/s0.py")))
S0 = importlib.util.module_from_spec(sp)
sp.loader.exec_module(S0)                              # H (EXP-022), A (EXP-021), E1, gop_u2, lay_nhap, C (config EXP-027)
A, E1 = S0.A, S0.E1
LOAI = S0.C["loai_khoi_train"]                         # [P17, P19] — cùng cụm khung gold E3 (QĐ 114)
DIEM = {"gate": 0.3, "iom": 0.5, "top_k": 10}          # điểm làm việc EXP-027 (chọn trên pilot, Phụ lục B EXP-027)
DAI_MEP = (0, 8, 16)                                   # k px dải sát mép mask sợi (README §2 bước 2a)
NHOM_TU_DONG = ("trong_bat_dinh", "anh_sach", "trung", "lech_hinh", "ngoai_cap")
NHOM_MAT = ("nen", "bong_phan_xa", "ket_cau_soi", "duong_toi_manh", "khac")
SEED_MAU = 20261104


def _w(p, o):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(o, ensure_ascii=False, indent=1), encoding="utf-8")


def _r(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def rf_cv(seed=0):
    """Dự đoán kiểm chéo RF-DETR Hydro 1 trên pilot (ảnh chấm không nằm trong train của lượt đó)."""
    raw = {}
    for f in (1, 2, 3, 4, 5):
        p = (ROOT / "runs/ALN-EXP-022/preds" / f"hydro1_f{f}_last.json") if seed == 0 and f <= 3 else \
            (ROOT / "runs/ALN-EXP-026/preds" / f"hydro1_s{seed}_f{f}_last.json")
        raw.update(_r(p))
    return raw


def _mask_gian(m, k):
    if k == 0:
        return m
    import cv2
    return cv2.dilate(m.astype(np.uint8), np.ones((2 * k + 1, 2 * k + 1), np.uint8)) > 0


def _tam_px(b):
    return int(round(b[1] + b[3] / 2)), int(round(b[0] + b[2] / 2))


def _trong_mask(b, m):
    y, x = _tam_px(b)
    return 0 <= y < m.shape[0] and 0 <= x < m.shape[1] and bool(m[y, x])


def nap_pilot():
    ds, ref, crops = A.nap()                           # E1 kiểm khoá b3
    ds = [a for a in ds if a["ma"] not in LOAI]
    _, _, rs = E1._du_lieu_lv("goi_lv_v23.jsonl")
    raw = rf_cv(0)
    G = {a["ma"]: [tuple(b) for _, b in E1._anh_lv(a, ref, rs.get(f"lv|{a['ma']}|x1|0"))[0]] for a in ds}
    R = {a["ma"]: S0.lay_nhap(raw[a["ma"]], gate=DIEM["gate"], iom=DIEM["iom"], top_k=DIEM["top_k"]) for a in ds}
    return ds, ref, crops, G, R


def _masks(ds):
    from PIL import Image
    out = {}
    for a in ds:
        mask = np.asarray(Image.open(ROOT / "runs/ALN-EXP-019/dai_cap/mask" / f"{a['ma']}.png")) > 0
        out[a["ma"]] = {k: _mask_gian(mask, k) for k in DAI_MEP}
    return out


def audit():
    ds, ref, crops, G, R = nap_pilot()
    U = S0.gop_u2(G, R)
    MK = _masks(ds)
    rows, vet = phan_loai(ds, ref, U, G, R, MK)
    _, h3, h5 = S0._cham(ds, ref, crops, U)            # thước chấm EXP-027 (đối chiếu số đếm audit)
    doi_chieu = {"thuoc_exp027": {"P03": h3["iou"]["p"], "R03": h3["iou"]["r"], "P05": h5["iou"]["p"], "R05": h5["iou"]["r"],
                                  "R_tam": h3["tam"]["r"], "box_anh": h3["box_moi_anh"]}}
    print("thước EXP-027 trên U2 pilot:", json.dumps(doi_chieu, ensure_ascii=False))
    xem = [x for x in rows if x["nhom"] == "can_xem"]
    random.Random(SEED_MAU).shuffle(xem)
    for n, x in enumerate(xem):
        x["ma_xem"] = f"X{n + 1:03d}"
    out = {"loai": "ALN-EXP-032 bước 1 audit — pilot 23 ảnh, U2 = GPT v2.3 + RF-DETR Hydro 1 (kiểm chéo seed 0), IoU 0,5 (CV-pilot)",
           "diem_lam_viec": DIEM, "loai_khoi": LOAI, "anh": len(ds), "vet": len(vet), **doi_chieu, "box": rows, "vet_gold": vet}
    _w(RUNS / "audit_tu_dong.json", out)
    luoi(xem, ds)
    tom(rows, vet)


def phan_loai(ds, ref, U, G, R, MK):
    """Mỗi box nháp → nhóm (TP / trong_bat_dinh / anh_sach / trung / lech_hinh / ngoai_cap / can_xem) ở IoU 0,5; mỗi vết → khớp + cờ mask."""
    CF = E1.CFG["cham"]
    no = (CF["tam_no_px"], CF["tam_no_ti_le"])
    rows, vet = [], []
    for a in ds:
        m = a["ma"]
        _, refs, bd, _ = E1._anh_lv(a, ref, None)
        mk = MK[m]
        g_set = set(G[m])
        ub = U[m]
        nguon = ["gpt" if b in g_set else "rf" for b in ub]
        khac = [any(S0._iomin(b, o) >= 0.5 for o in (R[m] if n == "gpt" else G[m])) for b, n in zip(ub, nguon)]
        mt = score.match([score.Pred(f"u{i}", "a", "x", tuple(b)) for i, b in enumerate(ub)],
                         [score.GoldBox(r["id"], "a", "x", tuple(r["box"])) for r in refs], iou=0.5, by_class=False)
        tp = {p: g for p, g, _ in mt.pairs}
        vet_khop = set(tp.values())
        vet_keo = set()                                # vết chưa khớp đã có 1 box "kéo sửa" — box sau trên vết đó = trùng
        for i, b in sorted(enumerate(ub), key=lambda x: -score.iou(x[1], max((r["box"] for r in refs), key=lambda r: score.iou(x[1], r), default=(0, 0, 1, 1)))):
            pid = f"u{i}"
            row = {"ma": m, "video": a["video"], "id": pid, "box": [round(v, 1) for v in b], "nguon": nguon[i], "dong_thuan": khac[i],
                   "trong_mask": {str(k): _trong_mask(b, mk[k]) for k in DAI_MEP}}
            tam_vet = [r for r in refs if tv.tam_trong(b, r["box"], *no)]
            if pid in tp:
                row["nhom"], row["vet"] = "TP", tp[pid]
            elif any(tv.tam_trong(b, x["box"], *no) for x in bd):
                row["nhom"] = "trong_bat_dinh"
            elif not refs:
                row["nhom"] = "anh_sach"
            elif any(r["id"] in vet_khop for r in tam_vet):
                row["nhom"], row["duplicate_of"] = "trung", next(r["id"] for r in tam_vet if r["id"] in vet_khop)
            elif tam_vet:
                r0 = max(tam_vet, key=lambda r: score.iou(b, r["box"]))
                if r0["id"] in vet_keo:
                    row["nhom"], row["duplicate_of"] = "trung", r0["id"]
                else:
                    row["nhom"], row["vet"] = "lech_hinh", r0["id"]
                    vet_keo.add(r0["id"])
            elif not row["trong_mask"]["16"]:
                row["nhom"] = "ngoai_cap"
            else:
                row["nhom"] = "can_xem"            # Claude xem crop, mù nguồn → nen / bong_phan_xa / ket_cau_soi / duong_toi_manh / khac
            rows.append(row)
        for r in refs:
            vet.append({"ma": m, "id": r["id"], "lop": r["lop"], "canh": r["canh"], "khop": r["id"] in vet_khop,
                        "mask_clipped_defect": {str(k): not _trong_mask(r["box"], mk[k]) for k in DAI_MEP}})
    return rows, vet


# ---------------------------------------------------------------- bước 2 lọc (QĐ 123: đo đủ mọi cấu hình, CV-pilot khám phá)
def gop(g, r, t=0.5):
    """U2 tổng quát: G ∪ R, bỏ box lồng / trùng IoMin ≥ t, GPT ưu tiên (t = 0,5 ≡ S0.gop_u2)."""
    out = {}
    for m in g:
        bx = sorted([(b, 2.0) for b in g[m]] + [(b, 1.0 - i * 1e-3) for i, b in enumerate(r.get(m, []))], key=lambda x: -x[1])
        keep = []
        for b in bx:
            if all(S0._iomin(b[0], k[0]) < t for k in keep):
                keep.append(b)
        out[m] = [b[0] for b in keep]
    return out


def _do(ds, ref, crops, U, G, R, MK, ten):
    k5, _ = A._cham_tap(ds, ref, crops, {m: [(f"p{n:03d}", b) for n, b in enumerate(v)] for m, v in U.items()}, S0.C5)
    h5 = A._tong(k5, ds, ref)
    k3, _ = A._cham_tap(ds, ref, crops, {m: [(f"p{n:03d}", b) for n, b in enumerate(v)] for m, v in U.items()}, S0.C3)
    h3 = A._tong(k3, ds, ref)
    ktc = tv.bootstrap(k5, "iou", 2000, SEED_MAU)
    lo = tv.loo(k5, "iou")
    rows, vet = phan_loai(ds, ref, U, G, R, MK)
    nh = Counter(x["nhom"] for x in rows)
    lop = {}
    for v in vet:
        lop.setdefault(v["lop"], [0, 0])
        lop[v["lop"]][0] += v["khop"]
        lop[v["lop"]][1] += 1
    return {"ten": ten, "P05": h5["iou"]["p"], "R05": h5["iou"]["r"], "P05_ktc": ktc["p"], "R05_ktc": ktc["r"],
            "R05_lovo": [min(x["r"] for x in lo.values() if x["r"] is not None), max(x["r"] for x in lo.values() if x["r"] is not None)],
            "P05_lovo": [min(x["p"] for x in lo.values() if x["p"] is not None), max(x["p"] for x in lo.values() if x["p"] is not None)],
            "R_tam": h3["tam"]["r"], "P03": h3["iou"]["p"], "box": len(rows), "box_anh": len(rows) / len(ds), "TP": nh.get("TP", 0),
            "fp_trung": nh.get("trung", 0), "fp_keo": nh.get("lech_hinh", 0),
            "fp_xoa": sum(v for k, v in nh.items() if k not in ("TP", "trong_bat_dinh", "trung", "lech_hinh")),
            "anh_sach": nh.get("anh_sach", 0), "vet_mat": sum(not v["khop"] for v in vet), "R05_lop": {k: f"{a}/{b}" for k, (a, b) in lop.items()}}


GPT3 = RUNS / "goi_lv_v23_3luot.jsonl"                 # lượt 1–2 GPT v2.3 ×1 trên pilot (QĐ 124); lượt 0 = E1 goi_lv_v23.jsonl


def gpt3():
    """2 lượt GPT v2.3 (×1) thêm trên 23 ảnh pilot cho (d) / (f) — QĐ 124, trần 0,6 USD lượt này."""
    ds, _, _, _, _ = nap_pilot()
    k = E1.CFG["kham_pha"]["v23"]
    goi = E1.Goi(GPT3, k["prompt"], k["sha256"])
    truoc = goi.usd()                                  # Goi đếm chi luỹ kế mọi lượt E1 → trần = đã chi + 0,6
    E1.CFG["chi_phi"]["tran_usd"] = truoc + 0.6
    E1.chay_song_song(goi, E1._viec_lv(ds, E1._crops_lv(), [1], [1, 2]))
    print(f"GPT 2 lượt thêm: {len(goi.ban)} lượt · lượt này {goi.usd() - truoc:.3f} USD (luỹ kế {goi.usd():.3f})", flush=True)


def _gpt_luot(ds, ref):
    """{ma: [box lượt 0, lượt 1, lượt 2]} (pixel ảnh gốc); thiếu tệp lượt 1–2 → None."""
    if not GPT3.exists():
        return None
    rs = {}
    for tep in (E1.RUNS / "goi_lv_v23.jsonl", GPT3):
        for x in tep.read_text(encoding="utf-8").splitlines():
            if x.strip():
                r = json.loads(x)
                if r["key"] not in rs or not r.get("error"):
                    rs[r["key"]] = r
    return {a["ma"]: [[tuple(b) for _, b in E1._anh_lv(a, ref, rs.get(f"lv|{a['ma']}|x1|{l}"))[0]] for l in (0, 1, 2)] for a in ds}


def _ho_tro(b, luot):
    """Số lượt GPT (trong 3) có box IoU ≥ 0,3 với b (tính cả lượt của chính b)."""
    return sum(any(score.iou(b, o) >= 0.3 for o in L) for L in luot)


def _gan(b, o):
    """'gần đó' (README v0.3 §2 2f, khoá trước): IoMin ≥ 0,3 hoặc khoảng cách tâm ≤ 0,5 × cạnh ngắn box b."""
    cx, cy, ox, oy = b[0] + b[2] / 2, b[1] + b[3] / 2, o[0] + o[2] / 2, o[1] + o[3] / 2
    return S0._iomin(b, o) >= 0.3 or ((cx - ox) ** 2 + (cy - oy) ** 2) ** 0.5 <= 0.5 * min(b[2], b[3])


def loc(seed=0):
    ds, ref, crops, G, _ = nap_pilot()
    raw = rf_cv(seed)
    GL = _gpt_luot(ds, ref)
    MK = _masks(ds)
    RF = lambda iom, k: {a["ma"]: S0.lay_nhap(raw[a["ma"]], gate=DIEM["gate"], iom=iom, top_k=k) for a in ds}  # noqa: E731
    R0 = RF(0.5, 10)
    base = gop(G, R0)
    cau = {"U2 gốc (IoMin 0,5 · top 10)": (base, R0)}
    for k in DAI_MEP:                                   # (a) lọc vùng cáp, giữ dải k px sát mép
        cau[f"(a) lọc mask sợi k={k}"] = ({m: [b for b in base[m] if _trong_mask(b, MK[m][k])] for m in base}, R0)
    for t in (0.3, 0.4):                                # (b) IoMin cả trong RF lẫn khi gộp
        Rt = RF(t, 10)
        cau[f"(b) IoMin {t}"] = (gop(G, Rt, t), Rt)
    R7 = RF(0.5, 7)                                     # (c) top K RF-DETR
    cau["(c) top 7"] = (gop(G, R7), R7)
    for t in (0.3, 0.4):                                # (b+c) ghép để tham khảo (QĐ 123: báo đủ, Andy chọn)
        Rt = RF(t, 7)
        cau[f"(b+c) IoMin {t} · top 7"] = (gop(G, Rt, t), Rt)
        cau[f"(a+b+c) mask k=8 · IoMin {t} · top 7"] = ({m: [b for b in v if _trong_mask(b, MK[m][8])] for m, v in gop(G, Rt, t).items()}, Rt)
    chac = {m: [b for b in base[m] if any(S0._iomin(b, o) >= 0.5 for o in (R0[m] if b in set(G[m]) else G[m]))] for m in base}
    cau["(e) chỉ tầng 'chắc' (GPT ∩ RF-DETR)"] = (chac, R0)
    if GL:
        lap = {m: [b for b in G[m] if _ho_tro(b, GL[m]) >= 2] for m in G}          # box GPT lặp ≥ 2 / 3 lượt
        # (d) cổng ảnh mềm: chặn cả ảnh khi RF-DETR không qua cổng (điểm cao nhất < 0,3) VÀ không box GPT nào lặp ≥ 2 / 3
        Gd = {m: ([] if not R0[m] and not lap[m] else G[m]) for m in G}
        cau["(d) cổng ảnh mềm"] = (gop(Gd, R0), R0)
        # (f) đồng ý cục bộ: giữ box GPT khi có box RF-DETR (mọi điểm, trước cổng) 'gần đó' HOẶC GPT lặp ≥ 2 / 3
        Gf = {m: [b for b in G[m] if b in lap[m] or any(_gan(b, tuple(o["box"])) for o in raw[m])] for m in G}
        cau["(f) đồng ý cục bộ"] = (gop(Gf, R0), R0)
        cau["(f') chỉ giữ box GPT lặp ≥ 2 / 3"] = (gop(lap, R0), R0)
        R7 = RF(0.5, 7)
        cau["(c+f) top 7 · đồng ý cục bộ"] = (gop(Gf, R7), R7)
        cau["(a+c+f) mask k=8 · top 7 · đồng ý cục bộ"] = ({m: [b for b in v if _trong_mask(b, MK[m][8])] for m, v in gop(Gf, R7).items()}, R7)
        cau["(a+c+d) mask k=8 · top 7 · cổng ảnh mềm"] = ({m: [b for b in v if _trong_mask(b, MK[m][8])] for m, v in gop(Gd, R7).items()}, R7)
        cau["(c+f') top 7 · GPT lặp ≥ 2 / 3"] = (gop(lap, R7), R7)
        cau["(a+c+f') mask k=8 · top 7 · GPT lặp ≥ 2 / 3"] = ({m: [b for b in v if _trong_mask(b, MK[m][8])] for m, v in gop(lap, R7).items()}, R7)
    kq = [_do(ds, ref, crops, U, G, Rr, MK, ten) for ten, (U, Rr) in cau.items()]
    out = {"loai": f"ALN-EXP-032 bước 2 lọc — CV-pilot khám phá (QĐ 123), 23 ảnh, RF-DETR Hydro 1 kiểm chéo seed {seed}, IoU 0,5",
           "seed": seed, "gpt_3_luot": bool(GL), "cau_hinh": kq}
    _w(RUNS / f"loc_s{seed}.json", out)
    if seed == 0:
        _w(HERE / "loc.json", out)
    for x in kq:
        print(f"{x['ten']:42s} P@0,5 {x['P05']:.3f} {tuple(round(v, 2) for v in x['P05_ktc'])} R@0,5 {x['R05']:.3f} "
              f"{tuple(round(v, 2) for v in x['R05_ktc'])} LOVO R {x['R05_lovo'][0]:.2f}–{x['R05_lovo'][1]:.2f} R tâm {x['R_tam']:.3f} "
              f"box/ảnh {x['box_anh']:.1f} xoá {x['fp_xoa']} trùng {x['fp_trung']} kéo {x['fp_keo']} mất {x['vet_mat']}", flush=True)
    return kq


def luoi(xem, ds):
    """Lưới crop mù nguồn (không ghi GPT / RF-DETR): box đỏ + ngữ cảnh 2× quanh box, mã X### để gán nhóm."""
    from PIL import Image, ImageDraw
    path = {a["ma"]: ROOT / E1.CFG["lv"]["anh"] / a["path"] for a in ds}
    O, N, COT = 320, 12, 4
    FIGS.mkdir(parents=True, exist_ok=True)
    for t in range(0, len(xem), N):
        trang = xem[t:t + N]
        can = Image.new("RGB", (COT * O, (N // COT) * (O + 18)), "white")
        d = ImageDraw.Draw(can)
        for j, x in enumerate(trang):
            im = Image.open(path[x["ma"]]).convert("RGB")
            bx, by, bw, bh = x["box"]
            s = max(bw, bh) * 0.9 + 40
            cx, cy = bx + bw / 2, by + bh / 2
            c = (max(0, cx - s), max(0, cy - s), min(im.width, cx + s), min(im.height, cy + s))
            o = im.crop(tuple(int(v) for v in c))
            k = O / max(o.width, o.height)
            o = o.resize((int(o.width * k), int(o.height * k)))
            ImageDraw.Draw(o).rectangle([(bx - c[0]) * k, (by - c[1]) * k, (bx + bw - c[0]) * k, (by + bh - c[1]) * k], outline=(255, 0, 0), width=3)
            px, py = (j % COT) * O, (j // COT) * (O + 18)
            can.paste(o, (px, py + 18))
            d.text((px + 3, py + 2), f"{x['ma_xem']} {x['ma']}", fill=(0, 0, 0))
        can.save(RUNS / f"luoi_can_xem_{t // N + 1}.png")


def tom(rows, vet, mat=None):
    nh = Counter(x["nhom"] if x["nhom"] != "can_xem" or not mat else mat.get(x["ma_xem"], "can_xem") for x in rows)
    theo_nguon = {n: dict(Counter(x["nhom"] if x["nhom"] != "can_xem" or not mat else mat.get(x["ma_xem"], "can_xem")
                                  for x in rows if x["nguon"] == n)) for n in ("gpt", "rf")}
    tp = nh.get("TP", 0)
    fp = sum(v for k, v in nh.items() if k not in ("TP", "trong_bat_dinh"))
    kq = {"box": len(rows), "theo_nhom": dict(nh), "theo_nguon": theo_nguon, "P05": tp / (tp + fp) if tp + fp else None,
          "R05": sum(v["khop"] for v in vet) / len(vet), "fp_xoa": sum(v for k, v in nh.items() if k not in ("TP", "trong_bat_dinh", "trung", "lech_hinh")),
          "fp_trung": nh.get("trung", 0), "fp_keo": nh.get("lech_hinh", 0),
          "dong_thuan": {"chac_box": sum(x["dong_thuan"] for x in rows), "chac_TP": sum(x["dong_thuan"] and x["nhom"] == "TP" for x in rows)},
          "loc_mask_mat_vet": {k: sum(v["mask_clipped_defect"][k] for v in vet) for k in map(str, DAI_MEP)},
          "loc_mask_bo_box": {k: {"TP": sum(not x["trong_mask"][k] and x["nhom"] == "TP" for x in rows),
                                  "sai": sum(not x["trong_mask"][k] and x["nhom"] not in ("TP", "trong_bat_dinh") for x in rows)} for k in map(str, DAI_MEP)}}
    print(json.dumps(kq, ensure_ascii=False, indent=1))
    return kq


# ---------------------------------------------------------------- bước 3 bộ xác minh (QĐ 124: nhãn âm = nhãn mắt Claude, CHƯA Andy kiểm)
DUONG = ("TP", "trung", "lech_hinh")                   # box máy nằm trên vết thật
AM = ("nen", "ket_cau_soi", "bong_phan_xa", "duong_toi_manh", "ngoai_cap", "anh_sach")   # box máy không có vết (khác / bất định: bỏ)
LE, MIN_LE, CO = 0.5, 64, 224                          # README v0.3 §2 bước 3: lề ngữ cảnh 50 % mỗi cạnh (≥ 64 px) · resize


def _crop(im, b, ve=False, co=CO):
    from PIL import ImageDraw
    x, y, w, h = b
    lx, ly = max(MIN_LE, LE * w), max(MIN_LE, LE * h)
    c = (int(max(0, x - lx)), int(max(0, y - ly)), int(min(im.width, x + w + lx)), int(min(im.height, y + h + ly)))
    o = im.crop(c)
    if ve:
        ImageDraw.Draw(o).rectangle([x - c[0], y - c[1], x + w - c[0], y + h - c[1]], outline=(255, 0, 0), width=3)
    k = co / max(o.width, o.height)
    return o.resize((max(1, int(o.width * k)), max(1, int(o.height * k))))


def _mau_xacminh():
    """Box máy (tập (ii)) + box người vẽ (tập (i)) với nhãn có vết / không và lượt quay."""
    d = _r(RUNS / "audit_tu_dong.json")
    mat = _r(RUNS / "nhan_mat_claude.json")["nhan"]
    ds, ref = E1.nap_lv()
    video = {a["ma"]: a["video"] for a in ds}
    may = []
    for x in d["box"]:
        g = mat.get(x.get("ma_xem"), x["nhom"]) if x["nhom"] == "can_xem" else x["nhom"]
        if g in DUONG or g in AM:
            may.append({"ma": x["ma"], "video": x["video"], "box": x["box"], "y": int(g in DUONG), "nhom": g, "nguon": x["nguon"]})
    nguoi = [{"ma": v["ma"], "video": video[v["ma"]], "box": list(ref[v["ma"]]["box"][int(v["id"].rsplit(":b", 1)[1])]["bbox"]), "y": 1, "nhom": "vet_nguoi"}
             for v in d["vet_gold"]]
    return may, nguoi


def xacminh():
    import torch
    from PIL import Image
    from sklearn.linear_model import LogisticRegression
    from sklearn.metrics import roc_auc_score
    from transformers import AutoModel
    may, nguoi = _mau_xacminh()
    A.G.preflight("train", images=sorted({x["ma"] for x in may + nguoi}), out_dir=RUNS / "guard" / "xacminh")   # FID-013: ảnh gold / cùng cụm gold → dừng
    ds, _ = E1.nap_lv()
    path = {a["ma"]: ROOT / E1.CFG["lv"]["anh"] / a["path"] for a in ds}
    ims = {m: Image.open(p).convert("RGB") for m, p in path.items() if m in {x["ma"] for x in may + nguoi}}
    # (a) DINOv2-small embedding CLS
    dv = AutoModel.from_pretrained(str(ROOT / "models/dinov2_small")).eval().to("cuda")
    mu, sd = torch.tensor([0.485, 0.456, 0.406]).view(3, 1, 1), torch.tensor([0.229, 0.224, 0.225]).view(3, 1, 1)

    def emb(xs):
        out = []
        for x in xs:
            o = _crop(ims[x["ma"]], x["box"]).resize((CO, CO))
            t = (torch.tensor(np.asarray(o), dtype=torch.float32).permute(2, 0, 1) / 255 - mu) / sd
            with torch.no_grad():
                out.append(dv(pixel_values=t[None].to("cuda")).last_hidden_state[0, 0].float().cpu().numpy())
        return np.stack(out)
    Em, En = emb(may), emb(nguoi)
    ym = np.array([x["y"] for x in may])
    vids = sorted({x["video"] for x in may})
    diem = {"dino_may": np.zeros(len(may)), "dino_nguoi": np.zeros(len(may))}
    am_idx = np.where(ym == 0)[0]
    for v in vids:                                       # kiểm chéo bỏ-một-lượt-quay (không trộn crop cùng lượt quay)
        te = np.array([x["video"] == v for x in may])
        tr = ~te
        c1 = LogisticRegression(max_iter=2000, C=1.0, class_weight="balanced").fit(Em[tr], ym[tr])
        diem["dino_may"][te] = c1.predict_proba(Em[te])[:, 1]
        tn = np.array([x["video"] != v for x in nguoi])   # tập (i): dương = box người vẽ, âm = box máy không vết
        X = np.vstack([En[tn], Em[tr & (ym == 0)]])
        y = np.r_[np.ones(tn.sum()), np.zeros((tr & (ym == 0)).sum())]
        c2 = LogisticRegression(max_iter=2000, C=1.0, class_weight="balanced").fit(X, y)
        diem["dino_nguoi"][te] = c2.predict_proba(Em[te])[:, 1]
    del dv
    torch.cuda.empty_cache()
    # (b) Qwen3-VL 2B có / không (prompt khoá prompt_xacminh_qwen.txt), điểm = P(Yes) / (P(Yes) + P(No)) ở token đầu
    from transformers import AutoModelForImageTextToText, AutoProcessor
    qd = ROOT / "models/qwen3vl_2b"
    q = AutoModelForImageTextToText.from_pretrained(str(qd), dtype=torch.float16, device_map="cpu").eval().to("cuda:0")
    pr = AutoProcessor.from_pretrained(str(qd))
    hoi = (HERE / "prompt_xacminh_qwen.txt").read_text(encoding="utf-8")
    tok = pr.tokenizer
    id_y, id_n = tok.encode("Yes", add_special_tokens=False)[0], tok.encode("No", add_special_tokens=False)[0]
    qs = []
    for x in may:
        o = _crop(ims[x["ma"]], x["box"], ve=True, co=448)
        msg = [{"role": "user", "content": [{"type": "image", "image": o}, {"type": "text", "text": hoi}]}]
        inp = pr.apply_chat_template(msg, add_generation_prompt=True, tokenize=True, return_dict=True, return_tensors="pt").to("cuda:0")
        with torch.no_grad():
            lg = q(**inp).logits[0, -1].float()
        p = torch.softmax(lg[[id_y, id_n]], 0)[0].item()
        qs.append(p)
    diem["qwen"] = np.array(qs)
    vram = round(torch.cuda.max_memory_reserved() / 2 ** 20)
    kq = {}
    for k, s in diem.items():
        auc = roc_auc_score(ym, s)
        theo = {g: roc_auc_score(np.r_[np.ones((ym == 1).sum()), np.zeros(sum(x["nhom"] == g for x in may))],
                                 np.r_[s[ym == 1], s[[x["nhom"] == g for x in may]]]) if any(x["nhom"] == g for x in may) else None for g in AM}
        duong = []
        for t in np.linspace(0, 1, 41):                 # bỏ box có điểm < t
            bo = s < t
            duong.append({"t": round(float(t), 3), "bo_box_sai": int((bo & (ym == 0)).sum()), "bo_TP": int(sum(bo[i] for i, x in enumerate(may) if x["nhom"] == "TP")),
                          "bo_tren_vet": int((bo & (ym == 1)).sum())})
        kq[k] = {"auroc": auc, "auroc_theo_nhom_am": theo, "duong": duong}
    out = {"loai": "ALN-EXP-032 bước 3 bộ xác minh — CV-pilot khám phá (QĐ 123 / 124), 23 ảnh, kiểm chéo bỏ-một-lượt-quay; "
                   "nhãn âm = nhãn mắt Claude, CHƯA Andy kiểm", "so_box_may": len(may), "duong": int(ym.sum()), "am": int((ym == 0).sum()),
           "so_vet_nguoi": len(nguoi), "vram_dinh_mb": vram, "ket_qua": kq,
           "diem": [{**{k: x[k] for k in ("ma", "box", "nhom", "nguon", "y")}, **{k: float(diem[k][i]) for k in diem}} for i, x in enumerate(may)]}
    _w(RUNS / "xacminh.json", out)
    _w(HERE / "xacminh.json", {k: v for k, v in out.items() if k != "diem"})
    for k, v in kq.items():
        print(k, "AUROC", round(v["auroc"], 3), {g: (round(a, 2) if a is not None else None) for g, a in v["auroc_theo_nhom_am"].items()}, flush=True)
        tot = None
        for row in v["duong"]:
            if row["bo_TP"] <= 2 and row["bo_box_sai"]:
                tot = row
        v["tot_nhat_mat_toi_da_2_TP"] = tot
        print("   bỏ nhiều box sai nhất khi mất ≤ 2 TP:", tot, flush=True)
    _w(HERE / "xacminh.json", {k: v for k, v in out.items() if k != "diem"})
    ve_xacminh(kq, out)


def ve_xacminh(kq, out):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    TEN = {"dino_may": "DINOv2 + logistic (học box máy)", "dino_nguoi": "DINOv2 + logistic (dương = box người vẽ)", "qwen": "Qwen3-VL 2B có / không"}
    MAU = {"dino_may": "#2a78d6", "dino_nguoi": "#1baf7a", "qwen": "#eb6834"}
    fig, ax = plt.subplots(figsize=(8, 5))
    for k, v in kq.items():
        xs = [r["bo_box_sai"] for r in v["duong"]]
        ys = [r["bo_TP"] for r in v["duong"]]
        ax.plot(xs, ys, "-o", ms=3, color=MAU[k], label=f"{TEN[k]} · AUROC {v['auroc']:.2f}")
    ax.set_xlabel(f"số box sai bỏ được (trong {out['am']} box không vết)")
    ax.set_ylabel("số box ĐÚNG (TP) bị bỏ theo  → vết mất")
    ax.set_title("EXP-032 bước 3 — bộ xác minh: bỏ box sai đổi lấy mất vết (kiểm chéo theo lượt quay, nhãn âm chưa Andy kiểm)", fontsize=8.5)
    ax.legend(fontsize=8, frameon=False)
    ax.grid(alpha=0.25)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(FIGS / "xacminh_duong.png", dpi=130)


# ---------------------------------------------------------------- bước 4 lô quyết định Q4 (QĐ 125 cấu hình khoá · QĐ 126 lô · QĐ 127 tiền)
Q4 = RUNS / "q4"
Q4_DS, Q4_DS_SHA = RUNS / "lo_quyet_dinh.json", "6c8739bcea7a291244346a435118d629dc67de5e4d16bc7a2dd372bdeffe0b44"
Q4_NHAN, Q4_NHAN_SHA = ROOT / "runs/ALN-135/cvat/q4_khoa_20261104.json", "a5a13fa8b81c5793421baf7d7affa34a3ac917eeec8819f7d6b93aeee26cde1e"
SEEDS_Q4 = (0, 1, 2)                                   # model p23_hydro1 s0–s2 của EXP-027 (train cả 23 ảnh pilot) — không train lại


def _sha(p):
    import hashlib
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def nap_q4():
    if _sha(Q4_DS) != Q4_DS_SHA or _sha(Q4_NHAN) != Q4_NHAN_SHA:
        raise SystemExit("DỪNG: danh sách / nhãn Q4 lệch sha khoá")
    ds = [{"ma": a["ma"], "path": a["path"], "sha256": a["sha256"], "video": a["run"], "thu_muc": a["thu_muc"]} for a in _r(Q4_DS)["anh"]]
    ref = _r(Q4_NHAN)["anh"]
    if len(ds) != 30 or sum(len(v["box"]) for v in ref.values()) != 55:
        raise SystemExit("DỪNG: Q4 lệch 30 ảnh / 55 box")
    return ds, ref


def _va_e1_q4(ds, ref):
    """Như S0._va_e1 nhưng ghi vào runs/ALN-EXP-032/q4 (không đụng EXP-019 / 027)."""
    import copy
    f_ds, f_ref = Q4 / "e1_ds.json", Q4 / "e1_ref.json"
    _w(f_ds, {"anh": ds})
    _w(f_ref, {"anh": ref})
    c = copy.deepcopy(S0.E1_CFG)
    c["lv"].update(danh_sach=str(f_ds.relative_to(ROOT)), danh_sach_sha256=_sha(f_ds), tham_chieu=str(f_ref.relative_to(ROOT)),
                   tham_chieu_sha256=_sha(f_ref), so_anh=len(ds), so_box=sum(len(v["box"]) for v in ref.values()),
                   so_bat_dinh=sum(len(v["bat_dinh"]) for v in ref.values()))
    E1.CFG, E1.RUNS = c, Q4
    E1.kiem_khoa = lambda: None                        # sha đã kiểm ở nap_q4() + tệp vá vừa ghi


def q4_dai_cap():
    ds, ref = nap_q4()
    S0._va_qwen()
    _va_e1_q4(ds, ref)
    E1.buoc_dai_cap()


def q4_gpt():
    """GPT v2.3 ×1, 3 lượt (0, 1, 2) trên 30 ảnh Q4 — QĐ 127, trần lượt này 0,9 USD."""
    ds, ref = nap_q4()
    _va_e1_q4(ds, ref)
    k = S0.E1_CFG["kham_pha"]["v23"]
    goi = E1.Goi(Q4 / "goi_q4_v23_3luot.jsonl", k["prompt"], k["sha256"])
    truoc = goi.usd()
    E1.CFG["chi_phi"]["tran_usd"] = truoc + 0.9
    E1.chay_song_song(goi, E1._viec_lv(ds, E1._crops_lv(), [1], [0, 1, 2]))
    print(f"GPT Q4: {len(goi.ban)} lượt · lượt này {goi.usd() - truoc:.3f} USD", flush=True)


def q4_rf():
    from PIL import Image
    import rfdetr
    ds, ref = nap_q4()
    crops = {r["ma"]: r["crop_xyxy"] for r in _r(Q4 / "dai_cap" / "dai_cap.json")["anh"]}
    for s in SEEDS_Q4:
        p = Q4 / "preds" / f"p23_hydro1_s{s}.json"
        if p.exists():
            continue
        info = _r(ROOT / "runs/ALN-EXP-027/models" / f"p23_hydro1_s{s}" / "train_info.json")
        m = rfdetr.RFDETRSmall(pretrain_weights=str(ROOT / info["last"]))
        out = {}
        for a in ds:
            im = Image.open(ROOT / S0.E1_CFG["lv"]["anh"] / a["path"]).convert("RGB")
            got = []
            for t in A.square_tiles(crops[a["ma"]], *im.size, A.C["tile"]["size"], A.C["tile"]["overlap"]):
                dd = m.predict(im.crop(tuple(int(round(v)) for v in t)), threshold=A.C["predict"]["min_score"])
                for (x1, y1, x2, y2), sc in zip(dd.xyxy, dd.confidence):
                    got.append({"box": [float(x1) + t[0], float(y1) + t[1], float(x2 - x1), float(y2 - y1)], "score": float(sc)})
            out[a["ma"]] = A.nms_keep(got, A.C["predict"]["nms_iou"])
        _w(p, out)
        print(f"RF-DETR p23_hydro1_s{s}: {sum(len(v) for v in out.values())} box thô", flush=True)


def q4_cham():
    """Một lượt chấm (QĐ 125 khoá trước): U2 gốc vs cấu hình khoá; thêm 2 thành phần riêng làm chẩn đoán."""
    ds, ref = nap_q4()
    _va_e1_q4(ds, ref)
    from PIL import Image
    crops = {r["ma"]: r["crop_xyxy"] for r in _r(Q4 / "dai_cap" / "dai_cap.json")["anh"]}
    MK = {}
    for a in ds:
        mask = np.asarray(Image.open(Q4 / "dai_cap" / "mask" / f"{a['ma']}.png")) > 0
        MK[a["ma"]] = {k: _mask_gian(mask, k) for k in DAI_MEP}
    rs = {}
    for x in (Q4 / "goi_q4_v23_3luot.jsonl").read_text(encoding="utf-8").splitlines():
        if x.strip():
            r = json.loads(x)
            if r["key"] not in rs or not r.get("error"):
                rs[r["key"]] = r
    GL = {a["ma"]: [[tuple(b) for _, b in E1._anh_lv(a, ref, rs.get(f"lv|{a['ma']}|x1|{l}"))[0]] for l in (0, 1, 2)] for a in ds}
    G = {m: v[0] for m, v in GL.items()}
    lap = {m: [b for b in G[m] if _ho_tro(b, GL[m]) >= 2] for m in G}
    kq = {}
    for s in SEEDS_Q4:
        raw = _r(Q4 / "preds" / f"p23_hydro1_s{s}.json")
        RF = lambda iom, k: {a["ma"]: S0.lay_nhap(raw[a["ma"]], gate=DIEM["gate"], iom=iom, top_k=k) for a in ds}  # noqa: E731
        R10, R7 = RF(0.5, 10), RF(0.5, 7)
        cau = {"U2 gốc (EXP-027)": (gop(G, R10), R10),
               "chẩn đoán: top 7": (gop(G, R7), R7),
               "chẩn đoán: GPT lặp ≥ 2/3": (gop(lap, R10), R10),
               "QĐ 125 KHOÁ: top 7 · GPT lặp ≥ 2/3 · mask k=8": ({m: [b for b in v if _trong_mask(b, MK[m][8])] for m, v in gop(lap, R7).items()}, R7)}
        kq[str(s)] = [_do(ds, ref, crops, U, G, Rr, MK, ten) for ten, (U, Rr) in cau.items()]
    tb = {}
    for i, ten in enumerate(kq["0"]):
        xs = [kq[str(s)][i] for s in SEEDS_Q4]
        tb[ten["ten"]] = {k: float(np.mean([x[k] for x in xs])) for k in ("P05", "R05", "R_tam", "box_anh", "fp_xoa", "fp_trung", "fp_keo", "vet_mat")}
        tb[ten["ten"]]["min_max"] = {k: [min(x[k] for x in xs), max(x[k] for x in xs)] for k in ("P05", "R05", "fp_xoa", "vet_mat")}
    out = {"loai": "ALN-EXP-032 bước 4 — lô quyết định Q4 (30 ảnh kho chưa xem, QĐ 126), MỘT lượt chấm cấu hình khoá QĐ 125; "
                   "deployment-shift unverified (cùng lượt quay với pilot, khác cụm khung)", "anh": len(ds), "vet": sum(len(v["box"]) for v in ref.values()),
           "anh_khong_vet": sum(not v["box"] for v in ref.values()), "seeds": SEEDS_Q4, "theo_seed": kq, "trung_binh_3_seed": tb}
    _w(RUNS / "q4_ket_qua.json", out)
    _w(HERE / "q4_ket_qua.json", out)
    for ten, v in tb.items():
        print(f"{ten:48s} P@0,5 {v['P05']:.3f} {v['min_max']['P05']} R@0,5 {v['R05']:.3f} {v['min_max']['R05']} R tâm {v['R_tam']:.3f} "
              f"box/ảnh {v['box_anh']:.1f} xoá {v['fp_xoa']:.1f} {v['min_max']['fp_xoa']} trùng {v['fp_trung']:.1f} kéo {v['fp_keo']:.1f} "
              f"vết mất {v['vet_mat']:.1f} {v['min_max']['vet_mat']}", flush=True)
    for s in SEEDS_Q4:
        for x in kq[str(s)]:
            print(f"  s{s} {x['ten']:46s} P {x['P05']:.3f} KTC {tuple(round(v, 2) for v in x['P05_ktc'])} R {x['R05']:.3f} KTC {tuple(round(v, 2) for v in x['R05_ktc'])} "
                  f"LOVO R {x['R05_lovo'][0]:.2f}–{x['R05_lovo'][1]:.2f} xoá {x['fp_xoa']} mất {x['vet_mat']}", flush=True)


def audit_tong():
    d = _r(RUNS / "audit_tu_dong.json")
    mat = _r(RUNS / "nhan_mat_claude.json")["nhan"]
    for x in d["box"]:
        if x["nhom"] == "can_xem":
            if mat.get(x["ma_xem"]) not in NHOM_MAT:
                raise SystemExit(f"DỪNG: {x['ma_xem']} chưa gán nhóm mắt hợp lệ")
    kq = tom(d["box"], d["vet_gold"], mat)
    sai = [x for x in d["box"] if x["nhom"] not in ("TP",)]
    rd = random.Random(SEED_MAU)
    mau = []
    for g in sorted({(x["nhom"] if x["nhom"] != "can_xem" else mat[x["ma_xem"]]) for x in sai}):
        xs = [x for x in sai if (x["nhom"] if x["nhom"] != "can_xem" else mat[x["ma_xem"]]) == g]
        mau += [dict(x, nhom_claude=g) for x in rd.sample(xs, max(1, round(0.2 * len(xs))))]
    out = {**{k: v for k, v in d.items() if k not in ("box", "vet_gold")}, "tong": kq, "mau_andy_20pct": [
        {k: x[k] for k in ("ma", "id", "box", "nhom_claude", "ma_xem") if k in x} for x in mau]}
    _w(RUNS / "audit.json", out)
    _w(HERE / "audit.json", out)
    ve(kq)


def ve(kq):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    TEN = {"TP": "đúng @ 0,5", "trung": "trùng trên vết đã khớp (xoá)", "lech_hinh": "lệch hình (kéo sửa)", "anh_sach": "ảnh không vết",
           "ngoai_cap": "ngoài sợi cáp", "nen": "nền trên thân cáp", "bong_phan_xa": "bóng / phản xạ", "ket_cau_soi": "kết cấu / khe sợi",
           "duong_toi_manh": "đường tối mảnh", "khac": "khác", "trong_bat_dinh": "trong vùng bất định (không tính)"}
    MAU = {"TP": "#2a9d55", "trung": "#f4a261", "lech_hinh": "#e9c46a", "anh_sach": "#d62828", "ngoai_cap": "#7b2cbf", "nen": "#6c757d",
           "bong_phan_xa": "#4895ef", "ket_cau_soi": "#90be6d", "duong_toi_manh": "#343a40", "khac": "#c9c8c2", "trong_bat_dinh": "#e5e5e5"}
    fig, ax = plt.subplots(figsize=(12, 3.6))
    for y, n in enumerate(("gpt", "rf")):
        x0 = 0
        for k in TEN:
            v = kq["theo_nguon"][n].get(k, 0)
            if v:
                ax.barh(y, v, left=x0, color=MAU[k], label=TEN[k] if y == 0 or k not in kq["theo_nguon"]["gpt"] else None)
                ax.text(x0 + v / 2, y, str(v), ha="center", va="center", fontsize=8, color="white" if k in ("TP", "anh_sach", "ngoai_cap", "nen", "duong_toi_manh") else "black")
                x0 += v
    ax.set_yticks([0, 1], ["box từ GPT v2.3", "box từ RF-DETR Hydro 1"])
    ax.set_xlabel(f"số box U2 trên 23 ảnh pilot (P @ 0,5 = {kq['P05']:.3f} · R @ 0,5 = {kq['R05']:.3f}, kiểm chéo)")
    ax.legend(fontsize=7.5, frameon=False, ncol=4, loc="upper center", bbox_to_anchor=(0.5, -0.28))
    ax.set_title("EXP-032 bước 1 — box của nháp gộp U2 đến từ đâu (IoU 0,5)", fontsize=10)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    FIGS.mkdir(parents=True, exist_ok=True)
    fig.savefig(FIGS / "audit_nguyen_nhan.png", dpi=130)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--buoc", required=True, choices=["audit", "audit_tong", "loc", "gpt3", "xacminh", "q4_dai_cap", "q4_gpt", "q4_rf", "q4_cham"])
    ap.add_argument("--seed", type=int, default=0)
    a_ = ap.parse_args()
    if a_.buoc == "loc":
        loc(a_.seed)
    else:
        {"audit": audit, "audit_tong": audit_tong, "gpt3": gpt3, "xacminh": xacminh, "q4_dai_cap": q4_dai_cap, "q4_gpt": q4_gpt,
         "q4_rf": q4_rf, "q4_cham": q4_cham}[a_.buoc]()
