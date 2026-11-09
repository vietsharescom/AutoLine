# ALN-EXP-063 — Đ2: train lại RF-DETR `p23` trên nhãn pilot lớp QĐ 138 + vết chưa vẽ, chấm ở đầu ra detector
ID: ALN-EXP-063 | Version: v0.2 | Status: DONE — KHÔNG ĐẠT (QĐ 210 APPROVED; V0) | Date: 2026-11-09
Truy vết: SRS-CS-004 · SRS-S1-004 · QĐ 138 / 201 / 209 · [ALN-RPT-035](../../docs/records/reports/ALN-RPT-035_20261109_TONG_KET_CAI_TIEN_NHAP/README.md) §5.1 (Đ2) · [EXP-049](../ALN-EXP-049_20261108_TRAIN_LAI_RFDETR_P33/README.md) · [EXP-051](../ALN-EXP-051_20261109_TRAIN_KHONG_L01/README.md) · [EXP-053](../ALN-EXP-053_20261109_CHAN_DOAN_GATE_12BOX/README.md) · [EXP-060](../ALN-EXP-060_20261109_VET_CHI_GPT_BAT/README.md) · [EXP-062](../ALN-EXP-062_20261109_RESET_DO_LAI_NEN/README.md) (cách chấm C0b · luật A / B / C / D) | Bước pipeline: 8
Owner: Andy Phan | Author: Claude | Chạy: chưa có (viết sau khi duyệt) | Phần nặng: `runs/ALN-EXP-063/`
Dự án: AutoLine (project_id: autoline) | Train? **CÓ — GPU máy Andy (RTX 2060), 0 USD, không GPT** (QĐ 201) | Gộp nguồn train? Hydro chỉ qua trọng số khởi tạo (như `p23`) | Chỉ số chính: **điểm RF trên vết thật yếu + đường cong C0b** (đầu ra detector); thao tác / ảnh qua B0 báo kèm
Stage: 0
Backlog: **ALN-217** · CT-026

## 1. Mục tiêu
**Một giả thuyết:** RF chấm thấp vết thật — nhất là **crushed** (EXP-060: 15 / 18 vết "chỉ GPT bắt" có box RF ôm vết nhưng điểm < 0,10; 11 / 18 crushed) — vì checkpoint `p23` học **lớp pilot bản cũ** (9 ảnh P02 · P05 · P10 · P11 · P12 · P14 · P22 · P23 · P24 có crushed khác định nghĩa QĐ 138 — EXP-049 §2) và thiếu 12–13 vết chưa vẽ. Sửa **chỉ nhãn**, giữ nguyên công thức → nếu giả thuyết đúng, điểm RF của vết thật tăng, tách khỏi rác tốt hơn ở **đầu ra detector**.

**Khác EXP-049 / 050 / 051:** ba lượt đó đã có vết chưa vẽ nhưng **vẫn lớp pilot cũ** và **chỉ chấm qua B0** (pipeline đã chỉnh theo `p23` — EXP-053: ở ngưỡng theo box 4 model gần trùng). EXP-063 đổi **lớp theo QĐ 138** và chấm **C0b** cạnh B0.

## 2. Kế hoạch (khoá trước khi chạy)
### 2.1 Dữ liệu train
- pilot **23 ảnh** (bỏ P17 / P19 — QĐ 114), nhãn **`runs/ALN-176/cvat/pilot_t11_khoa_20261105_qd138.json`** (toạ độ trùng bản cũ, lớp theo QĐ 138) — kiểm sha + đếm lớp trước khi train, ghi vào báo cáo.
- \+ **12 vết chưa vẽ pilot** (EXP-045, nguồn `may_andy_xac_nhan`, như EXP-051) — không có lớp → lớp tạm `long scratch` như EXP-049; chấm không theo lớp cho các vết này.
- **Không** L01 (EXP-051: L01 không phải nguyên nhân chính) · **không** âm khó · **không** E2 · E3 · Q4 · `_09` · `_14`.
- Đổi **một** thứ so `p23`: nhãn (lớp QĐ 138 + 12 vết). Ghi bảng so: số box theo lớp `p23` vs EXP-063.

### 2.2 Công thức (y hệt `p23_hydro1`, EXP-027 / 049)
RFDETRSmall · khởi tạo `rfdetr_hydro_cal_production` (Hydro 1 lớp, sha `df4ef674…`) · đầu 4 lớp · ô 512 chồng 10 % dọc dải cáp · lặp lớp hiếm × 2 · 15 epoch · batch 2 × 8 · lr 1e-4 · **checkpoint cuối** (không chọn) · guard `preflight("train")`.

### 2.3 Lượt chạy
| Phần | Lượt | Dùng để |
|---|---|---|
| **OOF pilot** — 5 fold **theo video** như dự đoán OOF `p23` hiện có (EXP-022 / 026), seed 0 / 1 / 2 | 15 | **bắt buộc**: chỉ pilot có crushed (Q4 không có crushed — RPT-035 H3) |
| **Cả pilot** → chấm Q4, seed 0 / 1 / 2 | 3 | so `p23` trên Q4 (chỉ chẩn đoán — Q4 đã xem nhiều lần) |
Đối chứng: `p23` OOF pilot (seed 0 / 1 đã có; **seed 2 train thêm 5 fold** nếu chưa có — kiểm kê trước, ghi rõ) và `p23` Q4 seed 0 / 1 / 2 (đã có).

### 2.4 Chấm (cùng code EXP-062 khi có; không thì cùng `gv.thao_tac` / `S0._cham` như EXP-059)
- **(A) Điểm RF trên vết thật yếu:** 18 vết EXP-060 + mọi vết crushed pilot — điểm RF cao nhất có tâm trong vết, `p23` vs EXP-063, ghép cặp theo vết.
- **(B) Đầu ra detector C0b:** đường cong thao tác / ảnh ↔ R tâm · R@0,3 · P@0,3 theo ngưỡng box t ∈ {0,01 · 0,05 · 0,10 · 0,20 · 0,30}; theo lớp (crushed riêng); tách ảnh có vết / ảnh trống.
- **(C) Qua pipeline:** B0 và S3 — thao tác / ảnh · P / R · R tâm · vết mất (số đếm + ID).
- **(D) Độ bất định:** Δ ghép cặp theo ảnh, bootstrap cụm theo video; seed báo riêng.
- Báo kèm dòng cộng dồn so mốc CKP-20261109 (RPT-035 §6) + tham chiếu vẽ tay = số vết / ảnh.

### 2.5 Kết luận (luật đề xuất EXP-062 §2.6 — khoá trước)
| Mức | Điều kiện (OOF pilot là tập chính; Q4 báo kèm) |
|---|---|
| **A — có bằng chứng** | (A) điểm RF vết crushed tăng (KTC ghép cặp theo video > 0) **và** (B) ở cùng thao tác C0b, R tâm không thấp hơn `p23` quá 1 vết / 76 và P@0,3 cao hơn (KTC > 0) |
| **B — tín hiệu tích cực, chưa đủ** | cùng chiều ở ≥ 2 / 3 seed nhưng KTC chứa 0 |
| **C — có hại** | R tâm C0b thấp hơn `p23` > 2 vết / 76, hoặc điểm crushed giảm |
| **D — không kết luận** | lỗi dữ liệu / tái lập (vd nhãn không khớp sha, OOF không đủ fold) |
Dù A: **không** tự đổi checkpoint vận hành — Andy quyết. Biên "1 / 2 vết" là quản trị (chờ GPT / EXP-062 đề xuất biên không thua kém chính thức).

### 2.6 Cách chạy — Andy chọn
- **(a)** sau EXP-062 (đúng thứ tự "tìm lỗi gốc trước", chậm ~½ ngày).
- **(b) song song EXP-062** — Claude đề xuất: một giả thuyết, chỉ đổi nhãn, không thêm rule → không trái QĐ 209; GPU train EXP-063 trong khi EXP-062 chạy CPU; EXP-062 vẫn dùng để đọc kết quả.

### 2.7 Thời gian + chi phí (V1)
Train ~500 s / lượt (EXP-051) → 18 lượt ≈ **2–2,5 giờ** (+ 5 lượt nếu `p23` seed 2 OOF chưa có, ~40 phút) · suy luận + chấm ~20 phút · 0 USD. Ổ đĩa: kiểm trống ≥ vài GB trước (bài học QĐ 116).

### Giới hạn gold E3
`CUNG_VIDEO_KHAC_KHUNG`: gold E3 cùng lượt quay với pilot, khác cụm khung. Thí nghiệm này **không** chấm E3 (giữ nghiệm thu cuối — QĐ 154 / 192). Nhãn LineVue v1.5 LVL không dùng (QĐ 92). Q4 cùng ~15 video → chỉ chẩn đoán.

## 3. Cách chạy (sau khi duyệt)
1. Kiểm kê: sha nhãn QĐ 138 · đếm lớp `p23` vs mới · fold OOF hiện có · ổ đĩa.
2. Test trước (`tests/test_train_lai_qd138.py`): nạp đúng tệp QĐ 138 (không `A.nap()` bản cũ — bẫy EXP-049) · 9 ảnh đổi lớp · không ảnh cấm (P17 / P19 · E3 · Q4 · `_09` · `_14`) · fold theo video khớp `p23`.
3. `python scripts/run_exp.py ALN-EXP-063 -- python experiments/ALN-EXP-063_20261109_TRAIN_LAI_NHAN_QD138/t63.py --buoc train` (GPU) → `--buoc cham` (CPU).
4. Báo cáo §4–§6 + sổ cái cùng lượt.

## 4. Kết quả
**Nhật ký chạy (V0):**
- `du_lieu`: nhãn QĐ 138 sha `8477c301…7d03`; **21 box crushed → long scratch ở 10 ảnh** (9 ảnh train + P19); lớp train cũ long scratch 35 · crushed 32 · deposit 8 · welded 1 → mới long scratch 67 · crushed 12 · deposit 8 · welded 1 (gồm 12 vết audit lớp tạm).
- Lượt train 1 (`20261109t152527z-7b46b1`) dừng sau 3 / 20 model: **guard R20 chặn** — tập valid fold 4 / 5 chứa ô P19 / P17 (cùng cụm gold E3). Sửa: bỏ P17 / P19 khỏi valid và khỏi ảnh dự đoán OOF (pilot chấm 23 ảnh như mọi EXP). Fold 1–3 không đổi → 3 model đã có giữ nguyên.
- **Lệch kế hoạch §2.3:** `p23` cũ seed 2 fold 4 / 5 **không train lại được** (tập cũ `dataset_T1_f4 / f5` chứa P17 / P19 → R20) → so ghép cặp OOF dùng **seed 0 / 1**; `moi` seed 2 báo riêng.
- Model `moi` 363 s / lượt, VRAM đỉnh 4,6 GB.
- Lượt train 2 (`20261109t154322z-4fc25a`) xong 17 / 18 model `moi`, dừng ở `moi_s1_full` **sau khi train đủ 15 epoch**: rf-detr ghi đè `checkpoint_best_total.pth` bị Windows khoá tệp (WinError 5). `last.ckpt` (tệp dùng để dự đoán) có epoch 14 · step 105 = y hệt `moi_s0_full` → nhận, không train lại; `train_info.json` ghi `ghi_chu`. `t63.py` thêm nhánh: lỗi khoá tệp mà `last.ckpt` đủ epoch → nhận. Lượt 3 chạy `moi_s2_full`.

Dự đoán `20261109t171340z-4f2081` · chấm `20261109t171448z-7868eb` → [ket_qua.json](ket_qua.json). Pilot OOF 23 ảnh / 76 vết, so ghép **seed 0 / 1**; Q4 30 ảnh / 55 vết, seed 0 / 1 / 2 (V0).

**(A) Điểm RF cao nhất trên vết (moi − p23, KTC 95 % cụm video):**
| Nhóm (pilot) | Số vết | p23 | moi | Δ | KTC |
|---|---|---|---|---|---|
| tất cả | 76 | 0,254 | 0,310 | +0,056 | [0,027 · 0,084] |
| crushed (lớp QĐ 138) | 12 | 0,242 | 0,291 | +0,049 | [0,010 · 0,093] |
| crushed (lớp cũ) | 32 | 0,209 | 0,277 | +0,069 | [0,037 · 0,111] |
| vết yếu p23 (< 0,10) | 11 | 0,045 | 0,121 | +0,076 | [0,019 · 0,115] |
| deposit | 8 | 0,263 | 0,246 | −0,017 | [−0,043 · 0,070] |
Q4 tất cả 55 vết: +0,053 [0,029 · 0,079]; vết yếu 4: −0,001.

**(B) Đầu ra detector C0b — điểm rác cũng tăng:**
| Tập | Mô hình | t 0,10: thao tác · R tâm · P@0,3 | t 0,20 | t 0,30 |
|---|---|---|---|---|
| pilot | p23 | 8,74 · 0,842 · 0,222 | 3,80 · 0,599 · 0,387 | 3,02 · 0,421 · 0,489 |
| pilot | moi | 15,96 · 0,928 · 0,141 | 6,17 · 0,750 · 0,268 | 3,63 · 0,533 · 0,401 |
| Q4 | p23 | 13,30 · 0,945 · 0,101 | 4,39 · 0,812 · 0,205 | 2,22 · 0,558 · 0,307 |
| Q4 | moi | 11,34 · 0,909 · 0,096 | 5,68 · 0,806 · 0,138 | 3,41 · 0,697 · 0,183 |
Nội suy tuyến tính đường p23 tại cùng thao tác (V1): pilot 6,17 → p23 R tâm ≈ 0,716 (moi 0,750, +~2,6 vết / 76); pilot 3,63 → ≈ 0,560 (moi 0,533, −~2 vết). P@0,3 ở cùng thao tác: moi **không** cao hơn.

**(C) Qua pipeline:**
| Tập | Cấu hình | p23 thao tác · P@0,3 · R tâm | moi | Δ thao tác moi − p23 theo seed (KTC) |
|---|---|---|---|---|
| pilot | B0 | 4,63 · 0,328 · 0,737 | 5,11 · 0,294 · 0,743 | s0 +0,70 [0,12 · 1,35] · s1 +0,26 [−0,37 · 0,80] |
| pilot | S3 | 4,46 · 0,337 · 0,730 | 4,89 · 0,307 · 0,743 | s0 +0,65 [0,10 · 1,19] · s1 +0,22 [−0,43 · 0,78] |
| Q4 | B0 | 4,19 · 0,159 · 0,770 | 4,83 · 0,129 · 0,806 | +0,87 [0,30 · 1,34] · +0,53 [−0,13 · 1,03] · +0,53 [−0,03 · 1,03] |
| Q4 | S3 | 3,99 · 0,169 · 0,770 | 4,40 · 0,141 · 0,806 | +0,40 · +0,57 [0,13 · 0,93] · +0,27 |

## 5. Kết luận
**KHÔNG ĐẠT** mức A (luật §2.5). (A) điểm crushed tăng, KTC > 0 — đạt vế 1; (B) ở cùng thao tác C0b, P@0,3 **không** cao hơn và R tâm lẫn lộn (+2,6 / −2 vết tuỳ điểm) — trượt vế 2. Qua B0 / S3 moi **tệ hơn** p23 (+0,2…+0,9 thao tác / ảnh, cùng chiều mọi seed, 3 / 5 KTC > 0) → nghiêng **mức C (có hại cho vận hành)**. Giả thuyết §1 chỉ đúng một nửa: nhãn QĐ 138 làm RF **tự tin hơn trên mọi box** (vết thật và rác cùng tăng), không tách vết khỏi rác tốt hơn. **Giữ `p23_hydro1_s0` + B0** (không đổi checkpoint).

![đường cong](figs/exp063_duong_cong.png)
*Hình 1 — Cam (moi) nằm phải / dưới xanh (p23): cần nhiều thao tác hơn cho cùng R tâm; ô vuông B0, tam giác S3.*

![điểm vết](figs/exp063_diem_vet.png)
*Hình 2 — Điểm RF trên vết thật pilot tăng ở mọi nhóm trừ deposit.*

**Báo cáo Word cho Andy:** [ALN-EXP-063_BAO_CAO_v0.2.docx](ALN-EXP-063_BAO_CAO_v0.2.docx) (nguồn [BAO_CAO_EXP063_v0.2.md](BAO_CAO_EXP063_v0.2.md)).

## 6. Đánh giá, bài học
- **So với mẫu nào:** `p23_hydro1` (đường cơ sở đang vận hành) + B0, cùng ảnh, cùng chấm; khác duy nhất nhãn train.
- **Mức kém:** B0 pilot +0,48 thao tác / ảnh (+10 %), P@0,3 −0,034; Q4 +0,64 (+15 %), P@0,3 −0,030; R tâm +0,006 / +0,036 (≈ +0,5 / +2 vết) — không bù được thao tác.
- **Vì sao:** nhãn mới làm RF tự tin hơn **trên mọi box** (số box ≥ 0,10 pilot 10,9 → 18,7 / ảnh) — sửa nhãn không đổi cách RF xếp hạng vết vs rác. Giả thuyết §1 đúng một nửa (điểm vết tăng), sai nửa quan trọng (tách rác).
- **Bài học:** (1) lần train lại thứ 4 không thắng `p23` → ngừng hướng "đổi nhãn / đổi dữ liệu train nhỏ" trên 23 ảnh; (2) chỉ số "điểm RF trên vết" một mình gây hiểu nhầm — phải đọc cùng đường C0b (luật A vế 2 đã chặn đúng); (3) theo EXP-062, phần mất lớn nhất còn lại là **cỡ box máy nhỏ hơn box người** (Q4 R tâm 0,77 vs R@0,3 0,39) → Đ8 trong RPT-035 §5.
- **Giới hạn:** p23 seed 2 OOF thiếu fold 4 / 5 (R20) → ghép cặp 2 seed; 23 ảnh / ~15 video (MDE pilot ≈ 0,28 thao tác — EXP-062 D2).

## 7. Lịch sử
| Phiên bản | Ngày | Thay đổi |
|---|---|---|
| v0.2 DONE | 2026-11-09 | Chạy theo QĐ 210: 18 model, dự đoán, chấm → **KHÔNG ĐẠT** (nghiêng C); §4–§6 + 2 hình; sổ cái SC-20261109-20 |
| v0.1 DRAFT | 2026-11-09 | Andy "làm ngay từng phần cho tôi kế hoạch thử ngay" — viết từ RPT-035 §5.1 (Đ2) |
