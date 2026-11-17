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
import csv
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
XLSX_V31_DIR = Path("docs/records/reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/V3_KIEM_KE/V3_1")   # vai tro V3.1 sheet 7 (QĐ 327-329) — doi -> Excel cu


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


LV_MANIFEST = Path("data") / "raw" / "linevue" / "manifest_sha256.json"
BAO_VE = ("gold", "validation")                     # QĐ 371: bộ được kiểm rò theo cụm khung (TG gold + VA validation)
KHOA_GLOB = "runs/*/cvat/*_khoa_*.json"          # moi tep nhan khoa phai dang ky (bo_nhan / nhan_thay_the) — CA-028


def _lv_rows(root: Path):
    """Toan kho LineVue -> dong {stem, run, frame, label}; gom cum gap 30, GOP anomaly / good cua cung luot (QĐ 114, FID-013 v1.2 §3.3b)."""
    sys.path.insert(0, str(ROOT / "src")) if str(ROOT / "src") not in sys.path else None
    from autoline import leak_guard                 # cung ham gom cum voi bo chan (FID-013 v1.2 §3.3b) — mot luat, khong hai
    return leak_guard.lv_clusters(root / LV_MANIFEST)


def scan_bo_nhan(root: Path, cfg: dict) -> dict:
    """Bo nhan (pilot / E2 / gold …): kiem sha danh sach + nhan, dem anh / box / lop / luot quay; tep khoa chua dang ky;
    RO theo CUM khung: anh bo khac nam trong cum chua anh gold -> loi, tru khi da ghi `loai_khoi_train` (QĐ 114)."""
    out = {"bo": [], "ro": [], "loi": [], "khong_dang_ky": []}
    bos = cfg.get("bo_nhan") or []
    if not bos:
        return out
    da_dk = {b.get("nhan") for b in bos} | {b.get("danh_sach") for b in bos} | {x["path"] for x in cfg.get("nhan_thay_the") or []}
    for p in sorted(root.glob(KHOA_GLOB)):
        rel = p.relative_to(root).as_posix()
        if rel not in da_dk:
            out["khong_dang_ky"].append(rel)
            out["loi"].append(f"tệp nhãn khoá chưa đăng ký trong data_sources.yaml bo_nhan: {rel}")
    lv = _lv_rows(root) if (root / LV_MANIFEST).exists() else None
    anh_theo_bo = {}
    for b in bos:
        r = {"id": b["id"], "ten": (f"{b['ma_tap']} · " if b.get("ma_tap") else "") + b.get("ten", b["id"]), "ma_tap": b.get("ma_tap", ""), "vai_tro": b.get("vai_tro", ""), "danh_sach": b.get("danh_sach"), "nhan": b.get("nhan"),
             "viec": b.get("viec", ""), "ghi_chu": b.get("ghi_chu", ""), "loai_khoi_train": b.get("loai_khoi_train") or [], "loi": []}
        dsp = root / b["danh_sach"]
        if not dsp.exists():
            r["loi"].append(f"không có danh sách {b['danh_sach']}")
            out["bo"].append(r)
            continue
        if b.get("danh_sach_sha256") and _sha(dsp) != b["danh_sach_sha256"]:
            r["loi"].append(f"danh sách đổi sha256 ({b['danh_sach']})")
        anh = json.loads(dsp.read_text(encoding="utf-8"))[b.get("khoa_ds", "anh")]
        anh_theo_bo[b["id"]] = anh
        for a in anh:   # ALN-331: ảnh ghi `tep` (tệp thật trong kho) → phải có + sha khớp
            if a.get("tep"):
                tp = root / a["tep"]
                if not tp.exists():
                    r["loi"].append(f"ảnh {a.get('ma', a['path'])}: thiếu tệp {a['tep']}")
                elif a.get("sha256") and _sha(tp) != a["sha256"]:
                    r["loi"].append(f"ảnh {a.get('ma', a['path'])}: sha256 lệch {a['tep']}")
        lop, box = {}, 0
        if b.get("nhan"):
            np_ = root / b["nhan"]
            if not np_.exists():
                r["loi"].append(f"không có tệp nhãn {b['nhan']}")
            else:
                if b.get("nhan_sha256") and _sha(np_) != b["nhan_sha256"]:
                    r["loi"].append(f"nhãn đổi sha256 ({b['nhan']})")
                A = json.loads(np_.read_text(encoding="utf-8"))["anh"]
                for v in (A.values() if isinstance(A, dict) else A):
                    for bx in v.get("box") or []:
                        lop[bx["lop"]] = lop.get(bx["lop"], 0) + 1
                        box += 1
        luot = {}
        for a in anh:
            v = a.get("video") or f"new_{a['run']}"        # lô Q4 (EXP-032) ghi `run` (inspection_04 …) thay cho `video`
            luot[v] = luot.get(v, 0) + 1
        r.update(so_anh=len(anh), so_box=box if b.get("nhan") else None, lop=dict(sorted(lop.items())), luot=dict(sorted(luot.items())))
        out["loi"] += [f"bộ nhãn {b['id']}: {e}" for e in r["loi"]]
        out["bo"].append(r)
    if lv is None:
        return out
    gold = [(b, a) for b in bos if b.get("vai_tro") in BAO_VE for a in anh_theo_bo.get(b["id"], [])]
    for bg, g in gold:
        gr = lv.get(Path(g["path"]).stem)
        if gr is None:
            out["loi"].append(f"ảnh gold {g['ma']} không có trong kho LineVue")
            continue
        for b in bos:
            if b.get("vai_tro") in BAO_VE:
                continue
            for a in anh_theo_bo.get(b["id"], []):
                ar = lv.get(Path(a["path"]).stem)
                if ar is None or ar["linevue_cluster_id"] != gr["linevue_cluster_id"]:
                    continue
                loai = a["ma"] in (b.get("loai_khoi_train") or [])
                st = f"loại khỏi train ({b.get('ly_do_loai', '')})" if loai else "RỦI RO — chưa loại"
                out["ro"].append({"gold": g["ma"], "bo": b["id"], "anh": a["ma"], "cum": gr["linevue_cluster_id"],
                                  "delta_khung": abs(ar["frame"] - gr["frame"]), "trang_thai": st})
                if not loai and b.get("vai_tro") in ("train", "do_gio", "lo_stage1"):
                    out["loi"].append(f"RÒ: {b['id']}/{a['ma']} cùng cụm khung {gr['linevue_cluster_id']} với gold {g['ma']} "
                                      f"(Δ {abs(ar['frame'] - gr['frame'])} khung) — ghi `loai_khoi_train` (QĐ 114) hoặc bỏ khỏi bộ")
    cum_gold = {}
    for _, g in gold:
        gr = lv.get(Path(g["path"]).stem)
        if gr:
            cum_gold.setdefault(gr["linevue_cluster_id"], []).append(g["ma"])
    cum_mem = {}
    for r_ in lv.values():
        cum_mem.setdefault(r_["linevue_cluster_id"], []).append(r_["frame"])
    out["cum_gold"] = [{"cum": c, "gold": gs, "so_anh_kho": len(cum_mem[c]), "khung": [min(cum_mem[c]), max(cum_mem[c])]}
                       for c, gs in sorted(cum_gold.items())]
    gan = []
    for _, g in gold:
        gr = lv.get(Path(g["path"]).stem)
        best = None
        for b in bos:
            if b.get("vai_tro") in BAO_VE:
                continue
            for a in anh_theo_bo.get(b["id"], []):
                ar = lv.get(Path(a["path"]).stem)
                if gr and ar and ar["run"] == gr["run"]:
                    d = abs(ar["frame"] - gr["frame"])
                    if best is None or d < best[2]:
                        best = (b["id"], a["ma"], d)
        gan.append({"gold": g["ma"], "luot": g["video"], "gan_nhat": f"{best[0]}/{best[1]}" if best else "—", "delta_khung": best[2] if best else None})
    out["gan_nhat"] = gan
    out["ro"].sort(key=lambda x: (x["gold"], x["anh"]))
    return out


def scan_ket_qua_cu(root: Path, cfg: dict) -> list:
    """Ket qua cu (du doan may + nguoi cham tung box) — QĐ 338: tra truoc khi de xuat chay moi. Kiem sha, dem dong, bang cheo nguoi x may."""
    out = []
    for k in cfg.get("ket_qua_cu") or []:
        r = {**k, "loi": [], "so_dong": None, "theo_bo": {}, "cheo": {}}
        p = root / k["tep"]
        if not p.exists():
            r["loi"].append(f"không có tệp {k['tep']}")
            out.append(r)
            continue
        if k.get("tep_sha256") and _sha(p) != k["tep_sha256"]:
            r["loi"].append(f"tệp đổi sha256 ({k['tep']})")
        with p.open(encoding="utf-8", newline="") as f:
            rows = list(csv.DictReader(f))
        r["so_dong"] = len(rows)
        cb, cn, cm = k.get("cot_bo"), k["cot_nguoi"], k["cot_may"]
        for x in rows:
            bo = x.get(cb, "") if cb else ""
            r["theo_bo"][bo] = r["theo_bo"].get(bo, 0) + 1
            key = (bo, x[cn], x[cm])
            r["cheo"][key] = r["cheo"].get(key, 0) + 1
        out.append(r)
    return out


def scan(root: Path = ROOT, deep: bool = False) -> dict:
    cfg = yaml.safe_load((root / "configs" / "data_sources.yaml").read_text(encoding="utf-8"))
    return {"datasets": [check_entry(root, e, deep) for e in cfg.get("datasets", [])],
            "models": [check_entry(root, e, deep) for e in cfg.get("models", [])],
            "chua_nhap": cfg.get("chua_nhap", []), "deep": deep, "bo_nhan": scan_bo_nhan(root, cfg),
            "ket_qua_cu": scan_ket_qua_cu(root, cfg)}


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
    bn = res.get("bo_nhan") or {}
    if bn.get("bo"):
        L += ["", "## Bộ nhãn (ảnh LineVue ALN-DS-003 do Andy vẽ theo chuẩn Hydro — CA-028)",
              "| Bộ | Vai trò | Ảnh | Box | Box theo lớp | Lượt quay (ảnh) | Loại khỏi train | Việc | Danh sách · nhãn | Trạng thái |",
              "|---|---|---|---|---|---|---|---|---|---|"]
        for b in bn["bo"]:
            lop = " · ".join(f"{k} {v}" for k, v in (b.get("lop") or {}).items()) or "—"
            luot = len(b.get("luot") or {})
            L.append(f"| {b['ten']} | {b['vai_tro']} | {b.get('so_anh', '—')} | {b['so_box'] if b.get('so_box') is not None else 'chưa vẽ'} | {lop} "
                     f"| {luot} | {', '.join(b['loai_khoi_train']) or '—'} | {b['viec']} | `{b['danh_sach']}` · `{b['nhan'] or '—'}` "
                     f"| {'✅ khớp sha' if not b['loi'] else '❌ ' + ' · '.join(b['loi'])} |")
        luots = sorted({v for b in bn["bo"] for v in (b.get("luot") or {})})
        L += ["", "### Bộ nhãn theo lượt quay (số ảnh)", "| Lượt quay | " + " | ".join(b["ten"] for b in bn["bo"]) + " |",
              "|---|" + "---|" * len(bn["bo"])]
        for v in luots:
            L.append(f"| {v} | " + " | ".join(str((b.get("luot") or {}).get(v, "")) for b in bn["bo"]) + " |")
        L += ["", "## Kiểm rò theo cụm khung (QĐ 114 · FID-013 v1.2 §3.3b · gom cụm toàn kho, gap 30, gộp anomaly / good)",
              "| Gold | Bộ | Ảnh cùng cụm | Cụm | Δ khung | Trạng thái |", "|---|---|---|---|---|---|"]
        L += [f"| {r['gold']} | {r['bo']} | {r['anh']} | {r['cum']} | {r['delta_khung']} | {r['trang_thai']} |" for r in bn["ro"]] or ["| — | | 0 ảnh cùng cụm gold | | | |"]
        if bn.get("gan_nhat"):
            L += ["", "### Ảnh gold → ảnh bộ khác gần nhất cùng lượt quay", "| Gold | Lượt quay | Gần nhất | Δ khung |", "|---|---|---|---|"]
            L += [f"| {g['gold']} | {g['luot']} | {g['gan_nhat']} | {g['delta_khung'] if g['delta_khung'] is not None else '—'} |" for g in bn["gan_nhat"]]
        if bn.get("khong_dang_ky"):
            L += ["", "**Tệp nhãn khoá chưa đăng ký:** " + " · ".join(f"`{x}`" for x in bn["khong_dang_ky"])]
    kq = res.get("ket_qua_cu") or []
    if kq:
        L += ["", "## Kết quả cũ — dự đoán máy đã có người chấm (QĐ 338: TRA Ở ĐÂY TRƯỚC KHI đề xuất chạy / tiêu tiền mới)",
              "| Bộ | Máy | Người | Dòng (theo bộ) | Dùng cho | Việc | Tệp | Trạng thái |", "|---|---|---|---|---|---|---|---|"]
        for k in kq:
            tb = " · ".join(f"{b or '—'} {n}" for b, n in sorted(k["theo_bo"].items()))
            L.append(f"| {k['ten']} | {k.get('may', '')} | {k.get('nguoi', '')} | {k['so_dong'] if k['so_dong'] is not None else '—'} ({tb}) "
                     f"| {k.get('dung_cho', '')} | {k.get('viec', '')} | `{k['tep']}` | {'✅ khớp sha' if not k['loi'] else '❌ ' + ' · '.join(k['loi'])} |")
    return "\n".join(L) + "\n"


def issues(res: dict) -> list:
    return [f"{r['id']}: {e}" for r in res["datasets"] + res["models"] for e in r["loi"]] + \
           [f"bộ nhãn: {e}" for e in (res.get("bo_nhan") or {}).get("loi", [])] + \
           [f"kết quả cũ {k['id']}: {e}" for k in res.get("ket_qua_cu") or [] for e in k["loi"]]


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
    inputs = list((root / XLSX_INPUT_DIR).glob("*")) + list((root / XLSX_V31_DIR).glob("*")) + \
        [root / "scripts" / "dataset_xlsx.py", root / "configs" / "data_sources.yaml", root / XLSX_V31_DIR.parent / "manifest_linevue_v3.csv"]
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
