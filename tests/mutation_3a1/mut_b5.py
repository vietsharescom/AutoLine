"""T3 buoc 5: pha cong, compare, nguong, chong ro, bao cao."""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(sys.argv[1])
SC = ROOT / "src/autoline/score.py"
goc = SC.read_bytes().decode("utf-8").replace("\r\n", "\n")
DB = [
    ("YES khong xet can duoi", 'elif m.ci_low < t["value"]:', 'elif False:', ["3_trang_thai"]),
    ("NO theo can duoi", 'elif m.ci_high < t["value"]:', 'elif m.ci_low < t["value"]:', ["3_trang_thai"]),
    ("khong can luat du du lieu (C14)", '    if not sufficiency:\n        unsure.append(', '    if False:\n        unsure.append(', ["C14_khong_co"]),
    ("khong kiem min_units", 'if sufficiency and m.denominator < sufficiency["min_units"]:', 'if False:', ["C14_it_vet"]),
    ("luat du lieu khong nguon (B3)", 'if sufficiency is not None and any(not sufficiency.get(k) for k in ("rule_id", "min_units", "source")):', 'if False:', ["B3"]),
    ("KTC khong co van qua (GA4)", 'if m.ci_status != "DEFINED" or m.ci_low is None or m.ci_high is None:\n                unsure.append(f"{m.name}: KTC {m.ci_status}")\n            elif', 'if m.ci_low is None:\n                pass\n            elif', ["GA4"]),
    ("thieu chi so bat buoc van qua (C24)", '        if k not in gated:\n            unsure.append(', '        if False:\n            unsure.append(', ["C24", "thieu_chi_so"]),
    ("chi so chua nguong vao cong (C25)", 't.get("value") is not None else skip.append(name)', 'True else skip.append(name)', ["C25"]),
    ("nguong tam thanh chinh thuc (GA1)", '"PROVISIONAL" if tam else "LOCKED", not tam, no + unsure, skip', '"LOCKED", True, no + unsure, skip', ["C26"]),
    ("tang 2 khong can (phan chung 8)", 'return "NO" if "NO" in (a, b) else "YES" if a == b == "YES" else "INCONCLUSIVE"', 'return a', ["phan_chung", "C24"]),
    ("Hydro vao cong", 'tgt = {d.domain: d for d in domains if d.role == "target"}', 'tgt = {d.domain: d for d in domains}', ["phan_chung"]),
    ("mien thieu bi bo (GA2)", 'for n in names}', 'for n in names if n in tgt}', ["GA2"]),
    ("cong chinh thuc khi nguong tam", 'return GateResult(st, policy, "LOCKED" if locked else "PROVISIONAL", locked,', 'return GateResult(st, policy, "LOCKED", True,', ["cong_ket_qua"]),
    ("nhan policy B", 'if policy not in ("A", "D"):', 'if False:', ["cong_khong_nhan"]),
    ("lop < 29 (QD 11)", 'if n_groups < 30 or', 'if n_groups < 29 or', ["lop_duoi_30"]),
    ("lop 1 video khong chan (B3)", 'or n_video == 1 or', 'or', ["lop_duoi_30"]),
    ("delta tren can duoi (A2)", 'st = "DAT" if c.low > 0 and c.point >= delta["value"]', 'st = "DAT" if c.low >= delta["value"]', ["A2"]),
    ("bo delta", 'st = "DAT" if c.low > 0 and c.point >= delta["value"]', 'st = "DAT" if c.low > 0', ["compare_3"]),
    ("khong dat < 0", 'else "KHONG_DAT" if c.high <= 0 else', 'else "KHONG_DAT" if c.high < 0 else', ["compare_hieu_bang_0"]),
    ("compare khong kiem cau hinh (D5)", 'if k not in meta_moc or meta_moc.get(k) != meta_moi.get(k):', 'if False:', ["D5"]),
    ("compare chinh thuc khi delta tam", 'tam = bool(delta.get("tam")) or c.threshold_status == "PROVISIONAL"', 'tam = False', ["compare_3"]),
    ("nguong khong can nguon (S17)", 'if not isinstance(policy, dict) or any(k not in policy or policy[k] in (None, "") for k in NGUONG_KEYS):', 'if False:', ["S17", "S10"]),
    ("nhan danh sach nguong (S10)", 'if isinstance(policy["value"], bool) or not isinstance(policy["value"], (int, float)):', 'if False:', []),
    ("preflight bi bo (S14, C19)", 'return leak_guard.preflight("score_eval", selection=selection, eval_fold=eval_fold, config_sha=config_sha, out_dir=out_dir)', 'return {"status": "PASS"}', ["C19"]),
    ("bo kiem nhom (C11)", '    if g:\n        raise leak_guard.LeakGuardError("FID000-3.12", f"nhom', '    if False:\n        raise leak_guard.LeakGuardError("FID000-3.12", f"nhom', ["C11"]),
    ("bo kiem khung", '    if f:\n        raise leak_guard.LeakGuardError("FID000-3.12", f"khung', '    if False:\n        raise leak_guard.LeakGuardError("FID000-3.12", f"khung', ["check_disjoint"]),
    ("bo kiem video holdout", '    if v:\n        raise leak_guard.LeakGuardError("FID000-3.12", f"video', '    if False:\n        raise leak_guard.LeakGuardError("FID000-3.12", f"video', ["check_disjoint"]),
    ("chinh thuc nhan IoU khac (S4)", 'if official and (iou != IOU_MAIN or not by_class):', 'if False:', ["S4_chinh_thuc"]),
    ("report nhan IoU khac (S4)", 'if x.role == "primary" and x.iou != IOU_MAIN:', 'if False:', ["S4_so_chinh"]),
    ("report thieu van COMPLETE (GA5)", '"status": "INCOMPLETE" if thieu else "COMPLETE"', '"status": "COMPLETE"', ["GA5"]),
    ("workflow bao mot minh (C20)", 'if "coverage_workflow" in m and "retention_coverage" not in m:', 'if False:', ["C20_workflow"]),
    ("bo kiem A7", 'if not {"coverage_raw", "coverage_workflow"} & set(m) or "coverage_raw_box" not in m:', 'if False:', ["A7"]),
    ("report mat ci_status (ST8)", '"metrics": {k: asdict(x) for k, x in m.items()}}', '"metrics": {k: {"value": x.value} for k, x in m.items()}}', ["ST8"]),
]
try:
    for ten, a, b, can in DB:
        assert a in goc, ten
        SC.write_text(goc.replace(a, b, 1), encoding="utf-8", newline="\n")
        out = subprocess.run([sys.executable, "-m", "pytest", str(ROOT / "tests/test_score.py"), "-q", "-p", "no:cacheprovider", "--tb=line"], capture_output=True, text=True, cwd=ROOT).stdout
        fails = [l for l in out.splitlines() if l.startswith("FAILED")]
        do = sorted({l.split("::")[1].split(" ")[0].split("[")[0].replace("test_t005_", "") for l in fails})
        crash = [l for l in fails if re.search(r"(Type|Name|Attribute|Index|Key)Error", l)]
        thieu = [c for c in can if not any(c in d for d in do)]
        print(("DAT " if do and not thieu and not crash else "CHUA DAT ") + ten, "| do:", len(do), do[:2], "| thieu:", thieu, "| crash:", [x[20:100] for x in crash[:2]])
finally:
    SC.write_text(goc, encoding="utf-8", newline="\n")
