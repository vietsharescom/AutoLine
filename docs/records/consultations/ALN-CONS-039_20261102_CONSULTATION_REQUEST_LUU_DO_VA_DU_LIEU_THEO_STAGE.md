# ALN-CONS-039 — Phiếu yêu cầu tư vấn: pipeline theo đề bài đã chốt — model nào cho dataset nào, zero-shot hay few-shot, kết hợp model, gold Hydro hay LineVue, nhận dataset khách, bộ lớp 3 tầng cho khách sau
ID: ALN-CONS-039 | Version: v0.3 | Status: DRAFT | Date: 2026-11-02
Loại: PHIẾU YÊU CẦU
Liên quan: ALN-138 · pipeline 12 bước (`configs/pipeline_map.yaml`, `pipeline.html`) · QĐ 91 (kế hoạch E1–E3) · ALN-CONS-028 FINAL (QĐ 59, F01–F32) · ALN-CONS-034 B01–B18 (QĐ 84, bộ lớp 3 tầng) · ALN-RPT-012 v0.1 DRAFT §5 / §7 · Andy_Note/bang_ket_qua_thi_nghiem.md v1.0 · README gốc CAL / LVL / ALN (Phụ lục A)
Nguồn được hỏi: GPT · Grok · Copilot (Andy chọn) — nguyên văn ở `ALN-CONS-039/` (không sửa)
Dự án: AutoLine (project_id: autoline)

<!-- §1 = PHIẾU GỬI ĐI: dán nguyên §1 (gồm Phụ lục A, B). Tự đủ — người nhận không đọc được repo; mã nội bộ chỉ trong ngoặc để tra.
     v0.3 (Andy #712 / #713): rà khớp toàn bộ pipeline 12 bước + đề bài James J01–J21 + F01–F32 + QĐ hiệu lực; chỗ đề xuất Claude lệch
     quyết định đã duyệt ghi rõ "LỆCH — cần QĐ"; Phụ lục A = chi tiết đầy đủ mọi lượt train (cấu hình, dữ liệu, thời gian, VRAM, kết quả, nguồn). -->

## 1. Phiếu yêu cầu tư vấn (dán nguyên phần này cho AI / dev)
Ai soạn: Claude AutoLine | câu gốc Andy:
- #709: "ghi cho tôi vào báo cáo tư vấn consultation request, kèm bảng data và tư vấn lại dùng lưu đồ nào data nào"
- #711: "đính kèm đề xuất của claude là gì. muốn tư vấn gì? tập trung vào quy trình pipeline theo đề bài, model nào tương ứng dataset nào, zero shot hay fewshot? kết hợp các model thế nào tốt nhất. gold dataset gì hydro hay linevue data set khách đưa vào thế nào, nhớ về thiết kế 3 tầng dữ liệu tương lai có khách hàng khác classes"
- #712: "request consultation phải thống nhất theo toàn bộ pipeline và đề bài đã chốt. rà soát kỹ đầy đủ"
- #713: "file kết quả training … phải ghi chi tiết đầy đủ"

### 1.1 Mục đích — chúng tôi muốn gì
Chúng tôi xây một **pipeline tự gán nhãn lỗi bề mặt dây cáp điện cao thế**: AI vẽ nháp, người sửa trên CVAT. Mục tiêu sản phẩm: **giảm ≥ 20 % giờ gán nhãn mà không giảm chất lượng nhãn**. Khách đầu tiên là LineVue; về sau sẽ có **khách khác với bộ lớp khác**.

Pipeline 12 bước và thiết kế kỹ thuật (32 dòng F01–F32) **đã được chủ dự án duyệt**. Vừa phát hiện **mọi số đo LineVue của dự án trước đều dùng nhãn sai chuẩn** (mục 1.2 e). Vì vậy chúng tôi xin bạn **rà lại chính pipeline đã duyệt**:
- gắn model nào vào từng ô, trên dataset nào;
- zero-shot hay few-shot ở đâu; kết hợp model thế nào;
- gold là gì;
- dataset khách mới đưa vào thế nào;
- bộ lớp 3 tầng có giữ được khi khách sau khác lớp không.

**Bạn không thiết kế lại từ đầu.** Bạn chỉ ra ô nào trong bản đã duyệt cần đổi, và vì sao. Đề xuất của Claude (§1.4) là bản để phản biện, **chưa phải quyết định**.

### 1.2 Hiện trạng — đã có gì

#### a) Đề bài (3 slide của James, nguyên văn ô; J = mã ô)
| Slide | Ô |
|---|---|
| **1 — Cold start: first labels for a new class** | J01 Define class (type, anchors, prompts) → J02 Build gold set (*people label a small set; it is never trained on*) → J03 VLM finds items (*boxes or points; Qwen locally; GPT only if data is public*) → J04 SAM 3 makes masks (*box prompt → mask → OBB*) → J05 Good enough? (*score the drafts on the gold set*) → J06 YES: VLM + SAM 3 draft, people check and adjust · J07 NO: people label from scratch in CVAT → J08 go to labeling loop |
| **2 — Stage 1 (no pre-label model yet)** | J09 next batch of client images → J10 VLM finds items → J11 SAM 3 masks → J12 people verify (fix drafts in CVAT) → J13 enough labels to train? (NO → next batch) |
| **2 — Stage 2 (pre-label model drafts, retrained as labels grow)** | J14 train model v1 on all verified labels → J15 model drafts (boxes and masks) → J16 people verify → J17 retrain due? (N new labels) → J18 retrain, **kept if better on the gold set** |
| **3 — Action items** | J19 LineVue GPT test ~50 ảnh, xem bằng mắt · J20 Qwen local, so độ đúng box với model thương mại · J21 pipeline một người dùng |
| Ghi chú slide | "Client data is never pooled" · "Gold set scores every model … never used for training" |

**Quyết định của chủ dự án (Andy) đang hiệu lực, liên quan phiếu này:**
| QĐ | Nội dung |
|---|---|
| 2, 18 → 84 | Lớp = 7 lớp chuyên gia Hydro; QĐ 84 mở thành **bộ lớp linh động 3 tầng** (mục c), 7 lớp Hydro là bộ chuẩn đầu tiên |
| 4, 89 | **Được gộp dữ liệu nhiều nguồn để train**, có ghi nguồn (lệch có chủ đích với "never pooled") · GPT / API dùng được trên mọi bộ (thử nghiệm, dữ liệu công khai) |
| 5, 29 | Zero-shot chạy thật ở cold start, là baseline chính · model nền chỉ là nguồn nháp khi qua cổng trên LineVue |
| 10, 62 | Chuẩn lớp duy nhất = **chuyên gia Hydro-Québec**; Andy **không phải chuyên gia**; LineVue chỉ có **nhãn vận hành**, không có expert gold |
| 14 | Train và chạy thật **cùng tỉ lệ** cỡ sợi (tạm ~75 px / sợi) |
| 25 | Hydro không có holdout riêng; **5-fold theo cụm** (193 nhóm vết, 114 cụm) → số Hydro là cross-validation |
| 56–58 | Luật thắng −20 % giờ · **khách mới không phải vẽ lại** · vẽ tay ~10 ảnh **chỉ để đo giờ** (ngoại lệ thí nghiệm, nhãn không train, không làm thước) · người sửa được thêm vết sót |
| 88 | Tạm dừng cải thiện GPT **gọi tên** (crop / prompt / anchor); gợi ý lớp của GPT chỉ là gợi ý |
| 91 | Kế hoạch E1–E3 (mục g) — duyệt **chuẩn bị**, chưa duyệt chạy |

#### b) Pipeline 12 bước đã chốt (lưu đồ James + bước chuẩn bị) — hiện ở bước 6
| Bước | Việc | Ô James | Cổng đã duyệt | Trạng thái 02/11 |
|---|---|---|---|---|
| 0 | Kho dữ liệu + manifest sha256 | thêm | đủ sha256, 0 biến động | XONG (9 bộ, 32.617 tệp, 15,6 GB) |
| 1 | EDA | thêm | EDA Hydro + LineVue | XONG |
| 2 | Define class (type · anchors · prompts) | J01 | bộ lớp + khai báo lớp DONE | XONG — 7 lớp Hydro + bộ lớp 3 tầng (QĐ 84) |
| 3 | Chuẩn hoá ảnh: tách vùng cáp, bỏ thước, tô nền | thêm | code Hydro DONE · dải cáp LineVue (Qwen → SAM 3) **không chặn** | Hydro 4.798 / 4.798 ảnh ĐẠT phần máy; còn vài kiểm sâu |
| 4 | Thu gọn khung video LineVue | thêm | **không chặn** (chỉ tối ưu công) | lượt thử KHÔNG ĐẠT |
| 5 | Build gold set + thước đo + chia + chặn rò | J02 | thước đo · chia Hydro khoá · bộ chặn · `_09` nghiệm thu một lần — **không chặn** model nền / Stage 0 | chia Hydro 5-fold khoá; thước box khoá (IoU 0,5 ghép 1–1); mask / OBB chưa |
| **6** | **VLM finds items** | J03 · J19 · J20 | model nền Hydro (5-fold + checkpoint toàn Hydro) + GPT tìm vùng Hydro DONE · **khoá pipeline v0** | **ĐANG LÀM:** chuẩn bị E1–E3 (QĐ 91) |
| 7 | SAM 3: box → mask → OBB | J04 | chạy thật | chưa |
| 8 | Good enough? → YES / NO | J05–J08 | **cổng tạm = giờ người trên lô sửa đầu** (F26) → xác nhận bằng nghiệm thu `_09` một lần | chưa |
| 9 | Stage 1: lô → nháp → người sửa → đủ nhãn? | J09–J13 | lô sửa đầu chạy thật, log thao tác + đổi lớp; vẽ tay vs sửa nháp theo F25–F26 | chưa |
| 10 | Stage 2: train v1 → model nháp → sửa → retrain, giữ khi tốt hơn | J14–J18 | retrain chỉ khi đạt F32; giữ model khi tốt hơn trên **bộ đánh giá đã khoá** | chưa |
| 11 | Pipeline một người dùng + bàn giao | J21 | chạy thật đầu → cuối · holdout `_14` một lần | chưa |

#### c) Thiết kế kỹ thuật đã duyệt — các dòng F liên quan (CONS-028 FINAL, QĐ 59; đã sửa bởi QĐ 89 / 90 / 91)
| Dòng | Nội dung đã duyệt (rút gọn) |
|---|---|
| F01 | Giữ khung lưu đồ James; ô "VLM finds items" dùng **model nền Hydro và / hoặc VLM** |
| F03 | Model nền = RF-DETR Small **7 lớp Hydro**; 5-fold theo cụm = đánh giá phát triển; **checkpoint chạy khách = train toàn Hydro** với cấu hình chọn ở 5-fold; "được làm nháp ngay" — **QĐ 91: chưa vào E3, chưa loại** |
| F04 | **Model nền chung + model thích nghi từng khách**; mỗi checkpoint truy được dữ liệu, nhãn, split, tiền xử lý, code, cấu hình |
| F05 | GPT tìm vùng: prompt trung tính (mọi vết, không tên lớp, không giới hạn số); **cắt dải cáp ×2 = mốc**, không mặc định tối ưu; so nguyên khung / ×1 / ×2 / ×3; cửa sổ chồng 30–50 % hợp box bằng WBF IoU 0,5 |
| F06 | Qwen **không** tìm vết; chỉ tìm dải cáp → SAM 3 mask |
| F15 | SAM 3 từ box = mốc mask; nhánh model có đầu mask chỉ khi có mask hợp lệ đã kiểm |
| F16 | Chấm 4 khâu: **A** vị trí (bỏ lớp) · **B** lớp trên vùng ghép đúng · **G** hình học · **C** cả chuỗi. Box: ghép 1–1 IoU 0,5; mask / OBB chỉ số riêng (chưa khoá). P / R / F1 theo lớp **chỉ trên Hydro** |
| F20 | Lớp trọng yếu = ≥ ~30 vết độc lập **và** ≥ 2 video trong nhãn đã kiểm — đủ điều kiện vận hành, không phải bằng chứng chuyên gia |
| F21 / F22 | `_09` nghiệm thu vận hành **một lần**, sau khi khoá pipeline v0 + cổng tạm; người duyệt đánh dấu điểm nghi lỗi **trước khi thấy đề xuất**; báo "độ phủ", không gọi recall · `_14` = holdout vận hành niêm phong, mở **một lần** lúc bàn giao · cả hai **độc lập một phần** (đã có người xem ở dự án trước) |
| F23 / F24 | Không chuyên gia; nhãn LineVue báo khách là *"operational reference labels … verified by a non-expert reviewer"*; không tuyên bố "expert-validated" |
| F25 | Đo giờ trên **2 tập ảnh riêng** (không làm cùng ảnh 2 cách): tập 1 vẽ tay ~10 ảnh (chỉ đo giờ) · tập 2 lô sửa đầu |
| F26 | R = (T_sửa − T_vẽ) / T_vẽ, T_sửa gồm mọi thời gian (chạy đề xuất, chờ API, kiểm, thêm vết, sửa). Đạt khi cận trên KTC 95 % < −0,20; ngưỡng `human_added` / `uncertain` đăng ký trước; **bỏ tuyên bố recall** |
| F27 | Bật "sửa nháp" **tạm** khi qua F26 trên lô sửa đầu, **chính thức** sau `_09`; cổng chung, theo lớp chỉ báo |
| F28 | Thứ tự: đợt 0 chuẩn hoá + model nền + N1 + vẽ tay → đợt 1 GPT tìm vùng + dải cáp → **khoá pipeline v0** → đợt 2 **chạy model nền + GPT trên lô sửa đầu** → `_09` — **QĐ 91 thay bằng E1 → E2 → E3 → F26 cho phạm vi hiện tại** |
| F30 | Khách khác miền (lò hơi, thiết bị): ngoài phạm vi hiện tại; giữ hạ tầng, bộ lớp mới là dự án riêng |
| F31 | **Chọn ảnh chủ động cho lô Stage 1:** ưu tiên ảnh model nền không chắc / đa dạng video, không ảnh liên tiếp gần trùng, không ảnh niêm phong |
| F32 | **"Đủ nhãn để train" đếm theo vết độc lập / lớp:** 0 vết = model nền / zero-shot · 1–5 = chỉ gợi ý · ~10–30 = hiệu chỉnh nhẹ · **≥ ~30 vết + nhiều video + nhãn đã kiểm → train Stage 2**. Đây là dải định hướng, không phải luật tự động |

**Mâu thuẫn chưa giải (chờ Andy, sau E1–E3):** F03 (model nền "làm nháp ngay") với QĐ 5 ("chỉ khi qua cổng LineVue").

#### d) Bộ lớp linh động 3 tầng (QĐ 84, bảng chốt B01–B18)
| Tầng | Là gì | Hiện có |
|---|---|---|
| **1 · Gói tài sản** | Thư mục cấu hình cho một loại tài sản: danh mục lớp, mức, luật vẽ, mô tả cho VLM, ảnh mẫu, nguồn chuẩn. Gói đầu **đồng thời là template** để chuyên gia bên khách tự viết gói của họ | `cable/` |
| **2 · Danh mục lớp** | `class_id` **bất biến**, tên, mức, nguồn, trạng thái (`active` / `deprecated` / `merged` / `split` / `superseded`), `cha` tuỳ chọn | 7 lớp: broken strand · welded strand · bent strand · long scratch · crushed · spaced strands · deposit |
| **3 · Hồ sơ** | Lớp **bật** + ánh xạ nhiều-về-một + phiên bản + sha. CVAT, prompt VLM, model, thước chấm **chỉ đọc hồ sơ**. Lớp không bật → `out_of_scope` | `hydro7` (chuẩn) · `linevue_exploratory` (chỉ để thử) |
| **+ Khuôn nhãn** | Mỗi box ghi: lớp · mức · hình học · trạng thái · thuộc tính tuỳ chọn. Nhãn gốc bất biến; nhãn theo hồ sơ **tính lại** (projection) | — |

**5 trạng thái ngoài lớp, dùng chung mọi gói:**

| Trạng thái | Nghĩa | Khi train | Khi chấm |
|---|---|---|---|
| `not_defect` | Đã xác nhận không phải lỗi: chấm đen, mốc, bóng, phản xạ | **Mẫu âm** (không phải lớp thứ 8) | Dự đoán trúng = **FP** |
| `uncertain` | Người duyệt không chắc | Vùng bỏ qua | Báo độ phủ |
| `out_of_scope` | Lớp có trong danh mục, hồ sơ không bật | Vùng bỏ qua | Báo số lượng + % theo lô |
| `other_defect` (+ `subtype`) | Lỗi thật chưa có lớp | Vùng bỏ qua | Báo số lượng + % theo lô (canh "thùng rác") |
| `not_assessed` | Lớp mới được thêm, ảnh cũ chưa xét cho lớp đó | Vùng bỏ qua; ảnh chưa xét **không bao giờ** thành mẫu âm cho lớp mới | — |

Giao diện luôn có mục "other", dẫn tới `uncertain` / `out_of_scope` / `other_defect`.

**Các luật khác của bộ lớp:**
- **Model gắn phiên bản hồ sơ**: không chạy với hồ sơ không tương thích.
- So 2 phiên bản **chỉ trên phần lớp ánh xạ tương đương**.
- **Thước đo phân 3 tầng:**
  - *lõi* dùng chung: ghép, P / R / F1, KTC, giờ người;
  - *gói*: đơn vị lấy mẫu, box hay mask, ngưỡng IoU;
  - *hồ sơ*: lớp được chấm.
- Khác cỡ vết thì **chuẩn hoá ảnh**, không đổi thước.

**Giới hạn đã ghi:** thêm lớp vào YAML không có nghĩa là hỗ trợ được ngành mới. Bớt lớp làm F1 tăng không phải tiến bộ. Gói ngành khác **chưa làm** (khớp F30).

**Phân đợt:**
- Đợt 1 đã làm: danh mục, hồ sơ, validator, sinh CVAT / prompt từ hồ sơ.
- Đợt 2, khi tới Stage 2: detector + thước chấm **số lớp động**.

#### e) Bảng dữ liệu — cột "Nhãn theo chuẩn nào" là điểm mấu chốt
| Bộ | Ảnh | Số lượng | Nhãn theo chuẩn nào · ai gán | Dùng được cho gì bây giờ |
|---|---|---|---|---|
| **Hydro CableInspect-AD** (công khai, CC BY-NC-SA) | Video phòng thí nghiệm, nền xanh, cáp ngang, 1920 × 1080; 1 sợi ≈ 36–38 px | **4.798 khung · 3.864 box · 193 lỗi vật lý · 114 cụm** · 644–~900 mask | **Chuẩn Hydro · chuyên gia** · box xoay | Gold nghiên cứu (5-fold theo cụm) · train model nền (F03) · gộp train Stage 2 (ghi nguồn) |
| **LineVue — ảnh** (Kinectrics) | Robot ngoài trời, cáp dọc, ≥ 3 loại dây; 1 sợi ≈ 72–78 px; vết nhỏ (cạnh ngắn trung vị ~28 px) | **2.241 ảnh / 18 video** | Khách chỉ chia thư mục `good` / `anomaly` — **không khớp vết** (7 / 10 ảnh "good" có lỗi) | Nguồn ảnh mọi giai đoạn |
| LineVue — `_09`, `_14` | như trên | 194 + 226 ảnh | — | `_09` nghiệm thu 1 lần (F21 / F22) · `_14` bàn giao 1 lần · **độc lập một phần** |
| LineVue — **nhãn v1.5 dự án trước** (GT1 / GT2 50 ảnh · GT3 24 · VALID 15 · train 85 ảnh / 566 vết) | như trên | GT3 262 box, **mold 82 / 254 vết** | **Chuẩn Andy v1.5 — SAI CHUẨN** (có mold / deposit nghĩa riêng / discoloration / shadow / other) · Andy vẽ. Mold + deposit = 31 % vết train, 41 % VALID, 50 % GT3 | **Không dùng** — không train, không làm thước. GT1 / GT2 còn dựng từ chính đề xuất máy |
| LineVue — checkpoint RF-DETR học trên v1.5 | — | 1 model | Đã học cả mold | **Không dùng** (kể cả khởi tạo) |
| LineVue — **mask dải cáp** | như trên | **882 ảnh** (Qwen + SAM 3) | Hình học sợi cáp, không phải nhãn lỗi | **Dùng được** (cắt dải cáp cho VLM, chuẩn hoá) |
| LineVue — **pilot 25 ảnh** (AutoLine) | 15 video, không `_09` / `_14` | **25 ảnh · 82 box + 8 vùng bất định** (long scratch 39 · crushed 33 · deposit 9 · welded 1) | **Luật 7 lớp Hydro** · vẽ mù trước khi xem máy, khoá sha · **người không chuyên** · chấm đen / mốc **không vẽ**, **chưa đánh dấu `not_defect`** | **Thước E1** (nhãn vận hành) — bộ duy nhất trên LineVue đúng luật Hydro |
| Ngoài (transmission-line, Wire Rope, RF100…) | ảnh cáp khác | 1.185 · 16.524 … | bên thứ ba | Pretrain đã thử: +1,4–1,54 F1, không đạt (Phụ lục A, A3) |

**Hệ quả:** nhãn LineVue chuẩn Hydro để train hiện **bằng 0**. Nguồn đầu tiên sẽ là nhãn sửa xong ở E3 (~20 ảnh), rồi các lô Stage 1.

#### f) Bằng chứng đã đo — tóm tắt (chi tiết đầy đủ: **Phụ lục A** train · **Phụ lục B** zero-shot)
**Còn đứng vững (Hydro, nhãn chuyên gia):**
| Câu hỏi | Kết quả chính |
|---|---|
| Zero-shot VLM tìm vết | GPT-6 Astra **F1 72,1** @ IoU 0,3 (579 khung) · GPT-6.1 Sol 77,7 vs Astra 81,7 trên 234 khung |
| Few-shot detector | RF-DETR Small 44 box / lớp (~311 box) **72,1** = GPT zero-shot · đường học 9 / 23 / 128 lỗi → 72,6 / 76,1 / 80,6 |
| Full detector | RF-DETR Small 1 lớp **83,05** (val), test 68,2 · 7 lớp đúng lớp 0,64–0,69 |
| Mask | Mask2Former mask F1 84,7 · SAM 2 / 3 từ box IoU 0,28–0,70 (box > điểm) |
| Gọi tên | GPT 0,579 · DINOv2-kNN 0,70 (khác tập) · Mask2Former macro 72,5 |
| Nhãn qua công cụ | Nhãn AI + người duyệt kỹ → train **79,7 vs 79,8** nhãn chuyên gia; duyệt qua loa **−5,5** |

**Mức tin "Yếu — nhãn sai chuẩn" (LineVue, đo trên nhãn v1.5 hoặc nhãn thư mục khách):**
- GPT ×2 F1 0,44 (GT1, lạc quan).
- GPT R 0,16 / P 0,80 (GT3; mold 82 / 254 vết → **R có thể bị đánh giá thấp**).
- RF-DETR học LineVue R 0,52 (luật chạm lỏng) / R 0,12–0,32 @ IoU 0,3.
- DINOv2 AUROC 0,845.
- Các nguồn tìm 21–28 % vết.
- Hành vi tin được về định tính: GPT "trần mềm" ~2 box / ảnh, 8–9 / 24 ảnh trả 0 box.

**Thất bại đã biết:**
- RF-DETR Hydro chạy thẳng trên LineVue (không chuẩn hoá cỡ, không cắt dải): **125 / 137 box ngoài cáp**. Bản có chuẩn hoá chưa đo.
- Qwen + SAM 3 cả chuỗi: F1 0,01; nháp tốn công hơn vẽ tay.
- Hợp nguồn nháp: R tăng, báo sai × 4.
- Nháp xấu tốn ~6–8 thao tác / khung, so với ~1 khi vẽ mới (Hydro).

**Chưa đo:** giờ người LineVue · GPT tìm vết LineVue theo luật Hydro · thước mask LineVue.

#### g) Kế hoạch đang chạy (QĐ 91 — duyệt chuẩn bị, chưa duyệt chạy)
- **E1:** GPT tìm vùng (khâu A, bỏ lớp), cắt dải cáp ×1 / ×2.
  - LineVue: 25 ảnh pilot. Hydro: 226 khung + ~40 khung sạch, tách đã xem / chưa xem.
  - Thước: IoU 0,5 ghép 1–1 bỏ lớp; vùng bất định → bỏ qua (không TP / FP / FN).
- **E2:** vẽ tay ~10 ảnh, bấm giờ (F25 tập 1).
- **E3:** sửa nháp GPT (box + lớp gợi ý) ~20 ảnh, ≥ 8 video; bấm giờ + 6 loại thao tác (giữ · sửa hình · xoá · đổi lớp · thêm · bất định).
- **F26** bootstrap theo cụm video → **bật tạm / không bật / chưa đủ bằng chứng**.
- **Ngưỡng dừng:** GPT ×2 có R < 0,2 **và** P < 0,5 → không chạy E3, đi nhánh NO (J07).
- **Ngoài phạm vi giai đoạn này:** model nền Hydro trong E3 · retrain · auto-accept · `_09` · thí nghiệm mới ngoài E1–E3.
- Trần **10 USD** API.

### 1.3 Vấn đề — muốn tư vấn gì
Pipeline 12 bước + F01–F32 + bộ lớp 3 tầng **đã duyệt**. Chúng tôi xin bạn **rà lại 6 điểm**, sau khi biết nhãn LineVue cũ sai chuẩn:
1. **Model ↔ ô ↔ dataset:** mỗi ô James (J03 / J04 / J10 / J11 / J14 / J15) dùng model nào, train / chạy trên dữ liệu nào.
2. **Zero-shot / few-shot:**
   - ô nào zero-shot, ô nào few-shot;
   - chuyển từ GPT zero-shot sang detector học trên nhãn khách ở mức nhãn nào (F32);
   - model nền Hydro có còn là nguồn chính ở cold start (F01 / F03) không.
3. **Kết hợp model:** nối tiếp theo giai đoạn, hợp nguồn, hay cascade (đề xuất → xác minh). Tốt nhất cho **giờ người**, không chỉ cho F1.
4. **Gold:** Hydro hay LineVue. Khách không có chuyên gia thì ô J02 / J05 / J18 chấm trên gì, khi `_14` chỉ mở 1 lần và không được vẽ gold LineVue (QĐ 57 / 62).
5. **Nhận dataset khách mới:** quy trình từ lúc nhận ảnh đến cold start, khớp bước 0–5.
6. **Bộ lớp 3 tầng với khách khác lớp:** phần nào của pipeline dùng lại, phần nào làm mới theo từng khách. Model nào gắn chặt 7 lớp Hydro.

- **Rủi ro thấy được:**
  - Chọn model trên LineVue hiện gần như "mù" (số cũ sai chuẩn).
  - Người sửa không chuyên hay giữ báo sai (duyệt qua loa −5,5 F1).
  - Model học Hydro chỉ biết 7 lớp Hydro.
  - Vết LineVue nhỏ hơn 2–4 lần so với Hydro.
- **Ngoài phạm vi (không cần góp ý):**
  - Công cụ gán nhãn (CVAT).
  - Định nghĩa từng lớp Hydro.
  - Hạ tầng / GPU.
  - Định nghĩa lớp cho ngành khác (chờ chuyên gia khách).
  - Thiết kế lại pipeline 12 bước từ đầu.

### 1.4 Hướng chúng tôi đề xuất + chỗ cần chi tiết hơn — đề xuất của Claude, nhờ phản biện (chưa phải quyết định)
Ký hiệu: **KHỚP** = theo đúng dòng đã duyệt · **LỆCH — cần QĐ** = Claude đề xuất khác bản đã duyệt hoặc ngoài QĐ 91, chỉ làm khi Andy ra quyết định mới.

**A. Gắn model vào từng bước / ô James**
| Bước · ô | Đề xuất Claude | Chế độ | Dữ liệu | Căn cứ · khớp / lệch |
|---|---|---|---|---|
| 2 · J01 | Prompt VLM, nhãn CVAT, cấu hình model, thước **sinh từ hồ sơ** (LineVue: `hydro7`) | — | Gói `cable` | KHỚP QĐ 84 |
| 3 | Chuẩn hoá: cắt dải cáp (Qwen → SAM 3, có sẵn 882 ảnh) + đưa về **cùng cỡ sợi** cho mọi model | — | Hydro + LineVue | KHỚP F06, QĐ 14 |
| 5 · J02 | Xem bảng D | — | — | — |
| 6 · J03 | **GPT-6.1 Sol trên dải cáp ×2**, prompt trung tính (F05) — nguồn nháp cold start được đo trong E1–E3 | **Zero-shot** VLM | Ảnh khách đã chuẩn hoá | KHỚP F05, QĐ 91 |
| 6 · J03 | **Model nền RF-DETR 7 lớp Hydro** (checkpoint toàn Hydro, F03): giữ là **ứng viên**, đo **một lần có chuẩn hoá** trên 25 ảnh pilot rồi mới quyết làm nguồn chính hay bỏ | Zero-shot (học trước) | Hydro → ảnh khách | F01 / F03 coi là nguồn chính; QĐ 91 chưa cho vào E3 → **phép đo này LỆCH — cần QĐ** (ngoài QĐ 91) |
| 6 · J03b | GPT gợi ý lớp trên box (M1); **người chốt**; GPT được trả `uncertain` / `not_defect` | Zero-shot | Box nháp | KHỚP QĐ 88, B11 |
| 6 · J20 | Qwen **không** tìm vết | — | — | KHỚP F06 |
| 7 · J04 / J11 | **SAM 3 (hoặc SAM 2) từ box**, không từ điểm | Zero-shot hình học | Box nháp | KHỚP F15 |
| 8 · J05 | Cổng = **giờ người** E2 / E3 (F26) + ngưỡng dừng E1; xác nhận `_09` một lần (F21 / F22) | — | E1 / E2 / E3 / `_09` | KHỚP F26 / F27, QĐ 91 |
| 8 · J07 | Nhánh NO: người vẽ tay; **vẫn vào Stage 1** (nhãn vẽ tay cũng là nhãn duyệt) | — | — | KHỚP slide |
| 9 · J09 | Lô Stage 1 chọn **chủ động** (F31): đa dạng video, ảnh model không chắc, không gần trùng, không ảnh niêm phong | — | ~1.782 ảnh / 15 video (trừ pilot, E2, E3, 50 ảnh gold cũ, `_09`, `_14`) | KHỚP F31 |
| 9 · J12 | Người sửa: 6 loại thao tác + giờ; mọi box mang lớp hoặc 1 trong 5 trạng thái; **chấm đen / mốc gán `not_defect`** | — | — | KHỚP B05 / F25 |
| 9 · J13 | "Đủ nhãn?" đếm **vết độc lập / lớp** theo F32: 1–5 chỉ gợi ý · ~10–30 hiệu chỉnh nhẹ · **≥ ~30 vết + ≥ 2 video** → train | — | — | KHỚP F32 / F20 |
| 10 · J14 | **RF-DETR Small** (1 lớp tìm ± 7 lớp), **768 px**; train trên nhãn LineVue đã duyệt **+ Hydro chuyên gia sau chuẩn hoá cùng cỡ sợi** (ghi nguồn); `not_defect` làm mẫu âm; khởi tạo COCO hoặc checkpoint Hydro (so cả hai) | **Few-shot → full** | LineVue duyệt + Hydro | KHỚP F04, QĐ 4 / 14 / 89 · cấu hình theo Phụ lục A (A1–A3) |
| 10 · J15 | Mask + gọi lớp: **Mask2Former** khi đủ mask duyệt; SAM 2 dự phòng; cờ bất đồng 3 model | Full | Mask đã duyệt | KHỚP F15 · Phụ lục A (A9–A11) |
| 10 · J17 / J18 | Retrain khi đạt F32; **giữ model mới chỉ khi thắng model cũ / GPT** trên bộ đánh giá đã khoá (bảng D) **và** giờ người lô sau không tăng | — | Bảng D | KHỚP cổng bước 10; tập đánh giá: xem D |
| 11 · J21 | Pipeline một lệnh; `_14` một lần | — | `_14` | KHỚP F22 |

**B. Zero-shot hay few-shot — theo giai đoạn**
| Giai đoạn | Chế độ | Khớp |
|---|---|---|
| Cold start (0 nhãn khách) | **Zero-shot VLM** (GPT) — chạy thật, baseline chính | QĐ 5 / 29, F05 |
| Cold start — model nền Hydro | Zero-shot "học trước" (detector học trên Hydro, chưa thấy nhãn khách) — **ứng viên**; chỉ dùng được khi hồ sơ khách ánh xạ vào `hydro7` | F03 · QĐ 91 D1 |
| Few-shot VLM (ảnh mẫu / anchor trong prompt) | **Không làm bây giờ** | QĐ 88 |
| 1–5 vết / lớp | Chỉ gợi ý | F32 |
| ~10–30 vết / lớp | Hiệu chỉnh nhẹ (fine-tune ngắn từ model nền) — **Claude muốn đo**, chưa có kế hoạch | F32 |
| ≥ ~30 vết / lớp + ≥ 2 video | **Few-shot detector** (Stage 2 v1); Hydro: 44 box / lớp ≈ GPT zero-shot, đủ nhãn vượt (83 vs 72) | F32 · Phụ lục A |

**C. Kết hợp model — đề xuất: nối tiếp theo giai đoạn, chạy song song lúc chuyển giao, không hợp nguồn ở cold start**
1. **Cold start:** một nguồn (GPT) → SAM → người sửa, để đo giờ người của **một** nguồn. KHỚP QĐ 91 D1.
2. **Chuyển giao:** khi detector đủ nhãn (F32), chạy **GPT và detector song song trên cùng lô** (người chỉ thấy một nguồn, nguồn kia chấm ngầm trên phần đã duyệt). Nguồn thắng vẽ nháp lô sau. Gần F28 đợt 2 ("chạy model nền + GPT trên lô sửa đầu").
3. **Hợp nguồn / cascade** (detector đề xuất rộng → GPT hoặc bộ lọc xác minh): chỉ mở khi đo thấy recall là nút thắt. Bằng chứng cũ: union làm báo sai × 4 → có thể tăng giờ người. **LỆCH — cần QĐ** nếu làm trước E1–E3.
4. SAM chỉ làm hình học, không tìm vết.

**D. Gold — Hydro hay LineVue**
| Tập | Vai trò | Không dùng cho | Khớp |
|---|---|---|---|
| **Hydro chuyên gia** (5-fold theo cụm) | **Gold nghiên cứu duy nhất**: so model, so prompt, đường học | Không suy số sang LineVue | QĐ 10 / 25 |
| **Pilot 25 ảnh LineVue** | Thước vận hành E1 | Không train; không chỉnh prompt / ngưỡng sau khi xem số | QĐ 91 |
| **Nhãn đã duyệt của lô Stage 1 / E3** | Train Stage 2 (phần train) · một phần **giữ lại làm tập đánh giá vận hành dùng lặp** cho J18, ghi rõ "không độc lập, không phải gold" | Không gọi là gold chuyên gia | Claude đề xuất cho câu hỏi treo T2 — **cần QĐ** |
| `_09` | Nghiệm thu vận hành **một lần** | Không chỉnh pipeline theo `_09` | F21 / F22 |
| `_14` | Holdout bàn giao **một lần** | Không dùng lặp cho J18 | F22 |
| Chuyên gia khách (nếu có sau này) | Xác minh mẫu nhỏ → gold khách thật | — | câu hỏi treo T4 |

**Không đề xuất** vẽ mới một bộ gold LineVue: trái QĐ 57 / 62 (khách không vẽ lại, không có chuyên gia).

**E. Nhận dataset khách mới — quy trình khớp bước 0–5**
1. **Bước 0:**
   - Ảnh vào kho chỉ đọc + thẻ dataset + manifest sha256.
   - **Không nhập nhãn cũ của khách** khi chưa kiểm chuẩn (bài học v1.5).
2. **Bước 0 / 5:**
   - **Niêm phong ngay**, trước khi ai xem: 1 video nghiệm thu vận hành (vai trò `_09`) + 1 video bàn giao (vai trò `_14`).
   - Chia theo video / cụm.
3. **Bước 1:** EDA (cỡ sợi, cụm vết, phân bố video).
4. **Bước 2:**
   - Khách cùng loại tài sản → **hồ sơ** mới trong gói có sẵn (bật / gộp / bớt lớp).
   - Khác loại tài sản → **gói mới** theo template, do chuyên gia khách viết (F30: dự án riêng).
   - Lớp mới → ảnh cũ `not_assessed`.
5. **Bước 3:** chuẩn hoá ảnh theo gói (cắt vùng tài sản, cùng cỡ chuẩn).
6. **Bước 6 trở đi:** cold start zero-shot với prompt sinh từ hồ sơ. Khách **chỉ đưa ảnh + prompt** (QĐ 57).
   - Đo giờ vẽ tay ~10 ảnh là **ngoại lệ thí nghiệm của LineVue** (QĐ 58), **không phải bước sản xuất**.
   - Khách sau đo bằng chỉ số vận hành của lô.
7. **Gộp dữ liệu khách để train:** được (QĐ 89, ghi nguồn). **Chấm luôn tách theo khách** và theo hồ sơ.

**F. Bộ lớp 3 tầng với khách khác lớp — dùng lại / làm mới**
| Thành phần | Khách cùng tài sản, khác lớp | Khách khác tài sản |
|---|---|---|
| Lõi pipeline, 5 trạng thái, khuôn nhãn, thước lõi, giờ người, chặn rò | Dùng lại | Dùng lại |
| VLM tìm vết + gọi tên (prompt từ hồ sơ), SAM | **Dùng lại, chỉ đổi hồ sơ** — lý do VLM giữ vai trò cold start | Dùng lại + mô tả VLM mới trong gói |
| Model nền Hydro (7 lớp) | Chỉ khi hồ sơ ánh xạ vào `hydro7`; lớp mới → không có | Không dùng |
| Detector Stage 2 | **Train lại theo hồ sơ** (đầu ra số lớp đổi — đợt 2 B12); dùng chung backbone / khởi tạo | Train mới |
| Thước gói (đơn vị lấy mẫu, box / mask, IoU) | Dùng lại | Làm mới |

**G. 4 điều chỉnh sau khi biết nhãn LineVue cũ sai chuẩn (P1–P4)**
| # | Đề xuất | Khớp |
|---|---|---|
| P1 | Chấm E1: box GPT rơi vào chấm đen / mốc → **FP theo chuẩn Hydro**, báo riêng "báo nhầm trên chấm đen". **Điều kiện:** pilot chưa đánh dấu vùng `not_defect` → phải đánh dấu bổ sung **trước khi chạy E1**, khoá sha | KHỚP B07 (dự đoán trúng `not_defect` = FP) · cần ghi vào README E1 (Andy duyệt) |
| P2 | Hạ mức tin mọi số LineVue cũ xuống "Yếu — nhãn sai chuẩn"; bỏ kết luận "GPT recall thấp trên LineVue" | Sửa tài liệu, không đổi QĐ |
| P3 | Giữ khuyến nghị Stage 2 = RF-DETR + Mask2Former, ghi rõ căn cứ chỉ từ Hydro | Không đổi QĐ |
| P4 | Tập đánh giá LineVue lâu dài (bảng D, câu hỏi treo T2) thành việc mở gấp, quyết sau E1–E3 | Cần QĐ khi quyết |

**Claude chưa chắc nhất ở:**
- Có nên đo model nền Hydro có chuẩn hoá trước khi quyết nguồn chính (A, dòng J03 thứ hai).
- Tập đánh giá vận hành dùng lặp do người không chuyên duyệt có đủ để quyết J18 không.
- Gộp Hydro vào train Stage 2 LineVue: giúp hay làm lệch, khi miền khác nhiều.

### 1.5 Kế hoạch thử nghiệm — nhờ tư vấn kế hoạch này
- **Mục tiêu:** có bật GPT vẽ nháp không: E1 → E2 → E3 → F26 → bật tạm / không bật / chưa đủ bằng chứng.
- **So sánh:**
  - E1: GPT ×1 vs ×2.
  - E3 (sửa nháp) vs E2 (vẽ tay).
  - *Đề xuất thêm, LỆCH — cần QĐ:* model nền Hydro bản chuẩn hoá trên cùng 25 ảnh.
- **Dữ liệu:**
  - E1: 25 ảnh / 82 box + 8 bất định; Hydro 226 khung + ~40 khung sạch.
  - E2: ~10 ảnh. E3: ~20 ảnh / ≥ 8 video.
  - Đếm theo vết; KTC bootstrap theo cụm video.
- **Tiêu chí (chốt trước):**
  - E1: IoU 0,5 ghép 1–1 bỏ lớp; bất định → bỏ qua; dừng khi R < 0,2 và P < 0,5.
  - F26: Đạt khi cận trên < −0,20; Không đạt khi cận dưới ≥ 0; còn lại → chưa kết luận.
- **Chống rò:**
  - Không dùng `_09` / `_14` / nhãn v1.5 / 50 ảnh gold cũ.
  - Không chỉnh prompt / ngưỡng sau khi xem số.
  - Danh sách ảnh khoá sha.
- **Chi phí:** trần 10 USD API · ~30 ảnh giờ người · GPU local (RF-DETR Small train ≤ ~5 GB VRAM — Phụ lục A).

### 1.6 Câu hỏi + khuôn trả lời
- **Q1 — Model ↔ ô ↔ dataset:** bảng A có khớp đề bài James và pipeline 12 bước không? Ô nào bạn đặt model / dữ liệu khác?
- **Q2 — Model nền Hydro (F01 / F03):** sau khi biết số LineVue cũ sai chuẩn, model nền RF-DETR 7 lớp Hydro còn nên là nguồn chính ở cold start không? Có nên đo nó **có chuẩn hoá** trên 25 ảnh pilot trước khi quyết? Thiết kế tối thiểu + luật dừng?
- **Q3 — Zero-shot / few-shot (bảng B, F32):** các mức 1–5 / 10–30 / ≥ 30 vết có hợp lý cho LineVue (vết nhỏ, người duyệt không chuyên) không? Few-shot VLM có đáng thử ở cold start không?
- **Q4 — Kết hợp model (bảng C):** nối tiếp + chạy song song lúc chuyển giao, hay union / cascade? Cách nào tốt nhất cho **giờ người**?
- **Q5 — Train Stage 2:** chỉ nhãn LineVue đã duyệt, hay gộp Hydro chuyên gia sau chuẩn hoá cỡ? Khởi tạo COCO hay checkpoint Hydro? Cấu hình Phụ lục A (15 epoch, batch 2 × 8, lr 1e-4, 768 px, ô dải cáp) có cần đổi cho LineVue?
- **Q6 — Gold (bảng D):** đồng ý Hydro = gold nghiên cứu duy nhất, LineVue chỉ có thước vận hành? Ô J18 "kept if better on the gold set" nên chấm trên tập nào, khi `_14` chỉ mở 1 lần và không được vẽ gold LineVue mới?
- **Q7 — Nhận dataset khách (bảng E):** thiếu bước nào? Niêm phong bao nhiêu, chọn thế nào?
- **Q8 — Bộ lớp 3 tầng (bảng F):** pipeline có đứng vững khi khách sau khác lớp không? Phần nào phải làm mới mà chúng tôi bỏ sót? Có nên giảm phụ thuộc vào model nền 7 lớp Hydro vì lý do này?
- **Q9 — P1–P4:** đúng / sai / thiếu? Riêng P1: tính box GPT trên chấm đen là FP có công bằng không, khi luật "không vẽ chấm đen" do chính người vẽ không chuyên áp?
- **Q10 — Số cũ (Phụ lục A / B):** số LineVue nào của dự án trước vẫn dùng được để xếp thứ tự giữa các nguồn, hay bỏ hết?
- **Q11 — Trong pipeline đã duyệt (mục b, c), dòng nào bạn cho là sai hoặc thiếu sau thông tin mới? Bạn sẽ làm khác thế nào?**

**Trả lời theo khuôn, mỗi Q:** Quan điểm · Lý do · Nguồn (link, trang) · Độ tin cậy (cao / vừa / thấp). **Bắt buộc:** chỉ ra chỗ chúng tôi có thể đang sai. Không chắc thì nói không chắc; không bịa nguồn.

### Phụ lục A — Chi tiết mọi lượt train / fine-tune (3 dự án)
Nguồn: README / báo cáo gốc. Số là số dự án đó đã ghi, chưa chạy lại.
- **CAL** = Auto_Label (21/09–10/10).
- **LVL** = LineVue_Label (09–28/10).
- **ALN** = AutoLine (29/10–nay).

**Thước:**
- F1 box **không xét lớp**, ghép Hungarian @ IoU 0,3, trừ khi ghi khác.
- **Ngưỡng điểm chọn trên chính tập chấm (val)** ở CAL, nên số lạc quan.
- Ngày 09/10 phát hiện đáp án val CAL sai góc xoay 31 box. Chấm lại thì mọi số +2–3,7 điểm, thứ tự model không đổi.

**A-I. Hydro, nhãn chuyên gia (CAL):** train 2.514 khung / 2.418 box · val 579 khung / 441 box / 29 lỗi vật lý · test 790 khung / 769 box (đọc 1 lần)

| # | Model · khởi tạo | Lớp | Dữ liệu train | Cấu hình | Thời gian · VRAM | Kết quả | Mức tin · giới hạn | Nguồn |
|---|---|---|---|---|---|---|---|---|
| A1 | RF-DETR Small · COCO | 1 | đủ 2.418 box | 15 epoch · batch 2 × accum 8 · lr 1e-4 · độ phân giải mặc định · chọn `best_total` · 1 seed | 1 giờ 43 phút | val **80,0 → 80,6** (P 86,1 · R 74,6 @ t 0,3); IoU 0,5: 71,9 · **test 68,2** (IoU 0,5: 56,1) · chấm lại đáp án đúng: **83,05** | Mạnh; 1 seed; khoảng cách val → test lớn chưa giải thích | CAL-RES-016 / 030, EXP-015 / 084 |
| A2 | RF-DETR Small / Medium · COCO | 1 | đủ, nhãn đúng góc | như A1 · 3 seed | — | Small **82,28 ± 0,38** · Medium 81,64 (không hơn) · dao động seed + checkpoint ~2,9 điểm | Mạnh | CAL-EXP-080 / 081 |
| A3 | RF-DETR Small · COCO | 1 | **44 box / lớp ≈ 311 box** | như A1 · 3 seed | — | **72,1** (đáp án đúng ~74,3) · **768 px: 74,0 (+2,0; chấm lại +2,41 ĐẠT)** · pretrain transmission-line → Hydro: 73,4 (+1,4 / +1,54 không đạt) · copy-paste synthetic −1,4 / −0,4 · xoay ±10° / 180°: 69,4 / 71,5 (âm) · CLAHE, SAHI, ưu tiên lỗi dài: âm | Mạnh; lợi ở ít nhãn chưa chắc giữ khi đủ nhãn | CAL-EXP-045 / 084, RES-030 |
| A4 | RF-DETR Small · COCO | 1 | đường học **9 / 23 / 128 lỗi vật lý** | như A1 · 1 seed | — | 72,6 / 76,1 / 80,6 | Vừa; F1 tăng theo **số lỗi vật lý**, không theo số khung | CAL-RES-030 |
| A5 | RF-DETR Small · COCO | **7** | đủ | **10 epoch** · còn lại như A1 | — | tìm lỗi 78,5 · **đúng lớp 69,0**; theo lớp: bent 0,95 (1 lỗi) · welded 0,91 · spaced 0,77 · deposit 0,75 · long scratch 0,59 · crushed 0,51 · broken 0,35 | Mạnh; crushed ↔ broken / welded nhầm | CAL-EXP-040 / 059 |
| A6 | RF-DETR Medium · COCO | 1 | đủ | **576 px · 6 epoch** | ~15 phút / epoch | 77,4 (Small 15 ep 80,0); từng epoch nhỉnh hơn Small 5 / 6 | Chưa kết luận (chưa đủ epoch) | CAL-RES-030 |
| A7 | RF-DETR Small · train tiếp | 1 | đủ, **ô 960 × 540** | 2 epoch | — | 77,7 | Âm tính | CAL-RES-030 |
| A8 | **YOLO11n** · `yolo11n.pt` | 1 | đủ | **50 epoch · imgsz 640 · batch 16** · 1 seed | — | val 71,5 @ t 0,3 (chấm lại → **77,6**) · test 58,0 · 44 box / lớp **64,4** · gộp YOLO + RF-DETR 79,9 (không lợi) | Mạnh; thua RF-DETR ~5 | CAL-RES-016, EXP-014 / 057 |
| A9 | **Mask2Former Swin-T** · COCO-instance | 7 (mask) | **433 khung có mask** chuyên gia | 20 epoch · đánh giá mỗi 4 epoch · input **1024 × 576** | 86 phút | **mask-level F1 84,7** · IoU đầu–cuối 0,541 · lỗi dài 0,50 · làm detector box 65,9 · gọi lớp macro **72,5** (RF-DETR 7 lớp 62,8) | Vừa–Mạnh; 101 mask val; licence checkpoint cần kiểm | CAL-EXP-033 / 062 / 073 |
| A10 | RF-DETR-Seg Small · COCO | 1 | như A9 | 20 epoch | 63 phút | F1 74,2 · mask lỗi dài 0,29 | Vừa; kém Mask2Former | CAL-EXP-031 |
| A11 | Chuỗi **RF-DETR → Mask2Former (ghép G1) + SAM 2 dự phòng + cờ 3 model** | — | A1 + A9 | — | — | box 79,95 · mask IoU 0,537 · lỗi dài trung vị 0,614 · cờ bắt mask kém **14 / 14** | Mạnh; production của CAL | CAL-RES-031 |
| A12 | RF-DETR Small train trên **nhãn AI + người duyệt (mô phỏng)** | 1 | 2.158 khung · 1 seed | như A1 | — | duyệt **kỹ**: **79,7 vs 79,8** nhãn chuyên gia (Δ −0,1, KTC [−3,9; +3,5]) · duyệt **qua loa** (giữ 530 báo sai, bỏ 669 lỗi sót): 74,3 (**−5,5**); broken strand 53 → 13 % | Vừa; mô phỏng, 1 seed, chưa chứng minh "không kém" | CAL-EXP-044, RES-031 |
| A13 | Mask2Former + **612 mask giả không duyệt** (trọng số 0,5) | mask | 433 + 612 | 3 seed | — | clDice lỗi dài +0,044 / −0,012 / −0,039 · phủ ≥ 90 % chiều dài +0,075…+0,100 | Không đạt (107 mask spaced sai chuẩn) | CAL-RES-031 (FID-214 B1) |
| A14 | Đo giờ duyệt (người không chuyên) | — | 20 khung val / đợt | — | ~60 s / khung (R003) | gán loại đúng 41 % (R003) – 85 % (R001) | Mẫu nhỏ; nhầm deposit ↔ welded, crushed ↔ broken | CAL-RES-031 |

**A-II. Hydro, nhãn chuyên gia (LVL)** — TRAIN v3 3.296 khung (train 2.162 + train-val 538, tách theo đơn vị) · chấm **gold hydro_sim 289 khung** · F1 @ IoU 0,3 **có xét lớp**, trừ khi ghi khác

| # | Model · khởi tạo | Lớp | Dữ liệu train | Cấu hình | Thời gian · VRAM | Kết quả | Mức tin · giới hạn | Nguồn |
|---|---|---|---|---|---|---|---|---|
| A15 | RF-DETR NANO + Seg NANO · COCO | 7 | 48 khung (thử khô) | 2 epoch | 15,7 s / epoch, 2.638 MB · Seg 22,3 s, 3.540 MB | Chỉ kiểm kỹ thuật | — | LVL-EXP-007 |
| A16 | **RF-DETR Small · COCO** (không khởi tạo từ checkpoint CAL vì rò gold) | **7** | TRAIN v3 (2.162 khung train) | 15 epoch · batch 2 × accum 8 · lr 1e-4 · `best_total` · ngưỡng chọn trên train-val · **3 seed** | 2,6–3,0 giờ / seed · VRAM ≤ 4,70 GB | **có lớp 0,641 / 0,648 / 0,655** (P 0,73–0,81 · R 0,54–0,57) · không lớp 0,70 · point 0,42–0,60 · theo lớp (trung vị): welded 0,89 · spaced 0,83 · broken 0,75 · deposit 0,62 · crushed 0,55 · **long scratch 0,18 · bent 0,00** · train-val 0,72 / 0,69 / 0,72 | Mạnh trong miền; **licence: chỉ nội bộ** (Hydro CC BY-NC-SA) | LVL-EXP-010 |
| A17 | Mask2Former Swin-T · COCO-instance | mask | 454 khung đủ mask + khung sạch | 20 epoch · input 1024 × 576 · 3 seed | 1,1–6,6 giờ / seed (tràn VRAM ở s0 / s1) | best epoch 4 / 12 / 4 · IoU đầu–cuối train-val 0,52 / 0,56 / 0,57 | Vừa | LVL-EXP-010 |
| A18 | RF-DETR-Seg Small (cờ) | — | như A17 | 20 epoch · 1 seed | 1,1 giờ · 5,27 GB | cờ `MASK_DISAGREE` / `MASK_SHARED` gắn ~½ nháp — chỉ để xếp ưu tiên | — | LVL-EXP-010 |
| A19 | RF-DETR Small · COCO — **đường học theo ảnh / lớp** | 7 | k = 10 / 20 / 50 / 100 / 200 ảnh / lớp, rút theo nhóm, lồng nhau | như A16, `num_workers` 2 · **2 seed** | — | k10 ~0,31 → **k200 0,66–0,68** (≈ 1.600 khung đạt 0,9 × A16); spaced đủ ở ~100; crushed k200 0,37 / 0,62 (lệch seed) | Mạnh; chưa bão hoà | LVL-EXP-012 |
| A20 | RF-DETR Small · COCO — **đường học theo số lỗi / lớp** | 7 | u = 1 / 2 / 5 / 10 lỗi / lớp (cả video của lỗi) | như A16 · 2 seed | 22–76 phút / lượt · ≤ 4,6 GB | u5 0,53 / 0,64 · **u10 0,60–0,63** (~1.200 khung, chưa đạt 0,65) · welded / deposit / long scratch ≥ 0,7 từ ~5 lỗi · crushed ~0,35 · **bent 0** | Vừa; 2 seed, phân tán lớn ở u nhỏ | LVL-EXP-013 |

**A-III. LineVue, nhãn chuẩn Andy v1.5 — SAI CHUẨN (LVL)** — chỉ để biết công thức và hành vi; **không dùng làm bằng chứng chất lượng**

| # | Model · khởi tạo | Lớp | Dữ liệu train | Cấu hình | Thời gian · VRAM | Kết quả | Giới hạn | Nguồn |
|---|---|---|---|---|---|---|---|---|
| A21 | RF-DETR Small · COCO | 1 `defect` | **41 ảnh dương / 130 box + 11 ảnh âm** (L100) · L50 = 26 ảnh / 70 box · valid 11 ảnh / 39 box (chia theo nhóm) | 15 epoch · batch 2 × 8 · lr 1e-4 · **512 px cả ảnh 1920 × 1080** (vết 13 px còn ~3,5 px) · seed 0 | ~5 phút / mức · 4,6 GB | val mAP50 0,04–0,06 · GT3 F1 0,023 / 0,029 · gold_dev 0,111 / 0,018 · ΔF1 L100 − L50 = +0,006 [−0,030; +0,052] | Quá ít nhãn; box cạnh ngắn ~22 px → IoU 0,3 gần như không đạt; nhãn v1.5 | LVL-EXP-051 |
| A22 | RF-DETR Small · COCO — **2 × 2**: {1 lớp, 7 lớp v1.5} × {cả ảnh 512, **ô dải cáp 512 px ở độ phân giải gốc, chồng 10 %**} | 1 / 7 | **85 ảnh / 12 video / 566 vết** (crushed 224 · long scratch 126 · **mold 123** · deposit 50 · welded 21 · discoloration 13 · other 9); 3 ảnh `_09` lẫn vào | 15 epoch · batch 2 × 8 · lr 1e-4 · seed 0 · lặp mẫu lớp < 30 box · dự đoán ô → NMS 0,5 → top 10 / ảnh | — | **VALID (15 ảnh / 172 vết, 3 video):** R0-full R 0,52 / P 0,60 · R1-tile 0,52 / 0,59 (luật chạm) · **IoU ≥ 0,3: R 0,12–0,32** (ô dải ~1,8 × cả ảnh; box cả ảnh to × 4,6–6,3) · **GT3 một lần:** R 0,45–0,52 / P 0,48–0,55 · bỏ mold: R 0,62 | Nhãn v1.5 có mold; luật chạm lỏng; train chung video với GT3 | LVL-EXP-056 |

**A-IV. AutoLine**

| # | Model | Dữ liệu | Cấu hình | Thời gian · VRAM | Kết quả | Ghi chú | Nguồn |
|---|---|---|---|---|---|---|---|
| A23 | RF-DETR Small | ô 512 từ ảnh Hydro gốc, **chưa chuẩn hoá cỡ** (bản V0 rơi 394 / 3.560 box; v2 9.552 ô, rơi 1) | 1 epoch | **1.108 s / epoch · 4.578 MB** | chỉ đo tốc độ | **Kế hoạch bị Andy bác** (trái QĐ 14) — không phải số chất lượng | ALN-EXP-018 B2 |

**Chưa có lượt train nào** trên nhãn LineVue theo chuẩn Hydro.

### Phụ lục B — Chi tiết lượt zero-shot chính (không train)
| # | Model | Dữ liệu · thước | Cấu hình | Kết quả | Chi phí | Mức tin | Nguồn |
|---|---|---|---|---|---|---|---|
| B1 | GPT-6 Astra (API) | Hydro val 579 khung / 441 box · IoU 0,3 / 0,5 | tìm box, không lớp | **F1 72,1** · AP 64,9 · AUROC ảnh 0,922 · IoU 0,5: 57,3 · 400 khung "dễ": 80,2 | — | Mạnh | CAL-EXP-051 |
| B2 | GPT-6.1 Sol vs Astra | Hydro 234 khung | như B1 | 6.1 Sol **77,7** vs Astra 81,7 · GPT-5.6 Sol 71,2 vs 82,2 | — | Vừa | CAL-EXP-055 |
| B3 | GPT-4o · Qwen2.5-VL-3B · InternVL3-2B (4-bit) | Hydro 579 | — | 7,0 · 22,4 (báo nhầm 52 % khung sạch) · 3,1 | — | Vừa | CAL-EXP-053 / 054 |
| B4 | GPT polygon mask | Hydro 80 khung / 101 mask | — | mask IoU Astra 0,366 (dài 0,170) · 6.1 Sol 0,346 · pipeline A11 0,472 | — | Vừa | CAL-EXP-052 |
| B5 | Qwen3-VL 2B / 4B | Hydro gold 289 khung | theo lớp / không lớp / điểm | không lớp tốt nhất 2B điểm P 0,66 · R 0,38 · **F1 0,49**; theo lớp 0,30–0,33; 2,0–2,6 s / ảnh | 0 | Mạnh | LVL-EXP-001 / 002 / 004 / 014 · ALN-EXP-003 |
| B6 | GPT-6.1 Sol | Hydro H20 (20 khung / 20 lỗi) | hỏi mở | box P 0,92 · R 0,55 · F1 0,69 · box → SAM 3 mIoU 0,425 (trần 0,483) | — | Yếu (mẫu nhỏ) | LVL-EXP-037 |
| B7 | SAM 3 từ box chuyên gia | Hydro 644 mask | — | welded 0,70 · broken 0,61 · deposit 0,60 · crushed 0,48 · long scratch 0,36–0,40 · bent 0,36 · spaced 0,28 · box 0,420 > điểm 0,271 | 0 | Mạnh (trần) | LVL-EXP-003 / 006 / 025 |
| B8 | DINOv2 + kNN gọi tên | Hydro 2.452 vùng / 164 lỗi, 5-fold | — | top-1 **0,70** / top-3 0,90 | 0 | Vừa (khác tập với B9) | LVL-EXP-034 |
| B9 | GPT-6.1 Sol gọi tên (M1) | Hydro 236 đơn vị / 193 nhóm, 3 lượt, 1.416 lượt gọi | card định nghĩa lớp | **M1 0,579** (chưa xem 0,577 · đã xem 0,598) · M2 thuộc tính 0,252 FAIL · nhất quán 3 lượt 87 % · bent 2 / 15 | **8,07 USD** | Mạnh (đăng ký trước) | ALN-EXP-017 |
| B10 | PatchCore / A8 anomaly-first | Hydro 98 / 579 | bộ nhớ ảnh tốt | AP 0,229 · báo sai ảnh lành 0,007 / ảnh · A8 F1 33,2 (~38 s / ảnh) | 0 | Vừa | CAL-EXP-003 / 004, RES-016 |
| B11 | Grounding DINO + SAM 2 · SAM 3 prompt chữ | Hydro 26 / 579 | — | F1 2,6 · 6,1 | 0 | Vừa (loại) | CAL-RES-016 |
| B12 | GPT-6.1 Sol cắt dải ×2 | LineVue GT1 50 ảnh / 188 vết (**nhãn v1.5**, thước dựng một phần từ GPT) | — | F1 0,44 (P 0,77 · R 0,31) · nguyên khung 0,26 · RF-DETR Hydro chạy thẳng: 125 / 137 box ngoài cáp | ~5 USD | **Yếu — sai chuẩn** | LVL-EXP-038 |
| B13 | GPT + bản đồ bất thường + Qwen xếp hạng | LineVue GT3 24 ảnh / 262 box (**v1.5, mold 82**) | ghép tâm 1–1 | GPT R 0,16 · P 0,80 · nguồn tốt nhất R 0,23 · đúng chỗ + đúng tên 8 % | — | **Yếu — sai chuẩn** | LVL-EXP-053 / 054 |
| B14 | DINOv2 / PatchCore / AnomalyCLIP cấp ảnh | LineVue 296 ảnh (nhãn thư mục khách) | bộ nhớ 526 ảnh "good" | AUROC 0,845 / 0,778 / 0,757 | 0 | **Yếu** | LVL-EXP-030–032 |
| B15 | Qwen 4B + SAM 3 cả chuỗi + CVAT | LineVue 50 + 20 ảnh | — | F1 0,010–0,013 · 20 ảnh sửa nháp ~45 phút ("chậm hơn vẽ tay") | 0 | Vừa | LVL-EXP-040 |
| B16 | GPT-6.1 Sol gọi tên trên box Andy | LineVue pilot 25 ảnh / 82 box (**luật Hydro**, không chuyên) | ép 7 lớp / cho `not_defect` | trùng 44 / 82 · 42 / 82 · **crushed 0 / 33** | 2,19 USD | Vừa (kiểm vận hành) | ALN T11 / RPT-010 |

## 2. Đã gửi cho ai · trả lời ở đâu
| Gửi cho | Ngày | Báo cáo tổng hợp trả lời (ALN-CONS-…, mẫu CONS_TONG_HOP_TEMPLATE.md) |
|---|---|---|
| Copilot (2 lượt: bảng kết quả, rồi phiếu §1) | 2026-11-02 | nguyên văn `ALN-CONS-039/copilot_20261102.md` · phân tích `claude_phan_tich_copilot_20261102.md` · tổng hợp: **ALN-CONS-040** v0.1 (Grok chưa gửi) |
| GPT (phiếu §1) | 2026-11-02 | nguyên văn `ALN-CONS-039/gpt_20261102.md` · phân tích từng ý G01–G23 + 13 quyết định `claude_phan_tich_gpt_20261102.md` |
| Claude (tự trả lời, không độc lập) | 2026-11-02 | `ALN-CONS-039/claude_20261102_tu_van.md` |

## 3. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.1 | 2026-11-02 | Soạn phiếu (ALN-138, Andy #709 / #710): bảng dữ liệu ghi rõ chuẩn nhãn · bằng chứng tách đứng vững / yếu / thất bại · 3 lưu đồ ngang nhau · 4 đề xuất P1–P4 · 10 câu hỏi |
| v0.2 | 2026-11-02 | Andy #711: đính kèm đề xuất Claude (A–G) · bộ lớp 3 tầng (CONS-034) · 6 điểm cần tư vấn · 11 câu hỏi |
| v0.3 | 2026-11-02 | Andy #712 / #713 — **rà khớp toàn bộ pipeline + đề bài đã chốt**: thêm §1.2 b pipeline 12 bước (ô James, cổng, trạng thái) + §1.2 c các dòng F đã duyệt + bảng QĐ hiệu lực; mỗi dòng đề xuất ghi KHỚP / LỆCH — cần QĐ. **Sửa 4 chỗ v0.2 lệch quyết định:** (1) bỏ đề xuất vẽ tập đánh giá LineVue mới (trái QĐ 57 / 62) → dùng phần giữ lại của nhãn đã duyệt, cần QĐ · (2) ngưỡng "40–50 vết" → theo F32 (≥ ~30 + ≥ 2 video) · (3) đo giờ vẽ tay khi nhận khách → chỉ là ngoại lệ thí nghiệm LineVue (QĐ 58, F25) · (4) thêm F31 chọn ảnh chủ động, F04 model chung + thích nghi, F21 / F22 / F27, F30. **Thêm Phụ lục A** (23 lượt train: model, khởi tạo, lớp, dữ liệu, epoch / batch / lr / độ phân giải / seed, thời gian, VRAM, kết quả, giới hạn, nguồn) + **Phụ lục B** (16 lượt zero-shot) |
