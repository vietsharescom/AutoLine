#!/usr/bin/env python3
"""So dem luot nhin fold Hydro — chong hau nghiem hoa (QĐ 67, ALN-CONS-031, ALN-REF-014 §5; R28 leak_guard khong phu).
Moi lan CHAM / DAT LUAT / MO TA tren fold Hydro ghi 1 dong vao docs/records/SO_NHIN_FOLD.jsonl. Chi ghi them, khong sua:
moi dong mang sha cua dong truoc (chuoi) -> sua / xoa dong cu bi phat hien. "Lan thu may" do may dem, khong ai tu khai.
  python scripts/so_nhin.py ghi --exp ALN-EXP-016 --fold 1,2,3,4,5 --muc-dich mo_ta --config-sha <sha256>
  python scripts/so_nhin.py bao            -> so lan nhin moi fold (README / RPT phai ghi "da nhin N lan")"""
import argparse
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SO = ROOT / "docs" / "records" / "SO_NHIN_FOLD.jsonl"
MUC_DICH = ("mo_ta", "dat_luat", "cham")     # mo ta phan bo · dat / chinh luat · cham ket qua
LOAI_NOI_DUNG = ("so_lieu", "anh", "nhan")  # nhat ky tiep xuc (QĐ 68, CONS-032 P1.3): xem so · xem anh · xem nhan chuyen gia
NGUOI = ("claude", "andy", "may")
FOLDS = range(1, 6)
GOC = "0" * 64


class SoNhinError(ValueError):
    """So dem sai hop dong hoac bi sua -> dung."""


def _sha(s: str) -> str:
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


def _doc(path: Path) -> list:
    if not path.exists():
        return []
    rows, truoc = [], GOC
    for i, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        r = json.loads(line)
        if r.get("truoc") != truoc:
            raise SoNhinError(f"dong {i}: chuoi sha dut — so dem bi sua / xoa dong")
        truoc = _sha(line)
        rows.append(r)
    return rows


def dem(path: Path = SO) -> dict:
    """-> {fold: so lan nhin} (moi muc dich). Kiem chuoi truoc khi dem."""
    out = {}
    for r in _doc(Path(path)):
        for f in r["fold"]:
            out[f] = out.get(f, 0) + 1
    return out


def ghi(exp: str, folds, muc_dich: str, config_sha: str, ghi_chu: str = "", path: Path = SO,
        loai_noi_dung: str = "so_lieu", tep=(), nguoi: str = "may", quyet_dinh: str = "") -> dict:
    """Ghi 1 luot nhin -> {fold: lan thu may}. Sai hop dong -> SoNhinError (khong ghi).
    Nhat ky tiep xuc (QĐ 68): loai_noi_dung · tep da xem / sinh · nguoi · quyet_dinh bi anh huong (bat buoc khi dat_luat)."""
    path = Path(path)
    folds = sorted({int(f) for f in folds})
    if muc_dich not in MUC_DICH:
        raise SoNhinError(f"muc_dich {muc_dich!r} khong thuoc {MUC_DICH}")
    if loai_noi_dung not in LOAI_NOI_DUNG:
        raise SoNhinError(f"loai_noi_dung {loai_noi_dung!r} khong thuoc {LOAI_NOI_DUNG}")
    if nguoi not in NGUOI:
        raise SoNhinError(f"nguoi {nguoi!r} khong thuoc {NGUOI}")
    if muc_dich == "dat_luat" and not quyet_dinh.strip():
        raise SoNhinError("dat_luat phai ghi quyet_dinh (luat / ma gia thuyet nao bi anh huong)")
    if not folds or any(f not in FOLDS for f in folds):
        raise SoNhinError(f"fold phai trong 1..5, gap {folds}")
    if not config_sha or len(config_sha) < 8:
        raise SoNhinError("thieu config_sha (sha cau hinh / luat dang dung)")
    rows = _doc(path)
    truoc = _sha(path.read_text(encoding="utf-8").splitlines()[-1]) if rows else GOC
    da = dem(path)
    r = {"truoc": truoc, "ts": datetime.now(timezone.utc).isoformat(timespec="seconds"), "exp": exp, "fold": folds,
         "muc_dich": muc_dich, "config_sha": config_sha, "ghi_chu": ghi_chu,
         "loai_noi_dung": loai_noi_dung, "tep": list(tep), "nguoi": nguoi, "quyet_dinh": quyet_dinh}
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "a", encoding="utf-8", newline="\n") as fo:
        fo.write(json.dumps(r, ensure_ascii=False) + "\n")
    return {f: da.get(f, 0) + 1 for f in folds}


def main(argv) -> int:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="lenh", required=True)
    g = sub.add_parser("ghi")
    g.add_argument("--exp", required=True)
    g.add_argument("--fold", required=True)
    g.add_argument("--muc-dich", required=True)
    g.add_argument("--config-sha", required=True)
    g.add_argument("--ghi-chu", default="")
    g.add_argument("--loai-noi-dung", default="so_lieu")
    g.add_argument("--tep", default="")
    g.add_argument("--nguoi", default="may")
    g.add_argument("--quyet-dinh", default="")
    sub.add_parser("bao")
    a = ap.parse_args(argv)
    if a.lenh == "ghi":
        print(json.dumps(ghi(a.exp, a.fold.split(","), a.muc_dich, a.config_sha, a.ghi_chu, loai_noi_dung=a.loai_noi_dung,
                             tep=[x for x in a.tep.split(",") if x], nguoi=a.nguoi, quyet_dinh=a.quyet_dinh)))
    else:
        d = dem()
        print("so lan nhin theo fold:", " · ".join(f"fold {f}: {d.get(f, 0)}" for f in FOLDS))
    return 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:]))
