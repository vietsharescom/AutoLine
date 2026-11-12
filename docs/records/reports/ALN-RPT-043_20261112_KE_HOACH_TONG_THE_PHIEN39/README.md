# ALN-RPT-043 — Kế hoạch tổng thể sau góp ý Andy phiên 39: từng thử nghiệm · dữ liệu · nguồn lực · mục đích · kết quả mong đợi
ID: ALN-RPT-043 | Version: v0.1 | Status: DRAFT — chờ Andy | Date: 2026-11-12
Truy vết: SRS-S1-004 · QĐ 107 / 109 / 164 / 174 / 176 / 177 / 191 / 192 / 201 / 209 / 250 · [ALN-RPT-039](../ALN-RPT-039_20261112_HANG1_B3_CHI_RF/README.md) · [ALN-RPT-038 §9](../ALN-RPT-038_20261111_TONG_KET_PHIEN36_VA_KE_HOACH/README.md) · [ALN-RPT-041](../ALN-RPT-041_20261112_SO_SANH_TOT_NHAT/README.md) · [ALN-RPT-042](../ALN-RPT-042_20261112_MEETING_Y_CHINH/README.md) · [REF-016](../../references/ALN-REF-016_20261107_PROTOCOL_VE_BOX_LINEVUE_V1.md) · EXP-045 / 062 / 064 / 072 / 081 / 083 / 092
Owner: Andy Phan | Author: Claude AutoLine | Đọc: Andy (nội bộ, tiếng Việt) | Bước pipeline: 8 (Good enough?) → 9 (Stage 1)
Yêu cầu: Andy phiên 39 — *"những ý kiến đề xuất của claude ở trên tôi đã có ý kiến, viết lại chi tiết từng kế hoạch tổng thể và chi tiết sẽ thử nghiệm gì, data gì, nguồn lực cần gì? mục đích thử nghiệm và mong đợi kết quả là gì?"*

> Đây là **kế hoạch**, chưa phải README thử nghiệm. Mỗi thử nghiệm (KH-2 … KH-5) vẫn cần README EXP riêng, Andy duyệt trước khi chạy (QĐ 109). Số "mong đợi" là ước lượng có nguồn, không phải cam kết.

## 0. Tóm tắt một bảng

| KH | Việc | Loại | Dữ liệu | Nguồn lực | Mục đích | Mong đợi | Trạng thái sau góp ý Andy |
|---|---|---|---|---|---|---|---|
| **1** | Đổi nháp Stage 1 → Hạng 1 (ALN-268) | QĐ + sửa cấu hình | không cần mới | Claude · CPU · 0 USD · 1 lượt | Nền chung cho mọi thử nghiệm sau + ALN-030 | Q4: thao tác 4,19 → 2,59 / ảnh · F1 0,23 → 0,32 (đã đo) | Chờ Andy QĐ (có thể hoãn, nhưng chặn KH-6) |
| **2** | Vùng xước dày đặc — tìm K theo luật V8 có sẵn (ALN-243 / 210) | Thử nghiệm | đáp án + dự đoán Hạng 1 đã lưu: pilot 23 ảnh / 76 vết · Q4 30 ảnh / 55 vết | Claude · CPU · 0 USD · vài phút chạy | Giảm xoá box nhỏ trong vùng dày đặc | Thao tác giảm ≥ 0,18 / ảnh trên Q4 (trần −1,36, EXP-064) | **Giữ luật REF-016 V8 / V8b, chỉ tìm K** (Andy: không đổi luật) |
| **3** | Vết dài vỡ mảnh — đo khe thật trước (ALN-219) | Chẩn đoán → có thể thử nghiệm | như KH-2 | Claude · CPU · 0 USD | Biết vì sao luật 0,5 sợi chưa gộp hết | Tỉ lệ a / b / c; nếu c nhiều → dừng | **Không nới khe > 0,5 sợi** (Andy: luật V2 / V6b) |
| **4** | 1 trạng thái "xám" thay 6 chữ cờ (ALN-209) | Thử nghiệm | Hạng 1 trên pilot · Q4 · L01 · E2 | Claude · CPU · 0 USD | Người nhìn ít, nhận ra nhanh | Có thể KHÔNG ĐẠT (EXP-081: cờ không bật ở L01 / E2) | **Bỏ chữ cờ** (Andy: mỗi lỗi mỗi chữ rối) |
| **5** | Chuẩn hoá ảnh LineVue — tô nền (bước 3, EXP-028) | Đo trước → thử nghiệm sau | mask dải cáp có sẵn + Hạng 1 | CPU đo; GPU máy Andy nếu train | Bớt box rác ngoài cáp | Chỉ mở nếu ≥ 20 % box rác Hạng 1 ở ngoài / mép dải | Hoãn tới sau KH-2 |
| **6** | Nghiệm thu E3 một lần (ALN-030 / EXP-080) | Nghiệm thu | gold E3 20 ảnh / 60 vết (`7c8fbdf640b8`) | Claude · CPU · 0 USD | Số chính thức cho bàn giao L1 | F1 @0,3 cỡ Q4 (≈ 0,3) | Sau KH-1 (+ KH-2 nếu đạt) |
| ~~7~~ | ~~Vẽ mù lại đáp án Q4 / E3~~ | — | — | — | — | — | **Rút** — trái QĐ 191 (bỏ vẽ mù) + QĐ 192 (không giao CVAT) |

**Thứ tự đề xuất:** KH-1 (QĐ) → bước 0 chung KH-2 / KH-3 (đọc nhãn) → KH-2 → KH-3 (nếu bước 0 cho phép) → KH-4 → khoá cấu hình → KH-6 → KH-5.
**Andy cần làm:** quyết KH-1 · duyệt từng README. **Không** giao vẽ / chấm CVAT (QĐ 192).

## 1. Dữ liệu dùng chung

| Bộ | Cỡ | Vai trò | Ghi chú |
|---|---|---|---|
| pilot T11 | 23 ảnh · 76 vết | **chọn** ngưỡng (OOF, RF 2 seed) | Đã dùng nhiều lần; chỉ để chọn |
| Q4 | 30 ảnh · 55 vết | **kiểm một lần** mỗi thử nghiệm (RF 3 seed) | Cùng video pilot, khác khung |
| L01 · E2 | 10 · 10 ảnh | kiểm cờ (KH-4) | L01 nhãn người sửa từ nháp (nghiêng theo máy) |
| gold E3 | 20 ảnh · 60 vết · 20 vùng bất định | **chỉ KH-6**, một lần | Không dùng chọn cấu hình |
| Dự đoán đã lưu | RF `p23_hydro1_s0` + GPT v2.3 lượt 0 (EXP-092) | đầu vào mọi KH | Không train, không gọi GPT mới |
| `soi_px.json` | bề rộng sợi A 69 · B 56 · C 44 px | đổi px ↔ sợi | EXP-044, sha `1f26bfb6…` |

Không dùng: nhãn / số LineVue v1.5 (QĐ 92) · gold Hydro (chưa chia, ALN-025).
Thước đo mọi KH: P / R / F1 @IoU 0,3 (số chính, QĐ 161) + 0,5 · **thao tác / ảnh** (kéo + xoá + vẽ thêm, cách đếm RPT-039 §2) · R tâm (vết mất) · KTC 95 % bootstrap theo video · ngưỡng lợi tối thiểu (MDE) EXP-062: pilot 0,28 · Q4 0,18 thao tác / ảnh.
Ghi chú thước: EXP-045 thấy 22 % box "xoá" là vết thật đáp án chưa vẽ → P báo cáo **thấp hơn thực tế**; ghi cạnh số P, không sửa đáp án (thay KH-7).

## 2. KH-1 — Đổi nháp Stage 1 sang Hạng 1 (ALN-268)
- **Làm gì:** `configs/stage1_nhap.yaml`: bỏ trùng bằng IoU thay IoMin (NMS + U2) · `khong_gpt: true` từ lô 2. Cold start (lô đầu) giữ GPT zero-shot như bộ FINAL.
- **Kiểm:** chạy lại Hạng 1 trên pilot + Q4 phải ra đúng số RPT-039 (tái lập) · `tests/test_bo_chot.py` xanh · cập nhật lưu đồ FINAL + CONS-040 ghi chú + sổ cái cùng lượt.
- **Nguồn lực:** Claude, CPU, 0 USD, 1 lượt.
- **Mục đích:** một cấu hình nền duy nhất để KH-2…6 so cùng gốc; không khoá sha nghiệm thu trên cấu hình sẽ bỏ.
- **Mong đợi (đã đo, V0):** Q4 P 0,16 → 0,27 · R 0,39 → 0,38 · F1 0,23 → 0,32 · thao tác 4,19 → 2,59. Giá: R pilot 0,55 → 0,42 (mất vết chỉ GPT thấy).
- **Nếu hoãn:** không mất gì, nhưng KH-6 phải chờ (gold E3 chỉ chấm một lần) và lô Stage 1 mới vẫn chạy B0.

## 3. KH-2 — Vùng xước dày đặc: tìm K theo luật đã có (ALN-243 / ALN-210)
**Luật giữ nguyên** — REF-016 V8 / V8b v1.3 (QĐ 176 / 177): lỗi trước · vết rõ riêng → box riêng · li ti cùng loại, khe < 0,5 sợi, không tách được → 1 box vùng `day_dac` · nhiều loại → mỗi loại 1 vùng · chấm vùng riêng (§3.4). Còn mở: **K** (bao nhiêu vết thì là dày đặc) và **X %** (độ phủ để vùng tính trúng).

**Bước 0 (chung KH-2 / KH-3) — đọc nhãn, chưa chạy model:** trong đáp án pilot + Q4 đếm: box có `day_dac` / `region_box` · box dài trùm đoạn (`gt_rong`, trái V6b) · box từng vết. *Lý do:* chú thích Q19 ở RPT-042 nói người vẽ "1 box dài trùm mỗi đoạn hỏng" — nếu đáp án là box trùm chứ không phải box vùng V8, chọn K theo đáp án sẽ học theo nhãn sai luật.
- Bước 0 có đủ box vùng (≥ 10 vùng) → làm tiếp bước 1.
- Không đủ → **dừng KH-2**, báo Andy: thiếu đáp án theo V8, không chọn K bằng máy được (không giao Andy vẽ — QĐ 192); giữ phiếu 40 ô EXP-072 làm phương án nếu Andy muốn tự chấm.

**Bước 1 — thử nghiệm (README EXP-072 v0.2 hoặc EXP mới):**
- Đầu vào: box Hạng 1 đã lưu.
- Luật máy theo đúng V8: nhóm box cùng dải cáp, khe giữa box < 0,5 sợi, số box trong nhóm ≥ K → thay bằng 1 box vùng ôm sát hợp các box (V9). K ∈ {2, 3, 4, 5}.
- Chọn K trên pilot: thao tác / ảnh thấp nhất, điều kiện R tâm giảm ≤ 0,02. Q4 chấm **một lần** với K đã chọn.
- Chấm hai cách: cách chung (số cũ) + cách vùng riêng REF-016 §3.4 (luôn báo cả hai).
- Hình trước / sau: Q19, Q21 + 6 ảnh nhiều thay đổi nhất.
- **Nguồn lực:** Claude, CPU, 0 USD, vài phút chạy; code + test trước.
- **Mục đích:** bớt việc xoá từng box nhỏ trong vùng dày đặc (Q19: đáp án 2 vết, máy 10 box).
- **Mong đợi:** trần EXP-064 (gộp đúng tuyệt đối, trên B0) Q4 −1,36 thao tác / ảnh, P 0,16 → 0,32. Trên Hạng 1 thật sẽ thấp hơn — **đạt khi Q4 thao tác giảm ≥ 0,18 / ảnh (MDE), cận trên KTC < 0, R tâm giảm ≤ 0,02**; lợi 0 < giảm < 0,18 = chưa rõ; tăng = không đạt.

## 4. KH-3 — Vết dài vỡ mảnh: đo khe thật trước (ALN-219)
**Luật giữ nguyên** — V2 / V6b (QĐ 164): khe ≤ 0,5 sợi → 1 box; > 0,5 → tách. Máy đã có `gop_vet_dai: khe_soi: 0.5`. Đề xuất cũ "nới khe > 0,5" (EXP-064 §5) **bỏ**.

**Chẩn đoán (CPU, 0 USD):** lấy các vết "vỡ mảnh" (≥ 2 box máy trong một box đáp án) của Hạng 1 trên pilot + Q4, đo giữa từng cặp mảnh kề nhau:
| Nhóm | Điều kiện đo | Nghĩa | Hướng |
|---|---|---|---|
| a | khe ≤ 0,5 sợi nhưng chồng ngang < 50 % (lệch trục) | luật gộp bỏ sót | sửa điều kiện cùng trục, giữ 0,5 sợi |
| b | khe > 0,5 sợi nhưng pixel trong khe vẫn là vết (tương phản ≥ 0,30, QĐ 217) | vết liền, máy sót đoạn giữa | gộp khi khe có pixel vết |
| c | khe > 0,5 sợi, khe sạch | **đáp án sai V6b**, máy đúng | không gộp; ghi vào thước |
- **Mục đích:** biết lợi thật của gộp mảnh trước khi viết luật.
- **Mong đợi:** chưa biết tỉ lệ. Quyết theo số: a + b ≥ 50 % số cặp → README thử nghiệm luật a / b (chọn pilot, Q4 một lần, cùng tiêu chí KH-2). c chiếm đa số → **dừng ALN-219**, ghi "P / R bị đáp án `gt_rong` kéo thấp".
- Chạy cùng bước 0 KH-2 (cùng dữ liệu); có thể trùng box với KH-2 → báo phần chồng.

## 5. KH-4 — Một trạng thái "xám" thay 6 chữ cờ (ALN-209)
**Thay đổi theo Andy:** bỏ `khong_thay_vet` · `moc_bui` · `xem_deposit_moc` · `sat_nguong` · `xem_crushed` · "người xem". Người chỉ thấy 2 loại: **box lỗi** (màu theo lớp) · **box xám không chữ** = "máy nghĩ không phải lỗi".
- **Làm gì:** đo lại 2 dòng bảng đặc tính T2-S15 (không có vệt lệch ≥ 0,30, dài ≥ 0,15 sợi) và T2-S16 (vùng tối < 0,014 sợi², C* ≥ 10) **trên chính box Hạng 1** (bài học EXP-083: đo trên đúng loại box sẽ áp). Box qua một trong hai → xám.
- **Dữ liệu:** pilot (chọn) · Q4 · L01 · E2 (kiểm).
- **Tiêu chí bật xám:** trên Q4 + L01 + E2 gộp: ≥ 90 % box xám là rác thật **và** vết thật bị xám ≤ 2 % số vết. Không đạt → **không hiện gì thêm** (ẩn tính năng, không thêm chữ).
- **Nguồn lực:** Claude, CPU, 0 USD.
- **Mục đích:** người lướt nhanh box nghi rác, không phải đọc chữ.
- **Mong đợi (trung thực):** có thể KHÔNG ĐẠT — EXP-081: P 1,00 / 0,93 chỉ trên pilot, bắt 10–13 % rác; L01 / E2 không bật hoặc sai. Lợi tối đa nhỏ (≈ 0,1–0,3 thao tác / ảnh).
- **Lớp "cảnh báo" train riêng:** chưa làm — cần box bụi / mốc đã vẽ (không giao Andy, QĐ 192); chỉ mở khi có nguồn nhãn sẵn.

## 6. KH-5 — Chuẩn hoá ảnh LineVue: tô nền (bước 3, ALN-166 / EXP-028)
- **Đo trước (CPU, 0 USD, vài phút):** trên Hạng 1 pilot + Q4, tỉ lệ box rác có tâm **ngoài dải cáp** hoặc trong dải mép 0,25 sợi (mask dải cáp có sẵn).
- **Quyết:** ≥ 20 % box rác ở ngoài / mép → viết README EXP-028 v0.2 (tô nền màu tương phản, train RF trên ảnh tô nền, so không tô); < 20 % → giữ hoãn, ghi lý do.
- **Nguồn lực nếu mở:** GPU máy Andy (RTX 2060, QĐ 201), 0 USD, vài giờ train.
- **Mục đích:** bớt box rác do nền đất / cột. **Mong đợi:** chưa có số — bước đo trước sẽ cho trần.

## 7. KH-6 — Nghiệm thu E3 một lần (ALN-030 / EXP-080)
- **Điều kiện mở:** KH-1 có QĐ; KH-2 xong (đạt thì gộp vào cấu hình, không đạt thì bỏ) — chốt **một** cấu hình rồi mới khoá sha.
- **Làm gì:** khoá sha cấu hình + README nghiệm thu (EXP-080 sửa theo Hạng 1) → Andy duyệt → chạy **một lần** trên gold E3 → báo cáo + Word + sổ cái.
- **Dữ liệu:** gold E3 `runs/ALN-176/cvat/gold_e3_khoa_20261105_qd138.json` (20 ảnh · 60 vết · 20 vùng bất định bỏ qua).
- **Nguồn lực:** Claude, CPU, 0 USD (Hạng 1 không cần GPT).
- **Mục đích:** số chính thức cho bàn giao mức L1 + so với vẽ tay.
- **Mong đợi:** F1 @0,3 cỡ Q4 (≈ 0,3); thao tác / ảnh vẫn có thể > vẽ tay (Q4: 2,59 so 1,83) → kết luận cuối cần giờ thật trong CVAT do Kinectrics đo.

## 8. Việc không làm (đã có bằng chứng)
Claude nhìn ảnh / duyệt box (EXP-084…093, không ổn định) · luật pixel lọc box (QĐ 238) · phóng box đều (EXP-064 T3 < MDE) · gỡ hết chặn (EXP-092 e / f: 8–100 thao tác / ảnh) · train lại RF ngay (EXP-063: 4 lần thua p23 — chờ nhãn Stage 1) · vẽ mù lại đáp án (QĐ 191 / 192).

## 9. Lịch sử
| Phiên bản | Ngày | Thay đổi |
|---|---|---|
| v0.1 | 2026-11-12 | DRAFT phiên 39 — gom các đề xuất trong phiên + góp ý Andy (giữ luật 0,5 sợi · giữ luật V8 chỉ tìm K · bỏ chữ cờ · rút vẽ mù · hỏi lợi ích / hoãn Hạng 1 · khi nào làm bước 3) |
