# Andy 2026-11-06 — QĐ 156: nghiệm thu LineVue chỉ chạy `_09` (10 ảnh Andy đã chấm điểm) — bỏ phần chạy lại E3 + Q4

Nguồn: chat phiên AutoLine 25 (giờ Andy UTC−5, 06/11), hàng đợi phiên 25 #1–#5.

Lời Andy (nguyên văn, theo thứ tự):
- #3: "mục đích này là gì Nghiệm thu _09 chưa chạy. không có kế hoạch này ảnh hưởng gì"
- #4: "tôi vẫn chưa hiểu claude đề xuất này làm gì? thiết kế modle đã xong. đã test nhiều lần khác nhau . e3 q4 . _09 . ? q4 dùng quy trình và model gì mà chỉ thử box có khít không (IoU 0,5), rồi lại test có tìm ra vết không (điểm nằm trong box bằng model nào?"
- #6: **"_09 làm đi"**

Claude đã trả lời trước #6: E3 (EXP-027 / 032) và Q4 (EXP-032 bước 4) đã có số của cùng model (GPT v2.3 + RF-DETR Hydro 1 `p23_hydro1` + U2 + top 7 + lọc dải cáp k = 8) → chạy lại là lặp; cái mới duy nhất = 10 ảnh `_09` (video máy chưa thấy); ~0,03 USD GPT.

**Nội dung QĐ 156:**
1. Sửa QĐ 154 mục 2 / FID-002 §3.2 – §3.4: lượt nghiệm thu **chỉ chạy trên 10 ảnh `_09`** (`chon_09_v1.json` · điểm `cham_diem_09_v1.json`); **không chạy lại E3 + Q4** — số E3 / Q4 lấy từ EXP-027 / EXP-032 đã có.
2. Cấu hình = `configs/stage1_nhap.yaml` (pipeline nháp hiện hành, GPT 1 lượt) — khoá sha trước khi chạy, chạy **một lần**, không chỉnh sau khi thấy số.
3. Chi GPT ~0,03 USD (trần 0,10 USD theo cấu hình) — Andy "làm đi" sau khi Claude nêu chi phí.
4. Chấm = `autoline.split.linevue.cham_diem` (điểm `loi` trong box = trúng · ngoài mọi box = sót · box không chứa điểm = thừa); `bat_dinh` không tính trúng / sót.
