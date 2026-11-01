# Andy 2026-10-31 — QĐ 54: quản lý AutoLine theo lưu đồ pipeline (ALN-REF-012), epic theo bước

Nguồn: chat phiên AutoLine 2026-10-31, lời Andy nguyên văn (theo thứ tự):
1. **"claude làm theo chuẩn thế này tôi khg thể kiềm soát được. nguyên tắc pipeline cò các epic và có các fid dọc đị cùng pipeline. sau khi eda thì chuẩn hoá, sau chuẩn hoá thì làm gì...cho tôi biết quy trỉnh là gì có bám theo source jame không"**
2. **"kế hoạch "D:\AutoLine\docs\records\Andy_Note\Main reports\pipeline.html" phải viết theo dạng này. phải trình từ từng bước. và từng bước đó càn fid nào đã viết chưa, đã code chưa? đã duyệt chưa? đã thử nghiệm chưa 9dạt hay không. xong rồi 9dến bước khác kê1 tiếp...như vậy tôi mới giám sát được."**
3. **"yêu cầu làm ngay 1. kiềm tra tiều chuẩn dự án codeing thế giới hợ quản lý tiến độ code có theo pipeline lưu đố công nghệ dự án ví dụ lưu đồ của jame? trình tự tường bước và phân epic đi theo và có step chi tiết fid và exp thử nghiệm tương ứng....2"**
4. **"1. viết tôi ngay quy trình chuẩn này và dự án sẽ quản lý gì lấy dự án này làm mẫu viết thành bài template mẫu lưu lại cho tôi."**
5. **"2. thực hiện cho dự án autoline này đúng bài quản lý dự án này. vẽ lại pipeline chuẩn cập nhật vào bảng kế hoạch html đúng. và cho biết phàn nào đã làm cần cập nhật chỉnh sửa ngay bổ sung ngay quy trình chuẩn này"**

Cách hiểu của Claude (không phải lời Andy):
1. Áp [ALN-REF-012](../references/ALN-REF-012_20261031_QUY_TRINH_PIPELINE_TEMPLATE.md) cho AutoLine: kế hoạch theo **lưu đồ James**, 12 bước (0–11), mỗi bước có FID (viết / duyệt / code / nghiệm thu) + EXP (chạy / kết quả) + cổng sang bước kế; một nguồn thứ tự = `configs/pipeline_map.yaml` mục `quy_trinh` (backlog `thu_tu_chuan` phải trùng, test chặn).
2. Tin 5 = duyệt đề xuất **epic theo bước** (hàng đợi #263): E0 nền ISO · E1 dữ liệu + EDA (0–1) · E2 define class (2) · E3 chuẩn bị ảnh (3–4) · E4 gold + thước đo (5) · E5 Stage 0 (6–8) · E6 Stage 1 (9) · E7 Stage 2 (10) · E8 pipeline + bàn giao (11). Mã việc ALN-nnn giữ nguyên, chỉ đổi epic cha; ALN-008 (phân xử) thành Story của epic Stage 1.
3. Luật L1–L7 của REF-012 thành luật dự án (AIMS §14.0).
4. Không đổi nội dung FID / EXP đã duyệt; không xoá việc nào.
