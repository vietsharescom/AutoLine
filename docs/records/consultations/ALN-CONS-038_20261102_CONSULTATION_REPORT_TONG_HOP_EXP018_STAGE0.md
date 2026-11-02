# ALN-CONS-038 — Tổng hợp tư vấn: ALN-EXP-018 chạy thử Stage 0 (trả lời phiếu CONS-037)
ID: ALN-CONS-038 | Version: v1.0 | Status: DRAFT | Date: 2026-11-02
Loại: TỔNG HỢP TƯ VẤN
Liên quan: phiếu [ALN-CONS-037](ALN-CONS-037_20261102_CONSULTATION_REQUEST_EXP018_STAGE0_RFDETR.md) · [ALN-EXP-018](../../../experiments/ALN-EXP-018_20261102_S1_STAGE0_RFDETR_HYDRO_RAW/README.md) · ALN-057 (S1)
Nguồn tư vấn: Copilot · GPT — nguyên văn ở `ALN-CONS-037/` (không sửa)
Dự án: AutoLine (project_id: autoline)

<!-- Andy #677 "tổng hợp báo cáo tư vấn, viết báo cáo cuối cùng trình tôi duyệt". -->

## 1. Nguồn tư vấn
| Nguồn | Tệp nguyên văn | Trả lời | Ngày |
|---|---|---|---|
| Copilot | [copilot_20261102.md](ALN-CONS-037/copilot_20261102.md) | phiếu CONS-037 §1, Q1–Q10 | 2026-11-02 13:11 |
| GPT | [gpt_20261102.md](ALN-CONS-037/gpt_20261102.md) | phiếu CONS-037 §1, Q1–Q10 | 2026-11-02 13:11 |

## 2. Phân tích từng báo cáo
### 2.1 Copilot
- **Ý chính:** chạy EXP-018 ngay; rủi ro lớn nhất là cách dựng dữ liệu, không phải RF-DETR; chọn P1 · O3 · N1 · E2 · L1; recall quan trọng hơn mAP; số LineVue chỉ là tham chiếu vận hành.
- **Đề xuất cụ thể:** trước khi train, thống kê lớp của box bị rơi.
- **Điểm yếu:** đoán lớp bị rơi là broken strand — **SAI** khi kiểm (V0, §3).

### 2.2 GPT
- **Ý chính:** đồng ý chạy, nhưng cấu hình V0 chưa đủ điều kiện để diễn giải; giữ mục tiêu hẹp.
- **Đề xuất cụ thể:** thêm S1-e toàn vẹn hình học · phân loại từng box bị rơi kèm lý do, không bỏ phần box bị cắt chỉ vì luật ≥ 50 % · "ô không box ≠ sạch" — ô âm chỉ từ vùng xác nhận sạch · đăng ký trước max_epochs, patience, min_delta, metric chọn checkpoint; lưu best + last; báo đường cong valid · P1 + L1 làm baseline · báo lệch miền theo từng nguyên nhân · không gọi kết quả LineVue là recall chính xác.
- **Điểm mạnh:** chặt nhất về phương pháp; chỉ ra lỗi Claude: "có SHA" không chứng minh dữ liệu đúng.
- **Điểm yếu:** nguồn ngoài (SAHI) Claude chưa kiểm — V3.

## 3. So sánh các báo cáo
| Chủ đề | Copilot | GPT | Claude kiểm (V0) | Kết luận |
|---|---|---|---|---|
| Chạy EXP-018 | ngay | có, sau khi sửa dữ liệu | — | chạy sau khi sửa |
| Ảnh train / suy luận | P1 + L1 | P1 + L1 | khớp cách A (Andy #661) | **P1 + L1** |
| Box rơi khỏi ô | biến chính; đoán broken | phân tích đủ, không bỏ phần cắt | rơi 394 / 3.560 box: **long scratch 36,4 %**, spaced 13,8 %, crushed 8,0 %, broken 3,3 %; 393 / 394 do box dài cắt qua ranh ô | **sửa luật cắt** |
| Ô âm | N1 1 : 1 | N1, chỉ từ vùng sạch | Hydro có 2.127 khung `CONFIRMED_CLEAN`; ô âm hiện có thể chứa mảnh box bị cắt → **âm sai** | **ô âm chỉ từ khung sạch; bỏ ô có mảnh box** |
| Epoch | E2 dừng sớm | đăng ký trước max / patience; best + last | B2: 1 epoch 18,5 phút, VRAM 4,6 GB | **đăng ký trước** |
| Kiểm toàn vẹn | — | thêm S1-e | S1-a chỉ "có SHA" là lỏng | **thêm S1-e** |
| Đọc kết quả LineVue | tham chiếu vận hành | không gọi là recall | khớp QĐ 87 | giữ |

## 4. Phương án tốt nhất + kế hoạch thử nghiệm đề xuất — trình Andy duyệt
Sửa EXP-018 lên v0.2 với **6 điểm**, rồi train (B3):
1. **Luật cắt box:** giữ mảnh box khi ≥ 50 % diện tích **hoặc** dài ≥ 64 px theo trục cáp; kiểm lại độ phủ theo lớp — mục tiêu mỗi lớp rơi < 5 %, ghi số thật.
2. **S1-e toàn vẹn hình học** (test): đổi toạ độ ô ↔ ảnh đúng trong sai số 1 px; box nhiều ô không tính 2 lần khi chấm theo ảnh gốc; danh sách box rơi kèm lý do.
3. **Ô âm:** chỉ từ khung `CONFIRMED_CLEAN`, tỉ lệ 1 : 1; bỏ mọi ô có mảnh box bị cắt; box rơi **không bao giờ** thành âm.
4. **Train:** max_epochs = 15 (≈ 4,6 giờ), patience = 3 epoch theo mAP50 valid fold 0, lưu best + last, báo đường cong.
5. **P1 + L1** (ảnh gốc; suy luận lưới ô 512 chồng 10 % + NMS).
6. **Đọc kết quả:** S1-a…e mỗi dòng PASS / FAIL / INCONCLUSIVE / NOT_RUN; LineVue = tham chiếu vận hành, báo theo ảnh / video / dạng dây.

**Thời gian (V0 B2):** sửa + dựng lại + test ~1 giờ · train ≤ 4,6 giờ · suy luận + so sánh ~0,5 giờ → **kết quả Stage 0 ≈ 4,5–6 giờ sau khi Andy duyệt**.

## 5. Không nhận — vì sao
- Copilot "broken bị rơi nhiều" — số thật cho thấy long scratch / spaced (§3).
- O2 phủ cả ảnh làm cấu hình chính (GPT): tăng ô nền, chưa cần khi luật cắt mới đủ độ phủ.

## 6. Việc tiếp theo
Andy duyệt §4 → EXP-018 v0.2 APPROVED → sửa `scripts/s1_stage0.py` + test S1-e → dựng lại → B3 train → B4 suy luận → báo cáo + sổ cái ngay.

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v1.0 | 2026-11-02 | Tạo (Andy #677): 2 nguồn Copilot + GPT; số kiểm V0 box rơi + B2; §4 trình duyệt |
