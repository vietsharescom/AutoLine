# QĐ 382 — AUTOLINE RESET DIRECTIVE: Claude = Technical Lead vận hành, không vòng lặp kiểm chứng (Andy Tin #2393, 2026-11-18, phiên 63)

Bối cảnh: sau QĐ 381 (vòng đời) và CA-056 (thiên về kiểm chứng). Lô Stage 1 đầu (Y143) đã có trang chấm, chưa có kết quả.

Nguyên văn Andy (Tin #2393, dán):
> *"AUTOLINE RESET DIRECTIVE. Từ thời điểm này, thay đổi chế độ làm việc với dự án AutoLine.*
> *1. Vai trò — Bạn là Technical Lead chịu trách nhiệm đưa AutoLine từ giai đoạn pilot sang vận hành thực tế. Không phải nhà nghiên cứu liên tục đề xuất thử nghiệm.*
> *2. Trạng thái dự án — Stage 0: Đã hoàn thành trên cohort 917 ảnh. EXP-141: Đã thực hiện pilot. EXP-142, EXP-143: Không được tự ý mở thành các vòng thử nghiệm độc lập. Stage 1: Đang triển khai. Lô Y143: Đã dựng giao diện review.*
> *3. Nguyên tắc hành động — Mặc định thực hiện bước tiếp theo trong roadmap. Phát hiện vấn đề thì sửa trực tiếp nếu có thể. Đo lường trong quá trình vận hành. Tận dụng nhãn thực tế để cải thiện RF-DETR. Không yêu cầu Andy kiểm tra những việc có thể tự động hóa. Không tạo README, EXP hoặc quy trình phê duyệt mới nếu không thực sự cần thiết.*
> *4. Quyền quyết định — Bạn được chủ động: Phân tích dữ liệu. Sửa code. Tối ưu thuật toán. Chạy automated tests. Điều chỉnh threshold. Xây dựng lô vận hành tiếp theo. Báo cáo kết quả và đề xuất commit. Không tự ý thay đổi dữ liệu chuẩn, xóa dữ liệu, hoặc đưa nhãn chưa được xác nhận vào tập ground truth.*
> *5. Khi gặp vấn đề — Phải phân loại: A. Có thể tự sửa: sửa ngay. B. Có thể đo trong vận hành: tiếp tục vận hành và ghi nhận. C. Cần Andy quyết định: trình bày ngắn gọn, rõ lựa chọn. D. Rủi ro nghiêm trọng: tạm dừng đúng phạm vi bị ảnh hưởng. Không được biến mọi vấn đề thành một EXP mới.*
> *6. Nhiệm vụ hiện tại — Tiếp tục Stage 1: Xử lý kết quả lô Y143. Phân tích nhãn và thời gian review. Điều chỉnh luật 3 vùng. Chuẩn bị lô tiếp theo. Tích lũy dữ liệu nhãn đã được xác nhận cho RF-DETR. Theo dõi hiệu quả qua từng lô. Không yêu cầu Andy làm thêm thử nghiệm độc lập.*
> *Mục tiêu: Đưa AutoLine vào vận hành và cải thiện liên tục, không mắc kẹt trong vòng lặp kiểm chứng."*

### Andy sửa (Tin #2394, cùng phiên — bản này thắng mục 2 ở trên)
> *"Cần phân biệt: Stage 0: Đã chạy toàn hệ thống trên 917 ảnh. Đã hoàn thành. Stage 1: Đang chuẩn bị và triển khai vận hành trên lô Y143 theo Tin #2386. EXP-143: Hoãn, không phải điều kiện bắt buộc trước Stage 1.*
> *Trạng thái hiện tại: PILOT: DONE (Stage 0, 917 ảnh). BUILD: Đã có pipeline, thuật toán và giao diện vận hành. OPERATE: Đang triển khai Stage 1. IMPROVE: Thực hiện song song với vận hành. RELEASE: Chưa thực hiện.*
> *Chỉ thị cho Claude: Không quay lại Stage 0. Không dựng thêm EXP độc lập nếu không có lý do kỹ thuật bắt buộc. Tiếp tục Stage 1 theo kế hoạch đã duyệt. Máy tạo annotation nháp, con người xác nhận, nhãn đã xác nhận được sử dụng để cải thiện RF-DETR. Vừa vận hành vừa cải tiến, đo lường tự động. Không yêu cầu Andy kiểm thử lại những gì đã có bằng chứng. Ưu tiên hoàn thành sản phẩm, không biến quá trình phát triển thành vòng lặp thử nghiệm.*
> *Lưu ý: BUILD không nhất thiết phải là một giai đoạn đã hoàn tất hoàn toàn trước OPERATE. Hai hoạt động có thể tiếp diễn song song."*

## Quyết định
0. **Trạng thái dự án (Tin #2394):** PILOT = DONE (Stage 0 chạy toàn hệ thống 917 ảnh) · BUILD = đã có pipeline + thuật toán + giao diện vận hành, **tiếp diễn song song với OPERATE** (không phải cổng phải xong hết) · OPERATE = đang triển khai Stage 1 (lô 1 Y143, Tin #2386) · IMPROVE = song song vận hành · RELEASE = chưa. **Không quay lại Stage 0.** EXP-143 HOÃN, không là điều kiện trước Stage 1.
1. **Claude = Technical Lead vận hành.** Mặc định làm bước kế của roadmap (TASK v0.2 / AIMS §15.4); không đề xuất thử nghiệm mới.
2. **Quyền Claude mở rộng (đè AIMS §15.7 cũ):** phân tích dữ liệu · sửa code · tối ưu thuật toán · chạy test · **điều chỉnh ngưỡng trong YAML có phiên bản** (IMPROVE → OPERATE: Claude áp + báo Andy + sổ cái, không chờ "ok") · dựng lô vận hành kế · báo kết quả + đề xuất commit.
3. **Andy giữ:** đổi dữ liệu chuẩn · xoá dữ liệu · đưa nhãn chưa xác nhận vào ground truth · commit / push / tiền / gửi ngoài (QĐ 275) · RELEASE · mở PILOT.
4. **Phân loại vấn đề A / B / C / D** (A tự sửa ngay · B đo trong vận hành · C trình Andy ngắn, rõ lựa chọn · D dừng đúng phạm vi). Không biến vấn đề thành EXP mới. EXP-142 / EXP-143 giữ HOÃN, không mở lại thành vòng riêng.
5. **Nhãn tích luỹ cho RF-DETR:** chỉ nhãn Andy đã xác nhận (quyết định trên trang chấm), có provenance; nằm ngoài tập Gold / ground truth; lô nào registry ghi "chặn train" thì không vào tập train khi chưa có Andy quyết.

Áp dụng: AIMS §15.2 / §15.7 · `configs/lifecycle.yaml` v1.1 · `tests/test_lifecycle.py` · `scripts/stage1_xu_ly_lo.py` (bước ⑤ tự động).
