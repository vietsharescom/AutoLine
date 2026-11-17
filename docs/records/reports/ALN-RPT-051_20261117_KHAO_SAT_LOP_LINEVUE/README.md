# ALN-RPT-051 — T50 Khảo sát lớp LineVue: gom cụm vết theo đặc tính (phụ, bổ sung ALN-RPT-049)
ID: ALN-RPT-051 | Version: v0.2 | Status: DONE — phụ | Date: 2026-11-17

> **[v0.2, Andy Tin #2224 "vì sao đo lại?"]** Không đo lại — dùng đúng số EXP-140 v0.5 đo 17/11. Khảo sát lớp LineVue **đã có ở [ALN-RPT-049](../ALN-RPT-049_20261117_KIEM_TRA_GOOD_ANOMALY_LINEVUE/README.md)** (61 mốc Andy theo lớp, chuẩn v0.2 khoá tạm QĐ 372). Báo cáo này chỉ là phép kiểm phụ: **dữ liệu không tự tách lớp** (silhouette 0,165) → giữ lớp theo mốc Andy. **Mục 4 dưới (Andy đặt tên 6 cụm) BỎ** — không cần làm.
**Kết quả cũ đã tra:** (v0.1 KHÔNG tra — lỗi CA-054) · v0.2: ALN-RPT-049 · EXP-140 v0.5 · mốc Andy 17/11 · nhóm Andy v5.
Truy vết: TASK v0.2 §8 **T50** · QĐ 374 (chỉ LineVue; lớp do khảo sát LineVue quyết — Andy Tin #2208) · QĐ 375 (Andy duyệt §8, Tin #2223) · QĐ 339 (phân tích lại = RPT, 0 USD)
Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (ALN-DS-003 LineVue, đọc qua registry, kiểm sha từng ảnh cắt) · đặc tả = [Sổ đặc tính REF-018 V3](../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (đặc tính `d_*` cột LineVue)
Code: [khao_sat_lop.py](khao_sat_lop.py) · Kết quả: [ket_qua.json](ket_qua.json) · [KHAO_SAT_LOP_LINEVUE.xlsx](KHAO_SAT_LOP_LINEVUE.xlsx) (cột trống TEN_ANDY / GOP_VOI / GHI_CHU) · 0 USD, không chạy model mới

## 1. Làm gì
- **Dữ liệu:** số đã đo EXP-140 v0.5 — lô X140F **917 ảnh** LineVue đại diện (đã lọc trùng khung; **không** có `_14` Gold · `_09` · E3 / Q4), **6.852 vết** (SAM 3 trong box nháp B). 36 % vết nằm trong ảnh *anomaly*, 64 % trong ảnh *good*.
- **Cách gom:** mỗi vết = 16 đặc tính Sổ (vết − vành: sáng / tối / màu / nhám / cạnh / coh / lệch hướng …) + 3 cỡ (rộng · diện tích · dài, theo sợi). **Không dùng tên lớp** (máy, Hydro). KMeans, chọn k theo silhouette (6–14) → **k = 6**.
- **Tấm xem:** mỗi cụm 12 vết gần tâm cụm, ưu tiên ảnh anomaly, ≤ 3 vết / video. Khung đỏ = ảnh anomaly, xanh = ảnh good; chữ dưới = video · thư mục · lớp máy v0.5 (chỉ đối chiếu).

## 2. Kết quả
![Tổng quan](figs/tong_quan.png)

| Cụm | Vết | Video | % trong ảnh anomaly (× nền 36 %) | Cỡ trung vị (rộng · diện tích, sợi) | Claude nhìn tấm xem (V3, chưa phải tên) | Tấm xem |
|---|---|---|---|---|---|---|
| 03 | 691 | 13 | **56 % (× 1,55)** | 0,20 · 0,37 | vết **TỐI / đen đậm** (bám đen, cháy sém) + vạch tối | [cum_03](figs/cum_03.jpg) |
| 04 | 426 | 12 | **55 % (× 1,52)** | 0,19 · 0,27 | vạch / sứt **mảnh dọc sợi**, lẫn vài đốm đen | [cum_04](figs/cum_04.jpg) |
| 02 | 1.308 | 11 | 42 % (× 1,15) | 0,16 · 0,24 | vạch **SÁNG ngắn** (xước sáng nhỏ) | [cum_02](figs/cum_02.jpg) |
| 05 | 608 | 14 | 29 % (× 0,81) | **0,55 · 2,80** | **vùng lớn** nhiều vạch sáng (mòn / xước nhiều) | [cum_05](figs/cum_05.jpg) |
| 01 | 1.785 | 15 | 29 % (× 0,83) | 0,16 · 0,21 | vạch mảnh nhẹ, nhiều ở cả ảnh good | [cum_01](figs/cum_01.jpg) |
| 00 | 2.034 | 15 | 29 % (× 0,81) | 0,19 · 0,26 | rãnh / vạch theo sợi, phần lớn giống cấu trúc sợi bình thường | [cum_00](figs/cum_00.jpg) |

## 3. Đọc kết quả (thẩm định, không tô hồng)
1. **Vết LineVue không tự tách thành nhóm rõ** theo đặc tính đo: silhouette 0,165 (thấp; 1 = tách hẳn). Cụm = **gợi ý để Andy xem**, không phải lớp.
2. **Chỉ 2 cụm giàu anomaly rõ** (03 tối · 04 vạch mảnh, ≈ 1,5 × nền). Cụm 05 (vùng lớn) lại **không** giàu anomaly → vùng mòn / xước nhiều xuất hiện ở cả ảnh good — khớp kết luận EXP-140 "khách chấp nhận nhiều vết trong good".
3. 00 / 01 (3.819 vết, 56 %) gần như cấu trúc sợi / vết nhẹ — ứng viên **"chấp nhận được / OTHER"**, không phải lớp lỗi.
4. Lớp máy v0.5 (scratch / abrasion / deposit) **trộn trong mọi cụm** → tên lớp hiện có không trùng ranh giới đặc tính.
5. Giới hạn: vết là vết **máy** (nháp B top-7 / ảnh), nhãn anomaly / good là **theo ảnh** (ảnh anomaly vẫn có vết chấp nhận) → % anomaly thấp hơn thật; k = 6 là cận dưới khoảng chọn.

## 4. Andy cần làm (T50 bước 2 — ~1 giờ)
Xem 6 tấm `figs/cum_XX.jpg`, cho mỗi cụm: **tên lớp** (hoặc "chấp nhận / OTHER") · **gộp với cụm nào** · **tách** nếu thấy 2 loại trong 1 tấm. Ghi vào [KHAO_SAT_LOP_LINEVUE.xlsx](KHAO_SAT_LOP_LINEVUE.xlsx) hoặc trả lời chat. Từ đó → **QĐ danh sách lớp LineVue v1** (số · loại · tên · số vết / video, luật mở lớp QĐ 285) → T51.

## Lịch sử
| Version | Ngày | Nội dung |
|---|---|---|
| v0.1 | 2026-11-17 | Phiên 60 (QĐ 375, Andy Tin #2223): bước 1 gom cụm 6.852 vết / 917 ảnh, k = 6, tấm xem 6 cụm · 0 USD |
