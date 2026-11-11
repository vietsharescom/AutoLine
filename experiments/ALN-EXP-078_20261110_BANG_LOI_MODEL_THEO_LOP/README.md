# ALN-EXP-078 — K1: Bảng lỗi model theo lớp (bỏ sót · báo nhầm · sai lớp · vỡ mảnh) để chọn đặc tính kỹ thuật cần làm
ID: ALN-EXP-078 | Version: v0.3 | Status: APPROVED — QĐ 236 (Andy "chạy đi duyệt") · ĐÃ CHẠY lượt 1 (pilot + Q4; E2 lượt 2) | Date: 2026-11-10
Truy vết: SRS-CS-004 · SRS-S1-004 · QĐ 92 / 109 / 154 / 161 / 192 / 201 / 234 / 235 · [ALN-RPT-037 §5.1 K1](../../docs/records/reports/ALN-RPT-037_20261110_KE_HOACH_DAC_TINH_THEO_LOI_MODEL/README.md) | Bước pipeline: 8
Owner: Andy Phan | Author: Claude | Phần nặng: `runs/ALN-EXP-078/`
Loại: **chẩn đoán offline** | Train? **KHÔNG** · GPT? **KHÔNG** (E2 dùng box GPT đã lưu nếu có, không gọi mới) · chạy model: **chỉ suy luận B0 trên 10 ảnh E2** (GPU máy) · 0 USD (QĐ 201)
Backlog: **ALN-248**

## 0. Vị trí trong lưu đồ James + kế hoạch cũ đã có (Andy phiên 35: "tôi nhớ đã có kế hoạch chạy thử nghiệm này")
**Kế hoạch cũ liên quan — dùng lại, không làm lại (QĐ 227):**
| EXP | Làm gì | Trạng thái / kết quả chính | EXP-078 dùng lại gì |
|---|---|---|---|
| [EXP-045](../ALN-EXP-045_20261107_F1_NGUYEN_NHAN_FP_FN_AUDIT/README.md) (07–08/11) | Audit **box máy bị xoá là gì + vết máy bỏ sót là gì** — Andy gán mắt 147 ô (pilot nhóm A · L01 · Q4) | DONE — **GT AUDIT REQUIRED**: box xoá = rác thật 41 % (lớn nhất **bụi / bẩn / mốc N01 43 %**) · vết thật chưa vẽ 22 % · hình học 11 % · vết đúng 9 %; FN = **máy lệch 68 %** (thước vẽ rộng · vùng dày đặc · gộp xiên), chỉ 4 / 25 vết mờ máy không thấy | nhãn nguyên nhân Andy 147 ô = **đáp án** để kiểm cách máy tự xếp "chỗ rơi" (bước 3); mã rác N01–N10 |
| [EXP-062](../ALN-EXP-062_20261109_RESET_DO_LAI_NEN/README.md) (09/11) | RESET đo lại nền: đường cong RF trước rule, sổ thay đổi | ĐẠT — RF thấy vết, xếp hạng kém | đầu ra thô `runs/ALN-EXP-062/c0a/` |
| [EXP-064](../ALN-EXP-064_20261109_QUY_UOC_CO_BOX/README.md) (09/11) | Quy ước cỡ box + vỡ mảnh | ĐẠT — vỡ mảnh 62 % Q4 | cách đếm vỡ mảnh |
| [EXP-076](../ALN-EXP-076_20261110_CO_TIEU_CHUAN_VAO_PIPELINE/README.md) (DRAFT) | Gắn cờ tiêu chuẩn vào B0 → đo recall / precision / F1 / thao tác (K5) | chờ duyệt + QĐ luật A–D | — (chạy SAU EXP-078) |
**EXP-078 thêm cái mà các EXP trên chưa có:** tách lỗi **theo LỚP**, trên **mọi** vết / box (không chỉ mẫu 147 ô), thêm **E2**, và quy ra **thao tác người theo nhóm lỗi** — để chọn đặc tính đúng chỗ.

**Vị trí trong lưu đồ James (slide 1):**
| Ô | Tên | EXP-078 liên quan thế nào |
|---|---|---|
| 1 | Define class | **Không chạy ở đây.** Kết quả EXP-078 có thể quay lại sửa định nghĩa lớp (vd thêm nhóm "mốc / chấm" không box, "other") → QĐ riêng |
| 2 | Gold set | **Không đụng gold** — E3 để dành nghiệm thu (QĐ 235) |
| 3 → 4 | VLM tìm vật → SAM 3 | đầu ra đã có (GPT + RF + B0) — không chạy lại, trừ suy luận B0 trên E2 |
| **5** | **Good enough?** | **EXP-078 chạy ở đây** — chẩn đoán vì sao chưa "good enough" trên bộ hiệu chỉnh (pilot T11 + E2 + Q4), chọn cải tiến (K1–K5). Nghiệm thu chính thức (K6, E3) cũng ở ô này |
| 6 | Stage 1 (YES → nháp vào CVAT, người sửa) | **Data mới vào ở đây** — chỉ sau khi K6 nghiệm thu đạt (hoặc Andy cho chạy lô thử) |

**Data mới — khi nào, loại nào, đã có sẵn chưa:**
| Loại data | Có sẵn? | Dùng ở đâu, khi nào |
|---|---|---|
| LineVue có nhãn: pilot T11 25 · E2 10 · Q4 30 · E3 20 · L01 (lô thử Stage 1) | **có** | pilot + E2 hiệu chỉnh · Q4 kiểm · E3 nghiệm thu · L01 tham khảo hành vi người sửa (EXP-045 nhóm B) |
| LineVue **chưa nhãn** phần train (~1.700 ảnh / 15 video + old_defect; 703 ảnh có mask dải cáp) | **có ảnh, chưa nhãn** | ô 6 Stage 1: lô mới qua máy → người sửa → học thêm (ô 6 → Stage 2) — **sau K6** |
| LineVue video `_14` (226 ảnh, khoá test) | có, **khoá** | video mới để xác nhận (Đ5) — Andy quyết người vẽ |
| Hydro 4.798 khung nhãn chuyên gia | có | chuẩn lớp + đặc tính (EXP-067…077); **chia gold Hydro (ALN-025) chưa làm** |
| Data khách mới (Kinectrics / cáp khác) | **chưa có** | đi lại từ ô 0 (kho + manifest) → ô 1 → … |

## 1. Ý nghĩa + mục đích
Kế hoạch RPT-037 (QĐ 234) đặt đặc tính kỹ thuật **theo lỗi của model**. Hiện **chưa biết model sai nhiều nhất ở lớp nào, kiểu lỗi nào**, nên chưa biết nên làm đặc tính nào trước.
**Câu hỏi:** với cấu hình đang chạy (B0) và ứng viên S3, trên **bộ hiệu chỉnh pilot T11 OOF + E2** (QĐ 235) và Q4 kiểm nội bộ:
- mỗi lớp **bỏ sót** bao nhiêu vết;
- bao nhiêu box **báo nhầm**, và chúng rơi trên gì (chấm / khe sợi / loá / bóng / mép cáp / vết lạ chưa vẽ);
- bao nhiêu box đúng chỗ nhưng **sai lớp**;
- bao nhiêu vết bị **vỡ mảnh**.

**Mong đợi:** bảng **lớp × loại lỗi** (số vết / box + % trên tổng thao tác người phải làm) + tấm ảnh mỗi nhóm → **máy xếp hạng nhóm lỗi** theo thao tác người (K2, luật: cộng dồn ≥ 60 % tổng thao tác, tối đa 3 nhóm, bỏ nhóm < 5) — Andy chỉ xem, không phải chọn (QĐ 192). Từ đó mới viết README đặc tính đúng vai (A lọc · B tìm · C kiểm · D gộp).

## 2. Kế hoạch + tiêu chí (chốt TRƯỚC khi chạy)
**Dữ liệu** (bộ hiệu chỉnh QĐ 235 = pilot T11 + E2; Q4 kiểm nội bộ):
- **Pilot T11** 25 ảnh / 82 vết (bỏ P17 / P19 cùng cụm E3 — QĐ 114): đầu ra có sẵn `runs/ALN-EXP-062/c0a/` (2 seed OOF) + `runs/ALN-EXP-061/preds/`. GT khoá `pilot_t11_khoa_20261105_qd138.json` (+ vết đã xác nhận chưa vẽ, như EXP-062).
- **E2** 10 ảnh / 27 vết: GT khoá `runs/ALN-176/cvat/e2_khoa_20261105_qd138.json`. Chưa có đầu ra B0 → **suy luận B0 một lần** (`p23_hydro1_s0` + `stage1_nhap.yaml`, GPU máy). E2 không có trong tập học của `p23` (kiểm guard trước khi chạy). Box GPT E2: dùng nếu đã lưu, không gọi API mới (QĐ 201); thiếu thì báo riêng phần RF.
- **Q4** 30 ảnh: đầu ra có sẵn (3 seed), GT `runs/ALN-EXP-032/lo_quyet_dinh.json`.
- Cấu hình B0 = `stage1_nhap.yaml` hiện hành.
- **KHÔNG** E3 (để dành nghiệm thu chính thức K6, QĐ 235) · `_09` · `_14`. Không nhãn LineVue v1.5 (QĐ 92).

**Cách làm:**
1. Ghép box máy ↔ GT theo đúng thước đang dùng: **tâm** (`tim_vung.ghep_tam`) + IoU 0,3 (QĐ 161), Hungarian 1–1 (`score._assign`).
2. Xếp từng vết GT: **bắt đúng** · **sai lớp** (có box chạm tâm nhưng lớp khác) · **vỡ mảnh** (≥ 2 box chạm cùng vết) · **bỏ sót** (không box nào chạm tâm).
3. Xếp từng box thừa (FP) theo **chỗ rơi**, máy tự gán bằng số đo đã có:
   - **chấm / mốc** (vết đơn nhỏ, trong dải nền T2-S0);
   - **khe sợi** (dạng vạch dọc sợi);
   - **loá / bóng** (T1-15 · sáng mà vân nguyên);
   - **mép cáp** (≤ 0,25 sợi từ mép mask);
   - **vết lạ** (bất thường vượt nền T2-S0, không chạm GT — có thể là vết chưa vẽ).
4. Mọi số tính theo **lớp** (long scratch · crushed · deposit · welded · khác) và theo **nguồn box** (chỉ GPT · chỉ RF · cả hai), báo riêng từng seed + gộp, cụm theo video.
5. Quy ra **thao tác người / ảnh** cho mỗi nhóm lỗi (xoá · sửa lớp · vẽ thêm · gộp) để biết nhóm nào tốn công nhất.
6. Tấm ảnh: 12 ô / nhóm lỗi lớn nhất (để Andy liếc, không chấm).

**Kiểm cách máy xếp "chỗ rơi"** bằng đáp án EXP-045 (147 ô Andy gán): tỉ lệ khớp nhóm máy ↔ nhóm Andy trên các ô trùng; < 70 % → báo "chỗ rơi" chỉ ở mức gợi ý, không dùng chọn nhóm.

**Tiêu chí (EXP chẩn đoán — không có ĐẠT / KHÔNG ĐẠT):**
- **XONG** khi: mọi vết GT + box máy đều được xếp loại (không còn ô "chưa xếp"), tổng thao tác theo nhóm khớp số thao tác B0 đã báo (RPT-035: pilot 4,63 · Q4 4,19 / ảnh) sai lệch ≤ 2 % (E2 chưa có số cũ → báo mới).
- Nếu không khớp → ghi lý do + sửa trước khi báo.

**Giới hạn biết trước:**
- Xếp "chỗ rơi" của FP bằng số đo pixel là **máy đoán** (V1). Tấm ảnh để Andy liếc, không thay nhãn.
- Pilot 23 ảnh, Q4 30 ảnh, ~15 video → nhóm nhỏ (< 5 vết) chỉ mô tả.
- Pilot GT vẽ trước REF-017 (RPT-036) → "vết lạ" có thể là vết chưa vẽ.

## 3. Cách chạy
`python experiments/ALN-EXP-078_20261110_BANG_LOI_MODEL_THEO_LOP/bang_loi.py` (viết SAU khi Andy duyệt) → `runs/ALN-EXP-078/ket_qua.json` + `figs/`. CPU, 0 USD, ~10 phút.

## 4. Kết quả (lượt 1, 11/11 giờ máy — run `20261111t045251z-b46abf`, V0; [ket_qua.json](ket_qua.json))
**Báo cáo thử nghiệm (sơ đồ · TP / FP / FN theo nguồn · việc người · đề xuất G1–G6):** [BAO_CAO_THU_NGHIEM.md](BAO_CAO_THU_NGHIEM.md). **Phạm vi lượt 1:** pilot T11 **23 ảnh / 76 vết** OOF (2 seed, bỏ P17 / P19) + Q4 (3 seed), cấu hình B0 (`stage1_nhap.yaml` hiện hành) và S3. **E2 chưa chạy**: cần suy luận RF + box GPT E2, để lượt 2.
**Kiểm tổng:** thao tác / ảnh do EXP-078 chia nhóm = đúng số `gv.thao_tac` — pilot B0 **4,629 vs 4,63** · Q4 B0 **4,188 vs 4,189** (lệch < 0,1 %) ✅ (tiêu chí ±2 %).

**4.1 B0 — thao tác người / ảnh theo nhóm lỗi** (trung bình seed; số trong ngoặc = số lần / tập)
| Nhóm lỗi | Pilot (25 ảnh) | Q4 (30 ảnh) |
|---|---|---|
| **báo nhầm · mảng / vết lạ** (không phân được bằng hình học) | **0,98** (22,5) | **1,04** (31,3) |
| **long scratch vỡ mảnh** (xoá mảnh) | 0,33 (7,5) | **1,18** (35,3) |
| **long scratch box lệch** (kéo sửa) | 0,46 (10,5) | **0,66** (19,7) |
| **long scratch bỏ sót** (vẽ thêm) | **0,76** (17,5) | 0,32 (9,7) |
| báo nhầm · mép cáp | **0,72** (16,5) | 0,19 (5,7) |
| báo nhầm · chấm nhỏ | 0,57 (13,0) | 0,32 (9,7) |
| báo nhầm · vạch / khe | 0,41 (9,5) | 0,23 (7,0) |
| crushed (vỡ mảnh + bỏ sót + lệch) | 0,33 | — (Q4 không crushed) |
| deposit (bỏ sót + vỡ mảnh + lệch) | 0,09 | 0,24 |
| **Tổng** | **4,63** | **4,19** |

**Gộp theo loại lỗi:**
| Loại | Pilot | Q4 |
|---|---|---|
| **Báo nhầm** (xoá, mọi chỗ rơi) | 2,67 (**58 %**) | 1,79 (**43 %**) |
| **Vỡ mảnh** (xoá mảnh) | 0,46 (10 %) | 1,28 (**31 %**) |
| **Box lệch** (kéo sửa) | 0,59 (13 %) | 0,69 (16 %) |
| **Bỏ sót** (vẽ thêm) | 0,91 (20 %) | 0,43 (10 %) |
| **Sai lớp** | **không đo được** — B0 không gán lớp cho box cuối (pipeline không theo lớp) | |

![bảng lỗi B0](figs/bang_loi_b0.png)
*Hình — đỏ = nhóm ưu tiên K2 (máy chọn theo luật đặt trước); xám = còn lại.*

**4.2 K2 — máy xếp hạng ưu tiên** (luật: cộng dồn ≥ 60 %, tối đa 3, bỏ nhóm < 5)
- Pilot: báo nhầm mảng / vết lạ → long scratch bỏ sót → báo nhầm mép cáp = **53 %** (chạm trần 3 nhóm).
- Q4: long scratch vỡ mảnh → báo nhầm mảng / vết lạ → long scratch box lệch = **68 %**.
- S3 cho cùng thứ tự (pilot 4,46 · Q4 3,99).

**4.3 Kiểm luật "chỗ rơi" bằng nhãn EXP-045:** chỉ ghép được **4 ô** (tệp nhãn `sua1` có rất ít mã N; mã N chủ yếu nằm trong ghi chú) → khớp 1 / 4. **Không đủ để kiểm** → theo §2, "chỗ rơi" chỉ ở mức **gợi ý** (V1).

**4.4 Ảnh đơn giản — máy B0 ra gì trên ảnh** (Andy: "image có detect được gì? có box thế nào, mask làm sao, có tên chưa?" — [ve_anh.py](ve_anh.py), seed 0)
![pilot](figs/anh_b0_pilot.png)
![q4](figs/anh_b0_q4.png)
- **Detect:** có — phần lớn vết người vẽ có box máy chạm (xanh dương khớp / vàng lệch), nhưng thêm 2–3 box thừa / ảnh (đỏ) và có vết bỏ sót (tím đứt).
- **Box:** hình chữ nhật thẳng, thường **ngắn / mảnh hơn** box người, vết dài bị chia nhiều box.
- **Mask:** **chưa có** trong đầu ra B0 (SAM 3 thử ở EXP-030 ô 4; khối v3 pixel chưa nối vào pipeline).
- **Tên lớp:** **chưa có** — B0 không gán lớp; chữ trên ảnh chỉ là nguồn box ("GPT") hoặc "?" (RF pilot OOF không lưu lớp).

**4.5 Sơ đồ luồng + TP / FP theo nguồn** (chi tiết trong báo cáo):
![sơ đồ luồng](figs/so_do_luong.png)
![TP FP theo nguồn](figs/tp_fp_fn_nguon.png)

## 5. Kết luận — **XONG (chẩn đoán)**: lỗi tốn công nhất là **báo nhầm** + **long scratch** (vỡ mảnh / lệch / bỏ sót); deposit / crushed nhỏ; spaced **không có trong thước**
1. **Long scratch chiếm gần hết lỗi theo lớp.** Vỡ mảnh + lệch + bỏ sót long scratch = pilot 1,55 · Q4 2,16 thao tác / ảnh. → **K3 gộp mảnh** đúng hướng (Q4: nhóm số 1).
2. **Báo nhầm = 43–58 % thao tác.** Trong đó mép cáp + chấm + vạch (phân được bằng hình học) = pilot 1,70 · Q4 0,74 / ảnh → **K4a lọc nền** có chỗ gỡ. Phần lớn nhất "mảng / vết lạ" (~1 / ảnh cả 2 tập) **chưa phân được** bằng hình học: theo EXP-045, khoảng 22 % box xoá là vết thật chưa vẽ, phần còn lại là bụi / bẩn / mốc, kết cấu, bóng. → cần đo pixel (T2-S0) để tách tiếp.
3. **Spaced strand và vùng dày đặc không đo được ở đây:** thước pilot / Q4 **không có vết spaced** (lớp: long scratch · crushed · deposit · welded). Lo ngại của Andy (bỏ sót spaced) **chưa có số trên LineVue** → cần mẫu LineVue có spaced (C6) mới đo được.
4. **Sai lớp không đo được**, vì B0 chưa gán lớp cho box cuối. Nghĩa là "máy điền lớp" (QĐ 119) **chưa có trong pipeline** → việc mới cần đưa vào kế hoạch.
5. Deposit / crushed nhỏ (≤ 0,33 / ảnh) → đặc tính deposit ↔ mốc (EXP-073) **không phải ưu tiên** theo số này.

**Đề xuất cập nhật kế hoạch RPT-037 (chờ Andy):**
- K3 gộp mảnh **làm trước**.
- K4a lọc mép / chấm / vạch.
- Tách "mảng / vết lạ" bằng pixel (vai A mở rộng).
- Thêm việc "**gán lớp cho box cuối**".
- Lượt 2: E2.

Giới hạn: chỗ rơi = luật hình học máy đoán (V1, kiểm EXP-045 không đủ) · pilot dùng chọn ngưỡng nhiều lần · ~15 video · không E3.

## 6. Lịch sử
| Phiên bản | Ngày | Thay đổi |
|---|---|---|
| v0.3 | 2026-11-11 | Lượt 1 chạy (pilot + Q4): §4 kết quả + §5 kết luận; E2 để lượt 2 |
| v0.2 | 2026-11-10 | QĐ 235: bộ hiệu chỉnh = pilot T11 + E2 (thêm suy luận B0 trên E2); E3 để dành K6 |
| v0.1 | 2026-11-10 | DRAFT phiên 35 — K1 của RPT-037 (QĐ 234) |
