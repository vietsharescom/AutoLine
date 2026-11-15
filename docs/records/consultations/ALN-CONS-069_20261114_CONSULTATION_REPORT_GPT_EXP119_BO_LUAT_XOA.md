# ALN-CONS-069 — Tổng hợp tư vấn GPT + Copilot + Grok về EXP-119 (bỏ luật xoá nháp) + Claude phản biện
ID: ALN-CONS-069 | Version: v1.4 | Status: DONE (chờ Andy chọn B — ALN-314 · "làm" V4 Bước 0) | Date: 2026-11-14
Loại: TỔNG HỢP TƯ VẤN
Ngày: 2026-11-14 | Phiên 48 | Andy Tin #1580 "phân tích tư vấn và báo cáo tôi phương án tối ưu nhất có chứng cứ" · Tin #1581 "viết vào báo cáo tổng hợp AI"
Nguyên văn GPT: `docs/records/Andy_Note/GPT.md` (241 dòng, sha256 `62bf7c07e9e8026b…`) — bản lưu: [ALN-CONS-069/gpt_exp119_20261114.md](ALN-CONS-069/gpt_exp119_20261114.md) · kết luận GPT: **B = chế độ ưu tiên recall, chưa phải cấu hình sản xuất; làm EXP-120 xếp hạng + lineage**.
Nguyên văn Copilot (Andy Tin #1582): `docs/records/Andy_Note/COPILOT.md` (308 dòng, sha256 `b9d028f79a1a3a28…`) — bản lưu: [ALN-CONS-069/copilot_exp119_20261114.md](ALN-CONS-069/copilot_exp119_20261114.md) · kết luận Copilot: **giữ B3, thay top-7 bằng candidate pool + Ranking + Specification + Verifier (KEEP / REVIEW / REJECT); không tắt gộp dài vĩnh viễn — thiết kế lại**.
Nguyên văn GPT lần 2 — thiết kế EXP-120 (Andy Tin #1586): `GPT.md` (187 dòng, sha256 `90bbfdee10812fc6…`) — bản lưu: [ALN-CONS-069/gpt_exp120_20261114.md](ALN-CONS-069/gpt_exp120_20261114.md) · kết luận: **nên chạy EXP-120 phạm vi hẹp (B-RF vs B-A), nhưng audit EXP-106 trước: A học trên box RF hay box người vẽ?**
Nguyên văn Grok — thẩm định EXP-120 v0.1 (Andy Tin #1588): `GROK.md` (sha256 `df18ec012cbe994d…`) — bản lưu: [ALN-CONS-069/grok_exp120_20261114.md](ALN-CONS-069/grok_exp120_20261114.md) · kết luận: **duyệt có điều kiện nhẹ — sửa 4 điểm P0 rồi code**.
Nguyên văn GPT lần 3 — duyệt EXP-120 v0.1 (Andy Tin #1589): `GPT.md` (sha256 `ce29ac4082f92da8…`) — bản lưu: [ALN-CONS-069/gpt_duyet_exp120_20261114.md](ALN-CONS-069/gpt_duyet_exp120_20261114.md) · kết luận: **duyệt hướng, chưa cho code** tới khi khoá nhãn A₁ 1–1 toàn ảnh, đối chiếu EXP-106, định nghĩa 7 đặc trưng, công thức thao tác.
Đối tượng: [ALN-EXP-119](../../../experiments/ALN-EXP-119_20261114_BO_LUAT_XOA_NHAP/README.md) v1.0 (QĐ 310).

Ký hiệu: **V0** kiểm trên tệp / chạy lại · **V1** suy từ số đo · **V3** ý kiến, chưa đo.

## 1. GPT đề xuất gì (tóm tắt)
B (bỏ gate + tắt gộp dài, top-7 hiện trước, giữ box còn lại) = chế độ nháp **ưu tiên recall**, chưa phải cấu hình sản xuất · không mở C (~100 box / ảnh) · làm EXP-120: kiểm metric → lineage box → thứ hạng vết đúng → so xếp hạng R0–R3 → tầng hiển thị 3 tầng → đo giờ người thật · không dùng Q4 làm bằng chứng độc lập, giữ E3.

## 2. Kiểm từng điểm bằng chứng cứ
| # | GPT nói | Kiểm | Kết luận |
|---|---|---|---|
| 1 | Thao tác ≠ xoá + vẽ thêm → nghi công thức | V0: thao tác = **kéo + xoá + vẽ thêm**; kéo H1 0,30 / B 0,46 (pilot) — bảng EXP-119 §3 thiếu cột kéo | **Đúng khi hỏi; không lỗi** — đã bổ sung EXP-119 §6.1 |
| 2 | Bỏ gate: không để ảnh có lỗi thành trắng | V0 EXP-119: 7 / 14 → 0 ảnh trắng; vết mất do gate là vết to (dài p50 5,4 sợi, EXP-102) | **Đồng ý** |
| 3 | Tắt gộp dài | V0 EXP-119 D: R +0,07 / +0,05; EXP-109: gộp = bỏ trùng dọc trục, không nối vết | **Đồng ý** |
| 4 | Top-7 chỉ là tầng hiển thị; đo vết đúng đứng hạng mấy | V0 mới chạy (EXP-119 §6.2): R@7 0,53 · @15 0,74 · @30 0,83 · mọi box 0,95 (pilot); Q4 0,52 · 0,68 · 0,85 · 0,97 | **Đúng — nghẽn là xếp hạng** |
| 5 | Làm bảng lineage box | **Đã có phần lớn**: EXP-102 `vet_mat.csv` ghi mỗi vết còn phủ sau gate · NMS · top-7 · U2 · dải cáp · gộp dài + bước mất đầu tiên + lý do | Chỉ cần nối vào cấu hình B, **không cần thí nghiệm mới** |
| 6 | So xếp hạng R0–R3 | **Đã thử 2 lần, KHÔNG ĐẠT**: EXP-106 (đặc trưng + DINOv2-kNN: 15 / 15 lượt chọn lại Hạng 1) · EXP-108 (X1–X3 học: AUC trúng / rác > RF nhưng R@7 giảm 0,05) — GPT chưa biết | Xếp hạng lại **cùng tín hiệu cũ sẽ không đạt**; cần tín hiệu mới (V3) |
| 7 | Q4 không độc lập | V0: V3 README §4 — Q4, E3 chung video với pilot; độc lập chỉ `_09` sạch / `_14` | **Đồng ý** |
| 8 | 22 % box xoá có thể là vết thật (EXP-045) | V2 (số EXP-045), chưa đo trên B | Đồng ý; nhưng phân loại box xoá cần người → làm trong V4 pilot, không giao Andy CVAT riêng |
| 9 | Đo giờ người thật trước khi tuyên bố tiết kiệm | QĐ 119: giờ người Kinectrics đo | **Đồng ý** |

## 3. Điểm GPT bỏ sót (Claude bổ sung)
1. **Công xoá phụ thuộc giao diện (V3, chưa đo).** Số "xoá / ảnh" giả định xoá từng box. Nếu trang vẽ có nút **"xác nhận box đúng → xoá mọi box chưa xác nhận" 1 lần**, công thật ≈ số box giữ + vẽ thêm + 1. Khi đó hiện nhiều box hơn (k 15) gần như không tốn thêm xoá mà vẽ thêm giảm (pilot 1,11 → 0,48). Phải đo thời gian thật: người vẫn phải **nhìn** từng box.
2. **Trang vẽ V4 Bước 0 (EXP-113 §3.1) đang chuẩn bị làm** — đúng chỗ để đo giờ người cho H1 / B / B + "xem thêm", không cần EXP-120 riêng cho phần giao diện.

## 4. Phương án tối ưu (đề xuất, có chứng cứ)
| Bước | Làm gì | Chứng cứ | Cần |
|---|---|---|---|
| 1 | **`stage1_nhap.yaml` → B**: gate bỏ · gộp dài tắt · top-7 hiện trước · **lưu mọi box còn lại kèm điểm / hạng** (không xoá, ẩn sau "xem thêm") | EXP-119: R 0,42 → 0,53 / 0,38 → 0,52, 0 ảnh trắng | Andy chọn B (ALN-314) |
| 2 | Ghi rõ B = **chế độ ưu tiên recall**, chưa tuyên bố giảm công | thao tác 3,4 → 6,0 (proxy) | — |
| 3 | Trang vẽ V4 Bước 0 có **3 tầng**: top-7 · "xem thêm" tới 15 · kho đầy đủ (chỉ điều tra) + nút **xoá box chưa xác nhận** | recall@15 0,74 / 0,68; @30 0,83 / 0,85 | Andy "làm" V4 Bước 0 |
| 4 | V4 pilot đo **giờ người thật** H1 ↔ B ↔ B + xem thêm, xen ngẫu nhiên theo ảnh, video chưa dùng; phân loại box xoá (rác / vết thật thiếu GT / không chắc) | GPT §4.5 · CONS-039 Q4 (thiên vị neo) | README V4 (EXP-113 đã APPROVED, cần bổ sung) |
| 5 | Xếp hạng mới **chỉ khi có tín hiệu mới** (vd đặc tính REF-018 lên THRESHOLD_VALIDATED, cổng lớp tin cao) — không lặp EXP-106 / 108 | EXP-106 / 108 KHÔNG ĐẠT | README mới, sau V4 |

**Không làm:** mở C cho người (~100 box / ảnh) · dùng Q4 / E3 để chọn cấu hình · train RF mới lúc này.

## 6. Copilot (Andy Tin #1582) — kiểm từng điểm
| # | Copilot nói | Kiểm (chứng cứ) | Kết luận |
|---|---|---|---|
| C1 | Không đưa ~100 box / ảnh cho người; nghẽn là xếp hạng | EXP-119 §6.2: R@7 0,53 → @15 0,74 → mọi box 0,95, xoá 4,5 → 10,9 → 90 / ảnh | **Đồng ý** (cùng GPT) |
| C2 | P0 = Ranking layer: RF · pixel · RF + pixel · + DINOv2 · + đặc tính; logistic / gradient boosting; đo P@K, R@K | **Đã làm gần đúng y hệt**: EXP-108 (X1 pixel · X2 logistic · X3 HistGradientBoosting) — AUC trúng / rác 0,68–0,71 > RF 0,63 nhưng **trong 7 box đầu ngang RF** (0,45–0,49) · EXP-106 (RF + nhóm A + BANG_CHINH + DINOv2-kNN): precision@7 pilot 0,373 → 0,417, Q4 0,226 → 0,30–0,31 (KTC theo video chạm 0); **DINOv2 và số đo BANG_CHINH không thêm gì** (−0,012 / −0,032) | Làm lại cùng tín hiệu **sẽ không đạt**. Copilot chưa biết EXP-106 / 108 |
| C3 | Không tắt gộp dài vĩnh viễn — gộp theo hướng sợi, kiểm coherence, chỉ nối cùng đường, giữ fragment | **EXP-109 đã thử 6 biến thể** (V2 giới hạn dài · V3 giới hạn số box con · **V4 chỉ nối box mảnh cùng đường** = ý Copilot · V5 một lượt · V6): **KHÔNG ĐẠT** — mọi biến thể chỉ đổi R ↔ công; gộp cũ thực chất = bỏ trùng dọc trục. EXP-119 D: tắt gộp R +0,07 / +0,05 | **Không đồng ý** — tắt gộp (khớp GPT); nối fragment = bài toán riêng, giữ box gốc + quan hệ, người xác nhận |
| C4 | Verifier KEEP / REVIEW / **REJECT** | REJECT = máy loại box → Phần D (QĐ 297) cần OPERATIONAL_VALIDATED; hiện 0 / 70 đặc tính đủ quyền; Andy Tin #1571 "bỏ hết restriction" | Chỉ dùng **KEEP / REVIEW (xếp hạng + cờ)**; không REJECT tới khi có bằng chứng bớt xoá mà R không giảm |
| C5 | Vùng dày đặc: review ROI, không gom nhiều lớp vào 1 box vùng | Đã có: QĐ 302 / 308 (DENSE_REGION điền sẵn L1) · annotation_spec "tách lớp khi phân biệt được, `mixed`" | **Đã làm** |
| C6 | KPI theo từng tầng (R thô · sau NMS · sau xếp hạng · sau gộp · cuối) + giây chủ động / ảnh | EXP-102 `vet_mat.csv` đã có R theo từng bước; giây / ảnh = Kinectrics đo (QĐ 119) | Đồng ý; đo giây ở V4 |
| C7 | Mục tiêu Q4: R ≥ 0,50 · P ≥ 0,35 · xoá ≤ 0,9 / ảnh · thao tác ≤ 2,2 | V1: Q4 1,83 vết / ảnh; R 0,50 → ~0,92 vết đúng / ảnh; xoá ≤ 0,9 ⇒ P@hiện ≈ 0,5. Hiện B: P 0,15, xoá 5,0; xếp hạng tốt nhất EXP-106: precision@7 Q4 0,31 | **Chưa thực tế** với tín hiệu hiện có (cần P gấp ~1,6 lần mức xếp hạng tốt nhất đã đo) |
| C8 | Giữ RF-DETR B3, chưa train lại | — | **Đồng ý** (cùng GPT) |

**Điểm mới có giá trị từ đối chiếu:** EXP-106 chẩn đoán phụ cho thấy xếp hạng A **bị gộp dài làm hỏng** (box chọn dài, nằm liền trục → bị gộp; R 0,42 → 0,28–0,30) — khi tắt gộp, A pilot R 0,47 ≈ RF 0,49, Q4 A+B+C 0,47 > RF 0,43. **Chưa ai đo xếp hạng A trên cấu hình B** (bỏ gate + tắt gộp). Đây là phép đo rẻ duy nhất còn có lý do kỳ vọng (V1), dùng dự đoán + đặc trưng đã lưu.

## 7. Phương án tối ưu sau khi đối chiếu GPT + Copilot
| # | Việc | GPT | Copilot | Chứng cứ | Claude chọn |
|---|---|---|---|---|---|
| 1 | Bỏ gate cả ảnh | bỏ | bỏ | EXP-119 A: 0 ảnh trắng | **bỏ** |
| 2 | Gộp vết dài | tắt | thiết kế lại | EXP-109: 6 biến thể KHÔNG ĐẠT · EXP-119 D +0,07 R | **tắt** |
| 3 | Top-7 | tầng hiển thị, giữ box còn lại | thay bằng xếp hạng | EXP-119 §6.2 | **tầng hiển thị** · lưu mọi box + hạng (không xoá) |
| 4 | Xếp hạng | EXP-120 R0–R3 | P0 ranking layer | EXP-106 / 108 KHÔNG ĐẠT (gộp bật, gate 0,3) | **chỉ đo lại A (EXP-106) trên cấu hình B** — 1 phép đo, dự đoán đã lưu, 0 USD; không xây ranker mới |
| 5 | Verifier REJECT | — | có | Phần D 0 / 70 | **không** (chỉ cờ) |
| 6 | Đo giờ người thật | có | có | QĐ 119 | **V4 pilot**, xen ngẫu nhiên H1 ↔ B ↔ B + xem thêm |
| 7 | Train lại RF | không | không | — | **không** |

**Thứ tự:** (1) Andy chọn B → sửa `stage1_nhap.yaml` (ALN-314) · (2) README EXP-120 nhỏ: xếp hạng A trên B, k 7 / 15, P@7 · R · xoá — Andy duyệt (QĐ 109) → chạy · (3) V4 Bước 0 trang vẽ 3 tầng + nút xoá box chưa xác nhận · (4) V4 pilot đo giây / ảnh.

## 8. GPT lần 2 — thiết kế EXP-120 (Andy Tin #1586)
GPT ủng hộ EXP-120 hẹp: chỉ đổi điểm xếp 7 box đầu (RF → A), giữ nguyên B. Điều kiện chính GPT nêu: **audit EXP-106** — GPT không đọc được hồ sơ nên chưa biết A học trên box nào.

**Audit EXP-106 (Claude kiểm code + README, V0):**
| Câu GPT hỏi | Trả lời | Nguồn |
|---|---|---|
| A học trên box người vẽ hay box RF? | **Box RF** sau NMS IoU 0,5, mọi ảnh, không gate | EXP-106 README §3.1 |
| Nhãn? | y = 1 khi **IoU ≥ 0,3 với một vết** (đúng thước) · box chỉ nằm trong vùng `bat_dinh` → **bỏ khỏi học** (≈ UNCERTAIN) · còn lại y = 0 | §3.1 |
| Ghép 1–1? | **Không** — nhiều box RF cùng phủ 1 vết đều là dương | §3.1 → **lỗ GPT chỉ đúng** |
| GT thiếu làm nhãn âm nhiễu? | Có ghi nhận (≈ 22 % box xoá là vết thật, EXP-045), **chưa sửa** | §1 Giới hạn |
| Tách video? | Học **bỏ-1-video** trên pilot (15 video), kNN bỏ video đang chấm; Q4 chỉ chẩn đoán 1 lần, mô hình học cả pilot | §3.2–3.5 |
| Chuẩn hoá dùng thống kê test? | **Không** — `make_pipeline(StandardScaler(), LogisticRegression)` fit chỉ trên phần học | `xh106.py:251–253` |
| Đánh giá bằng AUC? | Không — chỉ số chính **precision@7** + R + thao tác (bài học EXP-108) | §3.4 |

**Kết luận audit:** 4 / 6 điều kiện GPT đã đạt sẵn. Còn 2 lỗ thật: **(1) nhãn chưa ghép 1–1** · **(2) nhãn âm có vết thật thiếu GT**.

**Ý GPT đưa vào README EXP-120:**
| # | Ý GPT | Đưa vào? |
|---|---|---|
| 1 | Chỉ 2 cấu hình B-RF vs B-A, cùng kho proposal / seed / GT / NMS | **Có** |
| 2 | Nhãn POSITIVE / NEGATIVE / UNCERTAIN, ghép 1–1 | **Có** — thêm biến thể nhãn 1–1 (A₁) cạnh nhãn cũ (A) |
| 3 | Chỉ số: precision@7 · recall@7 · hạng vết đúng · số box sai đứng trên · xoá / ảnh · vẽ thêm · recall@15 / @30 | **Có** |
| 4 | Báo theo video / loại cáp, nhóm "vết đúng điểm RF thấp", "rác điểm RF cao" | **Có** |
| 5 | Tiêu chí ghi trước: xoá −25 % so B-RF · recall@7 giảm ≤ 0,02 · vẽ thêm không tăng | **Có** (để Andy duyệt) |
| 6 | A chỉ đổi thứ tự, không xoá box | **Có** (QĐ 311 đã lưu `box_diem_thap`) |
| 7 | Đo thời gian thật | Không ở EXP-120 → **V4 pilot** |
| 8 | Sửa nhãn âm bằng người xác nhận | Không ở EXP-120 (cần người) → V4 phân loại box xoá |

## 9. Grok — thẩm định EXP-120 v0.1 (Andy Tin #1588)
| # | Grok | Mức | Xử lý |
|---|---|---|---|
| G1 | Nhãn âm nhiễm vết thật chưa vẽ (~22 %) → biến thể **A-clean** | P0 | **Làm được ngay:** dữ liệu audit EXP-045 (`vet_chua_ve`) + `g046.thuoc_audit` (QĐ 192 "thước + audit") đã có → EXP-120 v0.2 §3.7 |
| G2 | Log hệ số logistic (điểm RF vs hình học / pixel) | P0 | v0.2 §3.8 + kiểm "A có phải chỉ là RF đổi thang" |
| G3 | Ghi rõ hạng vết = box đúng tốt nhất | P0 | v0.2 §3.9 |
| G4 | B-RF khớp tuyệt đối EXP-119, lệch → dừng | P0 | đã có ở v0.1, nhắc lại §3.9 |
| G5 | **Phân bố hạng box đúng** (histogram) | P1 | **Đã đo ngay** (EXP-119 §7) |
| G6 | Tách theo mật độ vết 1–2 / 3–5 / ≥ 6 | P1 | v0.2 §4 (đường cơ sở đã đo: pilot không khác, Q4 ảnh 1–2 vết kém hơn) |
| G7 | Vết có box đúng ngoài top-7 nhưng điểm A cao | P1 | v0.2 §4 |
| G8 | Q4 chỉ mô tả | P1 | v0.2 §4 |

**Vì sao Grok cần phân bố hạng:** R@7 và precision@7 chỉ là **một điểm cắt** — không cho biết vết bị cắt nằm **sát ngưỡng** (hạng 8–15, xếp hạng lại có thể kéo lên) hay **rất sâu** (hạng > 50 / không có box — xếp hạng không cứu được, phải train lại detector). Histogram cho **trần** của EXP-120 trước khi chạy, và sau khi chạy cho thấy A **dịch cả phân bố** sang trái hay chỉ đổi vài vết quanh ngưỡng.

**Số đo ngay (EXP-119 §7, B xếp theo RF):**
| Nhóm | n | 1–7 (hiện ngay) | 8–15 | 16–30 | 31–50 | > 50 | không có box | hạng p50 · p75 |
|---|---|---|---|---|---|---|---|---|
| pilot · tất cả | 152 | 53% | 22% | 8% | 7% | 5% | 5% | 7 · 14 |
| pilot · 1–2 vết / ảnh | 22 | 50% | 32% | 9% | 0% | 4% | 4% | 5 · 13 |
| pilot · 3–5 | 58 | 53% | 21% | 7% | 7% | 7% | 5% | 7 · 14 |
| pilot · ≥ 6 | 72 | 53% | 21% | 8% | 10% | 4% | 4% | 7 · 14 |
| q4 · tất cả | 165 | 52% | 18% | 16% | 5% | 6% | 3% | 7 · 16 |
| q4 · 1–2 vết / ảnh | 54 | 41% | 20% | 18% | 4% | 13% | 4% | 12 · 26 |
| q4 · 3–5 | 72 | 53% | 15% | 18% | 7% | 3% | 4% | 6 · 16 |
| q4 · ≥ 6 | 39 | 67% | 20% | 8% | 3% | 3% | 0% | 5 · 8 |

→ 18–22 % vết ở hạng 8–15: đây là phần EXP-120 nhắm tới; trần R@7 ≈ 0,70–0,75. 3–5 % không có box: chỉ detector mới cứu.

## 10. GPT lần 3 — duyệt EXP-120 v0.1 (Andy Tin #1589)
GPT đọc **v0.1** (chưa thấy v0.2 Grok). Kết luận: duyệt hướng (B-RF / B-A / B-A₁, top-7 chính, không xoá box), **chưa cho code**.

**"Vấn đề cần đối chiếu với EXP-106 gốc" — gốc rễ và ảnh hưởng:**
- GPT đọc kế hoạch **ALN-RPT-046** thấy ghi *"EXP-106 … đo trên box vẽ tay"* (3 chỗ), trong khi EXP-120 nói điểm A học trên box RF → nghi **hai phân phối khác nhau**: nếu A học trên box người vẽ (gọn, ôm vết) mà đem xếp box RF thô (lệch, rác, mảnh) thì hệ số không dùng được → EXP-120 phải là bài toán chuyển miền.
- **Kiểm V0:** EXP-106 học trên **box RF sau NMS** (`xh106.py:6 / 163 / 178`, README §3.1). Câu RPT-046 ý gốc là **thước chấm = box Andy vẽ chưa chuẩn** (CA-048), không phải box học — câu chữ mơ hồ → **CA-051** (làm rõ RPT-046, không đổi quyết định). Claude lúc đầu cũng đọc nhầm thành "RPT-046 ghi sai", tự sửa sau khi đối chiếu CA-048.
- **Ảnh hưởng nếu không làm rõ:** (1) GPT không duyệt → chặn EXP-120 · (2) giới hạn thật của RPT-046 vẫn đúng: **mọi số EXP-104…109 (và EXP-120) chấm theo thước box Andy chưa chuẩn** (CA-048) → kết luận chính thức chờ quy chuẩn vẽ V4 · (3) nếu thật sự là box vẽ tay thì so sánh A ↔ RF ở EXP-106 vô nghĩa. Sau kiểm: **(3) không xảy ra** — EXP-106 hợp lệ, EXP-120 là phép đo tiếp nối cùng phân phối.

**Các yêu cầu GPT → xử lý ở EXP-120 v0.3:**
| GPT | Xử lý |
|---|---|
| A₁ ghép 1–1 **toàn ảnh**, một box không nhận 2 vết | `score.match` Hungarian (nhiều cặp hợp lệ trước, IoU lớn sau) — §3.3 |
| Âm chỉ khi đã xác nhận; chưa chắc → UNCERTAIN | Không xác nhận được ~100 box / ảnh bằng người → âm = không IoU ≥ 0,3 + ngoài `bat_dinh` + (A-clean) ngoài audit EXP-045; báo độ nhạy 2 thước; đếm dương / âm / UNCERTAIN mỗi lượt |
| Định nghĩa 7 đặc trưng, nhất là P1 + pixel | §2b — vết pixel = thuật toán EXP-066, không dùng GT |
| RF OOF theo video | EXP-021 / 022: 0 video chung train ↔ kiểm — §2a |
| Công thức thao tác | kéo + xoá + vẽ thêm, mẫu số ảnh — §3 (đã giải thích EXP-119 §6.1) |
| Bảng theo box + test bất biến thứ tự | §3 |
| Q4 không quyết chọn A / A₁ | §4 |

**Không theo GPT:** "âm phải được người xác nhận" — không khả thi (~100 box / ảnh) và trái QĐ 192 (không giao CVAT cho Andy); thay bằng A-clean + độ nhạy.

## 5. Chỗ Claude có thể sai
- Lợi ích nút "xoá box chưa xác nhận" là **V3** — người vẫn phải xem từng box; có thể giờ thật không giảm.
- Recall@k đo trên pilot 23 ảnh / Q4 30 ảnh, chung video với RF train → lạc quan hơn video mới.

## Lịch sử
| Version | Ngày | Thay đổi |
|---|---|---|
| v1.4 | 2026-11-14 | §10 GPT lần 3 duyệt EXP-120 + đối chiếu EXP-106 (CA-051) (Tin #1589) |
| v1.3 | 2026-11-14 | §9 Grok thẩm định EXP-120 + phân bố hạng box đúng (Tin #1588) |
| v1.2 | 2026-11-14 | §8 GPT lần 2 thiết kế EXP-120 + audit EXP-106 (Tin #1586) |
| v1.1 | 2026-11-14 | §6 Copilot (Tin #1582) + §7 phương án sau đối chiếu GPT + Copilot · lưu nguyên văn Copilot |
| v1.0 | 2026-11-14 | Tạo (Tin #1580) · thành báo cáo tổng hợp tư vấn + lưu nguyên văn GPT (Tin #1581) |
