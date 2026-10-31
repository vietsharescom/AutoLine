"""T3 buoc 2: pha luat ghep, chay lai test_score, dem test do. Moi dot bien phai lam do it nhat canary ghi o cot 'phai do'."""
import subprocess
import sys
from pathlib import Path

ROOT = Path(sys.argv[1])
SRC = ROOT / "src/autoline/score.py"
goc = SRC.read_text(encoding="utf-8")
DB = [
    ("S1 IoU mac dinh 0,3", "IOU_MAIN = 0.5 ", "IOU_MAIN = 0.3 ", ["C08"]),
    ("bo N, chi tong IoU", "np.where(valid, n + m, 0.0)", "np.where(valid, m, 0.0)", ["S5c"]),
    ("Hungarian IoU tho roi loc", "np.where(valid, n + m, 0.0)", "m", ["S5b"]),
    ("bo EPS", "m >= thr - EPS", "m >= thr", ["S11"]),
    ("diem = TP (LVL _hit)", "if _is_box(p.box) and _is_box(g.box) else 0.0", "if _is_box(p.box) and _is_box(g.box) else (1.0 if (g.box[0] <= p.box[0] <= g.box[0] + g.box[2] and g.box[1] <= p.box[1] <= g.box[1] + g.box[3]) else 0.0)", ["S8"]),
    ("khong sap dau vao", "preds = sorted(preds, key=lambda x: x.pred_id)", "preds = preds", ["S7"]),
    ("bo theo lop", "if by_class:", "if False:", ["C06"]),
    ("bo kiem id trung", "if len(set(ids)) != len(ids):", "if False:", ["S15"]),
    ("bo kiem canh am", "if v[2] < 0 or v[3] < 0:", "if False:", ["S15"]),
    ("NMS truoc ghep", "    preds = sorted(preds, key=lambda x: x.pred_id)", "    preds = sorted([p for i, p in enumerate(preds) if not any(globals()['iou'](p.box, q.box) > 0.5 and p.label == q.label for q in preds[:i])], key=lambda x: x.pred_id)", ["C05", "S9"]),
]
try:
    for ten, a, b, can in DB:
        assert a in goc, ten
        SRC.write_text(goc.replace(a, b, 1), encoding="utf-8")
        out = subprocess.run([sys.executable, "-m", "pytest", str(ROOT / "tests/test_score.py"), "-q", "-p", "no:cacheprovider"],
                             capture_output=True, text=True, cwd=ROOT).stdout
        do = sorted({l.split("::")[1].split("[")[0].replace("test_t005_", "") for l in out.splitlines() if l.startswith("FAILED")})
        thieu = [c for c in can if not any(d.startswith(c) for d in do)]
        print(("DAT " if do and not thieu else "CHUA DAT ") + ten, "| do:", do, "| thieu:", thieu)
finally:
    SRC.write_text(goc, encoding="utf-8")
