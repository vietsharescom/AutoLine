"""ALN-278 · QĐ 262 — so scratch Hydro ↔ LineVue CÙNG THƯỚC = đo trên BOX ở cả 2 nguồn (lõi box co 15 % ∩ dải cáp), z theo nền cùng video
(cửa sổ nền cùng lượt đo). Lý do: mask pixel lệch nền KHÔNG ĐẠT cổng IoU trên Hydro (precision trung vị 0,15 — bắt rãnh sợi).
Hydro: runs/ALN-278/long_scratch_hydro_day_du.json (515 box chuyên gia) · LineVue: runs/ALN-278/cung_thuoc_scratch.json (box GPT nhóm Andy v2, bỏ trùng).
Ngưỡng = p95 (p5) nền gộp 2 nguồn (z đã chuẩn hoá theo video). → runs/ALN-278/so_cung_thuoc_box.json + in bảng.
    python scripts/so_cung_thuoc_box.py
"""
import json
from collections import defaultdict
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
M = {"nham": ">", "canh": ">", "ti_sang": ">", "L_p90": ">", "L_tb": ">", "L_p10": "<", "b": "<", "lech_huong": ">", "coh": "<", "ti_toi": ">", "dai_toi": ">"}


def auc(p, n, ch):
    p, n = np.asarray(p, float), np.asarray(n, float)
    a = float((p[:, None] > n[None]).mean() + 0.5 * (p[:, None] == n[None]).mean())
    return a if ch == ">" else 1 - a


def z_bo(recs, key):
    nv = defaultdict(lambda: defaultdict(list))
    for r in recs:
        for w in r.get("nen", []):
            for m in M:
                if w.get(m) is not None:
                    nv[r["video"]][m].append(w[m])
    CH = {v: {m: (np.median(x), max(np.median(np.abs(np.asarray(x) - np.median(x))), 0.5 * np.std(x), 1e-6)) for m, x in d.items() if len(x) >= 10} for v, d in nv.items()}
    V, N = defaultdict(list), defaultdict(list)
    for r in recs:
        c = CH.get(r["video"], {})
        if r.get(key):
            for m in M:
                if m in c and r[key].get(m) is not None:
                    V[m].append((r[key][m] - c[m][0]) / c[m][1])
        for w in r.get("nen", []):
            for m in M:
                if m in c and w.get(m) is not None:
                    N[m].append((w[m] - c[m][0]) / c[m][1])
    return V, N


def main():
    H = json.loads((ROOT / "runs/ALN-278/long_scratch_hydro_day_du.json").read_text(encoding="utf-8"))
    L = [r for r in json.loads((ROOT / "runs/ALN-278/cung_thuoc_scratch.json").read_text(encoding="utf-8"))["linevue"] if not r["px_rong"] and r.get("vung_box")]
    VH, NH = z_bo(H, "vung"); VL, NL = z_bo(L, "vung_box")
    out = {}
    print(f"Hydro {len(H)} box · LineVue {len(L)} box (box GPT, bỏ trùng)\n")
    print("chỉ tiêu | chiều | AUC Hydro | AUC LineVue | cùng chiều? | ngưỡng chung (p95 nền gộp) | bắt Hydro | bắt LineVue")
    for m, ch in M.items():
        if not VH[m] or not VL[m]:
            continue
        aH, aL = auc(VH[m], NH[m], ch), auc(VL[m], NL[m], ch)
        dH = np.median(VH[m]) > np.median(NH[m]); dL = np.median(VL[m]) > np.median(NL[m])
        nen = NH[m] + NL[m]; t = float(np.percentile(nen, 95 if ch == ">" else 5))
        bH = float(np.mean([(x > t) if ch == ">" else (x < t) for x in VH[m]])); bL = float(np.mean([(x > t) if ch == ">" else (x < t) for x in VL[m]]))
        out[m] = {"chieu": ch, "auc_hy": aH, "auc_lv": aL, "cung_chieu": bool(dH == dL), "nguong_chung": t, "bat_hy": bH, "bat_lv": bL,
                  "vet_hy_tv": float(np.median(VH[m])), "vet_lv_tv": float(np.median(VL[m])), "n_hy": len(VH[m]), "n_lv": len(VL[m])}
        print(f"{m:10s} | {ch} | {aH:.2f} | {aL:.2f} | {'CÓ' if dH == dL else 'KHÔNG'} | z {t:+.2f} | {bH:.0%} | {bL:.0%}")
    G = json.loads((ROOT / "runs/ALN-278/cung_thuoc_scratch.json").read_text(encoding="utf-8"))
    gl = [r["goc_px"] for r in G["linevue"] if not r["px_rong"] and r.get("goc_px") is not None and (r.get("dr_px") or 0) >= 2]
    out["_goc_lv_mask_pixel"] = {"n": len(gl), "tv": float(np.median(gl)) if gl else None, "tren_10": float(np.mean(np.asarray(gl) >= 10)) if gl else None,
                                 "ghi_chu": "mask pixel KHÔNG ĐẠT IoU trên Hydro (precision 0,15) → góc LineVue chỉ tham khảo"}
    (ROOT / "runs/ALN-278/so_cung_thuoc_box.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print("\ngóc trục LineVue (mask pixel, tham khảo):", out["_goc_lv_mask_pixel"])


if __name__ == "__main__":
    main()
