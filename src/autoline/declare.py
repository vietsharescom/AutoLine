"""Khai bao lop (ALN-FID-014 v1.3 §3.1, §3.1b, §3.2, §3.12): doc tu dien + card thuoc tinh + card lop + luat tu MOT tep YAML co phien ban.
Lop / muc chi doc qua classes.load (FID-007) — khong dinh nghia lop lan thu hai. Moi luat mang `nguon` (5 nhan). Sua noi dung ma khong
tang tu_dien_version (sha khoa canh YAML) -> loi. Dot 1 ALN-056: tu dien + kiem; prompt / schema / anchor o dot 2.
@req SRS-CS-001 SRS-CS-004 SRS-S1-005"""
import hashlib
import json
from pathlib import Path

import yaml

from . import classes

ROOT = Path(__file__).resolve().parents[2]
TU_DIEN = ROOT / "configs" / "class_cards" / "hydro7_tu_dien.yaml"
NGUON = ("HYDRO_SOURCE", "HYDRO_DATA", "AUTOLINE_OPERATIONAL", "HYPOTHESIS", "UNRESOLVED")
NGUON_CHAY_CHINH = ("HYDRO_SOURCE", "HYDRO_DATA", "AUTOLINE_OPERATIONAL")
THUOC_TINH = ("T1_gap", "T2_lower_layer", "T3_cut_end", "T4_off_path", "T5_material_on_top", "T6_fused", "T7_flattened",
              "T8_groove_along", "T9_extent", "T10_span", "T11a_other_mark", "T11b_not_cable_damage")
GIA_TRI = {**{t: ("yes", "no", "unclear") for t in THUOC_TINH}, "T9_extent": ("short", "long", "unclear"), "T10_span": ("one", "several", "unclear")}
LOAI_LUAT = ("bat_buoc", "mot_trong", "loai_tru")


class DeclareError(ValueError):
    """Tu dien / card sai hop dong FID-014 -> dung, khong chay."""


def _lock_path(p):
    return Path(p).with_suffix(".lock.json")


def noi_dung_sha(d):
    return hashlib.sha256(json.dumps(d, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode("utf-8")).hexdigest()


def khoa(path=TU_DIEN):
    """Ghi tep khoa canh YAML: {tu_dien_version, noi_dung_sha256}. Chay sau khi tang tu_dien_version."""
    d = yaml.safe_load(Path(path).read_text(encoding="utf-8"))
    lk = {"tu_dien_version": str(d["tu_dien_version"]), "noi_dung_sha256": noi_dung_sha(d)}
    _lock_path(path).write_text(json.dumps(lk, indent=1) + "\n", encoding="utf-8", newline="\n")
    return lk


def _nguon(x, cho):
    if x.get("nguon") not in NGUON:
        raise DeclareError(f"{cho}: nguon {x.get('nguon')!r} khong thuoc {NGUON} (FID-014 §3.1b)")


def _dieu_kien(dk, cho):
    for k, v in dk.items():
        if k not in GIA_TRI or v not in GIA_TRI[k]:
            raise DeclareError(f"{cho}: dieu kien {k}={v!r} khong hop le")


def load_tu_dien(path=TU_DIEN, tax=None):
    tax = tax or classes.load()
    path = Path(path)
    d = yaml.safe_load(path.read_text(encoding="utf-8"))
    lp = _lock_path(path)
    lk = json.loads(lp.read_text(encoding="utf-8")) if lp.exists() else {}
    if str(lk.get("tu_dien_version")) != str(d.get("tu_dien_version")):
        raise DeclareError(f"tu_dien_version {d.get('tu_dien_version')} chua khoa (tep khoa: {lk.get('tu_dien_version')}) — chay declare.khoa()")
    if lk.get("noi_dung_sha256") != noi_dung_sha(d):
        raise DeclareError("noi dung tu dien doi ma khong tang tu_dien_version (sha lech tep khoa) — T2")
    for k in ("taxonomy_id", "annotation_policy_version", "categories_sha256", "levels_sha256"):
        if str(d.get(k)) != str(tax[k]):
            raise DeclareError(f"{k} lech manifest FID-007 ({d.get(k)} != {tax[k]}) — sha / phien ban")
    if str(d.get("taxonomy_version")) != str(tax["taxonomy_version"]):
        raise DeclareError("taxonomy_version lech manifest")
    if [t.get("ma") for t in d.get("thuoc_tinh", [])] != list(THUOC_TINH):
        raise DeclareError(f"thuoc_tinh phai dung 12 truong theo thu tu {THUOC_TINH}")
    for t in d["thuoc_tinh"]:
        _nguon(t, f"thuoc_tinh {t['ma']}")
        if tuple(t.get("gia_tri", ())) != GIA_TRI[t["ma"]]:
            raise DeclareError(f"thuoc_tinh {t['ma']}: gia_tri phai {GIA_TRI[t['ma']]}")
    man = sorted(tax["classes"], key=lambda c: c["class_id"])
    lop = d.get("lop", [])
    if [(c.get("class_id"), c.get("ten")) for c in lop] != [(c["class_id"], c["name"]) for c in man]:
        raise DeclareError("lop phai dung 7 lop, class_id + ten trung manifest FID-007 (T13)")
    for c in lop:
        if c.get("muc_s1") != tax["_by_name"][c["ten"]]["dinh_nghia_s1"]:
            raise DeclareError(f"{c['ten']}: muc_s1 phai trung nguyen van dinh_nghia_s1 manifest")
        _nguon(c["dinh_nghia_lop"], f"{c['ten']} dinh_nghia_lop")
        for dong in c.get("dau_hieu", []) + c.get("khong_phai_trong_lop", []) + c.get("lien_quan", []):
            _nguon(dong, f"{c['ten']} card")
        for l in c.get("luat", []):
            _nguon(l, f"{c['ten']} luat")
            if l.get("loai") not in LOAI_LUAT:
                raise DeclareError(f"{c['ten']}: loai luat {l.get('loai')!r}")
            for dk in (l["nhom"] if l["loai"] == "mot_trong" else [l["dieu_kien"]]):
                _dieu_kien(dk, c["ten"])
    ten = {c["ten"] for c in lop}
    for x in d.get("luat_cap", []):
        _nguon(x, f"luat_cap {x.get('cap')}")
        if len(x.get("cap", [])) != 2 or not set(x["cap"]) <= ten:
            raise DeclareError(f"luat_cap {x.get('cap')}: lop la (T13)")
        if x["nguon"] != "UNRESOLVED":
            if x.get("theo") not in GIA_TRI or not set(x.get("ket_qua", {})) <= set(GIA_TRI[x["theo"]]) or not set(x["ket_qua"].values()) <= set(x["cap"]):
                raise DeclareError(f"luat_cap {x['cap']}: theo / ket_qua sai")
    d["versions"] = {"tu_dien_id": d["tu_dien_id"], "tu_dien_version": str(d["tu_dien_version"]), "tu_dien_sha256": lk["noi_dung_sha256"],
                     **classes.version_info(tax)}
    return d


# ---------------------------------------------------------------- dot 2: prompt + schema + du an (FID-014 §3.3–§3.5, §3.9, T3–T5, T10, T11, T13)
PROMPTS = ROOT / "configs" / "prompts"
PROMPT_VERSION = "1.0.0"
TIM_VUNG_SYSTEM = ("You are inspecting one image of an overhead power cable. Only consider the cable itself; ignore the background, clamps, "
                   "bolts and support hardware. Scan the cable from one end to the other and list every visible defect region, including "
                   "small or light ones. Do not limit the number of regions. Do not name defect types. Keep a region even if you are not "
                   "sure what kind of defect it is. Return JSON only: {\"regions\": [{\"box_2d\": [x1, y1, x2, y2], \"note\": \"<= 5 words\"}]}.")
Y_TIM_VUNG = ("Only consider the cable itself; ignore the background, clamps, bolts and support hardware", "from one end to the other",
              "including small or light ones", "Do not limit the number of regions", "Do not name defect types",
              "Keep a region even if you are not sure")
CAU_CAM = ("may need repair", "natural wear", "NOT defects")
USER = "Image(s): {image_id}"
HAI_ANH = ("You see two images of the same region of an overhead power cable: (1) the full view with a frame drawn around the region, "
           "(2) a close-up crop of the framed region. Judge only what is inside the frame.")


def _sha_mau(t):
    return hashlib.sha256((t["system"] + "\n" + t["user"]).encode("utf-8")).hexdigest()


def _cau_thuoc_tinh(td):
    out = []
    for t in td["thuoc_tinh"]:
        dong = f"- {t['ma']} ({' / '.join(t['gia_tri'])}): {t['hoi']}"
        for k, nhan in (("look_for", "look for"), ("not_this", "not this"), ("unclear_when", "answer unclear when")):
            if t.get(k):
                dong += f" [{nhan}: {t[k]}]"
        out.append(dong)
    return "\n".join(out)


def _lop_m1(td):
    return "\n".join(f"- {c['ten']}: " + " ".join(f"{m}: {v}" for m, v in c["muc_s1"].items()) for c in td["lop"])


def tao_mau(td):
    """Sinh prompt M2 / M1 / M1b + schema tu tu dien (T13: ten lop, thuoc tinh luon khop card)."""
    m2 = {"system": HAI_ANH + " Answer every question below about the framed region. Use 'unclear' when the images do not show enough. "
                    "Do not name defect types. Return JSON only: attributes first, then evidence (at most 80 characters) and free_text "
                    "(at most 80 characters, your own short description).\n" + _cau_thuoc_tinh(td), "user": USER}
    m1 = {"system": HAI_ANH + " Choose exactly one label for the framed region from the list below, or 'uncertain' if the evidence is "
                    "not enough. Severity grades are listed only to describe each label. Return JSON only: label, then evidence "
                    "(at most 80 characters).\n" + _lop_m1(td) + "\n- uncertain", "user": USER}
    m1b = {"system": m1["system"] + "\nAlso answer these questions about the framed region (attributes):\n" + _cau_thuoc_tinh(td), "user": USER}
    for t in (m2, m1, m1b):
        t.update(prompt_version=PROMPT_VERSION, sha256=_sha_mau(t))
    thuoc = {"type": "object", "additionalProperties": False, "required": list(THUOC_TINH),
             "properties": {k: {"type": "string", "enum": list(GIA_TRI[k])} for k in THUOC_TINH}}
    chu = {"type": "string", "maxLength": 80}
    nhan = {"type": "string", "enum": [c["ten"] for c in td["lop"]] + ["uncertain"]}
    sc = {"m2": {"type": "object", "additionalProperties": False, "required": ["attributes", "evidence", "free_text"],
                 "properties": {"attributes": thuoc, "evidence": chu, "free_text": chu}},
          "m1": {"type": "object", "additionalProperties": False, "required": ["label", "evidence"], "properties": {"label": nhan, "evidence": chu}},
          "m1b": {"type": "object", "additionalProperties": False, "required": ["label", "attributes", "evidence"],
                  "properties": {"label": nhan, "attributes": thuoc, "evidence": chu}}}
    return {"m2": m2, "m1": m1, "m1b": m1b}, sc


def tao_m1_ho_so(td, hs):
    """M1 theo ho so (CONS-034 B05, B11, N10): chi lop bat (nhan hien thi sau anh xa) + duoc tra `uncertain` / `out_of_scope` / `not_defect`
    — khong ep chon. Mo ta lop lay tu card (muc S1); lop gop cung nhan hien thi -> gom mo ta. Khong ghi tep (prompt goc m1 giu nguyen)."""
    from . import taxonomy
    card = {c["ten"]: c for c in td["lop"]}
    dong = []
    for t in taxonomy.lop_hien_thi(hs):
        goc = [hs["_cat"]["lop"][cid]["ten"] for cid in hs["bat"] if taxonomy.nhan_hien_thi(cid, hs) == t]
        mo_ta = " | ".join(" ".join(f"{m}: {v}" for m, v in card[g]["muc_s1"].items()) for g in goc if g in card)
        dong.append(f"- {t}: {mo_ta}" if mo_ta else f"- {t}")
    ngoai = ["uncertain", "out_of_scope", "not_defect"]
    m = {"system": HAI_ANH + " Choose exactly one label for the framed region from the list below. Answer 'uncertain' if the evidence is "
                   "not enough, 'out_of_scope' if it is cable damage that none of the listed labels describes, 'not_defect' if the region shows "
                   "no damage (for example a stain, dirt spot, shadow or reflection). Severity grades are listed only to describe each label. "
                   "Return JSON only: label, then evidence (at most 80 characters).\n" + "\n".join(dong) + "\n- " + "\n- ".join(ngoai),
         "user": USER, "prompt_version": PROMPT_VERSION}
    m["sha256"] = _sha_mau(m)
    sc = {"type": "object", "additionalProperties": False, "required": ["label", "evidence"],
          "properties": {"label": {"type": "string", "enum": taxonomy.lop_hien_thi(hs) + ngoai}, "evidence": {"type": "string", "maxLength": 80}}}
    return m, sc


def _dump(d):
    return yaml.safe_dump(d, allow_unicode=True, sort_keys=False, width=10000)


def ghi_prompt(td, tax, out=PROMPTS):
    """Ghi 3 tep prompt + 2 tep schema (sinh tu tu dien). Chay lai khi tang tu_dien_version."""
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    mau, sc = tao_mau(td)
    tv = {"system": TIM_VUNG_SYSTEM, "user": USER, "prompt_version": PROMPT_VERSION}
    tv["sha256"] = _sha_mau(tv)
    kiem_tim_vung(tv, tax)
    (out / "vlm_tim_vung.yaml").write_text(_dump({"fid": "ALN-FID-014 v1.3 §3.3", **tv}), encoding="utf-8", newline="\n")
    (out / "vlm_thuoc_tinh.yaml").write_text(_dump({"fid": "ALN-FID-014 v1.3 §3.4 M2", "tu_dien_version": td["tu_dien_version"], **mau["m2"]}),
                                             encoding="utf-8", newline="\n")
    (out / "vlm_chon_lop.yaml").write_text(_dump({"fid": "ALN-FID-014 v1.3 §3.4 M1 / M1b", "tu_dien_version": td["tu_dien_version"],
                                                  "m1": mau["m1"], "m1b": mau["m1b"]}), encoding="utf-8", newline="\n")
    (out / "vlm_thuoc_tinh.schema.json").write_text(json.dumps(sc["m2"], indent=1) + "\n", encoding="utf-8", newline="\n")
    (out / "vlm_chon_lop.schema.json").write_text(json.dumps({"m1": sc["m1"], "m1b": sc["m1b"]}, indent=1) + "\n", encoding="utf-8", newline="\n")
    return out


def kiem_tim_vung(t, tax):
    """T3: sha khop · du 6 y bat buoc F05 · khong cau cam · khong ten lop · khong '#' · dung 1 cho trong {image_id}."""
    if _sha_mau(t) != t.get("sha256"):
        raise DeclareError("prompt tim vung: sha lech")
    chu = t["system"] + " " + t["user"]
    if any(y.lower() not in chu.lower() for y in Y_TIM_VUNG):
        raise DeclareError("prompt tim vung thieu y bat buoc F05")
    if any(c.lower() in chu.lower() for c in CAU_CAM) or "#" in chu or t["user"].count("{image_id}") != 1:
        raise DeclareError("prompt tim vung co cau cam / '#' / sai cho trong")
    if any(c["name"] in chu.lower() for c in tax["classes"]):
        raise DeclareError("prompt tim vung co ten lop (luot 1 khong goi ten)")


def _bon(d):
    return {k: d[k] for k in ("system", "user", "prompt_version", "sha256")}


def load_project(prompts_dir=PROMPTS, tu_dien=TU_DIEN):
    """-> {taxonomy, tu_dien, prompts{tim_vung, m1, m1b, m2}, schemas{m1, m1b, m2}, anchor_set, versions{ten: {...}}} (§3.11)."""
    tax = classes.load()
    td = load_tu_dien(tu_dien, tax)
    p = Path(prompts_dir)

    def rd(f):
        return yaml.safe_load((p / f).read_text(encoding="utf-8"))
    tv = _bon(rd("vlm_tim_vung.yaml"))
    kiem_tim_vung(tv, tax)
    m2, cl = rd("vlm_thuoc_tinh.yaml"), rd("vlm_chon_lop.yaml")
    mau, sc_mong = tao_mau(td)
    co = {"m2": _bon(m2), "m1": _bon(cl["m1"]), "m1b": _bon(cl["m1b"])}
    for k in co:
        if co[k] != mau[k] or _sha_mau(co[k]) != co[k]["sha256"]:
            raise DeclareError(f"prompt {k} lech tu dien / sha (T13) — chay declare.ghi_prompt()")
    sc = {"m2": json.loads((p / "vlm_thuoc_tinh.schema.json").read_text(encoding="utf-8")),
          **json.loads((p / "vlm_chon_lop.schema.json").read_text(encoding="utf-8"))}
    if sc != sc_mong:
        raise DeclareError("schema lech tu dien / manifest (T13)")
    prompts = {"tim_vung": tv, **co}
    ver = {k: {"tu_dien_version": td["tu_dien_version"], "prompt_version": t["prompt_version"], "prompt_sha256": t["sha256"],
               "schema_sha256": hashlib.sha256(json.dumps(sc[k], sort_keys=True).encode()).hexdigest() if k in sc else None,
               "anchor_set_version": None, "model": None} for k, t in prompts.items()}
    return {"taxonomy": tax, "tu_dien": td, "prompts": prompts, "schemas": sc, "anchor_set": None, "versions": ver}


def tao_request(pj, ten, anh, params=None):
    """Request luot 2 (nhieu anh, ma mo) qua leak_guard + kiem (T4, T10)."""
    from . import leak_guard
    req = leak_guard.build_request_nhieu(pj["prompts"][ten], anh, pj["versions"][ten], params)
    leak_guard.check_request(req)
    return req


def kiem_khach(khach, pj, tax):
    """§3.9 / T11: chu khach la ho so, khong vao prompt; lop khach ngoai taxonomy -> ngoai_taxonomy (bao Andy)."""
    ten = {c["name"] for c in tax["classes"]}
    ngoai = [l for l in khach.get("lop", []) if l not in ten]
    chu = " ".join(t["system"] + " " + t["user"] for t in pj["prompts"].values()).lower()
    for s in list(khach.get("mo_ta", [])) + ngoai:
        if s.lower() in chu:
            raise DeclareError(f"chu khach lot vao prompt: {s[:40]}")
    return {"ngoai_taxonomy": ngoai}
