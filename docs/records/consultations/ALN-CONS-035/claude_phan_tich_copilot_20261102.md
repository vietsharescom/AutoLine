# Claude phân tích trả lời Copilot cho phiếu ALN-CONS-035 (2026-11-02, phiên 12, Andy #629)

Nguyên văn: [copilot_20261102.md](copilot_20261102.md) (sha256 `29399564c66f…`, = `Andy_Note/COPILOT.md`). Một nguồn — **chưa phải tổng hợp** (tổng hợp ở ALN-CONS-036 khi đủ nguồn). Đối chiếu với tệp thật (V0).
Ghi chú: Andy gọi là "CONS-033" — nội dung trả lời đúng khung **CONS-035** (A–G, Q1–Q11); CONS-033 đã có 4 nguồn và đóng (CONS-034, QĐ 84).

## 1. Từng ý → đánh giá → áp
| # | Copilot nói | Đối chiếu bằng chứng của chúng tôi | Đánh giá | Đề xuất áp |
|---|---|---|---|---|
| 1 | T11 "ĐẠT" = **workflow đạt, không phải taxonomy đạt**; T11 đang bị đánh giá lạc quan (R1, Q5) | FID-007 §3.7 mục đích = luật "áp dụng được và nhất quán", không đo đúng. T11a dựa trên **0 cờ vướng** của người không chuyên — không phân biệt được "luật tốt" với "không nhận ra chỗ khó" | **Đúng** | RPT-010: đổi chữ "ĐẠT" → "ĐẠT (workflow)" + câu "không chứng minh bộ lớp đúng" |
| 2 | Thêm **~5 ảnh ca khó chọn cố ý** (Q5) | FID-007 §3.7 đã có sẵn: *"Thiếu → bổ sung có chủ đích từ video không gold"*; RPT-010 T11d để 6 tình huống "chưa xác nhận" mà **không** lên kế hoạch bổ sung → thiếu sót của biên bản | **Đúng — và FID đã yêu cầu** | Thêm bước T11e: Claude chọn ≤ 5 ảnh nhắm 6 tình huống chưa gặp (ảnh mờ · mức sát ranh giới · hai lớp cùng vùng · không có sợi tham chiếu · ca đứt / hàn); không tìm được → giữ "chưa xác nhận" |
| 3 | T11c: 10 ảnh đủ cho pilot; **không đổi ảnh**; ghi rõ thiên lệch neo; báo % giữ lớp / mức / số box / IoU / nguyên nhân (Q6) | Khớp kế hoạch RPT-010 §6 T11c | Đồng ý | Giữ kế hoạch ngày 03/11 |
| 4 | D: thêm chỉ số đồng thuận nội bộ kiểu Cohen | Với 1 người 2 vòng, kappa lớp trên box ghép được là **số mô tả**; FID cấm đặt ngưỡng, không cấm báo | Đồng ý (số phụ) | Báo kappa lớp (box ghép IoU ≥ 0,5) cạnh % giữ lớp — **không ngưỡng** |
| 5 | B / Q2: thứ tự **luật crushed → crop → anchor** | **Ngược QĐ 86** (crop trước). Lập luận Copilot có điểm mạnh mà chúng tôi chưa cân: kiểm mù luật dùng **vết Hydro chưa xem** (17 crushed + 7 broken) → sạch; còn thử crop trên N1 phải chấm lại trên **236 vết đã xem** (đã biết lớp nào hỏng) → hậu nghiệm nhẹ. Nhưng bảng §2 của Copilot lại ghi "crop trước anchor" (không mâu thuẫn QĐ 86 ở điểm này) → trả lời **tự lệch nhẹ** | Có lý một phần | **Chưa đổi QĐ 86** — chờ nguồn khác; nêu cho Andy: hai việc rẻ, có thể làm song song (bài kiểm mù luật = Andy ~1 giờ, 0 USD) |
| 6 | Nguyên nhân Q1: **(ii) định nghĩa chưa mạnh + (i) VLM khó vết nhỏ** > (iv) LineVue | REF-015: crushed / long scratch `UNRESOLVED` (chưa kiểm mù) · Hydro M1 crushed 10 / 29 · M2: GPT `unclear` T7 flattened 21 vết | **Đúng, có số đỡ** | Giữ RPT-010 §5 (đã sửa: "không chỉ do LineVue") |
| 7 | N1 đủ loại M2 khỏi luồng chính, **chưa đủ** kết luận thuộc tính vô giá trị | EXP-017 §6: G5 hạ cấp khám phá; giả thuyết crushed M2 17 / 29 | Đồng ý | Không đổi |
| 8 | Q4: đo `not_defect` cần **50–100 vùng** (phản xạ, bóng, chấm đen, kẹp, nền); FPR + reject accuracy | Khớp đề xuất C (đo ở bước chấm khi gold có vùng này) | Đồng ý | Ghi vào yêu cầu gold LineVue (FID-002) khi tới bước đó |
| 9 | Q7: 5 trạng thái **đủ**; dễ nhầm `uncertain` ↔ `other_defect` → cần ví dụ trong hướng dẫn | Khớp B05 | Đồng ý | Thêm ví dụ phân biệt vào hướng dẫn vẽ (khi viết hướng dẫn bàn giao) |
| 10 | Q8: thiếu `experiment_id` + `profile_version` cạnh số đo; thêm Model Card + Evaluation Card | B10 đã có phiên bản danh mục + sha hồ sơ; thiếu `experiment_id` tường minh | Đồng ý | Đưa vào đợt 2 (B12) |
| 11 | Q9: gói phải có reader · **split strategy** · annotation guide · class cards · gold definition · evaluation config | Khớp B02 / B17 / B18; "split strategy" trong gói là điểm mới — chia hiện viết cứng Hydro (`split/hydro.py`) | Đồng ý | Đợt 2: chia theo gói |
| 12 | Q10: dài hạn **VLM local bắt buộc thắng**; hướng 3 = detector + VLM xác minh | Khớp F06 (ảnh khách chỉ local; model nền là nguồn box chính) — kiến trúc hiện tại **đã là** hướng 3 | Đồng ý — không mới | N1-local (ALN-050) vẫn là đề xuất chờ quyết |
| 13 | Q11: thiếu lớn nhất = **M1 + anchor vs M1** (đã đăng ký, chưa chạy); "duy nhất có khả năng nâng GPT đáng kể" | Đúng là đã đăng ký (F13), bỏ ở QĐ 78 câu 5 vì chi phí (~1.400 lượt ≈ 8 USD). Câu "duy nhất" **không có căn cứ** (độ tin "vừa") | Một phần | Ghi làm ứng viên EXP sau crop / luật |
| 14 | R3: tối ưu M1 trên Hydro có thể kém ở LineVue / ngành mới | Khớp QĐ 85 giới hạn (bảng độ tin là số Hydro) | Đồng ý | Không đổi |

## 2. Điểm yếu của trả lời
- **Không trích nguồn nào** (khuôn §1.6 bắt buộc "Nguồn") — mọi ý là ý kiến.
- Thứ tự B tự lệch giữa bảng §2 và Q2.
- "Cohen-like" không nói rõ cách tính khi box hai vòng không ghép 1–1.
- Q11 "duy nhất có khả năng nâng đáng kể" — khẳng định không có số.

## 3. Đề xuất cho Andy (chưa làm — chờ duyệt)
1. RPT-010: "ĐẠT" → "ĐẠT (workflow), chưa chứng minh bộ lớp đúng".
2. T11c (03/11): thêm kappa lớp làm số phụ, không ngưỡng.
3. Thêm T11e: ≤ 5 ảnh ca khó chọn cố ý cho 6 tình huống "chưa xác nhận" (đúng FID-007 §3.7) — vẽ mù cùng đợt vòng 2.
4. Thứ tự cải thiện M1: giữ QĐ 86 tới khi đủ nguồn; hoặc chạy song song bài kiểm mù luật crushed (0 USD).
