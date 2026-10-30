# Andy 2026-10-30 — QĐ 25: bỏ holdout Hydro (phương án B), giữ holdout khách (gold LineVue)

Nguồn: chat phiên ALN 2026-10-30, lời Andy nguyên văn (giữ lỗi gõ):
- Tin #178: "TRONG BẢNG DATASET HIỆN VẪN CÓ HOLD OUT TRONG KHI ĐÃ THỐNG NHẤT BỎ RỒI?"
- Tin #179: "TÔI CHỈ REMIND TRONG TƯ VẤN TRƯỚC GPT CÓ ĐỀ CẬP BỌ HOLDOUT" (→ Claude đã ghi nhầm thành quyết định ở Tin #178 rồi hoàn tác — CA-004)
- Tin #180: "HOLD OUT CÓ 2 PHẦN CHỈ BỎ 1 PHẦN"
- Tin #181: "Ý TƯ VẤN GPT LÀ BÒ HOLDOUT NÀO VÌ SAO"
- Tin #182: "VẬY THÌ TRONG FILE DATA NÀY HOLDOUT NÀY CÓ ĐỀ KHÔNG? ĐÂY LÀ HOLDOUT HYDRO" (ảnh sheet 3_Hydro_theo_lop, khoanh cột Holdout 20 % / Còn lại sau holdout)
- **Tin #183 (quyết định): "TÔI ĐỒNG Ý THEO TƯ VẤN. DATASET ĐÃ ÍT MÀ HOLDOUT GIỮ KHG CÓ Ý NGHĨA"**

Căn cứ tư vấn (V1): ALN-CONS-009 Q1 — GPT: "B — Không giữ Hydro holdout riêng; dùng grouped 5-fold trên toàn bộ 193 groups"; "Customer LineVue GOLD là tập nghiệm thu riêng"; holdout 20 % = 39 nhóm, 6 / 7 lớp còn 3–7 nhóm (bản GPT.md @452c48d). Grok chọn B; Copilot phản đối 20 %. Claude đề xuất B.

Cách hiểu của Claude (không phải lời Andy):
1. **Hydro: không tách holdout.** Cả 193 nhóm (114 cụm chung khung) vào 5-fold theo cụm, mỗi nhóm chấm đúng 1 lần (phương án B). Thay **QĐ 22 B2** và phần (1) của **QĐ 15**.
2. **Holdout khách giữ nguyên:** gold LineVue (video riêng, ứng viên `new_inspection_09` + `new_inspection_14`) là cổng nghiệm thu và bộ test độc lập cuối (SRS-CS-009).
3. Chặn rủi ro của B (GPT): ghi mọi lần chạy, tách tập chọn cấu hình khỏi phần chấm, không coi k-fold là test độc lập. Còn mở ở ALN-026 / 027: tập hiệu chỉnh · vùng đệm · khung sạch · seed · đề nghị (a).
