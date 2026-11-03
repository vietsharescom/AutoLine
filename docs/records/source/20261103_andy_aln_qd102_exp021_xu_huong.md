# Andy 2026-11-03 — QĐ 102: thử nghiệm A (ALN-EXP-021) — chỉ cần xu hướng là dừng; không luật nào chặn / cắt chỉ số; pilot được làm train

Nguồn: chat phiên AutoLine 2026-11-03 (phiên 17, hàng đợi #841–#842). Lời Andy nguyên văn:

> **#841:** "experiments/ALN-EXP-021_20261103_A_RFDETR_TILE_PILOT_CHUAN_HYDRO/README.md có luật ràng buột nào khg?"
> **#842:** "tôi chỉ cần đủ đánh giá có xu hướng là ngừng. ngàoi ra, không có bất cứ luật nào chặn mà làm ảnh hưởng chỉ số ek61t quả đo. mục đích biết là thuật toán này có hiệu quả trên dataset này không?"

Cách hiểu của Claude (không phải lời Andy):
- EXP-021 README v0.2: bỏ mọi luật **cắt** kết quả (top 10 cố định, chỉ checkpoint cuối, chỉ ngưỡng cố định) → báo đủ (mọi box, đường theo ngưỡng / số nháp, checkpoint best + cuối, ngưỡng tốt nhất ghi "lạc quan"); **dừng sớm** theo bảng S1–S4 khi thấy xu hướng.
- Pilot T11 **được** dùng làm train cho EXP này (bỏ ràng buộc X4 cho EXP-021); Gate 4 sau này chấm trên tập LineVue mới.
- Giữ chia theo video vì đó là cách trả lời "có hiệu quả trên ảnh mới" (không phải luật hạ số); báo thêm chia ngẫu nhiên là cận trên nếu Andy muốn.
- Đây là ý định / luật thử nghiệm — **chưa phải lệnh chạy**: chờ Andy "duyệt / chạy" README v0.2.
