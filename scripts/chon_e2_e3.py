"""ALN-135 — chọn + khoá 2 tập ảnh LineVue cho E2 (vẽ tay bấm giờ, ~10 ảnh) và E3 (sửa nháp bấm giờ, ~20 ảnh, ≥ 8 video).
Kế hoạch: docs/records/Andy_Note/ke_hoach_E1_E3.md §1.2 / §1.4 / §1.6 · QĐ 91 (D10) · QĐ 99 (Gate 2).

    python scripts/chon_e2_e3.py            # chọn, kiểm, ghi runs/ALN-135/e2_e3_danh_sach.json + .sha256
    python scripts/chon_e2_e3.py --thu      # chỉ in, không ghi

Luật (kiểm bằng code, dừng nếu vi phạm):
- Kho = ảnh LineVue trong manifest, bỏ video gold / cách ly theo configs/gold_registry.yaml (`_09`, `_14`, old_defect_folder).
- Loại 25 ảnh pilot T11 + 50 ảnh Gold LineVue v1 LVL (chỉ dùng TÊN ảnh để loại — không đọc nhãn, QĐ 92)
  + mọi ảnh cùng lượt (run) cách ảnh đó ≤ 30 khung (giao thức cụm LineVue, manifest.GAP_FRAMES).
- Mỗi lượt (run): lấy tới 3 ảnh ngẫu nhiên (seed) ở các cụm khác nhau, cách nhau > 30 khung, ưu tiên xen thư mục `anomaly` / `good`
  (thư mục khách chỉ là lớp phân tầng thô — không phải nhãn lỗi). Lượt ít cụm cho ít ảnh hơn.
- E2 = 10 ảnh thứ hai của 10 lượt ngẫu nhiên (mỗi ảnh một video) · E3 = ảnh thứ nhất của mọi lượt + bù bằng ảnh thứ 2 / 3 còn lại tới 20.
  → E2 / E3 không ảnh chung, không cùng cụm, mọi cặp ảnh cùng lượt cách nhau > 30 khung.
- Độ khó chưa biết trước khi vẽ (ảnh chưa có nhãn) → ghi lúc bấm giờ (1–3), không dùng để chọn.
"""
import argparse
import hashlib
import json
import random
import sys
from collections import defaultdict
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from autoline import leak_guard, manifest  # noqa: E402

SEED = 20261103
KHO = ROOT / "data" / "raw" / "linevue"
PILOT = ROOT / "runs" / "ALN-044" / "pilot" / "danh_sach.json"
GOLD_LVL = ROOT / "configs" / "loai_gold_lvl_v1_50_anh.json"      # chỉ tên + sha 50 ảnh Gold LVL v1, không nhãn (nguồn: SO_KE_THUA §C)
OUT = ROOT / "runs" / "ALN-135"
SO_E2, SO_E3, VIDEO_E3_TOI_THIEU = 10, 20, 8


def dong_kho(tep, reg):
    """Manifest LineVue → dòng {path, sha256, stem, run, frame, label, video}; bỏ video gold / cách ly."""
    out = []
    for t in tep:
        stem = Path(t["path"]).stem
        p = manifest.parse_name(stem)
        v = manifest.source_video(stem)
        if v in reg["gold"] or v in reg["quarantined"] or p["source"] in ("unparsed", "old_defect_folder") or p["frame"] is None:
            continue
        out.append({"path": t["path"], "sha256": t["sha256"], "image_id": stem, "stem": stem, "run": p["run"], "frame": p["frame"],
                    "label": p["label"], "source": p["source"], "video": v})
    return out


def loai_gan(kho, ref_stems, gap=manifest.GAP_FRAMES):
    """Bỏ ảnh tham chiếu + ảnh cùng run cách ≤ gap khung với một ảnh tham chiếu. → (còn lại, số bị loại)."""
    ref = defaultdict(list)
    for s in ref_stems:
        p = manifest.parse_name(s)
        if p["frame"] is not None:
            ref[p["run"]].append(p["frame"])
    con = [r for r in kho if r["stem"] not in ref_stems and all(abs(r["frame"] - f) > gap for f in ref.get(r["run"], []))]
    return con, len(kho) - len(con)


def chon(con, seed=SEED, so_e2=SO_E2, so_e3=SO_E3, gap=manifest.GAP_FRAMES):
    """→ (e2, e3) danh sách dòng. Thuần, tất định theo seed."""
    manifest.assign_linevue_clusters(con, gap)
    rng = random.Random(seed)
    theo_run = defaultdict(list)
    for r in sorted(con, key=lambda r: r["stem"]):
        theo_run[r["run"]].append(r)
    runs = sorted(theo_run)
    rng.shuffle(runs)
    tang = [[], [], []]                       # ảnh thứ 1 / 2 / 3 của mỗi run (thứ 3 chỉ khi run đủ cụm)
    for run in runs:
        rs = theo_run[run]
        nhan = sorted({r["label"] for r in rs})
        da = []
        for k in range(3):
            uu = nhan[:] if k == 0 else [x for x in nhan if x not in {d["label"] for d in da}] + nhan
            if k == 0:
                rng.shuffle(uu)
            x = next((y for y in (_lay(rs, l, da, rng, gap) for l in uu) if y is not None), None)
            if x is None:
                break
            da.append(x)
            tang[k].append(x)
    mot, hai, ba = tang
    if len(mot) + len(hai) + len(ba) < so_e2 + so_e3:
        raise SystemExit(f"DỪNG: chỉ có {len(mot) + len(hai) + len(ba)} ảnh hợp lệ < {so_e2 + so_e3}")
    if len(mot) > so_e3:
        raise SystemExit(f"DỪNG: {len(mot)} video > {so_e3} — cần đổi luật chia")
    rng.shuffle(hai)
    rng.shuffle(ba)
    e2 = hai[:so_e2]                          # E2: ảnh thứ 2 → mỗi ảnh một video khác nhau (nhiều video nhất cho bootstrap)
    du = hai[so_e2:] + ba
    e3 = mot + du[:so_e3 - len(mot)]          # E3: ảnh thứ 1 của mọi video + bù
    if len(e2) < so_e2 or len(e3) < so_e3:
        raise SystemExit(f"DỪNG: E2 {len(e2)} / E3 {len(e3)} ảnh")
    return e2, e3


def _lay(rs, nhan, da, rng, gap):
    """Ảnh ngẫu nhiên nhãn thư mục `nhan`, cụm khác các ảnh `da`, cách > gap khung với mọi ảnh `da` cùng run."""
    cum = sorted({r["linevue_cluster_id"] for r in rs if r["label"] == nhan} - {d["linevue_cluster_id"] for d in da})
    rng.shuffle(cum)
    for c in cum:
        ung = [r for r in rs if r["linevue_cluster_id"] == c and all(abs(r["frame"] - d["frame"]) > gap for d in da)]
        if ung:
            return rng.choice(ung)
    return None


def kiem(e2, e3, kho_ids, ref_stems, reg, gap=manifest.GAP_FRAMES, cum_toan_kho=None):
    """Kiểm bằng code mọi luật; vi phạm → SystemExit. → dict tóm tắt.
    `cum_toan_kho` = {stem: mã cụm} gom trên TOÀN kho (leak_guard.lv_clusters) — CA-027: cụm gom trên kho đã bớt ảnh gần pilot bị đứt chuỗi,
    báo 'không cùng cụm' sai (E3-02 ↔ P19, E3-07 ↔ P17). Ảnh E2 / E3 cùng cụm toàn kho với ảnh pilot / Gold LVL → dừng."""
    tat = e2 + e3
    ids = [r["stem"] for r in tat]
    loi = []
    if cum_toan_kho is not None:
        cum_ref = {cum_toan_kho.get(s) for s in ref_stems} - {None}
        loi += [f"{r['stem']} cùng cụm (toàn kho) {cum_toan_kho[r['stem']]} với ảnh pilot / Gold LVL"
                for r in tat if cum_toan_kho.get(r["stem"]) in cum_ref]
    if len(set(ids)) != len(ids):
        loi.append("ảnh trùng")
    if {r["linevue_cluster_id"] for r in e2} & {r["linevue_cluster_id"] for r in e3}:
        loi.append("E2 / E3 cùng cụm")
    for i, a in enumerate(tat):
        for b in tat[i + 1:]:
            if a["run"] == b["run"] and abs(a["frame"] - b["frame"]) <= gap:
                loi.append(f"{a['stem']} ~ {b['stem']} cách ≤ {gap} khung")
    if set(ids) & set(ref_stems):
        loi.append("có ảnh pilot / Gold LVL")
    if not set(ids) <= kho_ids:
        loi.append("ảnh ngoài kho")
    if any(r["video"] in reg["gold"] | reg["quarantined"] for r in tat):
        loi.append("ảnh video gold / cách ly")
    if len({r["run"] for r in e3}) < VIDEO_E3_TOI_THIEU:
        loi.append(f"E3 < {VIDEO_E3_TOI_THIEU} video")
    doc = {"records": [{"image_id": r["stem"], "source_video": r["video"]} for r in tat], "_parent": None}
    leak_guard.check_no_gold(doc, {**reg, "gold_images": None}, "eval")   # R20: không ảnh video gold (E3 chính là gold ảnh → bỏ khoá ảnh ở đây)
    leak_guard.check_quarantine(doc, reg, "eval_only")               # R18: không ảnh cách ly
    if loi:
        raise SystemExit("DỪNG: " + " · ".join(loi[:10]))
    return {"e2_anh": len(e2), "e2_video": len({r["run"] for r in e2}), "e3_anh": len(e3), "e3_video": len({r["run"] for r in e3}),
            "anomaly_good_e2": [sum(r["label"] == "anomaly" for r in e2), sum(r["label"] == "good" for r in e2)],
            "anomaly_good_e3": [sum(r["label"] == "anomaly" for r in e3), sum(r["label"] == "good" for r in e3)]}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--thu", action="store_true", help="chỉ in, không ghi")
    a = ap.parse_args()
    reg = leak_guard.load_registry()
    mf = json.loads((KHO / "manifest_sha256.json").read_text(encoding="utf-8"))
    kho = dong_kho(mf["tep"], reg)
    pilot = [Path(x["path"]).stem for x in json.loads(PILOT.read_text(encoding="utf-8"))["anh"]]
    gold = sorted(json.loads(GOLD_LVL.read_text(encoding="utf-8"))["anh"])
    ref = set(pilot) | set(gold)
    con, bi_loai = loai_gan(kho, ref)
    e2, e3 = chon(con)
    cum = {s: r["linevue_cluster_id"] for s, r in leak_guard.lv_clusters(KHO / "manifest_sha256.json").items()}   # CA-027
    tom = kiem(e2, e3, {r["stem"] for r in kho}, ref, reg, cum_toan_kho=cum)
    for r in e2 + e3:                                                # ảnh có thật + đúng sha manifest
        if leak_guard.sha256_file(KHO / r["path"]) != r["sha256"]:
            raise SystemExit(f"DỪNG: sha lệch {r['path']}")
    out = {"viec": "ALN-135", "seed": SEED, "kho": {"tep_manifest": mf["so_tep"], "sau_bo_gold_cach_ly": len(kho),
           "so_run": len({r["run"] for r in kho}), "bi_loai_gan_pilot_gold": bi_loai, "con_lai": len(con)},
           "loai": {"pilot": len(pilot), "gold_lvl_v1": len(gold), "gap_khung": manifest.GAP_FRAMES,
                    "gold_registry_sha256": reg["sha256"]},
           "tom_tat": tom,
           "e2": [_ra(r, f"E2-{i + 1:02d}") for i, r in enumerate(sorted(e2, key=lambda r: r["stem"]))],
           "e3": [_ra(r, f"E3-{i + 1:02d}") for i, r in enumerate(sorted(e3, key=lambda r: r["stem"]))]}
    print(json.dumps({k: out[k] for k in ("kho", "loai", "tom_tat")}, ensure_ascii=False, indent=1))
    for k in ("e2", "e3"):
        for r in out[k]:
            print(f"  {r['ma']}  {r['run']:<40} {r['thu_muc']:<8} f{r['frame']}")
    if a.thu:
        return
    OUT.mkdir(parents=True, exist_ok=True)
    f = OUT / "e2_e3_danh_sach.json"
    f.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    sha = hashlib.sha256(f.read_bytes()).hexdigest()
    (OUT / "e2_e3_danh_sach.sha256").write_text(f"{sha}  e2_e3_danh_sach.json\n", encoding="utf-8")
    print("ghi", f, "sha256", sha)


def _ra(r, ma):
    return {"ma": ma, "path": r["path"], "sha256": r["sha256"], "run": r["run"], "video": r["video"], "thu_muc": r["label"],
            "frame": r["frame"], "cum": r["linevue_cluster_id"]}


if __name__ == "__main__":
    main()
