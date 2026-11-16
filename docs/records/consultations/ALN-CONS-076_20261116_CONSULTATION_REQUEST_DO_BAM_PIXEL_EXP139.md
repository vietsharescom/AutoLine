# ALN-CONS-076 — Phiếu xin tư vấn: thiết kế thử nghiệm đo "máy bám pixel" theo lớp (Reference Pixel GT nhỏ) — README ALN-EXP-139 v0.2
ID: ALN-CONS-076 | Version: v0.1 | Status: ĐÃ GỬI Grok (trả lời 16/11, `ALN-CONS-076/grok_20261116.md`) · ĐÃ GỬI GPT (trả lời 16/11, `ALN-CONS-076/gpt_20261116.md`) · Copilot chưa trả lời · [báo cáo tổng hợp](ALN-CONS-076_20261116_CONSULTATION_REPORT_TONG_HOP_DO_BAM_PIXEL_EXP139.md) | Date: 2026-11-16
Loại: PHIẾU YÊU CẦU
Gửi: GPT · Grok · Copilot — **phiếu tự đủ**; đính kèm `experiments/ALN-EXP-139_20261116_DO_BAM_PIXEL_THEO_LOP/README.md` (**bản v0.2**, có mục §3a "Định nghĩa chỉ số mask"). Nếu tệp đính kèm không phải v0.2 → nói rõ, không đoán.
Ai soạn: Claude (AutoLine), theo Andy Tin #1944 *"viết consutation request experiments/ALN-EXP-139…/README.md"*
Liên quan: QĐ 222 · 324 · 351 (B10 / B11) · 352 · 353 · 354 · 355 · CONS-075 · FID-000 v1.0 §3.16 M7 · EXP-113 v1.1 §2.13 · EXP-099 · EXP-138
Hai bảng: dữ liệu = DATASET_TABLE (`data/DATASET_TABLE.xlsx`) · đặc tả = Sổ đặc tính REF-018 V3 (`ALN-REF-018_V3_SO_DAC_TINH.xlsx`, sheet A v0.4)

Ký hiệu độ chắc: **V0** đã kiểm trên tệp / số đo dự án · **V1** suy từ số đo · **V2** số cũ chưa đo lại · **V3** ý kiến / ước lượng của Claude.

---

## 0. Bối cảnh ngắn
**AutoLine** = pipeline tự gán nhãn lỗi ảnh cáp điện cao thế; mục đích **giảm công người gán nhãn** (máy điền sẵn vị trí + lớp + mask, người xác nhận / sửa). Một người làm (Andy, không phải chuyên gia lỗi cáp) + AI; GPU RTX 2060; thử nghiệm này **0 USD**, không train.

**Kiến trúc hiện hành (QĐ 351, CONS-075):** GT = **pixel đo + Technical Specification + người verify**. Máy đề xuất trước (vị trí · vùng / mask · lớp gợi ý), người sửa. Điều đó chỉ có ích nếu **mask / vùng máy đề xuất đúng** — đây là việc EXP-139 đo.

**Hai nguồn dữ liệu:**
| Nguồn | Mô tả | Nhãn / mask có sẵn |
|---|---|---|
| **Hydro** (CableInspect-AD, công khai) | 18 video = 3 cáp × 2 mặt × 3 lượt; vết **nhân tạo**; 3.864 box | 976 **mask chuyên gia** (V0) — vẽ theo chuẩn cũ, **chưa xác minh** theo Spec mới → hiện là `legacy_reference` |
| **LineVue** (khách) | 2.241 ảnh, 17 video robot quay dọc cáp; bề rộng sợi 44–69 px tuỳ cáp (V0, EXP-044) | **không có mask nào** |

**Cây lớp (8 + OTHER):** LONG_SCRATCH · ABRASION · DEPOSIT · CRUSHED · SPACED_STRAND · BENT_STRAND · BROKEN_STRAND · WELDED_STRAND · OTHER. LineVue gần như không có BROKEN / BENT / SPACED; Hydro không có ABRASION.

**Định nghĩa pixel (QĐ 355, Sổ đặc tính v0.4)** — mỗi lớp có 3 trường: `pixel_bang_chung` (pixel mang bằng chứng lỗi — **chỉ vùng này là mask Reference**) · `pixel_ngu_canh` (vùng nhìn để đo, không thuộc lỗi) · `pixel_chong_lan` (luật cặp dễ nhầm). Ví dụ: SPACED_STRAND = chỉ phần khe; hai mép sợi là ngữ cảnh.

**Luật chấm mask (FID-000 v1.0 M7, đã sửa sau cross-check GPT / Grok):** (a) `mask_coverage` = vết thật có mask hợp lệ / **mọi** vết thật — `NO_VALID_MASK` ở trong mẫu số; (b) chất lượng mask **có điều kiện** trên vết có mask **và** có Reference đã xác minh; thiếu Reference → NOT_EVALUABLE; (c) vết mảnh dùng nhóm chỉ số skeleton — **định nghĩa + ngưỡng do README EXP-139 đặt** (§3a, bản nháp Claude).

## 1. Kết quả cũ (V0 — không chạy lại phần đã có)
| Đã có | Số | Giới hạn |
|---|---|---|
| EXP-099 — SAM 3 vẽ mask từ box chuyên gia, Hydro, 7 lớp, so 976 mask chuyên gia | IoU trung vị: LONG_SCRATCH **0,22** (mất góc > 10° ở 62 % vết) · SPACED 0,17 · BENT 0,31 · CRUSHED 0,47 · DEPOSIT 0,51 · BROKEN 0,53 · WELDED 0,59 | chỉ đo trên vết có mask; mask chuyên gia chưa xác minh theo Spec mới |
| EXP-138 — khối pixel `nen_theo_soi_v3`, LineVue 343 box Andy | % box "ra khối": scratch **58** · deposit 85 · abrasion 86 | không có mask tham chiếu → không đo biên; "ra khối" ≠ recall mask |
| EXP-100 Mask2Former | KHÔNG ĐẠT | — |
| Sổ đặc tính | scratch LineVue rộng trung vị **0,35 sợi** (≈ 15–24 px); Hydro **2,11 sợi** | đo trên khối, theo box |

## 2. Thiết kế EXP-139 v0.2 (tóm tắt — chi tiết trong README đính kèm)
- **Q1** phủ vết · **Q2** chất lượng có điều kiện · **Q3** ổn định (tham số ± 10 % / ± 1 bậc) · **Q4** công người sửa mask (thước phụ, dễ bị neo).
- **Dữ liệu:** Hydro ≤ 15 vết / lớp × 7 lớp (≈ 100 vết, seed 139, trải 3 cáp) → `RP-HY-v1`; LineVue 30–50 ROI (thăm dò) từ video phát triển → `RP-LV-v1`. Loại mọi tập Validation / Test Gold / tập đo công.
- **Reference:** Hydro — Andy xem mask chuyên gia trên ảnh gốc, đánh dấu Đạt theo Spec / sửa / sai chỗ / không đủ bằng chứng → chỉ Đạt + đã sửa thành `verified`. LineVue — Andy tự khoanh mask, **không thấy mask máy lần này**.
- **Máy:** SAM 3 (`crop_zoom`, EXP-099) + khối pixel (EXP-138); tái dùng mask cũ khi cùng box + cùng phiên bản.
- **§3a chỉ số (bản nháp Claude, V3):** `mask_coverage` · IoU + boundary F (lớp dạng mảng) · `skeleton_precision / recall` · `centerline_distance_p50 / p95` (px + sợi) · `fragment_recall` (≥ 50 % chiều dài fragment được bắt) · `false_connection_rate` · `clDice` (chẩn đoán) · τ = **max(2 px, 0,1 bề rộng sợi)** · nhóm bề rộng theo **sợi** (< 0,1 · 0,1–0,3 · > 0,3), **không** theo 1 / 2 / 3 px.
- **Tiêu chí (TẠM):** BÁM ĐƯỢC = phủ ≥ 0,80 **và** IoU trung vị ≥ 0,50 (scratch: centerline p50 ≤ 0,5 sợi **và** skeleton_recall ≥ 0,70) **và** lệch ổn định ≤ 0,10 · TẠM = phủ ≥ 0,50 **hoặc** IoU ≥ 0,30 · KHÔNG = dưới · INCONCLUSIVE < 10 vết; mẫu ≤ 15 vết / lớp → mọi kết luận lớp là PRELIMINARY (chỉ chọn hướng).
- Kết quả dùng để: quyết lớp nào máy **được tự điền mask** (PREFILL, vẫn người xác nhận) · chọn nguồn đề xuất vùng cho quy chuẩn vẽ (EXP-113) · cập nhật Sổ đặc tính.

## 3. Câu hỏi
1. **Reference từ mask Hydro chuyên gia:** Andy (không chuyên gia) "xác minh" mask chuyên gia theo Spec mới — có làm Reference **thiên về** cách vẽ của chuyên gia (neo vào mask đang thấy)? Có nên cho Andy khoanh mù một phần rồi so? Mẫu ≤ 15 vết / lớp có đủ cho mục đích **chọn hướng**?
2. **Reference LineVue = Andy tự khoanh, mù với máy lần này** nhưng Andy đã thấy kết quả EXP-099 / 138 trước đây. Giới hạn này chấp nhận được không? Cách giảm?
3. **Định nghĩa chỉ số §3a:** skeleton (bỏ thành phần < 3 px², tỉa nhánh < 0,25 sợi) · τ = max(2 px, 0,1 sợi) · fragment bắt ≥ 50 % chiều dài · nhóm bề rộng theo sợi. Có lỗi định nghĩa / mơ hồ nào khiến hai người code ra số khác nhau? Đề xuất cụ thể.
4. **Vết rất mảnh vs nhóm bề rộng:** GPT (cross-check EXP-113) đề xuất nhóm 1 / 2 / 3 px; Claude đổi sang theo sợi vì scratch LineVue trung vị 0,35 sợi ≈ 15–24 px (V0, Sổ). Lập luận đúng không? Có vết LineVue thật sự 1–3 px không, và nếu có thì đo thế nào?
5. **Tiêu chí BÁM ĐƯỢC / TẠM / KHÔNG:** các ngưỡng (0,80 · 0,50 · 0,5 sợi · 0,70 · 0,10) là ước lượng Claude. Có căn cứ (tài liệu / thực hành) tốt hơn? Với mẫu ≤ 15 vết / lớp, có nên chỉ báo số + KTC mà **không** gán mức?
6. **SPACED_STRAND / BENT_STRAND:** lỗi là quan hệ hình học (khe / trục sợi lệch), không phải một mảng pixel. README chỉ đo `mask_coverage` + `NEEDS_HUMAN_DRAW`, chất lượng INCONCLUSIVE. Có cách đo "bám" phù hợp hơn (vd đo trục sợi / độ rộng khe so Reference)?
7. **Q3 ổn định:** ± 10 % ngưỡng / ± 1 bậc thang đo có đủ đại diện? Nên đo thêm nhiễu nào (ánh sáng, khung kề trong cùng video)?
8. **Q4 công người sửa mask:** chấm "nhận nguyên / sửa nhẹ / sửa nặng / vẽ lại" sau khi đã khoá Reference — thiết kế có hợp lý? Có nên đo giây / thao tác thay vì 4 mức?
9. **Phạm vi:** có việc nào **nên bỏ** cho gọn (một người làm, ~2,5 giờ công Andy) mà không mất câu trả lời chính (lớp nào được tự điền mask)?

## 4. Cách trả lời
Mỗi câu: **Đồng ý / Sửa / Phản đối** + lý do + mục README bị ảnh hưởng. Cuối bài: bảng **P0** (sửa trước khi duyệt) / **P1** (nên sửa) / **P2** (để sau). Ghi rõ chỗ nào là ý kiến (không có số) và chỗ nào có tài liệu / số làm căn cứ.

## 5. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.1 | 2026-11-16 | Tạo theo Andy Tin #1944; README EXP-139 lên v0.2 cùng lượt (đồng bộ QĐ 353–355 + §3a chỉ số) |
