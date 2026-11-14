"""Cây lớp chung L0–L3 + bảng ánh xạ nhãn nguồn (ALN-300 · ALN-RPT-046 v1.4 V1 · QĐ 277 D4 / D8).

Đọc configs/taxonomy/canonical_classes_v0.1.yaml + source_class_mapping_v0.1.yaml, kiểm hợp đồng, tra nhãn nguồn → node.
Không thay taxonomy.py (danh mục / hồ sơ hydro7): node L2 Hydro trỏ class_id danh mục, tên Hydro khớp đúng manifest.
"""
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
TAX_DIR = ROOT / "configs" / "taxonomy"
CAY = TAX_DIR / "canonical_classes_v0.1.yaml"
ANH_XA = TAX_DIR / "source_class_mapping_v0.1.yaml"
HYDRO_MANIFEST = TAX_DIR / "hydro7_manifest.yaml"

TANG = ("L0", "L1", "L2", "L3")
VAI_TRO = ("lop_loi", "lop_cha", "mau_am", "co", "cho_xu_ly")
TRANG_THAI_LOP = ("hydro_chuan", "linevue_qd", "ung_vien")
LOAI = ("lop", "thuoc_tinh", "co_nhan", "bo_qua", "chua_anh_xa")
DO_TIN = ("exact", "high", "medium", "low", "none")


class LoiCay(ValueError):
    """Cây / bảng ánh xạ / nhãn sai hợp đồng."""


def _doc(p):
    with open(p, encoding="utf-8") as f:
        return yaml.safe_load(f)


def load_cay(path=CAY):
    """Cây chuẩn → {'meta', 'nodes': {id: node}}. Kiểm: id duy nhất, cha tồn tại, tầng cha = tầng con − 1, L0 không cha,
    vai_tro / trang_thai_lop hợp lệ, hydro_class_id 1–7 không trùng, muc_do / trang_thai_nhan trỏ node có thật."""
    d = _doc(path)
    nodes = {}
    for n in d["nodes"]:
        if n["id"] in nodes:
            raise LoiCay(f"node trùng: {n['id']}")
        if n["tang"] not in TANG:
            raise LoiCay(f"{n['id']}: tầng sai {n['tang']}")
        nodes[n["id"]] = n
    hydro = {}
    for n in nodes.values():
        t = TANG.index(n["tang"])
        if t == 0:
            if n.get("cha") is not None:
                raise LoiCay(f"{n['id']}: L0 không có cha")
            continue
        cha = nodes.get(n.get("cha"))
        if cha is None:
            raise LoiCay(f"{n['id']}: cha không tồn tại ({n.get('cha')})")
        if TANG.index(cha["tang"]) != t - 1:
            raise LoiCay(f"{n['id']} ({n['tang']}): cha {cha['id']} ({cha['tang']}) không đúng tầng trên")
        if t >= 2:
            if n.get("vai_tro") not in VAI_TRO:
                raise LoiCay(f"{n['id']}: vai_tro sai {n.get('vai_tro')}")
            if "trang_thai_lop" in n and n["trang_thai_lop"] not in TRANG_THAI_LOP:
                raise LoiCay(f"{n['id']}: trang_thai_lop sai {n['trang_thai_lop']}")
        if "hydro_class_id" in n:
            h = n["hydro_class_id"]
            if h in hydro or h not in range(1, 8):
                raise LoiCay(f"{n['id']}: hydro_class_id {h} trùng / ngoài 1–7")
            if n.get("trang_thai_lop") != "hydro_chuan":
                raise LoiCay(f"{n['id']}: có hydro_class_id phải là hydro_chuan")
            hydro[h] = n["id"]
    if sorted(hydro) != list(range(1, 8)):
        raise LoiCay(f"thiếu lớp Hydro: có {sorted(hydro)}")
    for k in d.get("muc_do", {}):
        if k not in nodes:
            raise LoiCay(f"muc_do: node không tồn tại {k}")
    for k, v in d.get("trang_thai_nhan", {}).items():
        if v is not None and v not in nodes:
            raise LoiCay(f"trang_thai_nhan.{k}: node không tồn tại {v}")
    meta = {k: v for k, v in d.items() if k != "nodes"}
    return {"meta": meta, "nodes": nodes, "hydro": hydro}


def kiem_hydro_manifest(cay, manifest=HYDRO_MANIFEST):
    """Mức độ Hydro trong cây = mức S1 manifest (không đổi định nghĩa nguồn). Trả {class_id: tên manifest}."""
    m = _doc(manifest)
    ten = {}
    for c in m["classes"]:
        nid = cay["hydro"][c["class_id"]]
        if cay["meta"]["muc_do"].get(nid) != c["muc"]:
            raise LoiCay(f"{nid}: mức {cay['meta']['muc_do'].get(nid)} ≠ manifest {c['muc']}")
        ten[c["class_id"]] = c["name"]
    return ten


def to_tien(cay, nid):
    """Đường từ L0 xuống node: [L0, L1, ...]."""
    duong = []
    while nid is not None:
        duong.append(nid)
        nid = cay["nodes"][nid].get("cha")
    return duong[::-1]


def load_anh_xa(path=ANH_XA, cay=None):
    """Bảng ánh xạ → {nguon: {'khop': 'nguyen'|'tu_khoa', 'dong': [...]}}. Kiểm: loai / do_tin hợp lệ, dich là node có thật,
    loai lop phải có dich, chua_anh_xa ⇔ do_tin none, mỗi dòng có mapping_rule_version, không trùng nhãn trong một nguồn,
    thuộc tính / cờ gán phải khai trong cây, Hydro khớp đúng tên manifest."""
    cay = cay or load_cay()
    d = _doc(path)
    if d["taxonomy_version"] != cay["meta"]["taxonomy_version"]:
        raise LoiCay(f"ánh xạ cho taxonomy {d['taxonomy_version']} ≠ cây {cay['meta']['taxonomy_version']}")
    tt = cay["meta"].get("thuoc_tinh", {})
    co = cay["meta"].get("co_nhan", {})
    out = {}
    for ng, khoi in d["nguon"].items():
        khop = khoi.get("khop", "nguyen")
        da = set()
        for r in khoi["nhan"]:
            nhan = tuple(r["nhan"]) if isinstance(r["nhan"], list) else r["nhan"]
            if nhan in da:
                raise LoiCay(f"{ng}: nhãn trùng {nhan!r}")
            da.add(nhan)
            if r["loai"] not in LOAI or r["do_tin"] not in DO_TIN:
                raise LoiCay(f"{ng}/{nhan!r}: loai / do_tin sai")
            if "mapping_rule_version" not in r:
                raise LoiCay(f"{ng}/{nhan!r}: thiếu mapping_rule_version")
            if r.get("dich") is not None and r["dich"] not in cay["nodes"]:
                raise LoiCay(f"{ng}/{nhan!r}: dich không tồn tại {r['dich']}")
            if r["loai"] == "lop" and r.get("dich") is None:
                raise LoiCay(f"{ng}/{nhan!r}: loai lop phải có dich")
            if (r["loai"] in ("chua_anh_xa", "bo_qua")) != (r["do_tin"] == "none"):
                raise LoiCay(f"{ng}/{nhan!r}: chua_anh_xa / bo_qua ⇔ do_tin none")
            if r.get("ma_mo_ho") and not r.get("mo_ho"):
                raise LoiCay(f"{ng}/{nhan!r}: có ma_mo_ho mà không mo_ho")
            if ng == "gpt_tu_khoa" and r["do_tin"] not in ("low", "none"):
                raise LoiCay(f"gpt/{nhan!r}: tên GPT chỉ được do_tin low")
            for k, v in (r.get("gan") or {}).items():
                if k == "muc_do":
                    ds = cay["meta"]["muc_do"].get(r["dich"], [])
                    if v not in ds:
                        raise LoiCay(f"{ng}/{nhan!r}: mức {v} không có trong {r['dich']}")
                elif k == "co_nhan":
                    if v not in co:
                        raise LoiCay(f"{ng}/{nhan!r}: cờ {v} chưa khai")
                elif k not in tt or v not in tt[k]["gia_tri"]:
                    raise LoiCay(f"{ng}/{nhan!r}: thuộc tính {k}={v} chưa khai")
        out[ng] = {"khop": khop, "dong": khoi["nhan"]}
    if "hydro" in out:
        ten = set(kiem_hydro_manifest(cay).values())
        co_ = {r["nhan"] for r in out["hydro"]["dong"]}
        if co_ != ten:
            raise LoiCay(f"hydro: nhãn {sorted(co_)} ≠ manifest {sorted(ten)}")
    out["_meta"] = {k: v for k, v in d.items() if k != "nguon"}
    return out


def _l0(cay, nid):
    return to_tien(cay, nid)[0] if nid else None


def tra(nguon, nhan, ax=None, cay=None):
    """Một nhãn nguồn → dict {nhan, loai, dich, duong, do_tin, gan, mo_ho, mapping_rule_version}.
    Không có trong bảng → loai 'khong_co' (không đoán; người xử lý)."""
    cay = cay or load_cay()
    ax = ax or load_anh_xa(cay=cay)
    if nguon not in ax or nguon == "_meta":
        raise LoiCay(f"nguồn lạ: {nguon}")
    khoi = ax[nguon]
    if khoi["khop"] == "tu_khoa":
        return _tra_tu_khoa(nhan, khoi["dong"], cay)
    for r in khoi["dong"]:
        if r["nhan"] == nhan:
            return _ket_qua(nhan, r, cay)
    return {"nhan": nhan, "loai": "khong_co", "dich": None, "duong": [], "do_tin": "none", "gan": {}, "mo_ho": True,
            "mapping_rule_version": None}


def _ket_qua(nhan, r, cay):
    return {"nhan": nhan, "loai": r["loai"], "dich": r.get("dich"), "duong": to_tien(cay, r["dich"]) if r.get("dich") else [],
            "do_tin": r["do_tin"], "gan": dict(r.get("gan") or {}), "mo_ho": bool(r.get("mo_ho")),
            "mapping_rule_version": r["mapping_rule_version"]}


def _tra_tu_khoa(nhan, dong, cay):
    s = (nhan or "").lower()
    trung = [r for r in dong if any(k in s for k in r["nhan"])]
    dich = {r["dich"] for r in trung}
    if len(dich) == 1:
        return _ket_qua(nhan, trung[0], cay)
    trang_thai = "CONFLICT_REVIEW" if dich else "UNCERTAIN"
    return {"nhan": nhan, "loai": "lop", "dich": "UNCERTAIN", "duong": ["UNCERTAIN"], "do_tin": "none", "gan": {},
            "mo_ho": True, "mapping_rule_version": None, "trang_thai": trang_thai, "ung_vien": sorted(dich)}


def tra_chuoi_the(nguon, chuoi, ax=None, cay=None):
    """Chuỗi thẻ (vd lop_andy 'khong_vet N04 abrasion_nhe nho_duoi_nguong'): khớp nguyên chuỗi trước, không khớp → tách theo
    khoảng trắng. Gộp: các node lớp + thuộc tính + cờ. Node lớp rơi vào ≥ 2 nhánh L0 khác nhau (vd DEFECT + NON_DEFECT)
    → trang_thai CONFLICT_REVIEW (không bỏ phiếu tự động — RPT-046 §3.2). Ngoại lệ QĐ 284: có `duoi_nguong` + không vết
    → lớp không lỗi, node lỗi chuyển sang `dau_hieu_ghi_nhan` (ghi nhận, chưa phải lỗi)."""
    cay = cay or load_cay()
    ax = ax or load_anh_xa(cay=cay)
    nguyen = tra(nguon, chuoi, ax, cay)
    phan = [nguyen] if nguyen["loai"] != "khong_co" else [tra(nguon, t, ax, cay) for t in chuoi.split()]
    lop = [p["dich"] for p in phan if p["loai"] in ("lop", "co_nhan") and p["dich"]]
    gan = {}
    for p in phan:
        gan.update(p["gan"])
    nhanh = {_l0(cay, x) for x in lop}
    dau_hieu = []
    if gan.get("duoi_nguong") is True and "NON_DEFECT" in nhanh:
        # QĐ 284: dấu hiệu lỗi dưới ngưỡng + không vết = KHÔNG LỖI, dấu hiệu chỉ GHI NHẬN (không phải xung đột)
        dau_hieu = [x for x in lop if _l0(cay, x) == "DEFECT"]
        lop = [x for x in lop if _l0(cay, x) != "DEFECT"]
        nhanh = {_l0(cay, x) for x in lop}
    if any(p["loai"] == "khong_co" for p in phan):
        tt = "UNCERTAIN"
    elif len(nhanh) > 1:
        tt = "CONFLICT_REVIEW"
    else:
        tt = None
    return {"chuoi": chuoi, "phan": phan, "lop": lop, "gan": gan, "trang_thai": tt, "dau_hieu_ghi_nhan": dau_hieu,
            "mo_ho": any(p["mo_ho"] for p in phan) or tt is not None}


def dong_phang(cay=None, ax=None):
    """Bảng phẳng cho sheet: (1) cây — mỗi node một dòng; (2) ánh xạ — mỗi nhãn nguồn một dòng."""
    cay = cay or load_cay()
    ax = ax or load_anh_xa(cay=cay)
    cay_rows = []
    for n in cay["nodes"].values():
        d = to_tien(cay, n["id"])
        cay_rows.append({"id": n["id"], "tang": n["tang"], "cha": n.get("cha") or "", "duong": " > ".join(d),
                         "vai_tro": n.get("vai_tro", ""), "trang_thai_lop": n.get("trang_thai_lop", ""),
                         "hydro_class_id": n.get("hydro_class_id", ""), "muc_do": ", ".join(cay["meta"]["muc_do"].get(n["id"], [])),
                         "ma_ref016": n.get("ma_ref016", ""), "ten_vi": n.get("ten_vi", ""), "can_cu": n.get("can_cu", "")})
    ax_rows = []
    for ng, khoi in ax.items():
        if ng == "_meta":
            continue
        for r in khoi["dong"]:
            nh = ", ".join(r["nhan"]) if isinstance(r["nhan"], list) else r["nhan"]
            ax_rows.append({"nguon": ng, "nhan": nh, "loai": r["loai"], "dich": r.get("dich") or "",
                            "duong": " > ".join(to_tien(cay, r["dich"])) if r.get("dich") else "",
                            "do_tin": r["do_tin"], "gan": ", ".join(f"{k}={v}" for k, v in (r.get("gan") or {}).items()),
                            "mo_ho": "có" if r.get("mo_ho") else "", "ma_mo_ho": r.get("ma_mo_ho", ""), "mapping_rule_version": r["mapping_rule_version"],
                            "ghi_chu": r.get("ghi_chu", "")})
    return cay_rows, ax_rows
