# ALN-EXP-123 — RAG ví dụ đã xác nhận cho vết nhỏ / dài mảnh (elongated) LineVue: gọi lớp có / không RAG (Qwen local trước, GPT sau khi Andy duyệt tiền)
ID: ALN-EXP-123 | Version: v0.1 | Status: DRAFT — chờ Andy duyệt (QĐ 109) | Date: 2026-11-15
Truy vết: SRS-KT-004, SRS-KT-005, SRS-KT-006, SRS-S1-005 · lưu đồ kiến trúc v1.4 ô 15 → 16 / 17 (ô **15a RAG** đề xuất, chưa vẽ) · [ALN-RPT-047 §3c / §3d](../../docs/records/reports/ALN-RPT-047_20261115_RA_CHEO_KIEN_TRUC_ISO_QD319/README.md) (kiểm kê RAG) · [EXP-118](../ALN-EXP-118_20261114_CONG_LOP_3_LOP/README.md) (kho 345 box, cổng logistic 0,68) · [EXP-121](../ALN-EXP-121_20261114_GOI_LOP_ZERO_SHOT_CLASS_CARD/README.md) (Qwen + class card, DRAFT) · QĐ 317 (Qwen chỉ gọi lớp trên box) · QĐ 318 (GPT trước mắt, hỏi trước khi tiêu tiền) · QĐ 324 (chuẩn = cây lớp + đặc tả; Hydro = mẫu) | Bước pipeline: 2 → 8 (Define class / gọi tên)
Owner: Andy Phan | Author: Claude | Dự án: AutoLine | Phần nặng: `runs/ALN-EXP-123/` | Train: KHÔNG (DINOv2 đóng băng chỉ để tìm ví dụ) | Chi phí: Bước 0–1 **0 USD** (Qwen3-VL local RTX 2060) · Bước 2 GPT **chỉ chạy khi Andy duyệt số USD riêng**

---

## 0. Vì sao (Andy Tin #1690 / #1692)
- Andy: *"rag quan trọng cho vết nhỏ elongated. đã từng thử nghiệm"* · *"cho tôi biết rag thử lại tập trung vào đâu … tạo cho tôi exp"*.
- Kiểm kê (RPT-047 §3c / §3d): RAG đã thử 6 dạng nhưng **chưa dạng nào đo riêng vết nhỏ / dài mảnh**; vận hành hiện **0 RAG**. Bằng chứng hợp lệ duy nhất về "RAG ảnh → VLM": nhóm khác trên Hydro (TOP_K = 1) — precision ↑ 0,530 → 0,586, báo nhầm khung lành 0,071 → 0,000, nhưng recall ↓ 0,512 → 0,443, F1 không tăng. Số "Anchor Bank 112 ảnh / 679 box" Copilot nêu là số LVL sai + nhãn v1.5 khoá QĐ 92 → **không dùng**.
- Copilot (`Andy_Note/COPILOT.md`, 15/11): không làm lại RAG Hydro / kNN; thử mới **"RAG-ELONGATED"** trên LineVue với Zero-shot · Class Card · Class Card + RAG. Claude nhận ý này, sửa 2 điểm: (a) **không** có nhánh KEEP / REJECT (QĐ 311 / 316) — chỉ gọi lớp; (b) phải so với **cổng hiện hành logistic DINOv2 + đặc tính (0,68)**, RAG chỉ đáng thêm khi mang **thông tin mới**.

## 1. Câu hỏi (tập trung — không khảo sát lại RAG từ đầu)
**Q1 (chính):** trên các vết **dài mảnh** LineVue, cho VLM xem **3 ví dụ đã người xác nhận giống nhất** (lấy từ video khác) có gọi lớp đúng hơn so với chỉ đưa định nghĩa (class card) không — đặc biệt nhầm **scratch ↔ abrasion**?
**Q2:** cái giá: RAG có làm **tăng `uncertain` / giảm recall scratch** (như R1 Hydro) hay làm tụt kết quả trên vết **không** dài mảnh không?
**Q3:** RAG có hơn **cổng hiện hành** (logistic trên DINOv2 + đặc tính, EXP-118 C3) trên nhóm dài mảnh không — tức có cho thông tin mới?
**Q4 (phụ):** kho ví dụ chỉ LineVue (L) vs LineVue + vết dài Hydro (LH, QĐ 324 vai "mẫu") — Hydro có giúp hay gây nhiễu?
**Không hỏi ở EXP này:** RAG cho **tìm vết** (GPT Discovery trên cả ảnh) — làm sau nếu Q1 có tín hiệu (EXP riêng); chạy lại RAG Hydro; kNN làm bộ phân loại chính.

## 2. Dữ liệu
- **Tập hỏi:** 345 box EXP-118 (gốc 223 + vòng 1–3; nhãn Andy: scratch / abrasion / deposit), 17+ video LineVue. ⛔ Không E3 · không `_09` / `_14` · không nhãn LineVue v1.5.
- **Nhóm "dài mảnh" (khoá trước, đo bằng máy):** dài ≥ 1,5 sợi · dài / rộng ≥ 3 · rộng ≤ 1 sợi (đơn vị sợi theo `soi_px.json` EXP-044). Đo sơ bộ trên 223 box gốc (**V0** — Claude chạy `cong_lop.tap()` EXP-118, 15/11, theo hình học box): **33 box dài mảnh** (scratch 22 · abrasion 8 · deposit 3) trên **11 video**; còn lại 190. Bước 0 đếm lại trên đủ 345 box và thêm cách đo **theo vết pixel** (L_tb / coh REF-018 V3) để bắt vết **xiên** mà box không mảnh — báo cả hai, chọn 1 làm chính **trước** khi chạy Bước 1.
- **Kho ví dụ:** chính 345 box đó, **mỗi box hỏi chỉ được lấy ví dụ từ video khác** (bỏ-1-video). Nhánh LH thêm crop **long scratch Hydro** (nhãn chuyên gia — QĐ 324 vai "mẫu").
- **Mẫu âm** (đo báo nhầm): ô Andy đã chấm **không lỗi** (EXP-072 / tấm mở rộng / QĐ 307 nhóm "không vẽ") + ảnh âm REF-018 V3 Phần A. Bước 0 đếm; **< 30 mẫu → phần báo nhầm ghi INCONCLUSIVE**, không bịa thêm.

## 3. Cách làm (khoá trước khi chạy)
**Bước 0 — dựng tập (0 USD, không gọi VLM):** khoá danh sách box + nhóm (dài mảnh / khác) + kho ví dụ + mẫu âm, ghi sha; đếm n từng ô (lớp × nhóm). Nếu nhóm dài mảnh < 30 box → báo Andy trước khi chạy tiếp (kết quả chỉ là tín hiệu).
**Truy xuất ví dụ (RAG):** crop box + vành 0,5 sợi → DINOv2-small (đóng băng) → cosine → lấy **K = 3** ví dụ gần nhất ở **video khác**, **cân lớp** (không ép cùng lớp với dự đoán — tránh "RAG xác nhận ý sai"), kèm nhãn + 1 dòng đặc tính đo (dài / rộng theo sợi). So thêm **K = 1** để lặp lại rủi ro R1.
**Prompt:** định nghĩa lớp nguyên văn class card REF-017 + định nghĩa âm REF-018 V3 Phần A (như EXP-121) → JSON `{lop: scratch|abrasion|deposit|uncertain, tin}`; nhiệt độ 0; 1 lượt; khoá sha prompt.
**Bước 1 — Qwen3-VL local (0 USD):**
| Nhánh | Đầu vào | Ghi chú |
|---|---|---|
| **Q-card** | crop + class card | = Q4z của EXP-121 (dùng chung kết quả nếu EXP-121 đã chạy cùng prompt) |
| **Q-rag3-L** | crop + card + 3 ví dụ (kho LineVue) | nhánh chính |
| **Q-rag1-L** | crop + card + 1 ví dụ | kiểm rủi ro TOP_K = 1 |
| **Q-rag3-LH** | crop + card + 3 ví dụ (kho LineVue + Hydro) | Q4 |
**Đối chứng không VLM (đã có, chấm lại cùng tập):** **D** logistic DINOv2 + đặc tính (EXP-118 C3) · **K** DINOv2-kNN (C1) · luôn đoán scratch.
**Bước 2 — GPT (CHỈ khi Andy duyệt USD):** chạy **G-card** và **G-rag3-L** trên nhóm dài mảnh + mẫu ngẫu nhiên 60 box nhóm khác. Trước khi chạy: thử 5 box đo token thật → ước USD cả bước (giá hiện hành của model trong `configs/vlm_gateway.yaml` khi FID-026 code xong) → Andy duyệt con số. Trần đề xuất: **2 USD**; vượt → dừng.
Ghi giây / box mọi nhánh.

## 4. Đánh giá · tiêu chí (ghi trước — Andy duyệt)
Chỉ số: macro-F1 · P / R / F1 từng lớp · **nhầm scratch ↔ abrasion** · tỉ lệ `uncertain` · báo nhầm trên mẫu âm · **tách riêng nhóm dài mảnh** · giây / box · KTC 95 % bootstrap theo video.
- **ĐẠT (RAG có giá trị cho vết dài mảnh):** trên nhóm dài mảnh, nhánh RAG tốt nhất có macro-F1 ≥ Q-card **+ 0,10** **và** recall scratch dài mảnh không giảm **và** `uncertain` tăng ≤ 10 điểm **và** trên nhóm khác macro-F1 không giảm quá 0,02 → đề xuất vẽ **ô 15a RAG** (phiếu trong Decision Policy, tính chung 1 phiếu với bộ gọi lớp DINOv2 vì cùng kho K0).
  - Nếu thêm điều kiện ≥ **D + 0,05** trên nhóm dài mảnh → RAG cho **thông tin mới** so với cổng hiện hành.
- **MỘT PHẦN:** hơn Q-card nhưng < 0,10, hoặc chỉ tăng precision / giảm báo nhầm mà recall giảm (lặp R1) → ghi "RAG giảm báo nhầm, không tăng nhận đúng"; không đưa vào pipeline.
- **KHÔNG ĐẠT:** không hơn Q-card, hoặc thua D rõ (< D − 0,05) → đóng hướng RAG ảnh cho gọi lớp vết dài mảnh trên LineVue; giữ RAG cho người (ảnh mẫu Class Card).
- n nhóm dài mảnh < 30 → mọi kết luận ghi **"tín hiệu, chưa đủ để kết luận"** (SRS-CS-010).

## 5. Đầu ra
`runs/ALN-EXP-123/{tap.json, kho_vi_du.json, ket_qua.json}` · `figs/f1_theo_nhanh_nhom.png` · `figs/nham_scratch_abrasion.png` · 8 cặp ví dụ (box hỏi + 3 ví dụ RAG) đúng / sai · prompt + sha · test `tests/test_exp123.py` (ví dụ RAG không cùng video box hỏi · không ảnh E3 / `_09` / `_14` · không nhãn v1.5 · chấm khớp EXP-118 cho nhánh D).

## 6. Rủi ro / giới hạn
- **Cỡ mẫu nhỏ** (33 box dài mảnh / 223 gốc; abrasion 8, deposit 3) → KTC rộng; vòng 1–3 thiên deposit / abrasion (máy chọn ứng viên) → không phải phân bố tự nhiên.
- Box Andy là box người vẽ: vết xiên có box không mảnh → cần cách đo theo vết pixel ở Bước 0.
- RAG và bộ gọi lớp DINOv2 cùng dùng kho K0 → **không độc lập**; Decision Policy tính 1 phiếu (FID-026 §3.4).
- VRAM 6 GB: Qwen3-VL-4B + 4 ảnh có thể thiếu → hạ 2B hoặc ghép ảnh mẫu thành 1 tấm (ghi lệch).
- EXP-121 ghi "GPT không chạy (QĐ 201)" — nay QĐ 318 cho GPT khi Andy duyệt tiền; EXP-121 cần cập nhật câu đó khi duyệt.

## 7. Thứ tự đề xuất
Andy duyệt README này (+ EXP-121 nếu muốn chạy chung, vì nhánh Q-card trùng Q4z) → Claude chạy **Bước 0 + Bước 1** ngay (local, 0 USD) → báo cáo + sổ cái cùng lượt → nếu Bước 1 ĐẠT / MỘT PHẦN, trình **ước USD Bước 2** để Andy quyết.

## Lịch sử
| Version | Ngày | Thay đổi |
|---|---|---|
| v0.1 DRAFT | 2026-11-15 | Tạo (Andy Tin #1690 / #1692; ý Copilot `Andy_Note/COPILOT.md` 15/11 — RAG-ELONGATED, sửa 2 điểm) |
