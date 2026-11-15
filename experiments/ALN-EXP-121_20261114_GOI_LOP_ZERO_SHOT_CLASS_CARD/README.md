# ALN-EXP-121 — Ô 1 "Define class" chạy thật: gọi lớp zero-shot / few-shot bằng class card + prompt (Qwen3-VL local) so với cổng DINOv2
ID: ALN-EXP-121 | Version: v0.1 | Status: DRAFT — chờ Andy duyệt (QĐ 109) | Date: 2026-11-14
Truy vết: SRS-CS-001, SRS-S1-005 · slide 1 James bước 1 (J01 "Define class: type · anchors · prompts") · [ALN-REF-017 Class Card LineVue v0.2](../../docs/records/references/ALN-REF-017_20261108_CLASS_CARD_LINEVUE_V0.md) (APPROVED QĐ 175) · FID-014 v1.7 DONE (khai báo lớp) · [EXP-017](../ALN-EXP-017_20261101_N1_GOI_TEN_HYDRO/README.md) (GPT M1 chọn lớp Hydro top-1 macro 0,579) · [EXP-118](../ALN-EXP-118_20261114_CONG_LOP_3_LOP/README.md) §13 (DINOv2 logistic 345 box: accuracy 0,739 · macro-F1 0,677) · QĐ 88 (dừng cải thiện GPT) · QĐ 201 (không tốn tiền GPT) | Bước pipeline: 2 → 8
Owner: Andy Phan | Author: Claude | Phần nặng: `runs/ALN-EXP-121/` | Train: KHÔNG | Chi phí: 0 USD — Qwen3-VL chạy **local** RTX 2060 (`models/qwen3vl_4b`, `models/qwen3vl_2b`), không gọi GPT

---

## 0. Vì sao
Andy Tin #1587: *"ngay từ ô đầu 'define classes' dùng prompt và class card và zero-shot GPT hay Qwen… nhưng tôi chưa thấy triển khai?"*
Hiện trạng (V0):
- Đã làm trên **Hydro**: EXP-017 GPT chọn 1 trong 7 lớp theo card (M1) top-1 macro **0,579**; EXP-039 GPT gọi tên mở → không dùng điền lớp. Sau đó QĐ 88 dừng nhánh GPT, QĐ 201 cấm tốn tiền GPT.
- **LineVue:** class card REF-017 v0.2 đã duyệt nhưng **chưa máy nào dùng nó để gọi lớp**; cổng lớp hiện hành (QĐ 304 / 306) = DINOv2 học từ nhãn Andy, không dùng prompt / card. **Qwen local chưa từng thử gọi lớp** (chỉ dùng tìm dải cáp; Qwen tìm vết đã thất bại — bài học CONS-039 Q10).
→ Ô 1 của James chưa chạy thật trên LineVue. EXP này đo nó với chi phí 0.

## 1. Câu hỏi
Trên 345 box LineVue Andy đã chấm (scratch / deposit / abrasion — EXP-118), Qwen3-VL local + class card REF-017 gọi đúng lớp đến đâu — **zero-shot** và **few-shot (3 ảnh mẫu / lớp)** — so với cổng DINOv2 (0,74 / 0,68)? Có giúp lớp yếu **abrasion** (F1 0,49) không?

## 2. Dữ liệu
345 box EXP-118 (gốc 223 + vòng 1–3; nhãn Andy) · cắt box + lề 0,5 sợi, thang người 35 px / sợi (QĐ 300). ⛔ Không E3 · không `_09` / `_14` · không nhãn LineVue v1.5. Ảnh mẫu few-shot lấy từ **video khác** video của box đang hỏi (bỏ-1-video).

## 3. Cách làm (khoá trước)
1. Prompt = định nghĩa 3 lớp lấy **nguyên văn** REF-017 v0.2 (+ mô tả Andy EXP-118 §10–§12: abrasion "sáng mòn bề mặt, mòn dọc hai mép cáp" · deposit "overheat mảng lớn hướng xoắn dây") → trả JSON `{lop: scratch|deposit|abrasion|uncertain, tin: 0–1}`. Khoá sha prompt.
2. Nhánh: **Q4z** Qwen3-VL-4B zero-shot · **Q4f** Qwen3-VL-4B + 3 ảnh mẫu / lớp · **Q2z** Qwen3-VL-2B zero-shot (rẻ hơn) · 1 lượt, nhiệt độ 0.
3. Đối chứng cùng 345 box: **D** DINOv2 logistic (EXP-118 §13) · luôn đoán scratch.
4. Thử kết hợp (khám phá, báo riêng): D + Qwen phiếu khi D tin thấp.
5. Ghi giây / box (GPU) để biết chạy được trong pipeline không.

## 4. Đánh giá · tiêu chí (ghi trước — Andy duyệt)
accuracy · macro-F1 · P / R / F1 từng lớp · ma trận nhầm · `uncertain` tính sai · KTC 95 % bootstrap theo video.
- **ĐẠT:** nhánh Qwen tốt nhất macro-F1 ≥ D + 0,05 **hoặc** F1 abrasion ≥ 0,60 → đề xuất đưa vào cổng lớp (phiếu thứ 2).
- **MỘT PHẦN:** ngang D (± 0,05) → giữ làm phiếu phụ cho box D tin thấp nếu kết hợp tăng.
- **KHÔNG ĐẠT:** < D − 0,05 → ghi rõ ô 1 James đã thử trên LineVue với VLM local, giữ cổng DINOv2; card vẫn dùng cho người gán + chuẩn vẽ.

## 5. Đầu ra
`runs/ALN-EXP-121/ket_qua.json` · `figs/f1_theo_nhanh.png` · `figs/nham_qwen.png` · 8 box ví dụ Qwen đúng / sai · prompt + sha · test `tests/test_exp121.py` (đọc JSON, bỏ-1-video ảnh mẫu, chấm khớp EXP-118).

## 6. Rủi ro / giới hạn
- RTX 2060 6 GB: Qwen3-VL-4B có thể thiếu VRAM khi few-shot nhiều ảnh → hạ 2B hoặc ít mẫu (ghi lệch).
- Nhãn 345 box do máy chọn ứng viên (vòng 1–3 thiên deposit / abrasion) → không phải phân bố tự nhiên.
- GPT không chạy (QĐ 201); nếu Andy muốn so GPT cần QĐ tiêu tiền riêng.

## Lịch sử
| Version | Ngày | Thay đổi |
|---|---|---|
| v0.1 DRAFT | 2026-11-14 | Tạo (Andy Tin #1587) |
