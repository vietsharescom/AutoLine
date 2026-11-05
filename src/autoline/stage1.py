"""ALN-FID-009 v0.2 phần A (QĐ 131) — Stage 1: nháp máy vào CVAT, người chỉ xác nhận / sửa; đếm thao tác + thời gian.
Hàm thuần (không gọi CVAT, không đọc gold) — IO ở scripts/stage1_lo.py. Test: tests/test_stage1.py.
  Box nội bộ = {box_id, frame, lop, points [x1,y1,x2,y2] CHƯA xoay, rotation (độ), nguon, tang, loai_bo, cau_hinh_sha}
  — giữ đúng dạng CVAT lưu (points + rotation) để khứ hồi so được góc xoay (CA-024).
Phần B (lớp / mask theo lớp · gold ẩn · active learning) chưa làm — chờ EXP-029 / 030 + gold đợt 2.
@req SRS-S1-004 SRS-S1-005"""
import hashlib
import random
from collections import defaultdict
from pathlib import Path

import yaml

CHUA_CHON = "none"                               # giá trị mặc định ô reject_reason trên CVAT (chưa loại bỏ)
NHAP = "draft"                                   # box máy chưa có lớp (phần A: lớp để trống) — tên nhãn CVAT tiếng Anh (Andy phiên 21)
BAT_DINH = "uncertain"
LY_DO_XOA = ("shadow", "texture", "dirt", "gap", "dark_line", "background", "duplicate")   # FID-009 §3.4 bóng · kết cấu · bẩn · khe · đường tối · nền (QĐ 131) · trùng / thừa (QĐ 132)
KHONG_GHI = "not_given"                          # người xoá thẳng box (không chọn lý do) → vẫn là mẫu âm, ghi vi phạm
THUOC_TINH = {"box_id": "box_id", "nguon": "source", "tang": "tier"}   # khoá nội bộ → tên thuộc tính CVAT (tiếng Anh)
LY_DO_CVAT = "reject_reason"
SAI_PX = 0.5                                     # T1: lệch toạ độ cho phép khi khứ hồi
SAI_GOC = 0.01
IOU_GIU = 0.95                                   # §3.4: IoU gốc ↔ cuối < 0,95 = sửa hình
GOC_SUA = 1.0                                    # đổi góc xoay > 1° = sửa hình
IDLE_S = 120                                     # §3.5: khoảng lặng > 120 s = idle
LOAI = ("giu_nguyen", "xoa", "sua_hinh", "gan_lop", "doi_lop", "them", "danh_bat_dinh")


class Stage1Error(RuntimeError):
    """Vi phạm luật FID-009 — dừng, không tự sửa."""


# ---------- cấu hình khoá (T6) ----------
def doc_cau_hinh(path):
    b = Path(path).read_bytes()
    return yaml.safe_load(b) or {}, hashlib.sha256(b).hexdigest()


def kiem_mot_cau_hinh(boxes):
    shas = {b.get("cau_hinh_sha") for b in boxes}
    if len(shas) != 1 or None in shas:
        raise Stage1Error(f"một lô phải dùng đúng một cấu hình khoá — thấy {sorted(map(str, shas))}")


def gan_nhap(preds, cau_hinh_sha, lo_id):
    """{frame: [{points, nguon, tang?, rotation?}]} → box nháp có box_id duy nhất `lo-frame-iii`, lớp để trống (phần A)."""
    out = []
    for f in sorted(preds):
        for i, p in enumerate(preds[f]):
            out.append({"box_id": f"{lo_id}-{f}-{i:03d}", "frame": f, "lop": NHAP, "points": [float(x) for x in p["points"]],
                        "rotation": float(p.get("rotation", 0.0)), "nguon": p["nguon"], "tang": p.get("tang", ""),
                        "loai_bo": CHUA_CHON, "cau_hinh_sha": cau_hinh_sha})
    if out:
        kiem_mot_cau_hinh(out)
    return out


# ---------- CVAT ↔ nội bộ ----------
def labels_stage1(lop):
    """Nhãn CVAT (tiếng Anh) cho lô Stage 1: `draft` + từng lớp + `uncertain`; mọi nhãn có box_id / source / tier (văn bản) + reject_reason
    (select bắt buộc khi loại box: người KHÔNG xoá box, mà chọn lý do → script tính là xoá, QĐ 131)."""
    at = [{"name": c, "mutable": True, "input_type": "text", "default_value": "", "values": [""]} for c in THUOC_TINH.values()]
    at.append({"name": LY_DO_CVAT, "mutable": True, "input_type": "select", "default_value": CHUA_CHON, "values": [CHUA_CHON, *LY_DO_XOA]})
    return [{"name": n, "type": "rectangle", "attributes": [dict(a) for a in at]} for n in (NHAP, *lop, BAT_DINH)]


def sang_cvat(b, labels, frames):
    """box nội bộ → shape CVAT (labels có id / attributes có id, như project.get_labels())."""
    l = next(x for x in labels if x["name"] == b["lop"])
    ids = {a["name"]: a["id"] for a in l["attributes"]}
    val = {**{c: b.get(k, "") for k, c in THUOC_TINH.items()}, LY_DO_CVAT: b.get("loai_bo", CHUA_CHON)}
    return {"type": "rectangle", "label_id": l["id"], "frame": frames[b["frame"]], "points": list(b["points"]),
            "rotation": b.get("rotation", 0.0), "occluded": False, "z_order": 0,
            "attributes": [{"spec_id": ids[k], "value": str(v)} for k, v in val.items()]}


def tu_cvat(s, labels, frame_names):
    """shape CVAT → box nội bộ. Giữ points + rotation nguyên dạng (CA-024)."""
    l = next(x for x in labels if x["id"] == s["label_id"])
    names = {a["id"]: a["name"] for a in l.get("attributes", [])}
    at = {names[a["spec_id"]]: a["value"] for a in s.get("attributes", []) if a["spec_id"] in names}
    return {"box_id": at.get("box_id", ""), "frame": frame_names[s["frame"]], "lop": l["name"], "points": [float(x) for x in s["points"][:4]],
            "rotation": float(s.get("rotation") or 0.0), "nguon": at.get(THUOC_TINH["nguon"], ""), "tang": at.get(THUOC_TINH["tang"], ""),
            "loai_bo": at.get(LY_DO_CVAT, CHUA_CHON)}


# ---------- T1: khứ hồi ----------
def _lech_goc(a, b):
    d = abs(float(a) - float(b)) % 360
    return min(d, 360 - d)


def kiem_khu_hoi(goc, keo):
    """Đẩy → kéo ngay (chưa sửa) → so theo box_id: toạ độ ≤ 0,5 px · rotation · lớp · nguon · tang. Trả danh sách lỗi (rỗng = khớp)."""
    loi = []
    g = {b["box_id"]: b for b in goc}
    k = {}
    for b in keo:
        if not b.get("box_id") or b["box_id"] in k or b["box_id"] not in g:
            loi.append(f"thừa box (box_id {b.get('box_id')!r}, ảnh {b['frame']})")
            continue
        k[b["box_id"]] = b
    for i, a in g.items():
        b = k.get(i)
        if b is None:
            loi.append(f"{i}: thiếu sau khứ hồi")
            continue
        if _lech_goc(a.get("rotation", 0), b.get("rotation", 0)) > SAI_GOC:
            loi.append(f"{i}: rotation {a.get('rotation')} → {b.get('rotation')}")
        if a["frame"] != b["frame"] or max(abs(x - y) for x, y in zip(a["points"], b["points"])) > SAI_PX:
            loi.append(f"{i}: toạ độ / ảnh lệch {a['frame']} {a['points']} → {b['frame']} {b['points']}")
        if a["lop"] != b["lop"]:
            loi.append(f"{i}: lớp {a['lop']} → {b['lop']}")
        for f in ("nguon", "tang"):
            if a.get(f, "") != b.get(f, ""):
                loi.append(f"{i}: {f} {a.get(f)!r} → {b.get(f)!r}")
    return loi


# ---------- T2 / T4: đếm thao tác ----------
def _iou_pts(a, b):
    iw = min(a[2], b[2]) - max(a[0], b[0])
    ih = min(a[3], b[3]) - max(a[1], b[1])
    if iw <= 0 or ih <= 0:
        return 0.0
    i = iw * ih
    return i / ((a[2] - a[0]) * (a[3] - a[1]) + (b[2] - b[0]) * (b[3] - b[1]) - i)


def dem_thao_tac(goc, cuoi):
    """So gốc ↔ cuối theo box_id (§3.4). Mẫu âm CHỈ từ box người xoá (T4) — cờ `xac_minh` của máy không bao giờ vào mẫu âm.
    Xoá = chọn `loai_bo` (lý do) hoặc xoá thẳng (KHONG_GHI, ghi vi phạm QĐ 131). Box không / trùng box_id = thêm (vết máy sót)."""
    g = {b["box_id"]: b for b in goc}
    dem = {k: 0 for k in LOAI}
    anh = {b["frame"] for b in goc} | {b["frame"] for b in cuoi}
    theo = {f: {k: 0 for k in LOAI} for f in anh}
    mau_am, vet_sot, mau_kho, nhan, vi_pham, con_thieu, ghi = [], [], [], [], [], [], set()

    def cong(f, k):
        dem[k] += 1
        theo[f][k] += 1

    for b in cuoi:
        lb = b.get("loai_bo", CHUA_CHON)
        if lb not in (CHUA_CHON, *LY_DO_XOA):
            raise Stage1Error(f"{b.get('box_id')}: lý do xoá {lb!r} ngoài danh sách {LY_DO_XOA}")
        i = b.get("box_id") or ""
        if i not in g or i in ghi:
            cong(b["frame"], "them")
            vet_sot.append({k: b.get(k) for k in ("frame", "lop", "points", "rotation")})
            if b["lop"] not in (NHAP, BAT_DINH):
                nhan.append(b)
            elif b["lop"] == NHAP:
                con_thieu.append(f"{b['frame']}: box người thêm chưa gán lớp")
            continue
        ghi.add(i)
        a = g[i]
        if lb != CHUA_CHON:
            cong(b["frame"], "xoa")
            mau_am.append({"box_id": i, "frame": a["frame"], "points": a["points"], "rotation": a.get("rotation", 0.0),
                           "nguon": a.get("nguon"), "ly_do": lb})
            continue
        if b["lop"] == BAT_DINH:
            cong(b["frame"], "danh_bat_dinh")
            continue
        sua = _iou_pts(a["points"], b["points"]) < IOU_GIU or _lech_goc(a.get("rotation", 0), b.get("rotation", 0)) > GOC_SUA
        if sua:
            cong(b["frame"], "sua_hinh")
        if b["lop"] != a["lop"]:
            if a["lop"] == NHAP:
                cong(b["frame"], "gan_lop")
            else:
                cong(b["frame"], "doi_lop")
                mau_kho.append({"box_id": i, "frame": b["frame"], "ai_class": a["lop"], "lop_cuoi": b["lop"]})
        elif not sua:
            cong(b["frame"], "giu_nguyen")
        if b["lop"] == NHAP:
            con_thieu.append(f"{i}: chưa gán lớp")
        else:
            nhan.append(b)
    for i, a in g.items():
        if i not in ghi:
            cong(a["frame"], "xoa")
            mau_am.append({"box_id": i, "frame": a["frame"], "points": a["points"], "rotation": a.get("rotation", 0.0),
                           "nguon": a.get("nguon"), "ly_do": KHONG_GHI})
            vi_pham.append(f"{i}: xoá thẳng, không chọn lý do (QĐ 131 — chọn `loai_bo` thay vì xoá)")
    for f, t in theo.items():
        t["chap_nhan_nguyen"] = all(t[k] == 0 for k in LOAI if k != "giu_nguyen")
    return {"dem": dem, "theo_anh": theo, "mau_am": mau_am, "vet_sot": vet_sot, "mau_kho_lop": mau_kho,
            "nhan_da_kiem": nhan, "vi_pham": vi_pham, "con_thieu": con_thieu}


# ---------- T3: chọn lô + guard ----------
def kiem_lo(anh, chan):
    lot = {a["stem"]: r for a in anh if (r := chan(a))}
    if lot:
        raise Stage1Error(f"ảnh gold / cụm gold / niêm phong lọt vào lô: {lot}")


def chon_lo(ung_vien, n, seed, chan):
    """Lô ĐO (lô đầu): ngẫu nhiên phân tầng theo lượt quay — vòng tròn qua các lượt (thứ tự trộn theo seed), tối đa 1 ảnh / cụm khung.
    `chan(x)` → lý do loại (gold / cụm gold / niêm phong) hoặc None; áp TRƯỚC khi chọn. Không đọc nhãn."""
    rd = random.Random(seed)
    bi_loai, theo = {}, defaultdict(list)
    for x in sorted(ung_vien, key=lambda x: x["stem"]):
        r = chan(x)
        if r:
            bi_loai[x["stem"]] = r
        else:
            theo[x["run"]].append(x)
    for v in theo.values():
        rd.shuffle(v)
    runs = sorted(theo)
    rd.shuffle(runs)
    chon, cum = [], set()
    while len(chon) < n and any(theo.values()):
        for r in runs:
            while theo[r]:
                x = theo[r].pop()
                if x["cum"] not in cum:
                    chon.append(x)
                    cum.add(x["cum"])
                    break
            if len(chon) >= n:
                break
    kiem_lo(chon, chan)
    dem = defaultdict(int)
    for x in chon:
        dem[x["run"]] += 1
    return {"anh": chon, "bi_loai": bi_loai, "theo_luot": dict(dem), "seed": seed}


# ---------- nhật ký thời gian ----------
def su_kien_tu_csv(txt):
    """CSV /api/events (CVAT 2.x) → {su_kien: [{ts, frame, scope}], working_time_s}.
    Sự kiện người dùng (payload có client_id) phần lớn KHÔNG mang số ảnh; chỉ change:frame có {from, to} → theo dõi ảnh đang mở:
    bắt đầu ảnh 0, sau mỗi change:frame chuyển sang `to`; mọi sự kiện gán cho ảnh đang mở. Sự kiện máy chủ (create:job…) bỏ.
    working_time_s = tổng `working_time` (ms) của send:working_time — dùng đối chiếu T5."""
    import csv
    import io
    import json
    from datetime import datetime
    rows = []
    for row in csv.DictReader(io.StringIO(txt)):
        try:
            pl = json.loads(row.get("payload") or "{}")
        except ValueError:
            pl = {}
        if "client_id" in pl or row.get("scope") == "send:working_time":
            rows.append((datetime.fromisoformat(row["timestamp"]).timestamp(), row.get("scope"), pl))
    rows.sort(key=lambda x: x[0])
    ev, cur, wt_ms = [], 0, 0
    for ts, scope, pl in rows:
        if scope == "send:working_time":
            wt_ms += int(pl.get("working_time") or 0)
        ev.append({"ts": ts, "frame": cur, "scope": scope})
        if scope == "change:frame" and pl.get("to") is not None:
            cur = int(pl["to"])
            ev.append({"ts": ts, "frame": cur, "scope": "vao_anh"})
    return {"su_kien": ev, "working_time_s": wt_ms / 1000}


def nhat_ky(events, nguong_idle=IDLE_S):
    """Sự kiện CVAT [{ts (giây), frame}] → giây active / idle theo ảnh: khoảng giữa 2 sự kiện liền nhau tính cho ảnh của sự kiện TRƯỚC;
    khoảng > nguong_idle = idle. `working_time` CVAT không phải giờ lao động (§3.5)."""
    ev = sorted(events, key=lambda e: e["ts"])
    theo = defaultdict(lambda: {"active_s": 0, "idle_s": 0})
    for a, b in zip(ev, ev[1:]):
        dt = b["ts"] - a["ts"]
        theo[a["frame"]]["idle_s" if dt > nguong_idle else "active_s"] += dt
    return {"theo_anh": dict(theo), "active_s": sum(v["active_s"] for v in theo.values()),
            "idle_s": sum(v["idle_s"] for v in theo.values()), "nguong_idle_s": nguong_idle}


# ---------- báo cáo lô (FID-000 N7 / N8) ----------
def bao_cao_lo(thao_tac, thoi_gian, frames, loi_lot=None):
    n = len(frames)
    if n == 0:
        raise Stage1Error("lô rỗng")
    nguyen = sum(thao_tac["theo_anh"].get(f, {}).get("chap_nhan_nguyen", True) for f in frames)
    return {"so_anh": n,
            "n7": {"ty_le_chap_nhan_nguyen": nguyen / n,
                   "thao_tac_anh": {k: thao_tac["dem"][k] / n for k in LOAI if k != "giu_nguyen"},
                   "phut_active_anh": thoi_gian["active_s"] / 60 / n, "phut_idle_anh": thoi_gian["idle_s"] / 60 / n,
                   "vi_pham_xoa_khong_ly_do": len(thao_tac["vi_pham"])},
            "n8": loi_lot if loi_lot is not None else {"status": "INCONCLUSIVE", "ly_do": "lô không có ảnh gold ẩn (QĐ 131: chờ gold đợt 2)"}}
