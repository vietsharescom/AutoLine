# Andy 2026-11-01 — QĐ 78: chốt tiêu chí N1 (ALN-EXP-017 §6 câu 1–5) trước khi chạy

Nguồn: chat phiên AutoLine 2026-11-01 (phiên 11, hàng đợi #499, sau Andy "ALN-119 (viết README N1)."). Andy trả lời hộp hỏi 4 câu của Claude; **nguyên văn lựa chọn Andy bấm**:
1. δ: **"0,10 (Recommended)"**
2. Độ phủ: **"60 % (Recommended)"**
3. Mẫu: **"Toàn bộ 236 (Recommended)"**
4. Nhánh: **"M1 3 lượt, không khám phá (Recommended)"**

Cách hiểu của Claude (không phải lời Andy), ghi vào [README ALN-EXP-017](../../../experiments/ALN-EXP-017_20261101_N1_GOI_TEN_HYDRO/README.md) §2.3 / §6:
- **δ = 0,10**: mức cải thiện thực tế tối thiểu của Δ top-1 macro (M2 − M1), so ước lượng điểm (FID-000 §3.10).
- **c_min = 60 %**: độ phủ M2 tối thiểu (% đơn vị M2 ra `suggested`).
- **Mẫu chỉ số chính = toàn bộ 236 đơn vị (nhóm vết, lớp)**; báo tách đã xem / không xem khi đặt luật; 141 đơn vị không xem = số phụ.
- **M1 cũng 3 lượt + đa số ≥ 2 / 3** (không đa số → `uncertain` `phieu_lech`); vòng này **không** chạy M1b, anchor; M0 + M3a / M3b (0 lượt gọi thêm) vẫn báo khám phá.
- Câu 6 (model GPT + đường gọi API + trần USD) **chưa trả lời** → README vẫn DRAFT; chưa viết `config.yaml` / `n1.py`.
