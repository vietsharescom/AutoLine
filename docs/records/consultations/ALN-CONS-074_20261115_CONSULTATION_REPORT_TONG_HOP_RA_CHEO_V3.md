# ALN-CONS-074 — Tổng hợp tư vấn: rà chéo V3 (kiểm kê LineVue theo video + chia tập) — GPT ×2 + Grok + Claude đánh giá + đề xuất cuối
ID: ALN-CONS-074 | Version: v1.0 | Status: APPROVED — Andy duyệt cả báo cáo (Tin #1716) = QĐ 327 | Date: 2026-11-15
Loại: TỔNG HỢP TƯ VẤN
Phiếu: [ALN-CONS-074 REQUEST v0.1](ALN-CONS-074_20261115_CONSULTATION_REQUEST_CROSS_CHECK_V3_CHIA_TAP.md) · Andy Tin #1711 *"cho tôi consultation request rà chéo V3"* · #1712 *"báo cáo Grok tư vấn gì"* · #1713 *"GPT.md phân tích chi tiết"* · #1714 *"đánh giá của Claude"* · #1715 *"báo cáo tổng hợp … có đề xuất cuối cùng của Claude trình báo cáo tôi duyệt"*
Nguồn tư vấn: `ALN-CONS-074/` — [gpt_20261115.md](ALN-CONS-074/gpt_20261115.md) (GPT lượt 1, phiên 50) · [gpt_b_20261115.md](ALN-CONS-074/gpt_b_20261115.md) (GPT lượt 2 = `Andy_Note/GPT.md` 291 dòng, sha256 `307fe93d7d3dee4b…`) · [grok_20261115.md](ALN-CONS-074/grok_20261115.md) (= `Andy_Note/GROK.md` 117 dòng, sha256 `d7979f5bc909a172…`). Copilot: chưa gửi.
Đối tượng: V3 = [V3_KIEM_KE/README.md](../reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/V3_KIEM_KE/README.md) v1.1 (QĐ 295) · manifest `V3_KIEM_KE/manifest_linevue_v3.csv`.
Ký hiệu: **V0** kiểm trên tệp · **V1** suy từ số đo · **V3** ý kiến.

## 0. Tóm tắt điều hành
Ba lượt tư vấn **cùng kết luận**: chia theo video là đúng, V3 **không huỷ**, nhưng **chưa đủ để vẽ Gold độc lập** — còn 2 lỗ Claude tự rà đã bỏ sót: (1) chưa kiểm hai video khác mã có quay **cùng đoạn cáp vật lý** · (2) chưa kiểm **ảnh dẫn xuất** (crop / mask / embedding / cache) của ảnh đánh giá. Cùng đồng ý: `_14` đã bị xem + xếp nhóm bóng → không còn là Gold mù sạch · E3 hạ thành bộ so sánh nội bộ · lớp hiếm thiếu mẫu → INCONCLUSIVE theo lớp · Gold sạch thật = **video mới**, gán vai trò trước khi mở ảnh (khớp QĐ 322).
Khác nhau 2 chỗ: **`_14`** (GPT: không dùng làm Gold; Grok: dùng được có ghi hạn chế) · **CALIBRATION** (GPT: không gán khi chưa chứng minh; Grok: lấy `inspection_20` + `old_video_2`).
**Đề xuất cuối Claude (§4):** nâng V3 → **V3.1** (T44, 0 USD, local) · `_14` = Gold v1 có hạn chế (chạy thử quy trình chấm, không tuyên bố good enough cuối) · CALIB độc lập để trống · `_09` = pilot đo công có ghi tiếp xúc · E3 = DEV_REGRESSION · xin khách video mới cho Gold v2 + tập đo công.

## 1. Nguồn tư vấn
| # | Nguồn | Ngày | Tệp lưu | Kết luận nguồn |
|---|---|---|---|---|
| 1 | GPT lượt 1 | 15/11 (phiên 50) | [gpt_20261115.md](ALN-CONS-074/gpt_20261115.md) | Chưa khoá V3; giữ làm kiểm kê nền; 10 kiểm M01–M10 + GOLD_PREPARATION_GATE; `_14` = COMPROMISED_GOLD / AUDIT |
| 2 | GPT lượt 2 | 15/11 (phiên 51) | [gpt_b_20261115.md](ALN-CONS-074/gpt_b_20261115.md) | Chưa duyệt khoá V3 cho Gold cuối; **duyệt có điều kiện V3.1** (video + đoạn cáp + lineage + lịch sử tiếp xúc); không ép đủ 4 tập |
| 3 | Grok | 15/11 (phiên 51) | [grok_20261115.md](ALN-CONS-074/grok_20261115.md) | Cơ bản đúng, chưa đủ an toàn; 3 kiểm máy trước khi vẽ Gold; `_14` vẫn dùng có hạn chế |

## 2. Phân tích từng báo cáo

### 2.1 Kiểm "lỗi số" GPT nêu (V0 — manifest `manifest_linevue_v3.csv`)
| GPT nêu | Thực tế | Kết luận |
|---|---|---|
| DEV 1.762 hay 1.782 | 15 video = 1.782 ảnh **gồm** 20 ảnh E3; trừ E3 = 1.762 | Không lỗi — phiếu ghi chưa rõ |
| `_09` bỏ ±30 khung còn 193? | Cửa sổ ±30 quanh frame 72 chỉ có 1 ảnh (khung kề gần nhất 12 và 108) | 194 − 1 = 193 ✔ |
| `_14` 225 + 2 > 226 | 2 ảnh vừa Discoloration vừa Shadow (chồng lấp) | Không lỗi |
| old_old_defect_folder | 39 ảnh, nguồn chưa rõ | Đồng ý = REFERENCE_ONLY |
→ Lỗi do **phiếu Claude viết thiếu** (không ghi tập con / chồng lấp), không do GPT. Bài học: phiếu sau ghi rõ tập con + nhóm chồng nhau.

### 2.2 GPT (2 lượt — gộp vì cùng kết luận; lượt 2 chặt hơn về tên vai trò)
| Câu | GPT | Claude đánh giá |
|---|---|---|
| Q1 rò | Chưa kiểm cùng đoạn cáp + ảnh dẫn xuất; mỗi cặp video MATCHED / POSSIBLE_MATCH / NO_MATCH_EVIDENCE / UNKNOWN; POSSIBLE chưa giải quyết → không tách hai tập | **Nhận, P0** — lỗ thật V3 bỏ sót |
| Q2 `_14` | Không làm Gold mù sạch; được dùng audit vùng bóng / regression / thử quy trình V4 có khai báo tiếp xúc; tên `COMPROMISED_AUDIT_BENCHMARK` | Lý đúng — nhận một phần (xem §4 mục 2) |
| Q3 phân vai | Không ép đủ 4 tập từ 17 video; 11 inspection = DEV · 4 old = DEV_REFERENCE · `_09` = COMPROMISED_EFFORT_PILOT · E3 = DEV_REGRESSION · CALIBRATION tách `_DEV` / `_HOLDOUT`, holdout để trống khi chưa chứng minh | **Nhận** |
| Q4 E3 | Giữ để tái lập kết quả cũ; không dùng làm test cuối; không chọn model trên E3 rồi báo cáo E3 | **Nhận** (khớp QĐ 295) |
| Q5 cùng đoạn | Hai tầng: lọc (metadata · dHash/pHash · DINOv2) → xác minh (căn chỉnh · khớp điểm cục bộ · hình học) → người xác nhận ca khó; không kết luận từ một điểm embedding; "không tìm thấy" ≠ "đã chứng minh độc lập" | **Nhận** — phương pháp chính |
| Q6 lớp hiếm | INCONCLUSIVE theo lớp; bảng diễn giải < 10 / 10–19 / 20–29 / 30–50 / > 50 (mức lập kế hoạch, không phải ngưỡng chứng nhận); lớp con không PASS nhờ lớp cha | **Nhận** → FID-000 v1.0 |
| Q7 ảnh dẫn xuất | Khoá theo **lineage** (asset_id · parent · video · physical_segment_group · split_role · sha256 · pixel_hash · transform); hậu duệ Gold mang lineage Gold; `gold_lock` khoá 7 nhóm; các assert trước train / tune / RAG | **Nhận có cắt gọn** — từ nay ghi lineage (FID-023); dữ liệu cũ quét pixel hash + tên tệp, không truy được = UNKNOWN |
| Q8 kiểm máy | M01–M10 + thứ tự chạy; M04 trước khi tuyên bố split độc lập; M05–M06 trước khi gọi Gold sạch; M08–M10 trước train / chấm cuối | **Nhận** — M01–M03 V3 đã làm phần lớn; mới thật: M04–M07, M08–M10 = code `gold_lock` |
| Batch mới | Manifest → gán `split_role` → khoá Gold / đo công **trước khi mở ảnh** | **Nhận** — đúng QĐ 322 |

### 2.3 Grok
| Câu | Grok | Claude đánh giá |
|---|---|---|
| Q1 | inspection_* cùng cáp A có thể quay lại cùng đoạn; old_video ít rủi ro (khác cáp) | Nhận (trùng GPT) |
| Q2 | `_14` dùng được, P1, ghi "đã xếp nhóm bóng", vẽ G2 hai lượt, xin video mới | Nhận phần thực dụng (§4 mục 2) |
| Q3 | Gold = `_14` · đo công = `_09` "sạch" · **CALIB = `inspection_20` + `old_video_2`** · DEV còn lại | **Không nhận CALIB** — chưa kiểm lịch sử, hai video nhiều khả năng đã dùng train RF / chọn luật · tự mâu thuẫn với mở đầu "chưa đủ an toàn" |
| Q4 | E3 = so sánh nội bộ | Nhận |
| Q5 | DINOv2 / CLIP trung bình mỗi video, cosine > 0,92–0,95 = nghi cùng đoạn | **Không nhận làm cách chính** — cáp xoắn giống nhau dễ báo nhầm; chỉ dùng làm tầng lọc trong cách GPT |
| Q6 | < 8–10 vết → INCONCLUSIVE; báo macro trên lớp đủ mẫu | Nhận (trùng GPT) |
| Q7 | Khoá sha256 ảnh gốc + quét định kỳ crop / resize + `gold_lock` | Nhận một phần — sha256 không bắt được crop / resize; dùng lineage GPT |
| Q8 | 3 kiểm: bề rộng sợi `_09` / `_14` · quét rò dẫn xuất · tương đồng giữa video | Nhận (trùng M07 / M05 / M04 GPT) |

## 3. So sánh

### 3.1 Chấm theo tiêu chí (Claude, V3)
| Tiêu chí | GPT | Grok |
|---|---|---|
| Bắt đúng rủi ro chính | ✔ đủ 3 | ✔ đủ 3 |
| Lập luận có căn cứ | ✔ tách "phiếu ghi / suy ra / chưa kiểm" | ⚠️ ít lý do |
| Nhất quán | ✔ | ✘ mở đầu "chưa an toàn", Q3 lại `_14` Gold "giữ nguyên", `_09` "sạch" |
| Cách kiểm cùng đoạn | ✔ hai tầng + hình học + người | ⚠️ một ngưỡng cosine |
| CALIBRATION | ✔ không gán khi chưa chứng minh | ✘ gán thiếu căn cứ |
| Khoá ảnh dẫn xuất | ✔ lineage | ⚠️ sha256 |
| Kiểm số liệu | ⚠️ 4 "lỗi" đều không phải lỗi (do phiếu) | — không kiểm |
| Làm được ngay | ⚠️ nặng | ✔ gọn |
**Kết luận so sánh:** GPT = khung chính; Grok = đối chiếu, không có ý riêng ngoài GPT (đính chính tin #1712: "đo bề rộng sợi" GPT cũng có — M07).

### 3.2 Đồng thuận (tin cao) · khác nhau
| Đồng thuận cả 3 lượt | Khác nhau | Claude chọn |
|---|---|---|
| Kiểm cùng đoạn cáp = P0 | `_14` | Dung hoà: lý GPT, cách dùng Grok — Gold v1 có hạn chế |
| `_14` không phải Gold mù sạch | CALIBRATION | GPT — để trống CALIB độc lập |
| E3 = so sánh nội bộ | Cách kiểm cùng đoạn | GPT — hai tầng |
| Lớp hiếm → INCONCLUSIVE theo lớp | Khoá dẫn xuất | GPT — lineage, cắt gọn |
| Gold sạch = video mới, gán vai trò trước khi mở ảnh | | |

### 3.3 Claude tự nhận
Claude tự rà V3 chỉ kiểm trùng tệp (sha256) và gần trùng (dHash), **không nghĩ tới cùng đoạn cáp vật lý và ảnh dẫn xuất** — rà chéo đáng công. Phiếu thiếu rõ (tập con E3, nhóm chồng `_14`) làm GPT báo nhầm lỗi số.

## 4. Phương án tốt nhất — ĐỀ XUẤT CUỐI CỦA CLAUDE (trình Andy duyệt)
Mỗi mục một lựa chọn. Andy duyệt → QĐ mới + cập nhật V3 README v1.2 · TASK v0.2 (T44) · pipeline cùng lượt.

| # | Đề xuất | Căn cứ | Đưa vào |
|---|---|---|---|
| 1 | **V3 giữ, nâng thành V3.1** — không chia lại 17 video; thêm cột `split_role` · `prior_exposure` · `physical_segment_group` vào manifest | Cả 3 lượt; GPT "đổi tên thư mục không làm ảnh đã xem thành chưa xem" | V3 README v1.2 |
| 2 | **`_14` = Gold v1 có hạn chế** (`COMPROMISED_AUDIT`, `prior_exposure = CATEGORY_ONLY` — Andy đã xếp nhóm bóng). Vẫn vẽ theo V4 + G2 hai lượt, không xem nháp hệ thống → dùng **chạy thử quy trình chấm 2 cổng**; **không** dùng làm bằng chứng good enough cuối | Lý GPT + thực dụng Grok: không có video mới thì quy trình chấm vẫn phải chạy thử được | T35 · T27 · ô 28a |
| 3 | **CALIBRATION:** chỉ có `CALIBRATION_DEV` (dữ liệu cũ, ghi lịch sử); **CALIB độc lập = để trống** tới khi có video mới | GPT; Grok gán thiếu căn cứ | FID-002 v0.7 (T07) |
| 4 | **`_09` = pilot đo công có ghi tiếp xúc** (1 ảnh đã dùng RPT-030 / EXP-065, đã loại); số đo công trên `_09` chỉ là pilot, không là số bàn giao | GPT lượt 2; Grok "sạch" không đúng | T37 |
| 5 | **E3 = DEV_REGRESSION_BENCHMARK** — giữ để so với kết quả cũ; không chọn model cuối trên E3; không vào RAG / prompt | Cả 3 lượt; QĐ 295 | T07 |
| 6 | **old_old_defect_folder = REFERENCE_ONLY** | GPT; QĐ 152 | V3 README v1.2 |
| 7 | **T44 — V3.1 kiểm máy (local, 0 USD):** M04 cùng đoạn cáp (hai tầng: dHash/pHash + DINOv2 lọc → khớp điểm cục bộ + hình học → Andy xác nhận ca khó; trạng thái MATCHED / POSSIBLE / NO_MATCH_EVIDENCE / UNKNOWN) · M05 quét ảnh dẫn xuất trong `runs/` + `Andy1011/` (pixel hash + tên tệp; không truy được = UNKNOWN) · M06 bảng lịch sử dùng theo video · M07 đo bề rộng sợi `_09` / `_14` (gán cáp A / B / C) · → **GOLD_PREPARATION_GATE** | GPT M01–M10 cắt gọn; Grok Q8 | T44 (README EXP nếu cần chạy model DINOv2 — chờ Andy duyệt README trước khi chạy, QĐ 109) |
| 8 | **Lineage từ nay:** mọi ảnh dẫn xuất mới ghi `asset_id · parent · video · split_role · transform`; `gold_lock` chặn hậu duệ Gold vào train / tune / prompt / RAG (M08–M10) | GPT Q7 | FID-023 · code `gold_lock` |
| 9 | **Lớp hiếm → INCONCLUSIVE theo lớp**, báo kèm số vết + số video; lớp con không PASS nhờ lớp cha; dùng bảng mức của GPT làm mức lập kế hoạch | Cả 3 lượt | FID-000 v1.0 (T36) |
| 10 | **Quy tắc lô mới:** manifest → gán vai trò → khoá Gold + tập đo công **trước khi mở ảnh**; **xin khách video mới** cho Gold v2 + tập đo công (Andy gửi — việc gửi ngoài) | Cả 3 lượt; QĐ 322 | FID-002 v0.7 · việc Andy |

**Không làm** (đề xuất GPT quá nặng cho một người): schema lineage đủ 11 trường cho dữ liệu cũ · audit đầy đủ mọi checkpoint / feature cache lịch sử — thay bằng quét UNKNOWN (mục 7).

## 5. Không nhận
| Đề xuất | Nguồn | Lý do |
|---|---|---|
| CALIB = `inspection_20` + `old_video_2` | Grok Q3 | Chưa chứng minh chưa từng train / chọn luật |
| `_09` = tập đo công "sạch" | Grok Q3 | 1 ảnh đã dùng RPT-030 / EXP-065; cùng lượt quay |
| Cosine embedding một ngưỡng 0,92–0,95 làm kết luận cùng đoạn | Grok Q5 | Cáp xoắn giống nhau → báo nhầm; chỉ dùng làm tầng lọc |
| Khoá chỉ theo sha256 ảnh gốc | Grok Q7 | Không bắt crop / resize / embedding |
| 4 "lỗi số" phiếu | GPT | V0 kiểm: không lỗi (§2.1) |
| Lineage đủ trường cho toàn bộ dữ liệu cũ | GPT Q7 | Quá nặng; dữ liệu cũ = UNKNOWN khi không truy được |

## 6. Việc tiếp theo
1. **Andy duyệt §4** (từng mục 1–10, hoặc "ok cả") → Claude ghi QĐ + sổ cái + V3 README v1.2 + TASK v0.2 (T44 chi tiết) + pipeline cùng lượt.
2. Claude viết **README EXP cho T44** (M04 dùng DINOv2 local) → Andy duyệt README trước khi chạy (QĐ 109).
3. M05 / M06 / M07 (không chạy model mới) → làm ngay sau duyệt §4.
4. Copilot: tuỳ Andy — đồng thuận GPT ×2 + Grok đã đủ rõ, Claude đề xuất **không cần** gửi thêm.
5. Phiếu CONS-074 v0.2: ghi rõ tập con E3 / nhóm chồng `_14` (cho lần gửi sau).

## Lịch sử
| Version | Ngày | Thay đổi |
|---|---|---|
| **v1.0** | 2026-11-15 | **APPROVED** — Andy Tin #1716 "DUYỆT" → QĐ 327 (cả 10 mục §4) |
| v0.1 | 2026-11-15 | Tổng hợp GPT ×2 + Grok, Claude đánh giá + đề xuất cuối §4 (Andy Tin #1711–#1715). DRAFT chờ Andy duyệt. |
