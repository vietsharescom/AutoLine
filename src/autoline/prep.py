"""Chuan bi anh cho nguon nhap (ALN-FID-005 v1.3 §3.3, dot 3a-2). Khong goi model. Chep tu LVL `lvl/prep.py` (nguon + sha: docs/records/SO_KE_THUA.md).
  - prep = {crop: cable_mask | none, pad_px, tiles, tile_overlap, zoom, max_pixels, resample} -> hash vao khoa lan chay.
  - Mask + status doc tu manifest dan xuat FID-003 (`mask_from_manifest`), khong tu tao. Chi status PASS; thieu status = FAIL; REVIEW / FAIL / sai anh -> PrepError.
  - Mask hong -> chan. allow_degraded chi voi purpose diagnostic_only: dem rieng, khong vao ket luan cong.
  - Chia dai cap theo chieu dai thanh `tiles` o chong `tile_overlap`; moi o phong 1 lan thang toi co cuoi.
  - Cong K5: canh dai, canh ngan anh sau resize so voi thiet ke, lech > 5 % -> PrepError (khong am tham thu anh).
Qwen3-VL: patch 16 x merge 2 -> boi so 32 px; tong px <= max_pixels (smart_resize).
@req SRS-P1-005 SRS-P1-006"""
import hashlib
import io
import json
import math
from pathlib import Path

import numpy as np
from PIL import Image

from . import geometry, leak_guard

FACTOR = 32                    # Qwen3-VL: patch 16 x merge 2
K5_TOL = 0.05
PREP_KEYS = ("crop", "pad_px", "tiles", "tile_overlap", "zoom", "max_pixels", "resample")
PURPOSES = ("official", "diagnostic_only")


class PrepError(ValueError):
    """Chuan bi anh sai / lech thiet ke -> chan."""


def prep_hash(prep: dict) -> str:
    miss = [k for k in PREP_KEYS if k not in prep]
    if miss:
        raise PrepError(f"prep thieu {miss}")
    if prep["crop"] not in ("cable_mask", "none"):
        raise PrepError(f"crop la {prep['crop']!r}")
    return hashlib.sha256(json.dumps({k: prep[k] for k in PREP_KEYS}, sort_keys=True).encode()).hexdigest()


def smart_resize(w, h, max_pixels, factor=FACTOR, min_pixels=FACTOR * FACTOR):
    """Co Qwen thuc nhan (cung cong thuc bo xu ly; kiem lai bang resized_wh luu o moi luot)."""
    hb, wb = max(factor, round(h / factor) * factor), max(factor, round(w / factor) * factor)
    if hb * wb > max_pixels:
        beta = math.sqrt(h * w / max_pixels)
        hb, wb = max(factor, math.floor(h / beta / factor) * factor), max(factor, math.floor(w / beta / factor) * factor)
    elif hb * wb < min_pixels:
        beta = math.sqrt(min_pixels / (h * w))
        hb, wb = math.ceil(h * beta / factor) * factor, math.ceil(w * beta / factor) * factor
    return wb, hb


def mask_from_manifest(manifest, image_id, image_path, mask_path) -> dict:
    """Mask cua mot anh qua manifest dan xuat FID-003 -> {mask_xyxy, mask_flags} dua vao `plan`. Don vi: anh.
    Dieu kien: status PASS · mask_source_image_id = parent_image_id · source_sha256 = byte anh dang xu ly · mask_sha256 = byte tep mask · cung co."""
    try:
        doc = leak_guard.load_manifest(manifest)
    except leak_guard.LeakGuardError as e:
        raise PrepError(f"manifest mask: {e}") from e
    if doc["kind"] != "derived":
        raise PrepError(f"manifest mask phai kind derived, gap {doc['kind']}")
    rec = next((r for r in doc["records"] if r.get("image_id") == image_id), None)
    if rec is None:
        raise PrepError(f"manifest khong co ban ghi {image_id}")
    st = rec.get("status")
    if st is None:
        raise PrepError(f"{image_id}: thieu status = FAIL (FID-003 §3.4)")
    if st != "PASS":
        raise PrepError(f"{image_id}: mask status {st}, khong dung anh goc thay")
    if rec.get("mask_source_image_id") != rec.get("parent_image_id"):
        raise PrepError(f"{image_id}: mask_source_image_id khac parent_image_id")
    try:
        img_b, mask_b = Path(image_path).read_bytes(), Path(mask_path).read_bytes()
    except OSError as e:
        raise PrepError(f"{image_id}: khong doc duoc anh / mask = FAIL") from e
    if leak_guard.sha256_bytes(img_b) != rec.get("source_sha256"):
        raise PrepError(f"{image_id}: source_sha256 khac anh dang xu ly")
    if leak_guard.sha256_bytes(mask_b) != rec.get("mask_sha256"):
        raise PrepError(f"{image_id}: mask_sha256 lech tep mask")
    with Image.open(io.BytesIO(img_b)) as im:
        wh = im.size
    with Image.open(io.BytesIO(mask_b)) as im:
        if im.size != wh:
            raise PrepError(f"{image_id}: mask lech co anh {im.size} != {wh}")
        m = np.asarray(im.convert("L")) > 0
    box = geometry.mask_aabb(m.astype(np.uint8))
    if box is None:
        return {"mask_xyxy": None, "mask_flags": "mask_rong"}
    x, y, w, h = box
    return {"mask_xyxy": (x, y, x + w, y + h), "mask_flags": ""}


def strip_from_mask_bbox(mask_xyxy, W, H, pad_px, flags=""):
    """Dai cap doc = bbox mask cap (x0, y0, x1, y1) noi pad_px theo be ngang, giu du chieu cao. flags != '' -> None (hong)."""
    if flags or not mask_xyxy:
        return None
    x0, y0, x1, y1 = mask_xyxy
    if x1 - x0 < 2 or y1 - y0 < 2:
        return None
    return (max(0, int(x0 - pad_px)), 0, min(W, int(math.ceil(x1 + pad_px))), H)


def plan_tiles(strip, tiles, overlap):
    """Chia dai cap (x0, y0, x1, y1) theo chieu dai (truc dai hon) thanh `tiles` o chong `overlap` (0..0.5)."""
    if tiles < 1 or not 0 <= overlap < 0.5:
        raise PrepError("tiles >= 1, 0 <= tile_overlap < 0.5")
    x0, y0, x1, y1 = strip
    vertical = (y1 - y0) >= (x1 - x0)
    L = (y1 - y0) if vertical else (x1 - x0)
    step = L / (tiles - (tiles - 1) * overlap)
    out = []
    for k in range(tiles):
        a = int(round(k * step * (1 - overlap)))
        b = int(round(min(L, a + step))) if k < tiles - 1 else L
        out.append((x0, y0 + a, x1, y0 + b) if vertical else (x0 + a, y0, x0 + b, y1))
    return out


def design_size(tile, zoom, max_pixels=None):
    """Co sau phong (mot lan noi suy, lam tron boi FACTOR de bo xu ly khong thu them). max_pixels: neu o x zoom vuot gioi han
    thi HA zoom cua o nay (ghi lai) — khong de bo xu ly thu ngam."""
    w, h = tile[2] - tile[0], tile[3] - tile[1]
    z = zoom
    for _ in range(50):
        d = (max(FACTOR, round(w * z / FACTOR) * FACTOR), max(FACTOR, round(h * z / FACTOR) * FACTOR))
        if not max_pixels or d[0] * d[1] <= max_pixels:
            return d
        z *= 0.98
    raise PrepError(f"o {w}x{h} khong vua max_pixels {max_pixels}")


def check_k5(design_wh, resized_wh, tol=K5_TOL) -> dict:
    """Cong K5: canh dai, canh ngan anh sau resize so voi thiet ke. Canh dai xac dinh theo truc cua THIET KE (dao rong / cao thi do). Lech > tol -> PrepError."""
    axis = 0 if design_wh[0] >= design_wh[1] else 1
    ld, sd = design_wh[axis], design_wh[1 - axis]
    lr, sr = resized_wh[axis], resized_wh[1 - axis]
    dl, ds = abs(lr - ld) / ld, abs(sr - sd) / sd
    if max(dl, ds) > tol:
        raise PrepError(f"K5: canh dai {lr} / thiet ke {ld} lech {dl:.1%}, canh ngan {sr} / {sd} lech {ds:.1%} > {tol:.0%} (max_pixels / zoom?)")
    return {"long_design": ld, "long_resized": lr, "short_design": sd, "short_resized": sr, "dev_long": round(dl, 4), "dev_short": round(ds, 4), "dev": round(max(dl, ds), 4)}


def plan(image_wh, prep: dict, *, mask_xyxy=None, mask_flags="", allow_degraded=False, purpose="official"):
    """Ke hoach chuan bi 1 anh -> {degraded, purpose, gate_eligible, tiles: [...], prep_hash}. Don vi: anh.
    K5 kiem truoc bang smart_resize (khong can model); kiem lai khi chay bang resized_wh that (check_k5)."""
    if purpose not in PURPOSES:
        raise PrepError(f"purpose la {purpose!r}")
    if allow_degraded and purpose != "diagnostic_only":
        raise PrepError("allow_degraded chi voi purpose diagnostic_only")
    W, H = image_wh
    ph = prep_hash(prep)
    degraded = False
    if prep["crop"] == "cable_mask":
        strip = strip_from_mask_bbox(mask_xyxy, W, H, prep["pad_px"], mask_flags)
        if strip is None:
            if not allow_degraded:
                raise PrepError(f"mask cap hong / thieu (co {mask_flags or 'khong co mask'}) — chan anh nay")
            strip, degraded = (0, 0, W, H), True
    else:
        strip = (0, 0, W, H)
    tiles = plan_tiles(strip, prep["tiles"], prep["tile_overlap"]) if not degraded else [strip]
    zoom = prep["zoom"] if not degraded else 1.0
    out = []
    for t in tiles:
        d = design_size(t, zoom, prep["max_pixels"]) if not degraded else (t[2] - t[0], t[3] - t[1])
        exp = smart_resize(*d, prep["max_pixels"])
        k5 = check_k5(d, exp) if not degraded else None
        sx = exp[0] / (t[2] - t[0])
        out.append({"tile": list(t), "design_wh": list(d), "expected_wh": list(exp), "zoom_design": zoom, "k5": k5,
                    "zoom_used": round(d[0] / (t[2] - t[0]), 3), "scale": round(sx, 4), "px_per_token": round(FACTOR / sx, 1)})
    return {"image_wh": [W, H], "strip": list(strip), "degraded": degraded, "purpose": purpose, "gate_eligible": purpose == "official" and not degraded,
            "prep_hash": ph, "tiles": out}


def count_plans(plans) -> dict:
    """Dem rieng anh chinh thuc va anh suy giam. Don vi: anh."""
    return {"official": sum(p["purpose"] == "official" for p in plans), "degraded_diagnostic": sum(p["degraded"] for p in plans)}


def tile_to_image(box_rel1000, tile):
    """Box [x1, y1, x2, y2] thang 0-1000 tren o -> xywh anh goc."""
    x0, y0, x1, y1 = tile
    tw, th = x1 - x0, y1 - y0
    a, b, c, d = box_rel1000
    return [x0 + a * tw / 1000, y0 + b * th / 1000, (c - a) * tw / 1000, (d - b) * th / 1000]


def image_to_tile(box_xywh, tile):
    """Box xywh anh goc -> xyxy toa do o."""
    x, y, w, h = box_xywh
    return [x - tile[0], y - tile[1], x + w - tile[0], y + h - tile[1]]


__all__ = ["FACTOR", "K5_TOL", "PREP_KEYS", "PURPOSES", "PrepError", "prep_hash", "smart_resize", "mask_from_manifest", "strip_from_mask_bbox", "plan_tiles",
           "design_size", "check_k5", "plan", "count_plans", "tile_to_image", "image_to_tile"]
