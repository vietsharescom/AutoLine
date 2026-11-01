"""Chuan hoa anh Hydro: tach vung cap + to nen, khong lam mat loi (ALN-FID-003 v1.2 APPROVED, QD 41 + 48; ALN-036, CONS-028 F28 dot 0).
  4 vung (§3.1): M_CORE than cap · M_EXT soi chia xac nhan · U khong chac (MAC DINH GIU) · BG chac chan nen (chi vung nay bi to).
  Mask Hydro bang mau, khong model (§3.2), luat lay tu EXP-013: khong xanh = G <= R + 12 hoac G <= B + 12; dai xanh dac (0, 128, 0) cuoi anh;
  thuoc = thanh phan cham mep dai, cach than cap >= 60 px. KHONG doc nhan / box gold de tao mask (QD 32, N36): ham tao mask chi nhan pixel.
  To nen giu khung, giu toa do (box_transform identity, §3.3). Mask hong -> REVIEW / FAIL, khong dung anh goc thay (§3.4).
  Dong doi (§3.5, §3.5b): 1 parent · mask la artefact (mask_source_image_id = parent) · danh muc phep bien doi bat bien `configs/transformations.yaml`
  · hop dong ghi tep PNG (khong metadata, ghi tam -> doc lai -> doi ten) · dung lai tat dinh `rebuild` · manifest derived ghi nguyen tu.
  Gioi han: chua noi FID-006 (verify_edge / lineage.resolve chua code) · chua dung de train chinh thuc toi khi T1–T9 qua (§4 "lam ngay / chua train").
  PASS chi noi mask dat chat luong — khong chung minh khong mat loi, khong cap quyen dung.
@req SRS-DATA-006 SRS-DATA-007 SRS-DATA-013 SRS-CS-011"""
import hashlib
import io
import json
import os
import time
import uuid
from collections import Counter, defaultdict
from importlib import metadata
from pathlib import Path

import cv2
import numpy as np
import yaml
from PIL import Image

from . import leak_guard

ROOT = Path(__file__).resolve().parents[2]
CATALOG = ROOT / "configs" / "transformations.yaml"
RAW_DIR = ROOT / "data" / "raw"
BG, M_CORE, M_EXT, U = 0, 1, 2, 3                    # gia tri trong tep mask PNG; > 0 = vung giu (prep.mask_from_manifest doc > 0)
STATUSES = ("PASS", "REVIEW", "FAIL")
RECORD_FIELDS = ("image_id", "parent_image_id", "source_sha256", "mask_id", "mask_source_image_id", "mask_sha256", "mask_method", "mask_model_revision",
                 "mask_prompt_hash", "normalize_version", "background_color", "processor_config_hash", "transformation_id", "serialization_contract_sha256",
                 "output_sha256", "output_image_content_id", "annotation_ref", "box_transform", "status", "exclusion_reason")      # §3.5, 20 truong
CONFIG_KEYS = ("xanh_le", "dai_dac_rgb", "dai_dac_sai", "dai_dac_ti_le_hang", "khep_doc_px", "mo_px", "ke_than_px", "ext_day_toi_da_px",
               "thuoc_cach_than_px", "thuoc_dien_tich_min", "thuoc_ke_px", "ke_u_px", "core_ti_le_min", "core_ti_le_max")
CONTRACT_KEYS = ("library", "mode", "format", "compress_level", "optimize", "metadata")


class NormalizeError(ValueError):
    """Vi pham hop dong FID-003 -> tu choi (khong am tham sua)."""


def canon_sha(obj) -> str:
    return hashlib.sha256(json.dumps(obj, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode()).hexdigest()


# ---------------------------------------------------------------- danh muc phep bien doi (§3.5b, N22, N28, N35)
def load_catalog(path=CATALOG) -> dict:
    """-> {transformation_id: muc}. Kiem lai hash noi dung moi lan doc: cau hinh / hop dong bi sua tai cho -> NormalizeError."""
    doc = yaml.safe_load(Path(path).read_text(encoding="utf-8"))
    out = {}
    for e in doc.get("transformations", []):
        tid = e.get("transformation_id")
        if not tid or tid in out:
            raise NormalizeError(f"danh muc: transformation_id thieu / trung ({tid})")
        cfg, con = e.get("config") or {}, e.get("serialization_contract") or {}
        miss = [k for k in CONFIG_KEYS if k not in cfg] + [k for k in CONTRACT_KEYS if k not in con]
        if miss:
            raise NormalizeError(f"{tid}: thieu {miss}")
        if canon_sha({"normalize_version": e.get("normalize_version"), "background_color": e.get("background_color"), "config": cfg}) != e.get("processor_config_hash"):
            raise NormalizeError(f"{tid}: processor_config_hash lech noi dung (sua tai cho? doi cau hinh = ma moi)")
        if canon_sha(con) != e.get("serialization_contract_sha256"):
            raise NormalizeError(f"{tid}: serialization_contract_sha256 lech noi dung")
        out[tid] = e
    return out


def entry(tid, catalog=None) -> dict:
    cat = load_catalog() if catalog is None else catalog
    if tid not in cat:
        raise NormalizeError(f"transformation {tid!r} khong co trong danh muc")
    return cat[tid]


def _check_env(contract):
    lib, ver = contract["library"].split("==")
    if metadata.version(lib) != ver:
        raise NormalizeError(f"moi truong khong khoa: {lib} {metadata.version(lib)} != {ver} (requirements.lock)")


# ---------------------------------------------------------------- tao mask (§3.2) — chi pixel, khong nhan
def _solid_top(rgb, cfg):
    """Hang dau tien cua dai xanh dac cuoi anh (EXP-013): hang co >= ti_le diem ~ (0, 128, 0). Khong co dai -> chieu cao anh."""
    ref, tol = np.array(cfg["dai_dac_rgb"]), cfg["dai_dac_sai"]
    solid = (np.abs(rgb.astype(int) - ref) < tol).all(axis=2)
    rows = solid.mean(axis=1) >= cfg["dai_dac_ti_le_hang"]
    top = len(rows)
    while top > 0 and rows[top - 1]:
        top -= 1
    return top


def _green(rgb, cfg):
    R, G, B = (rgb[:, :, i].astype(int) for i in range(3))
    return (G > R + cfg["xanh_le"]) & (G > B + cfg["xanh_le"])


def regions(rgb: np.ndarray, cfg: dict) -> dict:
    """Anh RGB (H, W, 3) uint8 -> {labels (H, W) uint8 BG / M_CORE / M_EXT / U, status, reasons, counts}. Khong nhan tham so nhan / box (N36)."""
    if rgb.ndim != 3 or rgb.shape[2] != 3 or rgb.dtype != np.uint8:
        raise NormalizeError("anh phai RGB uint8 (H, W, 3)")
    h, w = rgb.shape[:2]
    labels = np.zeros((h, w), np.uint8)                       # mac dinh BG; dai xanh dac + duoi luon BG
    top = _solid_top(rgb, cfg)
    reasons = []
    if top == 0:
        return {"labels": labels, "status": "FAIL", "reasons": ["khong_co_vung_tren_dai"], "counts": {}}
    green = _green(rgb[:top], cfg)
    ng = (~green).astype(np.uint8)
    m = cv2.morphologyEx(ng, cv2.MORPH_CLOSE, np.ones((cfg["khep_doc_px"], 1), np.uint8))
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((cfg["mo_px"], cfg["mo_px"]), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(m, connectivity=8)
    if n < 2:
        return {"labels": labels, "status": "FAIL", "reasons": ["mask_rong"], "counts": {}}
    core = lab == 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))
    frac = core.sum() / (h * w)
    if not cfg["core_ti_le_min"] <= frac <= cfg["core_ti_le_max"]:
        reasons.append(f"core_ti_le_{frac:.3f}_ngoai_khoang")
    sub = labels[:top]
    sub[core] = M_CORE
    # khoang cach toi than cap (px) cho moi diem ngoai than
    dist = cv2.distanceTransform((~core).astype(np.uint8), cv2.DIST_L2, 5)
    rest = (ng.astype(bool) & ~core).astype(np.uint8)
    k, ll, ss, _ = cv2.connectedComponentsWithStats(rest, connectivity=8)
    thuoc_cham, thuoc, cho = 0, np.zeros_like(rest), []
    for i in range(1, k):
        x, y, ww, hh, a = ss[i]
        sl = (slice(y, y + hh), slice(x, x + ww))
        comp = ll[sl] == i
        d = float(dist[sl][comp].min())
        cham_dai = y + hh >= top - 1 and top < h
        if cham_dai and a >= cfg["thuoc_dien_tich_min"]:
            if d >= cfg["thuoc_cach_than_px"]:
                thuoc[sl][comp] = 1                              # thuoc xa cap -> BG (§3.2 buoc 3)
                continue
            sub[sl][comp] = U                                    # thuoc cham / gan cap -> U, REVIEW
            thuoc_cham += 1
        elif d <= cfg["ke_than_px"] and min(ww, hh) <= cfg["ext_day_toi_da_px"]:
            sub[sl][comp] = M_EXT
        else:
            cho.append((sl, comp, d))
    # manh vien thuoc tach 1–2 px khoi than thuoc: nam TRON trong vung +-thuoc_ke_px quanh thuoc da xac nhan + xa cap -> cung la thuoc (BG)
    vung_thuoc = cv2.dilate(thuoc, np.ones((2 * cfg["thuoc_ke_px"] + 1,) * 2, np.uint8)).astype(bool)
    for sl, comp, d in cho:
        if d >= cfg["thuoc_cach_than_px"] and vung_thuoc[sl][comp].all():
            continue
        sub[sl][comp] = U                                        # moi thanh phan khong xanh con lai -> U, giu (§3.2 buoc 4, N24)
    if core[top - 1].any() and top < h:
        thuoc_cham += 1                                          # than cap cham dai -> khong tach duoc thuoc
    if thuoc_cham:
        reasons.append("thuoc_cham_cap")
    # diem xanh ke M_EXT / U -> U (§3.3 vien xanh, N25); xanh ke than cap -> van la ung vien BG (N5)
    near = cv2.dilate(((sub == M_EXT) | (sub == U)).astype(np.uint8), np.ones((2 * cfg["ke_u_px"] + 1,) * 2, np.uint8)).astype(bool)
    sub[near & (sub == BG) & green] = U
    status = "FAIL" if any(r.startswith("core_ti_le") for r in reasons) else "REVIEW" if reasons else "PASS"
    counts = {"core": int((labels == M_CORE).sum()), "ext": int((labels == M_EXT).sum()), "u": int((labels == U).sum()), "bg": int((labels == BG).sum()),
              "solid_top": int(top), "thuoc_cham": int(thuoc_cham), **_metrics(core, sub, top, h * w)}
    return {"labels": labels, "status": status, "reasons": reasons, "counts": counts}


def _metrics(core, sub, top, n_px) -> dict:
    """So do moi anh de tim ngoai le cho audit T6 (Copilot #382 diem 4) — KHONG doi nhan, KHONG doi status.
    Be rong cap theo cot (px): trung vi · p5 · p95 · lech (p95 - p5, lon = phinh / nghieng / mask loang). U: so manh + manh lon nhat."""
    col = core.sum(axis=0)
    col = col[col > 0]
    k, _l, st, _ = cv2.connectedComponentsWithStats((sub == U).astype(np.uint8), connectivity=8)
    u_area = st[1:, cv2.CC_STAT_AREA] if k > 1 else np.zeros(0, int)
    p5, p50, p95 = (np.percentile(col, (5, 50, 95)) if col.size else (0, 0, 0))
    return {"core_ti_le": round(float(core.sum() / n_px), 4), "cot_co_cap": int(col.size), "rong_tv": round(float(p50), 1), "rong_p5": round(float(p5), 1),
            "rong_p95": round(float(p95), 1), "rong_lech": round(float(p95 - p5), 1), "u_manh": int(len(u_area)), "u_manh_max": int(u_area.max()) if len(u_area) else 0,
            "u_ti_le": round(float((sub == U).sum() / n_px), 5), "ext_ti_le": round(float((sub == M_EXT).sum() / n_px), 5)}


def paint(rgb: np.ndarray, labels: np.ndarray, color) -> np.ndarray:
    """Chi to BG; pixel trong M_CORE / M_EXT / U giu nguyen tung byte (T3b). Giu khung (identity)."""
    if labels.shape != rgb.shape[:2]:
        raise NormalizeError("labels lech co anh")
    out = rgb.copy()
    out[labels == BG] = np.array(color, np.uint8)
    return out


# ---------------------------------------------------------------- hop dong ghi tep (§3.5b, N28, N29)
def encode_png(arr: np.ndarray, contract: dict) -> bytes:
    _check_env(contract)
    mode = "L" if arr.ndim == 2 else contract["mode"]
    b = io.BytesIO()
    Image.fromarray(arr, mode).save(b, contract["format"], compress_level=contract["compress_level"], optimize=contract["optimize"])
    return b.getvalue()


def write_png(path, arr: np.ndarray, contract: dict) -> str:
    """Ghi tam -> doc lai kiem pixel -> doi ten. -> sha256 byte tep (lay SAU khi doc lai)."""
    path = Path(path)
    _guard_out(path)
    data = encode_png(arr, contract)
    with Image.open(io.BytesIO(data)) as im:
        if not np.array_equal(np.asarray(im), arr):
            raise NormalizeError(f"doc lai {path.name} lech pixel")
    tmp = path.with_name(f".{path.name}.{uuid.uuid4().hex}.tmp")
    tmp.write_bytes(data)
    if leak_guard.sha256_file(tmp) != leak_guard.sha256_bytes(data):
        tmp.unlink()
        raise NormalizeError(f"ghi {path.name} lech byte")
    _replace(tmp, path)
    return leak_guard.sha256_bytes(data)


def _replace(tmp, path, tries=100):
    """os.replace nguyen tu; Windows tu choi (PermissionError) khi tien trinh khac dang thay cung dich -> thu lai co gioi han."""
    for i in range(tries):
        try:
            os.replace(tmp, path)
            return
        except PermissionError:
            if i == tries - 1:
                Path(tmp).unlink(missing_ok=True)
                raise
            time.sleep(0.01)


def _guard_out(path):
    p = Path(path).resolve()
    if p == RAW_DIR.resolve() or RAW_DIR.resolve() in p.parents:
        raise NormalizeError(f"khong ghi vao data/raw: {p} (N12, T4)")


# ---------------------------------------------------------------- tao dan xuat + dong doi (§3.5)
def derive(parent_id: str, parent_path, out_dir, tid: str, *, annotation_ref=None, catalog=None, expected_source_sha256=None) -> dict:
    """1 anh goc -> anh da to + mask PNG trong out_dir -> ban ghi manifest derived (20 truong). Moi anh cua nguon deu qua cung ham (N9).
    `expected_source_sha256`: sha byte ghi trong manifest goc; khac tep dang doc -> tu choi."""
    if not isinstance(parent_id, str) or not parent_id:
        raise NormalizeError("parent_image_id phai la 1 chuoi (dung 1 parent, N19)")
    e = entry(tid, catalog)
    out_dir = Path(out_dir)
    _guard_out(out_dir)
    src = Path(parent_path).read_bytes()
    ssha = leak_guard.sha256_bytes(src)
    if expected_source_sha256 and expected_source_sha256 != ssha:
        raise NormalizeError(f"{parent_id}: source_sha256 lech manifest goc")
    with Image.open(io.BytesIO(src)) as im:
        rgb = np.asarray(im.convert("RGB"))
    r = regions(rgb, e["config"])
    out_dir.mkdir(parents=True, exist_ok=True)
    image_id = f"{parent_id}@{tid}"
    stem = hashlib.sha256(image_id.encode()).hexdigest()[:16]
    msha = write_png(out_dir / f"{stem}_mask.png", r["labels"], e["serialization_contract"])
    rec = {k: None for k in RECORD_FIELDS}
    rec.update(image_id=image_id, parent_image_id=parent_id, source_sha256=ssha, mask_id=f"{stem}_mask.png", mask_source_image_id=parent_id, mask_sha256=msha,
               mask_method="hydro_color_v1", mask_model_revision="none", mask_prompt_hash="none", normalize_version=e["normalize_version"],
               background_color=list(e["background_color"]), processor_config_hash=e["processor_config_hash"], transformation_id=tid,
               serialization_contract_sha256=e["serialization_contract_sha256"], annotation_ref=annotation_ref, box_transform="identity",
               status=r["status"], exclusion_reason=";".join(r["reasons"]))
    if r["status"] == "PASS":
        out = paint(rgb, r["labels"], e["background_color"])
        if out.shape != rgb.shape:
            raise NormalizeError("box_transform identity vi pham: co anh doi")
        rec["output_sha256"] = write_png(out_dir / f"{stem}.png", out, e["serialization_contract"])
        rec["output_image_content_id"] = leak_guard.canonical_pixels(Image.fromarray(out))[1]
        rec["output_file"] = f"{stem}.png"
    rec["counts"] = r["counts"]
    return rec


def validate_record(rec: dict) -> None:
    """Truong bat buoc §3.5 (N10, N19, N27). Khong kiem quyen dung (FID-006)."""
    miss = [k for k in RECORD_FIELDS if k not in rec]
    if miss:
        raise NormalizeError(f"{rec.get('image_id')}: thieu truong {miss}")
    for k in ("mask_sha256", "normalize_version", "source_sha256", "transformation_id", "processor_config_hash", "serialization_contract_sha256"):
        if not rec.get(k):
            raise NormalizeError(f"{rec.get('image_id')}: {k} rong")
    if not isinstance(rec["parent_image_id"], str):
        raise NormalizeError(f"{rec['image_id']}: phai dung 1 parent (N19)")
    if rec["mask_source_image_id"] != rec["parent_image_id"]:
        raise NormalizeError(f"{rec['image_id']}: mask_source_image_id khac parent_image_id (N27)")
    if rec["box_transform"] != "identity":
        raise NormalizeError(f"{rec['image_id']}: box_transform {rec['box_transform']!r} (N13)")
    if rec["status"] not in STATUSES:
        raise NormalizeError(f"{rec['image_id']}: status {rec['status']!r}")


def write_manifest(path, records, parent) -> Path:
    """Manifest kind derived, ghi nguyen tu (ghi tam cung thu muc -> os.replace; N23, N34). `parent` = manifest goc cung thu muc (leak_guard)."""
    for r in records:
        validate_record(r)
    path = Path(path)
    _guard_out(path)
    if Path(parent).resolve().parent != path.resolve().parent:
        raise NormalizeError("manifest goc phai cung thu muc (leak_guard doc parent_manifest theo ten)")
    tmp = path.with_name(f".{path.name}.{uuid.uuid4().hex}.tmp")
    leak_guard.write_manifest(tmp, "derived", records, parent=parent)
    leak_guard.load_manifest(tmp)
    _replace(tmp, path)
    return path


def require_pass_records(manifest_path) -> list:
    """Cong dau vao train (T8, N8, N37): moi ban ghi phai PASS + du truong; thieu status / REVIEW / FAIL -> tu choi ca manifest. Khong cap quyen (FID-006)."""
    doc = leak_guard.load_manifest(manifest_path)
    if doc["kind"] != "derived":
        raise NormalizeError(f"manifest train phai derived, gap {doc['kind']}")
    bad = [r.get("image_id") for r in doc["records"] if r.get("status") != "PASS"]
    if bad:
        raise NormalizeError(f"manifest train co {len(bad)} anh khong PASS / thieu status: {bad[:5]}")
    for r in doc["records"]:
        validate_record(r)
    return doc["records"]


# ---------------------------------------------------------------- dung lai tat dinh (§3.5b, T7, N11, N17, N18)
def rebuild(rec: dict, parent_path, mask_path, catalog=None) -> dict:
    """Dung lai tu anh goc + tep mask + muc danh muc -> so output_sha256 + output_image_content_id. -> {match, problems}."""
    validate_record(rec)
    e = entry(rec["transformation_id"], catalog)
    probs = []
    if e["processor_config_hash"] != rec["processor_config_hash"] or e["serialization_contract_sha256"] != rec["serialization_contract_sha256"]:
        probs.append("muc danh muc khac ban ghi (N28, N35)")
    src = Path(parent_path).read_bytes()
    if leak_guard.sha256_bytes(src) != rec["source_sha256"]:
        probs.append("source_sha256 khac tep parent (N18, N21)")
    mb = Path(mask_path).read_bytes()
    if leak_guard.sha256_bytes(mb) != rec["mask_sha256"]:
        return {"match": False, "problems": probs + ["mask_sha256 lech tep mask (N11) — khong dung lai tren mask khong xac minh"]}
    if rec["status"] != "PASS":
        return {"match": False, "problems": probs + [f"status {rec['status']}: khong co anh ra"]}
    with Image.open(io.BytesIO(src)) as im:
        rgb = np.asarray(im.convert("RGB"))
    with Image.open(io.BytesIO(mb)) as im:
        labels = np.asarray(im)
    if labels.shape != rgb.shape[:2]:
        return {"match": False, "problems": probs + ["mask lech co anh"]}
    out = paint(rgb, labels, e["background_color"])
    data = encode_png(out, e["serialization_contract"])
    if leak_guard.sha256_bytes(data) != rec["output_sha256"]:
        probs.append("output_sha256 dung lai lech")
    if leak_guard.canonical_pixels(Image.fromarray(out))[1] != rec["output_image_content_id"]:
        probs.append("output_image_content_id dung lai lech")
    return {"match": not probs, "problems": probs}


# ---------------------------------------------------------------- do giu loi + bao cao loai tru (T2, T9) — chi DOC nhan sau khi mask da tao
def box_keep(labels: np.ndarray, box_xywh) -> dict:
    """Ti le dien tich box trong vung giu / BG / U + tam box co trong vung giu khong. Don vi: box."""
    H, W = labels.shape
    x, y, w, h = box_xywh
    x0, y0, x1, y1 = max(0, int(np.floor(x))), max(0, int(np.floor(y))), min(W, int(np.ceil(x + w))), min(H, int(np.ceil(y + h)))
    if x1 <= x0 or y1 <= y0:
        return {"keep": None, "bg": None, "u": None, "center_kept": None}
    p = labels[y0:y1, x0:x1]
    n = p.size
    cy, cx = min(H - 1, int(y + h / 2)), min(W - 1, int(x + w / 2))
    return {"keep": round(float((p != BG).sum() / n), 4), "bg": round(float((p == BG).sum() / n), 4), "u": round(float((p == U).sum() / n), 4),
            "center_kept": bool(labels[cy, cx] != BG)}


def exclusion_report(records, boxes) -> dict:
    """§3.4: so anh PASS / REVIEW / FAIL · box tren anh bi loai · ti le loai theo lop · cap (nhom, lop) bi loai HOAN TOAN (-> Andy quyet).
    boxes: [{parent_image_id, group, cls}]."""
    st = {r["parent_image_id"]: r.get("status") or "FAIL" for r in records}
    by_status = Counter(st.values())
    lop, cap = defaultdict(lambda: [0, 0]), defaultdict(lambda: [0, 0])
    ly_do = Counter(x for r in records if r.get("status") != "PASS" for x in (r.get("exclusion_reason") or "thieu_status").split(";") if x)
    for b in boxes:
        bi_loai = st.get(b["parent_image_id"], "FAIL") != "PASS"
        lop[b["cls"]][0] += 1
        lop[b["cls"]][1] += bi_loai
        cap[(b["group"], b["cls"])][0] += 1
        cap[(b["group"], b["cls"])][1] += bi_loai
    het = sorted([g, c] for (g, c), (n, k) in cap.items() if n == k)
    return {"anh": dict(by_status), "box_tren_anh_bi_loai": sum(k for _n, k in lop.values()),
            "ti_le_loai_theo_lop": {c: round(k / n, 4) for c, (n, k) in sorted(lop.items())}, "cap_nhom_lop_bi_loai_het": het,
            "ly_do": dict(ly_do), "can_andy_quyet": bool(het)}


def hydro_video(stem: str) -> str:
    """C01_A01_frame_000123 -> C01_A01 (cap + luot = video Hydro)."""
    return stem.split("_frame")[0]


def run_source(raw_dir, out_dir, tid, *, limit=None, catalog=None) -> dict:
    """Chuan hoa moi anh cua 1 nguon (doc manifest_sha256.json cua data/raw, chi doc) -> out_dir: anh + mask + goc.json (raw_inventory)
    + manifest.json (derived, nguyen tu) + so_do.jsonl (so do moi anh, T6) + RUN_INFO.json. Moi anh cung 1 cach xu ly (N9)."""
    import subprocess
    import sys
    from datetime import datetime, timezone
    raw_dir, out_dir = Path(raw_dir), Path(out_dir)
    _guard_out(out_dir)
    man = json.loads((raw_dir / "manifest_sha256.json").read_text(encoding="utf-8"))
    tep = sorted((t for t in man["tep"] if "/images/" in t["path"]), key=lambda t: t["path"])[:limit]
    out_dir.mkdir(parents=True, exist_ok=True)
    goc = leak_guard.write_manifest(out_dir / "goc.json", "raw_inventory",
                                    [{"image_id": Path(t["path"]).stem, "source_video": hydro_video(Path(t["path"]).stem), "sha256": t["sha256"]} for t in tep])
    t0, recs = time.time(), []
    with open(out_dir / "so_do.jsonl", "w", encoding="utf-8") as fo:
        for i, t in enumerate(tep):
            stem = Path(t["path"]).stem
            r = derive(stem, raw_dir / t["path"], out_dir, tid, catalog=catalog, expected_source_sha256=t["sha256"])
            fo.write(json.dumps({"image_id": stem, "status": r["status"], "ly_do": r["exclusion_reason"], **r.pop("counts")}, ensure_ascii=False) + "\n")
            recs.append(r)
            if i % 200 == 0:
                print(f"{i}/{len(tep)} {time.time() - t0:.0f}s", flush=True)
    write_manifest(out_dir / "manifest.json", recs, goc)
    info = {"transformation_id": tid, "raw": str(raw_dir), "raw_manifest_sha256": leak_guard.sha256_file(raw_dir / "manifest_sha256.json"),
            "anh": len(recs), "status": dict(Counter(r["status"] for r in recs)), "giay": round(time.time() - t0, 1),
            "code_sha256": leak_guard.sha256_file(__file__), "catalog_sha256": leak_guard.sha256_file(CATALOG),
            "git_sha": subprocess.run(["git", "-C", str(ROOT), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip(),
            "python": sys.version.split()[0], "timestamp": datetime.now(timezone.utc).isoformat(timespec="seconds")}
    (out_dir / "RUN_INFO.json").write_text(json.dumps(info, ensure_ascii=False, indent=1), encoding="utf-8")
    return info


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser(description="Chuan hoa anh mot nguon (FID-003 v1.2)")
    ap.add_argument("--raw", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--tid", required=True)
    ap.add_argument("--limit", type=int)
    A = ap.parse_args()
    print(json.dumps(run_source(A.raw, A.out, A.tid, limit=A.limit), ensure_ascii=False))


__all__ = ["BG", "M_CORE", "M_EXT", "U", "CATALOG", "RECORD_FIELDS", "STATUSES", "NormalizeError", "load_catalog", "entry", "regions", "paint", "encode_png",
           "write_png", "derive", "validate_record", "write_manifest", "require_pass_records", "rebuild", "box_keep", "exclusion_report", "canon_sha"]
