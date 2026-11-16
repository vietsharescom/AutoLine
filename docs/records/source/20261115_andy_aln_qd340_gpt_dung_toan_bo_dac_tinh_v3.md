# QĐ 340 — Sổ đặc tính V3 là bản chính thức; GPT (EXP-134 / 133) dùng TOÀN BỘ đặc tính tốt nhất + mới nhất của mọi lớp từ V3 (Andy Tin #1770, 2026-11-15, phiên 52)

Bối cảnh: Tin #1769 Claude so V2 (`ALN-REF-018_TIEU_CHUAN_KY_THUAT_V2.xlsx`, đóng băng QĐ 292) với V3 (`ALN-REF-018_V3_SO_DAC_TINH.xlsx`) và đề xuất thẻ đặc tính chỉ nhắm DEPOSIT / ABRASION.

Nguyên văn Andy:
> *"đồng ý V3 — Sổ đặc tính (bản chính thức). và khi áp dụng vào gpt exp 134 đâu chỉ 3 lớp này DEPOSIT / ABRASION? phải lấy toàn bộ đặc tính kỹ thuật nào tốt nhất mới nhất tất cả các lớp, có thể hỗ trợ gpt chẩn đoán hay detect..."* (Tin #1770)

Quyết định:
1. Xác nhận lại **V3 = bản chính thức** (QĐ 292 / 336); V2 chỉ đọc lịch sử.
2. Thẻ đặc tính cho GPT (EXP-134 chẩn đoán · EXP-133 detect) lấy **mọi lớp** trong cây (8 lớp + OTHER âm), chọn theo luật 4 tầng ghi ở [EXP-134 KIEN_TRUC §2](../../../experiments/ALN-EXP-134_20261115_GPT_GOI_TEN_NHAP_B/KIEN_TRUC_GPT_DAC_TINH.md): tầng 1 LineVue AUC ≥ 0,70 · tầng 2 Hydro tách cặp lớp AUC ≥ 0,75 · tầng 3 mức · tầng 4 ngưỡng tạm; loại số ngược chiều / AUC < 0,65 / một nguồn chưa kiểm chéo.
3. Luật chọn đọc từ YAML V3 (máy áp), không chọn tay; khi sổ cập nhật (đo LineVue thêm) bộ chọn tự đổi.
4. Còn chờ Andy: (a) chuyển 6 phần còn ở V2 sang V3 (T2-N2 quy đổi tên GPT · thang mức · không lỗi / sát ngưỡng · quy ước box · chuẩn ảnh · hồ sơ dữ liệu) · (b) đo LineVue các lớp trên 345 box v5 (0 USD).
