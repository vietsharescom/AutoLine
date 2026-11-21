# QĐ 406 — Vai của technical spec giai đoạn 1: GỌI TÊN box là chính · gợi ý box (cờ) là phụ · A2 cho xước (Andy, phiên 71, 2026-11-21)

Nguyên văn Andy:
> *"spec chỉ hỗ trợ chứ không phân loại. tôi nhìn hình spec công đoạn cuối giống như là lọc bỏ hết các kết quả trước phải không"* (Tin #2807)
> *"như vậy kết qua thử nghiệm cho bảng spec technical là có hiều quả . nhưng chỉ có thể áp vào gọi tên là tốt nhật và một ít gợi ý cho box. đặc biệt là A2 vế scratch"* (Tin #2820)
> *"viêt kết luận vào technical spec và báo cáo cập nhật final trước khi thử nghiệm"* (Tin #2821)

## Quyết định
1. Technical spec **có hiệu quả**; dùng tốt nhất để **GỌI TÊN box** — bằng **17 chỉ tiêu đo** (Sổ V3, đo trong box so vành nền) đưa vào **bộ phân loại học từ nhãn Andy** (EXP-138 C2: macro-F1 0,699 · hơn GPT ≈ +0,2 trên cùng 216 box). Spec là **đầu vào** cho bộ gọi tên, không tự quyết tên bằng ngưỡng.
2. **Gợi ý box = phụ, ít:** 4 cờ `defect_spec` (A2 · DĐ · NL · XN) chỉ **gắn cờ / xếp thứ tự xem** — đặt sau detect (GPT + RF), trước SAM 3 và người. **Không lọc, không xếp hạng thay box, không gán lớp** (Tin #2807: bản xếp hạng = lọc bỏ, 53 → 31 vết).
3. **A2 (vệt sáng mảnh liền, `LONG_SCRATCH.vet_sang_manh_lien`) = cờ chính cho xước (scratch)** — giữ QĐ 404.

## Bằng chứng (phiên 71, 0 USD, chỉ LineVue — `scripts/hinh_gpt_rf_spec_10_mau.py`)
- 25 ảnh anomaly có nhãn Andy (13 pilot RF kiểm chéo + 12 Q4 warm start), 85 vết, IoU ≥ 0,3: chỉ GPT 23 · chỉ RF top-7 44 · **GPT + RF 53** · + spec xếp hạng 31 · + spec chỉ cờ 53.
- Cờ trên 267 box GPT + RF: có cờ đúng 38 / 115 (0,33) · không cờ 25 / 152 (0,16) · chỉ RF: có cờ 0,43 ↔ không cờ 0,16 · theo cờ: XN 0,54 · A2 0,38 · NL 0,30 · DĐ 0,22 · 22 / 53 vết chỉ có box không cờ → không được lọc.
- EXPLORATORY (25 ảnh, 1 người gán nhãn; gọi tên đo trên box Andy / GPT vẽ, chưa trên box RF).

## Không thuộc QĐ này (Claude đề xuất, chưa quyết)
- Nâng XN từ "tham khảo" (QĐ 402) dựa trên số 0,54.
- Gộp Sổ V3 (17 chỉ tiêu) và `defect_spec` (ngưỡng 4 cờ) về một nguồn.

## Ghi vào
`configs/ref018_v3/defect_spec.yaml` v0.18 `vai_spec_qd406` · ALN-RPT-053 v1.5 §5d · ĐỌC NHANH · §6 · §7 · §8.
