"""T3 buoc 6: pha data."""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(sys.argv[1])
F = ROOT / "src/autoline/data.py"
HY = ROOT / "src/autoline/split/hydro.py"
g = {F: F.read_bytes().decode("utf-8").replace("\r\n", "\n"), HY: HY.read_bytes().decode("utf-8").replace("\r\n", "\n")}
DB = [
    (F, "bo kiem sha tep khoa (D7)", "    hydro.kiem_sha(lock)                            # tep khoa bi sua -> SplitError\n", "", ["D7_sha_tep_khoa"]),
    (F, "bo kiem sha nhan (D7)", 'if _sha(b) != lock["sha_nhan_nguon"].get(f"cable_{cap}.json"):', "if False:", ["D7_sha_nhan"]),
    (F, "bo kiem thieu / thua khung (D7)", "if set(tep) != set(rows):", "if False:", ["D7_dong_thua"]),
    (F, "bo kiem nhom <-> khoa (D7)", "if gold_g != set(group_cluster):", "if False:", ["D7_nhom_thieu"]),
    (F, "khung 2 dong ghi de (D10)", 'if r["tep"] in rows:', "if False:", ["D10_khung_hai_dong"]),
    (F, "nhom 2 cum ghi de (D10)", "if g in group_cluster:", "if False:", ["D10_nhom_o_hai_cum"]),
    (F, "bo kiem fold cum (D11)", "if cid is not None and cluster_fold[cid] != fold:", "if False:", ["D11_hai_khung"]),
    (F, "khung 2 cum (D11)", "if len(cl) > 1:", "if False:", ["D11_khung_mang"]),
    (F, "bo kiem nhom CSV (D4)", 'if set(filter(None, r["nhom"].split("|"))) != fg[fid]:', "if False:", ["D4_khoa_lech_dinh_dang"]),
    (F, "frame_id trung (D9)", "if fid in meta:", "if False:", ["D9"]),
    (F, "gt_id trung (D14)", "if gid in seen_gt:", "if False:", ["D14"]),
    (F, "frame_id chi ten tep (D13)", "fid = f\"{DOMAIN}:{PurePosixPath(im['file_name']).with_suffix('')}\"", "fid = f\"{DOMAIN}:{PurePosixPath(im['file_name']).stem}\"", ["D13"]),
    (F, "gt_id theo thu tu doc (D6)", 'gid = f"{DOMAIN}:cable_{cap}:{a[\'id\']}"', 'gid = f"{DOMAIN}:cable_{cap}:{len(seen_gt)}"', ["D6", "schema_gold"]),
    (F, "khong bam lai anh (D15)", "    if s != sha_manifest:\n", "    if False:\n", ["D15_anh_bi_sua"]),
    (F, "anh thieu manifest (D15)", "    if thieu:\n", "    if False:\n", ["D15_anh_thieu"]),
    (F, "content = sha tep", "return s, leak_guard.canonical_pixels(im)[1]", "return s, s", ["schema_khung", "image_content"]),
    (F, "tu suy clean_status (D8)", 'r["clean_status"], fold, cid, *sha[fid])', '("DEFECT_PRESENT" if fg[fid] else "CONFIRMED_CLEAN"), fold, cid, *sha[fid])', ["D8"]),
    (F, "gold_version khong ghi box (D5)", 'gold_version = {"box_method": box_method, "sha_nhan_nguon"', 'gold_version = {"box_method": "x", "sha_nhan_nguon"', ["D5_C28", "dataset_truong"]),
    (F, "box xoay lay bbox tho (Q1)", 'a["bbox"] if box_method == "raw_bbox" else rotated_aabb(x, y, w, h, float(at["rotation"]), im["width"], im["height"])', 'a["bbox"]', ["D5_C28"]),
    (F, "thieu muc im lang (D3)", 'if any(k not in at for k in ("anomaly_id", "gradation", "rotation")) or not at["gradation"]:', "if False:", []),
    (F, "bao roi moi cat", "        pts = _clip_polygon(pts, img_w, img_h)\n        if len(pts) < 3:\n            return (0.0, 0.0, 0.0, 0.0)\n", "        pass\n", ["rotated_aabb_cat"]),
    (HY, "cap khong chuan hoa (D12)", 'return f"C{n}:{anomaly_id}"', 'return f"C{cap}:{anomaly_id}"', ["D12_cung_khoa"]),
    (HY, "cap la khong chan (D12)", "if n not in CAP or not anomaly_id or not isinstance(anomaly_id, str):", "if False:", ["D12_gia_tri"]),
]
try:
    for f, ten, a, b, can in DB:
        assert a in g[f], ten
        f.write_text(g[f].replace(a, b, 1), encoding="utf-8", newline="\n")
        out = subprocess.run([sys.executable, "-m", "pytest", str(ROOT / "tests/test_data.py"), "-q", "-p", "no:cacheprovider", "--tb=line"], capture_output=True, text=True, cwd=ROOT).stdout
        fails = [l for l in out.splitlines() if l.startswith("FAILED") or l.startswith("ERROR")]
        do = sorted({l.split("::")[1].split(" ")[0].split("[")[0].replace("test_t005_", "") for l in fails if "::" in l})
        crash = [l for l in fails if re.search(r"(Type|Name|Attribute|Index)Error", l)]
        thieu = [c for c in can if not any(c in d for d in do)]
        print(("DAT " if do and not thieu and not crash else "CHUA DAT ") + ten, "| do:", len(do), do[:3], "| thieu:", thieu, "| crash:", [x[20:110] for x in crash[:2]])
        f.write_text(g[f], encoding="utf-8", newline="\n")
finally:
    for f, t in g.items():
        f.write_text(t, encoding="utf-8", newline="\n")
