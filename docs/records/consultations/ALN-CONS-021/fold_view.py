"""Thu dinh nghia vai tung luot tu CSV khoa (de xuat FID-001 v1.3 §3.3b). Chi doc."""
import collections
import csv
import sys
from pathlib import Path

rows = list(csv.DictReader(open(Path(sys.argv[1]) / "projects/autoline/split/hydro_split_v1.csv", encoding="utf-8")))
K = 5
for mode in ("do_huong", "cuoi"):
    for e in range(K):
        sel = (e + 1) % K
        c = collections.Counter()
        box = collections.Counter()
        for r in rows:
            if r["fold"] == "":
                v = "UNKNOWN"
            else:
                f = int(r["fold"])
                v = "SCORE" if f == e else "SELECT" if (mode == "do_huong" and f == sel) else "TRAIN"
                if v != "SCORE" and r[f"drop_f{e}"] == "1":
                    v = "DROP_NEAR_SCORE"
                elif mode == "do_huong" and v == "TRAIN" and r[f"drop_f{sel}"] == "1":
                    v = "DROP_NEAR_SELECT"
            c[v] += 1
            if r["nhom"]:
                box[v] += 1
        print(mode, "luot", e, dict(sorted(c.items())), "| khung co box", dict(sorted(box.items())))
