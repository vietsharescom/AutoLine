# Andy 2026-10-29 — phiên AutoLine: Y-12 cỡ ảnh (→ QĐ 14) · chia gold Hydro (→ QĐ 15) · commit đầu (PA-002) · kéo kế hoạch (Y-04)

Nguồn: chat phiên AutoLine 2026-10-29 (viết tại dự án, không chép), tin #34 — Andy trả lời 4 câu hỏi của Claude (nguyên văn câu hỏi → lựa chọn / lời Andy).
Đề xuất mà Andy chọn nằm trong `docs/records/Andy_Note/linevue.md` (ghi chú Andy, đổi nội dung trong ngày): bản phần Y-12 + bảng đa nhãn (Claude ALN đọc tin #27 / #28) và bản "kết hợp cả hai" (sha256 `9f4944e37a9bb8c3c9d6da4d18f19ffd89f413541eb00d9fec39696bdd572797`, 2.771 B, đọc tin #34). Nội dung được chọn chép tóm ở dưới để không phụ thuộc tệp ghi chú.

## Lời Andy
- "Y-12 — chuẩn hoá cỡ ảnh trước khi đưa vào model (sợi Hydro 36–38 px, LineVue 72–78 px). Chọn cách nào?" → **"Tạm ~75 px + chốt bằng EXP (Recommended)"**
- "Chia gold Hydro (193 vết, 236 cặp vết-lớp; một vết có thể nhiều lớp): duyệt hướng này cho FID (a)?" → **"chia kết họp cả hai D:\AutoLine\docs\records\Andy_Note\linevue.md"**
- "PA-002 — commit đầu repo AutoLine (~125 tệp, test xanh; data / models ngoài git; không push)?" → **"Commit ngay (Recommended)"**
- "Y-04 — thay kế hoạch cũ trong configs/pipeline_map.yaml bằng kế hoạch bàn giao v1.3 §8 (thêm F0 6 FID, A3 theo 48 module PL-A), commit riêng?" → **"Đồng ý kéo vào (Recommended)"**

## Nội dung được chọn (tóm từ linevue.md)
- **Y-12 (1) + (2):** mặc định tạm chuẩn hoá theo sợi ≈ 75 px (cỡ LineVue: LineVue ×~1, Hydro ×~2); chốt bằng thí nghiệm A 48 px vs C ~75 px trong FID (c) trên bộ kiểm LineVue vẽ mới (recall vết nhỏ + R@10, luật thắng ghi trước); **luật cứng: train và chạy thật cùng tỉ lệ** (FID (c) + (e)).
- **Chia gold "kết hợp cả hai":** (1) tách **holdout ~15 % vết** (~29 vết / ~35 cặp) **trước mọi thí nghiệm**, phân tầng đa nhãn, khoá sha256 (CS-009) · (2) phần còn lại (~164 vết) **k-fold theo vết** (ví dụ 5) — mỗi vết được chấm đúng một lần · (3) chọn cấu hình ghi trước hoặc bằng validation nhỏ trong mỗi lượt, không chọn trên phần chấm · (4) giữ / bỏ model = trung bình các phần chấm k-fold, có sổ lượt đọc · (5) bàn giao chạy holdout một lần, chỉ báo chỉ số chung 7 lớp. Chia theo **vết nguyên khối** (không ép 1 lớp), báo cả 2 đơn vị (vết / cặp vết-lớp). Ước (V3): bent / welded / long scratch vẫn < 30 vết qua k-fold → "chưa đủ kết luận" tới khi thêm vết thật. k-fold tốn GPU ~k lần → làm sau N1.

## Cách hiểu của Claude (không phải lời Andy)
- QĐ 14 = Y-12 · QĐ 15 = chia gold. "Tách holdout ngay" = **việc đầu tiên của FID (a)**, trước mọi thí nghiệm; vẫn theo trình tự ISO (FID (a) APPROVED rồi mới chạy code chia — AIMS §3).
- Đổi yêu cầu SRS-CS-002 / S2-004 (từ 3 phần cố định sang holdout + k-fold) → SRS v1.3 DRAFT.
- PA-002: commit đầu không push · Y-04: commit riêng sau commit đầu.
