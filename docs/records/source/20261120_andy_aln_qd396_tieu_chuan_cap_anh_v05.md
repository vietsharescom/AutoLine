# QĐ 396 — Duyệt tiêu chuẩn CẤP ẢNH xước / mài mòn / deposit (luật v0.5) + cờ người xem keo & bề mặt cáp cũ + đề xuất RPT-055 §11.4 (Andy, phiên 68, 2026-11-20)

Bối cảnh: phiên 68 Andy review 12 ảnh Y143 trên CVAT task 62 và chỉ 6 case + cáp nhỏ (Tin #2656–#2669). Claude gom thành luật cấp ảnh (`scripts/luat_anh.py` · `configs/luat_anh_xuoc_v0.yaml` v0.5 — khớp Andy 11 / 11 trên box Andy, 9 / 11 trên box máy; chưa độc lập) · cờ keo (`configs/chan_doan_keo_v0.yaml`) · cờ bề mặt cáp cũ (`configs/be_mat_cap_v0.yaml`) · báo cáo ALN-RPT-055 §11.

Nguyên văn Andy (Tin #2670):
> *"đồng ý rà cập nhật tiêu chuẩn và đề xuất ở trên. rồi làm tiếp"*

## Quyết định (chỉ phần đã trình — CA-034)
1. **Tiêu chuẩn cấp ảnh TẠM (v0.5)** dùng làm kết luận ĐỀ XUẤT của máy trong vận hành Stage 1 (người xác nhận):
   - xước + mài mòn + deposit cùng đường **gom lại ≥ 7,8 sợi** (= 1/2 chiều cao ảnh cáp A) → không đạt (Andy Tin #2659 a);
   - **mài mòn lốm đốm ≥ 4 đốm** → không đạt (Tin #2662 / #2664);
   - **deposit tổng ≥ 3 sợi²** → không đạt (Tin #2658);
   - vẽ box: hai box xước **khe ≤ 0,5 sợi gộp**, > 0,5 sợi tách (Tin #2657 / #2659 b — áp ĐÚNG luật QĐ 164).
2. **Cờ NGƯỜI XEM** (chưa tự kết không đạt): **keo cao su biến màu** (Tin #2656) · **sợi biến màu / rỗ bề mặt cáp cũ** (Tin #2665–#2669; James: loại này good).
3. **Đề xuất RPT-055 §11.4**: áp v0.5 làm đề xuất trên lô OP02 / OP03 (đo khớp độc lập khi Andy xác nhận) · lọc box máy cáp B / C sau khi có số lô · thêm mẫu keo · đặc trưng chấm tối / sần cho deposit theo xoắn · giữ ngưỡng 7,8 sợi.
4. **Rà cập nhật tiêu chuẩn**: ghi các luật trên vào đặc tả lớp (`configs/ref018_v3/defect_spec.yaml` thang_muc) + sinh lại Sổ đặc tính.

Không gồm: đăng ký thư mục `Little cable` (chưa trình riêng) · train / Gold · đổi nhãn ground truth.
