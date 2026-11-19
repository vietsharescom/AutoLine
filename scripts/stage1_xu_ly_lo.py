"""Stage 1 OPERATE — bước ⑤ + ⑥ tự động (AIMS §15.4 / §15.4b · QĐ 381 / 382): nhận kết quả Andy chấm một lô → chỉ số vận hành
→ nhãn đã xác nhận tích luỹ (đầu vào RF-DETR Stage 2) → bảng theo dõi qua lô → đề xuất / áp ngưỡng 3 vùng theo cáp.

    python scripts/stage1_xu_ly_lo.py --lo Y143                 # tìm verify_ket_qua*.json của lô trong review/ hoặc ~/Downloads
    python scripts/stage1_xu_ly_lo.py --lo Y143 --tep <đường dẫn>
    python scripts/stage1_xu_ly_lo.py --tong [--ap]             # bảng theo dõi + đề xuất ngưỡng theo cáp (--ap: ghi YAML, QĐ 382)

Nhãn tích luỹ (runs/STAGE1/nhan_tich_luy/): CHỈ quyết định Andy trên trang chấm (giu · chap_nhan · bo · trung · vẽ thêm),
có provenance (sha tệp chấm, sha danh sách, sha chuẩn). KHÔNG phải Gold / ground truth. Lô registry ghi "CHẶN TRAIN" →
`duoc_train: false` (không vào coco_train.json) cho tới khi Andy quyết (QĐ 382 mục 5). Không xoá / ghi đè tệp chấm.
QĐ 383: vai trò theo video (`danh_gia` giữ riêng → coco_danh_gia.json · `train_hieu_chinh` → coco_train.json + chỉnh ngưỡng);
train RF-DETR chỉ khi `san_sang_train` (lifecycle.yaml `dieu_kien_train_rf`: chất lượng + phân bố lớp, không chỉ số ảnh).
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import sys
from collections import Counter, defaultdict
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
S1 = ROOT / "runs/STAGE1"
TICH = S1 / "nhan_tich_luy"
LC_P = ROOT / "configs/lifecycle.yaml"
CK_P = ROOT / "configs/chuan_v02_khoa.yaml"
DS_P = ROOT / "configs/data_sources.yaml"
MAC_DINH = {"do": "giu", "cam": "giu", "xam": "chap_nhan"}       # nút "Máy đúng cả ảnh" (trang_duyet_b10)
DA_QUYET = {"giu", "chap_nhan", "bo", "trung"}


def _sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def _j(p: Path):
    return json.loads(p.read_text(encoding="utf-8"))


# ---------------------------------------------------------------- nhận tệp chấm
def la_cua_lo(vf: dict, lo: str) -> bool:
    return bool(vf.get("roi")) and all(k.startswith(f"{lo}-") for k in vf["roi"])


def tim_tep(lo: str, tep: str | None = None) -> Path | None:
    """Tệp chấm mới nhất (theo `luc`) của lô: --tep · review/verify_ket_qua*.json · ~/Downloads/verify_ket_qua*.json."""
    if tep:
        return Path(tep)
    ung = list((S1 / f"lo_{lo}" / "review").glob("verify_ket_qua*.json")) + list((Path.home() / "Downloads").glob("verify_ket_qua*.json"))
    hop = []
    for p in ung:
        try:
            vf = _j(p)
        except Exception:
            continue
        if la_cua_lo(vf, lo):
            hop.append((vf.get("luc", ""), p))
    return max(hop)[1] if hop else None


def nhan_vao_review(lo: str, p: Path) -> Path:
    """Chép tệp chấm vào review/ (không ghi đè: khác nội dung → tên kèm sha)."""
    rv = S1 / f"lo_{lo}" / "review"
    dich = rv / "verify_ket_qua.json"
    if p.resolve() == dich.resolve():
        return dich
    if dich.exists() and _sha(dich) != _sha(p):
        dich = rv / f"verify_ket_qua_{_sha(p)[:8]}.json"
    if not dich.exists():
        shutil.copy2(p, dich)
    return dich


def xam_da_xem(r: dict) -> bool:
    """Mục ⚪ (đóng sẵn) đã được mở trong lượt chấm: cờ cuối `mo_duoi_nguong` hoặc có sự kiện mở trong log."""
    return bool(r.get("mo_duoi_nguong")) or any(len(e) > 1 and e[1] == "mo_duoi_nguong" for e in r.get("log") or [])


def nguoi_da_xem(d: dict, r: dict) -> bool:
    """Tin #2406: box ⚪ được "Máy đúng cả ảnh" gán ◐ khi mục ⚪ CHƯA mở = quyết định máy, người chưa nhìn → không phải xác nhận người."""
    return not (d.get("co") == "xam" and d.get("nguon_qd") == "dong_y_may" and not xam_da_xem(r))


# ---------------------------------------------------------------- chỉ số §15.4b
def chi_so(vf: dict, may: dict, goi: dict) -> dict:
    mb = {b["id"]: b for b in may.get("box", [])}
    cap_anh = {r["ma"]: r.get("cap") for r in goi.get("roi", [])}
    n_anh, giay, nhap, xem, trung, them, tong_qd = 0, [], 0, 0, 0, 0, 0
    tq_dung, tq_n, lop_ok, lop_n = 0, 0, 0, 0
    theo_cap = defaultdict(lambda: Counter())
    qd_dem, nguon_dem, xam_chua_xem = Counter(), Counter(), 0
    qd_lop, qd_cap = defaultdict(Counter), defaultdict(Counter)            # Tin #2407 §VI.5: quyết định theo lớp máy / theo cáp (drift giữa lô)
    mu = {g["ma"] for g in goi.get("roi", []) if g.get("ve_mu")}
    for ma, r in vf["roi"].items():
        dx = r.get("de_xuat", [])
        if ma in mu:
            continue                                                     # ảnh VẼ MÙ: tính riêng ở danh_gia_mu (Tin #2409)
        if not any(d.get("qd") for d in dx) and not r.get("them"):
            continue                                                     # ảnh chưa mở
        n_anh += 1
        giay.append(float(r.get("active_seconds") or 0))
        them += len(r.get("them") or [])
        for d in dx:
            nhap += 1
            q = d.get("qd")
            qd_dem[q or "chua_cham"] += 1
            k = (q or "chua_cham") if nguoi_da_xem(d, r) else "may_tu_chap_nhan_chua_xem"
            qd_lop[d.get("lop_may") or "?"][k] += 1
            qd_cap[(mb.get(d["id"]) or {}).get("cap") or cap_anh.get(ma) or "?"][k] += 1
            if q:
                nguon_dem[d.get("nguon_qd") or "?"] += 1
                tong_qd += 1
            trung += q == "trung"
            co = d.get("co")
            if co == "chua_do" or (q and q != MAC_DINH.get(co, q)) or d.get("box") or d.get("lop"):
                xem += 1                                                 # 🟡, hoặc 🔴/⚪ Andy phải sửa
            if q and not nguoi_da_xem(d, r):
                xam_chua_xem += 1                                        # máy tự xác nhận chính mình → không tính "tự quyết đúng"
                continue
            if co in ("do", "xam") and q in ("giu", "chap_nhan", "bo"):
                ok = (q == "giu") if co == "do" else (q in ("chap_nhan", "bo"))
                tq_n += 1
                tq_dung += ok
                cp = (mb.get(d["id"]) or {}).get("cap") or cap_anh.get(ma) or "?"
                theo_cap[cp][f"{co}_{'dung' if ok else 'sai'}"] += 1
            if q == "giu" and d.get("nguon") == "RF_DETR":
                lop_n += 1
                lop_ok += (not d.get("lop")) or d.get("lop") == d.get("lop_may")
    cs = {
        "n_anh": n_anh,
        "cong_s_anh": round(sum(giay) / n_anh, 1) if n_anh else None,
        "box_nhap_anh": round(nhap / n_anh, 2) if n_anh else None,
        "box_nguoi_xem_anh": round(xem / n_anh, 2) if n_anh else None,
        "may_tu_quyet_dung": round(tq_dung / tq_n, 3) if tq_n else None,
        "lop_chap_nhan": round(lop_ok / lop_n, 3) if lop_n else None,
        "ve_them_anh": round(them / n_anh, 2) if n_anh else None,
        "box_trung": round(trung / tong_qd, 3) if tong_qd else None,
        "xam_dong_y_chua_xem": xam_chua_xem,
        "theo_lop": {k: dict(v) for k, v in qd_lop.items()}, "theo_cap": {k: dict(v) for k, v in qd_cap.items()},
        "_dem": {"qd": dict(qd_dem), "nguon_qd": dict(nguon_dem), "tu_quyet": [tq_dung, tq_n], "lop": [lop_ok, lop_n],
                 "theo_cap": {k: dict(v) for k, v in theo_cap.items()}},
    }
    return cs


def _iou(a, b):
    ax1, ay1, bx1, by1 = a[0] + a[2], a[1] + a[3], b[0] + b[2], b[1] + b[3]
    iw, ih = max(0, min(ax1, bx1) - max(a[0], b[0])), max(0, min(ay1, by1) - max(a[1], b[1]))
    u = a[2] * a[3] + b[2] * b[3] - iw * ih
    return iw * ih / u if u > 0 else 0.0


def danh_gia_mu(vf: dict, may: dict, goi: dict) -> dict:
    """Tin #2409: máy (box nháp B đã ẨN khi người vẽ) so GT VẼ MÙ — nhãn ĐỘC LẬP với đề xuất máy. Chỉ ảnh đã bấm "Xong ảnh này".
    Video model đã thấy (model_video_exposed) → đây là recall độc lập NHÃN, KHÔNG phải tổng quát hoá sang video mới."""
    mu = {g["ma"] for g in goi.get("roi", []) if g.get("ve_mu")}
    theo = defaultdict(list)
    for b in may.get("box", []):
        x0, y0, x1, y1 = b["box_xyxy"]
        theo[b["anh"]].append([x0, y0, x1 - x0, y1 - y0])
    out = {"n_anh": 0, "n_gt": 0, "nhan_doc_lap_voi_may": True, "video_model_da_thay": None, "giay": []}   # cờ video: xu_ly_lo điền từ registry
    for ng in (0.3, 0.5):
        tp = fp = fn = 0
        sot = []
        for ma in sorted(mu):
            r = vf["roi"].get(ma) or {}
            if not any(len(e) > 1 and e[1] == "xong_ve_mu" for e in r.get("log") or []):
                continue
            gt = [t["box"] for t in r.get("them") or []]
            pd = theo.get(ma, [])
            cap = sorted(((_iou(g, p), i, k) for i, g in enumerate(gt) for k, p in enumerate(pd)), reverse=True)
            dg, dp = set(), set()
            for v, i, k in cap:
                if v < ng:
                    break
                if i not in dg and k not in dp:
                    dg.add(i), dp.add(k)
            tp, fp, fn = tp + len(dg), fp + len(pd) - len(dp), fn + len(gt) - len(dg)
            sot += [{"anh": ma, "box": gt[i]} for i in range(len(gt)) if i not in dg]
            if ng == 0.3:
                out["n_anh"] += 1
                out["n_gt"] += len(gt)
                out["giay"].append(r.get("active_seconds"))
        out[f"iou_{ng}"] = {"tp": tp, "fp": fp, "fn": fn, "R": round(tp / (tp + fn), 3) if tp + fn else None,
                            "P": round(tp / (tp + fp), 3) if tp + fp else None, "bo_sot": sot}
    return out


def canh_bao(cs: dict, truoc: list[dict], lc: dict) -> list[str]:
    """So chỉ số với `do_luong_van_hanh.chi_so[].may` (lifecycle.yaml). `truoc` = chỉ số các lô trước (cũ → mới)."""
    out = []
    for c in lc["do_luong_van_hanh"]["chi_so"]:
        m, k = c.get("may") or {}, c["id"]
        v = cs.get(k)
        if v is None or not m:
            continue
        if m["phep"] == "tang_2_lo":
            dd = [t.get(k) for t in truoc[-2:] if t.get(k) is not None] + [v]
            if len(dd) == 3 and dd[0] < dd[1] < dd[2]:
                out.append(f"{k} tăng 2 lô liền: {dd}")
            continue
        nguong = m["so"] * (cs.get("box_nhap_anh") or 0) if m.get("theo") == "ti_le_box_nhap" else m["so"]
        if (m["phep"] == ">" and v > nguong) or (m["phep"] == "<" and v < nguong) or (m["phep"] == ">=" and v >= nguong):
            out.append(f"{k} = {v} ({c['canh_bao']})")
    return out


# ---------------------------------------------------------------- nhãn đã xác nhận
def chan_train(lo: str) -> bool:
    ds = yaml.safe_load(DS_P.read_text(encoding="utf-8"))
    for nhom in ds.values():
        if isinstance(nhom, list):
            for r in nhom:
                if isinstance(r, dict) and str(r.get("ma_tap", "")).lower() == f"ca-lv-{lo.lower()}":
                    return "CHẶN TRAIN" in str(r.get("ghi_chu", "")).upper() or r.get("vai_tro") == "gold"
    return False


def video_model_da_thay(lo: str) -> bool | None:
    """Registry ghi `model_video_exposed` cho lô → True (model p23 đã thấy video) · không đăng ký → None (UNKNOWN)."""
    ds = yaml.safe_load(DS_P.read_text(encoding="utf-8"))
    for nhom in ds.values():
        if isinstance(nhom, list):
            for r in nhom:
                if isinstance(r, dict) and str(r.get("ma_tap", "")).lower() == f"ca-lv-{lo.lower()}":
                    return "model_video_exposed" in str(r.get("ghi_chu", ""))
    return None


def vai_tro(video: str | None, lc: dict | None = None) -> str:
    """QĐ 383: vai trò theo VIDEO, ổn định qua mọi lô — `danh_gia` (giữ riêng, không train, không chỉnh ngưỡng) hoặc `train_hieu_chinh`."""
    lc = lc or yaml.safe_load(LC_P.read_text(encoding="utf-8"))
    t = lc["do_luong_van_hanh"]["tach_du_lieu"]
    h = int(hashlib.sha256(f"{t['hat_giong']}:{video}".encode()).hexdigest(), 16) % 10000
    return "danh_gia" if h < float(t["ti_le_danh_gia"]) * 10000 else "train_hieu_chinh"


def _lo_nhan():
    for p in sorted(TICH.glob("*.json")):
        if not p.name.startswith(("tong", "coco")):
            yield _j(p)


def san_sang_train(lc: dict | None = None) -> dict:
    """QĐ 383 mục 7: train RF-DETR chỉ khi đủ CẢ chất lượng + phân bố lớp (`dieu_kien_train_rf`), không chỉ số ảnh."""
    lc = lc or yaml.safe_load(LC_P.read_text(encoding="utf-8"))
    dk = lc["do_luong_van_hanh"]["dieu_kien_train_rf"]
    anh, lop, video, co_loi, chua_chac, da_xem, co_dg = 0, Counter(), set(), 0, 0, 0, False
    for L in _lo_nhan():
        chua_chac += L.get("dem_chua_chac", 0)
        da_xem += L.get("dem_da_xem", 0)
        for a in L["anh"]:
            co_dg |= a.get("vai_tro") in ("danh_gia", "danh_gia_mu") and a["du"]
            if not (L.get("duoc_train") and a["du"] and a.get("vai_tro") == "train_hieu_chinh"):
                continue
            anh += 1
            video.add(a.get("video"))
            loi = [n for n in a["nhan"] if n["muc"] == "loi"]
            co_loi += bool(loi)
            lop.update(n["lop"] for n in loi)
    tong_loi = sum(lop.values())
    thieu = []
    if anh < dk["min_anh_du"]:
        thieu.append(f"ảnh đủ {anh} / {dk['min_anh_du']}")
    if tong_loi < dk.get("min_box_loi_tong", 0):
        thieu.append(f"box lỗi {tong_loi} / {dk['min_box_loi_tong']}")
    for k, v in dk["min_box_loi_moi_lop"].items():
        if lop[k] < v:
            thieu.append(f"{k} {lop[k]} / {v}")
    if co_loi < dk["min_anh_co_loi"]:
        thieu.append(f"ảnh có lỗi {co_loi} / {dk['min_anh_co_loi']}")
    if len(video) < dk["min_video"]:
        thieu.append(f"video {len(video)} / {dk['min_video']}")
    if da_xem and chua_chac / da_xem > dk["max_ti_le_chua_chac"]:
        thieu.append(f"box ? {chua_chac / da_xem:.0%} > {dk['max_ti_le_chua_chac']:.0%}")
    if tong_loi and max(lop.values()) / tong_loi > dk["max_ti_le_lop_chiem"]:
        thieu.append(f"lớp chiếm {max(lop.values()) / tong_loi:.0%} > {dk['max_ti_le_lop_chiem']:.0%}")
    if dk.get("can_tap_danh_gia") and not co_dg:
        thieu.append("chưa có ảnh đánh giá độc lập")
    return {"san_sang": not thieu, "thieu": thieu, "anh_train": anh, "box_loi_theo_lop": dict(lop), "anh_co_loi": co_loi, "video": len(video)}


def nhan_xac_nhan(lo: str, vf: dict, may: dict, goi: dict, ds: dict, sha_vf: str, sha_ds: str | None) -> dict:
    lc = yaml.safe_load(LC_P.read_text(encoding="utf-8"))
    anh_ds = {a["ma"]: a for a in ds["anh"]}
    dem = Counter(d.get("qd") for r in vf["roi"].values() for d in r.get("de_xuat", []) if d.get("qd"))
    mb = {b["id"]: b for b in may.get("box", [])}
    anh = []
    for ma, r in vf["roi"].items():
        dx = r.get("de_xuat", [])
        a = anh_ds.get(ma, {})
        if a.get("che_do") == "ve_mu":                                   # Tin #2409: GT VẼ MÙ — độc lập với đề xuất máy, CHỈ ĐÁNH GIÁ
            xong = any(len(e) > 1 and e[1] == "xong_ve_mu" for e in r.get("log") or [])
            if not xong and not r.get("them"):
                continue
            anh.append({"ma": ma, "path": a.get("path"), "sha256": a.get("sha256"), "video": a.get("run"), "thu_muc": a.get("thu_muc"),
                        "vai_tro": "danh_gia_mu", "ve_mu": True,
                        "cap": next((g.get("cap") for g in goi.get("roi", []) if g["ma"] == ma), None), "du": xong,
                        "nhan": [{"box": t["box"], "lop": t.get("lop") or "UNCERTAIN", "muc": "vet_that", "nguon": "BLIND_HUMAN", "id": None}
                                 for t in r.get("them") or []], "am": [], "bo_qua": [], "giay": r.get("active_seconds")})
            continue
        if not any(d.get("qd") for d in dx) and not r.get("them"):
            continue
        # ảnh ĐỦ = mọi box có quyết định (không ? / bỏ trống). ⚪ chấp nhận hàng loạt khi mục ⚪ chưa mở (Tin #2406) = quyết định MÁY:
        # không thành nhãn, không thành nền → `bo_qua` (vùng bỏ qua khi train / đánh giá)
        du = all(d.get("qd") in DA_QUYET for d in dx)
        nh, am, bo_qua = [], [], []
        for d in dx:
            q = d.get("qd")
            if q in ("giu", "chap_nhan") and not nguoi_da_xem(d, r):
                bo_qua.append(d["box_may"])
                continue
            if q in ("giu", "chap_nhan"):
                nh.append({"box": d.get("box") or d["box_may"], "lop": d.get("lop") or d["lop_may"], "muc": "loi" if q == "giu" else "chap_nhan",
                           "nguon": d.get("nguon") or "RF_DETR", "id": d["id"], "sua_box": bool(d.get("box")),
                           "doi_lop": bool(d.get("lop")) and d.get("lop") != d["lop_may"], "nguon_qd": d.get("nguon_qd"),
                           "sang": (mb.get(d["id"]) or {}).get("sang"), "vung_may": (mb.get(d["id"]) or {}).get("vung_ba")})
            elif q == "bo":
                am.append({"box": d["box_may"], "lop_may": d["lop_may"], "id": d["id"], "nguon": d.get("nguon")})
        for t in r.get("them") or []:
            nh.append({"box": t["box"], "lop": t.get("lop") or "UNCERTAIN", "muc": "loi", "nguon": "NGUOI_VE", "id": None})
        anh.append({"ma": ma, "path": a.get("path"), "sha256": a.get("sha256"), "video": a.get("run"), "thu_muc": a.get("thu_muc"),
                    "vai_tro": vai_tro(a.get("run"), lc),
                    "cap": next((g.get("cap") for g in goi.get("roi", []) if g["ma"] == ma), None),
                    "du": du, "nhan": nh, "am": am, "bo_qua": bo_qua, "giay": r.get("active_seconds")})
    return {"lo": lo, "nguon_cham": "Andy (trang Stage 1)", "nguoi_xac_nhan": "Andy", "luc_cham": vf.get("luc"),
            "goi_cham": vf.get("goi"), "verify_sha256": sha_vf, "danh_sach_sha256": sha_ds,
            "chuan_sha256": may.get("chuan_sha256"), "ba_vung": may.get("ba_vung"), "duoc_train": not chan_train(lo),
            "dem_chua_chac": dem.get("chua_chac", 0), "dem_da_xem": sum(dem.values()),
            "ghi_chu": "nhãn vận hành đã xác nhận — KHÔNG phải Gold / ground truth; vai_tro theo video (QĐ 383); model_video_exposed theo registry",
            "anh": anh}


def coco_train(vai: str = "train_hieu_chinh") -> dict:
    """BẢN XUẤT XEM NHANH (cả ảnh, nhiều lớp, trường `muc`) — nhãn "vết thật" (lỗi + chấp nhận + vẽ mù) của ảnh `du` có vai trò `vai`.
    Tin #2409: bản trước chỉ lấy `loi` → lệch định nghĩa dương của stage2_train ("vết thật"). NGUỒN TRAIN DUY NHẤT = scripts/stage2_train.py
    (ô 1 lớp, chia video, vùng bỏ qua). train_hieu_chinh: chỉ lô `duoc_train` · danh_gia / danh_gia_mu: mọi lô (không train)."""
    cats, imgs, anns = {}, [], []
    for L in _lo_nhan():
        if vai == "train_hieu_chinh" and not L.get("duoc_train"):
            continue
        for a in L["anh"]:
            if not a["du"] or a.get("vai_tro", "train_hieu_chinh") != vai:
                continue
            iid = len(imgs) + 1
            imgs.append({"id": iid, "file_name": a["path"], "lo": L["lo"], "ma": a["ma"], "sha256": a["sha256"]})
            for n in a["nhan"]:
                if n["muc"] not in ("loi", "chap_nhan", "vet_that"):
                    continue
                cid = cats.setdefault(n["lop"], len(cats) + 1)
                x, y, w, h = n["box"]
                anns.append({"id": len(anns) + 1, "image_id": iid, "category_id": cid, "bbox": [x, y, w, h], "area": w * h, "iscrowd": 0,
                             "muc": n["muc"], "nguon": n.get("nguon")})
    return {"images": imgs, "annotations": anns, "categories": [{"id": v, "name": k} for k, v in cats.items()]}


# ---------------------------------------------------------------- IMPROVE: ngưỡng 3 vùng theo cáp
def de_xuat_nguong(mau: list[tuple[str, float, bool]], min_box: int, do_sach: float) -> dict:
    """mau = (cáp, sang, là_lỗi). Mỗi cáp đủ min_box: dưới = giá trị lớn nhất mà box < dưới có ≥ do_sach không lỗi;
    trên = giá trị nhỏ nhất mà box > trên có ≥ do_sach là lỗi (vùng chắc rộng nhất còn đủ sạch). Không tìm được → None."""
    out = {}
    theo = defaultdict(list)
    for c, s, l in mau:
        if s is not None and s == s:
            theo[c].append((float(s), bool(l)))
    for c, v in theo.items():
        if len(v) < min_box:
            out[c] = {"n": len(v), "du_mau": False}
            continue
        vs = sorted({s for s, _ in v})
        duoi = None
        for t in vs[1:] + [vs[-1] + 1e-6]:
            g = [l for s, l in v if s < t]
            if g and sum(not l for l in g) / len(g) >= do_sach:
                duoi = t
        tren = None
        for t in reversed([vs[0] - 1e-6] + vs[:-1]):
            g = [l for s, l in v if s > t]
            if g and sum(g) / len(g) >= do_sach:
                tren = t
        if duoi is not None and tren is not None and duoi > tren:
            duoi = tren                                                  # không chồng vùng
        out[c] = {"n": len(v), "du_mau": True, "chac_chap_nhan_duoi": None if duoi is None else round(duoi, 3),
                  "chac_loi_tren": None if tren is None else round(tren, 3), "loi": sum(l for _, l in v)}
    return out


def mau_tich_luy() -> list[tuple[str, float, bool]]:
    mau = []
    for p in sorted(TICH.glob("*.json")):
        if p.name.startswith(("tong", "coco")):
            continue
        L = _j(p)
        L["anh"] = [a for a in L["anh"] if a.get("vai_tro", "train_hieu_chinh") == "train_hieu_chinh"]   # QĐ 383 / Tin #2409: đánh giá + vẽ mù không chỉnh ngưỡng
        for a in L["anh"]:
            for n in a["nhan"]:
                if n.get("nguon") == "RF_DETR" and n.get("sang") is not None:
                    mau.append((a.get("cap") or "?", n["sang"], n["muc"] == "loi"))
        may_p = S1 / f"lo_{L['lo']}" / "may.json"                       # ✗ Sai: lấy `sang` của box máy từ may.json
        may_p = S1 / f"lo_{L['lo']}" / "may.json"
        if may_p.exists():
            mb = {b["id"]: b for b in _j(may_p)["box"]}
            for a in L["anh"]:
                for m in a["am"]:
                    b = mb.get(m["id"]) or {}
                    if b.get("sang") is not None:
                        mau.append((a.get("cap") or b.get("cap") or "?", b["sang"], False))
    return mau


def ap_nguong(dx: dict) -> list[str]:
    """Ghi `theo_cap` vào buoc_2_ba_vung_tam (chỉ cáp có cả 2 ngưỡng) — giữ chú thích YAML, thay khối cũ nếu có."""
    t = CK_P.read_text(encoding="utf-8")
    hop = {c: v for c, v in dx.items() if v.get("du_mau") and v["chac_chap_nhan_duoi"] is not None and v["chac_loi_tren"] is not None}
    if not hop:
        return []
    khoi = "  theo_cap:                  # QĐ 382 IMPROVE tự động (scripts/stage1_xu_ly_lo.py --tong --ap) từ nhãn vận hành tích luỹ\n" + "".join(
        f"    {c}: {{chac_chap_nhan_duoi: {v['chac_chap_nhan_duoi']}, chac_loi_tren: {v['chac_loi_tren']}, n: {v['n']}}}\n" for c, v in sorted(hop.items()))
    t = re.sub(r"  theo_cap:.*\n(?:    .*\n)*", "", t)
    t = t.replace("  giua: co_nguoi_quyet", khoi + "  giua: co_nguoi_quyet", 1)
    CK_P.write_text(t, encoding="utf-8")
    return sorted(hop)


# ---------------------------------------------------------------- theo dõi qua lô
def bang_theo_doi() -> str:
    hang = []
    for p in sorted(S1.glob("lo_*/chi_so.json"), key=lambda p: _j(p).get("luc", "")):
        c = _j(p)
        hang.append(f"| {c['lo']} | {c['luc'][:10]} | {c['n_anh']} | {c['cong_s_anh']} | {c['box_nhap_anh']} | {c['box_nguoi_xem_anh']} | "
                    f"{c['may_tu_quyet_dung']} | {c['lop_chap_nhan']} | {c['ve_them_anh']} | {c['box_trung']} | {c['nhan_tich_luy']} | "
                    f"{'; '.join(c['canh_bao']) or '—'} |")
    return ("# Theo dõi lô Stage 1 (máy sinh — scripts/stage1_xu_ly_lo.py · AIMS §15.4b)\n\n"
            "| Lô | Ngày | Ảnh | Giây / ảnh | Box nháp / ảnh | Box người xem / ảnh | Máy tự quyết đúng | Lớp chấp nhận | Vẽ thêm / ảnh | Trùng | Nhãn tích luỹ (ảnh) | Cảnh báo |\n"
            "|---|---|---|---|---|---|---|---|---|---|---|---|\n" + "\n".join(hang) + "\n")


def xu_ly_lo(lo: str, tep: str | None = None) -> dict | None:
    d = S1 / f"lo_{lo}"
    p = tim_tep(lo, tep)
    if p is None:
        print(f"lô {lo}: chưa có tệp chấm (review/ hoặc Downloads/verify_ket_qua*.json) — chờ người chấm")
        return None
    p = nhan_vao_review(lo, p)
    vf, may, goi = _j(p), _j(d / "may.json"), _j(d / "review/goi_verify.json")
    ds = _j(d / "danh_sach.json")
    sha_ds = (d / "danh_sach.sha256").read_text(encoding="utf-8").split()[0] if (d / "danh_sach.sha256").exists() else None
    lc = yaml.safe_load(LC_P.read_text(encoding="utf-8"))
    TICH.mkdir(parents=True, exist_ok=True)
    L = nhan_xac_nhan(lo, vf, may, goi, ds, _sha(p), sha_ds)
    (TICH / f"{lo}.json").write_text(json.dumps(L, ensure_ascii=False, indent=1), encoding="utf-8")
    cs = chi_so(vf, may, goi)
    truoc = [_j(q) for q in sorted(S1.glob("lo_*/chi_so.json")) if q.parent.name != f"lo_{lo}"]
    truoc.sort(key=lambda c: c.get("luc", ""))
    tong_anh = sum(sum(a["du"] for a in _j(q)["anh"]) for q in TICH.glob("*.json") if not q.name.startswith(("tong", "coco")))
    tong_train = sum(sum(a["du"] for a in _j(q)["anh"]) for q in TICH.glob("*.json")
                     if not q.name.startswith(("tong", "coco")) and _j(q).get("duoc_train"))
    cs.update({"lo": lo, "luc": vf.get("luc", ""), "tep_cham": p.relative_to(ROOT).as_posix(), "verify_sha256": _sha(p),
               "nhan_tich_luy": tong_anh, "nhan_tich_luy_duoc_train": tong_train})
    cs["canh_bao"] = canh_bao(cs, truoc, lc)
    cs["ve_mu"] = danh_gia_mu(vf, may, goi)                              # Tin #2409: tách khỏi chỉ số nhãn xác nhận
    cs["ve_mu"]["video_model_da_thay"] = video_model_da_thay(lo)
    cs["san_sang_train"] = san_sang_train(lc)
    cs["vai_tro_anh"] = dict(Counter(a["vai_tro"] for a in L["anh"]))
    (d / "chi_so.json").write_text(json.dumps(cs, ensure_ascii=False, indent=1), encoding="utf-8")
    (TICH / "coco_train.json").write_text(json.dumps(coco_train(), ensure_ascii=False), encoding="utf-8")
    (TICH / "coco_danh_gia.json").write_text(json.dumps(coco_train("danh_gia"), ensure_ascii=False), encoding="utf-8")
    (TICH / "coco_danh_gia_mu.json").write_text(json.dumps(coco_train("danh_gia_mu"), ensure_ascii=False), encoding="utf-8")
    (S1 / "THEO_DOI_LO.md").write_text(bang_theo_doi(), encoding="utf-8")
    return cs


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--lo")
    ap.add_argument("--tep")
    ap.add_argument("--tong", action="store_true")
    ap.add_argument("--ap", action="store_true", help="ghi ngưỡng theo cáp vào chuan_v02_khoa.yaml (QĐ 382)")
    a = ap.parse_args(argv)
    if a.lo:
        cs = xu_ly_lo(a.lo, a.tep)
        if cs:
            print(json.dumps({k: v for k, v in cs.items() if k != "_dem"}, ensure_ascii=False, indent=1))
    if a.tong or a.ap:
        lc = yaml.safe_load(LC_P.read_text(encoding="utf-8"))["do_luong_van_hanh"]["chinh_nguong_3_vung"]
        dx = de_xuat_nguong(mau_tich_luy(), lc["min_box_moi_cap"], lc["do_sach_vung_chac"])
        print("đề xuất ngưỡng 3 vùng theo cáp:", json.dumps(dx, ensure_ascii=False))
        if a.ap:
            print("đã ghi theo_cap cho cáp:", ap_nguong(dx) or "(chưa cáp nào đủ mẫu)")
        (S1 / "THEO_DOI_LO.md").write_text(bang_theo_doi(), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
