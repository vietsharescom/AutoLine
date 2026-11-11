# ALN-EXP-077 — Bề mặt chuẩn Hydro (T2-S0 cột Hydro): nhám nền + chấm nền + màu chấm
ID: ALN-EXP-077 | Version: v0.2 | Status: APPROVED — QĐ 233 (Andy "đồng ý") · ĐÃ CHẠY 10/11 | Date: 2026-11-10
Truy vết: SRS-DATA-001 / 002 · QĐ 107 / 109 / 201 / 222 / 227 / 232 · tiêu chuẩn T2-S0 / T2-S3 / T2-S4 / T2-S8 / T2-S16 / T2-D1 · [EXP-073 §4f](../ALN-EXP-073_20261110_MOC_DEN_DEPOSIT/README.md) | Bước pipeline: 2 + 8
Owner: Andy Phan | Author: Claude | Phần nặng: `runs/ALN-EXP-077/`
Loại: **đo + thống kê offline** — không đổi vận hành | Train? **KHÔNG** · GPT? **KHÔNG** · GPU? **KHÔNG** · 0 USD (QĐ 201)
Backlog: **ALN-247**

## 1. Ý nghĩa + mục đích
Andy phiên 35: *"việc đầu tiên là phải tìm pixel bề mặt chuẩn của Hydro, bề mặt nhám là gì của cáp Hydro … rất nhiều chấm không khác gì LineVue nhưng LineVue đen hơn (ngoài trời, ẩm bụi), còn Hydro thì chấm màu nâu"* + *"LineVue chuẩn bề mặt đã có rồi"*.
- **LineVue đã có** dòng T2-S0 "bề mặt bình thường" (25 ảnh pilot, 139 cửa sổ: nhám 1,06 · chấm tối 0,17 / sợi² · bóng mịn 0,12 …). **Hydro chưa có gì** (T2-S8).
- Máy cần biết **bề mặt Hydro lành trông thế nào** (độ nhám, bao nhiêu chấm, chấm màu gì) thì mới phân biệt được: chấm thuộc nền → không phải lỗi, còn deposit → lỗi. Thiếu bước này nên EXP-073 v0.4 không kết luận được (§4f).

**Lớp nhắm tới:** không phải lớp lỗi. Đây là **nền** (bề mặt cáp lành, gồm chấm nâu nhỏ) của Hydro, dùng làm thước cho deposit và cho nhóm cảnh báo mốc / chấm (T2-D1 / T2-S16).

**Mong đợi sau thử nghiệm:**
1. Dòng T2-S0 có **cột Hydro**, cùng đặc tính và cùng cách đo như cột LineVue: nhám · mật độ chấm tối · khối tối · bóng mịn · cạnh · vân · chênh sáng.
2. Số **chấm nền Hydro**: mật độ / sợi², cỡ (sợi²), độ tối, **màu** (ΔL*, Δa*, Δb* — kiểm "nâu" bằng số), so với mốc / chấm đen LineVue (T2-S16: ΔL* −26 · C* 12,2).
3. Dải p10–p90 nền Hydro → luật: **chấm nằm trong dải nền → không box**. Dùng lại cho EXP-073 (deposit ↔ chấm, cùng đơn vị vết đơn) và EXP-076.

## 2. Kế hoạch + tiêu chí (chốt TRƯỚC khi chạy)
**Dữ liệu** (0 nhãn mới, Andy không phải làm gì):
- Hydro `data/raw/cableinspect_ad` cable_1 / 2 / 3. Chọn **120 khung**, chia đều theo cáp × thư mục video (seed 20261110). Ảnh xoay dọc + mask không-xanh như EXP-067.
- Gold Hydro chưa chia (ALN-025) → **chỉ mô tả + dải tham chiếu, không chốt ngưỡng**.

**Cách làm** (dùng lại code đo LineVue T2-S0 — `ALN-REF-018/dac_tinh_be_mat.py` `do_vung`, QĐ 227):
1. Mỗi khung lấy ≤ 5 cửa sổ **1,2 × 5 sợi** (cùng cỡ cột LineVue), nằm giữa 60 % bề ngang dải cáp, **không chạm box chuyên gia** mọi lớp (nới 1 sợi). Sợi 33 px (T1-04).
2. Đo cùng bộ đặc tính T2-S0 → trung vị (p10–p90).
3. **Chấm nền**: trong cửa sổ, chấm tối nhỏ theo đúng luật `mat_do_cham` (tối hơn trung vị − 2,5 MAD, 4 px ≤ diện tích ≤ π(0,15 sợi)²). Mỗi chấm đo: diện tích (sợi²) · tỉ lệ tương phản · ΔL* · Δa* · Δb* · C* so với cửa sổ (Lab).
4. Tấm hình: 20 cửa sổ nền + chấm tô màu → Andy liếc ("đúng là nền lành có chấm nâu?").
5. Ghi cột Hydro vào T2-S0 + dòng chấm nền vào T2-S16 / T2-D1 (YAML → Excel) + sổ cái.

**Tiêu chí** (cho câu "chấm nâu Hydro có khác chấm đen LineVue không")
| Kết luận | Điều kiện |
|---|---|
| **KHÁC MÀU** | Δb* (vàng–nâu) hoặc Δa* chấm Hydro khác chấm LineVue: AUC ≥ 0,75, cận dưới > 0,65 |
| **GIỐNG** | mọi đặc trưng màu AUC < 0,65 → 1 định nghĩa "chấm nền" chung 2 bộ |
| **CHƯA RÕ** | ở giữa |

**Giới hạn biết trước:**
- Nền Hydro có thể còn vết chưa vẽ (Andy: nhiều deposit chưa vẽ). Cửa sổ giữa dải + không chạm box chỉ giảm bớt, không loại hết. Tấm hình để Andy liếc.
- Chấm LineVue để so lấy từ T2-S16 (18 vết, đo trên vết đơn, phần lớn Q4). Chỉ so **mô tả**, không dùng chọn ngưỡng.
- Sợi Hydro 33 px TẠM.

## 3. Cách chạy
`python experiments/ALN-EXP-077_20261110_BE_MAT_CHUAN_HYDRO/be_mat_hydro.py` (viết SAU khi Andy duyệt) → `runs/ALN-EXP-077/ket_qua.json` + `figs/`. CPU, 0 USD, ~10–15 phút.

## 4. Kết quả (phiên 35, QĐ 233 — `be_mat_hydro.py`, `runs/ALN-EXP-077/ket_qua.json`)
120 khung Hydro (đủ 3 cáp, 11 lượt quay) → **600 cửa sổ nền** · LineVue đo lại cùng code trên 139 cửa sổ T2-S0 (khớp số hôm qua).

**4.1 Bề mặt chuẩn (T2-S0) — trung vị (p10–p90)**
| Đặc tính | **Hydro** | LineVue |
|---|---|---|
| vân đồng hướng (coh) | 1,02 (0,96–1,08) | 1,00 (0,99–1,02) |
| mật độ cạnh | 1,02 (0,95–1,10) | 1,01 (0,79–1,27) |
| **độ nhám** | **1,03 (0,95–1,10)** | 1,06 (0,92–1,20) |
| chênh sáng | +0,5 (−3,6–+4,2) | +5,4 (−3,7–+21,8) |
| bóng mịn | 0,14 (0,09–0,21) | 0,12 (0,03–0,42) |
| **chấm tối / sợi²** | **0,33 (0–1,32)** | 0,17 (0–2,05) |
| khối tối | 0,06 (0,01–0,10) | 0,03 (0–0,06) |
→ Nền Hydro **đều hơn nhiều** (dải p10–p90 hẹp 2–5 lần, quay trong nhà, đèn đều). Nhám ngang LineVue. Chấm nhiều hơn khoảng 2 lần / sợi².

**4.2 Chấm nền** (Hydro 1.694 chấm · LineVue 612 chấm, cùng luật đếm)
| | Hydro | LineVue | AUC [cận dưới] |
|---|---|---|---|
| chấm / cửa sổ | 2 (0–8) | 1 (0–12) | — |
| cỡ (**px**) | **8 px** (p90 43) | **8 px** (p90 43) | — |
| cỡ (sợi²) | 0,007 | 0,002 | 0,85 [0,78] (do độ phân giải: sợi Hydro 33 px, LineVue ~69 px) |
| ΔL* (tối) | −40 | −49 | 0,58 [0,34] |
| **Δa* (đỏ)** | **+2,8** | −0,3 | **0,71 [0,61]** |
| Δb* (vàng) | −3,6 | 0,0 | 0,69 [0,55] — Hydro **ít vàng hơn** |
| C* | 6,6 | 9,2 | 0,61 |

**Nhận xét:**
- **Màu: CHƯA RÕ** theo tiêu chí. Chấm Hydro **đỏ hơn** (Δa* +2,8, gần tách 0,71) nhưng không vàng hơn. Chấm LineVue **tối hơn** (ΔL* −49 so với −40) nhưng yếu (0,58). Hai điểm này khớp **hướng** Andy nhận xét ("Hydro nâu, LineVue đen hơn"), chỉ chưa đủ mạnh để làm luật.
- **Cỡ chấm tính theo pixel giống hệt nhau (8 px)**. Khác biệt khi tính theo sợi² chỉ do độ phân giải. Vì vậy ngưỡng cỡ T2-S16 (**0,014 sợi²**) gọi **30 % chấm nền Hydro** là deposit (LineVue chỉ 9 %). Ngưỡng cỡ cho chấm phải đặt **theo px hoặc riêng từng bộ**.
- ⚠️ **Giới hạn cách đếm chấm** (cũng là của T2-S0 LineVue hôm qua): hình [cua_so_nen.png](figs/cua_so_nen.png) cho thấy nhiều "chấm" là **mẩu khe tối giữa 2 sợi** (C02_B01: 12 chấm dọc khe). Ô C02_A01 / C02_A03 / C03_B03 thì trúng chấm nâu rải rác như Andy khoanh. Cần bỏ chấm nằm trên khe (mask khe pixel v3) rồi mới chốt mật độ chấm.

![cửa sổ nền](figs/cua_so_nen.png)
![màu chấm](figs/mau_cham.png)

## 5. Kết luận — **T2-S0 cột Hydro: CÓ (mô tả)** · màu chấm Hydro ↔ LineVue: **CHƯA RÕ** (Hydro đỏ hơn, LineVue tối hơn — yếu)
1. Bề mặt chuẩn Hydro đã có số (bảng 4.1), ghi vào T2-S0. Nền Hydro đều → dải "bình thường" hẹp hơn LineVue, nên phải **dùng dải riêng từng bộ**.
2. Chấm nền cùng cỡ pixel ở 2 bộ → ngưỡng cỡ deposit ↔ chấm (T2-S16) phải đổi đơn vị (px) hoặc đặt riêng từng bộ trước khi dùng cho Hydro.
3. Việc tiếp (đề xuất, chưa làm): đếm lại chấm **sau khi bỏ khe sợi** → mật độ / màu chấm sạch → rồi so deposit ↔ chấm nền cùng đơn vị vết đơn (EXP-073).
Gold Hydro chưa chia → mọi số là mô tả, không chốt ngưỡng.

## 6. Lịch sử
| Phiên bản | Ngày | Thay đổi |
|---|---|---|
| v0.2 | 2026-11-10 | Phiên 35 — APPROVED QĐ 233 → chạy: §4 kết quả + §5 kết luận |
| v0.1 | 2026-11-10 | DRAFT phiên 35 — Andy: tìm bề mặt chuẩn Hydro trước; LineVue đã có T2-S0 |
