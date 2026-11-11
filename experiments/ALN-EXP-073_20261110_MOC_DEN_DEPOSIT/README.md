# ALN-EXP-073 — Mốc / bụi đen ↔ deposit trên MẪU MỚI: kiểm lại ngưỡng T2-S16 + tên lớp cảnh báo (QĐ 225 điểm 7)
ID: ALN-EXP-073 | Version: v0.4 | Status: APPROVED v0.4 — QĐ 232 (Andy "VẬY LÀM ĐI TÔI DUYỆT") · v0.2 APPROVED QĐ 229 đã chạy nhưng mẫu âm sai (§4e), kết luận rút | Date: 2026-11-10
Truy vết: SRS-DATA-001 / 002 · QĐ 92 / 109 / 201 / 217 / 219 / 222 / 225 · [EXP-067](../ALN-EXP-067_20261110_DAC_TINH_VET_TRONG_BOX_CHUYEN_GIA/README.md) (vết đại diện deposit) · [EXP-065 §7.3](../ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT/BAO_CAO_THU_NGHIEM.md) · tiêu chuẩn T2-S16 / T2-03 | Bước pipeline: 2 + 8
Owner: Andy Phan | Author: Claude | Phần nặng: `runs/ALN-EXP-073/`
Loại: **đo + thống kê offline** — không đổi vận hành | Train? **KHÔNG** · GPT? **KHÔNG** · GPU? **KHÔNG** (dùng lại mask + số đo EXP-067 / kho_ve) · 0 USD (QĐ 201)
Backlog: **ALN-244** · Phụ thuộc: **EXP-067** (vết đại diện deposit + vết ngoài box)

## 1. Ý nghĩa + mục đích (v0.4 — viết lại phiên 35 theo Andy)
**Vấn đề thực tế:** ảnh LineVue có nhiều **mốc / mold** (đốm đen, vệt bẩn bám mặt cáp). Đây **không phải lỗi**, nhưng nhìn giống **deposit** (vật bám). Khi AutoLine tự gán nhãn (QĐ 119: máy điền sẵn box + lớp, người xác nhận / sửa), máy có thể vẽ box **deposit lên mốc**, rồi người phải xoá từng box sai. Như vậy tốn công, đi ngược mục đích dự án (QĐ 107).

**Mục đích:**
- Tìm **đặc trưng pixel** (cỡ, độ tối, màu, độ phá vân sợi…) giúp máy **phân biệt mốc với deposit**.
- Kiểm luật cũ T2-S16 ("tách theo cỡ": vết tối ≥ 0,014 sợi² là deposit, nhỏ hơn là mốc) xem còn đúng không khi đo vết bằng khối v3.

**Lớp nhắm tới:**
| Lớp | Vai trò | Ghi chú |
|---|---|---|
| **deposit** (1 trong 7 lớp Hydro) | dương | lớp lỗi thật — máy phải giữ |
| **mốc / mold** (KHÔNG thuộc 7 lớp) | âm | không phải lỗi — QĐ 219 / 231 xếp vào nhóm **cảnh báo**; Andy đặt tên |

Không đụng 6 lớp còn lại.

**Mong đợi sau thử nghiệm:**
1. Biết **đặc trưng nào tách được mốc ↔ deposit** trên LineVue (AUC + khoảng tin cậy).
2. Biết luật T2-S16 cũ nên **giữ, sửa hay bỏ**. Ghi vào bảng tiêu chuẩn (REF-018 T2-S16) và thẻ lớp deposit.
3. **Dùng trong pipeline** (qua EXP-076): box máy gán deposit mà có đặc trưng mốc thì **gắn cờ "mốc — người xem"** (hoặc hạ lớp). Người không phải soát mọi box deposit.
4. Đề xuất **tên + định nghĩa bằng số** cho nhóm cảnh báo mốc; Andy quyết tên.
5. Kiểm phụ: luật gọi nhầm bao nhiêu % deposit **Hydro** là mốc. Hydro không có mốc gán nhãn nên chỉ đo được phía deposit.

## 2. Kế hoạch + tiêu chí (v0.4 DRAFT — chốt TRƯỚC khi chạy)
**Dữ liệu** (không cần nhãn mới, Andy không phải làm gì):
- **Dương — deposit:** LineVue **20 vết** (nhóm Andy, đã rút 4 box mốc theo QĐ 231) + Hydro **39 vết** (box chuyên gia). Dùng số đo **khối v3** có sẵn (`runs/ALN-EXP-067_khoiv3/deposit/`).
- **Âm — mốc Andy xác nhận, chỉ LineVue, ≈ 22 vết:**
  - **18 vết** kho_ve (phiên 33, `runs/ALN-EXP-065/deposit_vs_moc.json`);
  - **4 box** QĐ 231 (idx001228 A2-009 / 029 / 042 · f00005760 F118).

  Đo bằng **cùng khối v3**, tức cùng thước với dương. Việc này sửa lỗi so lệch đơn vị (khối ↔ vết đơn) ở §4c / §4d.
- **Bỏ** âm (a) "vết tối ngoài box": Andy phiên 35 xác định đó là deposit chưa vẽ (§4e).
- **Thêm âm Hydro — CHẤM ĐEN NHỎ** (Andy phiên 35, khoanh trên tấm âm: ô 2 / 4 / 17 có chấm đen; ô 2 / 4 / 10 / 13 / 14 / 15 / 20 có mảng deposit chưa vẽ):
  - Hydro có rất nhiều chấm đen nhỏ nhưng chuyên gia không quan tâm. Theo chuẩn Hydro, chúng **không phải lỗi**; máy không được gán deposit cho chúng.
  - Máy chọn ứng viên ngoài box theo **hình dạng**: chấm nhỏ, tròn (dài / rộng ≤ 2), tối rõ, viền gọn. Mảng xám / nâu loang (deposit chưa vẽ) thì không lấy.
  - Andy liếc 1 tấm ~20 chấm để xác nhận cả lô (không cần điền phiếu).
  - ⚠️ Chọn theo cỡ / hình dạng thì không dùng chính cỡ / hình dạng đó để chấm AUC Hydro (vòng lặp) → với chấm đen Hydro chỉ báo **màu · phá vân · cạnh**, và % qua luật T2-S16.
- Không dùng nhãn / số LineVue v1.5 (QĐ 92). Gold Hydro chưa chia (ALN-025) → không chốt ngưỡng cuối, chỉ đặt TẠM.

**Cách làm**
1. Đo 22 vết mốc bằng khối v3 trong box (cùng hàm `do_vet_box.py --khoi_v3`). Dương dùng lại số có sẵn (QĐ 227).
2. Đặc trưng: diện tích · rộng · dài (sợi) · tỉ lệ tương phản · ΔL* · C* · Δa* · Δb* · coh (phá vân) · cạnh · nhám.
3. Kiểm luật cũ T2-S16 trên LineVue: % deposit qua · % mốc qua. Trên Hydro: % deposit qua.
4. AUC deposit ↔ mốc cho từng đặc trưng (LineVue), KTC 95 % bootstrap theo vết (2.000 lần).
5. Tấm hình đặt deposit và mốc cạnh nhau, tô khối v3; Andy chỉ cần liếc.

**Tiêu chí**
| Kết luận | Điều kiện |
|---|---|
| **LUẬT CŨ GIỮ** | LineVue: deposit qua ≥ 85 % và mốc qua ≤ 25 %; Hydro deposit qua ≥ 85 % |
| **LUẬT CŨ CẦN SỬA** | không đạt dòng trên, nhưng có đặc trưng AUC ≥ 0,75 (cận dưới > 0,65) → ghi đặc trưng / ngưỡng TẠM mới |
| **KHÔNG TÁCH** | mọi đặc trưng AUC < 0,70 → máy không tự tách; box deposit nghi mốc chỉ gắn cờ người xem |

**Giới hạn biết trước:**
- Mốc chỉ ~22 vết, chỉ LineVue → khoảng tin cậy rộng.
- 18 / 22 vết mốc đã dùng để đặt ngưỡng cũ → kiểm **không độc lập**. Chỉ 4 box QĐ 231 là mẫu mới.
- Hydro không có nhãn mốc → âm Hydro là chấm đen máy chọn + Andy liếc cả lô (không từng ô).

### 2c. Kế hoạch v0.5 (DRAFT phiên 35 — khép lớp deposit, chờ Andy duyệt)
Sửa 2 lỗi của v0.4 (§4f): khối v3 không đo được chấm · mốc LineVue thiếu. **Một cách đo cho cả dương lẫn âm, cả 2 bộ: VẾT ĐƠN theo luật chấm của T2-S0** (`be_mat_hydro.cham`, tối < trung vị vành − 2,5 MAD), đơn vị **px** và sợi².
- **Dương — deposit:** trong mỗi box deposit (Hydro 39 vết · LineVue 20 vết, cùng khung EXP-067), lấy **thành phần tối lớn nhất** (không giới hạn cỡ) → px · sợi² · tỉ lệ tương phản · ΔL* · Δa* · Δb* · C*.
- **Âm — chấm nền:** chấm trong cửa sổ nền EXP-077 (Hydro 600 cửa sổ · LineVue 139 cửa sổ T2-S0). Mỗi cửa sổ lấy **chấm lớn nhất** (cùng cách chọn với dương). **Bỏ khe sợi:** bỏ thành phần dạng vạch (rộng < 0,25 sợi và dài / rộng ≥ 3, cùng luật vạch EXP-067). Thêm LineVue: 10 vết mốc Andy xác nhận ngoài gold (6 kho_ve + 4 box QĐ 231).
- **Đo:** AUC deposit ↔ chấm nền từng đặc trưng, **riêng từng bộ**, KTC 95 % bootstrap theo ảnh · ngưỡng Youden theo **px** (mô tả, TẠM) · % chấm nền qua luật cũ T2-S16.
- **Kết luận:** đặc trưng AUC ≥ 0,75 (cận dưới > 0,65) ở **cả 2 bộ, cùng chiều** → **CHUẨN CHUNG** deposit ↔ chấm; đạt 1 bộ → **RIÊNG**; không đặc trưng nào ≥ 0,70 → **KHÔNG TÁCH** (box deposit nghi chấm → cờ người xem).
- Ra: cột tiêu chuẩn T2-S16 (Hydro / LineVue / tổng hợp) + thẻ deposit + sổ cái. CPU, 0 USD, ~10 phút, không cần Andy làm gì.

## 3. Cách chạy
`python experiments/ALN-EXP-073_20261110_MOC_DEN_DEPOSIT/moc_deposit.py --khoiv3 --am_andy` → `runs/ALN-EXP-073_v04/` + `figs_v04/`. Cờ `--am_andy` viết SAU khi Andy duyệt v0.4. CPU, 0 USD, ~10 phút.

*(Kế hoạch v0.2, với âm = vết tối ngoài box, xem git `483192e`. Đã thay vì mẫu âm sai, §4e.)*

## 4. Kết quả (phiên 34, 10/11 — V0: đo thật, mẫu mới, nhãn âm chưa qua Andy)
Chạy: `python experiments/ALN-EXP-073_20261110_MOC_DEN_DEPOSIT/moc_deposit.py` (2 tiến trình, CPU, 0 USD) → `runs/ALN-EXP-073/ket_qua.json`. Dùng lại số đo pixel EXP-067 (QĐ 227), không đo lại.
**Dữ liệu thực:** 137 khung duy nhất (Hydro 115 · LineVue 22). Dương = vết đại diện deposit EXP-067: Hydro 37 vết · LineVue 21 vết. Âm (a1) mọi vết tối rõ ngoài box, ≤ 5 / khung: Hydro 572 · LineVue 82; (a2) bỏ vạch: Hydro 554 · LineVue 56.

**Phân bố vết tối rõ ngoài box / khung:** Hydro trung vị **67** (p10–p90 10–183), dạng vạch 15 % · LineVue trung vị 20 (0–48), dạng **vạch 78 %** (khe / mép cáp).

**Kiểm ngưỡng cũ T2-S16 (≥ 0,014 sợi² và rộng ≥ 0,07 sợi → deposit) trên mẫu mới:**
| Bộ | Âm | deposit qua | âm qua | Mẫu cũ (kho_ve) |
|---|---|---|---|---|
| Hydro | a1 | **94,6 %** (35 / 37) | **44,2 %** | deposit 92,6 % · mốc 16,7 % |
| Hydro | a2 (bỏ vạch) | 94,6 % | **50,5 %** | |
| LineVue | a1 | **100 %** (21 / 21) | **34,1 %** | |
| LineVue | a2 | 100 % | **37,5 %** | |
Luật đủ (kể vùng 0,01–0,03 theo ΔL* / C*): âm Hydro a2 → deposit 283 · mốc 139 · người xem 132; LineVue a2 → deposit 18 · mốc 30 · người xem 8.

**AUC deposit ↔ âm (KTC 95 % bootstrap theo khung):**
| Đặc trưng | Hydro a1 | Hydro a2 | LineVue a1 | LineVue a2 | Mẫu cũ |
|---|---|---|---|---|---|
| diện tích (sợi²) | **0,96** [0,91–1,00] | **0,95** [0,89–0,99] | **0,96** [0,91–1,00] | **0,95** [0,89–0,99] | 0,92 |
| rộng (sợi) | 0,96 [0,91–1,00] | 0,95 [0,89–0,99] | 0,98 [0,95–1,00] | 0,94 [0,87–0,98] | 0,92 |
| dài (sợi) | 0,95 | 0,95 | 0,92 | 0,91 | 0,91 |
| tỉ lệ tương phản | 0,74 | 0,74 | 0,64 | 0,52 | 0,65 |
| ΔL* | 0,34 (= 0,66 đảo) | 0,40 | 0,35 | 0,48 | — |
| C* | 0,60 | 0,64 | 0,38 | 0,51 | (0,69) |
| Δa* · Δb* | 0,68 · 0,41 | 0,67 · 0,42 | 0,65 · 0,41 | 0,56 · 0,47 | (Δa* 0,76) |
Trung vị: deposit Hydro 0,20 sợi² / rộng 0,67 · âm Hydro 0,015 / 0,12 · deposit LineVue 0,29 / 1,11 · âm LineVue 0,011 / 0,10.
**Ngưỡng Youden diện tích trên mẫu mới (chỉ MÔ TẢ — gold Hydro chưa chia, không chốt):** Hydro **0,059 sợi²** (deposit qua 89 % · âm qua 4 %) · LineVue **0,167 sợi²** (81 % · 5 %).

**Tấm kiểm (Claude nhìn, V3 — chờ Andy):** [figs/tam_kiem_am.png](figs/tam_kiem_am.png) — 20 vết âm to nhất: **Hydro** (A03 …) phần lớn là vết lõm / xước nhỏ / chấm trên sợi — có thể là **lỗi chuyên gia không vẽ** hoặc vân bề mặt; ô 6 sát một mảng deposit lớn (phần deposit tràn ra ngoài box). **LineVue** (ô 1, 7, 9, 11, 12, 19) là **mép cáp / mép kẹp / khe** — không phải mốc.

![tấm kiểm âm](figs/tam_kiem_am.png)
![deposit vs âm mới](figs/deposit_vs_moc_moi.png)

### 4c. ĐO LẠI dương trên khối vùng pixel (phiên 34, `--khoiv2`, `runs/ALN-EXP-073_khoiv2/`, hình [figs_khoiv2/](figs_khoiv2/))
Deposit (dương) nay là VÙNG khối (trung vị 2,7 sợi² Hydro) còn âm vẫn là VẾT ĐƠN (0,014 sợi²) → AUC cỡ ≈ 1,00 **không có nghĩa** (khác đơn vị đo — giới hạn 5 đã nêu nay rõ hơn). Ngưỡng cũ T2-S16 trên âm KHÔNG đổi: âm qua 34–50 % → kết luận **CẦN SỬA** giữ nguyên. Muốn so công bằng: âm cũng phải gom thành vùng theo cùng luật khối (việc tiếp).

### 4d. ĐO LẠI dương trên khối v3 (phiên 35, `--khoiv3`, `runs/ALN-EXP-073_khoiv3/`, hình [figs_khoiv3/](figs_khoiv3/))
Khối v3 = lan viền nhạt + cắt đúng box (Andy duyệt). Theo QĐ 231, 4 box LineVue "deposit" đã chuyển sang mốc.
| | v2 | **v3** |
|---|---|---|
| deposit qua ngưỡng cũ T2-S16 — Hydro / LineVue | 100 % / 95,5 % | **100 % / 100 %** (20 / 20; 4 box mốc đã rút) |
| âm qua ngưỡng cũ — Hydro a1 / a2 | 44,2 % / 50,5 % | 44,2 % / 50,5 % (không đổi — âm không đo bằng khối) |
| âm qua ngưỡng cũ — LineVue a1 / a2 | 34,1 % / 37,5 % | 29,2 % / 39,1 % |
| AUC tỉ lệ tương phản Hydro / LineVue (a1) | 0,49 / 0,78 | **0,08 / 0,23** (đảo chiều) |

→ Kết luận **CẦN SỬA giữ nguyên**: âm vẫn qua 29–51 % ≫ 25 %. Tương phản đảo chiều vì khối v3 gồm cả **viền nhạt**, nên tương phản trung bình của khối thấp hơn vết đơn của âm. Đây là chỗ so lệch đơn vị (khối ↔ vết đơn), không phải deposit nhạt hơn mốc. AUC cỡ ≈ 1,00 vẫn không có nghĩa, cùng lý do. Việc cần làm vẫn là **gom âm thành vùng theo cùng luật khối** (ALN-244).

### 4e. ⚠️ Andy phiên 35: tấm âm KHÔNG phải mốc / bụi mà là DEPOSIT → mẫu âm (a) sai
Andy xem [tam_kiem_am.png](figs/tam_kiem_am.png): *"đâu phải là bụi mốc mà là deposit"*.
- **Nguyên nhân (lỗi thiết kế mẫu, Claude):** âm (a) = "vết tối nhỏ ngoài mọi box" giả định rằng vết nào chuyên gia không vẽ thì không phải lỗi. Thực tế đó là **deposit chưa được vẽ box** (Hydro không vẽ hết mọi đốm trong khung).
- **Hệ quả:** việc "âm qua 29–51 %" ở §4–§4d thực chất là **deposit qua luật deposit**, tức luật chạy đúng. Kết luận **"NGƯỠNG CŨ CẦN SỬA" mất căn cứ**, không dùng nữa. Phiếu [tam_kiem_am_ANDY.xlsx](figs/tam_kiem_am_ANDY.xlsx) cũng không cần điền.
- **Mẫu đúng cho thử nghiệm này:** âm = **mốc / bụi đen do Andy xác nhận**. Hydro không có lớp mốc trong 7 lớp, chuyên gia không gán, nên hiện **chỉ LineVue có mốc đã xác nhận**:
  - 18 vết mốc kho_ve (phiên 33, nguồn T2-S16);
  - 4 box QĐ 231 (idx001228 A2-009 / 029 / 042 · f00005760 F118).
  
  Khoảng 22 vết, nhưng 18 vết đã dùng để đặt ngưỡng cũ nên **không độc lập**.
- **Đề xuất README v0.4** (chờ Andy duyệt, QĐ 109): dương = deposit Hydro 39 + LineVue 20 (khối v3) · âm = mốc LineVue Andy xác nhận · bỏ âm (a) · kiểm ngưỡng chỉ trên LineVue (Hydro không có mốc gán nhãn) · ghi rõ mẫu âm nhỏ, không độc lập.

### 4f. Kết quả v0.4 (QĐ 232, phiên 35 — [moc_deposit_v04.py](moc_deposit_v04.py), `runs/ALN-EXP-073_v04/`, hình [figs_v04/](figs_v04/)) — **KHÔNG KẾT LUẬN ĐƯỢC**
Máy tự ghi "LUẬT CŨ CẦN SỬA (rộng)", nhưng Claude QC thấy số không dùng được vì 3 lý do:
1. **Mốc LineVue chỉ còn 5 vết:** 12 / 18 vết kho_ve nằm trong ảnh **E3 / Q4** (gold khoá) nên phải bỏ. Còn lại 10 vết, và 5 trong số đó khối v3 không thấy vết. AUC trên 5 vết không có nghĩa.
2. **Khối v3 không đo đúng CHẤM:** khối v3 được làm cho box lỗi. Đặt vào box nhỏ quanh 1 chấm, nó lan sang khe sợi và vân nhám. Tấm [tam_cham_den_hydro.png](figs_v04/tam_cham_den_hydro.png) cho thấy: ô 1 / 2 / 4 / 20 trúng chấm; ô 6–11 / 14–18 (cáp 2 / 3 nhám) khung đỏ trùm khe + nền. Diện tích "chấm" trung vị 0,63 sợi² trong khi chấm thật cỡ 0,01–0,05.
3. **Luật T2-S16 (0,014 sợi²) đặt trên VẾT ĐƠN pixel v3**, không dùng được với số khối: deposit qua 100 % và âm cũng qua 100 % ở cả 2 bộ.
- Hydro chấm ↔ deposit theo màu / bề mặt: mọi AUC 0,51–0,65 → không tách. Nhưng do lỗi 2, số này đo trên nền + khe chứ không phải trên chấm.

→ **Hướng đúng (Andy phiên 35):** trước hết đo **bề mặt chuẩn Hydro**, tức T2-S0 cột Hydro, bằng cùng cách đã đo LineVue: cửa sổ nền 1,2 × 5 sợi, đếm **chấm nền** bằng vết đơn pixel v3, đo màu chấm (Hydro nâu ↔ LineVue đen). Sau đó mới so deposit ↔ chấm **cùng đơn vị vết đơn**. Mẫu mốc LineVue ngoài E3 / Q4 cần thêm nguồn (chỉ còn 10).

## 5. Kết luận — ~~**NGƯỠNG CŨ CẦN SỬA** (V0)~~ → **CHƯA CÓ KẾT LUẬN** (v0.2 mẫu âm sai — §4e; v0.4 thiếu mốc + khối v3 không đo được chấm — §4f)
1. Theo tiêu chí §2: deposit qua ≥ 85 % ở cả 2 bộ ✓ (94,6 % · 100 %) nhưng âm qua **34–50 %** ≫ 25 % và lệch > 10 điểm so mẫu cũ (16,7 %) → **ngưỡng 0,014 sợi² quá thấp** trên mẫu mới.
2. **Cỡ (diện tích / rộng / dài) vẫn là đặc trưng tách mạnh nhất ở CẢ 2 bộ** (AUC 0,91–0,98, cận dưới KTC ≥ 0,84) → giữ hướng T2-S16 "tách theo CỠ"; chỉ dời ngưỡng. Youden mô tả: Hydro ~0,06 sợi², LineVue ~0,17 sợi² (khác nhau ~3 lần → ngưỡng RIÊNG theo bộ, TẠM, chốt sau ALN-025).
3. **Màu không tách** trên mẫu mới (ΔL* / C* / Δa* / Δb* AUC 0,38–0,68) → luật phụ vùng 0,01–0,03 theo ΔL* / C* **không dùng được** (mẫu cũ C* 0,69 không lặp lại).
4. **"Âm" không thuần mốc / bụi:** Hydro lẫn vết lõm / xước chưa vẽ; LineVue chủ yếu mép cáp / kẹp / khe (78 % dạng vạch). → Tên lớp cảnh báo cho mốc / bụi **chưa đề xuất được bằng số** từ mẫu này; cần Andy chấm tấm kiểm (loại vết là lỗi thật) rồi tính lại.
5. Giới hạn: dương = KHỐI (gộp vết liền trong box, đã bỏ vạch) còn âm = vết ĐƠN → cỡ dương bị phóng → AUC cỡ có thể lạc quan; dương phụ thuộc pixel v3 (mảng to bị nuốt — EXP-068); deposit màu / sáng không có trong dương.

**Việc Andy:** xem [tam_kiem_am.png](figs/tam_kiem_am.png), ghi số ô là LỖI THẬT (không phải mốc / bụi) → Claude tính lại ngưỡng + đề xuất tên lớp cảnh báo. Phiếu (phiên 35): [tam_kiem_am_ANDY.xlsx](figs/tam_kiem_am_ANDY.xlsx), 20 dòng, mỗi ô chọn 1 trong 4: mốc / bụi đen · LỖI THẬT · không phải vết · không rõ.

## 6. Lịch sử
| Phiên bản | Ngày | Thay đổi |
|---|---|---|
| v0.1 | 2026-11-10 | DRAFT phiên 34 — QĐ 225 điểm 7, danh mục EXP-067 §0 |
| v0.2 | 2026-11-10 | APPROVED QĐ 229 → chạy: §4 kết quả + §5 kết luận NGƯỠNG CŨ CẦN SỬA (V0) |
| v0.4 | 2026-11-10 | Phiên 35 — viết lại §1–3 theo Andy: ý nghĩa · lớp nhắm tới (deposit ↔ mốc) · mong đợi · âm = mốc Andy xác nhận (LineVue) — DRAFT chờ duyệt |
| v0.3 | 2026-11-10 | Phiên 35 — §4d đo lại trên khối v3 (`--khoiv3`); ~~kết luận giữ CẦN SỬA~~ · §4e Andy: tấm âm là deposit → mẫu âm sai, kết luận rút; đề xuất v0.4 (âm = mốc Andy xác nhận) chờ duyệt |
