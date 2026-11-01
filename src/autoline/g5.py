"""Engine goi ten theo thuoc tinh G5 (ALN-FID-014 v1.3 §3.6, §3.12): 3 luot JSON -> lop goi y hoac uncertain + 3 truong D1b (FID-007 v1.4).
Thu tu co dinh: 0 kiem schema · 6 bo phieu 3 luot (truoc, de 1–5 chay tren thuoc tinh da so) · 1 T11 · 2–4 ung vien + luat cap ·
5 tu dien (chi M3a / M3b). Chay chinh chi dung luat nguon HYDRO_SOURCE / HYDRO_DATA / AUTOLINE_OPERATIONAL; HYPOTHESIS chi che do
thi_nghiem; UNRESOLVED khong bao gio. G5 la GIA THUYET (F07) — N1 do; suggested_class chi la goi y, nguoi chot (SRS-S1-005). Khong doan muc.
@req SRS-CS-001 SRS-S1-005"""
import itertools
import re

from .declare import GIA_TRI, NGUON_CHAY_CHINH, THUOC_TINH

KHOA_DAU_RA = {"attributes", "evidence", "free_text"}
KHOA_PHU = {"confidence"}                 # F11: API tra thi chi luu, khong vao luat
LECH_TOI_DA = 3                           # F14: >= 3 / 12 truong lech giua 2 luot bat ky -> phieu_lech (dang ky truoc N1)
LOI = THUOC_TINH[:8]                      # T1–T8: thuoc tinh dau hieu loi (buoc 1 xet cung T11a / T11b)


class _KQ(Exception):
    def __init__(self, status, utype=None, reason=None, lop=None):
        super().__init__(reason)
        self.status, self.utype, self.reason, self.lop = status, utype, reason, lop


def kiem_dau_ra(o):
    """Buoc 0 (T5): additionalProperties false moi tang; gia tri ngoai enum -> loi."""
    if not isinstance(o, dict) or not KHOA_DAU_RA <= set(o) or set(o) - KHOA_DAU_RA - KHOA_PHU:
        return False
    a = o["attributes"]
    return isinstance(a, dict) and set(a) == set(THUOC_TINH) and all(a[k] in GIA_TRI[k] for k in THUOC_TINH)


def bo_phieu(attrs):
    """Buoc 6 (F14): lech = khac gia tri (unclear != yes / no). >= LECH_TOI_DA giua 2 luot bat ky -> None; khong -> da so tung truong."""
    for x, y in itertools.combinations(attrs, 2):
        if sum(x[k] != y[k] for k in THUOC_TINH) >= LECH_TOI_DA:
            return None
    ds = {}
    for k in THUOC_TINH:
        vs = [a[k] for a in attrs]
        top = max(set(vs), key=lambda v: (vs.count(v), v))
        ds[k] = top if vs.count(top) * 3 >= 2 * len(vs) else "unclear"
    return ds


def _khop(dk, a, unclear_la_yes):
    return all(a[k] == v or (unclear_la_yes and a[k] == "unclear") for k, v in dk.items())


def _thoa(lop, a, nguon_ok, unclear_la_yes=False):
    ls = [l for l in lop["luat"] if l["nguon"] in nguon_ok]
    duong = [l for l in ls if l["loai"] in ("bat_buoc", "mot_trong")]
    if not duong:
        return False
    for l in ls:
        if l["loai"] == "bat_buoc" and not _khop(l["dieu_kien"], a, unclear_la_yes):
            return False
        if l["loai"] == "mot_trong" and not any(_khop(g, a, unclear_la_yes) for g in l["nhom"]):
            return False
        if l["loai"] == "loai_tru" and _khop(l["dieu_kien"], a, False):
            return False
    return True


def _luat(a, td, nguon_ok):
    """Buoc 1–4 -> ten lop, hoac raise _KQ."""
    co_loi = any(a[k] == "yes" for k in LOI)
    if a["T11a_other_mark"] == "yes" or a["T11b_not_cable_damage"] == "yes":
        if co_loi:
            raise _KQ("uncertain", "may", "thuoc_tinh_xung_dot")
        if a["T11b_not_cable_damage"] == "yes":
            raise _KQ("not_defect", "ngoai_pham_vi", "khong_phai_loi")
        raise _KQ("out_of_scope", "ngoai_pham_vi", "ngoai_7_lop")
    tat_ca = NGUON_CHAY_CHINH + ("HYPOTHESIS",)
    ung = [c["ten"] for c in td["lop"] if _thoa(c, a, nguon_ok)]
    rong = [c["ten"] for c in td["lop"] if _thoa(c, a, tat_ca)]
    for x in td["luat_cap"]:                                      # cap UNRESOLVED: khong bao gio phan xu
        if x["nguon"] != "UNRESOLVED":
            continue
        co = set(x["cap"]) & set(ung + rong)
        kich = any(a[k] in v for k, v in x.get("kich_hoat", {}).items())
        if len(co) == 2 or (co and kich):
            raise _KQ("uncertain", "chua_co_luat", "luat_cap_chua_co")
    bong = set(rong) - set(ung)
    if bong:                                                      # lop chi thoa bang luat gia thuyet -> chua co luat
        raise _KQ("uncertain", "chua_co_luat", "luat_cap_chua_co")
    tiem = {c["ten"] for c in td["lop"] if _thoa(c, a, nguon_ok, unclear_la_yes=True)} - set(ung)
    if not ung:
        raise _KQ("uncertain", "may", "thieu_thong_tin" if tiem else "khong_dau_hieu")
    if tiem:
        raise _KQ("uncertain", "may", "thieu_thong_tin")
    if len(ung) == 1:
        return ung[0]
    thang = {c: 0 for c in ung}
    for x, y in itertools.combinations(ung, 2):
        lu = next((l for l in td["luat_cap"] if set(l["cap"]) == {x, y} and l["nguon"] in nguon_ok), None)
        if lu is None:
            raise _KQ("uncertain", "chua_co_luat", "luat_cap_chua_co")
        w = lu["ket_qua"].get(a[lu["theo"]])
        if w is None:
            raise _KQ("uncertain", "may", "thieu_thong_tin")
        thang[w] += 1
    top = [c for c, n in thang.items() if n == len(ung) - 1]
    if len(top) != 1:
        raise _KQ("uncertain", "may", "thuoc_tinh_xung_dot")
    return top[0]


def _chu(s):
    return " " + re.sub(r"[^\w\s]", " ", (s or "").lower()) + " "


def _tu_dien(lop, free_text, td, variant):
    """Buoc 5 (F09): chi M3a / M3b. Tu la / chung chung -> khong tac dong."""
    t = _chu(free_text)
    tdn = td["tu_dien"]
    for w in tdn["phu_dinh"]:
        if f" {w} " in t:
            raise _KQ("uncertain", "may", "phu_dinh")
    if variant == "M3a":
        for c in td["lop"]:
            for w in c.get("nhan_thay_the", []):
                if f" {w} " in t and c["ten"] != lop:
                    raise _KQ("uncertain", "may", "tu_dien_phu_quyet")
    if variant == "M3b":
        for w, tap in tdn["tu_mo_ho"].items():
            if f" {w} " in t and lop not in tap:
                raise _KQ("uncertain", "may", "tu_dien_phu_quyet")
    return lop


def decide(luot, td, variant="M2", che_do="chinh", meta=None):
    """3 luot dau ra GPT (cung crop) -> 1 ban ghi goi_ten (A.6, rut gon dot 1)."""
    meta = meta or {}
    nguon_ok = NGUON_CHAY_CHINH + (("HYPOTHESIS",) if che_do == "thi_nghiem" else ())
    rec = {"variant": variant, "che_do": che_do, "size_source": "vlm_coarse", "suggested_class": None, "votes": None,
           "uncertainty_type": None, "uncertainty_reason": None, "uncertainty_source": None,
           "versions": {**td["versions"], "prompt_version": meta.get("prompt_version"), "model": meta.get("model")}}
    try:
        if not all(kiem_dau_ra(o) for o in luot):
            raise _KQ("error")
        a = bo_phieu([o["attributes"] for o in luot])
        if a is None:
            raise _KQ("uncertain", "may", "phieu_lech")
        rec["votes"] = a
        lop = _luat(a, td, nguon_ok)
        if variant in ("M3a", "M3b"):
            lop = _tu_dien(lop, " ".join(o.get("free_text", "") for o in luot), td, variant)
        rec.update(status="suggested", suggested_class=lop)
    except _KQ as k:
        rec.update(status=k.status, uncertainty_type=k.utype, uncertainty_reason=k.reason)
    except ValueError:
        rec.update(status="error")
    if rec["uncertainty_type"]:
        rec["uncertainty_source"] = {"engine": "g5", "tu_dien_version": td["tu_dien_version"], "prompt_version": meta.get("prompt_version"),
                                     "model": meta.get("model")}
    return rec
