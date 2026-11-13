# ALN-EXP-094 — Bản đồ đặc trưng DEPOSIT LineVue từ điểm Andy chấm (Andy1011, 113 vết đại diện)
ID: ALN-EXP-094 | Version: v1.1 | Status: DONE — KHÔNG ĐẠT (v0.2) · MỘT PHẦN (v0.4) (QĐ 255 — Andy "duyet", Tin #1079) | Date: 2026-11-12
Truy vết: SRS-DATA-001 / 002 · QĐ 92 / 109 / 192 / 201 / 213 / 217 / 220 / 222 / 227 · [EXP-065 báo cáo v0.4 §7.3–7.4](../ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT/BAO_CAO_THU_NGHIEM.md) (CT-029) · [EXP-067](../ALN-EXP-067_20261110_DAC_TINH_VET_TRONG_BOX_CHUYEN_GIA/README.md) · [EXP-073](../ALN-EXP-073_20261110_MOC_DEN_DEPOSIT/README.md) · `configs/tieu_chuan_ky_thuat.yaml` (T2-03 / S10 / S13 / S16 / S17, `bang_loi` deposit) | Bước pipeline: 2 + 8
Owner: Andy Phan | Author: Claude | Backlog: **ALN-271** (con ALN-235) | Yêu cầu: Andy phiên 39 Tin #1070–#1074 ("claude đọc tất cả ảnh phân tích … bản đồ đặc trưng deposit" → "cần andy làm ngay sau rf có tốt hơn không" → "rf vẽ nhiều box xoá tốn công" → chấm 1 điểm → "ok" · "cho cvat")
Loại: **đo + thống kê** — không train, không GPT, không đổi vận hành · CPU · 0 USD

> **⛔ QĐ 261 (2026-11-12, Andy Tin #1192): kết quả thí nghiệm này KHÔNG DÙNG làm thông số đặc tính — bộ Andy1011/Deposit lẫn lỗi khác, vùng đo không cắt đúng vết, nhiễu rãnh chưa loại. Bộ Andy1011/Deposit đã xoá (danh sách: docs/records/source/20261112_andy_aln_qd261_danh_sach_deposit_andy1011_da_xoa.csv). Khảo sát lại từ bộ ảnh cắt (ALN-278).**

## 1. Mục tiêu
Lần 1 (EXP-065 §7.3–7.4) KHÔNG ĐẠT vì thư mục chỉ có nhãn cả ảnh: máy tự đoán vị trí deposit trúng ~15–20 / 40–50. Lần này **Andy chỉ vị trí bằng 1 điểm / vết**, máy gom vùng quanh điểm rồi đo → **dải thông số deposit LineVue** (p10–p90 từng chỉ tiêu) + so mốc / nền / scratch → điền `bang_loi` deposit (sheet 2–3 bảng v2) + đề xuất thang mức.

## 2. Dữ liệu
- `Andy1011/Deposit` 354 ảnh (Andy xếp, LineVue ALN-DS-003). Gộp khung trùng (cùng video, cách ≤ 30 khung — EXP-065 `deposit_khoi.py`): **113 vết → 113 ảnh đại diện** (`runs/ALN-EXP-065/deposit_khoi.json`; ảnh thứ 354 `inspection_29 f00015029` cách vết f00015059 30 khung → cùng vết). Danh sách: `docs/records/Andy_Note/Main reports/figs/SC-20261112-15_Q23/dep_cvat_anh.json`.
- **CVAT local project 22 · task 61 · job 61** (http://localhost:8080/tasks/61/jobs/61): ảnh trơn, nhãn `deposit` (điểm) + tag `khong_thay_deposit`. Andy click 1 điểm giữa mỗi mảng deposit (~5–10 phút).
- So sánh: mốc 18 mẫu (T2-S16) · nền LineVue T2-S0 (139 cửa sổ) · scratch 42 vết (T2-01). Không dùng E3 / Q4 / nhãn LineVue v1.5 (QĐ 92).
- **Chia chọn / kiểm theo VIDEO**: ~2 / 3 video chọn ngưỡng, ~1 / 3 video kiểm một lần (seed 20261112, ghi danh sách trước khi đo).

## 3. Cách làm
1. Kéo điểm từ task 61 (kèm ảnh tag `khong_thay_deposit` → đếm, không đo).
2. Mỗi điểm: đo pixel v3 (K 2,0, chuẩn hoá bóng T1-15, mask SAM 3 kho EXP-065 — thiếu thì chạy GPU máy) → **gom vùng**: vết tối rõ (≥ 0,30) có khối chạm điểm ±0,25 sợi, gom liền kề nới 0,25 sợi, bỏ vạch khe (rộng < 0,25 và dài / rộng ≥ 3) như EXP-067 khối v3. Điểm không có vết rõ quanh → ghi "deposit mờ" (đo tại cửa sổ 1 × 1 sợi quanh điểm).
3. Đo trên vùng (cùng cách EXP-067): cỡ (rộng · dài · diện tích tối, sợi) · ΔL* · C* · coh · cạnh · bóng mịn · sáng nổi · lõm tối · vị trí ngang; nền = 3 cửa sổ cùng cỡ cùng ảnh ngoài vùng.
4. Thống kê: dải p10–p90 · AUC deposit ↔ nền / mốc / scratch từng chỉ tiêu, KTC 95 % bootstrap theo video · ngưỡng Youden trên tập chọn → áp tập kiểm một lần.
5. Tấm kiểm 20 vùng đã gom (chia đều video) cho Andy xem vùng có đúng hình mảng (chỉ xem).

### 3b. Chỉnh v0.2 (trước khi chạy — Andy Tin #1078 / #1079)
Andy chấm **431 điểm / 112 ảnh** (1–12 điểm / ảnh), không phải 1 điểm / vết → (1) **đơn vị = vùng**: mỗi điểm tìm khối tối quanh nó; các điểm rơi cùng một khối gộp thành 1 vùng; điểm không có vết rõ quanh (≤ 0,25 sợi) = vùng "mờ" (cửa sổ 1 × 1 sợi) · (2) **2 nhóm khoá trước**: **mảng** = khối rộng ≥ 0,5 sợi VÀ dài ≥ 1 sợi · **chấm** = còn lại · (3) **đối chứng "vết tối không phải deposit"** = khối tối rõ (không phải vạch khe) trong CÙNG ảnh, cách mọi điểm Andy > 0,5 sợi (Andy đã chấm hết deposit trong ảnh → phần còn lại Andy không gọi deposit: mốc, chấm, mép…), tối đa 8 khối / ảnh (seed 20261112). Thay "so mốc 18 mẫu" (EXP-073 v04 còn ≤ 6 mốc — quá ít). Tiêu chí §4: AUC tính deposit (và riêng nhóm chấm) ↔ đối chứng trên tập kiểm. Dùng lại số đo pixel v3 + mask SAM 3 đã có (QĐ 227: 113 / 113 ảnh có sẵn).
### 3c. Chỉnh v0.3 cách đọc điểm (Andy Tin #1082 / #1083 — 'chấm bên cạnh, không chấm tâm để khỏi che deposit')
Điểm Andy nằm CẠNH deposit → tìm khối tối GẦN NHẤT trong 1 sợi quanh điểm (v0.2: 0,25 sợi, khối lớn nhất) · đối chứng cách mọi điểm > 1,5 sợi (v0.2: 0,5) · tập kiểm cân ≈ 1/3 số vùng (bài học Tin #1080) · tấm kiểm 24 điểm cho Andy xác nhận máy chọn đúng mảng. Luật kết luận §4 giữ nguyên. Kết quả v0.2 giữ để so (thong_ke.json); v0.3 → thong_ke_v03.json, runs/ALN-EXP-094/v03/.

### 3d. v0.4 — KHẢO SÁT TOÀN BỘ theo bản chất deposit LineVue (QĐ 256 / 257, Andy Tin #1087–#1093)
Andy: *"claude phải khảo sát hết tương tự như hình tôi gửi chỉ là mẫu. khi có toàn bộ dữ liệu sẽ hiểu được thông số nào đặc trưng"*. Bỏ bước "khối tối pixel v3" (xoá vệt dọc rãnh, chỉ bắt vạch mảnh). Thay bằng **cửa sổ quanh điểm** (bán kính 1 sợi, trong dải cáp SAM 3, ảnh đã chuẩn hoá bóng nếu có) so **cửa sổ nền cùng ảnh** (cách mọi điểm > 2 sợi, cùng cỡ, ≤ 12 / ảnh, seed 20261112). Đo cho MỌI cửa sổ, 4 nhóm theo 4 giai đoạn QĐ 256:
- **Độ sáng / tối:** L* trung bình · L* p10 · tỉ lệ pixel tối (< trung vị dải − 2 MAD)
- **Màu (nâu):** a* · b* · C* trung bình (so trung vị dải cùng ảnh)
- **Rãnh / vệt dọc sợi:** tỉ lệ pixel tối dạng dải (độ dày dải tối theo hướng sợi) · bề rộng dải tối lớn nhất (sợi)
- **Mặt sợi sần / phồng rộp:** độ nhám chi tiết (|Laplace| trung bình) · mật độ chấm tối nhỏ · tỉ lệ pixel sáng nổi (> trung vị + 2 MAD)
- **Kết cấu:** coh (structure tensor) · năng lượng cạnh
Mỗi chỉ tiêu: (a) AUC điểm ↔ nền gộp, tập kiểm cân ≈ 1/3 cửa sổ theo video, KTC 95 % bootstrap theo video · (b) **% ảnh** mà trung bình cửa sổ điểm lệch đúng chiều so nền cùng ảnh (độ nhất quán) · (c) dải p10–p90 điểm vs nền. Chỉ tiêu "đặc trưng" = AUC kiểm ≥ 0,70 VÀ nhất quán ≥ 70 % ảnh. Ảnh mẫu Andy khoanh (khung 106 / 107 / 110 / 111) dùng xem lại bằng mắt, không dùng chọn ngưỡng. Kết luận §4 giữ nguyên (thay "deposit ↔ mốc" bằng "điểm ↔ nền cùng ảnh").
## 4. Tiêu chí (khoá trước)
| Kết luận | Điều kiện |
|---|---|
| **ĐẠT** | ≥ 80 vết có điểm · ≥ 1 chỉ tiêu tách deposit ↔ mốc AUC ≥ 0,80 (cận dưới KTC > 0,70) trên TẬP KIỂM · tấm kiểm Andy ≥ 16 / 20 vùng đúng |
| **MỘT PHẦN** | AUC 0,70–0,80 hoặc tấm kiểm 12–15 / 20 → ghi dải mô tả, ngưỡng giữ TẠM (chỉ cờ) |
| **KHÔNG** | AUC < 0,70 hoặc < 60 vết → giữ T2-S16 TẠM, ghi lý do |

## 5. Kết quả (V0 — [thong_ke.json](thong_ke.json) · `runs/ALN-EXP-094/ket_qua.json`; code [ban_do_deposit.py](ban_do_deposit.py) · [thong_ke.py](thong_ke.py))
431 điểm / 112 ảnh → **385 vùng**: **mảng 98 · chấm 84 · mờ 203** (53 % điểm không có vết tối rõ ≥ 0,30 trong 0,25 sợi; 114 / 203 ở ảnh thư mục cũ "old") · đối chứng 588 khối tối Andy không chấm (cùng ảnh). Chọn 9 video / kiểm 4 video (seed 20261112).

![bản đồ](figs/ban_do_deposit.png)

| Đặc tính (p10 · trung vị · p90) | Deposit MẢNG (98) | Deposit CHẤM (84) | Vết tối khác (588) |
|---|---|---|---|
| Diện tích tối (sợi²) | 0,12 · **0,42** · 1,12 | 0,007 · 0,027 · 0,11 | 0,006 · 0,016 · 0,15 |
| Rộng × dài (sợi) | **1,49 × 3,02** | 0,20 × 0,48 | 0,14 × 0,30 |
| ΔL* (âm = tối) | −46 · **−30** · −19 | −44 · −27 · −13 | −44 · −26 · −12 |
| C* | 5,0 · 8,5 · 11,9 | 3,6 · 9,2 · 13,0 | 4,5 · 9,2 · 15,2 |
| Phá vân coh | 0,92 · 0,99 · 1,04 | 0,91 · 1,00 · 1,07 | 0,95 · 1,01 · 1,07 |
| Lõm tối | 1,2 · **2,4** · 5,0 | 1,0 · 2,5 · 4,8 | 0,9 · 1,8 · 3,8 |

**Kết luận v0.2 theo §4: KHÔNG ĐẠT** (AUC tốt nhất 0,63 < 0,70; bản v0.4 §5b: MỘT PHẦN).

**AUC trên TẬP KIỂM (KTC 95 % theo video):** deposit (mảng + chấm) ↔ đối chứng: cao nhất **dài 0,63 [0,51–0,78]** · coh 0,62 · diện tích 0,62 → **< 0,70**. Riêng **CHẤM**: mọi chỉ tiêu **≤ 0,59**. Riêng **MẢNG**: cỡ AUC 0,96–1,00 nhưng **vòng lặp** (nhóm mảng định nghĩa bằng cỡ) — chỉ tiêu không phải cỡ: cạnh thấp 0,80 [0,69–0,86] · tối hơn ΔL* < −27 0,78 [0,51–0,96] · nhám 0,78.

## 5b. Kết quả v0.4 — khảo sát toàn bộ (QĐ 257; [khao_sat_v04.py](khao_sat_v04.py) · [thong_ke_v04.json](thong_ke_v04.json))
411 cửa sổ quanh điểm Andy (112 ảnh) ↔ 1.344 cửa sổ nền cùng ảnh. Tập kiểm (cân theo số cửa sổ): inspection_14 / 15 / 20 / 22 / 29 / 40.

![v0.4](figs/khao_sat_v04.png)

| Chỉ tiêu | Quanh điểm (p10 · trung vị · p90) | Nền cùng ảnh | AUC kiểm [KTC] | AUC chọn | Nhất quán (% ảnh) | Đặc trưng (≥ 0,70 & ≥ 70 %) |
|---|---|---|---|---|---|---|
| **L\* p10 — chỗ tối nhất** (so trung vị dải) | −49 · **−32** · −18 | −43 · −20 · −6 | **0,76** [0,65–0,83] | 0,68 | **81 %** | ✅ |
| **coh — đồng hướng vân** | 0,87 · **0,93** · 0,96 | 0,90 · 0,94 · 0,97 | **0,74** [0,65–0,78] | 0,62 | **83 %** | ✅ |
| L* trung bình | −21 · −5 · 7 | −17 · −1 · 18 | 0,68 | 0,58 | 67 % | — |
| Tỉ lệ pixel tối | 0,02 · 0,13 · 0,29 | 0 · 0,08 · 0,20 | 0,66 | 0,68 | 72 % | — |
| Bề rộng dải tối dọc sợi (sợi) | 0 · 0,12 · 0,27 | 0 · 0,09 · 0,18 | 0,65 | 0,63 | 63 % | — |
| Độ nhám · chấm tối nhỏ · cạnh | — | — | 0,56–0,58 | 0,63–0,64 | 60–71 % | — |
| **Màu a\* · b\* · C\*** (nâu) | ≈ nền | ≈ nền | **0,54–0,57** | 0,51–0,55 | 48–60 % | — |
| Sáng nổi | ≈ nền | ≈ nền | 0,54 | 0,51 | 38 % | — |

**Đọc (V1):** quanh deposit có **chỗ tối đậm hơn** (p10 −32 vs −20) và **vân kém đồng hướng hơn** (0,93 vs 0,94) — nhất quán ở > 80 % ảnh. **Màu nâu KHÔNG đo được** (≈ nền), sần / phồng rộp chỉ yếu. **Kết luận theo §4: MỘT PHẦN** (AUC tốt nhất 0,76 < 0,80; KTC dưới 0,65 < 0,70).
**⚠️ Nhiễu lớn chưa loại:** Andy chấm CẠNH deposit, thường sát rãnh / mép cáp — cửa sổ quanh điểm vì vậy dễ chứa **rãnh tối bình thường** hơn cửa sổ nền rải ngẫu nhiên → "chỗ tối nhất" có thể đo **gần rãnh**, không phải deposit. Cần đối chứng **cùng khoảng cách tới rãnh / mép** trước khi tin 2 chỉ tiêu trên.
## 5c. Hình phụ — v0.3 + minh chứng Andy (QĐ 256)
![bản đồ v0.3](figs/ban_do_deposit_v03.png)
![tấm kiểm v0.3](figs/tam_kiem_v03.png)

Minh chứng ảnh Andy (khoanh / mô tả — chi tiết từng ảnh ở [nguồn QĐ 256](../../docs/records/source/20261112_andy_aln_qd256_deposit_lv_giai_doan.md)):
[andy_minh_chung_10_khung54_chay_kieu_hydro](figs/andy_minh_chung_10_khung54_chay_kieu_hydro.png) · [andy_minh_chung_11_khung49_da_dang](figs/andy_minh_chung_11_khung49_da_dang.png) · [andy_minh_chung_12_khung45_bui_va_chay](figs/andy_minh_chung_12_khung45_bui_va_chay.png) · [andy_minh_chung_15_khung31_chay_kieu_hydro](figs/andy_minh_chung_15_khung31_chay_kieu_hydro.png) · [andy_minh_chung_16a_khung18_ca_quet](figs/andy_minh_chung_16a_khung18_ca_quet.png) · [andy_minh_chung_16b_khung20_ca_quet](figs/andy_minh_chung_16b_khung20_ca_quet.png) · [andy_minh_chung_17_khung6_keo_bang_dinh](figs/andy_minh_chung_17_khung6_keo_bang_dinh.png) · [andy_minh_chung_18_khung4_lop_bien_mau](figs/andy_minh_chung_18_khung4_lop_bien_mau.png) · [andy_minh_chung_19_khung3_bang_keo_chay](figs/andy_minh_chung_19_khung3_bang_keo_chay.png) · [andy_minh_chung_20_khung1_sui_bot_bot](figs/andy_minh_chung_20_khung1_sui_bot_bot.png) · [andy_minh_chung_3_vung_123](figs/andy_minh_chung_3_vung_123.png) · [andy_minh_chung_4_phong_rop](figs/andy_minh_chung_4_phong_rop.png) · [andy_minh_chung_5_khung106_da_dang_se](figs/andy_minh_chung_5_khung106_da_dang_se.png) · [andy_minh_chung_8_khung59_phong_rop_overheat](figs/andy_minh_chung_8_khung59_phong_rop_overheat.png) · [andy_minh_chung_9_khung57_ma_sat](figs/andy_minh_chung_9_khung57_ma_sat.png) · [andy_minh_chung_deposit_doc_cap](figs/andy_minh_chung_deposit_doc_cap.png) · [andy_minh_chung_khung_110](figs/andy_minh_chung_khung_110.png) · [andy_minh_chung_khung_111](figs/andy_minh_chung_khung_111.png) · [andy_minh_chung_khung_76](figs/andy_minh_chung_khung_76.png) · [andy_minh_chung_khung_98](figs/andy_minh_chung_khung_98.png) · [andy_minh_chung_khung_99](figs/andy_minh_chung_khung_99.png)

## 6. Đánh giá, bài học — kết luận theo luật §4 (khoá trước): **KHÔNG** — AUC deposit ↔ vết tối khác cao nhất 0,63 < 0,70
1. **Deposit MẢNG** (Andy chấm trên mảng to) = mảng tối to: rộng ≥ ~0,6 · dài ≥ ~1,5 sợi · diện tích ≥ ~0,1 sợi² · tối hơn (ΔL* ≈ −30) · lõm tối cao · ít cạnh — **tách được khỏi chấm tối nhờ CỠ** (mô tả; cỡ cũng là cách chia nhóm nên chưa phải bằng chứng độc lập).
2. **Deposit CHẤM** (84 vùng) **KHÔNG tách được** khỏi chấm tối Andy không chấm bằng bất kỳ chỉ tiêu nào đang đo (AUC ≤ 0,59): cùng cỡ, cùng độ tối, cùng màu, cùng vân → đúng cặp **deposit ↔ mốc** treo từ EXP-073, nay có bằng chứng trên 84 / 588 khối. Ngưỡng T2-S16 (≥ 0,014 sợi²) không tách (trung vị 0,027 vs 0,016).
3. **53 % điểm "mờ"**: Andy thấy deposit nhưng đo pixel v3 (vết TỐI, tương phản ≥ 0,30 so nền cùng sợi) không có vết rõ quanh điểm → (a) mảng deposit lớn làm "nền cùng sợi" bị tối theo (v3 so ±2,5 sợi), (b) deposit nhạt / màu nâu chứ không tối, hoặc (c) điểm Andy rơi cạnh mảng. Chưa phân biệt được — cần xem tấm ảnh các điểm mờ.

**Giới hạn (bổ sung Tin #1080):** chia video ngẫu nhiên làm TẬP KIỂM quá nhỏ — 4 video (inspection_04 / 05 / 22 / 47) chỉ có **12 chấm · 3 mảng · 92 đối chứng** (tập chọn: 72 chấm · 95 mảng · 496 đối chứng; thư mục "old" rơi vào tập chọn) → AUC kiểm KTC rộng (vd 0,50–0,79). Kết luận "chấm không tách" vẫn vững vì tập chọn (n lớn) cũng ≤ 0,64; kết luận cho MẢNG trên tập kiểm (3 vùng) KHÔNG đủ tin. Bài học: chia chọn / kiểm phải cân theo số vùng, không theo số video. · Đối chứng có thể còn deposit Andy chưa chấm (Andy chấm nhanh) → AUC bị kéo thấp · ảnh "old" chiếm 114 / 203 điểm mờ (camera / độ sáng khác) · đo theo khối tối, chưa đo vết màu.

**Hướng tiếp (đề xuất, chờ Andy):** (1) xem tấm 20 điểm mờ + 20 chấm deposit ↔ 20 chấm khác để Andy nói CHỈ TIÊU mắt Andy dùng (màu nâu? gần mảng? độ dày?) · (2) deposit chấm → tạm xếp **cờ / bat_dinh**, chỉ mảng to (≥ 0,1 sợi², ≥ 0,5 × 1 sợi) đưa vào luật máy · (3) sửa đo pixel cho mảng lớn (nền lấy ngoài mảng).

## 7. Lịch sử
| Phiên bản | Ngày | Thay đổi |
|---|---|---|
| v0.4 | 2026-11-12 | APPROVED QĐ 257 (Andy Tin #1093) — §3d khảo sát toàn bộ cửa sổ quanh điểm ↔ nền cùng ảnh, 4 nhóm chỉ tiêu theo giai đoạn QĐ 256 |
| v1.0 | 2026-11-12 | DONE — KHÔNG (AUC 0,63): mảng tách bằng cỡ, chấm không tách, 53 % điểm mờ |
| v0.2 | 2026-11-12 | APPROVED QĐ 255 (Andy "duyet") — §3b: đơn vị vùng · 2 nhóm mảng / chấm · đối chứng cùng ảnh |
| v0.1 | 2026-11-12 | DRAFT phiên 39 — task CVAT 61 đã tạo theo Andy "cho cvat" (Tin #1074); phần đo chờ duyệt |
