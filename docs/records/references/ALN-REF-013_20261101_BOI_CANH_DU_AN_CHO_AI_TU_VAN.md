# ALN-REF-013 — Bối cảnh dự án AutoLine cho người / AI tư vấn
ID: ALN-REF-013 | Version: v2.0 | Status: DONE | Date: 2026-11-07
Nguồn: Claude soạn từ hồ sơ AutoLine (PROJECT_STATUS, bộ FINAL ALN-RPT-012, `configs/pipeline_map.yaml`, README EXP / RPT) — phiên 27 | Độ tin cậy: V0 cho số AutoLine · V2 cho số dự án trước (LVL) | Thẻ: tư vấn, bối cảnh
Dự án: AutoLine (project_id: autoline)

<!-- Cập nhật khi số liệu / quyết định lớn đổi: tăng version + ghi lịch sử. Tệp này CHỈ chứa dữ kiện — không ghi hướng nội bộ đang nghiêng (tránh dẫn dắt AI, ALN-CONS-026 §3a). -->

> **Cách dùng (Andy):** mở phiên mới với một AI (hoặc phiên GPT mới) → dán **toàn bộ tệp này một lần** → rồi mới dán **phiếu hỏi** (mục 1 của `ALN-CONS-NNN_…_REQUEST.md`). Trong cùng phiên chỉ dán phần mới.
> **Gửi người tư vấn:** bạn không đọc được kho mã. Mọi thông tin cần thiết nằm dưới đây; mã EXP / QĐ / FID / RPT để chúng tôi truy lại, bạn không cần mở. Mức chắc chắn: **V0** = đã đo / đã kiểm trên tệp thật · **V1** = suy từ số đã đo · **V2** = số dự án trước, chưa đo lại · **V3** = ước lượng.

## 1. Dự án là gì
**AutoLine** = pipeline **tự gán nhãn ảnh lỗi dây cáp điện cao thế** có AI hỗ trợ, theo đề bài 3 slide của James (Kinectrics — người đề xuất mô hình, **không bắt buộc công cụ**; "rất linh động khi tìm giải pháp phù hợp").
- **Mục đích duy nhất: giảm công + chi phí người gán nhãn.** Máy điền sẵn box (+ lớp + mask khi đủ tin); người chỉ xác nhận / sửa / kiểm mẫu. **Thước đo = công người / ảnh** (số thao tác, phút).
- Khách đầu tiên: **LineVue** (ảnh camera kiểm tra cáp trên không). Chuẩn nhãn tham chiếu = **chuyên gia Hydro-Québec** (bộ công khai CableInspect-AD, 7 lớp).
- Mục tiêu dài hạn (chủ dự án): một **chuẩn lỗi chung** cho Hydro + LineVue, đại diện cho các khách cáp điện sau này.
- AutoLine làm mới thay dự án trước **LineVue_Label (LVL, đóng băng 28/10)**; nhãn LineVue cũ của LVL (v1.5, có `mold` / `other`) **khoá, không dùng**.

## 2. Đề bài — 3 slide James (nguyên văn ô, J01–J21)
**Slide 1 — Cold start:** J01 *Define class* (type, anchors, prompts) → J02 *Build gold set* (people label a small set; **never trained on**) → J03 *VLM finds items* (boxes or points) → J04 *SAM 3 makes masks* (box → mask → OBB) → J05 **Good enough?** (score drafts on gold) → J06 YES: VLM + SAM 3 draft, people check / adjust · J07 NO: people label from scratch in CVAT → J08 labeling loop.
**Slide 2 — Labeling loop:** Stage 1 (chưa có model): J09 lô kế → J10 VLM tìm → J11 SAM 3 mask → J12 người duyệt CVAT → J13 đủ nhãn để train? Stage 2: J14 train model v1 → J15 model làm nháp → J16 người duyệt → J17 đến lúc train lại? → J18 train lại, **giữ khi tốt hơn trên gold**.
**Slide 3 — Phase 1:** J19 GPT thử ~50 ảnh LineVue · J20 Qwen tại chỗ, so với model độc quyền · J21 pipeline một người dùng.
Slide **không** cho ngưỡng "good enough", số ảnh, N retrain → dự án tự đặt, ghi trước.

## 3. Ràng buộc
- **Một người** (chủ dự án, không phải chuyên gia cáp) vừa vẽ vừa duyệt. **Không có chuyên gia Hydro / khách** trong dự án; chủ dự án + AI tư vấn tự quyết, không chờ khách.
- Máy: Windows 11 + **GPU 6 GB** (RTX 2060). RF-DETR Small train được; SAM 3, Qwen3-VL-4B (NF4) chạy được.
- GPT (API) dùng được trên mọi bộ trong giai đoạn thử nghiệm (LineVue cho phép); ngân sách nhỏ (vài USD / thí nghiệm).
- Gold **không bao giờ train**; mọi thí nghiệm phải có README được chủ dự án duyệt trước khi chạy; cấu hình / ngưỡng khoá trước khi chấm, không chọn trên thước.

## 4. Dữ liệu
| Bộ | Nội dung (V0) | Dùng làm |
|---|---|---|
| **Hydro CableInspect-AD** | 3 cáp · 4.798 khung · **3.864 box** chuyên gia (chỉ box + góc, **không mask**, không luật chữ về cách vẽ) · cáp **ngang**, nền xanh, chụp gần · 1 sợi ≈ **33 px** | chuẩn lớp tham chiếu + train (khởi tạo model) |
| **LineVue** (khách) | 2.241 ảnh 1920 × 1080 trích từ ~17 video · cáp **dọc**, nền đất / cỏ / giá kim loại, có bu-lông / kẹp · **3 loại cáp**: A 4 sợi dẹt (1 sợi ≈ 64–74 px, TV 69) · B ~8 sợi tròn (≈ 56 px) · C cáp nhỏ (≈ 44 px); sợi xoắn ~12–16° | khách thật; nhãn do chủ dự án vẽ / duyệt |
- Vết LineVue **rất mảnh**: long scratch rộng trung vị **25 px** (≈ 0,3 sợi), dài 144 px (≈ 1,9 sợi); Hydro long scratch ≈ 3,3 × 24 sợi → cùng tên lớp nhưng quy mô khác ~10 lần.
- Cờ "good / anomaly" của khách không đáng tin (nhiều ảnh "good" có vết).

**Nhãn LineVue hiện có (chủ dự án vẽ / duyệt):**
| Tập | Ảnh / vết | Vai trò |
|---|---|---|
| pilot T11 | 25 ảnh / 82 vết (vẽ mù) | **học** (đã dùng train RF-DETR) |
| gold **E3** | 20 ảnh / 60 vết (crushed 26 · long scratch 24 · deposit 7 · welded 3) | **thước** — không train |
| **Q4** | 30 ảnh / 55 vết (vẽ mù) | **thước thứ 2** — không train |
| lô Stage 1 **L01** | 10 ảnh, nháp máy → người sửa | học |
| `_09` | 10 khung, chủ dự án chấm điểm mù (17 / 23 vết nháp trúng) | nghiệm thu một lần |
| 702 box GPT (438 LineVue + 264 Hydro) | chủ dự án gán **lớp** (không vẽ lại box) | khảo sát lớp |
Chia LineVue **theo video** (khoá); E3 / Q4 cùng lượt quay với pilot nhưng khác cụm khung.

## 5. Bộ lớp
- **7 lớp chuyên gia Hydro:** broken · welded · bent strand · long scratch · crushed · spaced strand · deposit. Hydro **không công bố định nghĩa lớp** (chỉ bảng S1 định nghĩa **mức** theo bề rộng sợi).
- Bộ lớp **linh động**; hai tầng (nhóm G1–G3 + lớp chi tiết) đã duyệt ở mức kế hoạch.
- Từ khảo sát 702 box, chủ dự án thêm **ứng viên**: **gouge-nick** (vết khoét / khía ngắn, chỉ thấy ở LineVue) · **abrasion (mòn bề mặt)**. Chưa thành lớp chính thức.
- Lớp **trùng với bộ**: gouge-nick chỉ có ở LineVue; broken / crushed / spaced / bent (trong 702 box) chỉ có ở Hydro.

## 6. Thước đo (hiện hành)
- **LineVue: số chính = P / R / F1 @ IoU 0,3** (vết mảnh — lệch nửa sợi ~10 px là trượt IoU 0,5); **kèm** IoU 0,5 + ghép tâm. **Hydro: IoU 0,5**, kèm 0,3. (QĐ 161, 07/11; số cũ trước đó ghi theo IoU 0,5.)
- Ghép 1–1 (Hungarian); vùng `bat_dinh` không tính.
- **Công người / ảnh** (ước theo thao tác): giữ · **kéo sửa** (đúng chỗ, sai hình) · **xoá** (box sai) · **vẽ thêm** (vết sót). Giờ thật do Kinectrics đo.
- Tiêu chí bàn giao **đề xuất** (chưa chốt): R tâm ≥ 0,90 · precision thật ≥ 0,60 · công người ≤ 50 % vẽ tay · lớp nhóm đúng ≥ 0,85.

## 7. Pipeline hiện tại (nháp Stage 1 — "pipeline v0")
1. **Dải cáp:** Qwen3-VL tìm vùng cáp → SAM 3 tô mask.
2. **GPT v2.3** (zero-shot, 1 lượt) tìm box vết trên dải cáp.
3. **RF-DETR Small 1 lớp**, khởi tạo từ model Hydro, học thêm 23 ảnh pilot LineVue (ô 512 px độ phân giải gốc dọc dải cáp).
4. **Gộp U2:** GPT ∪ RF-DETR (bỏ box lồng IoMin ≥ 0,5, GPT ưu tiên) · top 7 RF · giữ box có tâm trong dải cáp (giãn 8 px).
5. **Gộp vết dài** (QĐ 164, 07/11): box cùng trục, khe dọc trục cáp ≤ **0,5 bề rộng sợi** → 1 box (sợi đo theo video / loại cáp).
6. Người duyệt trên **CVAT** (giữ · kéo sửa · loại có lý do · thêm). Lớp do người gán.
- **Mask SAM 3 cho vết:** thử (EXP-030) **không đạt** → Stage 1 chỉ box. Gán lớp tự động: thử (EXP-029) **chưa kết luận** (lẫn crushed ↔ long scratch).
- Cổng "Good enough?" (ô J05): **YES có giới hạn** → đang chạy Stage 1.

## 8. Kết quả chính đã đo ở AutoLine (V0)
| Mảng | Kết quả |
|---|---|
| GPT tìm vùng (E1, prompt v2.2 / v2.3, IoU 0,5) | LineVue 25 ảnh: P 0,42 · R 0,10 (v2.2) / P 0,20 · R 0,26 (v2.3) · vết < 20 px gần như không thấy · Hydro: P 0,42 · R 0,30, spaced strand 7 / 122 → **dừng tối ưu prompt**; GPT = máy đề xuất, không phải detector chính |
| RF-DETR Hydro chạy thẳng LineVue | **hỏng**: 125 / 137 box ngoài cáp; trên cả ảnh bắn bu-lông / kẹp (deposit 442 / 444 box không trúng vết) |
| RF-DETR khởi tạo Hydro + học ~20 ảnh LineVue (out-of-fold, 1 lớp) | **R @ 0,3 0,56 · P 0,28** (COCO-init chỉ R 0,35) |
| Nháp U2 trên Q4 (30 ảnh, IoU 0,3, 3 seed) | chưa gộp: **P 0,113 · R 0,388** · thao tác 5,91 / ảnh (kéo 0,79 · **xoá 4,79** · vẽ thêm 0,33) → **+ gộp 0,5 sợi: P 0,148 · R 0,424 · thao tác 4,90 / ảnh (−17 %)** |
| Nháp U2 trên E3 (IoU 0,5) | 142 box: 23 khớp · 47 kéo sửa · 59 cần xoá · 11 bất định |
| Lô Stage 1 L01 (10 ảnh) | người: gán lớp 58 · kéo sửa 16 · **loại 10 (dirt 8 · background 1 · texture 1)** · vẽ thêm 3 · 19,7 phút |
| GPT gọi tên lớp | trên box chuyên gia Hydro: top-1 7 lớp **0,579** (prompt chọn thẳng; thuộc tính → luật 0,252). Trên LineVue tên GPT lẫn: "gouge" 68 box → chủ dự án gán long scratch 43 / gouge-nick 16; "scrape" → long scratch 40 / gouge-nick 24 |
| DINOv2 gán lớp (đóng băng) | Hydro (linear probe) 0,687; LineVue E3 / Q4 0,27–0,51 (≈ đối chứng hình học) → khó ở **nhãn / miền**; lọc tên GPT bằng DINOv2 đánh dấu 72 % box (không dùng được) |
| Mask SAM 3 trên Hydro (dự án trước, V2) | IoU từ box chuyên gia: welded 0,70 … long scratch 0,36–0,40 · spaced 0,28 |

## 9. Quyết định lớn còn hiệu lực
Chủ trương linh động — lưu đồ James là kế hoạch, không phải luật cấm (QĐ 107) · mục tiêu tự động hoá cao nhất, thước = công người (QĐ 119) · cold start = GPT zero-shot + người chốt; model Hydro chỉ là điểm khởi tạo (bộ FINAL QĐ 93) · nhãn LineVue v1.5 cũ khoá (QĐ 92) · gold không train; được gộp Hydro + LineVue để train, ghi nguồn (QĐ 89) · chia LineVue theo video (QĐ 153) · Stage 1 giữ box nháp, chưa mask (QĐ 148) · LineVue IoU 0,3 chính (QĐ 161) · gộp vết dài 0,5 sợi cho máy + người (QĐ 164) · ngưỡng hình học tính theo **bề rộng sợi**, không px cố định (QĐ 163).

## 10. Đang làm (2026-11-07)
- **Tăng precision / recall nháp** — kế hoạch ALN-RPT-032 (4 luồng: giảm FP thật · box đúng hình · thêm dữ liệu LineVue + train lại · thước công bằng).
- **Chuẩn lớp chung** (song song): thí nghiệm DINOv2 trên 702 box nhãn người (ALN-EXP-043) + đo lặp người gán (14/11) → chuẩn lớp v1.
- Kế hoạch bộ train chuẩn v1 (B1 chuẩn lớp → B2 duyệt nhãn 79 ảnh → B4 train lại) đã duyệt ở mức kế hoạch.

## 11. Cách trả lời mong muốn
- Trả lời theo **số câu** của phiếu; mỗi ý ghi **P0** (chặn) / **P1** (nên) / **P2** (tuỳ chọn) + **cách kiểm** (đo gì, trên tập nào).
- Tách rõ **số đã có** và **suy đoán**; nêu độ tin cậy; có nguồn (bài / bộ dữ liệu) thì ghi tên.
- Không lấy số của bộ này làm kỳ vọng cho bộ khác (Hydro ↔ LineVue) nếu không nêu lý do.
- Không đề xuất đổi luật / thước sau khi đã xem kết quả mà không nêu cách chống thiên lệch.
- Ưu tiên đề xuất **làm được với 1 người + GPU 6 GB**; cho giá trị cụ thể (số ảnh, ngưỡng, cỡ).

## Thuật ngữ
**Gold / thước** ảnh người vẽ chỉ để chấm, không train · **pilot** 25 ảnh LineVue đầu tiên (đã dùng học) · **E3 / Q4** hai thước LineVue · **nháp** box máy đưa người duyệt · **U2** gộp GPT ∪ RF-DETR · **kéo sửa** box đúng chỗ nhưng sai hình · **ghép tâm** box tính đúng khi tâm nằm trong vết · **dải cáp** vùng cáp trong ảnh (mask Qwen + SAM 3) · **sợi** dây con của cáp; "0,5 sợi" = nửa bề rộng một sợi · **out-of-fold** dự đoán trên ảnh không nằm trong phần train của lượt đó · **INCONCLUSIVE** chênh nhỏ hơn độ bất định.

## Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v2.0 | 2026-11-07 | Andy phiên 27 ("mỗi lần cần tư vấn ngoài hoặc đổi phiên GPT thì dùng 1 link tổng quan … cập nhật đến hiện nay kết quả thế nào"): viết lại theo hiện trạng 07/11 — mục đích giảm công người (QĐ 119) · nhãn LineVue hiện có (pilot · E3 · Q4 · L01 · 702 box) · 3 loại cáp + bề rộng sợi · pipeline v0 · kết quả đo AutoLine (E1, RF-DETR, Q4, L01, gọi tên, DINOv2) · thước IoU 0,3 (QĐ 161) · QĐ hiệu lực tới 164. Bỏ số LVL không còn dùng |
| v1.1 | 2026-11-01 | QĐ 57 (§5, §6, §7, §9, §10) |
| v1.0 | 2026-11-01 | Bản đầu (Andy #324): thay `CONS_CONTEXT_LINEVUE.md` v1.2 của LVL |
