# ALN-CONS-031 — GPT kiểm README ALN-EXP-016 (đo HYDRO_DATA) → duyệt có điều kiện: khoá cách đo bề rộng sợi (M1)
ID: ALN-CONS-031 | Version: v1.2 | Status: DONE | Date: 2026-11-01
Loại: TỔNG HỢP TƯ VẤN
Liên quan: [ALN-EXP-016](../../../experiments/ALN-EXP-016_20261101_HYDRO_DATA_CHUAN_LOP/README.md) · ALN-126 · QĐ 62, 63 · ALN-REF-014 · ALN-RPT-009
Nguồn tư vấn: GPT (2 lượt) — nguyên văn `ALN-CONS-031/gpt_20261101_exp016.md` (9.275 B, sha `8292ee59…`, Andy #422 gửi README có Phụ lục K) · `ALN-CONS-031/gpt_20261101_harking.md` (9.967 B, sha `a25faca1…`, Andy #423 hỏi HARKing → #424 "PHƯƠNG ÁN NÀY THẾ NÀO")
Dự án: AutoLine (project_id: autoline)

## 1. Nguồn tư vấn
GPT, 2 lượt: (1) trả lời trên README EXP-016 v0.1 (có Phụ lục K bối cảnh + K1–K6) · (2) chống HARKing (Andy #423–#424). Claude AutoLine phân tích (không độc lập).

## 2. Phân tích từng báo cáo
**Kết luận GPT: "PHÊ DUYỆT CÓ ĐIỀU KIỆN"** — đồng ý mục tiêu, nguồn 3.864 box, đếm theo 193 nhóm vết, báo theo 5 fold, M1–M4 chỉ đo; xác nhận cách hiểu của Andy (khai thác nhãn chuyên gia đã có để xây bằng chứng, không tìm lại nhãn). **Một P0:** khoá cách đo bề rộng sợi M1 — (1) chọn chu kỳ khi FFT / tự tương quan nhiều đỉnh · (2) điều kiện khung không đo được (mờ, phình, rãnh không rõ, xoắn nhiễu) · (3) không ép chọn đỉnh, lưu trạng thái thất bại + lý do · (4) 3 khung kiểm tay / cáp chọn theo seed, tiêu chí rõ, lưu ID · (5) M1 trượt Q1 / Q2 → không dùng M2 / M4 theo đơn vị sợi, chỉ giữ M3. Lưu ý M4: diễn giải là **mức tương ứng** kích thước ↔ S1, không phải "chuyên gia sai". Đồng ý thứ tự EXP-016 → RPT-009 → Class Card → Anchor → Prompt → N1.

**Lượt 2 — chống HARKing (#424).** GPT: không đổi phép đo EXP-016; thêm **5 khoá** (đăng ký trước câu hỏi · khoá phương pháp + hash · tách PRE_REGISTERED / EXPLORATORY · cấm dùng fold kiểm để đặt luật cho chính fold đó · luật mới phải qua thí nghiệm kiểm riêng) + mục §2.1 viết sẵn; nhấn mạnh **báo theo 5 fold không tự ngăn HARKing** (xem cả 5 fold rồi chọn ngưỡng đẹp = rò).

## 3. So sánh — rà từng dòng
| Ý GPT | Claude | Quyết |
|---|---|---|
| P0 M1 (1)–(5) | đúng — README v0.1 chỉ ghi phương pháp, chưa có luật chọn đỉnh / khung hỏng; (5) đã có ở §2 Kết luận | NHẬN → README v0.2 §3 |
| 193 nhóm vết là đơn vị độc lập; ≥ 10 nhóm vẫn chưa đủ để ban hành luật | đúng; V0: 236 cặp (nhóm, lớp), bent 15, welded 17 nhóm | NHẬN — ghi §6 |
| M4 = mức tương ứng, không phải kiểm chuyên gia | đúng, khớp K4 | NHẬN — ghi §1 |
| Thứ tự EXP-016 → RPT-009 → Card → Anchor → Prompt → N1 | trùng QĐ 63 / FID-014 | ĐỒNG THUẬN |
| (lượt 2) 5 khoá chống HARKing + §2.1 | đúng, khớp 3 lỗ Claude nêu (#423) | NHẬN — chờ Andy |
| (lượt 2) luật đặt từ train fold k, kiểm fold k — cho **mọi** luật | đúng cho luật **máy** (ngưỡng từ số đo, chạy lại được cho từng fold); **không làm được cho luật người**: Andy không thể "quên" ảnh đã xem để đặt lại luật 5 lần | SỬA — luật người dùng **một lần chia**: trang ca khó lấy từ 4 fold, bài kiểm mù từ fold còn lại, bỏ mọi nhóm vết Andy đã xem ở REF-011 |
| (lượt 2) nhãn PRE_REGISTERED / EXPLORATORY / INSUFFICIENT_EVIDENCE / NOT_TESTED / VALIDATED_OPERATIONAL_RULE | trùng nghĩa 5 nhãn nguồn QĐ 63 (EXPLORATORY ≈ `HYPOTHESIS`, VALIDATED_OPERATIONAL_RULE ≈ `AUTOLINE_OPERATIONAL`) | NHẬN ý, giữ 1 bộ tên: 5 nhãn nguồn cho card / luật + 4 nhãn trạng thái **kết quả** cho RPT-009 |
| (lượt 2) chưa có cơ chế đếm số lần chấm trên cùng fold (R28) | GPT không nêu; `leak_guard` tự ghi không phủ R28 | THÊM (Claude) — sổ đăng ký trước + đếm lượt nhìn, chờ Andy |

## 4. Phương án tốt nhất
README EXP-016 **v0.2** = v0.1 + P0 M1 (5 điểm) trong §3 + diễn giải M4 §1 · **v0.3** (QĐ 67) = + §2.1 chống hậu nghiệm hoá · REF-014 v1.1 luật 7 · RPT-009 v0.2 §6, §7 · `scripts/so_nhin.py` + test. Sau đó Andy duyệt → chạy thử khô 40 khung → chạy chính thức.

## 5. Không nhận
Không có.

## 6. Việc tiếp theo
1. Claude: README v0.2 (xong cùng lượt này) → Andy duyệt.
2. Code `do.py` phải kiểm được P0 M1 bằng test (đỉnh nhiều, khung hỏng có lý do, seed khung kiểm tay).
3. **Chống hậu nghiệm hoá (HARKing) cho ALN-126** (Andy #423): mọi luật Andy đặt sau khi xem số / ảnh **chỉ** được kiểm trên nhóm vết chưa xuất hiện ở trang ca khó, ngưỡng đạt chốt trước — ghi ở RPT-009 §4.

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v1.2 | 2026-11-01 | DONE — Andy #425 "ĐỒNG Y" (QĐ 67): áp 5 khoá + một lần chia luật người + sổ đếm lượt nhìn |
| v1.1 DRAFT | 2026-11-01 | Lượt 2 chống HARKing (Andy #424): 5 khoá + §2.1; Claude sửa phần fold cho luật người + thêm đếm lượt nhìn — chờ Andy duyệt |
| v1.0 | 2026-11-01 | Lưu nguyên văn GPT + rà 4 dòng; áp P0 M1 vào README EXP-016 v0.2 (Andy #423) |
