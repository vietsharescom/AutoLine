# Andy 2026-11-03 — QĐ 112: trình tự thử nghiệm mới + duyệt ALN-EXP-025 (L-c ô phóng ×2)

Nguồn: chat phiên AutoLine 2026-11-03 (phiên 18, hàng đợi #903–#904). Lời Andy nguyên văn:

> **#903:** "trình tự chạy này thì thế nào — 1. E3 (rất cao) 2. So Hydro1 vs Hydro7 trên giờ người 3. L-c ×2 4. Các tối ưu nhỏ khác"
> **#904:** "sửa lại và approve" (sau góp ý của Claude; Andy đang xem README EXP-025 trong IDE)

Cách hiểu của Claude (không phải lời Andy):
1. **Trình tự (kế hoạch §00e v0.6):** làn Andy — **E3** vẽ tay 20 ảnh (gold, không train, bấm giờ = giờ vẽ tay) → **2a** chấm Hydro 1 lớp / Hydro 7 lớp / GPT trên gold (offline) → **2b** chỉ khi gần ngang: đo giờ sửa nháp trên lô ảnh **mới**, chia theo video, nhánh Hydro 1 / Hydro 7 / GPT. Làn GPU song song khi Andy vẽ: **L-c ×2** → **độ vững H-a / H-a1** (fold 4–5 + 2 seed). Cuối: tối ưu nhỏ (ALN-161 ảnh sạch, ALN-160 lỗi cấu trúc …).
2. **Duyệt README ALN-EXP-025 (L-c) v0.1 → v1.0 APPROVED** → viết `lc.py`, thử khô, chạy.
3. **Không** gồm: độ vững H-a / H-a1 (chưa có README → viết DRAFT, chờ duyệt) · bước 2b (README riêng).
