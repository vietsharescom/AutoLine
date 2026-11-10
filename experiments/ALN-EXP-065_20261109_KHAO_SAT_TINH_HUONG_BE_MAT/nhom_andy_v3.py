"""ALN-224 / ALN-230 (Andy phiên 33) — bản khoá nhóm Andy v3 = v2 + xác nhận 5 ảnh tách khỏi deposit (New folder).

Andy: "kiểm tra lại folder này tôi lấy từ deposit … vết dơ giữa cáp hay vết mốc đen" → Claude đo (kiem_new_folder.py) đề xuất:
A2-029 · A5-004 = cảnh báo mốc / bụi · F118 · F137 = không lỗi · F079 = Andy xem → Andy: "chính xác move to abrassion F079".
Ra: nhom_andy_v3_20261110.csv (cột nhom_andy_v2 giữ nhãn v2, doi_v3). CPU, 0 USD.
"""
import csv
from collections import Counter
from pathlib import Path

EXP = Path(__file__).resolve().parent
DOI = {"F079": ("abrasion", "Andy: move to abrasion (phiên 32 cũng gọi abrasion)"),
       "A2-029": ("canh_bao_moc_bui", "Andy 'chính xác': cảnh báo mốc / bụi (không lỗi, chưa có tên lớp — ALN-209)"),
       "A5-004": ("canh_bao_moc_bui", "Andy 'chính xác': cảnh báo mốc / bụi (không lỗi, chưa có tên lớp — ALN-209)"),
       "F118": ("không_lỗi", "Andy 'chính xác': không có vết tối rõ"),
       "F137": ("không_lỗi", "Andy 'chính xác': không có vết tối rõ")}


def main():
    with open(EXP / "nhom_andy_v2_20261110.csv", encoding="utf-8-sig") as f:
        dong = list(csv.DictReader(f))
    ra = []
    for r in dong:
        v2 = r["nhom_andy"]
        v3, gc = DOI.get(r["id"], (v2, ""))
        ra.append({**r, "nhom_andy_v2": v2, "nhom_andy": v3, "doi": str(r["nhom_cu"] != v3), "doi_v3": str(v3 != v2), "ghi_chu_v3": gc})
    with open(EXP / "nhom_andy_v3_20261110.csv", "x", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(ra[0]))
        w.writeheader()
        w.writerows(ra)
    print(sum(r["doi_v3"] == "True" for r in ra), "đổi ·", Counter(r["nhom_andy"] for r in ra))


if __name__ == "__main__":
    main()
