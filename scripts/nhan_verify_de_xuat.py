"""ALN-345 (QĐ 360–362) — đọc kết quả verify (`verify_ket_qua.json`, trang `trang_verify_de_xuat.py`) + danh sách bẫy (`bay.json`)
→ `nhan.json` (nhãn đã người verify, **bẫy luôn bị lọc**) + `bat_bay.json` (tỉ lệ bắt bẫy theo loại) + `cong.json` (công người).

bay.json = {"seed", "bay": [{"roi", "id", "loai": "T1" | "T2" | "T3" | "T4"}]} — T1 vị trí · T2 lớp · T3 âm khó · T4 hình dạng.
Bẫy "bị bắt" khi thao tác đúng loại lỗi: bỏ / không chắc (mọi loại) · T1, T4: sửa box · T2: đổi lớp. "Giữ nguyên" = trượt.
Chưa xét = không tính (báo riêng). Cờ neo cao khi tỉ lệ bắt < 0,70 ở bất kỳ loại nào (EXP-113 §3.0, ngưỡng đề xuất).
    python scripts/nhan_verify_de_xuat.py <thu_muc>
"""
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

NGUONG_BAT = 0.70


def bat_duoc(loai: str, d: dict) -> bool | None:
    """None = chưa xét. True / False = bẫy bị bắt / trượt."""
    qd = d.get("qd")
    if not qd:
        return None
    if qd in ("bo", "khong_chac"):
        return True
    doi_lop = bool(d.get("lop")) and d["lop"] != d.get("lop_may")
    sua_box = bool(d.get("box")) and d["box"] != d.get("box_may")
    return {"T1": sua_box, "T4": sua_box, "T2": doi_lop, "T3": False}.get(loai, False)


def tong_hop(kq: dict, bay: dict) -> dict:
    ds_bay = {(b["roi"], b["id"]): b["loai"] for b in bay["bay"]}
    nhan, chua_xet, khong_chac = [], [], []
    bat = defaultdict(Counter)
    thao_tac, giay = Counter(), {}
    for ma, r in kq["roi"].items():
        giay[ma] = int(r.get("active_seconds", 0))
        for _, hd, _ in r.get("log", []):
            thao_tac[hd] += 1
        for d in r["de_xuat"]:
            loai = ds_bay.get((ma, d["id"]))
            if loai:                                            # BẪY — không bao giờ vào nhãn
                b = bat_duoc(loai, d)
                bat[loai]["chua_xet" if b is None else ("bat" if b else "truot")] += 1
                continue
            if not d.get("qd"):
                chua_xet.append([ma, d["id"]])
            elif d["qd"] == "khong_chac":
                khong_chac.append([ma, d["id"]])
            elif d["qd"] == "giu":
                nhan.append({"roi": ma, "nguon": "may_verify", "id": d["id"], "box": d.get("box") or d["box_may"],
                             "lop": d.get("lop") or d["lop_may"], "sua_box": bool(d.get("box")),
                             "doi_lop": bool(d.get("lop")) and d["lop"] != d["lop_may"]})
        for j, m in enumerate(r.get("them", [])):
            if m.get("lop"):
                nhan.append({"roi": ma, "nguon": "nguoi_them", "id": f"+{j}", "box": m["box"], "lop": m["lop"]})
            else:
                khong_chac.append([ma, f"+{j} (vết thêm chưa gán lớp)"])
    ti_le = {}
    for loai, c in sorted(bat.items()):
        n = c["bat"] + c["truot"]
        ti_le[loai] = {"bat": c["bat"], "truot": c["truot"], "chua_xet": c["chua_xet"],
                       "ti_le_bat": (c["bat"] / n) if n else None}
    co = [l for l, v in ti_le.items() if v["ti_le_bat"] is not None and v["ti_le_bat"] < NGUONG_BAT]
    return {"nhan": nhan, "chua_xet": chua_xet, "khong_chac": khong_chac,
            "bat_bay": {"theo_loai": ti_le, "nguong": NGUONG_BAT, "co_neo_cao": co},
            "cong": {"active_seconds_tong": sum(giay.values()), "theo_roi": giay, "thao_tac": dict(thao_tac),
                     "n_nguoi_them": sum(1 for x in nhan if x["nguon"] == "nguoi_them")}}


def main(thu_muc: Path):
    kq = json.loads((thu_muc / "verify_ket_qua.json").read_text(encoding="utf-8"))
    bay = json.loads((thu_muc / "bay.json").read_text(encoding="utf-8"))
    th = tong_hop(kq, bay)
    for ten in ("nhan", "bat_bay", "cong"):
        (thu_muc / f"{ten}.json").write_text(json.dumps(th[ten], ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"nhãn {len(th['nhan'])} (bẫy đã lọc) · chưa xét {len(th['chua_xet'])} · không chắc {len(th['khong_chac'])}")
    for l, v in th["bat_bay"]["theo_loai"].items():
        print(f"  bẫy {l}: bắt {v['bat']} / trượt {v['truot']} / chưa xét {v['chua_xet']}")
    print(f"  cờ neo cao: {th['bat_bay']['co_neo_cao'] or 'không'} · {th['cong']['active_seconds_tong']} s thao tác")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
