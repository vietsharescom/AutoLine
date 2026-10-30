# Andy 2026-10-30 — QĐ 26: seed · checkpoint / ngưỡng · vùng đệm · quản trị phép chia Hydro

Nguồn: chat phiên ALN 2026-10-30, lời Andy nguyên văn (giữ lỗi gõ):
- Tin #190: "Q1 Seed Q2 Checkpoint / Threshold Q3 Buffer Q4 Governance"
- **Tin #191 (quyết định): "đồng ý claude"** — trả lời câu Claude hỏi ngay trước: "Andy duyệt đủ cả 4 đề xuất trên (Q1 a · Q2 i rồi ii · Q3 · Q4)? Hay muốn sửa chỗ nào?"

Căn cứ: [ALN-CONS-010](../consultations/ALN-CONS-010_20261030_CONSULTATION_REPORT_CHIA_GOLD_HYDRO.md) §3 / §4 (tổng hợp Copilot · Grok · GPT trả lời phiếu CONS-009).

Nội dung 4 đề xuất Andy đồng ý (lời Claude, Tin #190 — không phải lời Andy):
1. **Seed:** khoá **1 phép chia chính** (so mọi mô hình trên cùng phép chia, so cặp được, tái lập được) + **2–3 seed phụ** chỉ để đo độ dao động điểm theo lớp, **không dùng để chọn mô hình**.
2. **Checkpoint / ngưỡng:** không bao giờ chọn trên fold đang chấm. **(i)** train 3 / chọn 1 / chấm 1 cho mọi thí nghiệm dò hướng; **(ii)** chọn trên phần tách trong 4 fold train rồi train lại trên cả 4 — chỉ cho cấu hình cuối.
3. **Vùng đệm:** bỏ đơn vị "±15 khung gốc"; dùng **thứ hạng ảnh đã trích**. EXP-012 đo 0 / ±1 / ±3 / ±5 ảnh (chi phí + tỉ lệ rò), không chọn cỡ; cỡ chốt sau Bước 2 (đo bằng mô hình). Không bỏ hẳn (REF-010: 22,5 % ảnh chấm có khung kề ở train). Vùng đệm là bộ lọc lúc train, không đổi gán cụm → fold → khoá phép chia trước, khoá vùng đệm sau.
4. **Quản trị:** tệp chia khoá sha256 + commit (ALN-028); mọi script train / chấm nhận đường dẫn tệp chia và kiểm hash, lệch thì dừng; nhật ký mọi lần đọc fold chấm; cách chia ẩu đo cỡ rò gắn `diagnostic_only`, không vào so mô hình; danh mục rò đầy đủ (ALN-046) trước khi khoá.

**Sửa (3) — Tin #193 / #195:**
- Tin #193: "theo hydro thì 30 fram / giay họ cón 10 f/s rồi nghĩa la đả giảm tôi nhớ"
- Claude Tin #194 (lời Claude): số khung gốc / 30 = thời gian, đồng nhất ở cả 18 video; đề xuất đơn vị vùng đệm = **thời gian (số khung gốc / 30 fps)** thay vì thứ hạng ảnh; EXP-012 đo cả 2 đơn vị để so; cỡ vẫn chốt sau Bước 2. "Andy có đồng ý sửa QĐ 26 (3) như vậy không?"
- **Tin #195 (quyết định): "ok"**

~~Chưa quyết trong tin này (CONS-010 §4 câu 3–4): REF-010 (a) mức lỗi chỉ báo phân bố hay làm mục tiêu cân bằng · duyệt viết README EXP-012.~~

**Bổ sung (5) (6) — Tin #202 / #203:**
- Claude Tin #202 (lời Claude): "Vẫn chờ Andy 2 câu: 1. Mức lỗi chỉ báo phân bố theo fold, không dùng làm mục tiêu cân bằng? 2. Làm ALN-046 (danh mục rò) trước rồi mới viết README EXP-012?"
- **Tin #203 (quyết định): "ok"**
5. **Mức lỗi (REF-010 a):** chỉ **báo phân bố mức theo fold**, không làm mục tiêu cân bằng khi chia.
6. **Thứ tự:** ALN-046 (danh mục rò đầy đủ) **trước**, rồi README EXP-012 (ALN-027) dùng danh mục đó.
