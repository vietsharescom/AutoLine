"""Hinh tong toan du an cho so cai (Andy Tin #163): cac chang 09/10 -> 30/10 + ket qua chinh moi chang.
So lieu = bang 'Dong thoi gian du an' Phan A cua Daily Reports.md (V1, doc lai ho so). Chay: python hanh_trinh_du_an.py <out.png>"""
import sys
from datetime import date
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

# (chang, ngay bat dau, ngay ket thuc, mau, ket qua chinh)
CHANG = [
    ("0. Đề bài (3 slide James)", date(2026, 10, 9), date(2026, 10, 9), "#7f7f7f", "cold start → Stage 1 → Stage 2"),
    ("1. Dựng nền LVL", date(2026, 10, 10), date(2026, 10, 11), "#7f7f7f", "zero-shot Qwen F1 0,31 vs GPT 0,74"),
    ("2. Thử từng khâu trên Hydro", date(2026, 10, 12), date(2026, 10, 17), "#2ca02c", "Stage 2 train lại F1 0,64–0,66 ≫ zero-shot"),
    ("3. Chuyển sang LineVue", date(2026, 10, 17), date(2026, 10, 20), "#d62728", "nháp Qwen F1 ≈ 0,01 → Phase 1B KHÔNG ĐẠT"),
    ("4. Dừng Qwen, thước độc lập", date(2026, 10, 21), date(2026, 10, 24), "#d62728", "GT3: nháp chỉ tìm 21–28 % vết"),
    ("5. RF-DETR làm nguồn nháp", date(2026, 10, 25), date(2026, 10, 27), "#ff7f0e", "R@10 0,52 — nháp vẫn chưa tốt (~4 FP / ảnh)"),
    ("6. Chuẩn Hydro + đóng băng LVL", date(2026, 10, 28), date(2026, 10, 28), "#1f77b4", "7 lớp Hydro; nhãn v1.5 sai chuẩn → AutoLine"),
    ("7. AutoLine bước 0–1 (E1) + bước 5 chia gold", date(2026, 10, 29), date(2026, 10, 30), "#1f77b4", "kho 9 bộ · EDA ĐẠT · 114 cụm · thước đo + chia gold khoá"),
    ("8. AutoLine bước 2 Define class (E2) + bước 3 Hydro", date(2026, 10, 31), date(2026, 11, 2), "#1f77b4", "N1: M1 0,58 > M2 0,25 · bộ lớp linh động (QĐ 84)"),
    ("9. Khép E1 + RF-DETR trên pilot", date(2026, 11, 2), date(2026, 11, 3), "#ff7f0e", "khởi tạo Hydro > COCO · gộp GPT + RF-DETR bổ trợ"),
    ("10. Gold E3 + cổng ô 5 + QĐ 119", date(2026, 11, 3), date(2026, 11, 4), "#2ca02c", "YES có giới hạn · tự động gán nhãn cao nhất"),
]
fig, ax = plt.subplots(figsize=(14, 5.2))
for i, (ten, a, b, mau, kq) in enumerate(CHANG):
    y = len(CHANG) - 1 - i
    ax.barh(y, (b - a).days + 0.8, left=mdates.date2num(a) - 0.4, color=mau, height=0.6)
    ax.text(mdates.date2num(b) + 0.6, y, kq, va="center", fontsize=9.5, zorder=3,
            bbox=dict(facecolor="white", edgecolor="none", pad=1.5))
ax.set_yticks(range(len(CHANG)))
ax.set_yticklabels([c[0] for c in reversed(CHANG)], fontsize=10)
ax.set_xticks([mdates.date2num(date(2026, 10, d)) for d in range(9, 32, 4)] + [mdates.date2num(date(2026, 11, 4))])
ax.xaxis.set_major_formatter(mdates.DateFormatter("%d/%m"))
ax.set_xlim(mdates.date2num(date(2026, 10, 8)), mdates.date2num(date(2026, 11, 20)))
ax.axvline(mdates.date2num(date(2026, 10, 28)) - 0.5, color="#1f77b4", ls="--", lw=1)
ax.text(mdates.date2num(date(2026, 10, 28)) - 0.4, len(CHANG) - 0.45, "LVL → AutoLine", color="#1f77b4", fontsize=9)
ax.grid(axis="x", alpha=0.3)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
ax.set_title("Hành trình dự án 09/10 → 04/11/2026 (V1) — xanh lá hiệu quả · đỏ không đạt · cam chưa đủ tốt · xanh dương AutoLine", fontsize=11)
plt.tight_layout()
plt.savefig(sys.argv[1], dpi=150)
print("ok", sys.argv[1])
