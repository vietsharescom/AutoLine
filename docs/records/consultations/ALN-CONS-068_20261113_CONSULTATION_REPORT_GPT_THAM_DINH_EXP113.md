# ALN-CONS-068 — GPT thẩm định EXP-113 (quy chuẩn vẽ box) + Claude phản biện
ID: ALN-CONS-068 | Version: v0.3 | Status: DONE (ý đã đưa vào EXP-113 v1.0 — QĐ 296) | Date: 2026-11-13
Loại: TỔNG HỢP TƯ VẤN
Ngày: 2026-11-13 | Phiên 46 | Andy Tin #1454 "phản biện gpt phân tích Andy_Note/GPT.md"
Nguyên văn GPT: `docs/records/Andy_Note/GPT.md` (434 dòng, sha256 `1074502598a0d033…`) — kết luận GPT: **CONDITIONAL APPROVAL**.
Đối tượng: [ALN-EXP-113 README](../../../experiments/ALN-EXP-113_20261113_EXP_A_QUY_CHUAN_VE_BOX/README.md). **GPT thẩm định bản v0.1**; README hiện **v0.3** (đã thêm §2a cách Hydro vẽ · §2b cách vẽ box · toạ độ CVAT → COCO).

## 1. Nguồn tư vấn
GPT (2 lần: thẩm định EXP-113 v0.1 · cách vẽ box) · Copilot (tư vấn V4). Kết luận phản biện (Claude):
GPT **đúng ở điểm lớn nhất**: phải tách **nhận diện lỗi · số instance · lớp / mức · hình học** thành các phép đo riêng; một IoU / một ngưỡng ghép không trả lời được. Nhận **12 / 16** ý; **2 ý lỗi thời** (GPT đọc v0.1); **2 ý cần sửa** vì không khớp dữ liệu / quyết định dự án.

## 2. Phân tích từng báo cáo
| # | Ý GPT | Claude | Lý do / bằng chứng |
|---|---|---|---|
| G1 | §2.1 trạng thái gắn cho **từng candidate**, không cho cả ROI; UNCERTAIN phải có vị trí | ✅ nhận | đúng — v0.3 chưa nói rõ cấp áp dụng |
| G2 | §2.2 tight_box: "pixel có bằng chứng trực tiếp", không padding, `boundary_uncertain`, thẻ biên rõ / mờ / bóng sát | ✅ nhận | bổ sung đúng cho "lề 0" (v0.3) |
| G3 | §2.3 `instance_link_status` CONFIRMED / UNCERTAIN / NOT_LINKED; fragment có ID riêng | ✅ nhận | v0.3 đã có `fragment_ids` + `can_tach`; thêm trạng thái liên kết là chặt hơn |
| G4 | §2.4 vùng dày = annotation **cấp vùng**, không vào matching instance / IoU tight_box; bất đồng "tách được hay không" là loại riêng | ✅ nhận · ✎ sửa tên | GPT gọi `DENSE_MIXED_REGION`; vùng dày dự án = **≥ 3 vết cùng lớp** (REF-018 T2-G4) → tên `DENSE_REGION` + lớp; vùng **lẫn lớp** dùng cờ `mixed` |
| G5 | §2.5 đánh giá 2 tầng: ghép trước, lớp sau; báo 4 loại bất đồng | ✅ nhận | khớp Hydro: 441 / 3.290 (ảnh, vết) có ≥ 2 lớp → khác lớp phải tách khỏi ghép |
| G6 | §2.6 toạ độ **inclusive số nguyên** + công thức W−1 | ⏱ lỗi thời · ✎ | Andy Tin #1453 → v0.3 đổi sang **CVAT → COCO** `bbox [x, y, w, h]` số thực (như Hydro). Giữ ý GPT về **kiểm thử chuyển đổi** (resize / zoom / pan / clip / box 1 px / load lại) |
| G7 | §3.1 pilot 30 ROI là mẫu thử thách, không ước prevalence | ✅ nhận | |
| G8 | §3.1 thẻ ảnh mẫu khoá trước, **không trùng** ROI pilot / xác nhận | ✅ nhận · ✎ | loại trùng **theo ảnh + cụm khung**, không theo video — thẻ (F073, M6…) nằm trong 15 video phát triển; loại theo video sẽ không còn video nào |
| G9 | §3.2 bootstrap **theo video** | ✅ nhận · ⚠️ giới hạn | chỉ có **15 video phát triển**; pilot và xác nhận tách video → mỗi bên ~7–8 video → KTC cụm **rộng / không ổn định** — ghi trước trong README; GPT không biết số video |
| G10 | §3.3 người 2 độc lập; không có → gọi `INTRA_RATER_PILOT` | ✅ nhận | khớp E9 |
| G11 | §4.1 bỏ "Hungarian IoU ≥ 0,1" làm ghép duy nhất; ghép theo IoU + **khoảng cách tâm chuẩn hoá theo bề rộng sợi**; ngưỡng ghép pilot trước | ✅ nhận | dự án có bề rộng sợi theo video (EXP-044: cáp A 69 · B 56 · C 44 px) → chuẩn hoá được |
| G12 | §4.2 báo positive / negative agreement + raw + kappa | ✅ nhận | lớp lệch (scratch 335 / 461 box nhóm Andy) → kappa dễ "nghịch lý" — báo số mẫu từng lớp |
| G13 | §4.3 không kết luận ĐẠT chỉ bằng (2)–(4); PASS / FAIL / INCONCLUSIVE; INCONCLUSIVE không thành PASS bằng bỏ lớp khó | ✅ nhận | thêm (1) nhận diện vào luật kết luận |
| G14 | §5 bộ thẻ 11 nhóm, mỗi thẻ 1 quy tắc, không box máy | ✅ nhận | trỏ ảnh gốc + box (QĐ 293) |
| G15 | §4.3 severity cần "rubric thứ bậc rõ" | ✅ · ⚠️ | Hydro có chữ S1 + **6 ngưỡng tạm QĐ 290** (không hiện cho người vẽ); **abrasion nhẹ / rõ / nặng chưa có số** → kappa mức abrasion báo riêng, không tính vào ĐẠT |
| G16 | §6 HTML cục bộ + 12 yêu cầu + unit test trước khi dùng | ✅ nhận | khớp QĐ 192 |
| — | GPT tự nêu giới hạn: chưa đọc REF-016 / S1 / QĐ 279–295 | ⚠️ đúng | GPT **không biết**: Hydro 95,2 % box thẳng · 0 vùng dày · box trùm rộng (§2a v0.3); đường trục vết xiên (QĐ 149); E3 / _14 theo QĐ 295 — các phần này giữ theo hồ sơ dự án |

## 3. So sánh
Bảng từng ý ở §2 (GPT lần 1, G1–G16) · §3b (GPT lần 2) · §3c (Copilot C1–C20). Ba AI cùng hướng: đo riêng thấy lỗi / instance / lớp / hình học; box thẳng; không gộp khác lớp; vùng dày chấm riêng; người 2 độc lập.

## 4. Phương án tốt nhất — ✅ Andy Tin #1455 "đồng ý cập nhật vào" → README EXP-113 v0.4
Đưa 12 ý nhận (G1–G5 · G7–G16) + 2 ý sửa (G6 giữ COCO + kiểm thử · G9 ghi giới hạn số video) vào **README EXP-113 v0.4** → Andy duyệt (QĐ 109). Không chạy gì trước khi duyệt.

## 3b. GPT lần 2 — cách vẽ box (Andy Tin #1458)
Nguyên văn: `docs/records/Andy_Note/GPT.md` (bản 2, 158 dòng, sha256 `1801d8b0eb881be8…`; trả lời câu Andy Tin #1451).
| Ý GPT | Claude | Ghi vào |
|---|---|---|
| bao sát bằng chứng, không padding, không cỡ tối thiểu, `boundary_uncertain` | ✅ trùng v0.4 | — |
| box thẳng, không box xoay | ✅ trùng v0.6 (Tin #1457) | — |
| bảng gộp: liền → 1 · đứt có bằng chứng → fragment chung instance · gần nhưng phân biệt được → 2 · dày không tách → vùng · khác lớp chồng → 2 | ✅ trùng §2b | — |
| **chưa chắc lớp → 1 candidate, không tạo 2 nhãn "cho chắc"** | ✅ **mới** | §2c |
| **vùng cần bao theo từng lớp** (bent / spaced gồm phần sợi để nhận ra) | ✅ **mới**, sửa welded = kim loại chảy (QĐ 279) | §2c |
| **3 ca chạy thử A / B / C trước 30 ROI** | ✅ **mới** — không thuộc ROI pilot, không tính điểm | §2c · Bước 0 |
| tên `DENSE_MIXED_REGION` | ✎ giữ `DENSE_REGION` + cờ `mixed` (vùng dày dự án = cùng lớp) | — |

## 3c. Copilot tư vấn V4 (Andy Tin #1460)
Nguyên văn: `docs/records/Andy_Note/COPILOT.md` (462 dòng, sha256 `63d8ed1819b65cba…`). 20 ý C1–C20 → đối chiếu từng ý ở [README EXP-113 v0.9 §0](../../../experiments/ALN-EXP-113_20261113_EXP_A_QUY_CHUAN_VE_BOX/README.md): 9 trùng · 10 thêm mới (parent_region_id · toạ độ chi tiết + JSON · 5 thẻ vùng dày · số lỗi / ROI · macro-F1 + cặp dễ nhầm · P10 / P90 + lệch diện tích / tâm · PASS theo lớp · v0.3 + tập mới · hai người cùng sai · 4 tệp + D1–D7) · 1 gộp (quota 6 × 5 → giữ ≥ 10 vùng dày của kế hoạch: 4 · 4 · 10 · 4 · 4 · 4; gouge → scratch).

## 5. Không nhận
- G6 toạ độ inclusive số nguyên (lỗi thời — giữ CVAT → COCO, Tin #1453).
- Tên `DENSE_MIXED_REGION` (giữ `DENSE_REGION` + cờ `mixed`).
- Copilot: macro-F1 / P10–P90 làm tiêu chí quyết định (chỉ báo kèm — K7); quota 6 × 5 (giữ ≥ 10 vùng dày); cặp "crushed ↔ gouge" (gouge đã gộp scratch); người thứ 3 phân xử (chưa có — ghi "đồng thuận nội bộ").

## 6. Việc tiếp theo
EXP-113 v1.0 APPROVED (QĐ 296) → Bước 0 (khoá spec + thẻ mẫu · trang HTML + kiểm thử · ngưỡng ghép · 3 ca thử) — sau khi Andy rà V2 + V3.

Nguyên văn: [ALN-CONS-068/](ALN-CONS-068/) — `gpt_lan2_cach_ve_box_20261113.md` · `copilot_v4_20261113.md`. **GPT lần 1** (434 dòng, sha256 `1074502598a0d033…`) bị ghi đè trong `Andy_Note/GPT.md` trước khi chép → **không còn nguyên văn**; nội dung tóm ở §2 (G1–G16).

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.3 | 2026-11-13 | §3c Copilot V4 (Andy Tin #1460) |
| v0.2 | 2026-11-13 | §3b GPT lần 2 (Andy Tin #1458): 3 ý mới vào README v0.7 |
| v0.1 | 2026-11-13 | Claude phản biện GPT (Andy Tin #1454) |
