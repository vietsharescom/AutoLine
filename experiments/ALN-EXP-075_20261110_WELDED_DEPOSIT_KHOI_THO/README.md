# ALN-EXP-075 — Welded (kim loại chảy) ↔ deposit overheat / deposit khối thô: đặc trưng tách thay T2-S17 chỉ dùng phá vân
ID: ALN-EXP-075 | Version: v0.3 | Status: APPROVED (QĐ 229 — Andy "ok", phiên 34) · ĐÃ CHẠY — kết quả V0 "CÓ ĐẶC TRƯNG TÁCH (sát ngưỡng, chỉ cỡ vết)"; chưa DONE (chưa qua run_exp.py, chờ Claude chính QC) | Date: 2026-11-10
Truy vết: SRS-DATA-001 / 002 · QĐ 92 / 109 / 201 / 222 / 225 · QĐ 220 (welded = kim loại chảy; overheat chưa chảy = deposit) · tiêu chuẩn T2-S17 · [EXP-065 báo cáo v0.4 §7.3](../ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT/BAO_CAO_THU_NGHIEM.md) · [EXP-067 §0](../ALN-EXP-067_20261110_DAC_TINH_VET_TRONG_BOX_CHUYEN_GIA/README.md) | Bước pipeline: 2 + 8
Owner: Andy Phan | Author: Claude | Phần nặng: `runs/ALN-EXP-075/`
Loại: **đo + thống kê offline** — không đổi vận hành | Train? **KHÔNG** · GPT? **KHÔNG** · GPU? **KHÔNG** · 0 USD (QĐ 201)
Backlog: **ALN-245**
Phụ thuộc: EXP-067 (vết deposit đo trong box) + EXP-069 (vết welded đo trong box)

## 1. Mục tiêu
QĐ 225 điểm 7 (cặp dễ nhầm) + QĐ 220. **Vấn đề:** T2-S17 dùng phá vân coh ≤ 0,79 → nghi welded; trên Andy1011 mảng deposit **khối thô xù xì** (f00081435…636, 5 frame cùng vết) có coh 0,23–0,53 và 13,9 % vết lớn nhất ảnh Deposit có coh ≤ 0,79 → bị gọi nhầm welded.
**Câu hỏi:** đặc trưng nào tách **kim loại chảy** (welded) với **cặn bám thô / overheat chưa chảy** (deposit), khi cả hai đều có thể phá vân?

## 2. Kế hoạch + tiêu chí (chốt TRƯỚC khi chạy — không sửa sau)
**Dữ liệu** (vết pixel trong box — QĐ 222, thống kê theo vết)
- Hydro: welded strand 17 vết (288 box) · deposit 39 vết (610 box) — vết + khối đo ở EXP-067 / 069 (≤ 3 khung / vết).
- LineVue: welded 4 box (nhóm Andy v2) · deposit 56 box (bỏ Q4 / E3) — trong đó deposit overheat (32 box chuyển từ welded v1) báo riêng.
- Ca khó bổ sung (chỉ mô tả, không chọn ngưỡng): khối thô Andy1011 f00081435…636 (1 vết).

**Cách làm**
1. Lấy khối vết đại diện trong box từ EXP-067 / 069 (cùng hàm, cùng ảnh đã chuẩn hoá bóng).
2. Đặc trưng ứng viên (mỗi khối, so vành / nền gần): **độ sáng kim loại** (chảy = bóng kim loại sáng / xám; cặn = tối) — ΔL*, tỉ lệ pixel sáng phản xạ · **màu** C* / Δa* / Δb* · **độ liền khối** (khối tối liền / diện tích, số mảnh) · **biên sợi dính liền** (khe giữa các sợi trong khối biến mất liên tục ↔ khe còn dưới lớp cặn) · phá vân coh · cạnh · nhám.
3. AUC welded ↔ deposit cho từng đặc trưng, **riêng Hydro** (đủ mẫu) và mô tả LineVue (welded 4 — chỉ xem rơi phía nào); KTC 95 % bootstrap theo vết.
4. Thử luật 2 điều kiện (phá vân **và** một đặc trưng tốt nhất) → bảng ca nhầm còn lại.

**Tiêu chí**
| Kết luận | Điều kiện |
|---|---|
| **CÓ ĐẶC TRƯNG TÁCH** | ≥ 1 đặc trưng ngoài coh có AUC welded ↔ deposit Hydro ≥ 0,75, cận dưới KTC > 0,60, **và** luật 2 điều kiện không gọi welded ở khối thô f00081435…636 → đề xuất sửa T2-S17 (TẠM, chỉ gắn cờ) |
| **MỘT PHẦN** | AUC 0,65–0,75 hoặc vẫn nhầm khối thô → ghi số, giữ T2-S17 kèm cảnh báo |
| **KHÔNG** | không đặc trưng nào > 0,65 → ghi "không tách bằng bề mặt 2D", cần hình dạng sợi (EXP-070) |

**Giới hạn biết trước:** welded Hydro chỉ 17 vết, LineVue 4 → KTC rộng; LineVue chỉ mô tả · ngưỡng chọn trên Hydro chưa chia gold (ALN-025) → chỉ TẠM, chốt sau chia gold · ảnh 2D không đo chiều cao / độ chảy thật · camera 2 bộ khác → màu có thể chỉ riêng từng bộ.

## 3. Cách chạy
Code viết SAU khi Andy duyệt: `experiments/ALN-EXP-075_20261110_WELDED_DEPOSIT_KHOI_THO/welded_deposit_v3.py` (đọc `runs/ALN-EXP-067/deposit/` + `runs/ALN-EXP-069/`) → `runs/ALN-EXP-075/ket_qua.json` + `figs/`. CPU, 0 USD.

## 4. Kết quả (phiên 34, 10/11 — V0)
Chạy [`welded_deposit_v3.py`](welded_deposit_v3.py) (2 tiến trình, ~4 phút, 0 lỗi). QĐ 227: dùng lại khối + 18 đặc tính EXP-067 / 069 (`runs/ALN-EXP-067/{deposit,welded_strand}/ket_qua.json`), chỉ đo thêm 4 đặc trưng mới trên khung khối nới ≥ 1 sợi. Số: `runs/ALN-EXP-075/ket_qua.json` · EDA `runs/ALN-EXP-075/eda.json`.

**EDA:** Hydro welded 17 vết (17 có khối) · deposit 39 vết (37 có khối) · LineVue welded 2 vết · deposit 22 vết (21 có khối; theo box: 31 box overheat từ welded v1 · 23 box gốc → theo vết: gốc 8 · overheat 11 · trộn 2).

**AUC welded ↔ deposit (Hydro 17 ↔ 37 vết, KTC 95 % bootstrap theo vết)** — [auc_welded_deposit.png](figs/auc_welded_deposit.png):
| Đặc trưng | AUC | KTC 95 % | Trung vị welded / deposit | Mới? |
|---|---|---|---|---|
| rộng vết (sợi) | **0,76** | [0,62–0,88] | 1,39 / 0,67 | — (cỡ, có sẵn) |
| ΔL* (welded tối hơn) | 0,29 (= 0,71) | [0,16–0,43] | −40 / −28 | — |
| sáng nổi | 0,70 | [0,55–0,84] | 1,88 / 1,31 | — |
| dài · diện tích | 0,69 · 0,69 | ~[0,55–0,82] | 2,03 / 1,26 · 0,47 / 0,20 | — |
| cạnh · C* · nhám | 0,67 · 0,34 (= 0,67) · 0,65 | — | — | — |
| **sang_kl** (phản xạ sáng kim loại) | 0,64 | [0,46–0,80] | 0,105 / 0,058 | MỚI |
| **mat_khe** (khe mất — sợi dính liền) | 0,47 | [0,31–0,63] | 0,72 / 0,84 | MỚI |
| **so_manh** · **khoi_lon** (liền khối) | 0,45 · 0,50 | — | 0 / 0 | MỚI |
| coh (phá vân) | 0,45 (= 0,56) | [0,26–0,64] | 0,87 / 0,88 | — |

→ Trên **khối vết pixel**, phá vân (coh) **không còn tách** welded ↔ deposit (0,56; EXP-065 đo cả box: 0,84). 4 đặc trưng mới đều yếu (≤ 0,64). Mạnh nhất là **cỡ** (welded vết rộng gấp ~2 lần).

**Luật 2 điều kiện** (coh ≤ 0,79 VÀ rộng vết > 0,85 sợi — Youden, chỉ mô tả, J 0,62) — [luat_2_dieu_kien.png](figs/luat_2_dieu_kien.png):
| Nhóm | chỉ coh ≤ 0,79 gọi welded | luật 2 điều kiện gọi welded |
|---|---|---|
| Hydro welded (17) | 7 (41 %) | 7 (41 %) |
| Hydro deposit (37) | 10 (27 %) | **4 (11 %)** |
| LineVue welded (2) | 1 | 0 |
| LineVue deposit gốc (8) | 1 | 1 |
| LineVue deposit overheat (11) | 0 | 0 |
| **Ca khó khối thô Andy1011 inspection_22 f00081435…636 (5 frame)** | **5 / 5** (coh 0,23–0,53) | **0 / 5** (rộng vết 0,18–0,64 sợi) |

![AUC welded ↔ deposit](figs/auc_welded_deposit.png)
![luật 2 điều kiện](figs/luat_2_dieu_kien.png)

**LineVue (chỉ mô tả):** deposit overheat 11 vết coh 0,98 (vân còn — đúng QĐ 220 "chưa chảy"), sáng hơn (ΔL* −25 vs gốc −45), phản xạ sáng 0,15 (gốc 0,07), rộng 1,36 sợi; welded 2 vết coh 0,68.

### 4c. ĐO LẠI trên khối vùng pixel (phiên 34, Andy "ok làm lại hết" — `--khoiv2`, `runs/ALN-EXP-075_khoiv2/`, hình [figs_khoiv2/](figs_khoiv2/))
- **Phá vân (coh) tách lại mạnh:** AUC 0,10 (= **0,90**) [cận dưới 0,81] — welded 0,68 · deposit 0,92 (khối cũ chỉ 0,56 vì khối chỉ lấy một góc mảng) · cạnh 0,81 · nhám 0,75 · rộng vết không còn đứng đầu.
- Luật coh ≤ 0,79 **và** cạnh ≥ 1,29 (Youden, mô tả): welded Hydro 12 / 17 (chỉ coh 15 / 17) · deposit Hydro nhầm **2 / 39** (chỉ coh 7 / 39) · LineVue deposit gốc / overheat 0 / 20.
- ⚠️ **Ca khối thô Andy1011 (5 frame) VẪN bị gọi welded** (coh 0,23–0,32, cạnh 1,32–1,47) — ca này đo bằng "vết tối lớn nhất" ảnh không box (không cùng cách với khối trong box) → cần đo lại trong box / Andy xác nhận ca này là deposit hay welded.
- Ngưỡng chọn trên cùng mẫu → lạc quan.

### 4d. ĐO LẠI trên khối v3 (phiên 35, `--khoiv3`, `runs/ALN-EXP-075_khoiv3/`, hình [figs_khoiv3/](figs_khoiv3/))
Khối v3 = lan viền nhạt + cắt đúng box (Andy duyệt) · LineVue deposit 22 → 20 vết (QĐ 231: 4 box chuyển sang mốc).
| | v2 | **v3** |
|---|---|---|
| Phá vân coh welded ↔ deposit Hydro | 0,90 [cận dưới 0,81] | **0,90 [0,81]** — welded 0,67 · deposit 0,94 |
| cạnh · nhám | 0,81 · 0,75 | 0,82 · 0,77 |
| Luật coh + cạnh (cạnh ≥ ngưỡng Youden) | ngưỡng 1,29: welded 12 / 17 · deposit nhầm 2 / 39 | ngưỡng 1,35: welded **12 / 17** · deposit nhầm **2 / 39** |
| LineVue deposit (gốc / overheat) gọi welded | 0 / 9 · 0 / 11 | 0 / 7 · 0 / 11 |
| Ca khối thô Andy1011 (5 frame) gọi welded | 3 / 5 | 2 / 5 |

→ Kết luận **giữ nguyên** (có đặc trưng tách, sát ngưỡng). Ca khối thô giảm từ 3 / 5 xuống 2 / 5 chỉ vì ngưỡng cạnh chọn lại trên mẫu (1,29 → 1,35). Số đo của 5 frame này không đổi, vì chúng vẫn đo theo kiểu "vết tối lớn nhất trong ảnh không box", không phải khối trong box. Vậy **không phải cải thiện thật**. Việc mở vẫn như cũ: Andy xác nhận ca này là deposit hay welded, hoặc đo lại trong box.

## 5. Kết luận — **CÓ ĐẶC TRƯNG TÁCH, sát ngưỡng (V0)** · về thực chất MỘT PHẦN
1. **Theo bảng tiêu chí:** "rộng vết" AUC 0,76 ≥ 0,75, cận dưới 0,62 > 0,60, và luật 2 điều kiện **không** gọi welded ở khối thô f00081435…636 (0 / 5; chỉ coh: 5 / 5) → đạt "CÓ ĐẶC TRƯNG TÁCH". Đề xuất sửa T2-S17 (TẠM, chỉ gắn cờ): **coh ≤ 0,79 VÀ rộng vết > ~0,85 sợi** → nghi welded; giảm deposit Hydro bị gọi nhầm 27 % → 11 %.
2. **Nhưng:** đặc trưng tách là **cỡ** (không phải dấu "kim loại chảy"); sát ngưỡng (cận dưới 0,62); welded bắt được chỉ 41 %. 4 đặc trưng "chảy" mới (phản xạ kim loại, khe mất, liền khối) **không tách** trên khối pixel v3.
3. Phá vân đo trên KHỐI pixel không tách (0,56) — khác đo cả box (0,84, EXP-065) → khối pixel v3 chỉ lấy một phần mảng (mảng to bị nuốt, EXP-067 §5) nên mất thông tin vân của cả vùng chảy.
4. Việc tiếp: đo lại sau EXP-068 (pixel v4 thấy mảng to) · thêm đặc trưng hình học EXP-070 (G5 / G7 khe) cho vùng welded · ngưỡng chốt sau chia gold (ALN-025).

**Giới hạn:** ⚠️ (QC Claude chính) ngưỡng rộng 0,85 sợi chọn **trên chính 17 / 37 vết** rồi tính tỉ lệ nhầm trên cùng mẫu → "4 / 37" là **lạc quan**, cần kiểm trên mẫu khác (sau chia gold) · welded Hydro 17 vết, LineVue 2 → KTC rộng · khối từ pixel v3 (mảng to bị nuốt) · "mat_khe" dùng dò khe EXP-070 trên khung đã chuẩn hoá, 1 khung / lần · ca khó đo trên "vết tối rõ lớn nhất" ảnh không box (EXP-065 §7.3) — không cùng cách chọn khối với box chuyên gia · gold chưa chia → ngưỡng chỉ mô tả.

## 6. Lịch sử
| Phiên bản | Ngày | Thay đổi |
|---|---|---|
| v0.1 | 2026-11-10 | DRAFT phiên 34 — theo QĐ 225 (cặp dễ nhầm welded ↔ deposit khối thô) |
| v0.2 | 2026-11-10 | APPROVED QĐ 229 → chạy `welded_deposit_v3.py`: §4 kết quả + §5 kết luận CÓ ĐẶC TRƯNG TÁCH sát ngưỡng (cỡ vết), V0 |
| v0.3 | 2026-11-10 | Phiên 35 — §4d đo lại trên khối v3 (`--khoiv3`); kết luận giữ nguyên |
