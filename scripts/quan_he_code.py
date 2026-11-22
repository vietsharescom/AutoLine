#!/usr/bin/env python3
"""N5 — quan hệ code (RPT-056 §F.3 · GĐ 2 · ALN-369 · QĐ 394). Tìm mắt xích KHÔNG mang tên đối tượng (bài học khảo sát xước:
top-k · gộp vết dài · soi_px · lop_sau_chan không chứa chữ "scratch" nên kiem_ke theo từ khoá không thấy).

    python scripts/quan_he_code.py LONG_SCRATCH vung_ba do_vet_v4 [--sau 2] [--json out.json]

Nút: mỗi hàm + thân module trong scripts/ · src/ · experiments/ (AST) và mỗi tệp configs/*.yaml.
Quan hệ một nút mang theo: tên hàm · hàm nó gọi · khoá chuỗi nó đọc (cf["gop_vet_dai"]) · TÊN TỆP nó đọc / ghi (nhap.json,
stage1_nhap.yaml) · hàm cùng tệp mã (nút hàm) · khoá YAML (nút yaml). Hai nút liên quan khi chung một mục trên.
Vòng v: nút chạm từ khoá vòng trước → ứng viên mắt xích; điểm = số nút chạm × IDF (bỏ từ quá phổ biến) → giữ top.
GIỚI HẠN (ghi thật): không thấy quan hệ động (tên ghép chuỗi, importlib theo đường dẫn, getattr) → có thể sót; điểm cao
không chứng minh đúng nghĩa — Claude phải mở tệp đọc mắt xích trước khi kết luận.
"""
from __future__ import annotations

import argparse
import ast
import json
import math
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
THU_MUC = ("scripts", "src")          # code đang chạy; --exp thêm experiments/ (lịch sử thí nghiệm)


def ten_lop(root: Path = None) -> set:
    """Mã lớp trong cây lớp = 'đồng loại' của hạt giống lớp (vd LONG_SCRATCH ↔ DEPOSIT): báo riêng, không lan tiếp —
    nếu không, mọi bảng liệt kê lớp sẽ ngập kết quả."""
    import yaml
    try:
        d = yaml.safe_load(((root or ROOT) / "configs/taxonomy/canonical_classes_v0.1.yaml").read_text(encoding="utf-8"))
        return {n["id"] for n in d.get("nodes") or [] if isinstance(n, dict) and n.get("id")}
    except Exception:  # noqa: BLE001
        return set()
ID = re.compile(r"^[A-Za-z_][A-Za-z0-9_]{2,40}$")
TEP = re.compile(r"([\w\-]+\.(?:json|jsonl|yaml|yml|xlsx|csv|png|html|npz|pt|pth))$")
CHUNG = {"self", "cls", "main", "__main__", "__name__", "__file__", "ROOT", "print", "args", "kwargs", "utf-8"}


class Nut:
    __slots__ = ("ten", "tep", "dong", "loai", "goi", "khoa", "tep_ref", "dung")

    def __init__(self, ten, tep, dong, loai):
        self.ten, self.tep, self.dong, self.loai = ten, tep, dong, loai
        self.goi, self.khoa, self.tep_ref, self.dung = set(), set(), set(), set()

    def tat_ca(self) -> set:
        return self.goi | self.khoa | self.tep_ref | self.dung | {self.ten}

    def noi(self) -> str:
        return f"{self.tep}:{self.dong}" + (f" {self.ten}" if self.loai == "ham" else "")


def _gom(n: Nut, cay: ast.AST) -> None:
    for x in ast.walk(cay):
        if isinstance(x, ast.Call):
            f = x.func
            n.goi.add(f.id if isinstance(f, ast.Name) else f.attr if isinstance(f, ast.Attribute) else "")
        elif isinstance(x, ast.Name):
            n.dung.add(x.id)
        elif isinstance(x, ast.Attribute):
            n.dung.add(x.attr)
        elif isinstance(x, ast.keyword) and x.arg:
            n.dung.add(x.arg)
        elif isinstance(x, ast.Constant) and isinstance(x.value, str):
            v = x.value.strip()
            if ID.match(v):
                n.khoa.add(v)
            else:
                m = TEP.search(v.replace("\\", "/"))
                if m and "{" not in m.group(1):
                    n.tep_ref.add(m.group(1))
        elif isinstance(x, ast.JoinedStr):            # f"{lo}/nhap.json" → đuôi tên tệp hằng
            for p in x.values:
                if isinstance(p, ast.Constant) and isinstance(p.value, str):
                    m = TEP.search(p.value.replace("\\", "/"))
                    if m:
                        n.tep_ref.add(m.group(1))
    for s in (n.goi, n.khoa, n.dung):
        s.difference_update(CHUNG | {""})


def chi_muc(root: Path = ROOT, exp: bool = False) -> list[Nut]:
    ra = []
    for d in THU_MUC + (("experiments",) if exp else ()):
        for p in sorted((root / d).rglob("*.py")):
            rel = str(p.relative_to(root)).replace("\\", "/")
            try:
                cay = ast.parse(p.read_text(encoding="utf-8", errors="replace"))
            except SyntaxError:
                continue
            mod = Nut(p.stem, rel, 1, "module")
            for x in cay.body:
                if not isinstance(x, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                    _gom(mod, x)
            ham = [x for x in ast.walk(cay) if isinstance(x, (ast.FunctionDef, ast.AsyncFunctionDef))]
            ten_ham = {x.name for x in ham}
            ra.append(mod)
            for x in ham:
                n = Nut(x.name, rel, x.lineno, "ham")
                _gom(n, x)
                if len(ten_ham) <= 40:                 # cùng tệp mã (module nhỏ / vừa) = cùng bộ phận
                    n.dung |= ten_ham - {x.name}
                ra.append(n)
    import yaml
    for p in sorted((root / "configs").rglob("*.yaml")):
        rel = str(p.relative_to(root)).replace("\\", "/")
        try:
            d = yaml.safe_load(p.read_text(encoding="utf-8"))
        except Exception:  # noqa: BLE001
            continue
        n = Nut(p.name, rel, 0, "yaml")
        n.tep_ref.add(p.name)
        stack = [d]
        while stack:
            y = stack.pop()
            if isinstance(y, dict):
                for kk, vv in y.items():
                    if ID.match(str(kk)):
                        n.khoa.add(str(kk))
                    stack.append(vv)
            elif isinstance(y, list):
                stack.extend(y)
            elif isinstance(y, str):
                if ID.match(y):
                    n.dung.add(y)                   # giá trị (vd tên lớp) — để chạm, không thành mắt xích
                elif (m := TEP.search(y.replace("\\", "/"))):
                    n.tep_ref.add(m.group(1))
        ra.append(n)
    return ra


def _ung_vien(n: Nut) -> set:
    if n.loai == "yaml":
        return n.khoa | n.tep_ref
    return ({n.ten} if n.loai == "ham" else set()) | n.goi | n.khoa | n.tep_ref | (n.dung if n.loai == "ham" else set())


def tim(hat: list[str], sau: int = 2, nuts: list[Nut] = None, exp: bool = False, moi_nut: int = 12, toi_da_nut: int = 100) -> dict:
    # toi_da_nut 40 → 60 (phiên 68): thêm 4 nút chạm LONG_SCRATCH (luat_anh / cvat_luat_anh) đẩy mắt xích top_k ra ngoài trần 40
    # toi_da_nut 60 → 80 (phiên 71): script thử spec phiên 70–71 (hinh_*_10_mau) thêm nút vòng 2 → top_k lại rơi khỏi trần 60
    # toi_da_nut 80 → 100 (phiên 71, Tin #2828): configs/deposit_v0.yaml sửa cú pháp → lần đầu đọc được, thêm nút → top_k rơi khỏi trần 80
    """Vòng v: nút chạm biên (hạt giống, rồi tên hàm / tên tệp của vòng trước) → mỗi nút liệt kê mắt xích ĐẶC THÙ nhất của
    nó (ít nút khác dùng nhất). Lan tiếp chỉ theo tên hàm + tên tệp (luồng gọi / luồng dữ liệu), không theo khoá chung —
    xếp hạng toàn cục làm khoá chỉ có ở 1 nút (top_k trong stage1_nhap.yaml) thua từ chung, nên báo theo nút."""
    nuts = nuts if nuts is not None else chi_muc(exp=exp)
    N = len(nuts)
    df = Counter(t for n in nuts for t in n.tat_ca())
    tran_df = max(10, int(0.02 * N))               # từ có mặt ở > 2 % nút = quá chung, bỏ (trừ tên tệp)
    lop = ten_lop()
    ham = {n.ten for n in nuts if n.loai == "ham"}
    dong_loai = sorted({t for n in nuts if n.tat_ca() & set(hat) for t in n.tat_ca() & lop} - set(hat))
    bien, da_lan, da_nut, ra_nut, moc = set(hat), set(hat), set(), [], {}
    for v in range(1, sau + 1):
        cham = sorted(((n, len(n.tat_ca() & bien)) for n in nuts if id(n) not in da_nut and n.tat_ca() & bien),
                      key=lambda x: (-x[1], x[0].tep, x[0].dong))[:toi_da_nut]
        ke = set()
        for n, k in cham:
            da_nut.add(id(n))
            ung = [m for m in _ung_vien(n) if m not in hat and m not in lop and m not in CHUNG and len(m) >= 4
                   and (df[m] <= tran_df or "." in m)]
            ung.sort(key=lambda m: (df[m], m))
            gioi_han = moi_nut * (3 if n.loai == "yaml" else 1)   # tệp cấu hình = cả một bước → in đủ khoá hơn
            top = ([n.ten] if n.loai == "ham" and n.ten not in hat else []) + [m for m in ung if m != n.ten][:gioi_han]
            ra_nut.append({"vong": v, "noi": n.noi(), "loai": n.loai, "cham": sorted(n.tat_ca() & bien)[:4], "moc": top})
            for m in top:
                moc.setdefault(m, v)
            ke |= {m for m in top if "." in m or m in ham}
        bien = ke - da_lan
        da_lan |= bien
        if not bien:
            break
    return {"hat": hat, "so_nut_chi_muc": N, "dong_loai": dong_loai, "nut": ra_nut,
            "moc": [{"moc": m, "vong": v, "so_nut_dung": df[m]} for m, v in sorted(moc.items(), key=lambda kv: (kv[1], df[kv[0]]))]}


def co_moc(r: dict, ten: str) -> bool:
    return any(m["moc"] == ten or m["moc"].strip("_") == ten for m in r["moc"])


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("hat", nargs="+")
    ap.add_argument("--sau", type=int, default=2)
    ap.add_argument("--json")
    ap.add_argument("--exp", action="store_true", help="gồm code thí nghiệm experiments/")
    a = ap.parse_args(argv)
    sys.stdout.reconfigure(encoding="utf-8")
    r = tim(a.hat, a.sau, exp=a.exp)
    print(f"QUAN HỆ CODE từ {a.hat} — chỉ mục {r['so_nut_chi_muc']} nút · {len(r['nut'])} nút chạm · {len(r['moc'])} mắt xích "
          "(mở tệp đọc trước khi kết luận)")
    if r["dong_loai"]:
        print(f"  đồng loại (lớp cùng bảng, không lan): {', '.join(r['dong_loai'])}")
    for x in r["nut"]:
        print(f"  v{x['vong']} {x['noi']}  (chạm {', '.join(x['cham'])}) → {', '.join(x['moc'])}")
    if a.json:
        Path(a.json).parent.mkdir(parents=True, exist_ok=True)
        Path(a.json).write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
