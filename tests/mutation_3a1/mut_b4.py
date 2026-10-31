"""T3 buoc 4: pha stats + don vi lay mau. Do phai la AssertionError / Failed, khong crash."""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(sys.argv[1])
TT = ROOT / "src/autoline/stats.py"
SC = ROOT / "src/autoline/score.py"
g = {TT: TT.read_bytes().decode("utf-8").replace("\r\n", "\n"), SC: SC.read_bytes().decode("utf-8").replace("\r\n", "\n")}
DB = [
    (TT, "tu mau rut rieng (ST2)", "a, b = num[d].sum(1), den[d].sum(1)", "a, b = num[d].sum(1), den[d[::-1]].sum(1)", ["ST2"]),
    (TT, "gop moi tang (ST4)", "for st in sorted({u.stratum or \"\" for u in units}):", "for st in [None]:", ["ST4"]),
    (TT, "mau so 0 tinh la 0 (ST5)", "    ok = b > 0\n    return _finish(float(num.sum() / den.sum())", "    ok = b > -1\n    return _finish(float(num.sum() / den.sum())", ["ST5"]),
    (TT, "hai model 2 bo chi so (ST6)", "x, y, p, q = na[d].sum(1), da[d].sum(1), nb[d].sum(1), db[d].sum(1)", "d2 = _draws(a, n, seed + 1)\n    x, y, p, q = na[d].sum(1), da[d].sum(1), nb[d2].sum(1), db[d2].sum(1)", ["ST6"]),
    (TT, "hieu moc - moi", "_ratio(p[ok], q[ok]) - _ratio(x[ok], y[ok])", "_ratio(x[ok], y[ok]) - _ratio(p[ok], q[ok])", ["ST6_hieu"]),
    (TT, "bien 5 % >= (ST9)", "if n_invalid / n_attempted > INVALID_MAX:", "if n_invalid / n_attempted >= INVALID_MAX:", ["ST9"]),
    (TT, "phan vi 5 / 95", "np.percentile(vals, [2.5, 97.5])", "np.percentile(vals, [5, 95])", ["ST1_phan_vi"]),
    (TT, "1 cum van co KTC (ST7)", "if st == \"DEFINED\" and n_units < 2:", "if False:", ["ST7_mot_cum"]),
    (TT, "seed mac dinh", "    if seed is None:\n        raise StatsError(\"seed bat buoc\")\n    if not units:", "    seed = 0 if seed is None else seed\n    if not units:", ["ST3_seed"]),
    (TT, "khong gop anh trung (ST11)", "            a, b = sorted((find(first[k]), find(c)))\n            par[b] = a\n", "            pass\n", ["ST11"]),
    (TT, "bo kiem cum xuyen tang", "if len(set(ids)) != len(ids):", "if False:", ["D16"]),
    (TT, "gop xuyen tang khong chan", "if stratum_of.get(c) != stratum_of.get(r):", "if False:", ["ST11_gop_xuyen"]),
    (TT, "khac tap cum khong chan", "if [(u.id, u.stratum) for u in a] != [(u.id, u.stratum) for u in b]:", "if False:", ["ST6_khac"]),
    (SC, "bo cum khong du doan (ST10)", "            cong(next(iter(us)), k in found, 1)", "            if k in found:\n                cong(next(iter(us)), 1, 1)", ["ST10"]),
    (SC, "doan sach khong cat", "cur = (cur or f\"sach:{v}:{no}\") if st == CLEAN else None", "cur = (cur or f\"sach:{v}:{no}\") if st == CLEAN else cur", ["don_vi_precision"]),
    (SC, "UNKNOWN thanh don vi", "        elif x.clean_status == CLEAN:\n            out[f] = seg[f]", "        else:\n            out[f] = seg.get(f, 'unk')", ["don_vi_precision"]),
    (SC, "bo kiem tong don vi", "if abs(sum(u.num for u in units) - m.numerator) > EPS or abs(sum(u.den for u in units) - m.denominator) > EPS:", "if False:", ["attach_ci_lech"]),
    (SC, "Gop cum khong ap dung", "merged = stats.merge_units(units, stats.merge_clusters(fu, content))", "merged = units", ["ST11"]),
]
try:
    for f, ten, a, b, can in DB:
        assert a in g[f], ten
        f.write_text(g[f].replace(a, b, 1), encoding="utf-8", newline="\n")
        out = subprocess.run([sys.executable, "-m", "pytest", str(ROOT / "tests/test_stats.py"), str(ROOT / "tests/test_score.py"), "-q", "-p", "no:cacheprovider", "--tb=line"],
                             capture_output=True, text=True, cwd=ROOT).stdout
        fails = [l for l in out.splitlines() if l.startswith("FAILED")]
        do = sorted({l.split("::")[1].split(" ")[0].split("[")[0].replace("test_t005_", "") for l in fails})
        crash = [l for l in fails if re.search(r"(Type|Name|Attribute|Index|Key|Value|Stats|Score)Error", l)]
        thieu = [c for c in can if not any(c in d for d in do)]
        print(("DAT " if do and not thieu and not crash else "CHUA DAT ") + ten, "| do:", len(do), do[:3], "| thieu:", thieu, "| crash:", [x[:90] for x in crash[:2]])
        f.write_text(g[f], encoding="utf-8", newline="\n")
finally:
    for f, t in g.items():
        f.write_text(t, encoding="utf-8", newline="\n")
