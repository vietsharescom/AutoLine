"""Sơ đồ thiết kế kết hợp LineVue + Hydro — tiêu chuẩn 2 tầng · LineVue làm trước, Hydro sau (Andy Tin #2486 / #2487; QĐ 324 / 374 / 380).
Đề xuất định hướng — chưa là QĐ (giai đoạn 2 do Andy mở)."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch  # noqa: E402

OUT = Path(__file__).resolve().parents[1] / "figs" / "ket_hop_linevue_hydro.png"
HY, LV, CH, XAM, DO = "#6a1b9a", "#1565c0", "#2e7d32", "#616161", "#c62828"

fig, a = plt.subplots(figsize=(18, 11.5))
a.set_xlim(0, 100)
a.set_ylim(0, 100)
a.axis("off")
fig.suptitle("Thiết kế kết hợp LineVue + Hydro — tiêu chuẩn 2 tầng", fontsize=21, fontweight="bold", y=0.985)


def hop(x, y, w, h, mau, tieu_de, noi_dung, fc="white", co=12.5, cn=10.6):
    a.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.5,rounding_size=1.6", fc=fc, ec=mau, lw=2.6))
    a.text(x + w / 2, y + h - 3.2, tieu_de, ha="center", va="center", fontsize=co, fontweight="bold", color=mau)
    a.text(x + w / 2, y + (h - 6) / 2, noi_dung, ha="center", va="center", fontsize=cn, linespacing=1.45)


def ten(x0, y0, x1, y1, mau="#444", nhan="", dx=0, dy=1.6):
    a.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle="-|>", mutation_scale=22, color=mau, lw=2.2))
    if nhan:
        a.text((x0 + x1) / 2 + dx, (y0 + y1) / 2 + dy, nhan, ha="center", fontsize=9.8, color=mau, style="italic")


# nguồn
hop(1, 64, 27, 26, HY, "HYDRO — nhãn chuyên gia",
    "3.864 box · 976 mask · 7 lớp\n+ lớp hiếm: crushed · broken\nbent · spaced · welded\n\nMẠNH: định nghĩa LỖI GÌ\nYẾU: không có ảnh good,\nkhông phải khách", fc="#f6f0fa")
hop(72, 64, 27, 26, LV, "LINEVUE — dữ liệu khách",
    "590 good · 327 anomaly\n+ Andy xác nhận từng box\n3 lớp chính + OTHER\n\nMẠNH: MỨC KHÁCH CHẤP NHẬN\nYẾU: ít anomaly,\nít lớp hiếm", fc="#eef4fc")
# tầng
hop(33, 72, 34, 18, HY, "TẦNG 1 · LÀ LỖI GÌ (nhận dạng)",
    "Cây lớp chung AutoLine 8 lớp + OTHER (QĐ 324)\nđịnh nghĩa hình dạng · gọi lớp (máy 0,744 > GPT 0,567)\n✔ đã có — dùng làm thư viện", fc="#f6f0fa", cn=10.2)
hop(33, 46, 34, 20, LV, "TẦNG 2 · KHÁCH CÓ CHẤP NHẬN? (mức độ)",
    "Ngưỡng theo KHÁCH × LỚP × CÁP (A / B / C)\nđo theo sợi: rộng · dài · diện tích · độ sáng\nluật 3 vùng: chấp nhận │ người quyết │ lỗi\n✚ ĐANG XÂY — James hiệu chỉnh chính thức", fc="#eef4fc", cn=10.2)
ten(28.5, 80, 32.5, 80, HY, "định nghĩa lỗi", dy=1.8)
ten(71.5, 74, 67.5, 60, LV, "good / anomaly", dx=3, dy=2.5)
ten(50, 71.5, 50, 66.6, "#444")
# luồng vận hành
hop(1, 25, 98, 15, CH, "LUỒNG VẬN HÀNH (dùng chung mọi nguồn)",
    "Ảnh cáp  →  hồ sơ cáp (px / sợi)  →  RF-DETR tìm vết  →  đo đặc tính  →  TẦNG 1 gọi lớp  →  TẦNG 2 mức chấp nhận  →  người xác nhận  →  nhãn  →  train lại",
    fc="#f1f8f2", cn=11.2)
ten(50, 45.5, 50, 40.6, CH)
# lộ trình
GD = [(1, LV, "① GIAI ĐOẠN 1 · LINEVUE (đang làm · QĐ 374)", "hoàn thiện TẦNG 2 theo cáp\n+ nghiệm thu trên video cáp mới (T45)", "#eef4fc"),
      (35, HY, "② GIAI ĐOẠN 2 · HYDRO (sau)", "đưa Hydro vào TẦNG 1: lớp hiếm,\ntrain tìm vết chung · chấm bỏ-1-cáp", "#f6f0fa"),
      (69, XAM, "③ KHÁCH MỚI", "chỉ cần thêm TẦNG 2 của khách\n(good / anomaly của họ) · TẦNG 1 dùng lại", "#f4f4f4")]
for x, mau, t, s, fc in GD:
    hop(x, 3, 30, 15, mau, t, s, fc=fc, co=11.5, cn=10.2)
ten(31.3, 10.5, 34.7, 10.5, "#444")
ten(65.3, 10.5, 68.7, 10.5, "#444")
a.text(50, 20.6, "LỘ TRÌNH — LineVue làm trước, Hydro sau", ha="center", fontsize=13, fontweight="bold", color="#333")
fig.text(0.01, 0.005, "Hydro trả lời 'lỗi gì' · LineVue trả lời 'khách có chấp nhận không'. Đề xuất định hướng — QĐ 374 giữ nguyên; giai đoạn 2 do Andy mở. "
         "Nguồn: QĐ 324 · 374 · 376 · 380 · EXP-137 · EXP-140 · T50.", fontsize=9.5, color="#555")
OUT.parent.mkdir(parents=True, exist_ok=True)
plt.savefig(OUT, dpi=125, bbox_inches="tight")
print(OUT)
