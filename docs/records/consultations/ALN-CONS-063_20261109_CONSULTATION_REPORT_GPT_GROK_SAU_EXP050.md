# ALN-CONS-063 — Tổng hợp tư vấn: GPT (phương án tốt nhất sau EXP-050) + GROK.md (bổ sung RPT-033 v0.2)
ID: ALN-CONS-063 | Version: v1.0 | Status: APPROVED (QĐ 203 — Andy "đồng ý" đề xuất gộp của Claude §3) | Date: 2026-11-09
Loại: TỔNG HỢP TƯ VẤN
Liên quan: [ALN-RPT-033](../reports/ALN-RPT-033_20261108_KIEM_GO_NOGO_ALN199/README.md) v0.2 · [ALN-RPT-034](../reports/ALN-RPT-034_20261109_BAO_CAO_THU_NGHIEM_PHIEN30/README.md) · [EXP-048](../../../experiments/ALN-EXP-048_20261108_LOC_RAC/README.md) / [049](../../../experiments/ALN-EXP-049_20261108_TRAIN_LAI_RFDETR_P33/README.md) / [050](../../../experiments/ALN-EXP-050_20261109_AM_KHO_RAC_ANDY/README.md) / [051](../../../experiments/ALN-EXP-051_20261109_TRAIN_KHONG_L01/README.md) / [052](../../../experiments/ALN-EXP-052_20261109_NHANH_A_PILOT_13VET/README.md) · backlog ALN-199 · QĐ 192 / 198 / 201
Nguồn tư vấn: GPT + tệp `GROK.md` (Andy tự gửi báo cáo) — nguyên văn ở `ALN-CONS-063/` (không sửa)
Dự án: AutoLine (project_id: autoline)

## 1. Nguồn tư vấn
| Nguồn | Tệp nguyên văn (byte, sha256) | Trả lời cho câu hỏi nào | Ngày |
|---|---|---|---|
| GPT — "phương án tốt nhất" sau EXP-050 | [gpt_sau_exp050_20261109.md](ALN-CONS-063/gpt_sau_exp050_20261109.md) · 33 856 byte · `260c5453…6fc14d99` | Andy gửi RPT-034 + các README; hỏi phương án cải thiện tốt nhất | 2026-11-09 |
| Tệp `GROK.md` — báo cáo bổ sung RPT-033 v0.2 | [grok_rpt033_v02_20261109.md](ALN-CONS-063/grok_rpt033_v02_20261109.md) · 13 027 byte · `c0da1710…e11d917e` (tên tệp GROK; nội dung tự nêu là phân tích bổ sung — Claude không xác minh được model nào viết) | Andy gửi RPT-033 v0.2 | 2026-11-09 |

## 2. Phân tích từng báo cáo — GPT + GROK (bảng đối chiếu)
| # | Ý tư vấn | Nguồn | Claude kiểm (V0–V3) | Nhận / không |
|---|---|---|---|---|
| 1 | Giữ `p23_hydro1`, không thay bằng model train lại | GPT · GROK | Khớp EXP-049 / 050 (V0) | **Nhận** (đã làm) |
| 2 | Bộ A / B / C để tách 13 vết · âm khó · L01 | GPT | B = EXP-051 đang chạy, C = EXP-050 xong; chỉ thiếu A | **Nhận** → EXP-052 (nhánh A) |
| 3 | Ablation NMS / U2 (X0–X3) | GPT | **Đã làm** ở EXP-046B (ma trận B0–B4) | Không làm lại |
| 4 | Chọn lại gate trên validation theo video, không chọn trên Q4 / E3 / `_14` | GPT | Đúng; model mới train trên toàn pilot → cần train giữ-lại-từng-video (~2 giờ máy / cấu hình, V3) | Nhận có thứ tự: sau A / B / C, trước đó chẩn đoán phân phối điểm (không chọn) |
| 5 | 13 box bổ sung có thể trùng box cũ — chưa ghi cứng 149 | GROK | IoU lớn nhất 13 box audit ↔ box cũ = **0** (V1) → 149 đúng | Đã kiểm, không cần sửa |
| 6 | Ô âm / vùng `bat_dinh` không được học như nền | GROK | **7 / 69 ô pilot** giao vùng `bat_dinh` và đang train như nền (V1) | **Nhận** → EXP-052 bỏ các ô này |
| 7 | Thêm test "đúng tâm IoU thấp" + "lệch tâm" cho chấm điểm | GROK | Chưa có test riêng | **Nhận** → `tests/test_tam_iou_thap.py` (5 test) |
| 8 | Vết mảnh < 1 patch 16 px — đo trước khi đổi độ phân giải | GROK | Chưa đo | **Nhận** → recall theo cỡ vết trong EXP-052 |
| 9 | Dừng DINOv2 hậu lọc · không tăng gate tuỳ tiện · không dùng Q4 / E3 làm thử độc lập · hoãn train chung Hydro | GPT · GROK | Khớp kết luận EXP-048 / RPT-033 | Nhận (đã ghi) |
| 10 | Khoá Class Card + vẽ lại GT pilot + gán lặp mù 48 giờ **trước** mọi train | GPT · GROK | Việc người ~3–5 giờ (V3); QĐ 192 / 198 không giao CVAT, không chặn train | **Không nhận làm điều kiện chặn** — giữ là lựa chọn của Andy khi số đo chứng minh cần |
| 11 | Gán 30 ảnh `_14` trước khi train | GROK (theo RPT-033 v0.2) | QĐ 198 đã đổi: `_14` chỉ cần khi chọn model cuối | **Không nhận** làm điều kiện train |

## 3. So sánh các báo cáo
GPT và GROK cùng gốc: **nhãn chưa sạch + chưa có tập thử độc lập** → giữ `p23`. GPT mạnh ở thiết kế tách nguyên nhân (A / B / C, gate); GROK mạnh ở kiểm dữ liệu cụ thể (149 box, ô `bat_dinh`, test tâm / IoU, vết < 16 px). Cả hai đặt việc người lên trước train — khác QĐ 192 / 198. GROK dựa trạng thái RPT-033 v0.2 (cũ).

## 4. Phương án tốt nhất
Đề xuất gộp của Claude (Andy "đồng ý" → QĐ 203): (1) chờ EXP-051 (nhánh B) · (2) README nhánh A có bỏ ô `bat_dinh` → **Andy duyệt README trước khi chạy** · (3) thêm 2 test chấm điểm · (4) đo recall theo cỡ vết. Việc người (vẽ lại GT, `_14`) chỉ trình Andy khi A / B / C đều không thắng `p23`.

## 5. Không nhận
- Mục 10 / 11 làm **điều kiện chặn** train (trái QĐ 192 / 198) — vẫn ghi là hướng chất lượng dài hạn.
- GROK dựa trạng thái RPT-033 v0.2 (08/11): "Q6 chờ", "không train ngay" — đã lỗi thời sau QĐ 197–202.

## 6. Việc tiếp theo
- EXP-051 (nhánh B) chạy xong → ghi kết quả.
- Andy duyệt README EXP-052 (nhánh A) → chạy → đọc A / B / C + recall theo cỡ vết.
- Nếu A / B / C đều không thắng `p23`: trình Andy **một** lựa chọn việc người có giá (xác minh task 59 hoặc `_14`) hoặc chờ nhãn lô Stage 1.

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v1.0 APPROVED | 2026-11-09 | Tổng hợp GPT + GROK sau EXP-050; QĐ 203 |
