# ALN-CONS-042 — Tổng hợp tư vấn: README E1 (ALN-EXP-019) — GPT tìm vùng, luật chấm, cổng dừng D6
ID: ALN-CONS-042 | Version: v1.0 | Status: APPROVED | Date: 2026-11-02
Loại: TỔNG HỢP TƯ VẤN
Liên quan: phiếu [ALN-CONS-041](ALN-CONS-041_20261102_CONSULTATION_REQUEST_E1_GPT_TIM_VUNG.md) v0.2 · [ALN-EXP-019](../../../experiments/ALN-EXP-019_20261102_E1_GPT_TIM_VUNG/README.md) v0.2 · ALN-132 · **QĐ 94** · CONS-040 v1.1 X2
Nguồn tư vấn: GPT (1 nguồn, 4 lượt có tranh luận với Claude) — nguyên văn ở `ALN-CONS-041/` (không sửa). Grok / Copilot: chưa gửi.
Dự án: AutoLine (project_id: autoline)

<!-- Andy #737–#741 (phiên 16): đọc lần lượt GPT.md dòng 1–285 · 286–484 · 487–534 · 536–552; #741 "ok" → QĐ 94 + tổng hợp này + README v0.2.
     APPROVED = phần Andy đã "ok" (QĐ 94 + cách làm README v0.2); 2 câu còn mở ghi §4. Một nguồn → không có đồng thuận độc lập (C4). -->

## 1. Nguồn tư vấn
| Nguồn | Tệp nguyên văn (byte, sha256) | Trả lời cho câu hỏi nào | Ngày |
|---|---|---|---|
| GPT | [ALN-CONS-041/gpt_20261102.md](ALN-CONS-041/gpt_20261102.md) — sha256 `ccc48dc98e7f17e880275c23896e035dcd1b9a993660fa983f4f8fde9c75cc59`, 552 dòng (chép byte từ `Andy_Note/GPT.md`) | phiếu CONS-041 v0.2 Q1–Q12 + O1–O6 (dòng 1–484) · phản biện bảng D6 của Claude (487–534) · chốt (536–552) | 2026-11-02 |

## 2. Phân tích từng báo cáo
### 2.1 GPT
- **Ý chính:** E1 không chỉ đo F1 — phải trả lời **3 câu riêng**: (1) GPT tìm được bao nhiêu vết · (2) tạo thêm bao nhiêu box sai · (3) các box đó có giúp người sửa nhanh hơn không — câu (3) **chỉ E2 / E3 trả lời**, không suy từ F1. E1 = cổng sàng lọc pilot, không phải quyết định chiến lược.
- **Đề xuất cụ thể:** `defect_hit_rate` (số chính câu 1, cần `defect_id`) · `FP / ảnh` (số chính câu 2, cờ `OPERATIONAL_BURDEN_WARNING`) · `image_hit_rate` (bổ trợ) · `bat_dinh` (a) chính + (b) độ nhạy · chạy lại dải cáp cả 25 ảnh + `crop_edge_risk` · manifest từng lượt gọi + request ID + chi phí thật · prompt "một vết liên tục = một box" · D6 trên IoU 0,5 + KTC theo video, ghép tâm chỉ chẩn đoán · bỏ ngưỡng ΔF1 0,05 · Hydro bắt buộc 226 + 40, báo 4 nhóm, đoạn "vai trò Hydro" · không cửa sổ trượt · cỡ mẫu chiến lược ~60–100 ảnh / 20–30 video rồi 100–200 vết (mục tiêu lập kế hoạch, không phải ngưỡng).
- **Điểm mạnh:** tách 3 câu hỏi; phát hiện thiếu `defect_id`; D6 phải áp cho đúng cấu hình vào E3; nhận sai và rút đề xuất AND khi bị phản biện (dòng 538).
- **Điểm yếu / sai:**
  - "Tổng là 592 lượt, không phải 598" — **SAI**: 598 = 50 + 10 + 532 + 6 lượt thử khô (V0, README §3.4). Ý lập manifest vẫn nhận.
  - "389 box thuộc 114 defect groups" — **SAI**: 226 khung có **193 nhóm vết · 114 cụm · 18 video** (V0, Claude tính bằng loader EXP-016 + `split_hydro_lock.json`).
  - Bootstrap Hydro theo video — **SAI đơn vị**: 33 / 114 cụm trải > 1 video (cùng vết quay ở nhiều lượt) → theo video tách đôi một vết; giữ **theo cụm** (V0).
  - Toạ độ pixel (nhắc 2 lần) — lập luận yếu: làm tròn 0–1000 lệch ≤ 0,5 đơn vị ≈ 0,54 px / cạnh (dải cao 1.080 px) — nhỏ so với box 10 px; pixel rủi ro hơn khi API thu nhỏ ảnh (V1 suy luận).
  - Câu prompt "Do not invent defects from ordinary strand patterns, reflections, shadows…" — lệch F05 (trung tính, "mọi vết kể cả nhẹ"); là câu chống FP.
  - "OpenAI phân biệt detail `high` và `original`" — **chưa kiểm** (V3); không dùng làm căn cứ, kiểm bằng lượt thử khô.
  - Lượt 3 (dòng 487–534): TIẾP cần **VÀ** — biến cổng sàn QĐ 91 thành cổng đạt; GPT tự rút ở lượt 4.

## 3. So sánh các báo cáo
| Chủ đề | GPT | Claude kiểm chứng | Kết luận |
|---|---|---|---|
| 3 câu hỏi E1 | tách rõ, câu 3 chỉ E2 / E3 | khớp mối lo 3 của Andy (#736) | **Nhận** → README §1 |
| `defect_id` | bắt buộc trước khi gọi "recall theo vết" | V0: 7 cặp box cùng lớp nối / chồng ở 5 ảnh (P01, P02, P03, P05, P10) | **Nhận** — Andy xác nhận cặp nào cùng vết (mở) |
| Chỉ số | defect-hit chính · FP / ảnh chính · image-hit bổ trợ | — | **Nhận** |
| `bat_dinh` | (a) chính + (b) độ nhạy; box bao trùm → cờ | 6 / 7 vùng "không phải lỗi" ở một ảnh (P09) | **Nhận** |
| Dải cáp | chạy lại cả 25, `crop_edge_risk` | rẻ (GPU vài phút) | **Nhận** |
| D6 | IoU 0,5 + KTC theo video; DỪNG = cận trên cả hai dưới sàn; TIẾP: AND → rút, chọn bảng 4 trạng thái | OR = phần bù đúng của điều kiện dừng; AND chặn E3 | **QĐ 94** |
| ×1 / ×2 | bỏ ΔF1 0,05; chọn theo hit / FP / chi phí; không phân biệt → rẻ hơn | luật mơ hồ → cần đăng ký trước | Nhận bỏ 0,05; **luật hoà còn mở** |
| Toạ độ | pixel | 0–1000 đủ chính xác, an toàn hơn | **Giữ 0–1000** (QĐ 94) |
| Hydro | bắt buộc 226 + 40; 4 nhóm; không đổi mẫu; bootstrap theo nhóm / video | đơn vị đúng = cụm | **Nhận**, bootstrap theo **cụm** |
| Cửa sổ trượt / nguyên khung | không trong E1 | — | **Nhận** (O2 a, O3 a) |
| Cỡ mẫu chiến lược | 60–100 ảnh / 20–30 video → 100–200 vết | V3 (GPT tự ghi là mục tiêu lập kế hoạch) | Ghi tham khảo, **không** vào tiêu chí |
Một nguồn → không có đồng thuận độc lập (C4); các điểm Claude nhận dựa trên kiểm V0 hoặc lý lẽ đã nêu.

## 4. Phương án tốt nhất + kế hoạch thử nghiệm đề xuất
- **Phương án (đã duyệt — QĐ 94 + Andy "ok" #741):** sửa README E1 → v0.2 theo §3: 3 câu hỏi · `defect_hit_rate` / `FP / ảnh` / `image_hit_rate` · `bat_dinh` (a) + độ nhạy (b) · dải cáp chạy lại 25 ảnh + `crop_edge_risk` · D6 4 trạng thái (IoU 0,5 + KTC video, cấu hình vào E3) · toạ độ 0–1000 thô · Hydro bắt buộc 4 nhóm, bootstrap theo cụm · manifest lượt gọi · prompt thêm luật "một vết liên tục = một box" (không thêm câu chống FP).
- **Cần thử nghiệm:** có — chính là ALN-EXP-019 (E1).
- **Andy cần quyết (còn mở):**
  1. ~~×1 / ×2 khi hoà~~ → **×1** (Andy #744, thay #742 "×2"): chi phí / độ trễ thấp hơn; quyết định vận hành, không phải kết luận ×1 tương đương ×2; ×2 lợi rõ ở vết nhỏ / công sửa → xem lại.
  2. `defect_id`: xem 7 cặp box và xác nhận cặp nào cùng một vết (vẫn mù — chưa thấy đầu ra GPT tìm vùng).
  3. Duyệt README E1 v0.2 (Gate 1).

## 5. Không nhận — vì sao (để lần sau không hỏi lại)
- Toạ độ pixel — 0–1000 đủ chính xác (≈ 1 px / đơn vị theo chiều dài dải), an toàn khi API thu nhỏ ảnh.
- Câu chống FP trong prompt — lệch F05; đổi mục tiêu đo (tìm vết) thành thận trọng.
- TIẾP cần VÀ — GPT đã rút; biến cổng sàn thành cổng đạt.
- Bootstrap Hydro theo video — cụm trải nhiều video; đơn vị đúng là cụm.
- Số "592 lượt" và "114 defect groups" — sai số liệu (§2.1).
- Mở rộng mẫu LineVue ngay trong E1 — GPT cũng khuyên không; để lô sau.

## 6. Việc tiếp theo
- Claude: README E1 v0.2 (cùng lượt) → Andy duyệt (Gate 1) + trả lời 2 câu mở.
- Sau duyệt: `config.yaml` + `e1.py` + test → dải cáp 25 ảnh (GPU) → Andy xem → thử khô (so token ×1 / ×2) → E1-LV → D6 → Hydro → báo cáo + sổ cái.
- Tuỳ Andy: gửi phiếu CONS-041 cho Grok / Copilot (chưa gửi).

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v1.0 | 2026-11-02 | Tạo + APPROVED cùng QĐ 94 (Andy #741 "ok"): 1 nguồn GPT 4 lượt; nhận / không nhận; 3 câu còn mở |
