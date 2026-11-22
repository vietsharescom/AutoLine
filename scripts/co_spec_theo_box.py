#!/usr/bin/env python3
"""Cờ spec ĐO THEO BOX (so vành nền của chính box) thay cho "box chạm ô cờ" — sửa cờ bật dọc dải phản quang (RPT-053 §8 7c, Andy Tin #2827 "ok").
CHỈ LINEVUE · 0 USD · QĐ 406: cờ chỉ gợi ý / thứ tự xem, không lọc, không gán lớp.

Cũ (hinh_gpt_rf_spec_10_mau --ho-tro): box chạm ô 1,5 × 4 sợi vượt ngưỡng → cờ. Dải phản quang làm cả cột ô vượt ngưỡng → mọi box ở đó có cờ.
Mới: cùng bản đồ pixel như `cvat_spec_xuoc.vung` (vạch sáng mảnh · pixel sáng · chấm tối) nhưng đo TRONG box và TRONG VÀNH quanh box
(box nới 1,5 sợi trừ box, ∩ dải cáp). Cờ khi: giá trị box ≥ ngưỡng defect_spec **và** ≥ HE_SO × giá trị vành (box nổi hơn xung quanh).
A2: ô A2 chạm box **và** pixel sáng trong box ≥ HE_SO × vành. HE_SO = 1,5 (thử, chưa hiệu chỉnh).

    python scripts/co_spec_theo_box.py → runs/STAGE1/gpt_rf_spec/co_theo_box.json
"""
import json
import sys
from pathlib import Path

import cv2
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import goi_ten_box_gpt_rf as GT  # noqa: E402
import khao_sat_vung_day_dac as KS  # noqa: E402
from goi_ten_box_gpt_rf import HG, RAW, OUT  # noqa: E402
from ap_spec_xuoc import nguong  # noqa: E402
from cvat_spec_xuoc import SOI_CAP, vung  # noqa: E402
from hinh_mai_mon_10_mau import mep_bong, spec_a  # noqa: E402

HE_SO = float(next((a.split("=")[1] for a in sys.argv if a.startswith("--he-so=")), 1.5))


def ban_do(p, mk, soi):
    """Như cvat_spec_xuoc.vung: me (dải cáp co 15 % sợi) · sang (vạch sáng) · vs (vạch sáng mảnh) · ct (chấm tối)."""
    KS.SOI = soi
    lab = cv2.cvtColor(cv2.imread(str(p)).astype(np.float32) / 255, cv2.COLOR_BGR2Lab)
    L = cv2.GaussianBlur(lab[:, :, 0], (0, 0), 0.8)
    me = cv2.erode(mk.astype(np.uint8), np.ones((int(0.15 * soi) * 2 + 1,) * 2, np.uint8)).astype(bool)
    sang = ((L - cv2.morphologyEx(L, cv2.MORPH_OPEN, KS.K)) >= 8) & me
    vs = KS._thanh(sang, True)
    L8 = np.clip(L * 2.55, 0, 255).astype(np.uint8)
    nen = cv2.medianBlur(L8, 15).astype(np.float32) / 2.55
    ct = KS._thanh(((nen - L) >= 12) & me, False)
    return me, sang, vs, ct


def do_vung(me, sang, vs, ct, vung_mask, soi):
    a = int((vung_mask & me).sum())
    if a < 50:
        return None
    s2 = a / soi ** 2
    return {"DĐ": float((vs & vung_mask).sum()) / s2, "NL": float((ct & vung_mask).sum()) / s2, "XN": float((sang & vung_mask).sum()) / a * 100}


def main() -> int:
    n, qa = nguong(), spec_a()["vet_mep_soi_bong"]
    ng = {"DĐ": n["o_vs"], "NL": n["ct"], "XN": n["o_pxs"]}
    anh = GT.box_thu()
    rows = []
    for x in anh:
        p = RAW / x["a"]["path"]
        mk = x["mk"]
        xs = np.where(mk.any(0))[0]
        w_ = xs[-1] - xs[0] if len(xs) else 300
        cap = "C" if w_ < 170 else ("A" if w_ < 380 else "B")
        soi = SOI_CAP[cap]
        me, sang, vs, ct = ban_do(p, mk, soi)
        H, W = mk.shape
        a2 = [[xx, yy, xx + ww, yy + hh] for xx, yy, ww, hh in mep_bong(p, qa)]
        _r, sp = vung({"path": x["a"]["path"], "cap": cap}, n, mk)        # cờ CŨ để so
        cu = {"A2": a2, "DĐ": [c for c, _ in sp["SPEC_DAY_DAC"]], "NL": [c for c, _ in sp["SPEC_NOI_LOM"]], "XN": [c for c, _ in sp["SPEC_XUOC_NANG"]]}
        for b in x["c3"]:
            bx, by, bw, bh = b["box"]
            hop = np.zeros((H, W), bool)
            hop[int(max(0, by)):int(min(H, by + bh)), int(max(0, bx)):int(min(W, bx + bw))] = True
            q = 1.5 * soi
            ngoai = np.zeros((H, W), bool)
            ngoai[int(max(0, by - q)):int(min(H, by + bh + q)), int(max(0, bx - q)):int(min(W, bx + bw + q))] = True
            vanh = ngoai & ~hop
            vb, vv = do_vung(me, sang, vs, ct, hop, soi), do_vung(me, sang, vs, ct, vanh, soi)
            moi = []
            if vb and vv:
                for k in ("DĐ", "NL", "XN"):
                    if k == "NL" and cap in n.get("o_noi_lom_tat_cap", []):
                        continue
                    if vb[k] >= ng[k] and vb[k] >= HE_SO * max(vv[k], 1e-6):
                        moi.append(k)
                if any(HG.cham_nhau(b["box"], c) for c in a2) and vb["XN"] >= HE_SO * max(vv["XN"], 1e-6):
                    moi.append("A2")
            co_cu = [k for k in ("A2", "DĐ", "NL", "XN") if any(HG.cham_nhau(b["box"], c) for c in cu[k])]
            dung = any(HG.iou(b["box"], r["box"]) >= HG.IOU_CHAM for r in x["refs"])
            rows.append({"anh": x["a"]["ma"], "nguon": b["nguon"], "dung": dung, "cu": co_cu, "moi": moi})
        for r in x["refs"]:
            hit = [b for b in x["c3"] if HG.iou(b["box"], r["box"]) >= HG.IOU_CHAM]
            r["bat"] = bool(hit)

    def nhom(L):
        return {"box": len(L), "dung": sum(r["dung"] for r in L), "P": round(sum(r["dung"] for r in L) / max(len(L), 1), 3)}
    kq = {}
    for t in ("cu", "moi"):
        co = [r for r in rows if r[t]]
        kq[t] = {"co_co": nhom(co), "khong_co": nhom([r for r in rows if not r[t]]),
                 "ti_le_box_co": round(len(co) / len(rows), 3),
                 "theo_co": {k: nhom([r for r in rows if k in r[t]]) for k in ("A2", "DĐ", "NL", "XN")}}
    # vết Andy (đã bắt bởi GPT + RF) có ít nhất 1 box mang cờ
    for t in ("cu", "moi"):
        n_bat = n_co = 0
        for x in anh:
            for r in x["refs"]:
                hit = [i for i, b in enumerate(x["c3"]) if HG.iou(b["box"], r["box"]) >= HG.IOU_CHAM]
                if hit:
                    n_bat += 1
        kq[t]["vet_bat"] = n_bat
    # đếm vết có box cờ — cần chỉ số box theo ảnh
    i = 0
    for x in anh:
        for b in x["c3"]:
            b["_cu"], b["_moi"] = rows[i]["cu"], rows[i]["moi"]
            i += 1
    for t in ("cu", "moi"):
        kq[t]["vet_co_box_co"] = sum(any(b[f"_{t}"] for b in x["c3"] if HG.iou(b["box"], r["box"]) >= HG.IOU_CHAM)
                                     for x in anh for r in x["refs"])
    kq["tong_box"] = len(rows)
    kq["ghi_chu"] = f"HE_SO {HE_SO} (box ≥ {HE_SO} × vành) · ngưỡng defect_spec v{n['phien_ban']} · 25 ảnh anomaly · 0 USD · EXPLORATORY"
    (OUT / "co_theo_box.json").write_text(json.dumps(kq, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(kq, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
