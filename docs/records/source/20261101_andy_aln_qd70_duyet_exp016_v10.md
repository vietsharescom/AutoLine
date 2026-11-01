# Andy 2026-11-01 — QĐ 70: duyệt ALN-EXP-016 v0.4 → APPROVED (v1.0, khoá) — chạy chính thức

Nguồn: chat phiên AutoLine 2026-11-01 (phiên 10, hàng đợi #437–#441).
- Andy #438: **"phân bố vị trí của 120 frame/cáp; số video thực tham gia đo; kiểm tay thêm khoảng 10–20 frame."**
- Andy #439 (đồng ý 3 điểm Q2 Claude đề xuất): **"Andy đồng ý cả 3 thì tôi đưa vào v0.4 và xin duyệt APPROVED để chạy chính thức."**
- Andy #441: **"ok Andy duyệt README EXP-016 v0.4 → APPROVED"**

Cách hiểu của Claude (không phải lời Andy):
1. README EXP-016 v0.4 (M1 = tỉ lệ sợi / bề ngang cáp · khoảng chu kỳ theo khung · Q2 đọc thước, đọc mù, vướng vết → khung dự phòng kế · M1 khung sạch EXPLORATORY · M4 khoá chiều max / min) → **v1.0 APPROVED**; sửa sau = phiên bản mới + lượt mới (QĐ 67).
2. Khoá (sha256): `do.py` `c554c133ceed8de76afe55778741a1bebb6839a4c4e10cb097a651216ebc2615` · `config.yaml` `75cddcae3f06660e1e35e95c430fdb6b89daf3a759adbd265c823dcbe4eb7809` · seed 20261101. `do.py` ghi lại 2 sha này vào `hydro_data.json` mỗi lượt để đối chiếu.
3. Chạy chính thức 2 lượt qua `scripts/run_exp.py` (Q5) → `so_nhin.py ghi` → Claude đọc mù 9 hình Q2 → RPT-009 §2 + sổ cái.
