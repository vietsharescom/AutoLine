"""ALN-230 / QĐ 220 (Andy phiên 33) — tạo bản khoá nhóm Andy v2 từ v1 (bản ĐÃ COMMIT ở git HEAD, không đọc thư mục sống).

Andy: welded strand = kim loại CHẢY (đứt đoạn / dính / rỗ); overheat sém đen / biến dạng bề mặt chưa chảy = deposit.
Andy tách cat_chuan/welded_strand/real welded/ (A3-084 · A4-014 · A6-013 · A6-014) = welded strand thật;
"còn các hình còn lại bên trong folder này là deposit" → 32 ảnh còn lại trong welded_strand (gồm F079) → deposit.
Ra: nhom_andy_v2_20261110.csv (cột nhom_andy_v1 giữ nhãn cũ, doi_v2 = đổi ở v2). CPU, 0 USD.
"""
import csv
import io
import subprocess
from pathlib import Path

EXP = Path(__file__).resolve().parent
ROOT = EXP.parents[1]
V1 = "experiments/ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT/nhom_andy_v1_20261109.csv"
THAT = {"A3-084", "A4-014", "A6-013", "A6-014"}


def main():
    txt = subprocess.run(["git", "show", f"HEAD:{V1}"], cwd=ROOT, capture_output=True, check=True).stdout.decode("utf-8-sig")
    dong = list(csv.DictReader(io.StringIO(txt)))
    ra, doi = [], 0
    for r in dong:
        v1 = r["nhom_andy"]
        v2 = v1
        if v1 == "welded_strand":
            v2 = "welded_strand" if r["id"] in THAT else "deposit"
        doi += v2 != v1
        ra.append({**r, "nhom_andy_v1": v1, "nhom_andy": v2, "doi": str(r["nhom_cu"] != v2), "doi_v2": str(v2 != v1),
                   "ghi_chu_v2": ("QĐ 220: welded thật (Andy real welded)" if r["id"] in THAT else
                                  "QĐ 220: overheat chưa chảy → deposit" + (" · ⚠️ phiên 32 Andy gọi F079 là ví dụ abrasion" if r["id"] == "F079" else ""))
                                 if v1 == "welded_strand" else ""})
    out = EXP / "nhom_andy_v2_20261110.csv"
    with open(out, "x", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(ra[0]))
        w.writeheader()
        w.writerows(ra)
    from collections import Counter
    print(out.name, len(ra), "dòng · đổi", doi, "·", Counter(r["nhom_andy"] for r in ra))


if __name__ == "__main__":
    main()
