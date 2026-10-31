"""T3 buoc 3: pha luat chi so. In ten test do + loai loi (phai la AssertionError, khong phai crash)."""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(sys.argv[1])
SRC = ROOT / "src/autoline/score.py"
goc = SRC.read_bytes().decode("utf-8").replace("\r\n", "\n")
DB = [
    ("recall tinh theo nhom, khong theo lop", 'k = (g.source_group_id, g.label)\n        pairs.add(k)', 'k = (g.source_group_id, "")\n        pairs.add(k)', ["C10"]),
    ("coverage phang theo (nhom, luot)", 'each = {g: sum(a / b for a, b in p.values()) / len(p) for g, p in t.items()}\n    return _metric(s, name, "primary", sum(each.values()), len(each),',
     'each = {g: sum(a / b for a, b in p.values()) / len(p) for g, p in t.items()}\n    return _metric(s, name, "primary", sum(a / b for p in t.values() for a, b in p.values()), sum(len(p) for p in t.values()),', ["coverage_trung_binh"]),
    ("coverage gop theo box", 'c = t[g.source_group_id][s.eval.frames[g.frame_id].pass_id]', 'c = t[g.source_group_id][0]', ["coverage_hai_loai"]),
    ("workflow khong loc kept", 'gold = s.eval.golds if kept is None else [g for g in s.eval.golds if g.frame_id in _kept(s, kept)]', 'gold = s.eval.golds', ["coverage_hai_loai"]),
    ("Precision gom FP tren UNKNOWN", 'tp + c[DEFECT] + c[CLEAN], "box")', 'tp + c[DEFECT] + c[CLEAN] + c[UNKNOWN], "box")', ["C21"]),
    ("Precision bo FP khung sach", 'tp + c[DEFECT] + c[CLEAN], "box")', 'tp + c[DEFECT], "box")', ["C21"]),
    ("khung sach gom UNKNOWN", 'if x.clean_status == CLEAN]', 'if x.clean_status in (CLEAN, UNKNOWN)]', ["C21"]),
    ("mau so 0 thanh 0", 'if den:\n        m.value, m.value_status = num / den, "DEFINED"', 'm.value, m.value_status = (num / den if den else 0.0), "DEFINED"', ["S13"]),
    ("bo kiem clean_status", 'if st not in (DEFECT, CLEAN, UNKNOWN):', 'if False:', ["Q3"]),
    ("bo kiem gold <-> trang thai", 'if (st == DEFECT) != (f in co_gold):', 'if False:', ["Q3"]),
    ("NMS sau top-K (S3)", 'top = [p for ds in by.values() for p in _nms_top_k(ds, k)]', 'top = [p for ds in by.values() for p in _nms_top_k(sorted(ds, key=lambda q: -q.score)[:k], k)]', ["C17"]),
    ("top 10 / lop", 'keep += kept_lab\n', 'keep += kept_lab[:k]\n', []),
    ("top K rieng tung lop", 'return sorted(keep, key=lambda q: (-q.score, q.pred_id))[:k]', 'return keep', ["r_at_k_10_box"]),
    ("NMS khong theo lop", 'for lab in sorted({p.label for p in preds}):\n        kept_lab = []\n        for p in sorted((q for q in preds if q.label == lab),', 'for lab in [0]:\n        kept_lab = []\n        for p in sorted(preds,', ["r_at_k_nms_cung_lop"]),
    ("NMS sua dau vao so chinh (S18)", '    top = [p for ds in by.values() for p in _nms_top_k(ds, k)]', '    top = [p for ds in by.values() for p in _nms_top_k(ds, k)]\n    preds[:] = top', ["S18"]),
    ("score_set NMS truoc ghep (Q2)", '    m = match_frames(preds, e.golds, e.frames, iou, by_class)', '    preds = [p for f in {q.frame_id for q in preds} for p in _nms_top_k([q for q in preds if q.frame_id == f and q.score is not None], 10**6)] if any(p.score is not None for p in preds) else preds\n    m = match_frames(preds, e.golds, e.frames, iou, by_class)', ["S18"]),
]
try:
    for ten, a, b, can in DB:
        assert a in goc, ten
        SRC.write_text(goc.replace(a, b, 1), encoding="utf-8", newline="\n")
        out = subprocess.run([sys.executable, "-m", "pytest", str(ROOT / "tests/test_score.py"), "-q", "-p", "no:cacheprovider", "--tb=line"],
                             capture_output=True, text=True, cwd=ROOT).stdout
        fails = [l for l in out.splitlines() if l.startswith("FAILED")]
        do = sorted({l.split("::")[1].split(" ")[0].split("[")[0].replace("test_t005_", "") for l in fails})
        crash = [l for l in fails if re.search(r"(Type|Name|Attribute|Index|Key|Value)Error", l)]
        thieu = [c for c in can if not any(c in d for d in do)]
        print(("DAT " if do and not thieu and not crash else "CHUA DAT ") + ten, "| do:", len(do), do[:4], "| thieu:", thieu, "| crash:", len(crash))
finally:
    SRC.write_text(goc, encoding="utf-8", newline="\n")
