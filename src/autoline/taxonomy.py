"""Bo lop linh dong: goi tai san -> danh muc lop -> ho so + 5 trang thai ngoai lop (ALN-CONS-034 v1.1 B01–B11, QĐ 84; FID-007 v1.7).

Lop tren classes.py (khong sua loi Hydro): 7 lop Hydro doc tu manifest khoa qua classes.load(); danh muc them vong doi / cha / lop moi;
ho so chon lop bat + anh xa hien thi. Nhan goc luon giu class_id danh muc; nhan theo ho so = phep chieu, khong ghi de (B08).
Cach hieu khoa (CONS-034 §4.1): not_defect khong co class_id, khong phai lop detector (B06) · not_assessed theo cap (anh, lop) (B09).
Test nghiem thu N1–N12: tests/test_taxonomy.py.
"""
import json
from pathlib import Path

import yaml

from . import classes

ROOT = Path(__file__).resolve().parents[2]
GOI = ROOT / "configs" / "domains"
CATALOG = GOI / "cable" / "catalog.yaml"
HO_SO_HYDRO7 = GOI / "cable" / "profiles" / "hydro7.yaml"

TRANG_THAI = ("not_defect", "uncertain", "out_of_scope", "other_defect", "not_assessed")   # B05 — khong phai lop
MENU_OTHER = ("uncertain", "out_of_scope", "other_defect")                                # nut "other" tren CVAT (Andy #558)
VONG_DOI = ("active", "deprecated", "merged", "split", "superseded")                       # B03
CAN_THAY = ("merged", "superseded")
TEN_CAM = {"other", *TRANG_THAI}                                                           # ten danh rieng, khong dung lam ten lop
# ma bat dinh D1b cu -> trang thai moi (CONS-034 §4.2 N3)
TU_D1B = {**{m: "uncertain" for m in classes.UNCERTAINTY["nguoi_duyet"]}, **{m: "uncertain" for m in classes.UNCERTAINTY["may"]},
          "luat_cap_chua_co": "uncertain", "ngoai_7_lop": "other_defect", "khong_phai_loi": "not_defect"}


class TaxonomyError(classes.TaxonomyError):
    """Danh muc / ho so / nhan sai hop dong: dung."""


def _lock_path(p):
    return Path(p).with_name(Path(p).stem + ".lock.json")


def _dinh_danh(cat):
    """{class_id: [ten, [muc]]} — phan BAT BIEN cua danh muc (N4)."""
    return {str(k): [v["ten"], list(v["muc"])] for k, v in sorted(cat["lop"].items())}


def load_catalog(path=CATALOG, tax=None, kiem_khoa=True):
    """Danh muc = 7 lop Hydro (manifest khoa) + vong doi + lop_them. Kiem: vong doi hop le, khong trung id / ten, ten khong danh rieng,
    lop co trong khoa phai con va giu nguyen ten + muc (khong xoa, khong doi nghia, khong tai dung id)."""
    path = Path(path)
    d = yaml.safe_load(path.read_text(encoding="utf-8"))
    tax = tax or classes.load()
    lop = {}
    for c in tax["classes"]:
        lop[c["class_id"]] = {"class_id": c["class_id"], "ten": c["name"], "muc": list(c["muc"]), "nguon": "hydro_manifest", "trang_thai": None,
                              "cha": None, "thay_bang": None}
    for c in d.get("lop_them") or []:
        cid = c.get("class_id")
        if cid in lop:
            raise TaxonomyError(f"class_id {cid} trung lop da co — khong tai dung ma (B03)")
        if not isinstance(cid, int) or cid < 101:
            raise TaxonomyError(f"lop moi phai co class_id nguyen >= 101: {cid!r}")
        if not c.get("nguon"):
            raise TaxonomyError(f"lop {cid} thieu `nguon` (chuyen gia / tai lieu — B14)")
        lop[cid] = {"class_id": cid, "ten": c["ten"], "muc": list(c.get("muc") or []), "nguon": c["nguon"], "trang_thai": c.get("trang_thai"),
                    "cha": c.get("cha"), "thay_bang": c.get("thay_bang")}
    for cid, v in (d.get("vong_doi") or {}).items():
        if cid not in lop:
            raise TaxonomyError(f"vong_doi cho class_id la: {cid}")
        lop[cid].update({k: v.get(k) for k in ("trang_thai", "cha", "thay_bang") if k in v})
    ten = [v["ten"] for v in lop.values()]
    if len(set(ten)) != len(ten):
        raise TaxonomyError("trung ten lop trong danh muc")
    for v in lop.values():
        if v["ten"] in TEN_CAM or str(v["ten"]).lower() in TEN_CAM:
            raise TaxonomyError(f"ten lop '{v['ten']}' la ten danh rieng cua trang thai (B05)")
        if v["trang_thai"] not in VONG_DOI:
            raise TaxonomyError(f"lop {v['class_id']}: trang_thai {v['trang_thai']!r} khong thuoc {VONG_DOI}")
        if v["trang_thai"] in CAN_THAY and v.get("thay_bang") not in lop:
            raise TaxonomyError(f"lop {v['class_id']} {v['trang_thai']} phai co `thay_bang` tro toi lop co that")
        if v["cha"] is not None and v["cha"] not in lop:
            raise TaxonomyError(f"lop {v['class_id']}: cha {v['cha']} khong co trong danh muc")
    cat = {"goi_id": d["goi_id"], "catalog_id": d["catalog_id"], "catalog_version": str(d["catalog_version"]), "lop": lop,
           "taxonomy": classes.version_info(tax), "_tax": tax}
    if kiem_khoa:
        lp = _lock_path(path)
        if not lp.exists():
            raise TaxonomyError(f"thieu tep khoa {lp.name} — chay taxonomy.ghi_khoa_catalog()")
        cu = json.loads(lp.read_text(encoding="utf-8"))["dinh_danh"]
        moi = _dinh_danh(cat)
        for k, v in cu.items():
            if k not in moi:
                raise TaxonomyError(f"class_id {k} bi xoa khoi danh muc — chi duoc doi trang_thai (B03)")
            if moi[k] != v:
                raise TaxonomyError(f"class_id {k} doi ten / muc {v} -> {moi[k]} — doi nghia = ma moi + superseded (B03)")
    return cat


def ghi_khoa_catalog(path=CATALOG, tax=None):
    """Them dinh danh lop moi vao khoa; lop cu phai giu nguyen (load_catalog kiem truoc khi ghi)."""
    cat = load_catalog(path, tax, kiem_khoa=_lock_path(path).exists())
    _lock_path(path).write_text(json.dumps({"catalog_id": cat["catalog_id"], "catalog_version": cat["catalog_version"],
                                            "dinh_danh": _dinh_danh(cat)}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
    return cat


def load_ho_so(path=HO_SO_HYDRO7, cat=None):
    """Ho so: lop bat (phai active trong danh muc) + anh xa hien thi + sha (B04, B10)."""
    path = Path(path)
    raw = path.read_bytes()
    d = yaml.safe_load(raw.decode("utf-8"))
    cat = cat or load_catalog()
    if d.get("goi_id") != cat["goi_id"] or str(d.get("catalog_version")) != cat["catalog_version"]:
        raise TaxonomyError(f"ho so {d.get('ho_so_id')} tro sai goi / phien ban danh muc")
    bat = list(d.get("bat") or [])
    if not bat or len(set(bat)) != len(bat):
        raise TaxonomyError("ho so phai bat >= 1 lop, khong trung")
    for cid in bat:
        if cid not in cat["lop"]:
            raise TaxonomyError(f"ho so bat class_id la: {cid}")
        if cat["lop"][cid]["trang_thai"] != "active":
            raise TaxonomyError(f"ho so bat lop {cid} dang {cat['lop'][cid]['trang_thai']} — chi bat lop active")
    anh_xa = {int(k): str(v) for k, v in (d.get("anh_xa") or {}).items()}
    for k, v in anh_xa.items():
        if k not in bat:
            raise TaxonomyError(f"anh_xa cho lop khong bat: {k}")
        if v in TEN_CAM:
            raise TaxonomyError(f"nhan hien thi '{v}' trung ten trang thai")
    return {"ho_so_id": d["ho_so_id"], "ho_so_version": str(d["ho_so_version"]), "goi_id": d["goi_id"], "thu_nghiem": bool(d.get("thu_nghiem")),
            "bat": bat, "anh_xa": anh_xa, "sha256": classes.canonical_sha(d), "catalog_version": cat["catalog_version"], "_cat": cat}


def nhan_hien_thi(cid, hs):
    return hs["anh_xa"].get(cid, hs["_cat"]["lop"][cid]["ten"])


def lop_hien_thi(hs):
    """Danh sach nhan hien thi cua ho so (sau anh xa, giu thu tu bat, bo trung)."""
    out = []
    for cid in hs["bat"]:
        t = nhan_hien_thi(cid, hs)
        if t not in out:
            out.append(t)
    return out


def tu_ban_ghi_cu(a):
    """Nhan cu (classes: lop / muc hoac bat_dinh + ma D1b) -> nhan goc moi: {class_id, muc} hoac {trang_thai, ma_cu} (N3). Khong mat thong tin."""
    if a.get("bat_dinh"):
        ma = a.get("uncertainty_reason")
        if ma not in TU_D1B:
            raise TaxonomyError(f"ma bat dinh khong anh xa duoc: {ma!r}")
        return {"trang_thai": TU_D1B[ma], "ma_cu": ma, "bbox": a.get("bbox")}
    return {"class_id": classes.class_id(a["lop"], classes.load()), "muc": a.get("muc"), "bbox": a.get("bbox")}


def chieu(nhan, hs):
    """Nhan goc -> nhan theo ho so (khong sua `nhan`). Lop khong bat -> out_of_scope (giu class_id goc). Trang thai giu nguyen."""
    if "trang_thai" in nhan and nhan.get("class_id") is None:
        if nhan["trang_thai"] not in TRANG_THAI:
            raise TaxonomyError(f"trang thai la: {nhan['trang_thai']!r}")
        return {**nhan}
    cid = nhan["class_id"]
    if cid not in hs["_cat"]["lop"]:
        raise TaxonomyError(f"class_id {cid} khong co trong danh muc")
    if cid not in hs["bat"]:
        return {**nhan, "trang_thai": "out_of_scope", "nhan": None}
    return {**nhan, "nhan": nhan_hien_thi(cid, hs)}


def chua_xet(da_xet_lop, hs):
    """B09: lop bat trong ho so ma anh chua duoc xet (theo cap anh–lop) -> not_assessed cho cac lop do. `da_xet_lop` = class_id da xet."""
    return [cid for cid in hs["bat"] if cid not in set(da_xet_lop)]


def target(nhan_anh, da_xet_lop, hs):
    """Target train cho 1 anh (B06, B09): box lop bat da xet -> {nhan, bbox}; not_defect -> vung am (nen, khong box);
    con lai (uncertain / out_of_scope / other_defect / lop chua xet) -> vung bo qua. Khong bao gio tao box nhan not_defect."""
    xet = set(da_xet_lop)
    out = {"box": [], "vung_am": [], "bo_qua": [], "not_assessed": chua_xet(da_xet_lop, hs)}
    for n in nhan_anh:
        p = chieu(n, hs)
        tt = p.get("trang_thai")
        if tt == "not_defect":
            out["vung_am"].append(p.get("bbox"))
        elif tt is not None or p["class_id"] not in xet:
            out["bo_qua"].append(p.get("bbox"))
        else:
            out["box"].append({"nhan": p["nhan"], "bbox": p.get("bbox")})
    return out


def cvat_labels(hs):
    """Nhan CVAT sinh tu ho so (N9): lop bat (dung khuon classes.cvat_labels) + `other` (chon trang thai) + `not_defect`."""
    tax = hs["_cat"]["_tax"]
    goc = {c["name"]: c for c in classes.cvat_labels(tax)}
    lop = []
    for cid in hs["bat"]:
        t = hs["_cat"]["lop"][cid]["ten"]
        if t in goc:
            lop.append(goc[t])
        else:
            lop.append({"name": t, "type": "rectangle", "attributes": [{"name": "muc", "mutable": True, "input_type": "select",
                                                                       "default_value": classes.CHUA_CHON,
                                                                       "values": [classes.CHUA_CHON] + hs["_cat"]["lop"][cid]["muc"]}]})
    other = {"name": "other", "type": "rectangle", "attributes": [{"name": "trang_thai", "mutable": True, "input_type": "select",
                                                                   "default_value": classes.CHUA_CHON, "values": [classes.CHUA_CHON, *MENU_OTHER]}]}
    return lop + [other, {"name": "not_defect", "type": "rectangle", "attributes": []}]


def kiem_tuong_thich(meta, hs):
    """N11: model / so do phai mang sha ho so dang dung; lech -> tu choi."""
    if meta.get("ho_so_id") != hs["ho_so_id"] or meta.get("ho_so_sha256") != hs["sha256"]:
        raise TaxonomyError(f"model / so do cua ho so {meta.get('ho_so_id')} ({str(meta.get('ho_so_sha256'))[:12]}) khong dung voi "
                            f"{hs['ho_so_id']} ({hs['sha256'][:12]})")


def version_info(hs):
    return {"goi_id": hs["goi_id"], "catalog_version": hs["catalog_version"], "ho_so_id": hs["ho_so_id"], "ho_so_version": hs["ho_so_version"],
            "ho_so_sha256": hs["sha256"], **hs["_cat"]["taxonomy"],
            **{k: hs["_cat"]["_tax"][k] for k in ("categories_sha256", "levels_sha256")}}
