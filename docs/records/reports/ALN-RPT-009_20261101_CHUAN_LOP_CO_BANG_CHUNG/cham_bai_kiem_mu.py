"""ALN-RPT-009 §4.2 (QĐ 72): cham bai kiem mu T01 theo tieu chi da chot TRUOC. Kiem sha dap an + sha luat truoc khi cham.
Dung = chon dung lop chuyen gia hoac 1 lop trong `da_nhan`; uncertain / lop khac = khong dung (van tinh vao n). KTC 95 % Wilson.
PASS: dung >= 80 % va can duoi >= 60 % va moi lop cua cap >= 5 vet · FAIL: can tren < 80 % · INCONCLUSIVE: con lai · UNRESOLVED: khong_tach.
Chay: python docs/records/reports/ALN-RPT-009_20261101_CHUAN_LOP_CO_BANG_CHUNG/cham_bai_kiem_mu.py"""
import collections
import hashlib
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
SHA_DAP = "1280d383e1002a774070457dbecac7711d0e280fe00985eeb5dec15f17509a6b"
SHA_LUAT = "cf9a68995a3d9cd083a603d78c414ddce622fd331802ea0bbfd7a35901fae765"
Z = 1.959964


def wilson(k, n):
    if not n:
        return None, None
    p = k / n
    c = (p + Z * Z / (2 * n)) / (1 + Z * Z / n)
    h = Z / (1 + Z * Z / n) * math.sqrt(p * (1 - p) / n + Z * Z / (4 * n * n))
    return max(0.0, c - h), min(1.0, c + h)


def ket_qua(k, n, so_lop, khong_tach):
    if khong_tach:
        return "UNRESOLVED"
    lo, hi = wilson(k, n)
    if n and k / n >= 0.80 and lo >= 0.60 and min(so_lop) >= 5:
        return "PASS"
    if hi is not None and hi < 0.80:
        return "FAIL"
    return "INCONCLUSIVE"


def main():
    pd, pl = HERE / "bai_kiem_mu_T01/dap_an_T01.json", HERE / "luat_H01_H04_v1.json"
    assert hashlib.sha256(pd.read_bytes()).hexdigest() == SHA_DAP, "dap an T01 bi sua"
    assert hashlib.sha256(pl.read_bytes()).hexdigest() == SHA_LUAT, "luat v1 bi sua"
    dap = json.loads(pd.read_text(encoding="utf-8"))["bai"]
    luat = json.loads(pl.read_text(encoding="utf-8"))["luat"]
    lam = {r["q"]: r["lop"] for r in json.loads((HERE / "bai_lam_andy_T01.json").read_text(encoding="utf-8"))["bai"]}
    cau = []
    for i, d in enumerate(dap):
        tl = lam.get(i, "")
        cau.append({"q": i, "cau": i + 1, "nhom": d["nhom"], "lop": d["lop"], "muc": d["muc"], "da_nhan": d["da_nhan"], "tra_loi": tl,
                    "dung": tl == d["lop"] or tl in d["da_nhan"]})
    cap = []
    for x in luat:
        a, b = [s.strip() for s in x["cap"].split("|")]
        rs = [c for c in cau if c["lop"] in (a, b)]
        k, n = sum(c["dung"] for c in rs), len(rs)
        lo, hi = wilson(k, n)
        so = [sum(c["lop"] == l for c in rs) for l in (a, b)]
        cap.append({"ma": x["ma"], "cap": f"{a} | {b}", "n": n, "dung": k, "ti_le": k / n if n else None, "ktc95": [lo, hi],
                    "so_vet_moi_lop": dict(zip((a, b), so)), "ket_qua": ket_qua(k, n, so, x["khong_tach"])})
    lop = {}
    for l in sorted({c["lop"] for c in cau}):
        rs = [c for c in cau if c["lop"] == l]
        lop[l] = {"n": len(rs), "dung": sum(c["dung"] for c in rs), "uncertain": sum(c["tra_loi"] == "uncertain" for c in rs)}
    nham = collections.Counter((c["lop"], c["tra_loi"]) for c in cau if not c["dung"])
    kq = {"ma": "T01", "sha_dap_an": SHA_DAP, "sha_luat": SHA_LUAT, "tong": {"n": len(cau), "dung": sum(c["dung"] for c in cau)},
          "theo_cap": cap, "theo_lop": lop, "nham": [{"that": a, "chon": b, "so": n} for (a, b), n in sorted(nham.items())], "cau": cau}
    (HERE / "ket_qua_T01.json").write_text(json.dumps(kq, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    for c in cap:
        print(c["ma"], c["cap"], f"{c['dung']}/{c['n']}", c["ktc95"], c["so_vet_moi_lop"], c["ket_qua"])
    print("theo lop", lop)
    print("nham", kq["nham"])
    print("tong", kq["tong"])


if __name__ == "__main__":
    main()
