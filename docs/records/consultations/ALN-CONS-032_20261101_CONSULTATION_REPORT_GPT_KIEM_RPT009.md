# ALN-CONS-032 — GPT kiểm chéo ALN-RPT-009 v0.2 (chuẩn lớp có bằng chứng) → chưa duyệt, 4 P0 + 3 P1
ID: ALN-CONS-032 | Version: v1.0 | Status: DONE | Date: 2026-11-01
Loại: TỔNG HỢP TƯ VẤN
Liên quan: [ALN-RPT-009](../reports/ALN-RPT-009_20261101_CHUAN_LOP_CO_BANG_CHUNG/README.md) v0.2 · [ALN-EXP-016](../../../experiments/ALN-EXP-016_20261101_HYDRO_DATA_CHUAN_LOP/README.md) v0.3 · ALN-126 · QĐ 62, 63, 67 · ALN-REF-014
Nguồn tư vấn: GPT (1 lượt) — nguyên văn `ALN-CONS-032/gpt_20261101_rpt009.md` (14.335 B, sha `b79aa6db…`), Andy #426 "đánh giá chéo"
Dự án: AutoLine (project_id: autoline)

## 1. Nguồn tư vấn
GPT, 1 lượt, trên RPT-009 v0.2. Claude AutoLine đánh giá chéo (không độc lập).

## 2. Phân tích từng báo cáo
**GPT: CHƯA PHÊ DUYỆT v0.2, ĐỒNG Ý HƯỚNG THIẾT KẾ.** P0.1 §2 trộn 4 loại trạng thái (nguồn · quan hệ hình học · trạng thái luật · độ đủ dữ liệu) → tách cột · P0.2 phân biệt nhãn chuyên gia Hydro với định nghĩa lớp Hydro; thuộc tính tìm thấy trong HYDRO_DATA không phải tiêu chí Hydro chính thức · P0.3 bài kiểm mù thiếu 4 điều kiện (khoá tập kiểm **trước** khi Andy đặt luật · người áp luật không thấy nhãn chuyên gia · ghi Andy đã từng thấy ảnh chưa · có INCONCLUSIVE); Andy vừa đặt vừa áp luật → gọi **bài kiểm mù nội bộ**, không phải xác nhận độc lập · P0.4 mỗi luật một mã giả thuyết, truy vết phát hiện → giả thuyết → luật → tập kiểm → kết quả → card, kèm thời điểm. P1.1 21 cặp: tách cùng nhóm vết / cùng khung / chồng box / khó phân biệt thị giác · P1.2 card truy từng trường tới bằng chứng; thiếu → `UNRESOLVED` · P1.3 nhật ký tiếp xúc dữ liệu (xem gì, số liệu / ảnh / nhãn, quyết định nào bị ảnh hưởng).

## 3. So sánh — rà từng dòng
| Ý GPT | Claude | Quyết |
|---|---|---|
| P0.1 tách cột trạng thái | đúng — một chữ "trạng thái" đang gánh 4 nghĩa | NHẬN |
| P0.2 nhãn chuyên gia ≠ định nghĩa lớp | đúng, đã ở QĐ 63 / REF-014 nhưng RPT-009 chưa ghi | NHẬN — §1 |
| P0.3 4 điều kiện bài kiểm mù + "nội bộ" | đúng; (1) khoá tập kiểm trước luật là điểm mới quan trọng nhất | NHẬN — §4 |
| P0.3 cột `requires_expert` | không có chuyên gia (QĐ 62) → cột luôn "không có" | SỬA — giữ cột, giá trị "cần chuyên gia — không có (QĐ 62) → `UNRESOLVED`" |
| P0.4 mã giả thuyết + thời điểm | đúng — chặn hợp thức hoá kết quả đã thấy | NHẬN — §3, §6 |
| P1.1 4 nghĩa của "cặp" | đúng, khớp FID-007 B3 (IoU chỉ tả hình học) | NHẬN — §2.2 |
| P1.2 card truy từng trường | đúng | NHẬN — §5 |
| P1.3 nhật ký tiếp xúc | đúng một phần: máy ghi được khi **Claude sinh** trang ca khó / bài kiểm (tệp, nhóm vết, fold); việc Andy **mở xem** không tự ghi được → Andy xác nhận khi làm | NHẬN — mở rộng `so_nhin.py` (loại nội dung, tệp, quyết định) |
| Thứ tự: sửa P0 EXP-016 M1 trước | đã làm ở EXP-016 v0.2 (CONS-031) — GPT có thể chưa thấy bản mới | KHÔNG CẦN LÀM LẠI |

## 4. Phương án tốt nhất
RPT-009 **v0.3**: §1 nguyên tắc nguồn + phạm vi kết luận · §2 cột tách (nguồn · số nhóm + fold · số đo · quan hệ cặp · trạng thái bằng chứng · trạng thái luật · cần Andy / bài kiểm · nguồn gốc kết quả) · §2.2 4 nghĩa của cặp · §3 mã giả thuyết H-nn · §4 4 điều kiện + PASS / FAIL / INCONCLUSIVE / UNRESOLVED + "bài kiểm mù nội bộ" · §5 card truy từng trường · §6 chuỗi truy vết + thời điểm · §7 nhật ký tiếp xúc. `so_nhin.py` thêm trường loại nội dung / tệp / quyết định.

## 5. Không nhận
- Không bỏ hẳn cột chuyên gia: giữ để thấy rõ khoảng trống, ghi "không có (QĐ 62)".

## 6. Việc tiếp theo
1. Andy duyệt §4 → Claude sửa RPT-009 v0.3 + `so_nhin.py` (test) → khoá EXP-016 + RPT-009 trước khi mở kết quả.
2. Rồi chạy EXP-016.

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v1.0 | 2026-11-01 | DONE — Andy #428 "ok" (QĐ 68): áp §4 → RPT-009 v0.3 · REF-014 v1.2 · `so_nhin.py` nhật ký tiếp xúc (13 test) |
| v0.1 | 2026-11-01 | Lưu nguyên văn GPT + đánh giá chéo 9 dòng (Andy #426) — chờ Andy duyệt §4 |
