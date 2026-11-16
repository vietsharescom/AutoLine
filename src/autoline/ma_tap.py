"""Bo ma tap du lieu (QD 352 / 353 / 358 / 359 — ALN-FID-002 v0.7 §3).

Ma = `<VAI>-<NGUON>[-<ten>]`: VAI ∈ TR · VA · CA · EF · TG · RP · LG; NGUON = LV · HY · ma khach moi.
- Vai CHINH gan theo VIDEO (gold_registry.yaml `video_ma_tap`, khoa theo `run` cua manifest.parse_name);
  moi anh mang dung 1 `ma_tap` (cua video cha) + co the nhieu `tap_con` (bo nhan da dang ky) + `chan_train`.
- Fold Hydro KHONG la ma tap (QD 353): `fold_id` o split_hydro_lock.json, `fold_role` o manifest tung luot chay.
- Chan train theo vai: TG · EF · VA · CA · RP · LG (LG-LV-v15 cam moi muc dich, QD 92). Ngoai le CA-LV-old: anh da nam
  trong bo nhan TR lich su (`ca_lich_su_bo_nhan`) giu nguyen (QD 359 cau 3), anh moi khong vao train.
- Anh dan xuat (crop / o / chuan hoa) ke thua ma cua anh goc qua lineage (leak_guard dung ma anh goc).
"""
from __future__ import annotations

import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
VAI = ("TR", "VA", "CA", "EF", "TG", "RP", "LG")
VAI_CHAN_TRAIN = frozenset({"VA", "CA", "EF", "TG", "RP", "LG"})
VAI_CHAN_CA_VIDEO = frozenset({"TG", "EF"})        # video vai nay: chan TOAN BO anh (ke ca anh da trong bo nhan khac)
MA_RE = re.compile(r"^(TR|VA|CA|EF|TG|RP|LG)-(LV|HY|[A-Z0-9]+)(-[A-Za-z0-9]+)?$")   # QĐ 352 đã có `TR-LV-L01` (chữ hoa)
FOLD_RE = re.compile(r"-f[1-5]$")


def hop_le(ma: str) -> bool:
    """Ma dung dang + khong chua fold (QD 353)."""
    return bool(ma) and bool(MA_RE.match(ma)) and not FOLD_RE.search(ma)


def vai(ma: str) -> str:
    if not hop_le(ma):
        raise ValueError(f"ma tap khong hop le: {ma!r}")
    return ma.split("-", 1)[0]


def chan_train(ma: str) -> bool:
    return vai(ma) in VAI_CHAN_TRAIN


def run_key(stem: str) -> str | None:
    """Khoa video cua anh: `run` (inspection_NN · old_video_N_YYYYMMDD) hoac 'old_defect_folder'; khong doc duoc -> None."""
    from . import manifest as M
    q = M.parse_name(Path(stem or "").stem)
    if q["source"] == "old_defect_folder":
        return "old_defect_folder"
    return q["run"] or None


def doc_registry(path=None) -> dict:
    p = Path(path) if path else ROOT / "configs/gold_registry.yaml"
    return yaml.safe_load(p.read_text(encoding="utf-8")) or {}


def video_ma_tap(reg: dict | None = None) -> dict:
    reg = reg if reg is not None else doc_registry()
    return dict(reg.get("video_ma_tap") or {})


def ma_tap_anh(stem: str, reg: dict | None = None) -> str | None:
    """Ma tap CHINH cua anh = ma cua video cha; video chua gan -> None (nguoi goi quyet INCONCLUSIVE)."""
    k = run_key(stem)
    return video_ma_tap(reg).get(k) if k else None


def video_chan_toan_bo(reg: dict | None = None) -> set:
    """Ten `source_video` kieu leak_guard (new_inspection_NN) cua video vai TG / EF — chan train toan bo (thay gold_videos cu)."""
    out = set()
    for run, ma in video_ma_tap(reg).items():
        if vai(ma) in VAI_CHAN_CA_VIDEO:
            m = re.match(r"inspection_(\d+)$", run)
            out.add(f"new_inspection_{m.group(1)}" if m else run)
    return out


def anh_bi_chan(stem: str, bo_ids=(), reg: dict | None = None, bo_ma: dict | None = None) -> str | None:
    """-> ly do chan train hoac None. bo_ids = cac bo nhan chua anh; bo_ma = {bo_id: ma_tap} (tap con)."""
    reg = reg if reg is not None else doc_registry()
    ma = ma_tap_anh(stem, reg)
    if ma is None:
        return None
    v = vai(ma)
    if v in VAI_CHAN_CA_VIDEO or v in ("VA", "RP", "LG"):
        return f"video {ma}"
    if v == "CA":
        lich_su = set(reg.get("ca_lich_su_bo_nhan") or [])
        if not (set(bo_ids) & lich_su):
            return f"video {ma}: anh CA moi khong vao train (QD 359)"
    for b in bo_ids:
        m2 = (bo_ma or {}).get(b)
        if m2 and chan_train(m2) and not (reg.get("tap_con_khong_chan") or {}).get(m2):
            return f"tap con {m2}"
    return None


def kiem(reg: dict | None = None, sources: dict | None = None) -> list:
    """Kiem nhat quan bo ma (FID-002 v0.7 §4 tieu chi 1 / 4 / 5). Tra danh sach loi (rong = sach)."""
    reg = reg if reg is not None else doc_registry()
    src = sources if sources is not None else yaml.safe_load((ROOT / "configs/data_sources.yaml").read_text(encoding="utf-8"))
    loi = []
    vm = video_ma_tap(reg)
    for run, ma in vm.items():
        if not hop_le(ma):
            loi.append(f"video {run}: ma khong hop le {ma!r}")
    for g in reg.get("gold_videos") or []:
        if not hop_le(g.get("ma_tap", "")):
            loi.append(f"gold_videos {g.get('video')}: thieu / sai ma_tap")
        if g.get("ma_tap", "").startswith("EF-"):
            loi.append(f"gold_videos {g.get('video')}: vai EF khong nam trong gold_videos (QD 353 / 359)")
    gi = reg.get("gold_images") or {}
    if gi and not hop_le(gi.get("ma_tap", "")):
        loi.append("gold_images: thieu / sai ma_tap")
    for b in src.get("bo_nhan") or []:
        if not hop_le(b.get("ma_tap", "")):
            loi.append(f"bo_nhan {b.get('id')}: thieu / sai ma_tap")
    for d in src.get("datasets") or []:
        m = d.get("ma_tap")
        if m and m != "theo_video" and not hop_le(m):
            loi.append(f"dataset {d.get('id')}: ma khong hop le {m!r}")
    for t in reg.get("tg_khong_dat_to_hop") or []:
        if not hop_le(t) or vai(t) != "TG":
            loi.append(f"tg_khong_dat_to_hop: {t!r} khong phai ma TG")
    return loi
