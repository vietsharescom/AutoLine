#!/usr/bin/env python3
"""N4 — nhật ký đọc nguồn + gate G2 độ phủ (RPT-056 §E / §F.3 · GĐ 2 · ALN-369 · QĐ 394).

Hook PostToolUse (Read | Grep | Glob) gọi không đối số: ghi 1 dòng vào runs/_phien/da_doc.jsonl (tệp đã MỞ bằng Read;
Grep / Glob ghi mẫu tìm). Bài học khảo sát xước (CA-057): không biết Claude đã đọc ~8 / 200+ nguồn cho tới khi tự kể.

Khảo sát (/khao-sat) dùng:
  python scripts/nhat_ky_doc.py --bat-dau runs/kiem_ke/<lop>.json [--bao-cao <README.md|nb.ipynb>]
                                                                    # đánh dấu khảo sát đang làm → cổng Stop (N7) bật
  python scripts/nhat_ky_doc.py --phu                               # G2: nguồn hạng đầu đã mở / chưa mở
                                                                    # G2b: mọi kho dữ liệu có box của lớp được nhắc trong báo cáo
  python scripts/nhat_ky_doc.py --ket-thuc [--ly-do "…"]            # đóng khảo sát (G2 chưa đạt thì phải ghi lý do)
Giới hạn (ghi thật): MỞ ≠ HIỂU; đọc qua PowerShell / Bash (Get-Content, sed) không được ghi.
"""
from __future__ import annotations

import datetime as dt
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NHAT_KY = ROOT / "runs/_phien/da_doc.jsonl"
DANG_LAM = ROOT / "runs/_phien/khao_sat_dang_lam.json"
TOI_DA_HANG_DAU = 30


def _rel(p: str) -> str:
    try:
        return str(Path(p).resolve().relative_to(ROOT.resolve())).replace("\\", "/")
    except (ValueError, OSError):
        return str(p).replace("\\", "/")


def ghi(tool: str, inp: dict, f: Path = None) -> None:
    f = f or NHAT_KY
    d = {"luc": dt.datetime.now().isoformat(timespec="seconds"), "tool": tool}
    if tool == "Read":
        d["tep"] = _rel(inp.get("file_path") or "")
    else:
        d["mau"] = str(inp.get("pattern") or "")[:120]
        if inp.get("path"):
            d["noi"] = _rel(inp["path"])
    f.parent.mkdir(parents=True, exist_ok=True)
    with open(f, "a", encoding="utf-8") as g:
        g.write(json.dumps(d, ensure_ascii=False) + "\n")


def da_mo(tu: str | None = None, f: Path = None) -> set:
    f = f or NHAT_KY
    if not f.exists():
        return set()
    ra = set()
    for l in f.read_text(encoding="utf-8").splitlines():
        try:
            d = json.loads(l)
        except ValueError:
            continue
        if d.get("tool") == "Read" and d.get("tep") and (tu is None or d["luc"] >= tu):
            ra.add(d["tep"])
    return ra


def hang_dau(kk: dict) -> list[str]:
    """Nguồn PHẢI mở (khao_sat.md bước 3): bảng method điểm phụ cao nhất (nếu > 0) — không thì 10 nguồn nhắc nhiều nhất —
    + mọi nguồn DONE / APPROVED trong top đó; trần 30 để gate không thành 'đọc mãi' (đối trọng RPT-056 §H.7)."""
    met = [m for m in kk.get("method") or [] if m.get("tep")]
    if not met:
        return []
    mx = max(int(m.get("diem_phu") or 0) for m in met)
    if mx > 0:
        chon = [m for m in met if int(m.get("diem_phu") or 0) == mx]
    else:
        chon = sorted(met, key=lambda m: -int(m.get("so_lan_nhac") or 0))[:10]
    return [m["tep"] for m in chon][:TOI_DA_HANG_DAU]


def phu_nguon(kk: dict, tu: str | None = None, f: Path = None) -> dict:
    can = hang_dau(kk)
    mo = da_mo(tu, f)
    chua = [t for t in can if t not in mo]
    n = len(can)
    return {"hang_dau": n, "da_mo": n - len(chua), "chua_mo": chua, "ti_le": (n - len(chua)) / n if n else 1.0,
            "dat": not chua}


def phu_kho(kk: dict, bao_cao: str | None) -> dict:
    """G2b — độ phủ KHO DỮ LIỆU (ALN-372 P2, Andy Tin #2609). G2 chỉ đo nguồn văn bản; khảo sát xước v1 bỏ sót kho nhãn
    X113V1 / V2 (CA-057) mà G2 không bắt được. Luật: mọi kho có box của lớp (kiem_ke `material_so_box`) phải được NHẮC
    trong báo cáo / notebook — dùng, hoặc loại kèm lý do. Máy chỉ kiểm có nhắc tên (không kiểm lý do đúng hay sai)."""
    kho = sorted({str(r.get("kho")) for r in kk.get("material_so_box") or [] if r.get("kho")})
    if not kho:
        return {"kho_can": [], "kho_chua_nhac": [], "dat_kho": True}
    chua = [k for k in kho if not (bao_cao and re.search(rf"\b{re.escape(k)}\b", bao_cao))]
    return {"kho_can": kho, "kho_chua_nhac": chua, "dat_kho": not chua}


def trang_thai(f_dang_lam: Path = None, f_nk: Path = None) -> dict | None:
    f_dang_lam = f_dang_lam or DANG_LAM
    if not f_dang_lam.exists():
        return None
    s = json.loads(f_dang_lam.read_text(encoding="utf-8"))
    kk = json.loads((ROOT / s["kiem_ke"]).read_text(encoding="utf-8"))
    bc = ROOT / s["bao_cao"] if s.get("bao_cao") else None
    pn = phu_nguon(kk, s["tu"], f_nk)
    pk = phu_kho(kk, bc.read_text(encoding="utf-8") if bc and bc.exists() else None)
    return {**s, **pn, **pk, "dat_nguon": pn["dat"], "dat": pn["dat"] and pk["dat_kho"]}


def main(argv: list[str]) -> int:
    if "--bat-dau" in argv:
        kk = argv[argv.index("--bat-dau") + 1]
        s = {"kiem_ke": _rel(kk), "tu": dt.datetime.now().isoformat(timespec="seconds")}
        if "--bao-cao" in argv:                     # báo cáo / notebook kết luận → cổng Stop chạy kiem_trich_dan (G3)
            s["bao_cao"] = _rel(argv[argv.index("--bao-cao") + 1])
        DANG_LAM.parent.mkdir(parents=True, exist_ok=True)
        DANG_LAM.write_text(json.dumps(s, ensure_ascii=False), encoding="utf-8")
        print(f"khảo sát bắt đầu — nguồn: {kk}")
        argv = ["--phu"]
    if "--phu" in argv or "--ket-thuc" in argv:
        sys.stdout.reconfigure(encoding="utf-8")
        t = trang_thai()
        if t is None:
            print("không có khảo sát đang làm (runs/_phien/khao_sat_dang_lam.json)")
            return 0
        print(f"G2 ĐỘ PHỦ NGUỒN: {t['da_mo']} / {t['hang_dau']} nguồn hạng đầu đã mở ({t['ti_le']:.0%}) — "
              f"{'ĐẠT' if t['dat_nguon'] else 'CHƯA ĐẠT'}")
        for x in t["chua_mo"]:
            print(f"  chưa mở: {x}")
        n = len(t["kho_can"])
        print(f"G2b ĐỘ PHỦ KHO DỮ LIỆU: {n - len(t['kho_chua_nhac'])} / {n} kho có box của lớp được nhắc trong báo cáo — "
              f"{'ĐẠT' if t['dat_kho'] else 'CHƯA ĐẠT'}" + ("" if t.get("bao_cao") else " (chưa khai --bao-cao)"))
        for x in t["kho_chua_nhac"]:
            print(f"  chưa nhắc kho: {x} (dùng, hoặc ghi lý do loại)")
        if "--ket-thuc" in argv:
            ly_do = argv[argv.index("--ly-do") + 1] if "--ly-do" in argv else ""
            if not t["dat"] and not ly_do:
                print("KHÔNG ĐÓNG: G2 / G2b chưa đạt — mở nốt nguồn, nhắc đủ kho dữ liệu, hoặc ghi --ly-do \"…\"")
                return 1
            DANG_LAM.unlink()
            print("đã đóng khảo sát" + (f" — lý do bỏ nguồn: {ly_do}" if ly_do else ""))
        return 0
    try:                                            # hook PostToolUse
        raw = sys.stdin.buffer.read().decode("utf-8", errors="replace")
        d = json.loads(raw) if raw.strip() else {}
        if d.get("tool_name") in ("Read", "Grep", "Glob"):
            ghi(d["tool_name"], d.get("tool_input") or {})
    except Exception:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
