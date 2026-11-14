"""ALN-302 (RPT-046 v1.4 V3): kiểm kê dữ liệu LineVue theo VIDEO — ảnh nào đã dùng ở đâu, video nào còn độc lập.

  python scripts/kiem_ke_v3.py      → docs/records/reports/ALN-RPT-046_.../V3_KIEM_KE/{manifest_linevue_v3.csv, bang_video.csv, kiem_ke.json}

Nguồn (chỉ đọc): kho data/raw/linevue/manifest_sha256.json · chia QĐ 153 projects/autoline/split/linevue/split_linevue_v1.json
· tập đã dùng: pilot T11 (train RF p23_hydro1 + chọn luật) · E2 · E3 gold · Q4 (thước quyết định) · L01 (Stage 1) · RPT-030 v3
(GPT gọi tên + Andy đánh dấu) · EXP-065 nhóm Andy v5 (khảo sát đặc tính / ngưỡng).
"Video độc lập" = 0 ảnh thuộc bất kỳ tập trên (chưa dùng train / chọn ngưỡng / luật / đánh giá).
"""
import collections
import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs/records/reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/V3_KIEM_KE"
TAP = {  # tên: (tệp, vai trò)
    "pilot": ("runs/ALN-044/pilot/danh_sach.json", "train RF p23_hydro1 + chọn luật / ngưỡng"),
    "E2": ("runs/ALN-135/e2_e3_danh_sach.json#e2", "thước E2 (vẽ tay)"),
    "E3": ("runs/ALN-135/e2_e3_danh_sach.json#e3", "gold nghiệm thu — không train"),
    "Q4": ("runs/ALN-EXP-032/lo_quyet_dinh.json", "thước quyết định EXP-032…"),
    "L01": ("runs/STAGE1/lo_L01/danh_sach.json", "Stage 1 lô 1 (train lượt EXP-049)"),
    "RPT030": ("docs/records/reports/ALN-RPT-030_20261106_BANG_QUAN_SAT_TEN_GPT/danh_dau_andy_v3_20261107.csv", "GPT gọi tên + Andy đánh dấu"),
    "EXP065": ("experiments/ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT/nhom_andy_v5_20261113.csv", "khảo sát đặc tính / ngưỡng"),
}
PAT = re.compile(r"val_(?:anomaly|normal)_[A-Za-z0-9_\-]+?_f\d+_\d+")


def stems(spec):
    f, _, key = spec.partition("#")
    t = (ROOT / f).read_text(encoding="utf-8-sig")
    if key:
        t = json.dumps(json.loads(t)[key])
    return set(PAT.findall(t))


def andy1011():
    """Ảnh gốc LineVue Andy đã xếp tay trong Andy1011/ (ngoài git) — khớp theo sha256 → {sha: [thư mục con]}."""
    import hashlib
    d = ROOT / "Andy1011"
    out = {}
    if not d.is_dir():
        # QĐ 293: Andy1011 là thư mục làm việc, sẽ xoá → đọc ảnh chụp danh sách ảnh gốc đã khoá
        snap = OUT / "andy1011_anh_goc_20261113.csv"
        if snap.exists():
            for r in csv.DictReader(open(snap, encoding="utf-8-sig")):
                out.setdefault(r["sha256"], set()).add(r["thu_muc"])
        return out
    for f in d.rglob("*"):
        if f.is_file() and f.suffix.lower() in (".jpg", ".png", ".jpeg"):
            h = hashlib.sha256(f.read_bytes()).hexdigest()
            out.setdefault(h, set()).add(f.relative_to(d).parts[0])
    return out


def main():
    split = json.loads((ROOT / "projects/autoline/split/linevue/split_linevue_v1.json").read_text(encoding="utf-8"))
    anh = split["anh"]
    dung = {k: stems(f) for k, (f, _) in TAP.items()}
    a11 = andy1011()
    TAP["Andy1011"] = ("Andy1011/ (sha256, ngoài git)", "Andy xếp tay (Shadow · Discloration · space strand · KHAO_SAT …) — đã xem")
    dung["Andy1011"] = {Path(a["path"]).stem for a in split["anh"] if a["sha256"] in a11}
    OUT.mkdir(parents=True, exist_ok=True)
    rows = []
    for a in anh:
        st = Path(a["path"]).stem
        tap = [k for k in TAP if st in dung[k]]
        rows.append({"path": a["path"], "sha256": a["sha256"], "video": a["run"] or "old_old_defect_folder", "label": a["label"], "frame": a["frame"],
                     "vai_qd153": a["vai"], "da_dung": "|".join(tap), "andy1011": "|".join(sorted(a11.get(a["sha256"], [])))})
    khop = {k: sum(1 for r in rows if k in r["da_dung"].split("|")) for k in TAP}
    with open(OUT / "manifest_linevue_v3.csv", "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    vids = collections.OrderedDict()
    for r in rows:
        v = vids.setdefault(r["video"], {"video": r["video"], "vai_qd153": r["vai_qd153"], "so_anh": 0, **{k: 0 for k in TAP}})
        v["so_anh"] += 1
        for k in r["da_dung"].split("|"):
            if k:
                v[k] += 1
    for v in vids.values():
        v["doc_lap"] = "CÓ" if not any(v[k] for k in TAP) else "không"
    with open(OUT / "bang_video.csv", "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(next(iter(vids.values()))))
        w.writeheader()
        w.writerows(vids.values())
    tom = {"so_anh": len(rows), "so_video": len(vids), "khop_tap": {k: [khop[k], len(dung[k])] for k in TAP},
           "video_doc_lap": [v["video"] for v in vids.values() if v["doc_lap"] == "CÓ"],
           "anh_chua_dung": sum(1 for r in rows if not r["da_dung"]),
           "trung_sha_trong_kho": sum(1 for v in collections.Counter(r["sha256"] for r in rows).values() if v > 1),
           "vai_tap": {k: TAP[k][1] for k in TAP}}
    (OUT / "kiem_ke.json").write_text(json.dumps(tom, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(tom, ensure_ascii=False, indent=1))
    for v in vids.values():
        print(v)


if __name__ == "__main__":
    main()
