# ALN-CONS-016 — Tổng hợp tư vấn: kế hoạch benchmark Qwen3-VL trên GPU 6 GB
ID: ALN-CONS-016 | Version: v0.2 | Status: DRAFT | Date: 2026-10-30
Loại: TỔNG HỢP TƯ VẤN
Liên quan: phiếu [ALN-CONS-015](ALN-CONS-015_20261030_CONSULTATION_REQUEST_BENCHMARK_QWEN.md) · ALN-EXP-003 v0.1 DRAFT · SRS-P1-005
Nguồn tư vấn: Copilot · Grok · GPT — nguyên văn ở `ALN-CONS-015/` (không sửa)
Dự án: AutoLine (project_id: autoline)

## 1. Nguồn tư vấn
| Nguồn | Tệp nguyên văn (byte, sha256) | Trả lời cho câu hỏi nào (phiếu ALN-CONS-… / Andy tự hỏi: "…") | Ngày |
|---|---|---|---|
| Copilot | [copilot_exp003.md](ALN-CONS-015/copilot_exp003.md), 5.770 byte, `cc529b57…` | phiếu CONS-015, Q1–Q8 | 2026-10-30 |
| Grok | [grok_exp003.md](ALN-CONS-015/grok_exp003.md), 9.244 byte, `492f0d29…` | phiếu CONS-015, Q1–Q8 | 2026-10-30 |
| GPT | [gpt_exp003.md](ALN-CONS-015/gpt_exp003.md), 34.678 byte, `5f66ad4e…`. **Cuối tệp bị cắt** giữa câu hỏi về CPU offload | phiếu CONS-015, Q1–Q8 | 2026-10-30 |

**Kiểm trên máy sau khi đọc 3 trả lời (V0, 2026-10-30, Claude, chỉ đọc):**
| Sự thật | Số | Nguồn |
|---|---|---|
| Trọng số 2B / 4B trên đĩa | **3,96 GiB / 8,27 GiB** | `safetensors` trong `D:\LineVue_Label\models\hf` |
| Model ở đâu | **Chỉ ở LVL.** Cache HF của máy chỉ có thư mục rỗng | `du`, `HF_HOME` |
| VRAM | 6.144 MiB, dùng 1.480, trống **4.476 MiB**, do Windows (explorer…) | `nvidia-smi` |
| Đã đo trên chính GPU này | 2B fp16 đỉnh **4.437 MB**, 1,93 s / ảnh · 4B **nf4** đỉnh **3.573 MB**, 2,83 s / ảnh, dạng box, `max_pixels` 1.016.064 | LVL-EXP-017 §4.1, config dòng 28–31 |
| Processor | `size` = `longest_edge` 16.777.216, `shortest_edge` 65.536 (ngân sách điểm ảnh, không phải cạnh); patch 16, merge 2 | `preprocessor_config.json` |
| `bitsandbytes` | 0.50.2 đã cài | import |

**Hai lỗi của Claude trong phiếu:** "Model có sẵn trong cache" là **sai** · "51 giây / lượt" đưa vào mà không tra, làm cả GPT và Copilot tính ra hơn 2 giờ; số đo thật cỡ 2–3 s / ảnh. Thuộc CA-011.

## 2. Phân tích từng báo cáo
### 2.1 Copilot
- **Ý chính:** chọn A, thêm 4B @ 768 để tách "4B không chạy" với "ảnh quá lớn".
- **Đề xuất cụ thể:** quyết "chạy được" bằng `reserved`; `max_new_tokens` 64 / 128; lặp 2 lượt.
- **Điểm mạnh:** logic phân biệt nguyên nhân OOM.
- **Điểm yếu / sai:** **4B @ 768 không còn tác dụng:** trọng số 8,27 GiB > cả card 6 GiB, cỡ ảnh không cứu được (V0) · nói thiếu load time, phiếu đã có (SAI) · tính 51 s / ảnh (phiếu ghi / lượt) · không có nguồn nào · không trả lời vế vết nhỏ của Q7.

### 2.2 Grok
- **Ý chính:** chọn A; 4B native gần như chắc OOM; thứ tự thử: giới hạn pixel → dtype → attention → lượng tử hoá.
- **Đề xuất cụ thể:** đo cả ba, quyết bằng `allocated` < 5,2–5,4 GB + `nvidia-smi` · 128 hoặc 256 token · dọn VRAM giữa điều kiện · ghi nhiệt độ · 4B OOM ở 1024 thì khỏi thử 1536.
- **Điểm mạnh:** chú ý `min_pixels` / `max_pixels`, dọn VRAM giữa điều kiện, dừng sớm.
- **Điểm yếu / sai:** "4B full ≈ 6 GB" **SAI** với máy này (8,27 GiB, V0) · ngưỡng 5,2–5,4 GB **SAI** ở máy có 1,48 GB nền: tổng sẽ vượt 6 GB · nguồn ComfyUI + "trang tổng hợp" là V2 yếu, không có link · khẳng định 1536 an toàn hơn cho vết nhỏ là suy đoán.

### 2.3 GPT
- **Ý chính:** duyệt A có điều kiện; 8 sửa P0; lo nhất là đo sai workload do processor tự đổi ảnh.
- **Đề xuất cụ thể:** đồng bộ CUDA khi đo giờ · định nghĩa điều kiện bằng `max_pixels` + kích thước sau processor · ghi số token ra + finish reason · phân loại OOM theo load / prefill / decode · 4 trạng thái RUNNABLE, RUNNABLE_WITH_RISK, OOM, INVALID RUN · prompt JSON ngắn không nêu lớp · báo riêng Hydro, LineVue · 40 ảnh là sàng lọc, ứng viên chạy thêm ≥ 100 ảnh · không gộp kết quả offload.
- **Điểm mạnh:** chi tiết nhất, có trích tài liệu PyTorch + Hugging Face (V2, chưa mở kiểm) · ước 4B ~8 GB, 2B ~4 GB **khớp số đo** · 2B sát giới hạn **khớp** (4.437 MB đỉnh, 4.476 MiB trống).
- **Điểm yếu / sai:** dự toán 2,27 giờ dựa trên số 51 s do phiếu đưa, GPT có ghi là minh hoạ · 4B FP16 vẫn nằm trong Tầng 1 dù tự nói không vừa · tệp bị cắt ở câu cuối.

## 3. So sánh các báo cáo
| Chủ đề | Copilot | Grok | GPT | Claude kiểm chứng (V0 / V1 / SAI / V3) | Kết luận |
|---|---|---|---|---|---|
| Quyết "chạy được" bằng gì | `reserved` | `allocated` + `nvidia-smi` | cấp thiết bị + headroom | V0: nền 1,48 GB nên chỉ cấp thiết bị mới đúng; số LVL cũng nằm sát trần | **GPT**, ghi đủ 3 số |
| 4B FP16 trên 4,5 GB | khả thi thấp | gần như chắc OOM, ≈ 6 GB | không vừa, ≈ 8 GB | **V0: 8,27 GiB > 6 GiB cả card** | Không thử, biết trước |
| 2B | khả thi cao | có khả năng | sát giới hạn | **V0: 4.437 MB vs 4.476 MiB trống** | **GPT đúng**: RUNNABLE_WITH_RISK |
| Lượng tử hoá | sau khi OOM | sau khi OOM | nhánh cứu hộ | **V0: 4B chỉ chạy được nf4, đã đo 3.573 MB** | **Đổi: nf4 là cấu hình chính của 4B** |
| 768 cho 4B | thêm | không | không | Lý do không còn | Không nhận |
| Định nghĩa cỡ ảnh | cạnh dài | có nhắc pixel | `max_pixels`, kích thước sau processor | **V0: processor dùng ngân sách pixel** | **GPT** |
| `max_new_tokens` | 64 / 128 | 128 / 256 | 128, thử 256 ở thử khô | LVL dạng box đã chạy; 64 dễ cắt | 128, thử khô kiểm finish reason |
| Prompt | gần thật | gần thật, không nêu lớp | JSON ngắn, không nêu lớp | Đồng thuận, hợp lý | Nhận bản GPT |
| Số ảnh | 40, lặp 2 lần | 40, không lặp | 40 sàng lọc + ≥ 100 ứng viên | p95 của 37 mẫu yếu, đúng số học | GPT, ≥ 100 ảnh khi có ứng viên |
| Cắt ô | không | không | không | Đồng thuận, khớp mục tiêu | Không làm |
| Thời lượng | > 2 giờ | không nói | 2,27 giờ minh hoạ | **SAI cơ sở: số đo 1,9–2,8 s / ảnh** | Ước mới dưới đây |

Hai nguồn cùng ý ≠ đúng (C4). Ý V3 không đưa vào SRS / FID.

## 4. Phương án tốt nhất + kế hoạch thử nghiệm đề xuất
**Điểm chính:** câu hỏi "chạy được không" phần lớn **đã có số** ở LVL-EXP-017 trên chính GPU này. SRS-P1-005 ghi "LVL chưa có benchmark tốc độ / VRAM" là thiếu. EXP-003 không phải khám phá từ đầu mà là **đo lại trên môi trường AutoLine** (transformers 5.14, torch 2.13, khác lúc LVL) và điền phần còn thiếu.

**EXP-003 v0.2 đề xuất:**
- **6 điều kiện:** 2B fp16 và 4B nf4 × `max_pixels` 589.824 · 1.016.064 (đối chiếu LVL) · 1.327.104. **Bỏ 4B fp16** (không thể vừa), **bỏ 768**.
- **Không CPU offload:** chỉ tính chạy hoàn toàn trên GPU; offload là câu hỏi khác.
- **Đo:** thời gian có đồng bộ CUDA · nạp model · số token vào, ra · finish reason · parse JSON · kích thước sau processor · `allocated`, `reserved`, `nvidia-smi` lấy mẫu + free thấp nhất · nhiệt độ, xung · OOM theo giai đoạn. Báo riêng Hydro, LineVue. Không lưu nội dung trả lời.
- **Trạng thái:** RUNNABLE · RUNNABLE_WITH_RISK (free thấp nhất < 300 MiB, ngưỡng Claude đề xuất) · OOM · INVALID RUN.
- **Quy trình:** ghi môi trường → thử khô 3 ảnh → 40 ảnh, 3 ảnh đầu warm-up → dọn VRAM giữa điều kiện → chọn ứng viên chạy thêm ≥ 100 ảnh nếu có thời gian.
- **Chọn ứng viên:** ổn định → còn headroom → nhanh hơn. Chỉ là ứng viên cho EXP-004, không kết luận chất lượng.
- **Chi phí ước (V3, từ số LVL):** 6 × 43 ảnh × ~3 s ≈ 15 phút + nạp model; trần 30 phút / điều kiện giữ làm an toàn.

**Andy cần quyết:**
1. **Chép 2 model từ LVL sang `models/qwen` của AutoLine** (~12,3 GB, dữ liệu kiến trúc cấm trỏ đường dẫn LVL)? **Claude đề nghị: có.** Thiếu bước này EXP-003 không chạy được. Nếu chỉ cần 2B: ~4 GB.
2. **Duyệt EXP-003 v0.2 như trên?** **Đề nghị: có.**
3. **Giải phóng VRAM nền** (đóng ứng dụng dùng GPU) lúc chạy? **Đề nghị: không ép**, đo trên máy như thật, ghi số nền.

## 5. Không nhận — vì sao (để lần sau không hỏi lại)
- 4B @ 768 (Copilot): trọng số đã lớn hơn cả card.
- Ngưỡng `allocated` 5,2–5,4 GB (Grok): bỏ qua 1,48 GB nền.
- "4B ≈ 6 GB" (Grok): số đo 8,27 GiB.
- Dự toán hơn 2 giờ (Copilot, GPT): dựa số 51 s phiếu đưa, không phải tốc độ đo được.
- Lặp 2 lượt mọi điều kiện (Copilot): dùng ≥ 100 ảnh khác nhau cho ứng viên có giá trị hơn.
- 8,5 / 10 (Copilot): không có tiêu chí.

## 6. Việc tiếp theo
- Andy quyết §4 → sửa EXP-003 v0.2 + đính chính SRS-P1-005 → chép model → `bench.py` → thử khô → chạy.
- Lưu ý ngoài phạm vi: LVL-EXP-017 ghi Qwen zero-shot trên LineVue gần như không phân biệt ảnh lỗi / tốt (TPR − FPR 0,00–0,27, thước v1.5). QĐ 29 lấy zero-shot làm baseline chính; EXP-004 phải đọc kỹ số này.

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.1 | 2026-10-30 | Tạo từ trả lời Copilot (Andy Tin #437). GPT, Grok chưa có |
| v0.2 | 2026-10-30 | Thêm Grok, GPT (Andy Tin #439) + kiểm V0 trên máy: trọng số, VRAM, số LVL-EXP-017, processor. Đổi đề xuất: nf4 là cấu hình chính của 4B, 6 điều kiện theo `max_pixels` |
