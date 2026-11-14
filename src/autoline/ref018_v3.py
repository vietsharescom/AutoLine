"""REF-018 V3 — sổ đặc tính kỹ thuật 3 phần (ALN-301 · ALN-RPT-046 v1.4 V2 · QĐ 277 D10).

Phần A Defect Specification (lỗi gì / không lỗi gì) · B Annotation Specification (vẽ thế nào) · C Machine Specification
(đặc tính máy đo — feature registry). Nguồn máy: configs/ref018_v3/*.yaml (sinh lần đầu bằng scripts/ref018_v3.py từ
BANG_CHINH V2 — KHÔNG xoá số V2, chỉ thêm trường + trạng thái thật).

Thang trạng thái 7 bậc (CONS-066 P68) + bậc 0 CANDIDATE (chưa đủ để gọi MEASURED):
CANDIDATE < MEASURED < MEASUREMENT_REVIEWED < SEMANTIC_VALIDATED < THRESHOLD_VALIDATED < TRANSFER_VALIDATED
< OPERATIONAL_VALIDATED < FINAL.
Không nâng MEASURED khi thiếu vùng đo / n / nguồn phép đo (RPT-046 V2). QĐ 275: mọi kiểm = CẢNH BÁO, không chặn.
"""
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
DIR = ROOT / "configs" / "ref018_v3"
MACHINE = DIR / "machine_spec.yaml"
DEFECT = DIR / "defect_spec.yaml"
ANNOT = DIR / "annotation_spec.yaml"

THANG = ("CANDIDATE", "MEASURED", "MEASUREMENT_REVIEWED", "SEMANTIC_VALIDATED", "THRESHOLD_VALIDATED",
         "TRANSFER_VALIDATED", "OPERATIONAL_VALIDATED", "FINAL")
VUNG_DO = ("mask_nguoi", "mask_SAM_nguoi_chinh", "pixel_lech_nen", "box")          # RPT-046 §3.4 — 1 trong 4
NGUON = ("hydro", "linevue")
QUYEN = ("chi_tham_khao", "chi_gan_co", "xep_hang", "quyet_dinh")
# quyền tối đa theo trạng thái: chưa THRESHOLD_VALIDATED → chỉ gắn cờ (QĐ 173 / 209)
QUYEN_TOI_DA = {"CANDIDATE": "chi_tham_khao", "MEASURED": "chi_gan_co", "MEASUREMENT_REVIEWED": "chi_gan_co",
                "SEMANTIC_VALIDATED": "chi_gan_co", "THRESHOLD_VALIDATED": "xep_hang", "TRANSFER_VALIDATED": "xep_hang",
                "OPERATIONAL_VALIDATED": "quyet_dinh", "FINAL": "quyet_dinh"}
TRUONG_BAT_BUOC = ("feature_id", "node", "ten", "don_vi", "nguon_phep_do", "trang_thai", "quyen_dung", "theo_nguon")


def _doc(p):
    with open(p, encoding="utf-8") as f:
        return yaml.safe_load(f)


def _du_so_do(s):
    """Một nguồn đủ để gọi MEASURED: có n > 0 + vùng đo hợp lệ."""
    try:
        n = int(float(str(s.get("n")).replace(",", ".")))
    except (TypeError, ValueError):
        return False
    return n > 0 and s.get("vung_do") in VUNG_DO


def trang_thai_toi_da(f):
    """Trạng thái tối đa dữ liệu hiện có cho phép (máy suy, không tự nâng quá MEASURED)."""
    if f.get("nguon_phep_do") and any(_du_so_do(f["theo_nguon"].get(k, {})) for k in NGUON):
        return "MEASURED"
    return "CANDIDATE"


def canh_bao_dong(f, nodes=None):
    """Cảnh báo một dòng (rỗng = đủ). Không chặn (QĐ 275)."""
    cb = [f"thiếu {k}" for k in TRUONG_BAT_BUOC if f.get(k) in (None, "", {})]
    tt = f.get("trang_thai")
    if tt not in THANG:
        cb.append(f"trạng thái lạ {tt}")
    elif THANG.index(tt) > THANG.index("MEASURED") and not f.get("duyet"):
        cb.append(f"{tt} cần ghi `duyet` (ai / QĐ)")
    elif tt == "MEASURED" and trang_thai_toi_da(f) == "CANDIDATE":
        cb.append("MEASURED nhưng thiếu n / vùng đo / nguồn phép đo → hạ CANDIDATE")
    q = f.get("quyen_dung")
    if q not in QUYEN:
        cb.append(f"quyền lạ {q}")
    elif tt in THANG and QUYEN.index(q) > QUYEN.index(QUYEN_TOI_DA[tt]):
        cb.append(f"quyền {q} vượt mức cho phép của {tt} ({QUYEN_TOI_DA[tt]})")
    for k, s in (f.get("theo_nguon") or {}).items():
        if k not in NGUON:
            cb.append(f"nguồn lạ {k}")
        if s.get("vung_do") not in (None,) + VUNG_DO:
            cb.append(f"{k}: vùng đo '{s.get('vung_do')}' không thuộc 4 loại")
        if s.get("n") not in (None, "") and s.get("vung_do") is None:
            cb.append(f"{k}: có n nhưng chưa ghi vùng đo")
    if nodes is not None and f.get("node") not in nodes:
        cb.append(f"node '{f.get('node')}' không có trong cây lớp")
    if not f.get("cong_thuc_version"):
        cb.append("chưa có cong_thuc_version")
    return cb


# ---------------------------------------------------------------------------------------------------------------
# Phần D — Decision Specification: "đặc tính nào được dùng vào việc gì" (P7 · Andy Tin #1480 / #1481, QĐ 297).
# Mục đích: với từng đặc tính, máy được làm gì với box + cần bằng chứng gì → máy không tự xoá vết thật bằng số chưa kiểm.
# decision_spec.yaml chỉ giữ phần người / Claude ghi tay (việc · lý do); quyền · phạm vi · bằng chứng · điều kiện = TÍNH từ
# machine_spec mỗi lần đọc (không lệch khi trạng thái đổi).
DECISION = DIR / "decision_spec.yaml"
VIEC = ("tim_vet", "goi_lop", "cham_muc", "loai_tru", "tong_hop", "cho_theo_cap", "khong_dung")
# 5 hành động máy với box, thấp → cao rủi ro; trạng thái tối thiểu để được làm (CONS-066 P68 · QĐ 173 / 209)
HANH_DONG = {
    "gan_co": ("MEASURED", "hiện chú thích 'nghi …' cho người — người vẫn quyết"),
    "xep_hang": ("THRESHOLD_VALIDATED", "đưa box chắc hơn lên duyệt trước — người vẫn xem hết"),
    "goi_lop": ("THRESHOLD_VALIDATED", "điền sẵn lớp, người sửa — chỉ trong phạm vi nguồn / cáp đã kiểm"),
    "cham_muc": ("THRESHOLD_VALIDATED", "điền sẵn mức, người sửa — theo từng lớp, trong phạm vi"),
    "loai_box": ("OPERATIONAL_VALIDATED", "xoá box, người KHÔNG thấy — chỉ khi chạy thật: bớt xoá mà R không giảm trên video riêng"),
}
# việc → hành động có nghĩa (gắn cờ luôn có nghĩa nếu đặc tính được dùng)
HANH_DONG_THEO_VIEC = {
    "tim_vet": ("gan_co", "xep_hang", "loai_box"),
    "goi_lop": ("gan_co", "xep_hang", "goi_lop"),
    "cham_muc": ("gan_co", "cham_muc"),
    "loai_tru": ("gan_co", "xep_hang", "loai_box"),
    "tong_hop": ("gan_co", "xep_hang", "goi_lop", "loai_box"),
    "cho_theo_cap": (),        # QĐ 298: chưa dùng chung — có tách theo cáp / nguồn nhưng đổi chiều; chờ hồ sơ cáp (P8)
    "khong_dung": (),
}


def _co_auc(s):
    try:
        float(str(s.get("auc")).replace(",", "."))
        return True
    except (TypeError, ValueError):
        return False


def _nguon_du(f):
    """Phạm vi được làm = nguồn có n + vùng đo + AUC (có bằng chứng tách). Chỉ có n mà chưa AUC → chưa thuộc phạm vi."""
    return [k for k in NGUON if _du_so_do(s := (f.get("theo_nguon") or {}).get(k, {})) and _co_auc(s)]


def bang_chung(f):
    out = []
    for k in NGUON:
        s = (f.get("theo_nguon") or {}).get(k, {})
        if s.get("n") in (None, "") and s.get("auc") in (None, ""):
            continue
        out.append(f"{k}: AUC {s.get('auc') if s.get('auc') is not None else '—'} · n {s.get('n') if s.get('n') not in (None, '') else '—'}"
                   f" · {s.get('vung_do') or 'vùng đo ?'}")
    return out


def dieu_kien_len_quyen(f, viec):
    """Việc cụ thể phải làm để đặc tính lên quyền tiếp theo (tính từ dữ liệu)."""
    if viec == "khong_dung":
        return ["không dùng — chỉ dùng lại khi có số đo mới chứng minh (README mới)"]
    if viec == "cho_theo_cap":
        return ["đo theo từng cáp / nguồn (hồ sơ cáp P8): ngưỡng + chiều riêng mỗi cáp, hoặc đo |lệch khỏi nền cáp| hai chiều "
                "→ kiểm AUC theo video từng cáp → mới được gắn cờ trong phạm vi cáp đó (QĐ 298)"]
    tt = f.get("trang_thai")
    dk = []
    du = _nguon_du(f)
    if tt == "CANDIDATE":
        dk.append("điền n + vùng đo + nguồn phép đo vào cột (số đang nằm trong chữ / thiếu) → MEASURED → được gắn cờ")
    elif tt in ("MEASURED", "MEASUREMENT_REVIEWED", "SEMANTIC_VALIDATED"):
        dk.append("kiểm ngưỡng trên tập riêng chia theo video (AUC + KTC 95 %, KTC không chứa 0,5) → THRESHOLD_VALIDATED → được xếp hạng"
                  + (" / gợi lớp" if viec in ("goi_lop", "tong_hop") else " / chấm mức" if viec == "cham_muc" else ""))
    elif tt in ("THRESHOLD_VALIDATED", "TRANSFER_VALIDATED"):
        dk.append("chạy thực tế trên lô Stage 1: bớt xoá / ảnh mà R không giảm (video riêng) → OPERATIONAL_VALIDATED → mới được loại box")
    for k in NGUON:
        s = (f.get("theo_nguon") or {}).get(k, {})
        if _du_so_do(s) and not _co_auc(s):
            dk.append(f"{k}: có n {s.get('n')} nhưng chưa có AUC / ngưỡng tin cậy — chưa thuộc phạm vi")
    if len(du) == 1:
        khac = [k for k in NGUON if k not in du][0]
        dk.append(f"chỉ đúng {du[0]} — muốn dùng cho {khac}: đo {khac} cùng công thức + kiểm chuyển nguồn (TRANSFER)")
    elif len(du) == 2:
        v = {(f["theo_nguon"][k].get("vung_do")) for k in du}
        if len(v) > 1:
            dk.append(f"2 nguồn khác vùng đo ({' ↔ '.join(sorted(v))}) — đo cùng vùng trước khi so / dùng chung ngưỡng")
    if not f.get("cong_thuc_version"):
        dk.append("gắn cong_thuc_version (script + commit tạo số) — P2 từ điển đặc tính")
    return dk


def quyet_dinh_dong(f, ghi_tay=None):
    """Một dòng Decision Spec (tính). ghi_tay = {viec, viec_suy, ly_do} từ decision_spec.yaml."""
    g = ghi_tay or {}
    viec = g.get("viec") or "khong_dung"
    tt = f.get("trang_thai")
    co_nghia = HANH_DONG_THEO_VIEC.get(viec, ())
    duoc = [h for h in co_nghia if tt in THANG and THANG.index(tt) >= THANG.index(HANH_DONG[h][0])]
    pv = _nguon_du(f)
    if duoc and not pv:              # không có nguồn đủ số đo thì không có phạm vi để làm gì
        duoc = []
    return {"feature_id": f["feature_id"], "node": f["node"], "viec": viec, "viec_suy": bool(g.get("viec_suy")),
            "ly_do": g.get("ly_do"), "trang_thai": tt, "duoc_lam_ngay": duoc, "pham_vi": pv,
            "loai_box": "loai_box" in duoc, "bang_chung": bang_chung(f), "dieu_kien_len_quyen": dieu_kien_len_quyen(f, viec),
            "chua_duoc": [h for h in co_nghia if h not in duoc]}


def load_decision(path=DECISION, machine_path=MACHINE):
    """→ (khung yaml, [dòng tính]) — mọi feature của machine_spec đều có dòng; thiếu ghi tay → viec khong_dung + cảnh báo."""
    d = _doc(path)
    m = load_machine(machine_path)
    tay = {r["feature_id"]: r for r in d.get("dong", [])}
    return d, [quyet_dinh_dong(f, tay.get(f["feature_id"])) for f in m["features"]]


def kiem_decision(path=DECISION, machine_path=MACHINE):
    """Cảnh báo (không chặn, QĐ 275): feature thiếu dòng · việc lạ · dòng thừa · được loại box khi chưa OPERATIONAL."""
    d = _doc(path)
    ids = {f["feature_id"] for f in load_machine(machine_path)["features"]}
    tay = {r["feature_id"]: r for r in d.get("dong", [])}
    cb = [f"thiếu dòng quyết định: {i}" for i in sorted(ids - set(tay))]
    cb += [f"dòng thừa (không có trong machine_spec): {i}" for i in sorted(set(tay) - ids)]
    cb += [f"việc lạ '{r.get('viec')}': {i}" for i, r in tay.items() if r.get("viec") not in VIEC]
    _, rows = load_decision(path, machine_path)
    cb += [f"được loại box khi chưa OPERATIONAL: {r['feature_id']}" for r in rows
           if r["loai_box"] and THANG.index(r["trang_thai"]) < THANG.index("OPERATIONAL_VALIDATED")]
    return cb


def load_machine(path=MACHINE):
    d = _doc(path)
    ids = [f["feature_id"] for f in d["features"]]
    if len(ids) != len(set(ids)):
        raise ValueError("feature_id trùng")
    return d


def kiem(path=MACHINE, nodes=None):
    """→ {feature_id: [cảnh báo]} chỉ các dòng có cảnh báo."""
    if nodes is None:
        from autoline import canonical_taxonomy as ct
        nodes = ct.load_cay()["nodes"]
    d = load_machine(path)
    return {f["feature_id"]: c for f in d["features"] if (c := canh_bao_dong(f, nodes))}


def tom_tat(path=MACHINE):
    import collections
    d = load_machine(path)
    return {"so_dong": len(d["features"]),
            "trang_thai": dict(collections.Counter(f["trang_thai"] for f in d["features"])),
            "theo_lop": dict(collections.Counter(f["node"] for f in d["features"]))}


__all__ = ["THANG", "VUNG_DO", "QUYEN", "VIEC", "HANH_DONG", "trang_thai_toi_da", "canh_bao_dong", "load_machine", "kiem",
           "tom_tat", "quyet_dinh_dong", "load_decision", "kiem_decision"]
