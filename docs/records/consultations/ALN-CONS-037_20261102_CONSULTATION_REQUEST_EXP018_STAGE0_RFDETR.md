# ALN-CONS-037 — Phiếu yêu cầu tư vấn: ALN-EXP-018 — chạy thử Stage 0 bằng RF-DETR 7 lớp train trên Hydro, đề xuất trên LineVue
ID: ALN-CONS-037 | Version: v0.1 | Status: DRAFT | Date: 2026-11-02
Loại: PHIẾU YÊU CẦU
Liên quan: ALN-EXP-018 v0.1 DRAFT · ALN-057 (kế hoạch S1) · CONS-028 F03 / F28 · QĐ 84–90 · ALN-RPT-011 · ALN-EXP-017
Nguồn được hỏi: tuỳ Andy (GPT · Grok · Copilot) — nguyên văn lưu `ALN-CONS-037/` (không sửa)
Dự án: AutoLine (project_id: autoline)

<!-- Andy #673: "viết cho tôi tư vấn request EXP-018, cập nhật tình hình mới nhất: thử nghiệm gì đạt / chưa đạt, GPT có tiến triển gì, define class thế nào, bố trí GPT theo thuộc tính có ổn không, đang muốn gì cho EXP-018 chi tiết". Dán NGUYÊN §1 (tự đủ). Theo mẫu mới (CA-022): có kế hoạch gốc + nguồn chính; KHÔNG ghi sẵn phương án đã chọn ở §1.4. Không đính ảnh khách. Số V0 = đọc từ tệp 2026-11-02. -->

## 1. Phiếu yêu cầu tư vấn (dán nguyên phần này cho AI)
Ai soạn: Claude AutoLine (trưởng kỹ thuật), theo yêu cầu Andy (chủ dự án). Dự án **thử nghiệm**, dữ liệu dùng được tự do (Hydro-Québec CableInspect-AD công khai; LineVue / Kinectrics cho phép).

### 1.1 Mục đích
AutoLine = pipeline tự gán nhãn lỗi trên ảnh dây cáp điện: **model đề xuất box + lớp → người sửa trên CVAT → train lại → lặp**; bộ chấm (gold) không bao giờ train. Chúng tôi sắp chạy **lần đầu "Stage 0"**: model nền **RF-DETR Small 7 lớp** train trên box chuyên gia Hydro → đề xuất trên ảnh **LineVue** (dây khác, không có chuyên gia). Nhờ bạn **rà thiết kế ALN-EXP-018 trước khi train** và chỉ chỗ sai / thiếu.

### 1.2 Hiện trạng
**(a) Kế hoạch gốc + nguồn chính hiện hành (biên bản kiến trúc đã duyệt):** **detector-first** — model nền RF-DETR 7 lớp Hydro là **nguồn đề xuất chính**; GPT / VLM chỉ **nguồn phụ, bỏ nếu không cải thiện**; người duyệt chốt lớp. Lý do lịch sử: dự án trước thử **Qwen zero-shot tìm vết F1 0,07–0,09 (thất bại)**, gọi tên bằng ảnh mẫu DINOv2 top-1 0,427 (dừng) → chuyển RF-DETR (dự án trước: R@10 0,52, P 0,59 trên nhãn cũ, thước khác — chỉ tham chiếu).

**(b) Define class (đã chốt):** 7 lớp + mức của chuyên gia Hydro: broken strand (partial / complete / extracted) · welded strand (superficial / partial / deep) · bent strand · long scratch · crushed · spaced strand · deposit (mỗi lớp light / important). Hydro chỉ công bố định nghĩa **mức**, không công bố định nghĩa lớp bằng chữ; luật cặp đã kiểm mù: bent ↔ spaced (16 / 18), spaced ↔ broken (17 / 20), spaced ↔ welded (24 / 27); **crushed ↔ long scratch / broken chưa có luật kiểm**. Kiến trúc bộ lớp linh động (danh mục lớp + hồ sơ bật lớp + 5 trạng thái ngoài lớp `not_defect` / `other_defect` / `uncertain` / `out_of_scope` / `not_assessed`, không phải lớp detector) đã code (đợt 1).

**(c) Thử nghiệm đã chạy:**
| Mã | Câu hỏi | Kết quả |
|---|---|---|
| EXP-011 | đo dịch chuyển khung LineVue để thu gọn khung | KHÔNG ĐẠT (độ dịch không cộng nhất quán: 18,6 % bộ ba đạt) |
| EXP-013 | vùng cáp nghiêng / thước lộ trên Hydro | KHÔNG ĐẠT phần đo — kết luận dùng cho chuẩn hoá ảnh |
| EXP-016 | đo bề rộng sợi Hydro, cặp lớp đi cùng | ĐẠT (1 sợi ≈ 12,3 % bề ngang cáp) |
| EXP-017 (N1) | GPT gọi tên lớp trên 236 vết chuyên gia Hydro: M1 chọn thẳng vs M2 thuộc tính + luật | KHÔNG ĐẠT giả thuyết M2 > M1 (M1 0,579 · M2 0,252) |
| Pilot T11 | luật vẽ áp được trên LineVue (Andy vẽ mù 25 ảnh: 82 box) | "đạt về vận hành" — không chứng minh bộ lớp đúng; vòng lặp bỏ |
| Chuẩn hoá ảnh Hydro (FID-003) | tách vùng cáp, tô nền, không mất lỗi | 4.798 / 4.798 PASS; máy kiểm: điểm ảnh cáp khớp gốc 100 %, dựng lại 2 lần khớp; broken strand: 62 box giữ < 50 % (box rộng phủ nền, thân sợi giữ — người xác nhận) |

**(d) GPT — tiến triển và vị trí hiện nay:** M1 (GPT chọn 1 trong 7) top-1 macro 0,579, theo lớp: spaced 68 / 81 · long scratch 22 / 24 · welded 11 / 17 · deposit 23 / 39 · broken 18 / 31 · **crushed 10 / 29** · **bent 2 / 15**. Đọc ngược (khi GPT gọi X, đúng X): spaced 0,89 · bent **0,15**. Trên LineVue (so nhãn người không chuyên): crushed 0 / 33 (gọi thành long scratch). **Bố trí GPT theo thuộc tính (M2: 12 câu yes / no / unclear → luật suy lớp) không ổn:** 116 / 236 vết không gọi được tên, chủ yếu vì GPT trả "unclear" nhất quán ở chi tiết nhỏ (chảy dính 25 · ép bẹp 21 · lớp sợi dưới 20 · khe 19 · vật bám 18). Quyết định: **M1 chỉ là gợi ý, người chọn lớp trước rồi mới thấy GPT; dừng đầu tư cải thiện GPT; đi tiếp detector.**

**(e) Dữ liệu cho EXP-018 (đã dựng, V0):** ảnh Hydro **gốc** (không tô nền — vì LineVue chưa có mask dải cáp, train tô nền rồi chạy LineVue nguyên nền sẽ lệch miền); ô 512 × 512, 4 ô / khung 1920 × 1080 theo trục x, y căn giữa thân cáp; box giữ khi ≥ 50 % trong ô; ô không box giữ 1 : 1. Chia khoá 5 fold theo cụm: **valid = fold 0** (1.144 ô, 675 box) · **train = fold 1–4 bỏ vùng đệm** (4.690 ô, 2.687 box). **502 / 3.864 box không vào ô** (ngoài dải 512 px quanh thân cáp — nhiều khả năng sợi đứt lòi xa — hoặc bị cắt > 50 %). Thử 1 epoch đang chạy để đo tốc độ. GPU RTX 2060 6 GB. Model RF-DETR Small, pretrain COCO, batch 2 · accum 8 · lr 1e-4 (công thức dự án trước).
**LineVue:** vết nhỏ (cạnh ngắn box trung vị 27,8 px vs Hydro 56–130 px); ≥ 3 dạng dây (đa số ít sợi bản rộng); 25 ảnh pilot có 82 box Andy vẽ mù (long scratch 39 · crushed 33 · deposit 9 · welded 1; không broken / bent / spaced) + 8 vùng "không phải lỗi / ngoài 7 lớp".

### 1.3 Vấn đề — cần tư vấn
- Thiết kế EXP-018 (§1.5) có đo được điều cần biết không, có lỗ rò / thiên lệch nào không.
- Cách dựng ô 512 + 502 box rơi ngoài ô: chấp nhận hay sửa trước khi train.
- Chạy model train trên Hydro sang LineVue (dây khác, vết nhỏ hơn, nền khác): kỳ vọng thực tế, cách suy luận (lưới ô cả ảnh), cách đọc kết quả khi nhãn LineVue là của người không chuyên.
- **Ngoài phạm vi:** đổi 7 lớp Hydro · quay lại cải thiện GPT · thương mại.

### 1.4 Hướng chúng tôi đề xuất — các phương án đang cân nhắc (ngang nhau, chưa chọn)
| Chủ đề | Phương án |
|---|---|
| Ảnh train | P1 ảnh gốc · P2 ảnh tô nền (cần mask LineVue lúc suy luận) · P3 cả hai thành 2 nhánh |
| Cắt ô | O1 4 ô / khung căn thân cáp (hiện tại) · O2 lưới ô phủ cả ảnh · O3 ô rộng hơn (vd 640 / 768) để giữ sợi lòi xa |
| Ô không box | N1 tỉ lệ 1 : 1 · N2 giữ hết · N3 0,5 : 1 |
| Số epoch / dừng | E1 theo thời gian đo được (vd 10–15) · E2 dừng sớm theo valid fold 0 |
| Suy luận LineVue | L1 lưới ô 512 chồng 10 % + NMS · L2 thu nhỏ cả ảnh · L3 ô theo dải cáp (cần EXP-015) |
| Đo trên LineVue | M1 so 82 box Andy (recall, lớp trùng, đề xuất trên vùng "không phải lỗi") · M2 Andy sửa 20 ảnh mới (giữ / xoá / thêm, phút / ảnh) · M3 cả hai |
| Ngưỡng điểm tin | T1 cố định (vd 0,3) · T2 chọn trên valid fold 0 · T3 báo nhiều ngưỡng |

### 1.5 Kế hoạch thử nghiệm EXP-018 (bản hiện tại)
| # | Câu hỏi | Đo gì | Tiêu chí |
|---|---|---|---|
| S1-a | đường chạy thông? | dataset → train → suy luận LineVue → so sánh (→ CVAT tuỳ chọn) | PASS khi chạy hết, mọi tệp có sha |
| S1-b | học được trên Hydro? | valid fold 0: recall / precision ghép tâm 1–1, IoU ≥ 0,3 và 0,5, **theo lớp** + mAP50 (số phụ) | mô tả, không ngưỡng |
| S1-c | trên LineVue tìm được gì? | 25 ảnh pilot: recall vết Andy · đề xuất / ảnh · lớp trùng · đề xuất trên vùng "không phải lỗi" | mô tả; nhãn người không chuyên |
| S1-d | sửa nhanh hơn vẽ? (tuỳ chọn) | 20 ảnh LineVue mới → CVAT → Andy sửa | INCONCLUSIVE (chưa có mốc giờ vẽ tay) |
Chọn checkpoint theo valid fold 0, không theo LineVue. Gold LineVue (2 video) không đụng. Kết luận mỗi dòng: PASS / FAIL / INCONCLUSIVE / NOT_RUN.

### 1.6 Câu hỏi + khuôn trả lời
- **Q1.** Mục tiêu + 4 câu S1-a…d có đúng việc cần biết ở lần chạy đầu không? Thiếu câu nào quan trọng?
- **Q2.** Chọn trong §1.4 "Ảnh train" + "Suy luận LineVue": phương án nào, vì sao? Rủi ro lệch miền Hydro → LineVue cụ thể là gì, đo thế nào?
- **Q3.** Cắt ô: O1 / O2 / O3? Xử lý 502 box rơi ngoài ô thế nào (chủ yếu sợi đứt lòi xa)?
- **Q4.** Ô không box N1 / N2 / N3? Số epoch / dừng sớm trên GPU 6 GB với ~4.700 ô?
- **Q5.** Đo S1-b: ghép tâm 1–1 + IoU 0,3 / 0,5 + mAP50 — đủ chưa? Báo theo lớp khi một số lớp ít mẫu (bent 163 box, welded 288 box toàn Hydro) thế nào?
- **Q6.** Đo S1-c bằng nhãn người không chuyên (82 box, LineVue không có broken / bent / spaced): đọc kết quả thế nào để không kết luận sai?
- **Q7.** Ngưỡng điểm tin T1 / T2 / T3?
- **Q8.** Có rò rỉ / thiên lệch nào trong chia train / valid hoặc trong việc dùng mask thân cáp (từ ảnh) chỉ để chọn vị trí ô?
- **Q9.** Sau EXP-018: nếu S1-c rất thấp, bước tiếp hợp lý là gì (thích nghi miền, vẽ thêm LineVue, ảnh tô nền…)? Nếu tốt, cổng "Good enough?" nên đo gì?
- **Q10.** Bố trí GPT hiện nay (M1 chỉ gợi ý sau khi người chọn; bỏ M2 thuộc tính) có hợp lý không khi detector là nguồn chính?

**Trả lời theo khuôn, mỗi Q:** Quan điểm · Lý do · Nguồn (link, trang) · Độ tin cậy (cao / vừa / thấp). **Bắt buộc:** chỉ ra chỗ chúng tôi có thể đang sai. Không chắc thì nói không chắc; không bịa nguồn.

## 2. Đã gửi cho ai · trả lời ở đâu
| Gửi cho | Ngày | Báo cáo tổng hợp trả lời |
|---|---|---|
| Copilot · GPT | 2026-11-02 | nguyên văn `ALN-CONS-037/` · tổng hợp [ALN-CONS-038](ALN-CONS-038_20261102_CONSULTATION_REPORT_TONG_HOP_EXP018_STAGE0.md) |

## 3. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.1 | 2026-11-02 | Soạn (Andy #673) theo mẫu có "kế hoạch gốc + nguồn chính", phương án ngang nhau |
