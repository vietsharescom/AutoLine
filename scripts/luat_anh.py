#!/usr/bin/env python3
"""Luật CẤP ẢNH (Andy phiên 68, Tin #2656–#2660): đạt / không đạt / người xem cho 1 ảnh từ box + pixel.

    python scripts/luat_anh.py            # 12 ảnh Y143 (CVAT task 62): box Andy đã sửa ↔ box máy gốc → runs/STAGE1/khao_sat_xuoc/luat_anh_v0.json

Luật (configs/luat_anh_xuoc_v0.yaml):
  1. xước + mài mòn GOM LẠI (tổng chiều dài phủ các chuỗi; chuỗi nối theo vết: lệch ngang ≤ 1 sợi, khe ≤ 3 sợi) ≥ 7,8 sợi → KHÔNG ĐẠT
  2. tổng diện tích deposit ≥ 3 sợi² → KHÔNG ĐẠT
  2b. mài mòn lốm đốm ≥ 4 đốm → KHÔNG ĐẠT (Tin #2662)
  3. cờ keo (chan_doan_keo) · sợi biến màu / rỗ bề mặt cáp C (be_mat_cap_v0) → NGƯỜI XEM (QĐ 396)
  còn lại → ĐẠT
Gộp box để vẽ nhãn: khe ≤ 0,5 sợi (Andy (b)); gộp theo pixel liền tắt từ v0.3.
Chỉ xử lý cáp dọc ảnh (Y143); cáp ngang chưa làm.
"""
import json
import sys
from pathlib import Path

import cv2
import numpy as np
import yaml

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
CFG = ROOT / "configs" / "luat_anh_xuoc_v0.yaml"
LO = ROOT / "runs" / "STAGE1" / "lo_Y143"
KS = ROOT / "runs" / "STAGE1" / "khao_sat_xuoc"
RAW = ROOT / "data" / "raw" / "linevue"


def nap():
    return yaml.safe_load(CFG.read_text(encoding="utf-8"))


def chuoi(box: list, soi: float, c: dict) -> list[list]:
    """Nối box (xyxy) thành chuỗi dọc ảnh: mỗi box gắn vào chuỗi có box CUỐI lệch tâm ≤ lech_ngang và khe dọc ≤ khe_max."""
    out = []
    for b in sorted(box, key=lambda b: b[1]):
        cx = (b[0] + b[2]) / 2
        tot = None
        for ch in out:
            q = ch[-1]
            lech = abs((q[0] + q[2]) / 2 - cx)
            khe = b[1] - q[3]
            if lech <= c["lech_ngang_max_soi"] * soi and khe <= c["khe_max_soi"] * soi:
                if tot is None or lech < tot[0]:
                    tot = (lech, ch)
        if tot:
            tot[1].append(b)
        else:
            out.append([b])
    return out


def dai_soi(ch: list, soi: float) -> float:
    return (max(q[3] for q in ch) - min(q[1] for q in ch)) / soi


def phu_soi(ch: list, soi: float) -> float:
    """chiều dài PHỦ (hợp các đoạn theo y, không tính khe) của một chuỗi, theo sợi"""
    tong, cur = 0.0, None
    for y0, y1 in sorted((q[1], q[3]) for q in ch):
        if cur and y0 <= cur[1]:
            cur[1] = max(cur[1], y1)
        else:
            if cur:
                tong += cur[1] - cur[0]
            cur = [y0, y1]
    return (tong + (cur[1] - cur[0] if cur else 0)) / soi


def co_be_mat(path, cap: str) -> list[str]:
    """Cờ bề mặt cáp cũ (QĐ 396 · configs/be_mat_cap_v0.yaml): sợi biến màu / rỗ — chỉ cáp C (phạm vi đã đo)."""
    if cap != "C":
        return []
    import khao_sat_mau_soi as K
    bm = yaml.safe_load((ROOT / "configs" / "be_mat_cap_v0.yaml").read_text(encoding="utf-8"))
    d = K.do(Path(path).resolve(), json.loads(K.SOI_BANG.read_text(encoding="utf-8"))["video"])
    co = []
    if (d.get("nau_hang") or 0) >= bm["soi_bien_mau"]["nau_hang_min"]:
        co.append(f"sợi biến màu (nâu {d['nau_hang']:.2f} hàng)")
    if (d.get("ro") or 0) >= bm["ro_be_mat"]["ro_min"]:
        co.append(f"rỗ bề mặt ({d['ro']:.1f} / sợi²)")
    return co


def ket_luan(box: list[dict], soi: float, cfg: dict, nghi_keo: bool = False, co_xem: list | None = None) -> dict:
    """box: [{lop, xyxy}] → {ket_luan, ly_do, chuoi_dai_soi, deposit_soi2}"""
    c = cfg["chuoi"]
    ch = chuoi([b["xyxy"] for b in box if b["lop"] in c["lop"]], soi, c)
    dai_max = max((dai_soi(x, soi) for x in ch), default=0.0)
    tong = sum(phu_soi(x, soi) for x in ch)
    dai = tong if c.get("tinh", "tong") == "tong" else dai_max
    dep = sum((b["xyxy"][2] - b["xyxy"][0]) * (b["xyxy"][3] - b["xyxy"][1]) for b in box if b["lop"] == "DEPOSIT") / soi ** 2
    ly = []
    if dai >= c["khong_dat_khi_dai_min_soi"]:
        ly.append(f"xước / mài mòn gom lại {dai:.1f} sợi ≥ {c['khong_dat_khi_dai_min_soi']}")
    so_mm = sum(b["lop"] == "ABRASION" for b in box)
    mm = cfg.get("mai_mon", {}).get("khong_dat_khi_so_dom_min")
    if mm and so_mm >= mm:
        ly.append(f"mài mòn lốm đốm {so_mm} đốm ≥ {mm}")
    if dep >= cfg["deposit"]["khong_dat_khi_tong_soi2_min"]:
        ly.append(f"deposit {dep:.1f} sợi² ≥ {cfg['deposit']['khong_dat_khi_tong_soi2_min']}")
    co_xem = list(co_xem or [])
    kl = "khong_dat" if ly else ("nguoi_xem" if (nghi_keo or co_xem) else "dat")
    if nghi_keo:
        ly.append("nghi keo (chan_doan_keo) → người xem")
    ly += [f"{c} → người xem" for c in co_xem]
    return {"ket_luan": kl, "ly_do": ly, "chuoi_dai_soi": round(dai, 2), "chuoi_max_soi": round(dai_max, 2), "tong_phu_soi": round(tong, 2), "so_chuoi": len(ch), "deposit_soi2": round(dep, 2), "so_dom_mai_mon": so_mm}


def _canh_doc(gx: np.ndarray, x0, x1, y0, y1) -> float:
    c = gx[int(y0):int(y1), int(max(0, x0)):int(x1)].mean(0)
    return float(np.sort(c)[-3:].mean()) if c.size else 0.0


def gop_box(box: list, gray: np.ndarray, soi: float, cfg: dict) -> list:
    """Gộp box xước liên tiếp trong cùng chuỗi khi khe ≤ 0,5 sợi hoặc vết còn liền trên pixel."""
    g = cfg["gop_box"]
    gx = np.abs(cv2.Sobel(gray, cv2.CV_32F, 1, 0, ksize=3))
    xs = [(b[0] + b[2]) / 2 for b in box] or [gray.shape[1] / 2]
    tam = float(np.median(xs))
    nen = _canh_doc(gx, tam - 3 * soi, tam - 1.5 * soi, 0, gray.shape[0])  # dải cáp cạnh vết, không chứa vết
    nen = max(nen, 1e-6)
    out = []
    for ch in chuoi(box, soi, cfg["chuoi"]):
        cur = list(ch[0])
        for b in ch[1:]:
            khe = b[1] - cur[3]
            lien = g.get("lien_pixel_ti_nen") is not None and khe > 0 and _canh_doc(gx, min(cur[0], b[0]), max(cur[2], b[2]), cur[3], b[1]) >= (g["lien_pixel_ti_nen"] or 0) * nen
            if khe <= g["khe_gop_max_soi"] * soi or lien:
                cur = [min(cur[0], b[0]), min(cur[1], b[1]), max(cur[2], b[2]), max(cur[3], b[3])]
            else:
                out.append(cur)
                cur = list(b)
        out.append(cur)
    return out


def main():
    cfg = nap()
    from chan_doan_keo import chan_doan
    soi_cap = cfg["soi_px_theo_cap"]
    ds = {a["ma"]: a for a in json.loads((LO / "danh_sach.json").read_text(encoding="utf-8"))["anh"]}
    may = json.loads((LO / "may.json").read_text(encoding="utf-8"))["box"]
    andy = json.loads((KS / "cvat_xuoc_v0.json").read_text(encoding="utf-8"))["anh"]
    kq = {}
    for m, v in andy.items():
        a = ds[m]
        soi = soi_cap[a["cap"]]
        keo = bool(chan_doan(RAW / a["path"]).get("nghi_keo"))
        cx = co_be_mat(RAW / a["path"], a["cap"])
        bA = [{"lop": x["lop"], "xyxy": x["xyxy"]} for x in v["box"]]
        bM = [{"lop": b["lop_may"], "xyxy": b["box_xyxy"]} for b in may if b["anh"] == m]
        gray = cv2.cvtColor(cv2.imread(str(RAW / a["path"])), cv2.COLOR_BGR2GRAY).astype(np.float32)
        xA = [b["xyxy"] for b in bA if b["lop"] == "LONG_SCRATCH"]
        xM = [b["xyxy"] for b in bM if b["lop"] == "LONG_SCRATCH"]
        kq[m] = {"cap": a["cap"], "andy": v["ket_luan"], "nghi_keo": keo,
                 "co_xem": cx, "luat_tren_box_andy": ket_luan(bA, soi, cfg, keo, cx), "luat_tren_box_may": ket_luan(bM, soi, cfg, keo, cx),
                 "box_xuoc": {"andy": len(xA), "andy_sau_gop": len(gop_box(xA, gray, soi, cfg)),
                              "may": len(xM), "may_sau_gop": len(gop_box(xM, gray, soi, cfg))}}
    (KS / "luat_anh_v0.json").write_text(json.dumps({"cau_hinh": str(CFG.relative_to(ROOT)), "phien_ban": cfg["phien_ban"], "anh": kq},
                                                    ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"luat_anh v{cfg['phien_ban']} — {len(kq)} ảnh")
    print("ảnh     cáp Andy       | box Andy: luật (chuỗi sợi · dep sợi²)      | box máy: luật (chuỗi · dep)               | xước Andy→gộp · máy→gộp")
    for side in ("luat_tren_box_andy", "luat_tren_box_may"):
        kq_ = [r for r in kq.values() if r["andy"] in ("dat", "khong_dat")]
        khop = sum(r[side]["ket_luan"] == r["andy"] for r in kq_)
        xem = sum(r[side]["ket_luan"] == "nguoi_xem" for r in kq_)
        print(f"  {side}: khớp Andy {khop} / {len(kq_)} · người xem {xem}")
    for m, r in kq.items():
        A, M, b = r["luat_tren_box_andy"], r["luat_tren_box_may"], r["box_xuoc"]
        print(f"{m} {r['cap']}  {r['andy']:10s} | {A['ket_luan']:9s} {A['chuoi_dai_soi']:5.1f} · {A['deposit_soi2']:4.1f} | "
              f"{M['ket_luan']:9s} {M['chuoi_dai_soi']:5.1f} · {M['deposit_soi2']:4.1f} | {b['andy']}→{b['andy_sau_gop']} · {b['may']}→{b['may_sau_gop']}"
              + ("  [keo]" if r["nghi_keo"] else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
