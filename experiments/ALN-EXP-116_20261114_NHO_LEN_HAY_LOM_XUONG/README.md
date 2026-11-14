# ALN-EXP-116 — Nhô lên hay lõm xuống: chỉ số hình khối từ bóng đổ theo hướng chiếu sáng (thay cho chỉ dùng độ sáng)
ID: ALN-EXP-116 | Version: v1.1 | Status: **DONE — KHÔNG ĐẠT theo tiêu chí lớp · đúng thứ tự trên mẫu Andy** (README APPROVED QĐ 301, Andy Tin #1520) | Date: 2026-11-14
Truy vết: REF-018 V3 Phần A (định nghĩa lớp) · kế hoạch chuẩn [ALN-RPT-046 v1.5](../../docs/records/reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/ALN-RPT-046_KE_HOACH_CHUAN_v1.5.md) V5 / V7 (đặc tính) · tiếp [EXP-114 §7](../ALN-EXP-114_20261114_VUNG_LI_TI_VACH_MANH/README.md) (ô 20) | Bước pipeline: 8
Owner: Andy Phan | Author: Claude | Phần nặng: `runs/ALN-EXP-116/` (ngoài git) | Dự án: AutoLine | Train: KHÔNG | Chi phí: 0 USD, CPU

---

## 0. Vì sao (lời Andy, Tin #1516)
*"trong định nghĩa scratch là lõm xuống, chưa có định nghĩa nào bề mặt vật liệu nhô lên? hay là deposit? so thử có gom vào deposit không? và thử thêm chỉ số khác phân biệt nhô lên và lõm thay vì dùng ánh sáng chưa đủ phân biệt"*

**Hiện trạng định nghĩa (REF-018 V3 Phần A, đã kiểm):**
| Lớp | Hình khối trong định nghĩa |
|---|---|
| LONG_SCRATCH | "vạch / **rãnh** mảnh, dài" → **lõm** (ngầm, không ghi chữ "lõm") |
| CRUSHED | "ép bẹp / **lõm** / biến dạng" → **lõm** |
| DEPOSIT | "lớp vật liệu **bám phủ** lên sợi, có **độ dày / khối**" → **nhô** — nhưng là vật liệu **lạ bám lên**; âm: "nhiều chấm nhỏ ≤ 0,15 sợi rời rạc, không khối = bụi / mốc" |
| WELDED | kim loại chảy → dính / **rỗ** / đứt |
| OTHER · OXIDATION_PITTING | oxy hoá / **rỗ** / sủi bề mặt như bột (không lỗi) |
| Hydro S1 | chỉ phân mức theo **bề rộng** (scratch < / > 1/3 sợi · deposit < / > 1 sợi), **không nói nhô / lõm** |
→ **Chưa có định nghĩa "chính vật liệu sợi nhô lên"** (dư vật liệu / rỗ chế tạo — ô 20). Gần nhất: deposit (nhưng deposit = vật liệu lạ bám) hoặc OTHER.

**So thử ô 20 với deposit (số có sẵn, [so_sanh_o20.py](../ALN-EXP-114_20261114_VUNG_LI_TI_VACH_MANH/so_sanh_o20.py) — 57 box deposit nhóm Andy v5 · 34 scratch R):**
| Số đo (vết tối, tương phản ≥ 0,30) | Ô 20 | Deposit p50 [p10–p90] | Scratch R p50 | Ô 20 nằm ở |
|---|---|---|---|---|
| phủ diện tích | 0,047 | **0,049** [0,022–0,116] | 0,028 | ≈ deposit |
| mật độ vết / sợi² | 4,0 | 1,85 [0,92–3,55] | 1,21 | cao hơn 91 % deposit, 97 % scratch |
| khoảng cách vết gần nhất | **0,14 sợi** | 0,26 [0,20–0,40] | 0,32 | **sát hơn 98 % deposit**, 89 % scratch |
| số vết sáng / mật độ sáng | 3 / 1,1 | 14 / 1,26 | 1 / 0,72 | giữa |
→ Ô 20 giống deposit ở **độ phủ**, nhưng **chấm sát nhau hơn cả hai lớp** → không gom rõ vào deposit bằng số độ sáng; **n = 1**. Đúng ý Andy: **độ sáng chưa đủ phân biệt nhô / lõm** (vết tối có thể là bóng của chỗ nhô **hoặc** đáy của chỗ lõm).

## 1. Câu hỏi
Một chỉ số **hình khối** (không chỉ độ sáng) có tách **nhô lên** khỏi **lõm xuống** không?

## 2. Nguyên lý (khoá trước)
Ánh sáng chiếu từ một hướng **L** (trong mặt ảnh). Một chỗ **nhô** sáng ở phía **hướng về đèn** và **đổ bóng** ở phía **khuất đèn**; một chỗ **lõm** thì **ngược lại** — mép phía đèn bị khuất (tối), mép xa sáng (đáy / thành lõm hứng sáng).
1. **Ước hướng đèn L** từ chính sợi cáp lành cạnh box: mỗi sợi là hình trụ, mặt hướng đèn sáng hơn → L = hướng gradient độ sáng trung bình vuông góc trục sợi trên 6 cửa sổ nền (cùng ảnh).
2. **Chỉ số nhô / lõm S** cho mỗi đốm / vạch (tương phản ≥ 0,30): lấy lát cắt độ sáng **dọc L** qua đốm (chuẩn theo nền, độ dài 2 × cỡ đốm): `S = (sáng nửa phía đèn − sáng nửa khuất đèn) / độ lệch nền` → **S > 0 = nhô**, **S < 0 = lõm**. Trừ đi S của sợi lành cùng vị trí (để bỏ độ cong hình trụ).
3. **Bóng đổ**: độ dài vùng tối liền kề **ngoài** đốm, phía khuất đèn (sợi) — nhô có bóng ngoài, lõm không.
4. **Viền sáng**: lõm hay có viền sáng ở mép xa đèn; nhô có viền sáng ở mép gần đèn.
5. **Bóng hai biên** (Andy Tin #1517, nguyên văn: *"35 là lõm xuống scratch, còn 36 là nhô lên mắt người nhận thấy. hơi khó nhưng nhìn kỹ thấy. vì khi cao lên hai biên sẽ bị bóng nhiều hơn shadow. còn lõm xuống sẽ thấy sáng nhiều hơn"*): lát cắt **vuông góc vạch** — `B2 = (độ sáng 2 biên ngoài vạch, rộng 0,1 sợi mỗi bên − nền) / độ lệch nền` → **B2 < 0 (biên tối, có bóng) = nhô**; **B2 ≥ 0, lòng / biên sáng hơn = lõm**. Không cần ước hướng đèn → dùng song song với S, báo cả hai.
Mỗi box: trung vị S, B2, tỉ lệ đốm S > 0, độ dài bóng đổ trung vị.
Mẫu Andy chỉ (EXP-072, báo riêng, không chọn ngưỡng): **lõm** = ô 35 (scratch) · ô 28 · **nhô** = ô 9 · ô 36 · ô 29 (Andy Tin #1519: *"9, 29, 20, 36 là nhô lên"*) (*"29 là nhô lên, và có nhiều chấm li ti nhô lên. còn 28 lõm"* — Tin #1518) · ô 20 (chấm nhô / rỗ, OTHER).

## 3. Kiểm — dùng nhãn có sẵn, không cần vẽ mới
| Tập | Kỳ vọng | Nhãn |
|---|---|---|
| **Hydro chuyên gia** (mask): long scratch (rãnh) · crushed (lõm) ↔ deposit (bám phủ) | scratch / crushed **S < 0** · deposit **S > 0** | chuyên gia Hydro (gold nghiên cứu — **chỉ đo, không train**) |
| **LineVue** nhóm Andy v5: long scratch ↔ deposit | như trên | Andy v5 |
| Ô 20 (+ chấm nhô / rỗ khác nếu Andy chỉ thêm) | S > 0 nếu đúng "nhô" | Andy Tin #1508 |
Loại ảnh video nghiệm thu `_09` / `_14` và gold E3; không dùng nhãn LineVue v1.5 (QĐ 92).

## 4. Tiêu chí (ghi trước)
- **ĐẠT:** AUC (deposit ↔ scratch + crushed) theo **S** ≥ 0,75, KTC 95 % bootstrap theo video có cận dưới > 0,5, **cùng chiều** ở **cả Hydro và LineVue**; và hướng đèn L ước được ổn định (lệch giữa 6 cửa sổ < 30°) ở ≥ 80 % ảnh.
- **MỘT PHẦN:** đạt ở 1 nguồn → chỉ ghi chỉ số cho nguồn đó (REF-018 V3 Phần C, MEASURED, chỉ gắn cờ).
- **KHÔNG ĐẠT:** AUC < 0,65 hoặc đổi chiều giữa nguồn → ghi rõ, không dùng.
- Ô 20: báo S, **không** dùng để chọn ngưỡng (n = 1).

## 5. Đầu ra
`runs/ALN-EXP-116/ket_qua.json` · `figs/huong_den_mau.png` (hướng L ước trên vài ảnh) · `figs/S_theo_lop.png` (phân bố S scratch / crushed / deposit × Hydro / LineVue + ô 20) · `figs/vi_du_nho_lom.png` (lát cắt sáng dọc L cho 1 nhô · 1 lõm).
Nếu ĐẠT → đề xuất thêm vào Phần A: **định nghĩa "nhô lên / lõm xuống" theo S** cho scratch / crushed / deposit + câu hỏi Andy về lớp "vật liệu sợi nhô lên (dư / rỗ chế tạo)".

## 6. Rủi ro
- Đèn LineVue có thể nhiều hướng / khuếch tán → L không ổn định → S nhiễu (tiêu chí L ổn định chặn kết luận sai).
- Vết nhỏ (≤ vài px) lát cắt ngắn → S nhiễu; báo theo cỡ vết.
- Deposit sẫm màu (vật liệu tối) có thể làm sai dấu S — báo riêng deposit sáng / tối.

## 7. Kết quả (14/11 — [do_nho_lom.py](do_nho_lom.py), tham số khoá)
Dữ liệu: Hydro (3 khung / vết, box chuyên gia): long scratch 73 · crushed 85 · deposit 119 · LineVue nhóm Andy v5 (trừ E3 / Q4 / video `_09` `_14`): long scratch 240 · deposit 51 · 6 ô Andy. Số: `runs/ALN-EXP-116/ket_qua.json`.

| | Hydro | LineVue |
|---|---|---|
| Hướng đèn ổn định (lệch < 30° giữa 6 cửa sổ) | **64,6 %** (< 80 % tiêu chí) | 80,4 % |
| **S** AUC nhô ↔ lõm (deposit ↔ scratch + crushed) | 0,58 [0,45–0,64] | 0,47 [0,24–0,65] |
| **B2** AUC (−B2: biên tối = nhô) | **0,36** [0,25–0,42] (ngược) | **0,22** [0,07–0,38] (ngược) |
| B2 trung vị: scratch · crushed · deposit | −0,17 · **+0,72** · +0,76 | −0,17 · — · +0,48 |

**6 ô Andy (nhô / lõm theo mắt Andy):**
| Ô | Andy | S | B2 (2 biên) |
|---|---|---|---|
| 20 | nhô | **0,81** | **−0,69** (−0,74 / −0,69) |
| 36 | nhô | **0,32** | **−0,85** (−0,85 / −2,35) |
| 9 | nhô | **0,29** | **−1,86** (−1,86 / −3,65) |
| 35 | lõm | 0,06 | −0,19 |
| 28 · 29 | lõm · nhô | — (không có vùng sáng ≥ 2 z trong box) | — |

![S và B2 theo lớp](figs/S_B2_theo_lop.png)

## 8. Kết luận — KHÔNG ĐẠT theo tiêu chí ghi trước · nhưng đúng thứ tự trên mẫu nhô / lõm của Andy
1. **Tiêu chí lớp (deposit = nhô ↔ scratch + crushed = lõm): KHÔNG ĐẠT.** S yếu (0,58 / 0,47); Hydro hướng đèn chỉ ổn định 65 %. B2 tách **ngược chiều** giả thuyết: biên tối ở **scratch**, biên sáng ở **deposit và cả crushed** (crushed là lõm) → B2 ở đây đo **hình dạng** (vạch mảnh có 2 biên tối ↔ mảng / cục), **không đo nhô / lõm** khi lấy nhãn lớp làm thước.
2. **Thước lớp không đúng cho nhô / lõm:** 3 ô Andy chỉ là nhô (9 · 20 · 36) đều nằm trong box **"long scratch"** → nhãn scratch LineVue **lẫn cả vạch nhô**; deposit / crushed là mảng, không phải vạch → so lớp không trả lời được câu "nhô hay lõm".
3. **Trên mẫu Andy (thước đúng):** cả **S** và **B2** xếp **đúng thứ tự 3 / 3 nhô so với 1 lõm đo được** (nhô: S 0,29–0,81, B2 −0,69 … −1,86; lõm ô 35: S 0,06, B2 −0,19) — khớp ý Andy *"cao lên hai biên bị bóng nhiều hơn"*. **n = 4 → chỉ là tín hiệu.**
4. **B2 là đặc tính lớp ứng viên:** tách deposit ↔ scratch LineVue AUC (đảo chiều) ≈ 0,78 [0,63–0,93] → ghi nhận cho V5 / V7 (đặc tính lớp), chưa đưa vào REF-018.
5. **Ô 29** (Andy Tin #1521, QĐ 301): nhô lên → **OTHER** tới khi khảo sát loại "nhô lên"; máy chưa đo được (không có vùng sáng ≥ 2 z) — chấm nhô li ti quá mờ cho ngưỡng z 2.

**Việc tiếp (đề xuất):** khảo sát loại **nhô lên** đúng ý Andy — **Andy chấm nhô / lõm trực tiếp** trên ~30–40 vạch LineVue (Andy Tin #1520 *"cần thêm thì tôi xem thêm"*), Claude không gợi ý trước (CA-050) → đo lại S + B2 trên thước đúng.

## Lịch sử
| Version | Ngày | Thay đổi |
|---|---|---|
| v1.1 DONE | 2026-11-14 | chạy · §7 / §8: KHÔNG ĐẠT tiêu chí lớp; mẫu Andy đúng thứ tự 3 / 3; B2 = đặc tính lớp ứng viên; ô 29 → OTHER |
| v1.0 APPROVED | 2026-11-14 | **QĐ 301** Andy Tin #1520 "ok, cần thêm thì tôi xem thêm" |
| v0.2 DRAFT | 2026-11-14 | Andy Tin #1517: thêm chỉ số B2 "bóng hai biên" + mẫu ô 35 (lõm) / ô 36 (nhô) |
| v0.1 DRAFT | 2026-11-14 | Andy Tin #1516 (định nghĩa nhô / lõm · so deposit · chỉ số khác ngoài độ sáng) |
