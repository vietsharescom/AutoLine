# Luật Claude áp khi nhìn ảnh — EXP-086 (ghi TRƯỚC khi nhìn ảnh, không sửa sau)
Nguồn: `configs/tieu_chuan_ky_thuat.yaml` (mã dòng trong ngoặc). Đơn vị: 1 sợi = thước vàng trên ảnh lưới.

1. **Chỉ báo vết thấy rõ, ngang ≥ 0,25 sợi** (T1-09: dưới mức này máy không bắt buộc thấy). Vạch lông tóc mảnh hơn → bỏ.
2. **scratch** (T2-01): vạch / rãnh MẢNH, DÀI, chạy DỌC hướng sợi, thường sáng phản xạ; báo khi ngang ≥ 0,25 và dài ≥ 1 sợi. Đứt quãng khe ≤ 0,5 sợi = 1 box (T2-01, T2-13).
3. **crushed** (T2-G12, T2-B3): ngắn, gọn (dài ≤ 1,5 sợi, dài / rộng < 3,5), sợi bị ép bẹp / lõm / biến dạng. Không thấy biến dạng → scratch.
4. **deposit** (T2-03, T2-S16): lớp vật liệu BÁM PHỦ lên sợi, ranh giới rõ, có thân / khối, ngang ≥ 0,35 sợi; mảng đen trung tính tối sâu.
5. **mốc / bụi** (T2-S16): chấm / vạch mảnh rời, nhạt, có màu (vàng / xám), rộng < 0,07 sợi → **KHÔNG phải lỗi, không vẽ box**.
6. **welded strand** (T2-S17): kim loại CHẢY — dính, rỗ, chảy đứt đoạn. Đen do nóng nhưng không chảy → deposit.
7. **bent / spaced / broken** (T2-05…07, EXP-070): bent = khe hở hình nêm DỌC sợi; broken = chỗ hở CẮT NGANG / xiên sợi hoặc đầu sợi bung sáng; spaced = khe giữa sợi rộng bất thường.
8. **Vân cáp bình thường KHÔNG phải lỗi:** rãnh tối đều giữa các sợi, vệt sáng phản xạ đều dọc sợi, chấm nhiễu nén ảnh.
9. **Cỡ box theo cách LineVue vẽ** (T2-01 / T2-03): box ôm sát vết; scratch điển hình ~0,5 × 2,7 sợi; deposit ~1,1 × 3,7 sợi.
10. Mỗi box ghi: lớp · dòng bảng đã dùng · mức tin (cao / vừa / thấp).
