# Andy 2026-11-07 — QĐ 164: khe gộp vết dài = 0,5 bề rộng sợi cho máy (hậu xử lý nháp) và người vẽ (QĐ 133 Q1)

Nguồn: chat phiên AutoLine 27 (giờ Andy UTC−5, 07/11), hàng đợi phiên 27 #30–#32.

Bối cảnh: [ALN-EXP-044](../../../experiments/ALN-EXP-044_20261107_BE_RONG_SOI_LUAT_GOP_VET_DAI/README.md) v1.0 DONE — gộp 0,5 sợi trên Q4: thao tác người 5,91 → 4,90 / ảnh, P@0,3 +0,035, R@0,3 +0,036. Andy hỏi vì sao 0,5 → Claude: mức tốt nhất trong lưới 5 mức, chưa khảo sát phân bố khe → Andy: *"Giữ kết quả hiện tại: 0.5 strand"*. Claude hỏi: dùng 0,5 sợi cho cả máy (pipeline v0) lẫn người vẽ (sửa QĐ 133 Q1 "≤ 1 sợi" → "≤ 0,5 sợi")?

Lời Andy (nguyên văn): **"duyệt. và hỏi Khi nào 0.5 strand mới đi vào model?"**

**Nội dung QĐ 164:**
1. **Máy:** nháp Stage 1 thêm bước gộp vết dài sau lọc dải cáp — box cùng trục (chồng ngang ≥ 50 %), khe dọc trục cáp ≤ **0,5 × bề rộng sợi** → 1 box. Bề rộng sợi: bảng video EXP-044 (khoá sha `1f26bfb6…`) → đo trên ảnh → loại cáp theo bề rộng dải (A 69,3 · B 56 · C 43,6 px). `configs/stage1_nhap.yaml` khối `gop_vet_dai` (sha cấu hình mới → áp từ lô Stage 1 kế tiếp; lô cũ giữ nguyên).
2. **Người vẽ:** QĐ 133 Q1 (FID-014 §3.14) đổi **"≤ 1 bề rộng sợi" → "≤ 0,5 bề rộng sợi"**.
3. Bảng sợi theo loại cáp vào hồ sơ khách LineVue (dùng chung cho máy và người).
