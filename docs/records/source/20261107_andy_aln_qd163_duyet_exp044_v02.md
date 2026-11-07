# Andy 2026-11-07 — QĐ 163: duyệt ALN-EXP-044 v0.2 (khảo sát bề rộng sợi + quét khe gộp theo sợi)

Nguồn: chat phiên AutoLine 27 (giờ Andy UTC−5, 07/11), hàng đợi phiên 27 #26.

Bối cảnh: sau QĐ 162 (v0.1), Andy: "trước đây đã đo" · "xem lại kết quả" · "với số cũ thì kết luận gì" · đề nghị đo 0.5 / 1.0 / 1.5 / 2.0 strand → precision · recall · workflow effort ("ok") · **"Không dùng ngưỡng cố định theo pixel."** · **"phải khảo sát"** · lý do: *"Camera khác là hỏng, Khách mới khác LineVue là hỏng, Hydro đang dùng tư duy theo sợi"*. Claude viết v0.2 DRAFT.

Lời Andy (nguyên văn): **"duyệt"**

**Nội dung QĐ 163:** [ALN-EXP-044](../../../experiments/ALN-EXP-044_20261107_BE_RONG_SOI_LUAT_GOP_VET_DAI/README.md) **v0.2 → APPROVED** (thay v0.1 / QĐ 162): (1) khảo sát bề rộng sợi theo video trên mask dải cáp đã lưu (pilot + Q4), Andy xác nhận thước từng video; (2) luật gộp Q1 bằng code, khe = mức × sợi của video; (3) quét 0 / 0,5 / 1,0 / 1,5 / 2,0 sợi → P / R @ IoU 0,3 (chính) + thao tác người / ảnh; (4) chọn mức trên pilot out-of-fold, Q4 chấm 1 lần. 0 USD. **Nguyên tắc ghi nhận:** ngưỡng hình học trên ảnh khách tính theo **bề rộng sợi**, không theo px cố định.
