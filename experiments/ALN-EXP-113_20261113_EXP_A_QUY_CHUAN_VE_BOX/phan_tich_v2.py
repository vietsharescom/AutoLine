"""Stage 0 lô 2 (QĐ 366, ALN-347) — phân tích kết quả Andy duyệt nhanh `runs/ALN-EXP-113/verify_v2/verify_ket_qua.json`:
Đúng / Sai · đổi lớp · sửa box · công (giây / ảnh) so lô 1 · cờ NGHI NẶNG (box rộng p90 ≥ 0,35 sợi; ảnh tổng ≥ 3,6 sợi²) đúng bao nhiêu.
Chỉ đọc tệp đã lưu — 0 USD.
    python experiments/ALN-EXP-113_…/phan_tich_v2.py
"""
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
V1 = ROOT / "runs/ALN-EXP-113/verify_v1"
V2 = ROOT / "runs/ALN-EXP-113/verify_v2"


def tom(kq, goi):
    g = {d["id"]: d for r in goi["roi"] for d in r["de_xuat"]}
    ga = {r["ma"]: r for r in goi["roi"]}
    rows = []
    for ma, r in kq["roi"].items():
        for d in r["de_xuat"]:
            x = g[d["id"]]
            rows.append({"ma": ma, "qd": d["qd"], "doi_lop": bool(d.get("lop")) and d["lop"] != d["lop_may"], "sua_box": bool(d.get("box")),
                         "lop": d.get("lop") or d["lop_may"], "lop_may": d["lop_may"], "nghi": x.get("nghi_nang"),
                         "anh_nghi": ga[ma].get("anh_nghi_nang"), "so_do": x.get("so_do")})
    xet = [x for x in rows if x["qd"]]
    dung = [x for x in xet if x["qd"] == "giu"]
    giay = sum(r["active_seconds"] for r in kq["roi"].values())
    return rows, {"n": len(rows), "xet": len(xet), "chua_xet": len(rows) - len(xet), "dung": len(dung), "sai": len(xet) - len(dung),
                  "ti_le_dung": round(len(dung) / len(xet), 3) if xet else None, "doi_lop": sum(x["doi_lop"] for x in dung),
                  "sua_box": sum(x["sua_box"] for x in dung), "giay": giay, "giay_moi_anh": round(giay / len(kq["roi"]), 1),
                  "giay_moi_box_xet": round(giay / max(len(xet), 1), 1), "anh_con_sot": sum(bool(r.get("con_vet_sot")) for r in kq["roi"].values()),
                  "lop_may_to_andy": dict(Counter(f"{x['lop_may']}→{x['lop']}" for x in dung if x["doi_lop"])),
                  "lop_andy": dict(Counter(x["lop"] for x in dung))}


def main():
    k1, g1 = (json.loads((V1 / f).read_text(encoding="utf-8")) for f in ("verify_ket_qua.json", "goi_verify.json"))
    k2, g2 = (json.loads((V2 / f).read_text(encoding="utf-8")) for f in ("verify_ket_qua.json", "goi_verify.json"))
    _, s1 = tom(k1, g1)
    rows2, s2 = tom(k2, g2)
    xet = [x for x in rows2 if x["qd"]]
    co = {}
    for ten, sel in (("box_nghi_nang", lambda x: x["nghi"]), ("box_khong_co", lambda x: not x["nghi"]),
                     ("anh_nghi_nang", lambda x: x["anh_nghi"]), ("anh_khong_co", lambda x: not x["anh_nghi"])):
        v = [x for x in xet if sel(x)]
        co[ten] = {"n": len(v), "dung": sum(x["qd"] == "giu" for x in v), "ti_le_dung": round(sum(x["qd"] == "giu" for x in v) / len(v), 3) if v else None}
    out = {"lo1": s1, "lo2": s2, "co_nghi_nang_lo2": co}
    (V2 / "phan_tich_v2.json").write_text(json.dumps({**out, "hang": rows2}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(out, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
