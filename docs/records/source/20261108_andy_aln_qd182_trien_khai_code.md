# Andy 2026-11-08 — QĐ 182: duyệt EXP-047 v0.6 · triển khai code ngay (046A · EXP-047 · ALN-197)

Nguồn: chat phiên AutoLine 29 (giờ Andy UTC−5, 08/11), hàng đợi phiên 29 #11–#12.

Bối cảnh: [ALN-EXP-047](../../../experiments/ALN-EXP-047_20261108_NGUONG_NHIN_DEN_ABRASION_SCRATCH/README.md) v0.6 DRAFT (QĐ 181: "không code ng.py cho đến khi thiết kế v0.6 được cross-check"). [EXP-046](../../../experiments/ALN-EXP-046_20261108_GOP_U2_VA_GOP_XIEN/README.md) v0.6 APPROVED (QĐ 178 / 179). Class Card REF-017 v0.2 + REF-016 v1.4 APPROVED (QĐ 175 / 180).

Lời Andy (nguyên văn, theo thứ tự):
- **"andy duyệt chạy tiếp là fid và cho kế hoạch list làm gì bao lâu"**
- **"vậy là khg còn việc gì phải chờ. triễn khai code ngay"**

**Nội dung QĐ 182:** (1) ALN-EXP-047 **v0.6 APPROVED** — Andy duyệt, **bỏ cổng "cross-check trước khi code"** của QĐ 181 (5) · (2) **triển khai code ngay**, không chờ thêm: 046A (ALN-212, EXP-046 §2) → EXP-047 bước `kiem_ke` / `do` (ALN-215) → công cụ task CVAT vẽ lại mù pilot (ALN-197) · (3) Claude đưa kế hoạch list việc + thời lượng (ước V3). Theo quy trình QĐ 109 / AIMS: **test đỏ trước, code sau**; báo cáo + sổ cái ngay khi mỗi phần chạy xong. Không đổi `configs/stage1_nhap.yaml`, gold, split.
