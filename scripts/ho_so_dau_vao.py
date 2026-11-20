#!/usr/bin/env python3
"""N10 — hồ sơ đầu vào + cờ (RPT-056 §F.3 / §I nguồn sai lệch 2 · GĐ 2 · ALN-369 · QĐ 394).
In TRƯỚC mọi phép tính: tập nào · sha khớp registry không · phân bố theo nhóm · nguồn GT · cờ lệch / tự chứng / tham khảo.

    python scripts/ho_so_dau_vao.py --tap cohort_x140f --nhom thu_muc,loai_cap --gt may [--tham-chieu lo_ge20 lo_ge14]

Cờ (máy gắn, không chặn — Claude phải ghi cờ vào giới hạn của kết luận):
  LỆCH PHÂN BỐ   một giá trị nhãn (vd anomaly) dồn ≥ 90 % vào một nhóm (vd cáp A) → kết luận cho nhóm khác thiếu cơ sở
  TỰ CHỨNG       GT do chính máy sinh (gt = may) → không dùng đo độ đúng của máy
  KHÔNG ĐỘC LẬP  GT người nhưng không phải Gold / vẽ mù (gt = nguoi) → G4 (đúng kỹ thuật) chưa đạt
  CHỈ THAM KHẢO  registry ghi tập chỉ đánh giá / chỉ thử quy trình / ống kim loại / không đại diện
  SHA LỆCH       danh sách ảnh khác sha đăng ký → DỪNG
Giới hạn: đại diện cho KHÁCH (video mới, chuyên gia) máy không biết — cần Andy / T45.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
REG = ROOT / "configs/data_sources.yaml"
THAM_KHAO = re.compile(r"ống kim loại|chỉ thử quy trình|chỉ tham khảo|không đại diện|chỉ đánh giá|CHỈ ĐÁNH GIÁ|chỉ hiệu chỉnh", re.I)
GT_NGUON = {"may": "máy sinh", "nguoi": "người xác nhận (không phải Gold)", "ve_mu": "người vẽ mù", "gold": "Gold"}


def doc_reg(p: Path = REG) -> dict:
    import yaml
    r = yaml.safe_load(p.read_text(encoding="utf-8"))
    return {s["id"]: s for nhom in ("datasets", "bo_nhan") for s in (r.get(nhom) or []) if isinstance(s, dict) and s.get("id")}


def co_lech(rows: list[dict], nhan: str, nhom: str, nguong: float = 0.9, n_min: int = 20) -> list[str]:
    """Giá trị nhãn dồn ≥ nguong vào một nhóm trong khi dữ liệu có nhóm khác → cờ."""
    ra, gt = [], defaultdict(Counter)
    for r in rows:
        gt[r.get(nhan)][r.get(nhom)] += 1
    nhom_co = {r.get(nhom) for r in rows}
    if len(nhom_co) < 2:
        return ra
    for v, c in gt.items():
        n = sum(c.values())
        g, k = c.most_common(1)[0]
        if n >= n_min and k / n >= nguong:
            khac = ", ".join(f"{x} {c.get(x, 0)}" for x in sorted(nhom_co - {g}, key=str))
            ra.append(f"LỆCH PHÂN BỐ: {nhan}={v} {k} / {n} ở {nhom}={g} (còn lại: {khac}) — kết luận về {v} cho "
                      f"{nhom} khác thiếu cơ sở")
    return ra


def co_gt(gt: str | None) -> list[str]:
    if gt == "may":
        return ["TỰ CHỨNG: GT do chính máy sinh — không dùng để đo độ đúng của máy (G4 chưa đạt)"]
    if gt == "nguoi":
        return ["KHÔNG ĐỘC LẬP: GT là nhãn người xác nhận, không phải Gold / vẽ mù — G4 (đúng kỹ thuật) chưa đạt"]
    return []


def co_tham_khao(ids: list[str], reg: dict) -> list[str]:
    ra = []
    for i in ids:
        s = reg.get(i)
        if s is None:
            ra.append(f"KHÔNG CÓ TRONG REGISTRY: {i} — đọc dữ liệu ngoài registry (CA-052)")
            continue
        t = f"{s.get('ten', '')} {s.get('ghi_chu', '')}"
        m = THAM_KHAO.search(t)
        if m or s.get("vai_tro") in ("danh_gia_mu",):
            ra.append(f"CHỈ THAM KHẢO: {i} ({s.get('ma_tap')}) — registry ghi '{m.group(0) if m else s.get('vai_tro')}'")
    return ra


def kiem_sha(i: str, reg: dict) -> dict:
    s = reg[i]
    p = ROOT / s["danh_sach"]
    that = hashlib.sha256(p.read_bytes()).hexdigest() if p.exists() else None
    return {"tap": i, "tep": s["danh_sach"], "ky_vong": s.get("danh_sach_sha256"), "thuc_te": that,
            "dat": bool(that) and that == s.get("danh_sach_sha256")}


def nap_tap(i: str, reg: dict, cot_tinh: list[str] = ()) -> list[dict]:
    s = reg[i]
    d = json.loads((ROOT / s["danh_sach"]).read_text(encoding="utf-8"))
    rows = d.get(s.get("khoa_ds") or "anh") if isinstance(d, dict) else d
    rows = [dict(r) for r in rows]
    if "loai_cap" in cot_tinh:                      # bề rộng mask dải cáp (cùng luật stage1_trang / khao_sat_xuoc)
        import khao_sat_xuoc as K
        m = re.search(r"lo_([^/\\]+)[/\\]danh_sach", s["danh_sach"])
        lo = m.group(1) if m else "X140F"
        for r in rows:
            # ALN-372: lô Stage 1 đã ghi `cap` → dùng; không có → mask dải cáp CỦA ĐÚNG LÔ (trước: luôn mask X140F → ảnh lô khác = C)
            r["loai_cap"] = r.get("cap") or K.loai_cap(r["ma"], lo)
    return rows


def ho_so(tap: str, nhom: list[str], nhan: str | None = None, gt: str | None = None, tham_chieu: list[str] = (),
          reg: dict | None = None, rows: list[dict] | None = None) -> dict:
    reg = reg or doc_reg()
    sha = kiem_sha(tap, reg)
    rows = rows if rows is not None else nap_tap(tap, reg, nhom)
    nhan = nhan or nhom[0]
    bang = defaultdict(Counter)
    for r in rows:
        bang[str(r.get(nhan))][str(r.get(nhom[-1]))] += 1
    co = ([] if sha["dat"] else [f"SHA LỆCH: {sha['tep']} — DỪNG, không tính"])
    for g in nhom:
        if g != nhan:
            co += co_lech(rows, nhan, g)
    co += co_gt(gt) + co_tham_khao([tap, *tham_chieu], reg)
    return {"tap": tap, "ma_tap": reg[tap].get("ma_tap"), "n": len(rows), "sha": sha, "gt": GT_NGUON.get(gt, gt),
            "phan_bo": {k: dict(v) for k, v in bang.items()}, "co": co}


def in_ho_so(h: dict) -> str:
    out = [f"HỒ SƠ ĐẦU VÀO — {h['tap']} ({h['ma_tap']}) · {h['n']} ảnh · sha {'khớp' if h['sha']['dat'] else 'LỆCH'} · GT: {h['gt']}"]
    for k, v in sorted(h["phan_bo"].items()):
        out.append(f"  {k}: " + " · ".join(f"{g} {n}" for g, n in sorted(v.items(), key=lambda x: str(x[0]))))
    out += [f"  ⚑ {c}" for c in h["co"]] or ["  (không cờ)"]
    return "\n".join(out)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--tap", required=True)
    ap.add_argument("--nhom", default="thu_muc", help="cột nhóm, cách dấu phẩy; cột đầu = nhãn (vd thu_muc,loai_cap)")
    ap.add_argument("--gt", choices=sorted(GT_NGUON), help="nguồn GT dùng để chấm")
    ap.add_argument("--tham-chieu", nargs="*", default=[])
    ap.add_argument("--json")
    a = ap.parse_args(argv)
    sys.stdout.reconfigure(encoding="utf-8")
    h = ho_so(a.tap, a.nhom.split(","), gt=a.gt, tham_chieu=a.tham_chieu)
    print(in_ho_so(h))
    if a.json:
        Path(a.json).write_text(json.dumps(h, ensure_ascii=False, indent=1), encoding="utf-8")
    return 2 if not h["sha"]["dat"] else 0


if __name__ == "__main__":
    sys.exit(main())
