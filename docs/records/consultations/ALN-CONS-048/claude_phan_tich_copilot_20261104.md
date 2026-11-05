# ALN-CONS-048 — Claude phân tích từng ý trả lời Copilot
Người viết: Claude AutoLine (Opus 5.5) | Ngày: 2026-11-04 (giờ Andy UTC−5) | Yêu cầu Andy: *"copilot tham gia phản biện tích cực nhiều giải pháp. claude phân tích sâu từng dòng."*
Đọc: [copilot_20261104.md](copilot_20261104.md) (nguyên văn) · phiếu [ALN-CONS-048](../ALN-CONS-048_20261104_CONSULTATION_REQUEST_EXP030_MASK_SAM3.md) v0.1 · [EXP-034](../../../../experiments/ALN-EXP-034_20261104_VET_DAI_Q4/README.md) §4 · FID-014 §3.14 (QĐ 133)
Ký hiệu: **V0** đã kiểm trên tệp · **V1** suy từ số đo · **V3** ý kiến. ⚠️ Claude soạn phiếu → dễ bênh phân tích của mình; chỗ Claude đổi ý đánh dấu ✎.

## 0. Kết luận 6 dòng
1. **Đồng ý điểm chính của Copilot:** EXP-030 nên lấy **U1 (mask → OBB tinh chỉnh box)** làm mục tiêu chính; Đ / S / H không phải thước; U3 (train trên mask) tách thành **EXP-030B**.
2. **Copilot bỏ trống 11 / 18 câu**, trong đó có đúng 3 nghi ngờ của Andy: **N2** quy ước mask (Q3–Q4), **N3** SAM 3 tô nhầm chấm đen / deposit (Q5–Q7), **N6** "nước đổ chỗ trũng" + góc nhìn NDT (Q17–Q18). Cần GPT trả lời các câu này.
3. **Lỗ lớn nhất trong đề xuất U1 của Copilot (V1):** máy hay vẽ **2–3 box ngắn hẹp nằm trong 1 vết dài** (EXP-034). SAM 3 tô **từng box nháp** thì OBB vẫn ngắn → không thành box dài khớp gold. U1 chỉ sửa **bề rộng / góc**, không sửa **độ dài / gộp** — mà độ dài mới là lý do chính R @ 0,5 tụt trên vết dài. Cần thêm bước **gộp box cùng trục** (hoặc prompt SAM 3 bằng box hợp) và **đối chứng không-SAM** (chỉ gộp hình học) để biết công là của SAM hay của bước gộp.
4. **"Localization ≈ khá ổn" chỉ đúng với vết đã có trong thước.** Vết li ti người không vẽ thì không có trong E3 / Q4 → recall của chúng **không đo được**. Ý "loang màu" (N5) và "nước đổ chỗ trũng" (N6) của Andy nhắm vào **chính vùng mù này** — Copilot xếp U3 cuối vì thước hiện tại không nhìn thấy vấn đề, không phải vì vấn đề không có.
5. **Luật triển khai "R @ 0,5 tăng > 10 %" mơ hồ:** 10 % tương đối từ 0,17 → 0,187 (nằm trong nhiễu); 10 điểm tuyệt đối → 0,27. Phải ghi trước: **+0,10 tuyệt đối trên cả E3 và Q4, P không giảm**.
6. **So OBB máy với 31 box xoay của Andy có 2 vấn đề** Copilot không nêu: (a) rò — box gold vừa làm prompt vừa làm đáp án; (b) 31 box đó vẽ theo **quy ước cũ** (xoay 22–48 % box) mà QĐ 133 Q2 đã bỏ (chỉ xoay khi xiên rõ; Hydro 94 % lệch ≤ 5°) → khớp OBB cũ = khớp quy ước đã bỏ.

## 1. Phân tích từng ý
| # | Copilot nói (dòng) | Claude đánh giá | Mức |
|---|---|---|---|
| 1 | "Tôi sẽ không trả lời đủ Q1–Q18" (1) | Thẳng thắn, nhưng bỏ trống đúng các câu Andy hỏi trực tiếp: Q3–Q4 (N2 tô từng sợi / box / phủ hết), Q5–Q7 (N3 tô nhầm chấm đen / deposit / rỗ), Q8–Q10 (đo giây, CVAT click, thứ tự mask trước / sau duyệt box), Q12 (ngưỡng + rò), Q17–Q18 (vùng, NDT) | V0 |
| 2 | EXP-030 trộn 3 bài toán U1 / U2 / U3, người dùng cuối khác nhau (5–11) | **Đúng** và là đóng góp chính. Sửa nhỏ: người hưởng lợi của U1 không phải "detector / Stage 0" mà là **người duyệt Stage 1** (ít kéo sửa box hơn); SAM 3 chỉ là bước hậu xử lý nháp | V1 |
| 3 | "U1 là mục tiêu mạnh nhất", trích R tâm 0,82 vs R @ 0,5 0,17 · 82 % box kéo sửa (13–58) | Số trích **đúng** (EXP-034 §4.1, V0). Kết luận "người thấy vết rồi, box tệ" đúng. **Nhưng thiếu cơ chế:** EXP-034 Hình 2 — máy vẽ 2–3 box ngắn trong 1 vết dài; vết ngắn cũng chỉ R @ 0,5 0,27 dù tâm 0,84. SAM 3 theo từng box nháp **không gộp** được → U1 có thể chỉ giúp vết ngắn + bề rộng. ✎ Claude phân tích phiếu cũng bỏ sót điểm này | V0 số · V1 cơ chế |
| 4 | U2 chưa có ground truth — Hydro 3.864 box, 0 mask (60–81) | **Đúng**, nhắc lại phát hiện của phiếu (V0) | V0 |
| 5 | Đ / S / H = "Andy thích mask nào" · workflow metric, không phải vision metric (83–116) | **Đúng một nửa.** Đ / S / H cũng **chưa phải workflow metric** — workflow metric là giây / thao tác (Copilot tự nói ở dòng 245–248). Đ / S / H là **sở thích có cấu trúc** của một người; dùng được để **lọc lỗi thô** (tô cả sợi, tô nhầm vật), không để quyết giao mask | V3 |
| 6 | U3 rất đáng: box 150 × 20 px, vết 2–5 px → "90 % nền, 10 % tín hiệu"; mask / soft band tăng mật độ tín hiệu (117–153) | Hướng **đúng**, số **minh hoạ, không đo** (V3): 2–5 px / 20 px = 10–25 %. Có thể đo thật ngay trên Q4 bằng tỉ lệ cạnh OBB (trung vị 8,0 — EXP-034) nhưng bề rộng vết thật thì chưa ai đo (không có mask) | V3 |
| 7 | Crack / road crack / steel surface / retinal vessel dùng skeleton / soft / distance-transform mask (155–173) | Đúng về tổng thể (các bộ crack và mạch máu võng mạc là bài toán segmentation pixel), **nhưng không trích tên bài / bộ** → chưa kiểm được. Lưu ý: các bộ đó **có mask người vẽ**; ta không có | V3 |
| 8 | Không dùng output SAM 3 trực tiếp làm target — SAM tô cả sợi → model học sợi (177–205) | **Đồng ý mạnh.** Bổ sung lối ra mà Copilot không nêu: **dải tổng hợp từ box người vẽ** (đường trục OBB + bề rộng cố định vài px), không cần SAM → tránh lỗi "tô cả sợi". Hạn chế: box chứa nhiều vệt rời (QĐ 133 Q1) thì một đường trục sai | V3 |
| 9 | Phản đối Pha 2 (40 mask Đ / S / H) khi chưa trả lời "mask để làm gì" (206–248) | Đồng ý **bỏ Đ / S / H diện rộng**. Nhưng N3 của Andy (tô nhầm chấm đen) **không đo được bằng máy** khi không có mask đáp án → ✎ thay Pha 2 bằng **kiểm nhanh chỉ những box mà OBB thay đổi lớn** (≤ 10 phút), để bắt trường hợp SAM 3 kéo OBB về phía chấm đen / bóng | V3 |
| 10 | Pha 0: Andy quyết U1 / U2 / U3 — bắt buộc (250–259) | Đồng ý | — |
| 11 | Pha 1 tự động: box GT → P1 / P2 → SAM 3 → đo OBB IoU, góc, "box correction reduction" (261–292) | (a) **Rò:** box gold làm prompt **và** đáp án → mask bị nhốt trong box gold, OBB gần như chắc khớp — đo này chỉ là **kiểm tính thuần** (sanity), không phải bằng chứng. (b) **Quy ước:** 31 box xoay vẽ theo quy ước cũ (QĐ 133 Q2 đã bỏ xoay hàng loạt). (c) "Box correction reduction" **không đo được** không có người — proxy duy nhất là R @ 0,5 sau tinh chỉnh | V1 |
| 12 | Pha 2: box nháp U2 → SAM 3 → OBB, so R @ 0,5 với box thô; tăng > 10 % → triển khai (294–324) | Đây mới là **phép thử chính** — đồng ý. Cần ghi trước: (1) +0,10 **tuyệt đối**, riêng E3 **và** Q4; (2) **P @ 0,5 không giảm** (đang 0,05–0,09); (3) chấm bằng **IoU đa giác** khi có OBB; (4) **đối chứng không-SAM**: gộp box nháp cùng trục + co bề rộng bằng hình học → nếu đối chứng đạt ngang SAM thì không cần SAM; (5) tên "U2 proposal box" trùng chữ "U2" (cách dùng mask) — gọi là **nháp U2-gộp** để khỏi lẫn | V3 |
| 13 | Pha 3: chỉ khi chọn U2 mới đo time-to-fix mask (326–336) | Đồng ý | — |
| 14 | Q14–Q16 tách EXP-030B — chất lượng mask ≠ mask làm target (337–356) | Đồng ý. EXP-030 vẫn nên ghi sẵn **số đo rẻ** cho 030B (độ lấn ngoài vết, tỉ lệ "tô cả sợi") vì đằng nào cũng chạy SAM 3 | V3 |
| 15 | "Localization ≈ khá ổn · box geometry ≈ tệ · mask GT ≈ không tồn tại" → U1 >> U2 >> U3 (358–383) | Thứ tự **hợp lý cho EXP-030**. Nhưng "localization khá ổn" = R tâm 0,82 **trên vết người đã vẽ**; vết li ti người bỏ qua thì không có trong thước → không biết. Đây là chỗ N5 / N6 của Andy nhắm tới; cần **thước khác** (vùng / mật độ) mới đo được — xem §3 | V1 |
| 16 | APPROVE: Primary U1 · Secondary U2 · Future U3; không cho Đ / S / H diện rộng trước khi chứng minh SAM 3 giảm kéo sửa box (384–410) | Đồng ý khung. Thêm điều kiện ✎: chứng minh phải **hơn đối chứng gộp hình học** (ý 12) | V3 |

## 2. Copilot đúng, Claude đổi ý ✎
- Phiếu v0.1 §1.5a Pha 2 để Đ / S / H 40 mask làm bước kế sau Pha 1 → **bỏ**, thay bằng kiểm nhanh có mục tiêu (box OBB đổi nhiều).
- Phiếu v0.1 coi so OBB với 31 box xoay là bằng chứng chính của U1 → **hạ thành kiểm tính thuần**; bằng chứng chính = R @ 0,5 trên **box nháp** sau tinh chỉnh.
- Phiếu v0.1 chưa có **đối chứng không-SAM** và chưa thấy vấn đề **gộp box ngắn** → thêm (lỗ của cả Claude lẫn Copilot).

## 3. Câu còn mở — chờ GPT (Copilot không trả lời)
| Câu | Nghi ngờ của Andy | Vì sao vẫn cần |
|---|---|---|
| Q3–Q4 | N2 — long scratch mảnh, nhiều vệt: tô từng vệt / dải / box / sợi | Cần nếu Andy chọn U2 hoặc làm 030B |
| Q5–Q7 | N3 — chấm đen / deposit / rỗ có bị SAM 3 tô | Ảnh hưởng **cả U1**: SAM 3 tô nhầm chấm đen → OBB lệch về chấm đen |
| Q8–Q10 | N4 — pre-fill có tiết kiệm công; CVAT click; mask trước / sau duyệt box | Câu thứ tự (D13.g) vẫn treo ở FID-009 |
| Q12 | ngưỡng + rò cho Pha 1 | Claude đã đề xuất ở §1 ý 11–12; cần người thứ hai kiểm |
| Q17–Q18 | N6 — "nước đổ chỗ trũng", bản đồ bất thường, góc nhìn dye penetrant | Hướng **recall vết li ti** — thước hiện tại mù; cần thiết kế thước vùng |

## 4. Đề xuất của Claude sau khi đọc Copilot (chưa sửa README — chờ GPT + Andy)
| Pha | Làm gì | Người | Luật ghi trước |
|---|---|---|---|
| 0 | Andy chọn mục đích mask (Copilot + Claude cùng khuyên: **U1 chính**) | vài phút | — |
| 1a | Box gold → SAM 3 (P1 / P2) → OBB: **kiểm tính thuần** (mất vết, tràn, tô cả sợi, nhiều mảnh) | 0 | không quyết gì từ pha này |
| 1b | **Nháp U2-gộp** (E3: EXP-027 seed 0 · Q4: cấu hình khoá QĐ 125) → 3 nhánh: (i) thô · (ii) **đối chứng hình học** (gộp box cùng trục + co bề rộng) · (iii) **SAM 3 → OBB** (+ gộp) → R / P @ 0,5 (IoU đa giác), số box | 0 | (iii) thắng khi R @ 0,5 **+0,10 tuyệt đối trên cả E3 và Q4**, P không giảm, **và hơn (ii)** |
| 2 | Kiểm nhanh ≤ 10 phút: chỉ box mà OBB đổi nhiều nhất (~20) — có bị kéo về chấm đen / bóng (N3) | ≤ 10 phút | chỉ khi 1b đạt |
| 030B | Mask làm đích học (U3): dải tổng hợp từ trục box người vẽ vs mask SAM 3 vs box | sau | README riêng |
| riêng | Vết li ti / vùng (N5 / N6): bản đồ bất thường / watershed | sau | cần thước vùng — chờ GPT Q17–Q18 |
Gold E3 vẫn đọc **một lượt** (lần 8, sau EXP-029 lần 7).
