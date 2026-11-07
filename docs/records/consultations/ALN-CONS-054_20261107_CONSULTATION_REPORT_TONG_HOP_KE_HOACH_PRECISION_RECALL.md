# ALN-CONS-054 — Tổng hợp tư vấn: kế hoạch tăng precision + recall (ALN-RPT-032) — Copilot · Grok · GPT
ID: ALN-CONS-054 | Version: v0.3 | Status: DRAFT | Date: 2026-11-07
Loại: TỔNG HỢP TƯ VẤN
Liên quan: phiếu [ALN-CONS-053](ALN-CONS-053_20261107_CONSULTATION_REQUEST_KE_HOACH_PRECISION_RECALL.md) v0.1 · [ALN-RPT-032](../reports/ALN-RPT-032_20261107_KE_HOACH_TANG_PRECISION_RECALL/README.md) v0.1 · [ALN-REF-013](../references/ALN-REF-013_20261101_BOI_CANH_DU_AN_CHO_AI_TU_VAN.md) v2.0 · EXP-032 · EXP-044 · RPT-020
Nguồn tư vấn: Copilot — nguyên văn `ALN-CONS-053/copilot_20261107.md` (chép byte-y-hệt từ `docs/records/Andy_Note/COPILOT.md` 12:48, sha256 đầu `52AD6B21EE8D`). · Grok (phiên đầu, mới dán REF-013 v2.0 + phiếu) — nguyên văn `ALN-CONS-053/grok_20261107.md` (sha256 đầu `F36B99A88F1F`). · GPT (phiên mới, dán REF-013 v2.0 + phiếu) — nguyên văn `ALN-CONS-053/gpt_20261107.md` (sha256 đầu `7C570F7547B1`).

<!-- Andy phiên 27 (07/11): "tổng hợp phân tích tư vấn từng dòng …\Andy_Note\COPILOT.md". -->

## 0. Kết luận (3 AI: Copilot · Grok · GPT)
1. **Cả 3 AI đồng ý hướng chính:**
   - ưu tiên **giảm box sai thật**;
   - **train lại** RF-DETR 1 lớp trên 79 ảnh LineVue, có **mẫu âm** (ảnh rỗng, **không** thêm lớp not_defect);
   - thêm **tầng lọc thứ 2 "vết / không vết"** (DINOv2 + bộ phân loại nhẹ);
   - **đích chính = công người / ảnh**, precision chỉ là số phụ;
   - thêm **tập video mới** làm thước độc lập;
   - tự học trên ảnh chưa nhãn / pseudo-label để sau.
2. **Hiểu ngữ cảnh:**
   - **GPT tốt nhất**: đúng mọi số, không bị câu sai trong phiếu dẫn lệch, tôn trọng luật không chọn ngưỡng trên thước, tách đúng "vết thật chưa vẽ" khỏi FP.
   - **Grok khá**: sai 3 chỗ — 1 do phiếu Claude ghi nhầm (đã sửa), chọn ngưỡng trên Q4, hiểu ngược "vết thật chưa vẽ".
   - **Copilot đúng hướng** nhưng ít chi tiết.
3. **Ý GPT nên lấy thêm:**
   - **M0 khoá protocol vẽ trước**;
   - **FN audit** (vết máy bỏ sót);
   - F1 **2 tầng** (trạng thái box → nguyên nhân);
   - verifier **có điều kiện**, chỉ loại box xác suất rất thấp;
   - ablation âm khó A / B / C;
   - đích vòng 1: P @ 0,3 ≥ 0,30 · R @ 0,3 ≥ 0,50 · R tâm ≥ 0,85 · công −25 %.
4. **Điểm chưa AI nào biết** (phiếu không ghi): ở lô **L01 người thật chỉ loại 14 % box**, trong khi thước Q4 tính ~72 % là "xoá". Nhiều "FP" có thể là **vết thật thước chưa vẽ** → **F1 + FN audit là cổng quyết** trước khi đầu tư verifier hay sửa thước.
5. **Kế hoạch gộp (§4):** 8 giai đoạn, M0 → F1 + FN audit → D1 → âm khó + train (A / B / C) → độ phân giải → ngưỡng trên validation → verifier (có điều kiện) → nghiệm thu mù trên E3 + Q4 + video mới. **4–6 ngày làm việc.**

## 1. Nguồn tư vấn
| Nguồn | Trả lời | Ngày | Tệp |
|---|---|---|---|
| Copilot | Q1–Q10 + kế hoạch 6 bước + 3 rủi ro (đủ câu) | 2026-11-07 | `ALN-CONS-053/copilot_20261107.md` |
| Grok | Q1–Q10 đủ + kế hoạch 7 bước + 3 rủi ro; có P0 / P1 + cách kiểm cho mọi câu | 2026-11-07 | `ALN-CONS-053/grok_20261107.md` |
| GPT | Q1–Q10 đủ + kế hoạch 7 giai đoạn + 3 rủi ro + bảng quyết định từng mục RPT-032 + nguồn tham khảo (DETR, DINO, DINOv2, SAHI, active learning) | 2026-11-07 | `ALN-CONS-053/gpt_20261107.md` |

## 2. Phân tích từng báo cáo
### 2.1 Kiểm số (V0 — Claude đối chiếu tệp, phiên 27)
| Copilot nói | Kiểm | Kết luận |
|---|---|---|
| P 0,148 · R 0,424 · R tâm 0,776–0,818 · xoá 3,84 · vẽ thêm 0,41 | = EXP-044 §5.3 (Q4) | **đúng** |
| "3,84 / 4,90 = 78 % công người đến từ box rác, không phải từ thiếu recall" | Số học đúng **trên thước Q4**. Nhưng ở **L01** (người duyệt thật, cùng pipeline v0): 69 box nháp → giữ + gán lớp 58 · kéo sửa 16 · **loại 10 (14 %)** · vẽ thêm 3 (RPT-020, V0). Q4: 3,84 xoá trong 5,33 box / ảnh ≈ **72 %** | **chưa chắc** — hai nguồn chênh 14 % vs 72 %. Giải thích có thể (V3): (a) thước Q4 thiếu vết; (b) Andy giữ box mơ hồ khi duyệt; (c) ảnh L01 khác Q4. → cần F1 với nhãn "vết thật chưa vẽ" |
| "Dirt = 8 / 10 box bị xoá" (L01) | RPT-020: dirt 8 · background 1 · texture 1 | **đúng**, nhưng **chỉ 10 box** — Pareto chưa tin được |
| Cần 200–300 box bị xoá cho Pareto · 300 dương / 300 âm cho verifier | Hiện có (V0): pilot U2 seed 0 có 71 box "cần xem" **Claude đã gán mắt** (kết cấu sợi 20 · khác 18 · nền 17 · bóng / phản xạ 10 · đường tối mảnh 6) + 12 box ảnh sạch + 5 ngoài cáp + L01 10 → **~98 âm**; dương: pilot TP 32 + lệch hình 29 + L01 giữ / sửa 74 → **~135 dương** | **chưa đủ** cỡ Copilot đòi; E3 / Q4 là thước → **không được dùng để học** verifier |

### 2.2 Copilot — từng ý
| # | Ý Copilot | Claude | Lý do / bằng chứng | Hành động đề xuất |
|---|---|---|---|---|
| C1 | Đọc số: R tâm cao (detector **tìm đúng chỗ** nhiều) nhưng sinh quá nhiều box không đáng giữ | **Đồng ý một phần** | R tâm 0,78–0,82 đúng; "không đáng giữ" phụ thuộc thước (§2.1) | — |
| C2 | Q1: thứ tự **F (P0) → D (P1) → M (P2) → T (P3)** | **Đồng ý F và D trước; không đồng ý đẩy M xuống P2** | Nếu thước thiếu vết thì số precision của F / D đều sai. M không cần làm hết trước, nhưng **F1 phải có nhãn "vết thật chưa vẽ"** để đo xem thước thiếu bao nhiêu | F1 làm trước; M1 quy mô tuỳ kết quả F1 |
| C3 | T (hình box) đã giải quyết phần lớn bằng 0,5 sợi; không đầu tư lớn nữa | **Đồng ý** | EXP-044: kéo sửa còn 0,64 / ảnh | giữ T3 (luật tách) ở cuối hàng |
| C4 | Q2: **thiếu F4 — verifier "vết / không vết"** sau detector (crop box → DINOv2 / CNN nhẹ) | **Đồng ý — ý mới quan trọng nhất** | Đúng điều Claude nêu ở U3 phiếu. Verifier học từ box người giữ / loại ở Stage 1 — rẻ, không cần train lại detector | thêm **F4** vào RPT-032 v0.2 |
| C5 | Q3: F1 thêm nhãn: dirt · shadow · groove · strand texture · hardware · **duplicate · oversplit · too_large** | **Nhận** + giữ nhãn **"vết thật chưa vẽ"** (Copilot bỏ sót — quan trọng nhất theo §2.1) | 3 nhãn hình học (duplicate / oversplit / too_large) tách lỗi hình khỏi lỗi "không phải vết" | F1 dùng 9 nhãn: bụi / bẩn · bóng · khe sợi · kết cấu sợi · phụ kiện · trùng · cắt vụn · box quá to · **vết thật chưa vẽ** |
| C6 | Cỡ mẫu Pareto **200–300** box bị xoá | **Nhận làm đích, chưa đạt được ngay** | Hiện ~98 âm (§2.1) | F1 vòng 1 trên ~98 box có sẵn (đủ thấy nguyên nhân lớn, KTC rộng); gom thêm từ lô Stage 1 kế |
| C7 | Q4: **không thêm lớp not_defect**; dùng ảnh sạch 0 box + crop âm khó; tỉ lệ **1 dương : 1–2 âm khó**; box Andy xoá là âm giá trị nhất | **Đồng ý** | phù hợp cách huấn luyện detector (ảnh / ô không box = nền); lớp not_defect làm lẫn đầu lớp | F2 theo đúng các giá trị này |
| C8 | Q5: verifier **P0** · RF-DETR ~25 đề xuất → verifier → ~8 · học từ box TP + box Andy xoá · **300 dương + 300 âm** · ngưỡng **recall ≥ 95 %** rồi tối đa precision | **Nhận hướng; sửa cỡ mẫu + lưu ý rò** | (a) chưa đủ 300 / 300 → vòng 1 học trên ~135 / ~98, đánh giá **để-một-video-ra**, ghi "thăm dò"; (b) **không** học trên E3 / Q4 (thước); (c) tăng top-k detector lên ~25 để verifier có cái mà lọc — cần đo R tăng bao nhiêu | thêm F4 (EXP mới): verifier thăm dò → đo trên Q4 một lần |
| C9 | Q6: recall vết nhỏ — thử ô **512 gốc** (cơ sở) · **768 gốc** · **SAHI chồng 20–30 %**; GPU 6 GB vẫn được | **Nhận** | đúng D3; cần ghi VRAM / thời gian từng biến thể | D3 = 3 biến thể này |
| C10 | Q7: 79 ảnh đủ cho vòng tiếp, chưa đủ sản xuất · kỳ vọng **R 0,42 → 0,55–0,65** (79 ảnh + âm khó + khởi tạo Hydro) · D5 tự học **không ưu tiên** | **Nhận làm giả thuyết ghi trước** (V3 của Copilot, không có căn cứ đo) | số cũ: ~20 ảnh LineVue + khởi tạo Hydro R @ 0,3 0,56 (COCO 0,35) — tác dụng khởi tạo, chưa có số tách riêng số ảnh **[sửa 07/11]** | README D2 ghi kỳ vọng R @ 0,3 ≥ 0,55 trên Q4 |
| C11 | Q8: vẽ lại thước **chỉ 10–15 ảnh**, đo tự nhất quán ngày 1 / ngày 7, **κ < 0,7** → chuẩn chưa ổn | **Nhận một phần** | thu nhỏ M1 hợp lý cho đo lặp; nhưng nếu F1 cho thấy thước thiếu nhiều vết thì cần **rà toàn bộ E3 + Q4 tìm vết thiếu** (không vẽ lại hết, chỉ thêm) | M1 tách: M1a rà vết thiếu (cả 50 ảnh, theo danh sách F1) · M1b đo lặp 10–15 ảnh |
| C12 | Q9: precision ≥ 0,60 với detector đơn **rất khó**; với verifier **0,40–0,60 có cơ hội** · KPI nên là **phút active / ảnh** + **số lần xoá / ảnh** (4,90 → 2,50 quan trọng hơn P 0,148 → 0,25) | **Đồng ý** — trùng QĐ 119 (thước = công người) | precision phụ thuộc thước; thao tác / ảnh gần mục đích dự án hơn | đích chính RPT-032 v0.2: **thao tác người / ảnh** (vd ≤ 2,5) + số xoá / ảnh; precision là số phụ |
| C13 | Q10: rủi ro lớn nhất chưa hỏi = **trôi chuẩn lớp** (crushed ↔ long scratch) → mọi số P / R nhiễu | **Một phần** | Detector hiện **1 lớp** → P / R box **không phụ thuộc** tên lớp. Trôi chuẩn ảnh hưởng **cách vẽ box** (vd crushed vẽ ngắn, long scratch vẽ dài) và gán lớp — không phải mọi số P / R | đã có luồng L (EXP-043 + đo lặp 14/11); không chặn F / D |
| C14 | Kế hoạch: F1 (200–300 box) → D1 → D2 → **F4 verifier** → đánh giá (P · R · số xoá) → chỉ khi P > 0,35–0,40 mới xét pseudo-label / D5 | **Nhận thứ tự**, sửa F1 cỡ mẫu + thêm nhãn "vết thật chưa vẽ" + M1a | — | RPT-032 v0.2 |
| C15 | 3 rủi ro: chuẩn lớp · **verifier cắt FP nhưng giết recall** · 79 ảnh không đại diện mọi video | **Đồng ý cả 3**; thêm rủi ro 4 (Claude): **thước thiếu vết** làm sai mọi số precision (§2.1) | — | ghi vào RPT-032 v0.2 §5 |
| C16 | Kết luận: *"đừng tối ưu detector trước — xây verifier học từ box Andy xoá"* | **Chưa nhận ngay**: phải biết box "xoá" có thật là rác không (F1) trước khi học verifier từ chúng | nếu nhiều box "xoá" là vết thật chưa vẽ, verifier học sai | F1 → rồi F4 |

### 2.3 Grok — đã hiểu ngữ cảnh chưa? (phiên đầu)
**Kết luận:** Grok **hiểu ngữ cảnh khá tốt** — dùng đúng ràng buộc (1 người · GPU 6 GB · detector 1 lớp · gộp 0,5 sợi · QĐ 119 thước = công người · Q4 / E3 là thước · khác miền Hydro ngang ↔ LineVue dọc · model Hydro bắn phụ kiện), trả lời đủ Q1–Q10 đúng định dạng (P0 / P1 + cách kiểm + giá trị cụ thể). Có **3 chỗ hiểu sai** — 1 do **Claude ghi nhầm trong phiếu**, 2 do Grok.

| # | Chỗ kiểm hiểu ngữ cảnh | Grok viết | Đúng / sai | Ghi chú |
|---|---|---|---|---|
| K1 | Số Q4 sau gộp, 78 % thao tác là xoá | "~78 % thao tác là xoá (3,84 / ảnh)" | **đúng theo phiếu** | như Copilot — chưa biết L01 người thật chỉ loại 14 % (phiếu không ghi) |
| K2 | Detector 1 lớp, không thêm lớp not_defect | "Không nên thêm lớp not_defect nếu vẫn muốn giữ 1 lớp" | **đúng** | |
| K3 | Khác miền Hydro ↔ LineVue | "domain shift lớn (ngang vs dọc, nền khác)"; "model Hydro thuần bắn phụ kiện" | **đúng** — đọc từ REF-013 §4, §8 | |
| K4 | Mục tiêu dự án = công người (QĐ 119) | Q9: "Thước công người mới đúng mục tiêu dự án (QĐ 119)" | **đúng** | |
| K5 | Tác dụng 20 ảnh LineVue | Q7: "Từ 0 → ~20 ảnh đã +0,21 R" | **sai — do phiếu Claude ghi nhầm** | 0,35 → 0,56 là **khởi tạo Hydro vs COCO** cùng ~20 ảnh (RPT-017); phiếu §1.3 N3 ghi "thêm 20 ảnh". REF-013 §8 ghi đúng, Grok theo phiếu. **Đã sửa** CONS-053 / RPT-032 |
| K6 | Không chọn ngưỡng trên thước | Q5: "Trên Q4, vẽ đường P–R … **chọn ngưỡng** sao cho R giảm ≤ 5 %" · Q2: "đo ΔP / ΔR trên Q4 (hoặc E3)" | **sai** — REF-013 §3: "cấu hình / ngưỡng khoá trước khi chấm, không chọn trên thước" | chọn ngưỡng verifier trên phần học (pilot / L01 / lô Stage 1), Q4 chấm 1 lần |
| K7 | "Vết thật chưa vẽ" ảnh hưởng số nào | Q3: "> 15 % thì ưu tiên tăng recall" · Q10: "nếu cao thì mọi số R đều bị thiên thấp" | **sai hướng** | vết thật không có trong thước → box máy trên vết đó bị tính **FP** → **precision bị thiên thấp**; recall đo trên vết đã vẽ nên **không** thiên thấp vì lý do này. Việc cần làm là **sửa thước**, không phải tăng recall |

**Từng ý Grok (ngoài K1–K7):**
| # | Ý | Claude | Lý do |
|---|---|---|---|
| G1 | Q1: F trước (F1 ngay) → D → M → T; nếu 1 nguyên nhân > 40 % thì ưu tiên âm khó loại đó | Nhận | trùng Copilot; luật 40 % rõ, ghi trước được |
| G2 | Q2: thiếu (1) bộ lọc thứ 2 "vết / không vết", (2) **hard-negative mining có hệ thống** (không chỉ thủ công); pseudo-label / ensemble P2 | **Nhận** | (2) là ý mới so với Copilot: lấy tự động box điểm cao trên ảnh sạch / ngoài vết làm âm khó ở mỗi vòng train |
| G3 | Q3: F1 cần **100–150** box (không dưới 80) · thêm nhãn "trùng / lồng" và "box quá to / quá dài" | Nhận (cỡ mẫu khả thi hơn Copilot 200–300) | hiện ~98 âm → gần đủ ngưỡng 80–100 cho vòng 1 |
| G4 | Q4: **ảnh** âm (cả ô) thay vì chỉ crop lẻ · tỉ lệ ảnh âm : dương **0,8–1,5 : 1** mỗi epoch · cỡ crop âm = cỡ ô train (512+) | **Nhận** — chi tiết hơn Copilot (1 : 1–2 theo box) | ô âm cùng cỡ ô train khớp cách RF-DETR train theo ô |
| G5 | Q5: verifier P1 cao · 300–600 box khởi đầu · crop 128–224 px · DINOv2 hoặc ResNet-18 / EfficientNet-B0 fine-tune nhẹ · giữ ≥ 92–95 % recall · GPT xác minh đắt / chậm | Nhận (trừ chọn ngưỡng trên Q4 — K6) | trùng Copilot C8 |
| G6 | Q6: ô 512 là tối thiểu, biên · thử **640–768** hoặc SAHI chồng 0,2–0,3 trên dải cáp đã cắt; không phóng toàn ảnh | Nhận | trùng Copilot C9 |
| G7 | Q7: R @ 0,3 kỳ vọng **0,60–0,70**; Hydro chỉ khởi tạo hoặc **trộn ≤ 20–30 % batch**; D5 P2 | Nhận làm giả thuyết; lập luận "+0,21 từ 0 → 20 ảnh" sai (K5) | trộn Hydro ≤ 20–30 % batch là ý cụ thể đáng thử (biến thể ở D2) |
| G8 | Q8: vẽ lại mù E3 + Q4 · cách **≥ 3–5 ngày** · đo đồng thuận nội người trên 10–15 ảnh (κ hoặc IoU TB) · **thêm 15–20 ảnh video chưa dùng làm thước phụ** | **Nhận** | thước phụ từ video mới giải quyết luôn "Q4 cùng lượt quay với pilot" |
| G9 | Q9: đích **thao tác ≤ 2,5–3,0 / ảnh**, **xoá ≤ 1,5**, **R ghép tâm ≥ 0,85–0,90** | **Nhận** | trùng Copilot + cụ thể hơn (tách xoá) |
| G10 | Q10: 3 điều chưa hỏi — **chất lượng mask dải cáp** (lọt phụ kiện / cắt mép) · phân bố loại vết (1 lớp thiên về loại dễ) · tỉ lệ vết thật chưa vẽ | **Nhận** (ý 3 sửa hướng — K7) | ý 1 mới: EXP-032 có cờ `mask_clipped_defect` — đo lại được từ dữ liệu đã lưu |
| G11 | Rủi ro: thước không ổn · âm khó làm mất recall · phụ kiện trong dải vẫn còn → **đo riêng FP trên bu-lông / kẹp sau lọc dải** | Nhận | trùng nhãn "phụ kiện" ở F1 |

### 2.4 GPT — đã hiểu ngữ cảnh chưa? (phiên mới)
**Kết luận:** GPT **hiểu ngữ cảnh tốt nhất trong 3 AI**:
- dùng đúng mọi số REF-013;
- **không bị câu sai trong phiếu dẫn lệch**: ghi đúng "COCO-init R 0,35 so với Hydro-init R 0,56";
- tự nhận ra R 0,56 (pilot) và R 0,424 (Q4) "không cùng điều kiện, không lấy chênh lệch làm mức tăng";
- tôn trọng luật không chọn ngưỡng trên thước;
- tách đúng **"vết thật chưa có box tham chiếu" khỏi thống kê FP** (đúng hướng — Grok hiểu ngược).

Có **3 chỗ cần sửa** (G-a … G-c).

| # | Chỗ kiểm | GPT viết | Đúng / sai |
|---|---|---|---|
| K1 | 78 % thao tác là xoá | 78,4 % (3,84 / 4,90) | đúng theo phiếu (chưa biết L01 14 % — phiếu không ghi) |
| K2 | COCO vs Hydro init | "COCO-init R 0,35 so với Hydro-init R 0,56" | **đúng** (đọc REF-013, không theo câu sai N3 của phiếu) |
| K3 | So 0,56 với 0,424 | "không phải hai phép đo cùng điều kiện" | **đúng** |
| K4 | Không chọn ngưỡng trên thước | "Không chọn threshold trên E3 / Q4 … dùng validation theo video" | **đúng** |
| K5 | "Vết thật chưa vẽ" | N06 "không phải nguyên nhân FP … có thể là FN của bộ nhãn. Không được gộp vào thống kê FP" · rủi ro 1: "người vẽ bỏ sót → máy đúng bị tính FP" | **đúng** |
| K6 | Mục tiêu = công người (QĐ 119) | "lấy công người thực tế trên ảnh làm tiêu chí quyết định cuối cùng" | **đúng** |
| G-a | R ghép tâm 0,776 vs R @ 0,3 0,424 | "phần đáng kể vấn đề nằm ở hình học box" | **quá lời** — luật ghép tâm của dự án **nới** (tâm trong box nới max(5 px, 25 % cạnh ngắn)), nên R tâm cao một phần do thước nới (đã ghi ở RPT-019 v0.12). Chênh lệch không đo trọn "lỗi hình" |
| G-b | Tăng độ phân giải vết nhỏ | "Phóng ×2 không tạo thêm thông tin" **nhưng** R1 = "crop hẹp hơn, **resize 512**" | **tự mâu thuẫn**: crop hẹp rồi resize lên 512 chính là phóng to bằng nội suy. Cách không nội suy thật là R2 (ô gốc chồng lấn) hoặc R3 (ô gốc lớn hơn) |
| G-c | Đo giờ thật | đề xuất chủ dự án đo 30 ảnh vẽ tay vs duyệt nháp | **khác QĐ 119**: giờ người do **Kinectrics** đo. Không cấm (QĐ 107 linh động) nhưng cần QĐ nếu đổi |
| G-d | Cỡ mẫu | F1 100–150 FP · verifier 200–300 TP + 400–600 FP | hợp lý, nhưng **hiện chỉ ~98 âm / ~135 dương** — verifier phải chờ lô Stage 1 thêm |

**Ý mới / mạnh của GPT (so Copilot · Grok):**
| # | Ý | Claude |
|---|---|---|
| P1 | **M0 trước F1**: khoá protocol vẽ (gộp 0,5 sợi, tách, định nghĩa TP / FP / FN, bất định) + chia video + baseline khoá; đo lặp **20 ảnh cách ≥ 48 giờ** | **Nhận** — M0 rẻ (1–2 giờ), làm song song F1 |
| P2 | **FN audit có hệ thống** (vết máy bỏ sót) + bảng 8 loại lỗi: FP · FN · duplicate · split · merge · localization · phụ kiện · bất định | **Nhận** — kế hoạch v0.1 chỉ nhìn box máy |
| P3 | F1 **hai tầng**: trạng thái box (FP thật · TP sai hình · trùng · không chắc · TP tốt) → nguyên nhân N01–N10; **Pareto theo số lượng và theo công** | **Nhận** — thay 9 nhãn một tầng |
| P4 | Trang F1: crop có ngữ cảnh, phóng ảnh gốc, nút "không chắc", **mù nguồn model**, **trộn ảnh cáp sạch** để người không kỳ vọng box nào cũng có vết | **Nhận** |
| P5 | Mẫu âm: ảnh có **annotation rỗng**, không lớp not_defect · **25–35 % ảnh âm**, crop âm : dương **1 : 2** · **cảnh báo**: crop âm chưa kiểm kỹ mà chứa vết thật sẽ dạy model vết = nền · **chạy thử 1 batch** xem trainer RF-DETR nhận ảnh rỗng không | **Nhận** — tỉ lệ khác Copilot (1 : 1–2) và Grok (0,8–1,5 : 1) → ghi trước làm 2 nhánh A / B ở D2 |
| P6 | Verifier: DINOv2 **đóng băng + logistic / SVM tuyến tính** (không CNN từ đầu) · học từ **box detector sinh ra out-of-fold** (không crop quanh box người) · crop mở rộng 1,5–2× → 224 · **chỉ loại box xác suất rất thấp**, giữ vùng không chắc cho người · nghiệm thu: loại ≥ 20–30 % FP, mất ≤ 3–5 % TP, R tâm giảm ≤ 0,02 · **có điều kiện** (sau F3) | **Nhận** — cụ thể và an toàn recall hơn 2 AI kia |
| P7 | D2 ablation **A (79 ảnh) · B (+ âm khó) · C (+ âm khó + ảnh sạch)**, sàng lọc 1 seed rồi 3 seed cho nhánh thắng · cấu hình khoá trước | **Nhận** |
| P8 | Thử độ phân giải **512 trước**, 640 / 768 chỉ khi có lý do + kiểm VRAM thật · **recall theo nhóm cỡ vết và theo loại cáp A / B / C** | **Nhận** (bỏ R1 crop hẹp + resize — G-b) |
| P9 | **Tập video mới** 20–30 ảnh, ≥ 50 vết, đủ cáp A / B / C, vẽ trước khi xem dự đoán, khoá không dùng chọn cấu hình | **Nhận** (Grok cũng đề xuất) |
| P10 | Đích vòng 1: **P @ 0,3 ≥ 0,30 · R @ 0,3 ≥ 0,50 · R tâm ≥ 0,85 · công người −25 % · FP thật / ảnh −30 %**; dài hạn P 0,60 · R 0,70 · R tâm 0,90 · ≤ 50 % vẽ tay | **Nhận làm mốc quản trị** (không phải dự báo) |
| P11 | Mỗi bước lọc báo bảng **trước / sau**: TP · FP · FN · R tâm · box / ảnh | **Nhận** |
| P12 | Không làm vòng đầu: CNN từ đầu · GPT xác minh mọi box · pseudo-label 2.000 ảnh · ensemble; dùng ảnh chưa nhãn qua **active learning / hard-negative mining** | **Nhận** |

## 3. So sánh
| Nội dung | RPT-032 v0.1 | Copilot | Chọn cho v0.2 |
|---|---|---|---|
| Ưu tiên | F + D song song, M sau | F → D → M → T | **F1 trước** (có nhãn vết thật chưa vẽ) → D1 / D2 + F4 → M1a / M1b theo kết quả F1 |
| Tầng lọc sau detector | chỉ nêu ở câu hỏi U3 | **F4 verifier P0** | **thêm F4** (EXP mới, thăm dò trước) |
| F1 nhãn | 6 nhãn | 8 nhãn (thêm trùng / cắt vụn / quá to) | **9 nhãn** = Copilot + "vết thật chưa vẽ" (Grok cũng đòi nhãn này) |
| F1 cỡ mẫu | — | 200–300 | **Grok 100–150 (≥ 80)** → vòng 1 dùng ~98 box có sẵn |
| Mẫu âm | — | crop 1 : 1–2 | **Grok: ảnh / ô âm cỡ ô train, 0,8–1,5 : 1** + hard-negative mining tự động | 
| Mẫu âm | chưa có giá trị | ảnh sạch + crop âm khó, 1 : 1–2, không lớp not_defect | **theo Copilot** |
| Recall vết nhỏ | kiểm độ phân giải | 512 / 768 / SAHI 20–30 % | **theo Copilot** |
| Thước | vẽ lại mù E3 + Q4 | 10–15 ảnh, κ ngày 1 / 7 | **M1a rà vết thiếu (theo F1) + M1b đo lặp 10–15 ảnh (cách ≥ 3–5 ngày) + M1c thước phụ 15–20 ảnh video chưa dùng (Grok)** |
| Chọn ngưỡng verifier | — | — | **trên phần học** (Grok đề xuất trên Q4 — sai luật) |
| Đích | precision ≥ 0,60 | thao tác / ảnh, số xoá / ảnh | **thao tác người / ảnh (≤ 2,5) chính**; precision phụ |

## 4. Phương án tốt nhất (gộp Copilot + Grok + GPT + phát hiện L01 — đề xuất RPT-032 v0.2, chưa sửa; Andy quyết)
**Ba AI đồng ý:** ưu tiên giảm box sai · thêm dữ liệu LineVue train lại · không lớp not_defect · có tầng lọc thứ 2 · đích chính = công người / ảnh · tập video mới · D5 / pseudo-label để sau.
**Khác nhau:** thứ tự M (GPT: M0 trước; Copilot: M sau) · tỉ lệ âm · verifier P0 (Copilot) hay có điều kiện (GPT).
**Không AI nào biết** L01 người thật chỉ loại 14 % (phiếu không ghi) → **F1 + FN audit là chìa khoá** trả lời "rác thật hay thước thiếu".

| Giai đoạn | Việc | Công người (ước) | Ghi chú |
|---|---|---|---|
| **0 — M0** | Khoá protocol vẽ v1 (gộp 0,5 sợi · tách · định nghĩa TP / FP / FN / bất định · luật ảnh âm) + chia video + khoá baseline | 1–2 giờ (Claude soạn, Andy duyệt) | song song giai đoạn 1 |
| **1 — F1 + FN audit** | Trang 2 tầng (trạng thái → nguyên nhân N01–N10, "vết thật chưa vẽ" tách khỏi FP), mù nguồn, có ảnh sạch trộn vào; ~98 box âm có sẵn + box "xoá" / vết sót trên E3 / Q4 **chỉ phân tích** | 30–60 phút | **cổng quyết**: nếu "vết thật chưa vẽ" ≥ 25 % box xoá → sửa thước (M1a) trước |
| **2 — D1** | Duyệt box 79 ảnh theo protocol v1; vùng không chắc = bất định, **không** coi ảnh âm | 1–2 giờ | — |
| **3 — F2 + D2** | Kiểm trainer nhận ảnh rỗng (1 batch) → ablation A / B / C (âm khó, ảnh sạch; tỉ lệ âm 2 mức ghi trước: 1 : 2 và 1 : 1) · 1 seed sàng lọc → 3 seed nhánh thắng | 1 giờ giám sát | GPU nhiều giờ |
| **4 — D3** | Recall theo cỡ vết + loại cáp A / B / C: ô 512 gốc · 512 chồng 25 % (kiểu SAHI) · 640 / 768 nếu VRAM cho phép | 30 phút | không dùng crop hẹp + resize |
| **5 — F3** | Ngưỡng / top-k / hậu xử lý trên **validation theo video**, Pareto recall · FP / ảnh · công / ảnh, 5–7 mức | — | không chọn trên E3 / Q4 / video mới |
| **6 — F4 verifier (có điều kiện)** | Nếu sau giai đoạn 5 còn nhiều FP phân biệt được bằng crop: DINOv2 đóng băng + logistic, học box out-of-fold, chỉ loại xác suất rất thấp; nghiệm thu loại ≥ 20–30 % FP, mất ≤ 3–5 % TP | — | cần thêm lô Stage 1 cho đủ mẫu |
| **7 — Nghiệm thu mù** | E3 + Q4 (đã rà vết thiếu) + **tập video mới 20–30 ảnh** (vẽ trước, khoá); P / R @ 0,3 / 0,5 / tâm · FP / FN / ảnh · thao tác / ảnh · theo cáp A / B / C | vẽ video mới 1–2 giờ | đích vòng 1: P @ 0,3 ≥ 0,30 · R @ 0,3 ≥ 0,50 · R tâm ≥ 0,85 · công −25 % |
| Song song | **M1b** đo lặp 20 ảnh (cách ≥ 48 giờ — trùng lịch 14/11 với đo lặp lớp) · luồng L (chuẩn lớp) | — | — |
Thời gian: **4–6 ngày làm việc** (GPT) — không cam kết cứng 4 ngày.

## 5. Không nhận
| Ý | Lý do |
|---|---|
| "78 % công người là box rác" làm căn cứ chắc | L01 người thật chỉ loại 14 % → phải F1 trước |
| Học verifier ngay từ "box Andy xoá" trên thước | thước là gold / thước — không học; và có thể nhiều box là vết thật |
| Đẩy M (thước) xuống P2 | thước thiếu vết làm sai mọi số; ít nhất M1a cần theo kết quả F1 |
| "Trôi chuẩn lớp làm mọi số P / R nhiễu" | detector 1 lớp — P / R box không phụ thuộc tên lớp |
| Grok: chọn ngưỡng verifier / so ΔP trên Q4 | vi phạm luật không chọn trên thước |
| Grok: "vết thật chưa vẽ cao → ưu tiên tăng recall" | sai hướng: làm precision thấp giả → sửa thước |
| GPT: crop hẹp rồi resize 512 (R1) | tự mâu thuẫn — là nội suy; dùng ô gốc chồng lấn / ô gốc lớn hơn |
| GPT: "chênh R tâm − R @ 0,3 = phần đáng kể lỗi hình" (dùng làm căn cứ chắc) | ghép tâm của dự án nới → chênh lệch phóng đại |
| GPT: chủ dự án tự đo giờ thật 30 ảnh | QĐ 119: giờ người do Kinectrics đo — đổi cần QĐ |

## 6. Việc tiếp theo
1. Andy quyết §4 (QĐ) → Claude sửa **RPT-032 v0.2** theo kế hoạch gộp + ghi backlog (M0 · F1 + FN audit · F4 có điều kiện · tập video mới · M1b) + pipeline.html.
2. Viết README trước cho **M0** (protocol vẽ v1) và **F1 + FN audit** (trang 2 tầng) → Andy duyệt (QĐ 109) → làm.
3. Phiếu CONS-053 đã sửa câu N3; lần sau gửi AI kèm thêm số **L01 14 % vs Q4 72 %**.

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.3 DRAFT | 2026-11-07 | Andy: "… báo cáo tổng hợp …GPT.md" — §2.4 GPT (phiên mới): hiểu ngữ cảnh **tốt nhất** (K1–K6 đúng, không bị câu sai N3 dẫn lệch, tách "vết thật chưa vẽ" khỏi FP) · 3 chỗ sửa (G-a ghép tâm nới · G-b crop hẹp + resize mâu thuẫn · G-c giờ thật vs QĐ 119) · 12 ý mạnh (M0 · FN audit · F1 2 tầng · ảnh rỗng + cảnh báo · verifier có điều kiện · ablation A / B / C · video mới · đích vòng 1) · §4 kế hoạch gộp 3 AI, 8 giai đoạn |
| v0.2 DRAFT | 2026-11-07 | Andy: "phiên đầu tiên của grok kiểm tra đã hiểu ngữ cảnh chưa? nên phân tích cẩn thận" — §2.3 Grok: hiểu ngữ cảnh khá tốt (K1–K4 đúng) · 3 chỗ sai: K5 do **phiếu Claude ghi nhầm** "thêm 20 ảnh R 0,35 → 0,56" (đã sửa CONS-053 / RPT-032 / C10) · K6 chọn ngưỡng trên Q4 · K7 "vết thật chưa vẽ → recall" sai hướng · 11 ý: ý mới hard-negative mining tự động · ảnh âm 0,8–1,5 : 1 · trộn Hydro ≤ 20–30 % · thước phụ 15–20 ảnh video mới · đo mask dải cáp |
| v0.1 DRAFT | 2026-11-07 | Andy phiên 27: "tổng hợp phân tích tư vấn từng dòng …COPILOT.md" — 16 ý: nhận 9 · nhận có sửa 5 · chưa nhận 2 (C1 một phần · C16) · phát hiện L01 14 % vs Q4 72 % "xoá" → F1 phải có nhãn "vết thật chưa vẽ" · F4 verifier mới · đích = thao tác / ảnh |
