# Andy 2026-11-04 — QĐ 126: lô quyết định EXP-032 bước 4 = 30 ảnh kho chưa xem (phương án C)

Nguồn: chat phiên AutoLine 2026-11-04 (phiên 20). Lời Andy nguyên văn: **"c"** — chọn phương án C trong 3 phương án Claude nêu sau CA-030 (A gỡ cách ly `old_old_defect_folder` · B mở một phần `_09` / `_14` · **C 30–40 ảnh từ kho chưa xem, cụm khung khác hẳn pilot / E3**, ghi `deployment-shift unverified`).

**Nội dung QĐ 126:**
1. Lô quyết định bước 4 = **30 ảnh** chọn bằng `experiments/ALN-EXP-032_20261104_TANG_PRECISION_NHAP/chon_lo_moi.py` (seed 20261104): kho LineVue chưa xem, loại `_09` / `_14` / nguồn cách ly, loại mọi cụm khung (gap 30) có ảnh pilot / E2 / E3, loại ảnh gần trùng (dHash ≤ 20); chia theo 13 lượt quay, tối đa 1 ảnh / cụm (12 anomaly · 18 good). Danh sách khoá `runs/ALN-EXP-032/lo_quyet_dinh.json` sha `6c8739bc…`.
2. Andy **vẽ mù** trên CVAT local (project 13 · task 52 · job 52), không đề xuất máy, trước khi xem dự đoán.
3. Giới hạn ghi mọi báo cáo: cùng lượt quay với pilot / E3 (khác cụm khung) → **không độc lập theo video**, `deployment-shift unverified`.
4. Lô này **không train** trước khi chấm bước 4 xong; sau đó có vào Stage 1 / train hay không — Andy quyết.
5. Đóng **CA-030** (không dùng nguồn cách ly).
