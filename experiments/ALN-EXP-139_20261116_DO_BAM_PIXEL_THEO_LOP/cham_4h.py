"""ALN-EXP-139 v0.3 Bước 4H — chấm mask máy (2H: SAM 3 + khối pixel) với Reference Andy đã verify (1H, `rp_hy_v1.json`).

Hai trục báo RIÊNG (README §4, không gộp): (1) phủ vết `mask_coverage` — NO_VALID_MASK trong mẫu số · (2) chất lượng có điều
kiện trên vết có mask hợp lệ: AREA_MASK → IoU + boundary_f_tau · THIN (LONG_SCRATCH) → thêm skeleton recall / precision +
centerline p50 / p95 + bề rộng vết + độ nhạy τ · RELATIONAL → Q2 NOT_EVALUABLE. Chỉ số = `src/autoline/bam_pixel.py` (canary K1–K8),
phủ vết = `src/autoline/cong_gt.mask_coverage` (FID-000 §3.16). Mask máy lọc thành phần < (0,1 sợi)² trước khi đo (§3a) và báo
diện tích bị loại. Chỉ vết `verified` (LEGACY_VERIFIED / HUMAN_CORRECTED) — không dùng legacy_reference làm mốc.
Phạm vi (Andy Tin #1981): KIỂM CODE, ≤ 15 vết / lớp → EXPLORATORY; KTC 95 % bootstrap theo vết (3 cáp → không theo cáp).
Không model, không tiền.
    python scripts/run_exp.py ALN-EXP-139 --parent-run-id 20261116t181522z-3baa21 -- python experiments/ALN-EXP-139_20261116_DO_BAM_PIXEL_THEO_LOP/cham_4h.py
"""
import csv
import hashlib
import json
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
from autoline import bam_pixel as B  # noqa: E402
from autoline.cong_gt import mask_coverage  # noqa: E402
from autoline.geometry import decode_rle  # noqa: E402

OUT = ROOT / "runs/ALN-EXP-139"
RP = OUT / "rp_hy_v1.json"
MAY = OUT / "may_hydro_v2.json"
FIGS = HERE / "figs"
NGUON = ("sam", "khoi")
TEN_NGUON = {"sam": "SAM 3 (crop_zoom)", "khoi": "khối pixel nen_theo_soi_v3"}
SEED = 139


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def muc_bang_chung(n):
    """FID-000 M11: 1–9 EXPLORATORY · 10–29 PRELIMINARY · 0 → NOT_AVAILABLE."""
    return "NOT_AVAILABLE" if n == 0 else "EXPLORATORY" if n < 10 else "PRELIMINARY" if n < 30 else "≥30"


def ktc(x, rng, n_boot=2000):
    x = np.asarray([v for v in x if isinstance(v, (int, float))], float)
    if len(x) < 2:
        return None
    b = np.median(rng.choice(x, (n_boot, len(x)), replace=True), axis=1)
    return [float(np.percentile(b, 2.5)), float(np.percentile(b, 97.5))]


def tom_tat(x, rng):
    v = [a for a in x if isinstance(a, (int, float))]
    if not v:
        return {"n": 0}
    return {"n": len(v), "p50": float(np.median(v)), "p25": float(np.percentile(v, 25)), "p75": float(np.percentile(v, 75)),
            "p95": float(np.percentile(v, 95)), "ktc95_p50": ktc(v, rng)}


def cat_chung(a, b, soi):
    """Cắt 2 mask về vùng bao hợp của chúng + lề max(8 px, 0,5 sợi) (> τ và > nhánh tỉa) — skeleton / khoảng cách không đổi."""
    ys, xs = np.nonzero(a | b)
    if not len(xs):
        return a, b
    l = int(max(8, 0.5 * soi))
    y0, x0 = max(0, ys.min() - l), max(0, xs.min() - l)
    y1, x1 = min(a.shape[0], ys.max() + l + 1), min(a.shape[1], xs.max() + l + 1)
    return a[y0:y1, x0:x1], b[y0:y1, x0:x1]


def _aabb(m):
    ys, xs = np.nonzero(m)
    return None if not len(xs) else (xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)


def _iou_box(a, b):
    ix = max(0, min(a[2], b[2]) - max(a[0], b[0]))
    iy = max(0, min(a[3], b[3]) - max(a[1], b[1]))
    i = ix * iy
    s = lambda r: (r[2] - r[0]) * (r[3] - r[1])  # noqa: E731
    return i / (s(a) + s(b) - i)


def so_box(may, ref):
    """Andy Tin #1985 — so ở mức BOX (người gán nhãn vẽ box): box bao sát mask máy (toàn bộ, sau lọc nhiễu; không chọn mảnh
    theo Reference) vs box bao sát mask Reference → box_iou · ref_du_box = % diện tích box Reference KHÔNG thuộc mask (phần dư)."""
    a, b = _aabb(may), _aabb(ref)
    if a is None or b is None:
        return {"box_iou": B.NOT_EVALUABLE}
    s_b = (b[2] - b[0]) * (b[3] - b[1])
    return {"box_iou": float(_iou_box(a, b)), "ref_du_box": 1.0 - float(ref.sum()) / s_b}


def cham_mot(ref_rec, may_rec, nguon):
    """Một vết × một nguồn → dòng chỉ số."""
    ref = decode_rle(ref_rec["mask_rle"]).astype(bool)
    soi = float(ref_rec["soi_px"])
    m = may_rec[nguon]
    hop_le = m["trang_thai"] != "NO_VALID_MASK" and m.get("rle") is not None
    dong = {"ma": ref_rec["ma"], "lop": ref_rec["lop"], "nguon": nguon, "reference_method": ref_rec["reference_method"],
            "trang_thai_may": m["trang_thai"], "mask_hop_le": hop_le, "soi_px": soi, "px_ref": int(ref.sum())}
    if not hop_le:
        dong.update({"q2": B.NOT_EVALUABLE, "ly_do": "NO_VALID_MASK"})
        return dong
    may = decode_rle(m["rle"]).astype(bool)
    may, ref = cat_chung(may, ref, soi)          # cắt vùng bao chung + lề: mọi pixel mask giữ nguyên → chỉ số không đổi, chạy nhanh
    may_loc, bo_px = B.loc_nhieu_may(may, soi)
    dong.update({"px_may": int(may.sum()), "px_may_bi_loc": int(bo_px)})
    dong.update(so_box(may_loc, ref))
    cl = B.chat_luong(ref_rec["lop"], may_loc, ref, soi)
    dong.update({k: v for k, v in cl.items() if k != "nhom"})
    dong["nhom"] = B.nhom_lop(ref_rec["lop"])
    if dong["nhom"] == "THIN_STRUCTURE" and B._b(may_loc).any():
        for ten, v in B.do_nhay_tau(may_loc, ref, soi).items():
            dong[f"tau_{ten}_recall"], dong[f"tau_{ten}_precision"] = v["recall"], v["precision"]
    return dong


def main():
    rp = json.loads(RP.read_text(encoding="utf-8"))
    may = json.loads(MAY.read_text(encoding="utf-8"))
    may_theo = {r["ma"]: r for r in may["ket_qua"]}
    refs = [r for r in rp["reference"] if r["trang_thai_reference"] == "verified"]
    rng = np.random.default_rng(SEED)
    dong, be_rong = [], []
    for r in refs:
        for n in NGUON:
            dong.append(cham_mot(r, may_theo[r["ma"]], n))
        if B.nhom_lop(r["lop"]) == "THIN_STRUCTURE":
            rm = decode_rle(r["mask_rle"]).astype(bool)
            br = B.be_rong_vet(cat_chung(rm, rm, float(r["soi_px"]))[0], float(r["soi_px"]))
            be_rong.append({"ma": r["ma"], **{k: v for k, v in br.items() if not isinstance(v, (list, dict))}})
    # bảng lớp × nguồn
    bang = []
    for lop in sorted({d["lop"] for d in dong}):
        for n in NGUON:
            ds = [d for d in dong if d["lop"] == lop and d["nguon"] == n]
            cov = mask_coverage([{"mask_hop_le": d["mask_hop_le"], "co_rp": True} for d in ds])
            row = {"lop": lop, "nguon": n, "nhom": B.nhom_lop(lop), "n_reference": len(ds), "n_mask_hop_le": cov["n_mask_hop_le"],
                   "n_no_valid_mask": len(ds) - cov["n_mask_hop_le"], "mask_coverage": cov["mask_coverage"],
                   "muc_bang_chung": muc_bang_chung(len(ds)),
                   "theo_reference_method": dict(sorted(_dem(ds, "reference_method").items()))}
            row["dat_box_3_cau"] = sum(bool(d.get("dat_box")) for d in ds)       # Andy Tin #1999: thước box 3 câu
            row["box_phu_dat_0_9"] = sum(isinstance(d.get("box_phu"), float) and d["box_phu"] >= B.BOX_PHU_MIN for d in ds)
            row["box_iou_dat_0_5"] = _ti_le([d.get("box_iou") for d in ds], 0.5)
            row["box_iou_dat_0_3"] = _ti_le([d.get("box_iou") for d in ds], 0.3)
            for k in ("box_iou", "ref_du_box", "iou", "iou_dung_sai", "boundary_f_tau", "skeleton_recall", "skeleton_precision", "centerline_p50_soi", "centerline_p95_soi"):
                v = [d.get(k) for d in ds]
                if any(isinstance(a, (int, float)) for a in v):
                    row[k] = tom_tat(v, rng)
            bang.append(row)
    OUT.mkdir(parents=True, exist_ok=True)
    _csv(OUT / "cham_4h_tung_vet.csv", dong)
    _csv(OUT / "bam_pixel_theo_lop.csv", [_phang(b) for b in bang])
    if be_rong:
        _csv(OUT / "be_rong_vet_scratch.csv", be_rong)
    doc = {"exp": "ALN-EXP-139 v0.3", "buoc": "4H", "pham_vi": "KIỂM CODE (Andy Tin #1981) — EXPLORATORY, không dùng làm số cổng",
           "rp_sha256": sha(RP), "may_sha256": sha(MAY), "cham_4h_sha256": sha(__file__), "bam_pixel_sha256": sha(ROOT / "src/autoline/bam_pixel.py"),
           "n_reference_verified": len(refs), "bang": bang}
    p = OUT / "cham_4h.json"
    p.write_text(json.dumps(doc, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"ghi {p} · sha {sha(p)} · {len(refs)} vết verified × {len(NGUON)} nguồn")
    for b in bang:
        g = lambda k: f"{b[k]['p50']:.2f}" if k in b and b[k].get("n") else "—"  # noqa: E731
        print(f"  {b['lop']:13s} {b['nguon']:5s} n={b['n_reference']:2d} phủ={b['mask_coverage']:.2f} "
              f"ĐẠT box 3 câu {b['dat_box_3_cau']}/{b['n_reference']} IoU±20%={g('iou_dung_sai')} boxIoU p50={g('box_iou')} ≥0,5 {b['box_iou_dat_0_5']:.2f} ≥0,3 {b['box_iou_dat_0_3']:.2f} dư box ref={g('ref_du_box')} IoU p50={g('iou')} bF={g('boundary_f_tau')} skR={g('skeleton_recall')} skP={g('skeleton_precision')} "
              f"cl50(sợi)={g('centerline_p50_soi')} [{b['muc_bang_chung']}]")
    ve_hinh(dong, bang, refs, may_theo)


def _ti_le(v, nguong):
    """% vết (MỌI vết, NO_VALID_MASK = trượt) có box_iou ≥ ngưỡng."""
    return float(np.mean([isinstance(x, float) and x >= nguong for x in v])) if v else B.NOT_EVALUABLE


def _dem(ds, k):
    c = defaultdict(int)
    for d in ds:
        c[str(d[k])] += 1
    return c


def _phang(b):
    o = {k: v for k, v in b.items() if not isinstance(v, dict)}
    for k, v in b.items():
        if isinstance(v, dict) and "p50" in v:
            o[f"{k}_p50"], o[f"{k}_p25"], o[f"{k}_p75"] = v["p50"], v["p25"], v["p75"]
            o[f"{k}_ktc95"] = v["ktc95_p50"]
    return o


def _csv(p, rows):
    keys = list(dict.fromkeys(k for r in rows for k in r))
    with open(p, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, keys)
        w.writeheader()
        w.writerows(rows)


def ve_hinh(dong, bang, refs, may_theo):
    import cv2
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    FIGS.mkdir(exist_ok=True)
    lops = sorted({b["lop"] for b in bang})
    fig, ax = plt.subplots(1, 2, figsize=(11, 3.6))
    w = 0.38
    for i, n in enumerate(NGUON):
        bs = [next(b for b in bang if b["lop"] == l and b["nguon"] == n) for l in lops]
        x = np.arange(len(lops)) + (i - 0.5) * w
        ax[0].bar(x, [b["mask_coverage"] for b in bs], w, label=TEN_NGUON[n])
        ax[1].bar(x, [b["iou"]["p50"] if b.get("iou", {}).get("n") else 0 for b in bs], w, label=TEN_NGUON[n])
        for xx, b in zip(x, bs):
            ax[0].text(xx, b["mask_coverage"] + 0.02, f"{b['n_mask_hop_le']}/{b['n_reference']}", ha="center", fontsize=8)
    for a, t in zip(ax, ("(1) Phủ vết — mask hợp lệ / vết", "(2) IoU trung vị — trên vết có mask")):
        a.set_xticks(range(len(lops)))
        a.set_xticklabels(lops, fontsize=9)
        a.set_ylim(0, 1.1)
        a.set_title(t, fontsize=10)
        a.grid(axis="y", alpha=0.3)
    ax[1].legend(fontsize=8)
    fig.suptitle(f"EXP-139 4H Hydro — {len(refs)} vết Andy verify · KIỂM CODE (EXPLORATORY)", fontsize=10)
    fig.tight_layout()
    fig.savefig(FIGS / "4h_tong_hop.png", dpi=130)
    plt.close(fig)
    # minh hoạ: mỗi lớp 1 vết IoU SAM cao nhất + 1 thấp nhất — xanh lá = Reference, đỏ tím = máy
    base = ROOT / "data/raw/cableinspect_ad"
    chon = []
    for l in lops:
        ds = sorted([d for d in dong if d["lop"] == l and d["nguon"] == "sam" and isinstance(d.get("iou"), float)], key=lambda d: d["iou"])
        if ds:
            chon += [ds[-1], ds[0]] if len(ds) > 1 else [ds[0]]
    rmap = {r["ma"]: r for r in refs}
    fig, ax = plt.subplots(len(chon), 2, figsize=(10, 2.6 * len(chon)))
    for i, d in enumerate(chon):
        r = rmap[d["ma"]]
        img = cv2.cvtColor(cv2.imread(str(base / r["khung"])), cv2.COLOR_BGR2RGB)
        ref = decode_rle(r["mask_rle"]).astype(bool)
        x, y, w_, h_ = r["box_xywh"]
        pad = 0.6 * max(w_, h_) + 30
        x0, y0 = int(max(0, x - pad)), int(max(0, y - pad))
        x1, y1 = int(min(img.shape[1], x + w_ + pad)), int(min(img.shape[0], y + h_ + pad))
        for j, n in enumerate(NGUON):
            m = may_theo[r["ma"]][n]
            mk = decode_rle(m["rle"]).astype(bool) if m.get("rle") else np.zeros_like(ref)
            o = img.copy()
            o[ref] = (0.5 * o[ref] + 0.5 * np.array([0, 255, 0])).astype(np.uint8)
            o[mk] = (0.5 * o[mk] + 0.5 * np.array([255, 0, 200])).astype(np.uint8)
            ax[i, j].imshow(o[y0:y1, x0:x1])
            dn = next(z for z in dong if z["ma"] == r["ma"] and z["nguon"] == n)
            iou_t = f"{dn['iou']:.2f}" if isinstance(dn.get("iou"), float) else dn.get("q2", "—")
            ax[i, j].set_title(f"{r['ma']} {r['lop']} · {TEN_NGUON[n]} · {m['trang_thai']} · IoU {iou_t}", fontsize=8)
            ax[i, j].axis("off")
    fig.suptitle("Xanh lá = Reference (Andy verify) · hồng tím = máy", fontsize=10)
    fig.tight_layout()
    fig.savefig(FIGS / "4h_minh_hoa.png", dpi=110)
    plt.close(fig)
    print(f"hình: {FIGS / '4h_tong_hop.png'} · {FIGS / '4h_minh_hoa.png'}")


if __name__ == "__main__":
    main()
