# ALN-CONS-047 — Tổng hợp tư vấn: kế hoạch gán lớp tự động ALN-EXP-029 v0.5 (Claude · Copilot · GPT)
ID: ALN-CONS-047 | Version: v0.4 | Status: DRAFT | Date: 2026-11-05
Loại: TỔNG HỢP TƯ VẤN
Liên quan: phiếu [ALN-CONS-046](ALN-CONS-046_20261105_CONSULTATION_REQUEST_EXP029_GAN_LOP.md) · [ALN-EXP-029](../../../experiments/ALN-EXP-029_20261104_GOI_TEN_LOP_GOLD_E3/README.md) v0.5 · ALN-167 · QĐ 134 / 135 · FID-000 N5 / N6 / N8
Nguồn tư vấn: Claude · Copilot · GPT — nguyên văn ở `ALN-CONS-046/` (không sửa)
Dự án: AutoLine (project_id: autoline)

<!-- Andy phiên 21 (05/11): "phân tích đánh giá báo cáo COPILOT.md" → "cập nhật vào báo cáo" + "D:\AutoLine\docs\records\Andy_Note\GPT.md". -->

## 0. Tóm tắt — đọc phần này là đủ để quyết
**Cả 3 nguồn: chưa nên chạy README v0.5 nguyên trạng.** Hướng (chọn kỹ thuật gán lớp theo từng lớp, 0 USD) đúng; cách đánh giá cần sửa trước khi chạy → **v0.6**.

**Đồng thuận (3 / 3 hoặc 2 / 3, đã kiểm số):**
1. **Tách 2 tầng:** (A) chỉ phân loại crop (K2 + các biến thể DINOv2) · (B) detector-assisted (K3 / R7k: RF-DETR tìm box trong crop) — **không xếp hạng chung một bảng**.
2. **L01 ra khỏi phân tích chính**, chỉ chạy nhánh phụ (ablation) — L01 là box Andy sửa từ nháp máy, không phải vẽ mù.
3. **Chia theo lượt quay khi học / chấm** (E3 / Q4 cùng lượt quay với pilot): K2 bỏ mẫu cùng lượt khỏi ngân hàng kNN; **K3 / R7k muốn gọi là "theo video" phải train lại từng fold** (GPT) — checkpoint đã train toàn pilot thì chỉ báo "trong cùng video".
4. **Báo E3 riêng, Q4 riêng**; gộp E3 + Q4 chỉ là số mô tả, không phải bộ chấm độc lập lớn hơn.
5. **Thêm DINOv2 linear probe** (+ prototype theo lớp) — nhánh nhỏ, không mở lưới.
6. **Không stacking**; đồng thuận 2 / 3 chỉ là nhánh phụ, không gọi "tin cậy cao".
7. **crushed ↔ long scratch có thể là vấn đề định nghĩa / quy ước vẽ**, không chỉ kỹ thuật (Claude + GPT) → kiểm định nghĩa trước khi tin bất kỳ L2 nào cho crushed.

**Bất đồng chính — Andy quyết:**
| Chủ đề | Claude | Copilot | GPT | Đề xuất tổng hợp |
|---|---|---|---|---|
| **L2 từ E3 + Q4** | giữ 0,60 / 0,50 PROVISIONAL + phải hơn K5 hình học ≥ 0,15 | nâng cận dưới lên **0,75** — **đọc nhầm**: tưởng 0,60 là precision (§2.2) | **không bật L2 chính thức** từ E3 + Q4; chỉ phân loại `research_signal` / `L2_candidate` / `human_only`; bật L2 cần video mới | **Theo GPT**: EXP-029 chỉ ra `L2_candidate`; L2 chính thức ở Stage 1 trên lô video mới + ảnh gold ẩn (N8) |
| **Train lại K3 / R7k theo fold** | không làm lần này, ghi giới hạn | — | **P0 bắt buộc** nếu báo theo video | 3 lựa chọn (§4 Đ2): đủ 14 lượt (~2,6 h GPU) · gom 5 nhóm lượt (~1 h) · bỏ, chỉ báo "trong cùng video" |
| **Thêm đặc trưng hình học** | K5 "chỉ hình học box" làm **đối chứng** | thêm 3 đặc trưng (bề rộng / sợi · tỉ lệ cạnh · nhám mép) vào logistic | cảnh báo: không đặt quy tắc hình học sau khi xem lỗi rồi chấm lại cùng tập | K5 **khai trước**, học trong fold train, chỉ làm đối chứng (không làm engine); bề rộng sợi / nhám mép **chưa có dữ liệu** → để sau |
| **Xếp hạng kỹ thuật** | để số trả lời | K3 + R7k nhất ("có bằng chứng Hydro thực") | Hydro 7 không mặc nhiên tốt nhất vì có 7 đầu lớp | **Không xếp trước** — Hydro dùng thẳng LineVue không tín hiệu (EXP-020); lớp RF-DETR trên LineVue chưa đo |

**Ý mới đáng lấy:** độ nhất quán lớp **qua khung kề** (Copilot — đo không cần nhãn) · **accepted recall** theo lớp (GPT — uncertain vẫn trong mẫu số) · tách EXP-029 thành **chuỗi A → E** bắt đầu bằng audit lineage (GPT) · lưu đủ thông tin tin cậy của K2 (margin top-1 / top-2, khoảng cách mẫu gần nhất — GPT).

## 1. Nguồn tư vấn
| Nguồn | Tệp nguyên văn (byte, sha256 16 ký tự đầu) | Trả lời cho | Ngày |
|---|---|---|---|
| Claude (không độc lập — cũng soạn README) | [claude_20261105_tu_van.md](ALN-CONS-046/claude_20261105_tu_van.md) (11.864 B, `c13dd1d455121a6d`) | phiếu CONS-046 Q1–Q7 + 5 ý phản biện của Andy | 2026-11-05 |
| Copilot | [copilot_20261105.md](ALN-CONS-046/copilot_20261105.md) (6.532 B, `2f6d6ae47101296a`) | phiếu CONS-046 Q1–Q7 (+ Q8 tự thêm) | 2026-11-05 |
| GPT | [gpt_20261105.md](ALN-CONS-046/gpt_20261105.md) (26.617 B, `c76918ba60d81993`) | phiếu CONS-046 Q1–Q7 — GPT ghi chỉ có README **v0.3** + phiếu, chưa có v0.5 | 2026-11-05 |

## 2. Phân tích từng báo cáo
### 2.1 Claude
- **Ý chính:** đúng hướng; lỗi công bằng = K2 học pilot + L01, K3 / R7k chỉ pilot; rủi ro học thói quen vẽ **đã đo**: 1 ngưỡng tỉ lệ cạnh tách crushed / long scratch 65 % (pilot) · 71 % (L01) vs mốc 54–56 % (V0, lạc quan); nhãn crushed LineVue chưa chuyên gia kiểm.
- **Đề xuất:** cùng bộ học · K5 hình học đối chứng · bỏ-lượt-quay trong kNN · đặc trưng vùng + 2 cỡ crop · K3 thêm cột chạy cả ảnh · báo E3 / Q4 riêng.
- **Điểm yếu:** không độc lập; giữ ngưỡng L2 0,60 mà chưa đặt câu hỏi "có nên bật L2 từ dữ liệu này không" (GPT nêu); không yêu cầu train lại theo fold cho K3 / R7k.

### 2.2 Copilot
- **Ý chính:** công bằng cho khâu gán lớp, không cho pipeline thật; rủi ro lớn nhất = overfit annotation style; DINOv2 toàn cục khó với khác biệt cục bộ; GPT "hiểu nghĩa nhưng không cam kết bộ lớp".
- **Đề xuất đúng:** tách Level A / B (V0 hợp lý) · báo pilot-only vs pilot + L01 trên Q4 · linear probe · báo 2 tầng (trong video / chéo miền Hydro) · **nhất quán qua khung kề** (ý hay nhất, đo không cần nhãn).
- **Sai / yếu (kiểm):**
  - **SAI — Q4 ngưỡng:** "precision 60 % = 40 % lỗi" → ngưỡng là **cận dưới KTC**; với 26 vết được trả lớp, cận dưới ≥ 0,60 cần precision ~**81 %** (lỗi ~19 %); cận dưới ≥ 0,75 cần ~**92 %** (V0, Wilson 95 %).
  - **SAI — Q8:** K3 + R7k "duy nhất có bằng chứng Hydro thực" — RF-DETR Hydro dùng thẳng trên LineVue **không tín hiệu** (EXP-020); lớp RF-DETR trên LineVue **chưa đo**. GPT classifier xếp hạng 3 — đã bỏ (QĐ 135).
  - **Thiếu dữ liệu:** F1 bề rộng / sợi — `soi_px` chưa ghi (ALN-149); F3 nhám mép cần mask (EXP-030).
  - **Q6 tự mâu thuẫn:** "dữ liệu quá nhỏ" nhưng chọn hiệu chỉnh xác suất (cũng cần dữ liệu).
  - "Đổi triết lý Prompt + Anchor = final solution → cold-start" — kế hoạch FINAL **đã** như vậy (cold start = GPT + người chốt; Stage 2 = detector học nhãn khách). Mã "S1–S8", "A–F, H-a…H-f, I1–I7" không có trong phiếu → **không kiểm được**.
  - Bỏ sót: lệch bộ học K2 / K3 · rủi ro định nghĩa crushed.

### 2.3 GPT
- **Ý chính:** chưa duyệt v0.5; K3 hiện là tác vụ hỗn hợp (phân loại + định vị cục bộ trong crop) → không so trực tiếp với classifier thuần; dữ liệu cùng lượt quay → **group split theo run ở cấp huấn luyện**; L2 chưa có cơ sở.
- **Đề xuất cụ thể:** K3-classification vs K3-ROI-detector (báo tỉ lệ crop có box khớp / không box / nhiều box) · K2-primary (pilot) · K2+L01 (ablation) · K2-no-pilot cùng run · **accepted recall** theo lớp · báo theo lượt quay · không stacking · chuỗi EXP-029A–E · bảng ưu tiên theo lớp (broken / bent / spaced không đánh giá được trên LineVue).
- **Điểm mạnh:** chặt nhất về leakage (yêu cầu train lại theo fold, đúng — checkpoint đã thấy lượt quay thì "chia kết quả theo run" không phải kiểm định chéo); phân biệt rõ L2 vận hành vs bằng chứng; tự nêu giới hạn (chưa có v0.5).
- **Điểm yếu / kiểm:**
  - Dựa trên v0.3 → một số mục đã có ở v0.5 (K1 không gọi lại — GPT cũng giữ đúng).
  - "Train lại từng fold" **tốn** ~5–6 phút / model / fold (đo `train_info.json` EXP-027: 307–354 giây, 15 epoch) → 14 lượt × 1 seed ≈ 77 phút / biến thể; K3 + R7k ≈ 2,6 h GPU; cần kiểm dung lượng đĩa D trước (phiên 19 từng hết 0 GB).
  - "Đo thời gian người kiểm" (P1) — thuộc Stage 1 / EXP-031 (Kinectrics), không phải EXP-029.
  - Nguồn ngoài nêu tên (DINOv2, SelectiveNet, Roberts et al. 2017) — chưa mở kiểm (V1 tên bài có thật theo hiểu biết chung; chưa trích trang).

## 3. So sánh các báo cáo
| Chủ đề | Claude | Copilot | GPT | Claude kiểm chứng | Kết luận |
|---|---|---|---|---|---|
| Crop box thước công bằng? | có, nếu cùng bộ học + cùng crop | có cho gán lớp; tách Level A / B | tách K3-classification / ROI-detector | V0: K3 = detector trên crop + luật IoU 0,3 (README §2) | **Tách 2 tầng** |
| Lệch bộ học K2 vs K3 | nêu (K2 có L01) | không | không nêu thẳng (đề L01 ablation) | V0: README v0.5 K2 = pilot + L01, K3 = pilot | **Sửa**: cùng bộ học |
| L01 | phụ | báo riêng | ablation, không vào chính | V0: L01 box chịu ảnh hưởng nháp máy (16 / 69 sửa hình) | **Ablation** |
| Theo lượt quay | bỏ-lượt trong kNN | báo 2 tầng | group split + **retrain fold** | V0: 15 lượt quay pilot; train 5–6 phút / model | Andy chọn mức (§4 Đ2) |
| crushed / long scratch | định nghĩa + K5 | 3 đặc trưng + logistic | định nghĩa / anchor có thể là gốc | V0: 1 ngưỡng tỉ lệ cạnh 65–71 % | Kiểm định nghĩa + K5 đối chứng khai trước |
| L2 | 0,60 PROVISIONAL + hơn K5 | 0,75 (đọc nhầm) | không bật L2 chính thức | V0: cận dưới 0,60 ⇔ precision ~81 % (n = 26) | **Chỉ L2_candidate** |
| Kết hợp | đồng thuận + hiệu chỉnh trên pilot | hiệu chỉnh > top-2 > vote | đồng thuận phụ, không stacking | — | Không stacking; đồng thuận phụ |
| Chỉ số thêm | — | nhất quán khung kề | accepted recall · theo lượt · margin K2 | — | **Thêm cả 3** |
Hai nguồn cùng ý ≠ đúng (C4) — các ý trên đã đối chiếu số V0 khi có thể.

## 4. Phương án tốt nhất + kế hoạch thử nghiệm đề xuất (README v0.6)
**Phương án:** chạy EXP-029 thành chuỗi nhỏ, rẻ trước, nặng sau; **không bật L2 chính thức** từ E3 / Q4.
| Bước | Nội dung | Chi phí |
|---|---|---|
| **029A — audit lineage** | khoá manifest ảnh · box · run · nguồn nhãn · cụm khung cho pilot 23 / 80 · L01 10 / 60 · E3 20 / 60 · Q4 30 / 55; liệt kê trùng run | CPU, phút |
| **029B — phân loại crop (tầng A)** | cùng bộ học **pilot** (số chính) · K2-kNN · **K2 linear probe** · **prototype** · **K5 hình học (đối chứng, khai trước)**; **bỏ mẫu cùng lượt quay** khi tìm láng giềng / học; ablation +L01; báo E3 riêng · Q4 riêng · gộp mô tả | 0 USD, CPU / GPU phút |
| **029C — RF-DETR (tầng B)** | K3-ROI-detector (báo % crop có box khớp / không box / nhiều box) + R7k; mức "theo video" theo lựa chọn Đ2 | 0 – 2,6 h GPU |
| **029D — crushed ↔ long scratch** | nhầm hai chiều · theo cỡ box · theo lượt quay · nhất quán khung kề (không nhãn) | CPU |
| **029E — bảng quyết định theo lớp** | `research_signal` / `L2_candidate` / `human_only` + selective precision · **accepted recall** · coverage · uncertain rate · số lượt quay · giới hạn | — |
Gold E3 vẫn đọc **một lượt** (lần 7, ở bước chấm 029B–C chung); Q4 ghi sổ đọc.

**Andy cần quyết:**
| # | Câu | Lựa chọn | Khuyến nghị |
|---|---|---|---|
| Đ1 | L2 từ E3 + Q4 | (a) chỉ `L2_candidate` · (b) giữ luật L2 0,60 / 0,50 · (c) luật 0,75 | ~~(a)~~ → **ĐÃ QUYẾT — QĐ 136 (Andy): luôn điền sẵn lớp top-1, sai thì người sửa** ("sửa sẽ nhanh hơn là defect nào cũng click chọn"); L1 / L2 = điền bình thường / điền + cờ kiểm kỹ; EXP-029 chọn engine điền lớp theo lớp |
| Đ2 | K3 / R7k "theo video" | (a) train lại đủ 14 lượt (~2,6 h GPU, kiểm đĩa trước) · (b) gom 5 nhóm lượt quay (~1 h) · (c) không train lại, chỉ báo "trong cùng video" | **(b)** — đủ để thấy chênh lạc quan, chi phí vừa → **ĐÃ QUYẾT — QĐ 137 (Andy "đ2 ok"): (b) 5 nhóm lượt quay** |
| Đ3 | Kiểm định nghĩa crushed | (a) bài kiểm mù ALN-129 (Andy) · (b) chuyên gia Kinectrics / Hydro xem ~20 crop · (c) để sau, ghi crushed "chờ kiểm định nghĩa" | ~~(c)~~ → **ĐÃ QUYẾT — QĐ 138 (Andy): crushed Hydro = dập dẹp; LineVue gần như không có crushed thật, vết Andy gán crushed chủ yếu là lỗ nhỏ → chỉnh thành long scratch** (139 box ở 5 bộ nhãn) |
| Đ4 | Duyệt sửa README thành v0.6 theo §4 | có / không | **Có** — Claude sửa rồi trình duyệt chính README v0.6 |

## 5. Không nhận — vì sao
- **Ngưỡng L2 0,75 của Copilot** — dựa trên đọc nhầm cận dưới KTC thành precision (§2.2).
- **Xếp hạng trước K3 + R7k** (Copilot Q8) — chưa có số lớp RF-DETR trên LineVue; Hydro dùng thẳng không tín hiệu.
- **Đặc trưng bề rộng / sợi và nhám mép ngay vòng này** — chưa có `soi_px` (ALN-149) và mask (EXP-030).
- **Stacking / hiệu chỉnh làm cổng** — cỡ mẫu quá nhỏ (3 nguồn đồng ý ở mức "không stacking").
- **Few-shot GPT vòng này** — đổi điều kiện K1, phát sinh nhánh mới (GPT); để đề xuất riêng.
- **Đo thời gian người kiểm trong EXP-029** — thuộc Stage 1 / EXP-031.

## 6. Việc tiếp theo
- Andy trả lời Đ1–Đ4 → Claude sửa README EXP-029 **v0.6** (+ ghi QĐ) → trình duyệt chính README.
- Nếu Đ3 (b): soạn phiếu nhờ Kinectrics / Hydro xem ~20 crop crushed / long scratch.
- Sau khi chạy: báo cáo + sổ cái; cập nhật cấu hình lớp cho FID-009 phần B.

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.4 | 2026-11-05 | Đ3 đã quyết — QĐ 138 (crushed LineVue → long scratch) |
| v0.3 | 2026-11-05 | Đ2 đã quyết — QĐ 137 (5 nhóm lượt quay) |
| v0.2 | 2026-11-05 | Đ1 đã quyết — QĐ 136 (luôn điền sẵn lớp top-1) |
| v0.1 | 2026-11-05 | Tạo — tổng hợp Claude · Copilot · GPT trả lời phiếu CONS-046 (Andy "cập nhật vào báo cáo") |
