# ALN-CONS-071 — Tổng hợp tư vấn: cold start zero-shot · gold riêng từng khách · so hồ sơ đặc tính dữ liệu mới + Claude đối chiếu
ID: ALN-CONS-071 | Version: v1.1 | Status: **DONE** — Grok (2 bản) + GPT · §4 mục 1–4 duyệt (QĐ 314–317), mục 5 chờ "viết" | Date: 2026-11-14
Loại: TỔNG HỢP TƯ VẤN
Phiếu: [ALN-CONS-071 REQUEST v0.1](ALN-CONS-071_20261114_CONSULTATION_REQUEST_COLD_START_HO_SO_DU_LIEU_MOI.md) · Andy Tin #1609 *"phân tích tư vấn grok"*
Nguyên văn Grok: `docs/records/Andy_Note/GROK.md` (78 dòng, sha256 `6d25d3885a38e696…`) — bản lưu: [ALN-CONS-071/grok_20261114.md](ALN-CONS-071/grok_20261114.md) · kết luận Grok: **đồng ý hướng Andy; không ngưỡng chung; gold nhỏ sạch riêng; cold start = RF nền + VLM local + tiêu chuẩn pixel; mọi bước tự động có lối "báo người"**.
Grok bản 2 (Andy Tin #1610 "ghi vào báo cáo"): `GROK.md` (162 dòng, sha256 `25750f952ac12a51…` — gồm bản 1 + bản 2 nối sau) — bản lưu: [ALN-CONS-071/grok_v2_20261114.md](ALN-CONS-071/grok_v2_20261114.md).
Nguyên văn GPT (Andy Tin #1612): `GPT.md` (547 dòng, sha256 `ad9c9d1835deb707…`) — bản lưu: [ALN-CONS-071/gpt_20261114.md](ALN-CONS-071/gpt_20261114.md) · kết luận GPT: **duyệt có điều kiện; 3 chỗ sửa đề xuất Claude: tách tập phát triển / hiệu chỉnh / gold · gold theo miền vận hành · tách hồ sơ nền ↔ hồ sơ đặc tính lỗi**. GPT ghi không đọc được REF-013.
Ký hiệu: **V0** kiểm trên tệp · **V1** suy từ số đo · **V3** ý kiến.

## 0. Tóm tắt điều hành
**Cả Grok và GPT đồng ý hướng Andy** (Tin #1607): khách / loại cáp mới khởi động từ **định nghĩa sơ bộ** (class card + prompt), máy đo đặc tính data mới, **so với hồ sơ đã có**, trong dải thì dùng, lệch thì hiệu chỉnh, lớp lạ thì báo người — **không mượn GT Hydro cho LineVue**, gold riêng không train. Cả hai cùng **sửa đề xuất Claude** ở 3 chỗ: (1) **Qwen không tìm vùng** — RF 1 lớp + tiêu chuẩn pixel tìm vùng, Qwen / DINOv2 chỉ gọi lớp trên vùng RF · (2) **tách 3 tập** phát triển / hiệu chỉnh / gold — gold 20–30 ảnh chỉ là bản thử, gold theo **miền vận hành** (cáp × camera × ánh sáng) · (3) **tách 2 hồ sơ** nền ↔ đặc tính lỗi, với máy trạng thái **MATCH / NEAR_MATCH / AMBIGUOUS / OUT_OF_DOMAIN / COLD_START**; thiếu bằng chứng thì **không tự áp hồ sơ gần nhất**. Cổng chuyển Stage 1: **PASS_LIMITED / INCONCLUSIVE / FAIL**, công người là chỉ số chính.
Số liệu dự án **ủng hộ** các sửa này: lỗi "chọn ngưỡng trên chính mẫu" đã thấy (vùng li ti 0,89 → 0,56 bỏ-1-video); ngưỡng không chuyển nguồn (EXP-095 0 / 8); LineVue có 3 loại cáp trong cùng khách (EXP-044). **Phát hiện mới (GPT):** L_tb "đổi chiều theo cáp" có thể do **khác vùng đo** (Hydro mask ↔ LineVue box), chưa chắc do cáp.

![quy trình](ALN-CONS-071/figs/quy_trinh.png)
*Cách đọc: hàng trên = 5 bước đầu (xám = thủ tục, xanh dương = hồ sơ nền, vàng = chọn tập, xanh lá = nháp máy); cột trái = 5 trạng thái so hồ sơ nền và hành động; bên phải dưới = người xác nhận → cổng good enough trên gold → 3 kết quả.*

## 1. Grok — đối chiếu từng câu với số liệu dự án
| Q | Grok | Đối chiếu số liệu | Claude |
|---|---|---|---|
| Q1 | Cold start gần đúng slide 1; **RF nền 1 lớp chạy song song VLM** (không chỉ ứng viên); "good enough" = **công người / ảnh** (chính) + tỉ lệ ảnh chỉ xác nhận + R theo tâm ≥ 0,75–0,80 + ổn định 2 lô; chuyển khi công ổn định 2 lô và "chỉ xác nhận" ≥ 60–70 % | V0: QĐ 119 thước = công người / ảnh ✅. Nhưng hiện cấu hình B: xoá ~4,5 box / ảnh (EXP-119) → **tỉ lệ ảnh "chỉ xác nhận" gần 0** → ngưỡng 60–70 % không đạt được nếu không có giao diện xoá một lần / tầng lọc âm. Ngưỡng R tâm 0,75–0,80 và 60–70 %: **V3, chưa có số** | Đồng ý dùng công người làm thước chính; ngưỡng con số phải đo ở V4 pilot |
| Q2 | Qwen 2B / 4B **chưa đủ tin cậy làm nháp chính**; thứ tự: RF nền 1 lớp + tiêu chuẩn pixel → VLM gọi lớp / mô tả trên vùng RF → DINOv2 kNN few-shot (gọi lớp + novelty) → người vẽ | V0: Qwen tìm vết đã thất bại (CONS-039 Q10 bài học 5) · GPT zero-shot tìm vết chỉ ~2 box / ảnh (EXP-019) · RF khởi tạo Hydro +0,19–0,21 so COCO (EXP-022). RF Hydro **zero-shot** trên cáp mới (chưa train khách): chưa đo đúng cách (lần duy nhất chạy thẳng: 125 / 137 box ngoài cáp, chưa cắt dải / chuẩn hoá cỡ) | **Đồng ý** — EXP-121 đúng vai (gọi lớp, không tìm vết). Thiếu: phải đo RF Hydro zero-shot có cắt dải + chuẩn hoá cỡ sợi trước khi coi là nguồn nháp chính |
| Q3 | Gold riêng **bắt buộc**: 20–30 ảnh, ≥ 5 video, chọn trước khi xem kết quả máy; 2 người hoặc 1 người vẽ 2 lần cách ≥ 48 giờ (V4); không train; gold Hydro chỉ còn vai trò khởi tạo + học đặc tính trong domain Hydro | V0: khớp luật ALN-206 (vẽ lại mù ≥ 48 giờ) · E3 20 ảnh hiện chưa theo quy chuẩn (CA-048) | **Đồng ý** — gold LineVue mới vẽ theo V4 |
| Q4 | Đo **nền cáp** (bề rộng sợi, L*, tương phản cục bộ, nhám, coh, b* / C*) + **vùng nghi** (cỡ theo sợi, góc lệch sợi, tương phản, nhám, số mảnh); khoảng cách **Mahalanobis / z theo hồ sơ** + **KS test**; "trong dải" = p5–p95 hồ sơ + Mahalanobis < ngưỡng (hiệu chỉnh trên dữ liệu có); ít video → bootstrap theo video, gắn "thấp tin cậy" | V0: máy đã đo bề rộng sợi theo cáp (EXP-044: A 69 · B 56 · C 44 px) · EXP-095 đã đo nền 2 nguồn: Hydro C* 2–4, LineVue C* gấp 3, sợi to gấp ~2, nhám thấp hơn, sáng đổi mạnh giữa video → **đủ dữ liệu để thử ngay** | **Đồng ý; làm được ngay** — kiểm "gán hồ sơ" bỏ-1-video trên 17 video LineVue + 3 cáp Hydro (§3) |
| Q5 | Cùng chiều → **dịch mức** bằng 5–15 ảnh người xác nhận; đổi chiều (coh, L_tb) → gắn **DOMAIN_SPECIFIC**, không dùng quyết định tự động | V0: EXP-095 deposit / scratch cùng chiều 2 nguồn (nhám scratch z 0,47 ↔ 1,03) · Phần D đã có trạng thái `cho_theo_cap` (QĐ 298) ≈ DOMAIN_SPECIFIC · "5–15 ảnh": V3 | **Đồng ý**; map DOMAIN_SPECIFIC = `cho_theo_cap` (không thêm tên mới) |
| Q6 | Novelty: RF cao + xa mọi lớp đã biết → OTHER / NOVELTY; VLM mô tả không khớp class card → OTHER; người khai báo lớp mới | V0: OTHER = vùng âm (QĐ 286) · cổng lớp tin thấp → người (QĐ 304 / 306) — đã có một phần, **chưa có khoảng cách "xa mọi lớp"** | Đồng ý; thêm điểm novelty vào bộ gọi lớp (DINOv2 khoảng cách tới tâm lớp) |
| Q7 | Rủi ro lớn nhất: gán nhầm hồ sơ → ngưỡng sai cả lô; giảm: điểm tin cậy gán hồ sơ · tin thấp → người xác nhận hồ sơ trước · chạy song song 2 hồ sơ gần nhất so khác biệt · theo dõi trôi đặc tính | — | **Đồng ý** |

**Grok thiếu / cần sửa:**
- Ngưỡng "good enough" (R tâm 0,75–0,80 · chỉ xác nhận 60–70 %) và "5–15 ảnh hiệu chỉnh" **không có căn cứ số** — chỉ dùng làm giả thuyết.
- Không nhắc RF Hydro **chưa từng được đo zero-shot đúng cách** trên cáp khác (cắt dải + chuẩn hoá cỡ sợi) — Grok đặt nó làm nguồn nháp số 1.
- Quy trình 7 bước đặt "so hồ sơ" ở bước 6 (sau khi người đã sửa) — nên chọn hồ sơ **ngay bước 1** (để có ngưỡng pixel cho nháp), bước 6 chỉ kiểm lại.

## 1b. Grok bản 2 — đánh giá đề xuất Claude §4 + khác bản 1
| # | Grok bản 2 | Khác bản 1 | Claude |
|---|---|---|---|
| B1 | Đề xuất Claude §4 **đúng hướng, khả thi** (0 USD, local); điểm mạnh: gold không train · không ngưỡng chung · kết hợp VLM + RF nền + pixel | mới | — |
| B2 | **Vai trò VLM trong §4.1 còn quá lạc quan** (chưa có số LineVue): VLM chỉ gọi lớp / mô tả **trên vùng RF**, không tìm vùng | rõ hơn bản 1 | **Đồng ý — Claude sửa:** §4.1 bỏ "VLM zero-shot vẽ nháp", VLM = gọi lớp trên box RF (đúng EXP-121) |
| B3 | Good enough: thứ tự ưu tiên công người → tỉ lệ chỉ xác nhận → R tâm trên gold → ổn định 2 lô; ngưỡng "chỉ xác nhận" **65–70 %** | bản 1: 60–70 % | V3 — giữ làm giả thuyết, đo ở V4 pilot (hiện B xoá ~4,5 box / ảnh → chưa thể đạt) |
| B4 | Hiệu chỉnh dịch mức cần **8–15 ảnh** người xác nhận | bản 1: 5–15 | V3 — đo bằng thử gán hồ sơ bỏ-1-video (§3) + đường học theo số ảnh |
| B5 | Người sửa **20–40 ảnh** | bản 1: 15–40 | V3 |
| B6 | **Thứ tự triển khai:** (1) quy chuẩn vẽ box + gold riêng (V4) → (2) module so hồ sơ **mức tối thiểu, nền cáp trước** → (3) EXP-121 Qwen trên vùng RF → (4) chỉ khi có số mới quyết VLM có được làm nguồn nháp chính | mới | **Đồng ý** — khớp QĐ 313 §4b (1a V4) + ALN-323 (so hồ sơ) + ALN-316 (EXP-121) |
| B7 | Đề nghị viết tiếp **đặc tả module so hồ sơ** (schema + giả mã quyết định) | như bản 1 | Có thể nhận — nhưng nên có số thử gán hồ sơ (§3) trước khi đặc tả ngưỡng |
**Sửa đề xuất Claude theo Grok:** cold start = **RF nền 1 lớp + tiêu chuẩn pixel (hồ sơ gần nhất) tìm vùng**; Qwen / DINOv2 **chỉ gọi lớp + novelty** trên vùng RF; GPT trả tiền không dùng (QĐ 201).

## 1c. GPT — đối chiếu với số liệu dự án (Andy Tin #1612)
| Q | GPT | Đối chiếu số liệu | Claude |
|---|---|---|---|
| Q1 | Tách **3 tập**: phát triển (người sửa, có thể train) · hiệu chỉnh / kiểm thử (chọn ngưỡng, cấu hình) · **gold khách** (chỉ quyết good enough, không train, không chọn ngưỡng). Good enough đo 4 nhóm: tìm lỗi (R, bỏ sót) · chất lượng box · gọi lớp theo lớp · công người. Gate 3 kết quả **PASS_LIMITED / INCONCLUSIVE / FAIL** | V0: lỗi "chọn ngưỡng trên chính mẫu" đang có thật — vết ngắn 16 / 16 trong mẫu → 0,88 bỏ-1-vết; vùng li ti 0,89 → 0,56 bỏ-1-video. Pilot LineVue 23 ảnh = 76 vết (~3,3 vết / ảnh) → gold 20–30 ảnh ≈ 65–100 vết | **Đồng ý** — 3 tập là sửa quan trọng nhất của đề xuất Claude; gate 3 kết quả khớp cách CONS-039 đã đề (INCONCLUSIVE → tiếp tục có theo dõi) |
| Q2 | Qwen: **chưa đủ bằng chứng**, benchmark theo thứ tự 2B lượng tử hoá zero-shot trên crop → 2B few-shot → 4B nếu vừa 6 GB → DINOv2; đo macro-F1, recall từng lớp, UNKNOWN, **lỗi JSON, thời gian, VRAM**; đo riêng tìm vùng ↔ gọi lớp | V0: phiên 19 Qwen (dải cáp) từng **lỗi CUDA thiếu VRAM khi GPU đang bận train** → VRAM 6 GB là giới hạn cần đo, nhất là 4B + few-shot nhiều ảnh · EXP-121 README v0.1 có Q4z / Q4f / Q2z nhưng chưa có lỗi JSON / VRAM / 2B trước | **Đồng ý** — sửa EXP-121 v0.2: 2B trước, thêm lỗi JSON + giây / box + VRAM |
| Q3 | Gold theo **miền vận hành** (khách × cáp × camera × ánh sáng), không chỉ theo tên khách; cỡ: pilot 20–30 ảnh · xác nhận ~100 vùng phân tầng · challenge set; Andy vẽ 2 lần = **intra-rater**, không gọi là inter-annotator; Hydro = pretrain / tham khảo / đánh giá riêng miền Hydro | V0: LineVue có 3 loại cáp A / B / C trong cùng khách (EXP-044) → đúng là cần gold theo cáp | **Đồng ý** |
| Q4 | **Tách 2 hồ sơ:** Domain / Cable Profile (nền: hình học sợi, màu, texture nền, điều kiện chụp) ↔ Defect Feature Profile (đặc tính vùng ứng viên + **hồ sơ âm**); không dùng hồ sơ nền để kết luận lớp lỗi. So sánh: **median + MAD trước**, Mahalanobis chỉ khi đủ mẫu (ít mẫu → covariance không ổn định); KS / MMD phát hiện lệch miền; MATCH chỉ khi nhiều nhóm đặc tính cùng khớp, không thì PROFILE_AMBIGUOUS | V0: REF-018 V3 đã dùng họ công thức **z_mad_video / z6_nen_box** (median + MAD) · LineVue 17 video, Hydro 3 cáp → ít mẫu so số chiều đặc tính | **Đồng ý GPT, không theo Grok** (Grok: Mahalanobis trước) — dữ liệu ít video + họ z_mad sẵn có |
| Q5 | Cùng chiều khác mức → thử dịch mức / thang; khác độ phân tán → hiệu chỉnh calibration; đổi chiều → DOMAIN_SPECIFIC / UNVALIDATED. Cỡ: **30–50 vùng dương + 50–100 nền khó mỗi cáp** (mốc RPT-046). Đổi chiều coh / L_tb: kiểm định nghĩa, **vùng đo mask ↔ box**, nền, camera trước | V0: **L_tb Hydro đo trên mask chuyên gia, LineVue đo trên box** (RPT-046 §3.4: "không so Hydro ↔ LineVue khi khác loại vùng đo") → đổi chiều có thể do **khác vùng đo**, chưa chắc do cáp | **Đồng ý; GPT bắt đúng chỗ dự án chưa kiểm** — cỡ hiệu chỉnh: Grok 8–15 ảnh ↔ GPT 30–50 vùng: đều V3, đo bằng đường học |
| Q6 | Tách **DOMAIN_NOVELTY** ↔ **CLASS_NOVELTY**; trạng thái KNOWN_CLASS · KNOWN_CLASS_LOW_CONFIDENCE · UNKNOWN_CLASS · DOMAIN_NOVELTY · UNCERTAIN_CANDIDATE · NON_DEFECT; UNKNOWN_CLASS ≠ NON_DEFECT; không tự tạo lớp | V0: cây lớp V1 có L0 DEFECT / NON_DEFECT / UNCERTAIN + OTHER (QĐ 286) — chưa tách UNKNOWN_CLASS khỏi OTHER-âm | **Đồng ý** — thêm UNKNOWN_CLASS vào taxonomy (V1 v1.2) |
| Q7 | Mặc định an toàn: thiếu bằng chứng → **COLD_START / PROFILE_AMBIGUOUS**, không tự chọn hồ sơ gần nhất; bảng 9 rủi ro (nhầm hồ sơ · hồ sơ chỉ có dương · nhãn thiếu · dùng gold chỉnh ngưỡng · ít video · đổi camera · VLM sai tự tin · model tự xác nhận · đo sai vùng) | khớp QĐ 313 điều kiện P0 | **Đồng ý** |

**GPT bổ sung ngoài câu hỏi:** máy trạng thái hồ sơ **MATCH · NEAR_MATCH · AMBIGUOUS · OUT_OF_DOMAIN · COLD_START** · schema hồ sơ tối thiểu (YAML, không điền số đoán) · nguyên tắc **"hồ sơ dùng lại được cho phép đo nền chưa chắc dùng lại được cho quyết định lớp lỗi"** · 6 chỗ sửa §4 Claude (đã nhận, xem §2) · lộ trình P0 V4 / ALN-317 / thiết kế gold → P1 Domain Profile v0.1 · Defect Feature Profile v0.1 · EXP-121 · thử gán hồ sơ → P2 cổng cold start · nhãn chuẩn · train.

## 1d. Grok ↔ GPT — chỗ khác nhau và chọn
| Điểm | Grok | GPT | Chọn | Vì sao |
|---|---|---|---|---|
| Phép so hồ sơ | Mahalanobis + KS | **median + MAD trước**, Mahalanobis khi đủ mẫu | **GPT** | ít video; REF-018 đã dùng z_mad |
| Hồ sơ | 2 tầng trong 1 cơ chế | **2 hồ sơ tách rời** (nền ↔ lỗi) | **GPT** | tránh dùng nền để kết luận lớp |
| Good enough | công người + "chỉ xác nhận" ≥ 65–70 % | 4 nhóm chỉ số + gate PASS_LIMITED / INCONCLUSIVE / FAIL | **GPT + công người làm chỉ số chính** | không có căn cứ cho mốc 65–70 % |
| Cỡ hiệu chỉnh | 8–15 ảnh | 30–50 vùng dương + 50–100 nền khó / cáp | **chưa chọn** — đo đường học | cả hai V3 |
| Tập dữ liệu | gold + người sửa | **3 tập** phát triển / hiệu chỉnh / gold | **GPT** | lỗi chọn ngưỡng trên chính mẫu đã thấy |
| Thứ tự | V4 + gold → so hồ sơ nền → EXP-121 | V4 ∥ ALN-317 ∥ thiết kế gold → hồ sơ → EXP-121 → thử gán hồ sơ | **giống nhau** | — |

## 2. Quy trình cold start → Stage 1 cho khách / miền mới (Claude, sau Grok + GPT)
| Bước | Việc | Đầu ra | Cổng |
|---|---|---|---|
| 1 | Nhận data → khoá hash · manifest (khách, cáp, camera, ánh sáng) · chia theo video | `dataset_manifest` | — |
| 2 | **Hồ sơ nền (Domain Profile)**: đo hình học sợi, màu, texture nền → so hồ sơ có sẵn bằng median + MAD | trạng thái MATCH / NEAR_MATCH / AMBIGUOUS / OUT_OF_DOMAIN / COLD_START + lý do | AMBIGUOUS / COLD_START → **không áp ngưỡng cũ**, người xác nhận |
| 3 | Class card + prompt (phiên bản) | `class_card_version` | định nghĩa đủ rõ |
| 4 | **Chọn 3 tập trước khi ai xem:** phát triển · hiệu chỉnh · **gold theo miền** (pilot 20–30 ảnh, ≥ 5 video) | khoá hash | gold không train, không chọn ngưỡng / prompt |
| 5 | Nháp: **RF 1 lớp + tiêu chuẩn pixel tìm vùng**; Qwen (2B trước) / DINOv2 **chỉ gọi lớp + novelty trên vùng RF**; ngưỡng lỗi chỉ dùng phần đã chứng minh chuyển giao | đề xuất + trạng thái KNOWN / LOW_CONF / UNKNOWN_CLASS / UNCERTAIN | — |
| 6 | Người xác nhận trên tập phát triển (V4, giao diện 3 tầng + xoá một lần) — log thao tác + thời gian | nhãn có provenance | không chắc → UNKNOWN |
| 7 | **Cổng good enough** trên gold: tìm lỗi · box · gọi lớp theo lớp · **công người** | PASS_LIMITED / INCONCLUSIVE / FAIL | PASS_LIMITED → Stage 1 **chỉ trong miền đã kiểm** |

## 3. Việc làm được ngay (đề xuất README cho ALN-323)
**Thử "gán hồ sơ nền" bỏ-1-video (GPT P1 "profile matching pilot"):** đo vector nền mỗi video (17 video LineVue + Hydro 3 cáp) → bỏ từng video ra, gán vào hồ sơ gần nhất (**median + MAD theo nhóm đặc tính**, KS; MATCH chỉ khi nhiều nhóm cùng khớp) → đúng loại cáp (A / B / C, Hydro / LineVue) bao nhiêu %; tỉ lệ "tin thấp". Dữ liệu + code đo nền có sẵn (EXP-044 · EXP-095), 0 USD, không `_09` / `_14`.

**Thiếu sót phiếu CONS-071 (Andy Tin #1622):** phiếu §3 **không ghi "Qwen tìm vết đã thất bại"** (chỉ ghi ở CONS-070 §7) và §4.1 lại đề xuất "VLM zero-shot vẽ nháp" → GPT / Grok phản biện việc dùng VLM làm detector như việc chưa thử. Kết luận 2 AI vẫn **khớp** lịch sử dự án (Qwen tìm vết thất bại; gọi lớp chưa thử) — lỗi soạn phiếu của Claude, không đổi kết luận.

**Việc sửa kèm — để sau, không làm trong lượt tư vấn này (Andy Tin #1613):** EXP-121 README v0.2 (2B trước · lỗi JSON · giây / box · VRAM) · cây lớp V1 v1.2 thêm UNKNOWN_CLASS (≠ OTHER-âm) · kiểm lại đổi chiều L_tb / coh **cùng loại vùng đo** (mask ↔ box) trước khi gắn `cho_theo_cap`.

## 4. Kết luận + việc chờ Andy quyết
| # | Nội dung | Grok | GPT | Claude đề nghị |
|---|---|---|---|---|
| 1 | Hướng Andy: định nghĩa sơ bộ + so hồ sơ đặc tính cho data / cáp mới; không mượn GT Hydro | đồng ý | đồng ý | ✅ **QĐ 314** (Andy Tin #1616) |
| 2 | Quy trình 7 bước §2 (3 tập · 2 hồ sơ · máy trạng thái · cổng 3 kết quả) | gần giống | đề xuất gốc | ✅ **QĐ 315** (Andy Tin #1618) — đã ghi RPT-046 §3.0 |
| 3 | Qwen chỉ gọi lớp trên vùng RF; không chọn 2B / 4B trước khi đo | đồng ý | đồng ý | ✅ **QĐ 317** (Andy Tin #1623) |
| 4 | Không tự động: chọn Qwen làm chính · chuyển Stage 1 vì vài chục mẫu · gold 20–30 ảnh làm nghiệm thu cuối · áp toàn bộ ngưỡng hồ sơ cũ · tự khai lớp mới · tự loại box theo hồ sơ · train RF chưa duyệt | — | liệt kê | ✅ **QĐ 316** (Andy Tin #1621) |
| 5 | Việc đầu tiên làm được: **thử gán hồ sơ nền bỏ-1-video** (§3, ALN-323) | đề xuất | "profile matching pilot" P1 | README [ALN-EXP-122 v0.1 DRAFT](../../../experiments/ALN-EXP-122_20261114_GAN_HO_SO_NEN_BO_1_VIDEO/README.md) (Tin #1626) — chờ duyệt |

## 5. Andy làm rõ · phản biện · duyệt (Tin #1613–#1624)
| Tin | Andy | Claude trả lời / sửa | Kết quả |
|---|---|---|---|
| #1613 | *"đang tư vấn CONS-071 — sao lại nhảy qua EXP-121"* | Claude nhận lỗi bày việc phụ; 3 việc sửa kèm chuyển "để sau" | sửa báo cáo |
| #1615–#1616 | *"1 là gì"* → *"ok"* | hướng: định nghĩa sơ bộ → đo đặc tính data mới → so hồ sơ (trong dải / lệch / lớp lạ); không mượn GT nguồn khác; duyệt hướng chưa cho chạy | **QĐ 314** |
| #1617–#1618 | *"2 quy trình 7 bước là gì"* → *"ok"* | 7 bước §2 làm thiết kế chuẩn; code từng bước cần README | **QĐ 315** — RPT-046 §3.0 |
| #1619 | *"3 … trước đây qwen yếu, nay đưa vào làm gì"* | Qwen yếu ở **tìm vết** (đã thử, thất bại); **gọi lớp chưa thử**; giữ vì cold start khách chưa có nhãn (DINOv2 cần mẫu; Qwen đọc class card) | giải thích |
| #1620–#1621 | *"4 danh sách không tự động là gì"* → *"ok"* | 7 việc máy không tự làm khi chưa có số / người; không cấm người thử (QĐ 275) | **QĐ 316** — RPT-046 §3.0 |
| #1622 | *"GPT chưa biết đã từng thử phải không?"* | đúng — phiếu CONS-071 sót "Qwen tìm vết thất bại" (lỗi soạn phiếu Claude); kết luận GPT vẫn khớp | ghi thiếu sót §4 trên |
| #1623 | *"thử duyệt 3 (giữ Qwen ở vai trò đã giới hạn, đo rồi quyết)"* | Qwen không tìm vết; chỉ gọi lớp trên box RF khi EXP-121 đạt; chưa chọn 2B / 4B; README EXP-121 chưa duyệt | **QĐ 317** |
| #1624 | *"thử gán hồ sơ nền bỏ-1-video … là gì"* | thử bước 2 QĐ 315 trên 15 video LineVue + Hydro 3 cáp: giả từng video là data mới → máy gán đúng / không chắc / sai; README = kế hoạch, Andy "viết" → duyệt → chạy | chờ "viết" |

## Lịch sử
| Version | Ngày | Thay đổi |
|---|---|---|
| v1.1 | 2026-11-14 | §5 Andy làm rõ / phản biện / duyệt Tin #1613–#1624 · §4 mục 1–4 ✅ QĐ 314–317 (Andy Tin #1625) |
| **v1.0** | 2026-11-14 | Andy Tin #1614 "tổng hợp hết ý kiến tư vấn và phân tích báo cáo": §0 tóm tắt + hình quy trình · §4 kết luận + việc chờ Andy · việc sửa kèm để sau (Tin #1613) · Copilot không trả lời CONS-071 |
| v0.3 | 2026-11-14 | GPT (Tin #1612): §1c Q1–Q7 · §1d Grok ↔ GPT chọn · §2 quy trình viết lại (3 tập · 2 hồ sơ · máy trạng thái · gate 3 kết quả) · việc sửa kèm |
| v0.2 | 2026-11-14 | Grok bản 2 (Tin #1610): §1b đánh giá đề xuất Claude + khác bản 1; sửa bước 3 quy trình (VLM chỉ gọi lớp trên vùng RF) |
| v0.1 | 2026-11-14 | Grok (Tin #1609) — đối chiếu Q1–Q7 + quy trình 8 bước + đề xuất thử gán hồ sơ bỏ-1-video; chờ GPT / Copilot |
