# ALN-CONS-071 — Phiếu xin tư vấn: cold start zero-shot + gold riêng từng khách + "so hồ sơ đặc tính" khi có dữ liệu / loại cáp mới
ID: ALN-CONS-071 | Version: v0.1 | Status: **DONE** — Grok + GPT trả lời → [báo cáo tổng hợp v1.0](ALN-CONS-071_20261114_CONSULTATION_REPORT_TONG_HOP_COLD_START_HO_SO.md) | Date: 2026-11-14
Loại: PHIẾU YÊU CẦU
Gửi: GPT · Grok · Copilot (đã tư vấn CONS-070 — tệp này tự đủ; AI mới gửi kèm `ALN-REF-013`)
Ai soạn: Claude (AutoLine), theo Andy Tin #1606–#1608 (*"đưa vào, tôi gửi tư vấn"*)
Liên quan: ALN-CONS-070 (kiến trúc Andy — QĐ 313) · ALN-RPT-046 §3.0 / §4b · EXP-019 / 044 / 095 / 121 · QĐ 201 / 295 / 298 / 311

---

## 0. Đọc trước — một đoạn
QĐ 313 đã duyệt kiến trúc Andy cho **Stage 1–2**: tiêu chuẩn pixel dẫn đường + thước → nhãn người xác nhận → train RF-DETR 1 lớp + bộ gọi lớp riêng. Phiếu này hỏi phần **đầu và phần mở rộng**: (1) **cold start** cho khách / loại cáp mới — chỉ khai báo class card + prompt, VLM zero-shot vẽ nháp, người sửa vài chục mẫu tới khi "good enough" thì sang Stage 1; (2) **gold set** trong kiến trúc mới — không mượn GT Hydro cho LineVue; (3) cơ chế **"so hồ sơ đặc tính"**: data mới vào → AutoLine đo đặc tính → so hồ sơ đã có (Hydro, LineVue cáp A / B / C) → trong dải thì dùng hồ sơ cũ, lệch ngưỡng thì tạo hồ sơ mới + hiệu chỉnh, khác lớp thì khai báo lớp mới.

## 1. Andy nói (nguyên văn rút gọn)
> *"ngay từ đầu với ít vài chục mẫu và chỉ cần khai báo prompt và class card là cho image vào cho đến khi human review ok good enough thì chuyển stage 1? … trong đề bài có đề cập gold set! nếu đi theo hướng cũ dùng ground truth của hydro áp cho linevue là không phù hợp… nhưng với kiến trúc mới andy thì bất cứ loại nào chỉ cần định nghĩa sơ bộ, ví dụ khi có data mới thì autoline sẽ có phần detect đặc tính kỹ thuật data mới để xác định tiêu chuẩn kỹ thuật của data mới, so sánh với autoline và điều chỉnh. nếu trong cùng ngưỡng thì đưa vào dải. nếu khác ngưỡng hay khác classes thì biết đưa vào phù hợp. giống như hydro và linevue"* (Tin #1607)

## 2. Lưu đồ khách (3 slide James) và vị trí hiện tại
| Giai đoạn | Nguồn nháp | LineVue |
|---|---|---|
| Cold start (slide 1): Define class → zero-shot nháp → người gán tập nhỏ → **gold (không train)** → "Good enough?" | VLM + class card / prompt; model Hydro 1 lớp là ứng viên | đã qua (GPT zero-shot E1 + Andy vẽ pilot 25 ảnh → `p23_hydro1`) |
| Stage 1 (slide 2) | detector nháp → tiêu chuẩn → người xác nhận | **đang ở đây** |
| Stage 2 (slide 3) | train lại trên nhãn chuẩn → vòng cải thiện | chưa (QĐ 313: train chưa duyệt chạy) |

## 3. Số liệu liên quan
| Mục | Số | Nguồn |
|---|---|---|
| GPT zero-shot tìm vết LineVue | nháp một phần: bắt vết to rõ; trần mềm ~2 box / ảnh; 8–9 / 24 ảnh trả 0 box | EXP-019 / RPT-013 |
| GPT chọn lớp theo class card (Hydro, 7 lớp) | top-1 macro 0,579 | EXP-017 |
| Qwen3-VL local gọi lớp LineVue | **chưa thử** — EXP-121 DRAFT (class card REF-017, zero / few-shot, 0 USD) | ALN-316 |
| GPT trả tiền | không dùng (QĐ 201: chỉ máy cục bộ RTX 2060 6 GB) | |
| Ngưỡng đặc tính giữa nguồn | **0 / 8** lớp giữ ngưỡng z chung Hydro ↔ LineVue; **8 / 8** đạt trong từng nguồn; deposit + scratch **cùng chiều** 2 nguồn, khác mức (vd nhám scratch z 0,47 Hydro ↔ 1,03 LineVue) | EXP-095 |
| Đặc tính đổi chiều theo cáp | coh Hydro cáp 1 AUC 0,72 · cáp 2 0,12; L_tb Hydro 0,85 ↔ LineVue 0,41 | QĐ 298 |
| Máy tự đo cỡ cáp | bề rộng sợi A 69 · B 56 · C 44 px (bảng theo video + đo ảnh + theo bề rộng dải) | EXP-044 |
| Gold hiện có | Hydro chuyên gia (box + mask, vẽ theo mắt) · LineVue E3 20 ảnh (Andy vẽ, chưa theo quy chuẩn — CA-048) · test `inspection_14` niêm phong | V3 |

## 4. Đề xuất Claude (để AI phản biện)
1. **Cold start** = class card + prompt → VLM zero-shot (Qwen local) + model nền RF 1 lớp làm ứng viên + tiêu chuẩn pixel (hồ sơ gần nhất) → người sửa → khi đủ vài chục ảnh có nhãn **và** chấm trên gold đạt "good enough" → Stage 1.
2. **Gold mỗi khách**: tập nhỏ (~20–30 ảnh, ≥ 5 video), vẽ theo quy chuẩn V4, khoá hash, **không train**; dùng chấm "good enough" + kiểm hồ sơ; không mượn GT nguồn khác.
3. **So hồ sơ đặc tính** (chưa có code): đo phân bố đặc tính **nền** (bề rộng sợi, L*, C*, nhám, coh…) + **vết trên nháp** của data mới → khoảng cách tới từng hồ sơ có sẵn → trong dải: dùng hồ sơ cũ · lệch: tạo hồ sơ mới, hiệu chỉnh ngưỡng bằng vài ảnh người xác nhận · lớp mới: class card + định nghĩa sơ bộ.

## 5. Câu hỏi xin tư vấn
| # | Câu hỏi |
|---|---|
| Q1 | Mô tả cold start ở §4.1 đúng với slide 1 James chưa? "Good enough" nên đo bằng gì (R / P trên gold · giờ người / ảnh · tỉ lệ người sửa) và ngưỡng chuyển Stage 1 đặt thế nào khi chỉ có vài chục ảnh? |
| Q2 | Zero-shot cho khách mới khi **không được dùng GPT trả tiền**: Qwen3-VL 2B / 4B local có đủ làm nguồn nháp + gọi lớp không? Nếu không, thứ tự thay thế hợp lý (model nền RF Hydro 1 lớp · tiêu chuẩn pixel · DINOv2 few-shot) là gì? |
| Q3 | **Gold riêng từng khách**: cỡ tối thiểu, cách chọn (theo video, trước khi ai xem ảnh), ai vẽ, có cần 2 người? Gold Hydro còn vai trò gì trong kiến trúc mới? |
| Q4 | **So hồ sơ đặc tính**: đo những đặc tính nào để nhận "cùng loại cáp / cùng nguồn"? Dùng khoảng cách gì (z theo hồ sơ · Mahalanobis · kiểm định phân bố · phân cụm) và ngưỡng "trong dải" đặt thế nào khi mỗi hồ sơ chỉ có vài video? |
| Q5 | Khi lệch ngưỡng: hiệu chỉnh ngưỡng cần bao nhiêu ảnh người xác nhận? Có thể chỉ dịch mức (giữ chiều) như deposit / scratch ở EXP-095 không? Khi đặc tính **đổi chiều** (coh, L_tb) thì xử lý thế nào? |
| Q6 | Nhận **lớp mới / khác lớp** (vd LineVue có abrasion, Hydro không): máy phát hiện "vết không khớp hồ sơ lớp nào" ra sao (cờ OTHER / novelty) để người khai báo lớp mới? |
| Q7 | Rủi ro lớn nhất của cơ chế so hồ sơ (vd gán nhầm hồ sơ → ngưỡng sai trên cả lô) và cách kiểm tự động? |

## 6. Đầu ra mong muốn
Bảng trả lời Q1–Q7 (đồng ý / không / điều kiện + căn cứ + mức chắc) · quy trình cold start → Stage 1 cho khách mới (5–7 bước, có tiêu chí chuyển) · thiết kế tối thiểu của "so hồ sơ đặc tính" (đầu vào · phép đo · quyết định · kiểm).

## Lịch sử
| Version | Ngày | Thay đổi |
|---|---|---|
| v0.1 DRAFT | 2026-11-14 | Tạo (Andy Tin #1608 "đưa vào, tôi gửi tư vấn") |
