# ALN-CONS-014 — Tổng hợp tư vấn: Grok + GPT phản biện README ALN-EXP-012
ID: ALN-CONS-014 | Version: v1.0 | Status: DONE | Date: 2026-10-30
Loại: TỔNG HỢP TƯ VẤN
Liên quan: [ALN-EXP-012](../../../experiments/ALN-EXP-012_20261030_CHIA_HYDRO_PHUONG_AN_B/README.md) · ALN-027 · ALN-028 · QĐ 26–28 · CA-007
Nguồn tư vấn: Grok · GPT — nguyên văn ở `ALN-CONS-014/` (không sửa)
Dự án: AutoLine (project_id: autoline)

<!-- Andy Tin #260: "đánh giá chéo khả năng …\Andy_Note\GROK.md". Không có phiếu yêu cầu: Andy tự gửi README EXP-012 v0.1. -->

## 1. Nguồn tư vấn
| Nguồn | Tệp nguyên văn (byte, sha256) | Trả lời cho câu hỏi nào | Ngày |
|---|---|---|---|
| Grok | [grok_exp012.md](ALN-CONS-014/grok_exp012.md) — 6.328 B · `fdfe729ee20d…` (chép nguyên byte từ `Andy_Note/GROK.md`, sha khớp, V0) | Andy tự hỏi: phản biện README EXP-012 v0.1 | 2026-10-30 |
| GPT | [gpt_exp012.md](ALN-CONS-014/gpt_exp012.md) — 30.701 B · `17831bfb26a8…` (chép nguyên byte từ `Andy_Note/GPT.md`) | như trên | 2026-10-30 |

## 2. Phân tích từng báo cáo
### 2.1 Grok
- **Ý chính:** kế hoạch đủ tốt để chạy. Giá trị lớn nhất ở phần B, A, E; phần C, D "không nên làm chậm tiến độ".
- **Đề xuất cụ thể:**
  1. nới T5: không bắt buộc 0 khung kề, chấp nhận < 2–3 %;
  2. T6 "máy móc": nhìn đồng thời 3 chỉ số rồi mới chọn cỡ tạm;
  3. báo max-min 3 lớp hiếm qua 20 seed; phân bố khoảng cách sạch → vết theo giây từng K;
  4. dò vùng cáp có thể không ổn định, nhất là cáp 2 → báo tỉ lệ dò hỏng, có đường lui;
  5. dải xanh: ưu tiên ảnh có box gần đáy; lộ băng → T8 FAIL, bắt buộc xử lý ở FID-003;
  6. thêm giới hạn R07, R10;
  7. nếu thiếu thời gian: F + A + B + E.
- **Điểm mạnh:**
  - **Đề xuất 4 là phát hiện giá trị nhất, dù Grok chỉ nêu như rủi ro:** kiểm số EXP-010 cho thấy dò vùng cáp hỏng thật và làm sai một kết luận đã công bố (dưới).
  - Đề xuất 3, 5, 6 hợp lý, rẻ.
- **Điểm yếu / sai (kiểm V0):**
  - **Grok vẫn nói "cable 2 mờ"** — lấy lại đúng số sai từ phiếu cũ.
  - **"< 2–3 %" không có căn cứ.** Khung kề được loại bằng cách bỏ khung, nên 0 đạt được theo cấu tạo; cái có thể vỡ là ngưỡng giữ 90 % do tôi tự đặt. Sửa đúng chỗ: giữ 0 là điều kiện cứng, 90 % thành cảnh báo cho Andy quyết.
  - **T6 "nhìn rồi mới chọn" trái luật chốt trước** (AIMS E4, CA-003). Chọn sau khi thấy số là chỉnh theo số. Cỡ đệm chỉ là tạm, nên quy tắc đơn giản là đủ; 3 chỉ số vẫn báo.
  - **"C, D không nên làm chậm":** R08 và R05 thuộc cổng A theo QĐ 27 / 28. Không bỏ. Kỹ thuật hỏng thì ghi INCONCLUSIVE, Andy quyết.
  - Thứ tự "F trước A" không làm được: F kiểm đầu ra của A. Cả lượt chạy cỡ vài phút, thứ tự không phải vấn đề.
  - T3 (bent ≥ 3 nhóm mỗi fold, sát nhất) Grok không nhận xét.

### 2.2 Kiểm V0 đề xuất 4: "cáp 2 mờ" là sai đo (CA-007)
Đọc `EXP-010/results/dieu_kien_anh.csv` (240 khung / cáp) + chạy lại `cable_band` trên 4 khung:
| Cáp | Khung có bề rộng dải ngoài 200–420 px | Bề rộng lớn nhất |
|---|---|---|
| 1 | 0 / 240 | 383 px |
| 2 | **76 / 240** | **1.335 px** |
| 3 | 14 / 240 | 330 px (nhỏ nhất 80) |

| Khung | Dải đo được | Laplacian vùng đo | Laplacian toàn ảnh |
|---|---|---|---|
| C2_A03 647 | **y = 4–303** (nền phía trên) | 240 | 5.977 |
| C2_A01 479 | **y = 4–329** (nền) | 133 | 6.679 |
| C2_B01 676 | sai trục, rộng 1.193 | 4.809 | 4.499 |
| C1_A01 351 | y = 459–761 (đúng dây cáp) | 6.873 | 3.394 |

→ Số "C2 524, mờ hơn 10–20 lần" đo **nền xanh trơn**, không đo dây cáp. Toàn ảnh, cáp 2 không thấp hơn cáp 1 (mẫu nhỏ 3 khung; chưa kết luận "nét hơn"). Khớp với quan sát bằng mắt ở Tin #230.

**Phạm vi ảnh hưởng:**
- Sai: EXP-010 S7+, phiếu CONS-009 §1.2 (3 tư vấn đọc số này), RPT-007 R09, hình R09.
- Không đổi: báo kết quả theo cáp, phân tầng phụ theo cáp (rẻ, 3 cáp vẫn là 3 buổi).
- **Chưa kiểm:** "lệch vị trí 0,31 / 0,04" (R02) dùng hàm `local_band` khác, cũng dò theo độ sáng, ghi V3 trong EXP-010 → R02 vẫn có proof về vết + lượt, nhưng số 0,31 cần xem lại ở EXP-012.

### 2.3 GPT
- **Ý chính:** duyệt có điều kiện; **chưa duyệt chạy chính thức**. Giữ phạm vi. Bốn sửa quan trọng nhất là P0-1…P0-4. Ba điều không được kết luận quá bằng chứng: không có box ≠ sạch · không thấy trong mẫu ≠ không có · đệm lớn ≠ rò thấp.
- **Đọc bản nào:** GPT đọc v0.1 (chưa có T9, T5 mới); phần ROI của GPT đã có ở v0.2.
- **P0-1 `CONFIRMED_CLEAN = còn lại` không an toàn:** **đúng, lỗi thật của tôi.** Nhưng "chưa có xác nhận thì là UNKNOWN" làm hết sạch tập âm nếu đòi xác nhận mới. Căn cứ có sẵn: 2.159 ảnh nominal của bộ dữ liệu (bài báo tr. 4, V1). → `clean_basis = dataset_nominal`, ghi giới hạn R39.
- **P0-2 exposure chưa định nghĩa:** **đúng.** Thêm `CLEAN_TO_SCORED_EXPOSURE`, tách T5a (cổng) / T5b (chọn K).
- **P0-3 T6 chỉ xét chi phí:** **đúng một phần.** Báo 2 trục; 25 % thành cảnh báo. **Không nhận** "chọn cỡ tạm từ đường đánh đổi" nếu là chọn sau khi nhìn số (AIMS E4): cỡ tạm giữ ±0,5 s đặt trước, Andy quyết khi có cảnh báo. **Không nhận** nghi ngờ 30 fps: bài báo ghi cả bộ quay 30 fps (V1), "2 video 30 fps" là cách **lấy khung**, không phải tốc độ quay. Không dùng timestamp được: `date_captured = 0` (V0).
- **P0-4 mẫu 30 cặp không chứng minh 0:** **đúng, mâu thuẫn thật.** Xem tay hết ứng viên; không xem hết → INCONCLUSIVE.
- **Nhận thêm:** D kèm bảng phân bố · danh sách seed (20 + 3 phụ) · T2 trên mọi phép chia · bảng R01–R04 · `ROI_UNRELIABLE` · 4 câu dải xanh · Claude xem trước, Andy xác nhận cuối · trạng thái tách biệt · 5 hình.
- **Điểm yếu / sai (kiểm V0):**
  - **"Giữ luật 25 %" ở T4:** nhầm, 25 % là T6.
  - Tiêu đề "Sáu vấn đề P0" nhưng chỉ có 4.
  - **4.798 / 4.806** GPT hỏi: V0 manifest 4.806 tệp = 4.798 PNG + 6 JSON + 2 TXT. Không lệch.
  - **K3:** GPT yêu cầu đặc tả; tôi đề xuất **bỏ**: mọi video đều có vùng chấm ở một fold, kho âm chung không tách được khỏi phần chấm. Cần Andy duyệt.
  - Một số trường đề xuất (ai xác nhận cấp khung) không tồn tại trong bộ dữ liệu → ghi ở mức bộ dữ liệu.

**Tiền kiểm T3 (GPT đề nghị, V0):** khả thi. Bent 15 nhóm = đúng 3 / fold, không dư. Welded dư 2. Xem [kiem_kha_thi_t3.py](../../../experiments/ALN-EXP-012_20261030_CHIA_HYDRO_PHUONG_AN_B/kiem_kha_thi_t3.py).

**Vì sao FID-001 v0.2 thành 8 phần (Andy hỏi Tin #263):**
- FID-001 v0.1 viết quanh holdout (đã bỏ, QĐ 25), các quyết định dính vào nhau. Sai một chỗ khó biết ảnh hưởng tới đâu.
- 8 phần tách để **mỗi quyết định có đầu vào, phép kiểm, đầu ra riêng**: đổi cỡ đệm không phải duyệt lại phân tầng; kiểm toán theo từng phần được.
- Phần 8 buộc ghi PASS / FAIL / INCONCLUSIVE từng tiêu chí và điều kiện ALN-028, để không tự khoá.
- Khác với "đặc tả 8 phần" ở RPT-007 §5 (nội dung phép chia). Cái mới là **cấu trúc tài liệu**, chứa trọn cái cũ. Trùng số 8 là tình cờ.
- Nên đặt trong §3 của mẫu FID (check_docs vẫn đòi đủ mục mẫu), không thay mẫu. Hợp lý nhưng không bắt buộc về khoa học: giá trị là dễ duyệt, dễ truy vết.

## 3. So sánh các báo cáo
§3 so ý Grok với README v0.1 và dữ liệu; ý GPT ở §2.3.
| Chủ đề | Grok | README v0.1 | Claude kiểm chứng (V0 / V1 / SAI / V3) | Kết luận |
|---|---|---|---|---|
| Dò vùng cáp | nêu rủi ro | dùng cách EXP-000 | **V0: hỏng 76 / 240 ở cáp 2** | **Nhận, nâng thành T9 chặn cả lượt**; không dùng lại `cable_band` |
| T5 | nới < 2–3 % | 0 kề + giữ ≥ 90 % | "2–3 %" không căn cứ; 90 % do Claude đặt | **Sửa khác:** 0 kề là cứng; giữ 90 % → cảnh báo Andy |
| T6 | chọn sau khi nhìn | quy tắc chốt trước | SAI: trái AIMS E4 | **Không nhận**; thêm báo cáo 3 chỉ số |
| Báo lớp hiếm + khoảng cách | có | một phần | V1 | **Nhận** |
| Dải xanh | ưu tiên box gần đáy, FAIL bắt buộc xử lý | gần giống | V1 | **Nhận** |
| Giới hạn R07, R10 | có | R07 | V1 | **Nhận** |
| Bỏ C, D nếu chậm | có | bắt buộc | QĐ 27 / 28 | **Không nhận** |

Một nguồn ≠ đúng (C4). Ý V3 không đưa vào SRS / FID.

## 4. Phương án tốt nhất + kế hoạch thử nghiệm đề xuất
- **Phương án:** README EXP-012 → **v0.2** (đã áp, Tin #261): thêm **T9 kiểm vùng cáp** (tiền điều kiện) + đo lại độ nét · T5 tách cứng / cảnh báo · báo lớp hiếm + khoảng cách theo giây · ưu tiên ảnh box gần đáy · T8 FAIL bắt buộc FID-003 · giới hạn R07, R10.
- **Cần thử nghiệm?** Chính là EXP-012.
- **Sau GPT:** README → **v0.3** (đã áp, Tin #264).
- **Andy cần quyết:** duyệt README v0.3, gồm T3, T5a / b, T6, T9 + bỏ K3.

## 5. Không nhận — vì sao (để lần sau không hỏi lại)
- **Nới T5 "< 2–3 %":** không căn cứ; khung kề bỏ được nên 0 khả thi.
- **T6 chọn sau khi nhìn số:** chỉnh luật theo số (AIMS E4, CA-003).
- **Bỏ phần C, D khi chậm:** cổng A theo QĐ 27 / 28.
- **Nghi ngờ 30 fps, đòi timestamp (GPT):** bài báo ghi 30 fps; `date_captured = 0`.
- **Chọn cỡ đệm sau khi nhìn đường đánh đổi (GPT):** trái AIMS E4; cỡ tạm đặt trước, Andy quyết nếu cảnh báo.

## 6. Việc tiếp theo
- Andy duyệt README EXP-012 v0.2 → viết `split_sim.py` → thử khô → chạy → cập nhật hình + RPT-007 (QĐ 28).
- EXP-012 đo lại độ nét theo cáp + xem lại số 0,31 của R02.

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.1 | 2026-10-30 | Tạo (Andy Tin #260): Grok phản biện README EXP-012 v0.1; kiểm V0 phát hiện số "cáp 2 mờ" sai đo (CA-007) |
| v0.2 | 2026-10-30 | Thêm GPT (Andy Tin #263, nguyên byte `gpt_exp012.md`): nhận 4 P0 có sửa; tiền kiểm T3 khả thi; đối chiếu 4.806 tệp; trả lời vì sao 8 phần |
| v1.0 | 2026-10-30 | **DONE** — Andy duyệt README EXP-012 (QĐ 31, Tin #267) |
