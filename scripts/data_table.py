#!/usr/bin/env python3
"""Bang kho du lieu luon moi (AIMS_MANUAL §13.2 D5 · ALN-REF-008 BH-D7 · Andy tin #39): doc configs/data_sources.yaml
+ manifest_sha256.json cua tung nguon, SO VOI DIA (thieu / thua / doi co; --deep: sha256) -> SINH data/DATASET_TABLE.md
+ data/DATASET_TABLE.xlsx (bang Excel dataset duy nhat = ban chep ALN-RPT-003 "chia du lieu theo muc dich", sinh bang scripts/dataset_xlsx.py
  cung luot; Andy tin #159; ngoai git). --check bao ca Excel cu (sha256 kho lech hoac dau vao EXP-010 / script moi hon).
  python scripts/data_table.py            # kiem + sinh lai bang (in bien dong neu co)
  python scripts/data_table.py --deep     # nhu tren + so sha256 tung tep (cham: ~14 GB)
  python scripts/data_table.py --check    # chi kiem: bien dong hoac bang cu -> ma thoat 1 (lenh `start` / `end` goi)
Nguon su that = data_sources.yaml + manifest (trong git / canh du lieu); bang chi la ban xem — khong sua tay.
Khong co du lieu tren may (vd laptop, AIMS §11c M6) -> bao 'khong co tren may', khong tinh la loi khi --check."""
import argparse
import hashlib
import json
import os
import subprocess
import sys
from datetime import datetime
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
TABLE_REL = Path("data") / "DATASET_TABLE.md"
XLSX_REL = Path("data") / "DATASET_TABLE.xlsx"
STAMP = "Sinh lúc:"
XLSX_SHA_CELL = ("0_Tong_quan", "B3")   # sha256 noi dung bang (bo dong thoi gian) -> --check so voi ban moi
XLSX_INPUT_DIR = Path("experiments") / "ALN-EXP-010_20261029_GROUP_EDA" / "results"   # dau vao sheet 3-7


def _sha(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 22), b""):
            h.update(b)
    return h.hexdigest()


def check_entry(root: Path, e: dict, deep: bool = False) -> dict:
    """So mot nguon (dataset / model) voi dia. Tra ve dict trang thai."""
    man_p = root / e["manifest"]
    out = {"id": e.get("id", e.get("ten")), "ten": e.get("ten", ""), "path": e.get("path", ""), "nhap": e.get("nhap", ""),
           "usage": e.get("usage"), "ghi_chu": e.get("ghi_chu", ""), "loi": [], "co_tren_may": man_p.exists()}
    if not man_p.exists():
        out.update(so_tep=e.get("so_tep"), dia=None, bytes=None)
        return out
    man = json.loads(man_p.read_text(encoding="utf-8"))
    base = man_p.parent
    want = {t["path"]: t for t in man["tep"]}
    disk = {p.relative_to(base).as_posix(): p for p in base.rglob("*") if p.is_file() and p.name != "manifest_sha256.json"}
    thieu = sorted(set(want) - set(disk))
    thua = sorted(set(disk) - set(want))
    doi_co = sorted(r for r in set(want) & set(disk) if disk[r].stat().st_size != want[r]["bytes"])
    doi_sha = sorted(r for r in set(want) & set(disk) if r not in doi_co and _sha(disk[r]) != want[r]["sha256"]) if deep else []
    for ten, ds in (("thiếu", thieu), ("thừa", thua), ("đổi cỡ", doi_co), ("đổi sha256", doi_sha)):
        if ds:
            out["loi"].append(f"{ten} {len(ds)} (vd {ds[0]})")
    if e.get("so_tep") is not None and e["so_tep"] != len(want):
        out["loi"].append(f"data_sources so_tep {e['so_tep']} ≠ manifest {len(want)}")
    if e.get("usage") is not None and man.get("usage") is not None and sorted(e["usage"]) != sorted(man["usage"]):
        out["loi"].append(f"usage data_sources {e['usage']} ≠ manifest {man['usage']}")
    out.update(so_tep=len(want), dia=len(disk), bytes=sum(t["bytes"] for t in want.values()))
    return out


def scan(root: Path = ROOT, deep: bool = False) -> dict:
    cfg = yaml.safe_load((root / "configs" / "data_sources.yaml").read_text(encoding="utf-8"))
    return {"datasets": [check_entry(root, e, deep) for e in cfg.get("datasets", [])],
            "models": [check_entry(root, e, deep) for e in cfg.get("models", [])],
            "chua_nhap": cfg.get("chua_nhap", []), "deep": deep}


def _gb(b):
    return "—" if b is None else f"{b / 1e9:,.2f}".replace(",", " ").replace(".", ",")


def _state(r):
    if not r["co_tren_may"]:
        return "⚪ không có trên máy"
    return "✅ khớp" if not r["loi"] else "❌ " + " · ".join(r["loi"])


def render(res: dict) -> str:
    """Noi dung bang (KHONG gom dong thoi gian — de so 'bang cu')."""
    L = ["# DATASET_TABLE — kho dữ liệu AutoLine (TỰ SINH — không sửa tay)",
         "Sinh bằng `python scripts/data_table.py` từ [configs/data_sources.yaml](../configs/data_sources.yaml) + `manifest_sha256.json` "
         "từng nguồn, so với đĩa (" + ("thiếu / thừa / cỡ / **sha256**" if res["deep"] else "thiếu / thừa / cỡ tệp; `--deep` so sha256") + "). "
         "Kế hoạch dùng: docs/records/reports/ALN-RPT-003 · thẻ: docs/records/datasets/ALN-DS-*.md. Chỉ chuẩn Hydro (7 lớp).", "",
         "## Dataset", "| Thẻ | Tên | Đường dẫn | Tệp (manifest / đĩa) | GB | `usage` | Nhập | Trạng thái | Ghi chú |",
         "|---|---|---|---|---|---|---|---|---|"]
    for r in res["datasets"]:
        L.append(f"| {r['id']} | {r['ten']} | `{r['path']}` | {r['so_tep']} / {r['dia'] if r['dia'] is not None else '—'} | {_gb(r['bytes'])} "
                 f"| {', '.join(r['usage'] or [])} | {r['nhap']} | {_state(r)} | {r['ghi_chu']} |")
    tot = sum(r["so_tep"] or 0 for r in res["datasets"])
    totb = sum(r["bytes"] or 0 for r in res["datasets"])
    L += [f"| **Tổng** | | | **{tot}** | **{_gb(totb)}** | | | | |", "",
          "## Model", "| Tên | Đường dẫn | Tệp | GB | Nhập | Trạng thái | Ghi chú |", "|---|---|---|---|---|---|---|"]
    for r in res["models"]:
        L.append(f"| {r['ten']} | `{r['path']}` | {r['so_tep']} | {_gb(r['bytes'])} | {r['nhap']} | {_state(r)} | {r['ghi_chu']} |")
    L += ["", "## Chưa nhập", "| Nguồn | Lý do |", "|---|---|"]
    L += [f"| {c['ten']} | {c['ly_do']} |" for c in res["chua_nhap"]]
    return "\n".join(L) + "\n"


def issues(res: dict) -> list:
    return [f"{r['id']}: {e}" for r in res["datasets"] + res["models"] for e in r["loi"]]


def body_without_stamp(text: str) -> str:
    return "\n".join(l for l in text.splitlines() if not l.startswith(STAMP)) + "\n"


def body_sha(body: str) -> str:
    return hashlib.sha256(body_without_stamp(body).encode("utf-8")).hexdigest()


def write_xlsx(root: Path) -> int:
    """Sinh data/DATASET_TABLE.xlsx bang scripts/dataset_xlsx.py (ban Excel duy nhat, chep tu ALN-RPT-003 — Andy tin #159)."""
    env = {**os.environ, "PYTHONIOENCODING": "utf-8"}
    r = subprocess.run([sys.executable, str(root / "scripts" / "dataset_xlsx.py"), str(root / XLSX_REL)],
                       capture_output=True, text=True, encoding="utf-8", env=env)
    if r.returncode:
        print((r.stderr or r.stdout).strip().splitlines()[-1] if (r.stderr or r.stdout).strip() else "LỖI dataset_xlsx.py")
    return r.returncode


def xlsx_stale(root: Path, body: str) -> bool:
    """Excel cu khi: khong co · sha256 kho trong o 0_Tong_quan!B3 lech · dau vao (EXP-010 results, script) moi hon tep."""
    x = root / XLSX_REL
    if not x.exists():
        return True
    try:
        from openpyxl import load_workbook
        wb = load_workbook(x, read_only=True)
        if wb[XLSX_SHA_CELL[0]][XLSX_SHA_CELL[1]].value != body_sha(body):
            return True
    except Exception:
        return True
    t0 = x.stat().st_mtime + 1
    inputs = list((root / XLSX_INPUT_DIR).glob("*")) + [root / "scripts" / "dataset_xlsx.py", root / "configs" / "data_sources.yaml"]
    return any(p.exists() and p.stat().st_mtime > t0 for p in inputs)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--deep", action="store_true")
    a = ap.parse_args(argv)
    res = scan(ROOT, a.deep)
    bad = issues(res)
    body = render(res)
    table = ROOT / TABLE_REL
    if a.check:
        stale = not table.exists() or body_without_stamp(table.read_text(encoding="utf-8")) != body_without_stamp(body)
        stale_x = xlsx_stale(ROOT, body)
        for b in bad:
            print("BIẾN ĐỘNG:", b)
        if (ROOT / "data").exists():
            for s, rel in ((stale, TABLE_REL), (stale_x, XLSX_REL)):
                if s:
                    print("BẢNG CŨ: chạy `python scripts/data_table.py` để sinh lại", rel.as_posix())
        stale = stale or stale_x
        print(f"data_table: {len(bad)} biến động" + (" · bảng cũ" if stale else ""))
        return 1 if bad or (stale and (ROOT / "data").exists()) else 0
    if (ROOT / "data").exists():
        stamp = datetime.now().isoformat(timespec="seconds")
        table.write_text(body.replace("\n\n## Dataset", f"\n{STAMP} {stamp}\n\n## Dataset", 1), encoding="utf-8")
        if write_xlsx(ROOT):
            return 1
    for b in bad:
        print("BIẾN ĐỘNG:", b)
    print(f"data_table: {len(bad)} biến động — đã sinh {TABLE_REL.as_posix()} + {XLSX_REL.as_posix()}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
