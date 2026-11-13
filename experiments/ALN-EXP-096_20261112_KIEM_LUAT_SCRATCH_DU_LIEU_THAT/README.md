# ALN-EXP-096 — Kiểm luật nhận dạng SCRATCH trên dữ liệu thật nhiều lớp (Hydro bỏ-1-cáp + LineVue) → chuẩn mới cho BANG_CHINH
ID: ALN-EXP-096 | Version: v1.0 | Status: DONE — KHÔNG ĐẠT (APPROVED Andy "ok. làm …", Tin #1203 — duyệt kế hoạch Tin #1202) | Date: 2026-11-12
Truy vết: SRS-DATA-001 / 002 · QĐ 89 / 92 / 107 / 109 / 201 / 227 / **262** · [KHAO_SAT_SCRATCH_HYDRO](../../docs/records/Andy_Note/KHAO_SAT_SCRATCH_HYDRO/README.md) · [EXP-095](../ALN-EXP-095_20261112_BAN_DO_DAC_TRUNG_DEPOSIT_HYDRO/README.md) (số đo các lớp) · `src/autoline/tieu_chuan.py` · REF-018 V2 `BANG_CHINH` | Bước pipeline: 2 + 8
Owner: Andy Phan | Author: Claude | Backlog: **ALN-279** (cổng 1 + 3) · ALN-278 | Yêu cầu: Andy Tin #1202 *"tại sao không khảo sát trên dữ liệu thật"* → Tin #1203 *"ok. làm dứt điểm scratch lấy chuẩn mới đi tiếp các classes khác"*
Loại: **đo + thống kê luật** — không train, không GPT, không đổi vận hành / B0 · CPU · 0 USD (QĐ 201)

## 1. Mục tiêu
Số hôm nay chỉ đo trên vùng ĐÃ BIẾT là scratch. Thí nghiệm này đo **luật scratch có tách được scratch khỏi LỖI KHÁC và CÁP LÀNH** không, trên **cáp chưa dùng để đặt ngưỡng**.

## 2. Dữ liệu
- **Hydro (chính):** mọi box có **mask chuyên gia** của **7 lớp** (scratch · deposit · crushed · welded · spaced · bent · broken) — số đo vùng mask lấy từ `runs/ALN-EXP-095/do.json` (≤ 4 khung / vết) + `runs/ALN-278/long_scratch_hydro_day_du.json` (scratch đủ) + góc trục `runs/ALN-278/goc_truc_vet.json`; nền = cửa sổ cáp lành cùng video.
- **LineVue (phụ, đo trên box GPT — chưa có vùng đúng hình vết):** box nhóm Andy v2 của scratch · deposit · abrasion · welded (EXP-095 `do.json` + `runs/ALN-278/cung_thuoc_scratch.json`), bỏ box trùng.
- RF không dùng ở đây: model RF hiện có (p23_hydro1) train trên pilot LineVue → chạy trên Hydro không công bằng; trên LineVue thiếu nhãn lớp theo box.

## 3. Cách làm
1. **Bỏ-1-cáp (Hydro):** đặt ngưỡng (p95 / p5 nền) + trọng số trên 2 cáp → áp cáp thứ 3; lặp 3 lần (C1 · C2 · C3 làm cáp mới).
2. **3 luật so sánh:**
   (a) luật hiện tại: góc ≥ 10° VÀ (nhám HOẶC cạnh) VÀ ≥ 1 dấu hiệu tầng 2 → tự nhận; chỉ tầng 1 → báo người;
   (b) **góc ≥ 10° (cổng) + thang điểm**: nhóm A sáng (tỉ lệ sáng / L* p90) · B nhám (nhám / cạnh) · C hướng vân · D màu b* ↓; điểm nhóm = ln(P vượt | scratch ÷ P vượt | nền) tính trên 2 cáp đặt ngưỡng; tổng ≥ T_cao → tự nhận, ≥ T_thấp → báo người; T_cao chọn trên 2 cáp sao cho tự nhận đúng ≥ 90 %, T_thấp = điểm 1 nhóm mạnh nhất;
   (c) cả 3 tầng 1 (góc VÀ nhám VÀ cạnh) + ≥ 1 dấu hiệu tầng 2.
3. **Chấm (cáp giữ lại, đơn vị box + vết):** scratch: R tự nhận · R (tự nhận + báo người) · P tự nhận (so mọi box 7 lớp) · % mỗi lớp khác bị gọi scratch · % cửa sổ cáp lành bị gọi scratch (chỉ phần bề mặt, cửa sổ nền không có góc trục).
4. **LineVue (box):** chỉ phần bề mặt (nhóm B · D) — scratch ↔ deposit / abrasion / welded / nền.

## 4. Tiêu chí (khoá trước)
| Kết luận | Điều kiện (trung bình 3 lần bỏ-1-cáp) |
|---|---|
| **ĐẠT — đưa luật vào BANG_CHINH** | P tự nhận ≥ 0,90 VÀ R (tự nhận + báo người) ≥ 0,85 |
| **MỘT PHẦN** | P tự nhận 0,75–0,90 hoặc R 0,70–0,85 → luật vào BANG_CHINH trạng thái TẠM (chỉ cờ) |
| **KHÔNG ĐẠT** | dưới mức trên → giữ CHỜ REVIEW, ghi nguyên nhân |
Chọn luật = luật có F1 (tự nhận + báo người) cao nhất trong luật đạt mức cao nhất.

## 5. Kết quả (V0 — [kiem_luat.py](kiem_luat.py) · [ket_qua.json](ket_qua.json) cổng dài / rộng ≥ 2 · [ket_qua_dr6.json](ket_qua_dr6.json) cổng dài / rộng ≥ 6 · [ve_hinh.py](ve_hinh.py))
Dữ liệu chạy: Hydro box có mask chuyên gia + đủ chỉ tiêu, 7 lớp; nền = cửa sổ cáp lành cùng video. Bổ sung trong lúc chạy (không đổi tiêu chí §4): sau lượt 1 thấy broken / crushed bị gọi nhầm → thêm biến thể cổng **dài / rộng mask ≥ 6** (scratch 82 % mask đạt · crushed 26 % · broken 46 % · welded 0 % — `runs/ALN-278/goc_truc_vet.json`).

![kết quả](figs/ket_qua.png)

| Luật (trung bình 3 lần bỏ-1-cáp) | P tự nhận | R tự nhận | R tự nhận + báo | vết R | nền báo nhầm (bề mặt, tự nhận / báo) | Kết luận §4 |
|---|---|---|---|---|---|---|
| a hiện tại · dài/rộng ≥ 2 | 0,58 | 0,61 | 0,63 | 0,69 | 2 % / 4 % | KHÔNG ĐẠT |
| b góc + thang điểm · ≥ 2 | 0,83* | **0,06** | 0,81 | 0,89 | 0 % / 9 % | (MỘT PHẦN theo số, nhưng gần như mọi box → báo người) |
| c cả 3 · ≥ 2 | 0,55 | 0,55 | 0,57 | 0,61 | 2 % / 2 % | KHÔNG ĐẠT |
| a hiện tại · **dài/rộng ≥ 6** | **0,71** | 0,52 | 0,54 | 0,62 | 2 % / 4 % | KHÔNG ĐẠT |
| b · ≥ 6 | 0,75* | 0,04 | 0,69 | 0,81 | 0 % / 9 % | KHÔNG ĐẠT |
| c · ≥ 6 | 0,70 | 0,50 | 0,52 | 0,53 | 2 % / 2 % | KHÔNG ĐẠT |
\* P trên rất ít box tự nhận (ngưỡng điểm cao cần ≥ 4 nhóm); C2 không box nào tự nhận.

Lớp khác bị TỰ NHẬN là scratch (luật a, trung bình 3 cáp): **broken 37 % → 6 %** · **crushed 27 % → 19 %** · deposit 5 % → 3 % · welded 5 % → 0 % · spaced / bent 0 % (dài/rộng ≥ 2 → ≥ 6).
LineVue (box GPT, chỉ bề mặt, ngưỡng p95 nền LineVue): nhóm nhám đạt ở scratch 51 % · deposit 11 % · abrasion 20 % · welded 3 / 4 · nền 5,5 %.

## 5b. v1.1 — nhận dạng cáp trước, ngưỡng theo CÁP ĐÓ (Andy Tin #1206) — [theo_cap.py](theo_cap.py) · [ket_qua_theo_cap_dr2.json](ket_qua_theo_cap_dr2.json) · [ket_qua_theo_cap_dr6.json](ket_qua_theo_cap_dr6.json)
- **B1 nhận dạng cáp** từ nền (L* · C* · nhám · coh toàn dải · bề rộng sợi px), láng giềng gần nhất, bỏ-1-video: **9 / 9 video đúng cáp**.
- **B2 ngưỡng + trọng số đặt trên chính cáp đó** (3 phần theo VẾT trong cáp; vết kiểm không dùng đặt ngưỡng):

| Luật a (hiện tại) | P tự nhận | R tự nhận + báo | so bỏ-1-cáp (cáp mới) |
|---|---|---|---|
| dài/rộng ≥ 2 | 0,69 | 0,65 | 0,58 / 0,63 |
| dài/rộng ≥ 6 | **0,78** | 0,57 | 0,71 / 0,54 |
| theo cáp (≥ 6): C1 · C2 · C3 | 0,82 · **1,00** · 0,53 | 0,69 · 0,73 · 0,30 | |
Luật b (thang điểm, ≥ 2): P 0,79 · R tự nhận 0,19 · R tự nhận + báo **0,86** (báo nhầm cáp lành 0 %).
→ Biết cáp **có giúp** (P +0,07…0,11), C2 đạt P 1,00, nhưng **vẫn KHÔNG ĐẠT** §4 trung bình; C3 kém (9 vết, vết sáng vừa / nhám thấp). Vẫn cần chữ ký 7 lớp cùng lúc.

## 6. Đánh giá
1. **Luật scratch đứng một mình KHÔNG ĐẠT trên dữ liệu thật nhiều lớp** (P ≤ 0,75, R ≤ 0,63 ở mọi biến thể). Đo trên vùng chỉ có scratch (hôm nay, 84 % / 4,9 %) **đánh giá quá cao** — vì không có lớp khác để nhầm.
2. **Nhầm chính: crushed và broken** — cũng cắt chéo sợi, cũng nhám / sáng. Cổng **dài / rộng ≥ 6** giảm broken 37 % → 6 %, crushed 27 % → 19 %, P 0,58 → 0,71, nhưng mất R (0,63 → 0,54).
3. **Thang điểm (b)** không tự động được: muốn P ≥ 0,90 phải đòi gần đủ 4 nhóm → hầu hết vào "báo người".
4. **Hướng tiếp (đề xuất):** không đặt luật từng lớp riêng rẽ; phải **xét 7 lớp cùng lúc** — mỗi vùng tính "giống lớp nào nhất" bằng chữ ký từng lớp (crushed: dài box ngắn, lõm viền, coh thấp · broken: hướng vân lệch rất lớn + C* cao · scratch: thuôn dài + nhám). Làm cùng khi khảo sát các lớp còn lại (ALN-278).
5. Giới hạn: Hydro 3 cáp, 24 vết scratch; mask chuyên gia (vùng máy tạo còn kém hơn); nền không có góc → báo nhầm nền chỉ phần bề mặt; LineVue chỉ box GPT.

**Kết luận theo §4: KHÔNG ĐẠT** → BANG_CHINH scratch giữ CHỜ REVIEW; ghi số đo thật vào dòng QUYẾT; thêm "dài / rộng mask ≥ 6" vào tầng 1 (đề xuất).

## Lịch sử
| Phiên bản | Ngày | Thay đổi |
|---|---|---|
| v0.1 | 2026-11-12 | Viết theo kế hoạch Tin #1202, Andy "ok. làm" Tin #1203 |
| v1.0 | 2026-11-12 | DONE — KHÔNG ĐẠT; thêm biến thể cổng dài / rộng ≥ 6; §5 / §6 |
| v1.1 | 2026-11-12 | §5b theo Andy Tin #1206: nhận dạng cáp 9 / 9 + ngưỡng theo cáp (P 0,78 · R 0,57) — vẫn KHÔNG ĐẠT |
