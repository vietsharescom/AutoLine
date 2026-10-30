# ALN-CONS-005 — Tổng hợp tư vấn: PILOT đánh giá kết quả EXP-010
ID: ALN-CONS-005 | Version: v0.1 | Status: DONE | Date: 2026-10-29
Loại: TỔNG HỢP TƯ VẤN
Liên quan: không có phiếu (Andy tự hỏi) · ALN-EXP-010 v1.1 · FID-000 / 001 · EXP-001 · ALN-RPT-005
Nguồn tư vấn: PILOT (lần 3) · GPT (đánh giá báo cáo EXP-010 v1.1) — nguyên văn ở `ALN-CONS-005/goc/` (không sửa)
Dự án: AutoLine (project_id: autoline)

## 1. Nguồn tư vấn
| Nguồn | Tệp nguyên văn (byte, sha256) | Trả lời cho câu hỏi nào | Ngày |
|---|---|---|---|
| PILOT (lần 3) | [pilot_lan3_20261029.md](ALN-CONS-005/goc/pilot_lan3_20261029.md) — 1.841 B · `882baef5ba0a…` | Andy tự hỏi: đưa kết quả EXP-010 (Tin #120 / báo cáo v1.1) cho PILOT xem; Andy tin #123 "viết báo cáo thử nghiệm tổng hợp và đề xuất công việc tiếp theo? vì sao linevue chưa thấy đánh giá?" | 2026-10-29 |
| GPT | [gpt_danh_gia_exp010_20261029.md](ALN-CONS-005/goc/gpt_danh_gia_exp010_20261029.md) — 14.741 B · `4c34f7ada0c3…` | Andy tự hỏi: đưa báo cáo Word EXP-010 v1.1 cho GPT; Andy tin #124 "phân tích của gpt … nhấn mạnh nhiều thử nghiệm cho linevue và cần phân biệt group split và cluster split thật rõ" | 2026-10-29 |

### 2.2 GPT (đánh giá báo cáo EXP-010 v1.1)
- **Ý chính:** chấp nhận EXP-010 làm bằng chứng đầu vào cho FID-000 / 001 / EXP-001, nhưng chưa chuyển sang train. Ba điểm phải xử lý:
  - kiểm rò ở cấp nhóm trong FID-001;
  - phạm vi F0 = 2.639 khung;
  - F2 có giữ đủ đa dạng box không.
- **Đề xuất cụ thể:**
  - **Phân biệt chia theo nhóm và chia theo cụm:** nhóm không bao giờ bị cắt; cụm là đơn vị dùng để gán nhóm. FID-001 cần **hai kiểm tra rò riêng**: `group_id` và `shared_frame_id`.
  - **F2** chỉ phủ 38,5 % box, nên là ứng viên chính, chưa phải lựa chọn cuối. EXP-001 phải so F0 / F1 / F2 thêm theo cỡ box, số box / nhóm, số box / lớp, độ đa dạng vị trí box và tỉ lệ box nhỏ.
  - **Giải thích F0 = 2.639 so với 4.798**, và chiến lược giữ khung sạch làm mẫu âm.
  - **114 cụm và 193 nhóm không phải số mẫu độc lập thống kê.**
  - **5-fold:** báo tổng · theo lớp kèm số nhóm · theo cáp · KTC cấp nhóm · cách gộp dự đoán qua các fold.
  - **LineVue:** tách 3 trạng thái *confirmed clean* · *customer good flag* · *unknown*; không dùng thư mục good làm nhãn âm; xây tập kiểm "sạch đã xác nhận"; EXP-011 đo dịch chuyển trước khi loại ảnh.
  - **Vùng đệm ±15 khung** chỉ là lớp bảo vệ thêm, không phải đơn vị chia.
  - **Không sửa đè** kết quả EXP-010; bổ sung thì làm v1.2.
- **Điểm mạnh:** đọc kỹ báo cáo, chỉ đúng các chỗ người ngoài dễ hiểu nhầm (F0, đơn vị độc lập, chia theo nhóm hay theo cụm).
- **Điểm yếu:** chưa nhận ra rằng chia theo cụm đã **bao hàm** chia theo nhóm, vì mỗi nhóm là một khoá duy nhất. Tuy vậy, yêu cầu công bố bằng chứng là đúng, và em đã làm (V0, xem §3).

## 2. Phân tích từng báo cáo
### 2.1 PILOT (lần 3)
- **Ý chính:**
  - Phát hiện bất ngờ nhất là **cáp 2 khác hẳn** (độ nét C1 6.547 · C2 524 · C3 12.525), nên **có phụ thuộc theo cáp** → mọi báo cáo phải có số **tổng + theo cáp**.
  - S8: F1 giữ 481 khung (−82 %, mất 2 cặp nhóm–lớp); **F2 giữ 924 khung (−65 %), phủ 100 %** → F2 gần như thành **baseline mặc định của EXP-001**, "chưa phải kết luận cuối".
  - LineVue: 107 cụm là thật, nhưng chỉ 22 / 94 khoảng có ảnh good chen giữa → **cụm không phải vết**, và phần lớn các cụm liền nhau không có bằng chứng là vết độc lập.
- **Đề xuất cụ thể:**
  - FID-001: chốt đơn vị chia = **114 cụm chung khung**.
  - EXP-001: dùng **F2 làm đối chứng mặc định**.
  - FID-000: thêm báo **theo cáp**.
- **Điểm mạnh:** chọn đúng 3 phát hiện có hệ quả lớn nhất. Mọi số PILOT trích đều khớp lượt chính thức EXP-010 (V0, kiểm ở §3).
- **Điểm yếu:**
  - Không nhắc kết luận **R3 → 5-fold theo cụm** (holdout 20 % làm 6 / 7 lớp < 10 nhóm); chỉ nói đơn vị chia.
  - Không nói vì sao cáp 2 khác (máy quay, ánh sáng hay cáp); chưa có dữ liệu để biết.
  - Không bàn LineVue cần gì để đánh giá được, chỉ nhận xét cụm.

## 3. So sánh các báo cáo
| Chủ đề | PILOT (lần 3) | Claude kiểm chứng | Kết luận |
|---|---|---|---|
| Cáp 2 khác hẳn | độ nét 6.547 / 524 / 12.525 | V0 EXP-010 S7+ (mẫu 40 khung / video) — khớp | **Nhận**: FID-000 báo tổng + theo cáp; FID-001 báo theo cáp |
| F2 làm baseline EXP-001 | 924 khung, −65 %, phủ 100 % | V0 EXP-010 S8 — khớp; (nhóm, lớp) 100 %, (nhóm, video) 100 % | **Nhận**: F2 = đối chứng mặc định trong README EXP-001; luật thắng EXP-001 vẫn quyết |
| Cụm LineVue không phải vết | 22 / 94 khoảng có good | V0 EXP-010 L3 — khớp | **Nhận** (đã có SRS-DATA-014, CONS-002) |
| Đơn vị chia FID-001 | 114 cụm chung khung | V0 EXP-010 S7 R1 | **Nhận** + bổ sung **5-fold theo cụm** (R3) và bỏ khung train ±15 khung (Andy tin #118) |
| Chuyển từ đếm ảnh sang đếm nhóm | "193 nhóm, 114 cụm, 7 lớp sức mạnh khác nhau" | V0 EXP-010 S5 | **Nhận** |
| (GPT) Chia theo nhóm ≠ chia theo cụm; 2 kiểm tra rò | — | **V0 mới** `kiem_ro_ri.py` trên phân chia chính thức: 9 / 9 phương án PASS (0 nhóm, 0 khung ở cả hai phía; 0 / 114 cụm bị tách; 158 nhóm nhiều video luôn đi chung) | **Nhận**: EXP-010 v1.2 §4.7b; FID-001 có 2 test này trong code |
| (GPT) F0 = 2.639 so với 4.798 | — | V0: 2.639 khung có box + 2.159 khung sạch = 4.798 | **Nhận**: ghi rõ ở báo cáo v1.2; chiến lược khung sạch → EXP-001 (theo vị trí dọc cáp, Tin #114) |
| (GPT) F2 chưa phải lựa chọn cuối (box 38,5 %) | (PILOT nói "gần như baseline mặc định") | V0 EXP-010 S8 | **Nhận GPT**: F2 = ứng viên chính; EXP-001 đo thêm phủ theo cỡ box / lớp / box mép / box nhỏ |
| (GPT) 114 / 193 không phải mẫu độc lập | — | V0 S7+: phụ thuộc theo cáp | **Nhận**: ghi ở báo cáo v1.2 §4.7b + §7 |
| (GPT) LineVue 3 trạng thái nhãn + tập sạch đã xác nhận | — | V1 SRS-DATA-014; LVL 103 / 114 ảnh good có vết | **Nhận** → FID-002; thí nghiệm LineVue ở RPT-005 §4 |
| (GPT) Không sửa đè EXP-010, làm v1.2 | — | — | **Nhận**: lượt chính thức giữ nguyên; v1.2 chỉ thêm kiểm rò + giải thích |

## 4. Phương án tốt nhất + kế hoạch thử nghiệm đề xuất
- **Phương án tốt nhất:** giữ nguyên các hệ quả của EXP-010 §5. PILOT xác nhận, thêm điểm nhấn **báo theo cáp** ở mọi báo cáo.
- **Cần thử nghiệm mới?** Không cần thử nghiệm riêng cho các ý trên. Các ý này đi vào:
  - FID-000 v0.2: báo tổng + theo cáp + theo video;
  - FID-001: 114 cụm, 5-fold, vùng đệm ±15;
  - README EXP-001: F2 là đối chứng mặc định.
- Kế hoạch việc tiếp theo đầy đủ: [ALN-RPT-005](../reports/ALN-RPT-005_20261029_EXPERIMENT_SUMMARY_NEXT_STEPS/README.md).

## 5. Không nhận — vì sao (để lần sau không hỏi lại)
- Không có ý nào bị bác. PILOT không nhắc R3 → 5-fold theo cụm; em bổ sung.
- Chỗ PILOT và GPT lệch nhau về F2: theo GPT (ứng viên chính, chưa chốt), vì phủ box chỉ 38,5 %.

## 6. Việc tiếp theo
- Ghi vào FID-000 v0.2 / FID-001 / README EXP-001 khi viết các tài liệu đó (theo thứ tự ở ALN-RPT-005 §6).

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.2 DONE | 2026-10-29 | + GPT đánh giá báo cáo EXP-010 v1.1 (Andy tin #124): chia theo nhóm ≠ chia theo cụm, 2 kiểm tra rò (V0 9 / 9 PASS), F0 2.639 / 4.798, F2 chưa chốt, 114 / 193 không độc lập, LineVue 3 trạng thái nhãn → EXP-010 v1.2 + RPT-005 |
| v0.1 DONE | 2026-10-29 | Tạo (Andy tin #123): chép nguyên byte PILOT lần 3 + kiểm từng số với EXP-010 (khớp) + đưa vào kế hoạch RPT-005 |
