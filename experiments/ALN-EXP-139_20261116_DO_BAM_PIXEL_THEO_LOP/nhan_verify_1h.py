"""ALN-EXP-139 v0.3 Bước 1H — đọc kết quả Andy verify (`verify_1h_ket_qua.json`, trang `trang_verify_1h.py`) → `rp_hy_v1.json`.

Luật (README §3 Bước 1H, QĐ 356): Đạt → LEGACY_VERIFIED (mask chuyên gia giữ nguyên) · Sửa → HUMAN_CORRECTED (mask Andy, dán
về khung gốc 1920 × 1080) · Sai chỗ / Không đủ bằng chứng → legacy_reference (không làm mốc). Thiếu quyết / "Sửa" mà không vẽ
→ báo, KHÔNG tự đoán (thoát mã 2). Vết chưa chấm → bỏ ra, ghi `chua_cham` (Andy Tin #1981: kiểm code ~30 vết). Kiểm mau_sha256 khớp mẫu đang dùng.
    python experiments/ALN-EXP-139_20261116_DO_BAM_PIXEL_THEO_LOP/nhan_verify_1h.py [đường_dẫn_kết_quả]
"""
import hashlib
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(HERE))
from autoline.geometry import decode_rle, encode_rle  # noqa: E402
from trang_verify_1h import giai_rle_hang  # noqa: E402

MAU = ROOT / "runs/ALN-EXP-139/mau_hydro_v1.json"
KQ = ROOT / "runs/ALN-EXP-139/verify_1h/verify_1h_ket_qua.json"
OUT = ROOT / "runs/ALN-EXP-139/rp_hy_v1.json"
PHUONG_PHAP = {"DAT": "LEGACY_VERIFIED", "SUA": "HUMAN_CORRECTED"}


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def dan_mask(loat, cat, size):
    """Mask vùng cắt (độ dài loạt theo hàng) → mask khung gốc."""
    x0, y0, x1, y1 = cat
    full = np.zeros(size, np.uint8)
    full[y0:y1, x0:x1] = giai_rle_hang(loat, y1 - y0, x1 - x0)
    return full


def tao_reference(m, r):
    """Một vết mẫu + một dòng kết quả Andy → bản ghi Reference (hoặc lỗi chuỗi)."""
    if not r or not r.get("quyet"):
        return None, "chưa quyết"
    q = r["quyet"]
    rec = {"ma": m["ma"], "lop": m["lop"], "vet": m["vet"], "cap": m["cap"], "video": m["video"], "khung": m["khung"],
           "box_xywh": m["box_xywh"], "soi_px": m["soi_px"], "quyet_andy": q, "ambiguous_boundary": bool(r.get("ambiguous_boundary")),
           "ghi_chu": r.get("ghi_chu", ""), "active_seconds": int(r.get("active_seconds", 0)), "so_net_co": int(r.get("so_net_co", 0))}
    goc = decode_rle(m["mask_chuyen_gia_rle"])
    if q == "DAT":
        mk = goc
    elif q == "SUA":
        if not r.get("mask_sua"):
            return None, "chọn Sửa nhưng không vẽ"
        mk = dan_mask(r["mask_sua"], r["cat"], goc.shape)
        x0, y0, x1, y1 = r["cat"]
        ngoai = goc.copy()
        ngoai[y0:y1, x0:x1] = 0
        mk = np.maximum(mk, ngoai)            # phần mask chuyên gia ngoài vùng cắt (Andy không thấy) giữ nguyên, báo số px
        rec["px_ngoai_cat_giu_nguyen"] = int(ngoai.sum())
        if not mk.any():
            return None, "Sửa thành mask rỗng — chọn Không đủ bằng chứng thay vì xoá hết"
    else:
        mk = goc
    rec["reference_method"] = PHUONG_PHAP.get(q)
    rec["trang_thai_reference"] = "verified" if q in PHUONG_PHAP else "legacy_reference"
    rec["mask_rle"] = encode_rle(mk)
    rec["px_mask"] = int(mk.sum())
    rec["px_mask_chuyen_gia"] = int(goc.sum())
    rec["iou_voi_mask_chuyen_gia"] = float((mk & goc).sum() / max(1, (mk | goc).sum()))
    return rec, None


def main():
    kq_p = Path(sys.argv[1]) if len(sys.argv) > 1 else KQ
    mau = json.loads(MAU.read_text(encoding="utf-8"))
    kq = json.loads(kq_p.read_text(encoding="utf-8"))
    if kq.get("mau_sha256") != sha(MAU):
        raise SystemExit("[1H] mau_sha256 trong kết quả khác mẫu hiện tại — trang sinh từ mẫu khác")
    refs, loi, chua = [], {}, []
    for m in mau["mau"]:
        rec, e = tao_reference(m, kq["vet"].get(m["ma"]))
        if e == "chưa quyết":                 # Andy Tin #1981: kiểm code, chấm một phần (~30) là đủ → vết chưa chấm bỏ ra
            chua.append(m["ma"])
        elif e:
            loi[m["ma"]] = e
        else:
            refs.append(rec)
    dem = defaultdict(Counter)
    for r in refs:
        dem[r["lop"]][r["quyet_andy"]] += 1
    doc = {"exp": "ALN-EXP-139 v0.3", "buoc": "1H", "ma_tap": "RP-HY-v1 (chỉ bản ghi verified) · còn lại legacy_reference",
           "mau_sha256": sha(MAU), "ket_qua_andy_sha256": sha(kq_p), "ket_qua_andy_luc": kq.get("luc"),
           "spec_phien_ban": kq.get("spec_phien_ban"), "spec_sha256": kq.get("spec_sha256"),
           "pham_vi": f"kiểm code (Andy Tin #1981) — Andy chấm {len(refs)} / {len(mau['mau'])} vết; vết chưa chấm không vào Reference",
           "chua_cham": chua, "dem": {l: dict(c) for l, c in sorted(dem.items())}, "loi": loi,
           "tong_active_seconds": sum(r["active_seconds"] for r in refs), "reference": refs}
    if not refs:
        raise SystemExit("[1H] chưa có vết nào được chấm")
    if loi:
        print(f"[1H] {len(loi)} vết chưa dùng được — KHÔNG ghi rp_hy_v1.json:")
        for k, v in loi.items():
            print(f"  {k}: {v}")
        sys.exit(2)
    OUT.write_text(json.dumps(doc, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"ghi {OUT} · sha {sha(OUT)} · {len(refs)} vết chấm · {len(chua)} chưa chấm · {doc['tong_active_seconds']} s thao tác")
    for l, c in doc["dem"].items():
        print(f"  {l:15s} {c}")


if __name__ == "__main__":
    main()
