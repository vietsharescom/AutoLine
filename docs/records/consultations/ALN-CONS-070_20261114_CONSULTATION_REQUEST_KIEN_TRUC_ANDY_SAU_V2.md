# ALN-CONS-070 — Phiếu xin tư vấn: kiến trúc "tiêu chuẩn pixel dẫn đường + train học tiếp" cho tự động gán nhãn lỗi cáp — đi tiếp thế nào sau V2?
ID: ALN-CONS-070 | Version: v0.1 | Status: **DONE** — Andy gửi; Copilot + GPT trả lời (Grok không chờ) → [báo cáo tổng hợp](ALN-CONS-070_20261114_CONSULTATION_REPORT_TONG_HOP_KIEN_TRUC_ANDY.md) v1.0 | Date: 2026-11-14
Loại: PHIẾU YÊU CẦU
Gửi: GPT · Grok · Copilot. **Tệp tự đủ.** AI chưa từng tư vấn dự án → gửi kèm `docs/records/references/ALN-REF-013_20261101_BOI_CANH_DU_AN_CHO_AI_TU_VAN.md`.
Ai soạn: Claude (AutoLine), theo yêu cầu chủ dự án Andy Phan (Tin #1600: *"viết consultation request về vấn đề này nghiêm túc — gồm những vấn đề Andy đang làm, kiến trúc mới, kết quả đặc tính và thử train thế nào, prompt zero-shot… gom hết tổng thể và đi tiếp sau V2"*).
Liên quan: ALN-CONS-066 / 067 / 069 · ALN-RPT-046 v1.5 (kế hoạch V1–V19) · REF-018 V3 · RPT-038 §9b T26–T34 · QĐ 119 / 201 / 297–312.

---

## 0. Đọc trước — một đoạn
Dự án AutoLine tự động gán nhãn lỗi dây cáp điện cao thế (ảnh kiểm tra dọc cáp). Mục tiêu **không** phải một model "đẹp số", mà là **bớt công người gán nhãn** (thước cuối = công người / ảnh, QĐ 119): máy điền sẵn box + lớp (+ mask), người chỉ xác nhận / sửa. Sau nhiều tuần, chủ dự án Andy kết luận: **ground truth vẽ tay (kể cả chuyên gia Hydro) không đủ chuẩn để model học** — box vẽ theo cảm nhận mắt, không theo pixel; vết nhỏ / vết lạ ngoài định nghĩa không được vẽ; detector học trên nhãn thiếu đó nên chấm thấp chính các vết thật. Andy đề xuất **kiến trúc mới (§2)**: đi từ **bản chất pixel của từng loại lỗi** → **tiêu chuẩn kỹ thuật** → code tiêu chuẩn vào pipeline sau detector → **sinh nhãn theo tiêu chuẩn, người xác nhận** → **train detector học tiếp trên nhãn chuẩn** → tiêu chuẩn làm thông số dẫn đường + thước, model học đặc trưng nâng độ chính xác. Chúng tôi xin ý kiến phản biện có căn cứ: kiến trúc này đúng / sai ở đâu, và **thứ tự việc sau bước V2** nên thế nào.

## 1. Bối cảnh tối thiểu
| Mục | Nội dung |
|---|---|
| Dữ liệu | **Hydro-Québec** (chuyên gia vẽ box + mask, 7 lớp, có mức độ S1; cáp nền xanh, nằm ngang) · **LineVue** (khách; 2.241 ảnh / 17 video; cáp dọc, sáng tối thay đổi; nhãn box do Andy vẽ, chưa theo quy chuẩn) |
| Lớp LineVue đang dùng | scratch (gồm gouge) · deposit (overheat) · abrasion · crushed · OTHER (nhô / rộp / chưa định nghĩa) — cây lớp V1 v1.1 |
| Detector | **RF-DETR Small, 1 lớp `defect`**, khởi tạo Hydro, train trên pilot LineVue (`p23_hydro1`); chạy theo ô trên dải cáp (Qwen3-VL tìm dải + SAM 3 mask) |
| Đầu ra RF | mỗi box: toạ độ `[x, y, w, h]` + điểm tin (0–1). **Không** lưu embedding nội bộ |
| Máy | RTX 2060 6 GB + CPU máy Andy. **Không tốn tiền GPU thuê / GPT** (QĐ 201) |
| Luật cứng | gold không bao giờ train · nhãn LineVue v1.5 cũ khoá, không dùng (QĐ 92) · test cuối `inspection_14` niêm phong, nghiệm thu `inspection_09` (QĐ 295) |
| Tập đo hiện có | pilot 23 ảnh / 76 vết / 15 video (RF dự đoán ngoài fold theo video) · Q4 30 ảnh / 55 vết (chung video với pilot → chỉ chẩn đoán) · E3 gold 20 ảnh (bảo vệ) |

## 2. Kiến trúc Andy (đề xuất mới — chưa thành QĐ)
```
Ảnh → dải cáp → RF-DETR (giữ HẾT box, không gate / không cắt top-k / không gộp)
    → đo đặc tính kỹ thuật trên từng box (pixel: dài / rộng theo sợi, tương phản, vết tối / sáng, hướng so sợi, nhô / lõm, nhám…)
    → so TIÊU CHUẨN (định nghĩa dương từng lớp + định nghĩa âm: mép sợi, bóng, phản xạ, nền)
    → giữ + điền lớp / cờ "không chắc" / chuyển xuống tầng "xem thêm" (KHÔNG xoá)
    → người xác nhận (L1)  ──►  nhãn chuẩn (gồm vết nhỏ / lạ GT cũ thiếu)
    → TRAIN RF-DETR học tiếp trên nhãn chuẩn  ──►  vòng lặp
Tiêu chuẩn = thông số dẫn đường + thước kiểm · model + train = học đặc trưng, nâng độ chính xác · gold (không train) = thước cuối
```
Ba bước Andy nêu (Tin #1598): **(1)** người + Claude + model khảo sát toàn bộ tính chất lỗi từ pixel (đang làm) · **(2)** có tiêu chuẩn → code tích hợp sau RF-DETR + train dữ liệu cho học tiếp · **(3)** tiêu chuẩn là lõi dẫn đường; model + train cải thiện độ chính xác. Nguyên tắc Andy (Tin #1599): **không hạn chế / khoá box đi vào**.

## 3. Andy đã và đang làm gì (bước 1 — khảo sát pixel)
| Việc | Kết quả |
|---|---|
| Sổ đặc tính **REF-018 V3** (V2 xong 14/11) | 4 phần: A định nghĩa lỗi · B quy chuẩn vẽ (DENSE_REGION, box mảnh, liên kết id) · C **70 đặc tính máy đo** (28 khái niệm, 8 họ công thức; mỗi dòng có vùng đo, nguồn, p10 / p50 / p90, trạng thái) · D **đặc tính được dùng vào việc gì** (gắn cờ / xếp hạng / gọi lớp / chấm mức / loại box — quyền theo mức bằng chứng). Hiện: 21 / 70 MEASURED, **0 / 70 đủ quyền loại box** |
| Ngưỡng "mắt người ↔ máy" (QĐ 300) | thang 35 px / sợi: con người không zoom như kính hiển vi; xước dài nhiều chấm li ti = **1 vết** |
| Cây gom 4 bước (QĐ 302 / 308 / 309) | b1 vùng li ti → điền sẵn L1 · b2 xước dài thon → tự gán · b3 vết ngắn < 1,5 sợi → vẽ sẵn + cờ · b4 còn lại → người, cờ nghi nhô |
| Andy chấm mù nhiều tấm | 40 ô + 34 ô vùng li ti · 3 vòng × 50 box lớp · nhô / lõm · vết nhỏ |

## 4. Kết quả đặc tính / ngưỡng (đo trên box **đã là vết**)
| Việc | Số | Ghi chú |
|---|---|---|
| Xước dài thon → gom 1 vết | **14 / 15** đúng; tự gán trọn 27 / 27 (12 % box) | luật rộng ≤ 0,52 sợi, dài ≥ 1,5, tương phản ≤ 0,67 |
| Vùng li ti (cờ B ≥ 0,19 sợi) | R **0,89** · P 0,62 · F1 0,73 (34 ô); bỏ-1-video 0,56 / 0,56 | → điền sẵn L1 (QĐ 308) |
| Vết ngắn: vẽ / không vẽ (rộng 0,15–0,58 sợi) | F1 **0,92** bỏ-1-vết (16 vết; 3 mẫu "không vẽ") | ngưỡng tạm (QĐ 309) |
| Nhô ↔ lõm (S + B2 bóng hai biên) | mẫu Andy 3 / 3 | KHÔNG ĐẠT tiêu chí lớp (EXP-116) |
| Khoét ngắn ↔ vết nhỏ (độ sâu hõm) | AUC 0,77 (đảo chiều) | KHÔNG ĐẠT (EXP-117) |
| Gọi lớp scratch / deposit / abrasion (DINOv2 + logistic, 345 box Andy, bỏ-1-video) | accuracy **0,74** · macro-F1 0,68 · F1 scratch 0,85 · deposit 0,70 · **abrasion 0,49** | thêm vòng chấm không tăng (QĐ 306); box tin ≥ 0,966: P 0,94 trên 48 % box |
| Hydro (mask chuyên gia) | độ nhám vết ↔ nền AUC 0,89 · góc trục lệch sợi AUC 0,97 | |
| **Ngưỡng đổi chiều theo cáp / nguồn** | coh Hydro cáp 1 AUC 0,72 · cáp 2 **0,12**; L_tb Hydro 0,85 ↔ LineVue 0,41 (QĐ 298) | không gộp ngưỡng giữa cáp |

## 5. Kết quả detector + "luật xoá" (vấn đề cấu trúc)
| Thử nghiệm | Kết quả |
|---|---|
| RF giữ mọi box (sau lọc trùng IoU 0,5 + dải cáp) | **R@IoU 0,3: 0,95 pilot · 0,97 Q4** (IoU 0,5: 0,72 / 0,59) nhưng **~97–109 box / ảnh**, P 0,02–0,03 (~3 box đúng / ảnh) |
| Luật cũ (gate cả ảnh 0,3 · top-7 · gộp vết dài) | R chỉ 0,42 / 0,38; gate bỏ trắng 7 / 23 · 14 / 30 ảnh có lỗi (vết mất do gate là vết **to**, dài trung vị 5,4 sợi) |
| EXP-119 bỏ luật xoá → cấu hình **B** (QĐ 311, đang dùng) | R 0,53 / 0,52 · 0 ảnh trắng · xoá 1,5 → 4,5 box / ảnh · thao tác 3,4 → 6,0 |
| Phân bố hạng box đúng (B, điểm RF) | hạng 1–7: 52 % · **8–15: 18–22 %** · 16–50: 13–17 % · > 50: 5–6 % · RF không có box: 3–5 % |
| Xếp hạng lại (EXP-106 / 108 / **120**: logistic RF + hình học + pixel; DINOv2-kNN; gradient boosting) | **KHÔNG ĐẠT cả 3** — không bớt box xoá; EXP-120 pilot xoá 4,48 → 4,70; Q4 (chẩn đoán) R@7 +0,08 |
| Lọc trùng + lọc dải cáp | **0 / 317** vết mất ở 2 bước này |

## 6. Thử train lại đã làm
| Lần | Cách | Kết quả |
|---|---|---|
| EXP-021 / 022 | RF-DETR ô dải, khởi tạo COCO ↔ checkpoint Hydro | Hydro khởi tạo +0,19–0,21 → chọn `p23_hydro1` |
| EXP-049 / 050 | train lại trên pilot + L01 + 13 box Andy (nhãn box tay) | không thắng `p23` |
| EXP-063 | train lại lần 4 | thua `p23` |
| Nhận định (Andy, T34) | train lại thua vì **học lại đúng nhãn box tay thiếu** (≈ 22 % box bị xoá là vết thật chưa vẽ — EXP-045; vết thật bị RF chấm 0,06–0,12) | → cần nhãn sinh theo tiêu chuẩn pixel |

## 7. Prompt / zero-shot đã thử (ô 1 "Define class" của lưu đồ khách)
| Lần | Cách | Kết quả |
|---|---|---|
| E1 / EXP-019 | GPT zero-shot tìm vùng lỗi (prompt v2.3) | nháp một phần: bắt vết to rõ; trần mềm ~2 box / ảnh |
| EXP-017 (Hydro) | GPT chọn 1 trong 7 lớp theo class card (M1) ↔ thuộc tính + luật (M2) | M1 top-1 macro **0,579** · M2 0,252 |
| EXP-039 (Hydro) | GPT gọi tên mở | không dùng được để điền lớp |
| RPT-030 (LineVue) | GPT gọi tên 702 ảnh | gouge / scrape / abrasion lẫn lộn |
| Class card LineVue REF-017 v0.2 | đã duyệt (QĐ 175) | **chưa máy nào dùng để gọi lớp trên LineVue** |
| Qwen3-VL local (2B / 4B) | chỉ dùng tìm dải cáp; tìm vết thất bại | **chưa thử gọi lớp** → EXP-121 DRAFT (class card + zero / few-shot, 0 USD) |
| Hiện tại | QĐ 88 dừng nhánh GPT; QĐ 201 cấm tốn tiền GPT | cổng lớp = DINOv2 học từ nhãn Andy |

## 8. Kế hoạch hiện có sau V2 (ALN-RPT-046 v1.5)
V1 cây lớp ✅ · **V2 sổ đặc tính REF-018 V3 ✅** · V3 kiểm kê + chia tập theo video ✅ (rà lại 14/11) · **V4 Bước 0** quy chuẩn vẽ box (EXP-113 APPROVED: trang vẽ HTML, 30–50 thẻ mẫu, ngưỡng ghép, 3 ca thử, khoá hash) — chưa làm · V5 / V7 đo lại đặc tính theo quy chuẩn · V11 gom cụm + tách lớp trong vùng · V14 tra cứu đặc tính · V19 nghiệm thu cuối trên `inspection_14`.
Việc mở: **ALN-317** (code tiêu chuẩn sau RF trên kho box RF — chưa có ngưỡng âm) · **EXP-121** (Qwen + class card) · V4 Bước 0.

## 9. Câu hỏi xin tư vấn
Trả lời từng câu, nêu **căn cứ** (số trong phiếu, tài liệu, kinh nghiệm thực tế) và **mức chắc chắn**; nói rõ chỗ không đồng ý.
| # | Câu hỏi |
|---|---|
| Q1 | Kiến trúc §2 (tiêu chuẩn pixel dẫn đường → sinh nhãn theo tiêu chuẩn → người xác nhận → train detector học tiếp) có **đúng hướng** cho mục tiêu bớt công người không? Điểm yếu lớn nhất? So với cách thông thường (vẽ GT tốt hơn rồi train) thì hơn / kém ở đâu? |
| Q2 | **Định nghĩa âm** (mép sợi, bóng, phản xạ, nền) bằng số: nên xây thế nào khi ~94 / 97 box mỗi ảnh là rác và không có GT cho rác? Có nên dùng chính các box RF điểm cao bị người xoá làm mẫu âm? |
| Q3 | **Thứ tự sau V2**: V4 quy chuẩn vẽ box trước, hay ALN-317 (code tiêu chuẩn lên kho box RF) trước, hay song song? Việc nào chặn việc nào? |
| Q4 | **Train học tiếp trên nhãn sinh theo tiêu chuẩn**: làm sao tránh model học lại lỗi của tiêu chuẩn (vòng tự xác nhận)? Tỉ lệ người xác nhận / kiểm mù bao nhiêu là đủ? Nên train detector 1 lớp hay nhiều lớp? Có nên đưa đặc tính pixel vào làm kênh / đầu phụ của detector, hay giữ tiêu chuẩn tách rời sau detector? |
| Q5 | **Ngưỡng đổi theo cáp / nguồn** (coh, L_tb đổi chiều): hiệu chỉnh theo cáp thế nào khi khách mới chỉ có vài video? Chuẩn hoá ảnh trước (thang sợi 35 px, độ sáng) có đủ không? |
| Q6 | **Không hạn chế box vào** (Andy): giữ lọc trùng IoU 0,5 + lọc dải cáp (0 vết mất) nhưng lưu box bị bỏ — đồng ý? Với ~100 box / ảnh, tầng tiêu chuẩn + giao diện (xem thêm, xoá một lần box chưa xác nhận) có đủ để công người không tăng? |
| Q7 | **Zero-shot / class card**: có nên làm EXP-121 (Qwen3-VL local + class card gọi lớp, đặc biệt cứu abrasion F1 0,49) không? VLM local 2B / 4B trên GPU 6 GB có đáng kỳ vọng không? Vai trò hợp lý của VLM trong kiến trúc §2 là gì (gọi lớp · mô tả âm · sinh định nghĩa · không dùng)? |
| Q8 | **Thước đo** khi GT tay không đáng tin: nên chốt thước nào để quyết "kiến trúc §2 tốt hơn" — giờ người thật, mẫu chấm mù, gold Hydro, hay kết hợp? |
| Q9 | Có điểm nào trong phiếu cho thấy chúng tôi đang **đi sai hướng** hoặc lặp lại sai lầm (vd CONS-065: chỉnh luật giữ / bỏ box theo box vẽ tay)? |

## 10. Đầu ra mong muốn
1. Bảng trả lời Q1–Q9 (đồng ý / không / điều kiện + căn cứ + mức chắc).
2. **Thứ tự 5–8 việc tiếp sau V2**, mỗi việc có: mục đích · đầu vào · đầu ra · tiêu chí đạt · rủi ro.
3. Những gì **không nên làm**.

## Lịch sử
| Version | Ngày | Thay đổi |
|---|---|---|
| v0.1 DRAFT | 2026-11-14 | Tạo (Andy Tin #1600) — chờ Andy xem trước khi gửi |
