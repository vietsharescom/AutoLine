# ALN-EXP-032 — Tăng precision nháp Stage 0 / 1 không mất recall: audit box sai → lọc vùng cáp · lấy nháp · phân tầng đồng thuận · đồng ý cục bộ → bộ xác minh song song (DINOv2 / Qwen)
ID: ALN-EXP-032 | Version: v1.0 | Status: DONE | Date: 2026-11-04
Truy vết: SRS-S1-004 · QĐ 119 · **QĐ 121** (đồng thuận tư vấn GPT / Copilot) · [ALN-CONS-044](../../docs/records/consultations/ALN-CONS-044_20261104_CONSULTATION_REPORT_TONG_HOP_STAGE0_KET_QUA_VA_VIEC_TIEP.md) v1.1 D13 / D13.a–i · [ALN-RPT-015](../../docs/records/reports/ALN-RPT-015_20261103_THU_NGHIEM_A_RFDETR_AP_DUNG/README.md) §3b–3c · FID-000 **v0.8** §3.15 (N1–N4, N9, N10) | Bước pipeline: 8 · Gate 2
Owner: Andy Phan | Author: Claude | Chạy (sau APPROVED): `python scripts/run_exp.py ALN-EXP-032 -- python experiments/ALN-EXP-032_20261104_TANG_PRECISION_NHAP/tp.py --buoc <audit|loc|xacminh|cham>` | Phần nặng: `runs/ALN-EXP-032/` (ngoài git)
Dự án: AutoLine (project_id: autoline) · Backlog **ALN-169** | Train gộp nguồn? **KHÔNG** (bộ xác minh học từ crop pilot LineVue; không train detector) | Chỉ số chính: **P @ IoU 0,5** và **R @ IoU 0,5** của nháp (FID-000 §3.5 / N1), kèm `fp_xoa` / `fp_trung` / `fp_keo` (N3 v0.8)
Stage: 0

> **APPROVED — QĐ 122** (Andy "duyệt chính README v0.3", 2026-11-04; [nguồn](../../docs/records/source/20261104_andy_aln_qd122_duyet_exp032_v03.md)): chạy **bước 1 audit** (xong — §4.1). Bước 2–4 chờ README v0.4 + §7a câu 1 / 2 / 3 / 5.

<!-- Andy phiên 19 (04/11): "duyệt 0-B + 0-F" (QĐ 119) → "viết từng fid thử nghiệm theo trình tự ưu tiên". Phiên 20: "cần tư vấn cụ thể fid nào thì cần trình bày chi tiết trong đó" → v0.2 tự đủ, gửi GPT / Copilot → "duyệt cập nhật vào đồng thuận. ý kiến đề xuất cuối cùng claude" (QĐ 121) → v0.3.
     CHƯA viết code, CHƯA chạy. Các lần duyệt: README v0.3 này (chạy bước 1 audit) · README v0.4 (luật chọn + giới hạn đặt sau audit, trước bước 2–4). Tư vấn nguyên văn: tu_van/. Không đính ảnh khách; không trích số nhãn LineVue v1.5 (QĐ 92). -->

## 1. Mục tiêu
QĐ 119: AutoLine = **máy điền sẵn box + lớp + mask, người chỉ xác nhận / sửa; thước đo = công người kiểm / ảnh**. Nháp tốt nhất hiện có (gộp U2 = GPT v2.3 + RF-DETR Hydro 1, EXP-027) tìm đủ vết (R tâm 0,722) nhưng **R @ 0,5 chỉ 0,378, P @ 0,3 chỉ 0,237**, ~7 box / ảnh → người kiểm phải xoá nhiều. Precision thấp là **nút thắt vận hành số 1** (3 AI đồng ý, CONS-044). Thí nghiệm này tìm **nguyên nhân box sai**, xác định **phép lọc nào thực sự có tác dụng**, rồi chứng minh trên **video chưa dùng** rằng số thao tác duyệt giảm mà vết không mất đáng kể — bằng thuật toán + model song song, **không thay** GPT / RF-DETR (bối cảnh: Phụ lục A).
**Không phải:** cuộc thi tìm ngưỡng tốt nhất trên 23 ảnh (GPT tư vấn). **Chỉ giải box precision** — chất lượng gọi lớp là EXP-029; không dùng kết quả EXP-032 để nói lớp đã tốt.
- **Q1:** box sai của U2 đến từ đâu (bảng nguyên nhân §2 bước 1)?
- **Q2:** lọc vùng cáp · IoMin 0,3 / 0,4 · top 7 · cổng ảnh mềm · phân tầng đồng thuận · đồng ý cục bộ — **từng phép riêng** bớt bao nhiêu box sai, mất bao nhiêu vết?
- **Q3:** bộ xác minh "có vết / không / chưa chắc" (DINOv2 + phân loại nhẹ · Qwen3-VL 2B) tách box đúng / sai tốt đến đâu, theo từng nhóm âm?

**Đã thử trước đây (không lặp):** cổng ảnh 0,3 + IoMin 0,5 + top 10 (đang dùng — P 0,10 → 0,18 pilot) · **nối box dọc sợi → hỏng** (P 0,05: Andy vẽ từng đoạn) · top 5 → R tâm 0,746 → 0,539 · U5 cổng ảnh RF-DETR chặn box GPT cả ảnh → mất ~1 vết · khởi tạo Hydro (P 0,10 → 0,23–0,28) · ô phóng ×2 → P giảm. Dự án trước: Qwen **kém tìm vùng** nhưng hợp **xác minh vùng có sẵn** (AUROC 0,78, V2 — chỉ hướng).

## 2. Kế hoạch + mức ghi trước
**Dữ liệu và vai trò (QĐ 121, GPT T6):**
| Tập | Vai trò |
|---|---|
| **Pilot T11** (25 ảnh − P17 / P19 = 23 ảnh, 15 lượt quay) — dự đoán **kiểm chéo** RF-DETR Hydro 1 (EXP-026, 5 fold, seed 0–1) + GPT v2.3 pilot (`runs/ALN-EXP-019/goi_lv_v23.jsonl`) + mask sợi pilot (`runs/ALN-EXP-019/dai_cap/mask/`) | audit · chọn luật · đặt giới hạn · train bộ xác minh. Kết quả ghi nhãn **`CV-pilot`** |
| **Gold E3** (20 ảnh, dự đoán đã lưu EXP-027) | **đối chiếu chẩn đoán có khoá** (*locked diagnostic re-evaluation*), **không** phải xác nhận độc lập — đã đọc 1 lần, cùng 14 lượt quay với pilot, cùng người vẽ |
| **Lô video chưa dùng** (Andy chọn ở §7a câu 1) | **thước quyết định**: một lượt, cấu hình đã khoá |
**Kho LineVue theo nguồn (Claude kiểm 04/11, V0, đếm từ tên tệp `data/raw/linevue`):** 18 nguồn / 2.241 ảnh; pilot / E2 / E3 đã chạm **15** nguồn. **Chưa dùng:** `new_inspection_09` 194 ảnh · `new_inspection_14` 226 ảnh (**niêm phong** nghiệm thu / bàn giao) · `old_old_defect_folder` 39 ảnh (thư mục ảnh lỗi, đánh số `idx`, **không rõ lượt quay** — phải kiểm gần trùng với kho trước khi dùng).

| Bước | Làm gì | Ra |
|---|---|---|
| **1 audit** | mọi box U2 trên pilot **không khớp 1–1 @ IoU 0,5** → gán nguyên nhân. **Tự động:** `anh_sach` (ảnh không vết lớp) · `ngoai_cap` (tâm ngoài mask sợi + dải mép) · **`trung`** (tâm trong vết **đã được box khác khớp** → `fp_trung`, cờ `duplicate_of`) · `lech_hinh` (tâm trong vết **chưa khớp**, IoU < 0,5 → `fp_keo`) · `trong_bat_dinh` (**báo riêng, không phải FP, không làm âm**). **Xem crop, mù nguồn** (không hiện GPT / RF-DETR): `nen` (trên thân cáp, không vết) · `bong_phan_xa` · `ket_cau_soi` (gồm khe sợi) · `duong_toi_manh` · `khac`. **Cờ thêm** trên vết gold: `mask_clipped_defect` (vết bị mask sợi cắt — lỗi mask, không phải lỗi detector). **Phân xử (QĐ 121):** Claude gán sơ bộ → **Andy kiểm mẫu ~20 %** (rút ngẫu nhiên theo nhóm, seed cố định) **+ kiểm hết** các nhóm dùng làm âm cho bước 3; Andy không đồng ý → nhãn Andy thắng, báo tỉ lệ khớp | bảng nguyên nhân theo nguồn + hình + lưới crop; **đề xuất luật chọn + giới hạn R** → **README v0.4** Andy duyệt |
| **2 lọc** (thuật toán, 0 USD) | **Chạy từng phép riêng so với U2 gốc trước**, rồi mới ghép: (a) **lọc vùng cáp** (chạy đầu tiên): bỏ box tâm ngoài mask sợi **trừ dải k px sát mép**, k ∈ {0, 8, 16}; báo riêng số vết `mask_clipped_defect` bị mất · (b) **IoMin** ∈ {0,3; 0,4} (0,5 = đối chứng) · (c) **top K** ∈ {7, 10} (không thử top 5 — đã mất R) · (d) **cổng ảnh mềm**, thử riêng: chặn ảnh chỉ khi RF-DETR điểm cao nhất < g **và** box GPT không lặp ≥ 2 / 3 lượt · (e) **phân tầng đồng thuận** "chắc / nghi": **giữ box**, chỉ gắn cờ; đồng thuận GPT ∩ RF-DETR **không phải hai bằng chứng độc lập** (có thể cùng sai trên phản xạ / kết cấu sợi) → chỉ để **ưu tiên duyệt**, không dùng cho tự chấp nhận · (f) **đồng ý cục bộ**, nhánh riêng: box GPT giữ khi có box RF-DETR (mọi điểm) với **IoMin ≥ 0,3 hoặc khoảng cách tâm ≤ 0,5 × cạnh ngắn box GPT** **hoặc** GPT lặp ≥ 2 / 3 lượt với IoU ≥ 0,3 (luật ghép khoá trước, không nhìn bằng mắt). (d) / (f) dùng **chung 3 lượt GPT** trên pilot (~0,3 USD) — lưu nguyên văn đầu ra, khoá luật ghép trước khi xem số | mỗi phép: P / R @ 0,5 · `fp_xoa` · `fp_trung` · `fp_keo` · vết mất · box / ảnh · **R theo số vết / ảnh và theo lớp** (top K có thể mất ảnh nhiều vết) · P tầng "chắc" |
| **3 xác minh** (model song song, 0 USD) | **Dương — 2 tập báo riêng, không trộn:** (i) crop **box người vẽ** (~80 vết, chuẩn hoá) · (ii) crop **box máy đã khớp vết** (triển khai). **Âm có kiểm soát theo nhóm** (D13.c): box sai pilot đã được **Andy xác nhận** ở bước 1 (`nen` · `bong_phan_xa` · `ket_cau_soi` · `duong_toi_manh` · `ngoai_cap` · `trung`) + ô sợi cáp trên ảnh sạch đã xác nhận; **mỗi nhóm âm có dương đối chứng**; nhóm thiếu đối chứng → `insufficient evidence`; **không** dùng `bat_dinh` hay vùng AI không báo làm âm. **Kiểm chéo theo lượt quay / nhóm vết** (không chia ngẫu nhiên crop gần trùng). (a) **DINOv2-small** embedding → hồi quy logistic · (b) **Qwen3-VL 2B** (`models/qwen3vl_2b`) có / không — **khoá trước:** prompt · crop = box + **lề ngữ cảnh 50 % mỗi cạnh** (tối thiểu 64 px, giữ cấu trúc sợi) · resize cạnh dài 448 px · luật câu trả lời không rõ → `uncertain` · phiên bản model (sha). **3 đầu ra** (D13.a): điểm < t_low → `not_defect` · > t_high → `defect` · giữa → **`uncertain` (giữ box)**; t_low / t_high chọn trên pilot, khoá trước xác nhận; `uncertain` **không** tính là âm. Qwen chỉ **đề xuất**, không tự xoá box. `not_defect_candidate` không phải nhãn âm (D13.d) | AUROC tổng + **theo nhóm âm** + theo tập dương (i) / (ii) · đường "% box sai bỏ được ↔ số vết mất" · false acceptance / false rejection theo nhóm (N9) |
| **4 chấm** (sau README v0.4) | **≤ 2 cấu hình cuối** + bộ xác minh ở ngưỡng khoá: (4a) gold E3 — *locked diagnostic* · (4b) **lô video chưa dùng** — **số quyết định**, model **train-on-23** (kiểm lệch triển khai so `CV-pilot`); không có lô → ghi **`deployment-shift unverified`**, không tuyên bố đã xác nhận | bảng §4 + hình box trên ảnh thật |

**Mức ghi trước (luật — số giới hạn đặt sau audit, README v0.4):**
| Kết luận | Luật |
|---|---|
| **GIÚP** | P @ 0,5 tăng ≥ Δp **và** R @ 0,5 giảm ≤ Δr **và** không lớp nào mất vết quá giới hạn lớp, **hoặc** tầng "chắc" đạt P ≥ p* với R toàn bộ không đổi. **Ứng viên** (Copilot, khoá ở v0.4 sau audit): Δp ≥ 0,10 · Δr ≤ 0,03 |
| **KHÔNG GIÚP** | không cấu hình nào giữ R trong giới hạn mà tăng P ≥ Δp |
| **CHƯA RÕ** | khác biệt trong KTC (bootstrap theo lượt quay) **hoặc** không ổn định khi bỏ từng video (leave-one-video-out) **hoặc** lô quyết định quá ít video / vết để có KTC hữu ích |
**Luật chọn cấu hình (QĐ 121, GPT T2):** (1) chạy từng phép lọc độc lập để biết tác động · (2) chỉ ghép phép có bằng chứng **bổ trợ** nhau · (3) khoá **tối đa 2 cấu hình cuối** · (4) R giảm vượt giới hạn → không chọn, dù P tăng · (5) hai cấu hình không khác có ý nghĩa → chọn **ít bước, ít rủi ro mất vết** hơn. Không dùng 23 ảnh vừa chọn hàng chục cấu hình vừa tuyên bố hiệu quả tổng quát.
Bộ xác minh **dùng được** khi AUROC (kiểm chéo theo lượt quay, tập dương (ii)) ≥ a* **và** ở t_low bỏ ≥ b* % box sai mà mất ≤ c* vết (a* / b* / c* đặt ở v0.4).
**Công người (QĐ 121, GPT T5):** **không** tự đặt tỉ lệ đổi kiểu "1 vết mất = n lần xoá". Báo **riêng**, không gộp một điểm: `fp_xoa` / ảnh · `fp_trung` / ảnh · `fp_keo` / ảnh · vết mất / ảnh · tổng box cần duyệt / ảnh · R @ 0,5 · KEEP / DELETE / ADD % (Copilot). Chi phí C = t_xoá · N_xoá + t_kéo · N_kéo + t_thêm · N_sót + t_duyệt · N_box chỉ tính khi có **thời gian đo thật** (ALN-133 / Kinectrics, EXP-031).

**Kiểm (E11):**
| Ô | Điền |
|---|---|
| Đơn vị đếm (BH-M1) | box máy · vết (pilot 82 − box của P17 / P19; gold E3 60) · `bat_dinh` ignore (báo riêng) |
| Cách ghép (BH-M2) | 1–1 Hungarian; **số chính IoU 0,5** (FID-000 §3.5, CA-029); R tâm / IoU 0,3 chẩn đoán |
| IoU + lý do (BH-M3) | 0,5 theo FID-000 / QĐ 94; 0,3 để so EXP-027 |
| Nguồn gốc thước (BH-M4) | pilot: Andy vẽ mù (b3 `91c6fae6…`); gold E3: Andy vẽ mù (`86e6344f…`); lô quyết định: vẽ mù **trước** khi xem dự đoán |
| Luật 3 trạng thái (BH-M5) | GIÚP / KHÔNG / CHƯA RÕ ở bảng trên; KTC bootstrap theo lượt quay + leave-one-video-out (N10) |
| Chọn cấu hình trên tập nào (BH-M7 / M8) | **pilot** (`CV-pilot`); E3 chẩn đoán có khoá; lô video chưa dùng một lượt quyết định; mọi lần đọc gold ghi sổ |
| Giao nhau (BH-D3 / M9) | bộ xác minh kiểm chéo theo **lượt quay / nhóm vết**; P17 / P19 loại (cụm gold); guard FID-013 trước khi fit; lô quyết định kiểm **gần trùng** với kho trước khi dùng |
| Thử khô (BH-P3) | 2 ảnh pilot cho mỗi bước trước khi chạy cả lưới |
| Số trích (BH-R8) | EXP-026 `run-20261103t220250z-ce0a63` · EXP-027 `run-20261104t015157z-33f1fa` · E1 v2.3 · RPT-015 |

**Chi phí:** 0 USD (thuật toán + DINOv2 + Qwen local) · GPU < 1 giờ · +~0,3 USD cho 3 lượt GPT trên pilot (§7a) · chép DINOv2-small 85 MB (§7a) · **công Andy:** kiểm ~20 % nguyên nhân + nhóm âm (ước 20–30 phút) · vẽ mù lô quyết định (theo lô Andy chọn; E3 ~2 phút / ảnh).

## 3. Cách chạy
1. `--buoc audit` → `runs/ALN-EXP-032/audit.json` + `figs/audit_nguyen_nhan.png` + lưới crop box sai (mù nguồn) → Andy kiểm mẫu.
2. **Andy duyệt README v0.4** (luật chọn + Δp / Δr / p* / a* / b* / c* / t_low / t_high theo audit).
3. `--buoc loc` → từng phép riêng, rồi ghép → ≤ 2 cấu hình cuối.
4. `--buoc xacminh` → AUROC (tổng / nhóm / tập dương) + đường bỏ box sai / mất vết.
5. `--buoc cham` → (4a) gold E3 chẩn đoán · (4b) lô video chưa dùng, model train-on-23, một lượt.
Dữ liệu: ALN-DS-003 · nhãn pilot b3 · gold E3 · lô quyết định (chỉ bước 5).

## 4. Kết quả
### 4.1 Bước 1 audit — `CV-pilot` (chạy 2026-11-04, 0 USD, không GPU, không đọc gold) — **nhãn mắt Claude, chờ Andy kiểm**
Lượt: `run-20261104t043816z-a2666e` (tự động) → `run-20261104t043902z-4e17ed` (lưới crop to hơn, cùng kết quả) → `run-20261104t043953z-596731` (tổng hợp). Tệp: [audit.json](audit.json) · nhãn mắt [nhan_mat_claude.json](nhan_mat_claude.json) · phiếu Andy [audit_andy_kiem.md](audit_andy_kiem.md) · lưới crop mù nguồn [1](figs/audit_luoi_1.png) · [2](figs/audit_luoi_2.png) · [3](figs/audit_luoi_3.png) · [4](figs/audit_luoi_4.png) · [5](figs/audit_luoi_5.png) · [6](figs/audit_luoi_6.png).
**Báo cáo giữa kỳ (bước 1 + 2, có hình ảnh thật):** [BAO_CAO_GIUA_KY.md](BAO_CAO_GIUA_KY.md) · Word `ALN-EXP-032_BAO_CAO_THU_NGHIEM_v0.1.docx` · hình [ảnh nguyên với box theo nhóm](figs/vi_du_anh_nguyen.png) · [ví dụ từng nhóm](figs/vi_du_nhom_box.png).
**Đối chiếu thước EXP-027** trên cùng U2 pilot: P @ 0,5 **0,184** · R @ 0,5 **0,421** (32 / 76 vết) · P @ 0,3 0,236 · R @ 0,3 0,539 · R tâm 0,829 · 7,8 box / ảnh — số đếm audit khớp (V0).

![Box U2 đến từ đâu](figs/audit_nguyen_nhan.png)

| Nhóm (IoU 0,5) | GPT | RF-DETR | Tổng | Người duyệt phải |
|---|---|---|---|---|
| **đúng (TP)** | 19 | 13 | **32** | giữ |
| trùng trên vết đã khớp (`fp_trung`) | 19 | 6 | **25** | xoá |
| lệch hình (`fp_keo`) | 19 | 10 | **29** | kéo sửa |
| ảnh không vết | 12 | 0 | 12 | xoá |
| ngoài sợi cáp | 0 | 5 | 5 | xoá |
| trên thân cáp — kết cấu / khe sợi | 9 | 11 | 20 | xoá |
| — nền (13 ở **mép** thân cáp) | 5 | 12 | 17 | xoá |
| — bóng / phản xạ | 4 | 6 | 10 | xoá |
| — đường tối mảnh | 3 | 3 | 6 | xoá |
| — khác (**18 / 18 có dấu nhỏ, nghi vết thật chưa vẽ**) | 6 | 12 | 18 | Andy phân xử |
| trong `bat_dinh` (không tính) | 3 | 2 | 5 | — |
| **Tổng** | 99 | 80 | **179** | `fp_xoa` 88 · `fp_trung` 25 · `fp_keo` 29 |

**Đọc nhanh (V0 trên 23 ảnh, nhãn mắt chưa kiểm):**
1. **38 % box sai nằm trên vết thật** (trùng 25 + lệch hình 29 = 54 / 142): không phải "báo nhầm" mà là **nhiều box cho một vết** / box không ôm vết — GPT chiếm 38 / 54. Chỗ này lọc bằng luật gộp trên vết (bước 2), không cần bộ xác minh.
2. **Ảnh không vết: 12 box, toàn GPT** (RF-DETR 0 nhờ cổng ảnh) → cổng ảnh mềm / đồng ý cục bộ (2d / 2f) nhắm đúng chỗ.
3. **Lọc vùng cáp (2a) tác dụng nhỏ:** chỉ 5 box tâm ngoài mask sợi; k = 0 bỏ 5 sai + **1 đúng**, k = 8 / 16 bỏ 5 sai, 0 đúng; **0 / 76 vết** bị mask cắt (`mask_clipped_defect` = 0 với mọi k). 13 box "nền" nằm ở **mép** thân cáp (trong mask) — lọc mép là ý mới để xét ở v0.4.
4. **Phân tầng đồng thuận (2e) KHÔNG tách tốt:** 57 box "chắc" (GPT ∩ RF-DETR) chỉ 12 đúng → P 0,21 ≈ P toàn bộ 0,18 — trái kỳ vọng D13 (V3 "P tầng chắc cao hơn nhiều"). Khớp cảnh báo GPT: hai nguồn đồng ý không phải hai bằng chứng độc lập.
5. **Nhãn thiếu có thể kéo P xuống:** 20 / 71 box xem bằng mắt có dấu nhỏ (chấm lõm / xước nhẹ / bám) — nếu Andy xác nhận là vết thật thì P thật cao hơn số đếm; cần Andy phân xử trước khi đặt giới hạn.
6. **Sửa thiết kế bước 3 (đề xuất v0.4):** `trung` và `lech_hinh` **có vết thật trong crop** → **không** được làm mẫu âm cho bộ xác minh "có vết không" (README v0.3 §2 bước 3 có liệt kê `trung` — sai, bỏ). Âm cho bộ xác minh chỉ còn ~53–58 box (nen · ket_cau_soi · bong_phan_xa · duong_toi_manh · ngoai_cap) — mỏng.

### 4.2 Bước 2 lọc thuật toán — `CV-pilot` **khám phá** (QĐ 123: đo đủ, Andy chọn sau khi xem; chạy 2026-11-04, 0 USD, CPU)
Lượt: `run-20261104t044742z-84f5f5` (seed 0) · `run-20261104t044756z-a0be0b` (seed 1). Tệp: [loc.json](loc.json) (seed 0) · `runs/ALN-EXP-032/loc_s1.json`. **Chưa chạy (d) cổng ảnh mềm / (f) đồng ý cục bộ** — cần 3 lượt GPT (~0,3 USD, chờ Andy).

![Lọc thuật toán P ↔ R](figs/loc_pr.png)

| Cấu hình | seed 0: P @ 0,5 [KTC] · R @ 0,5 [KTC] · box / ảnh · xoá / trùng / kéo · vết mất | seed 1: P · R · box / ảnh · xoá · vết mất |
|---|---|---|
| **U2 gốc** (IoMin 0,5 · top 10) | 0,184 [0,12–0,23] · 0,421 [0,30–0,53] · 7,8 · 88 / 25 / 29 · 44 | 0,146 · 0,382 · 8,9 · 105 · 47 |
| (a) lọc mask sợi k = 0 | 0,185 · 0,408 · 7,5 · 83 / 25 / 29 · **45 (+1)** | 0,147 · 0,368 · 8,5 · 98 · 48 (+1) |
| (a) lọc mask sợi k = 8 | 0,189 · 0,421 · 7,6 · **83** / 25 / 29 · 44 | 0,151 · 0,382 · 8,6 · **98** · 47 |
| (a) lọc mask sợi k = 16 | 0,189 · 0,421 · 7,6 · 83 / 25 / 29 · 44 | 0,150 · 0,382 · 8,6 · 99 · 47 |
| (b) IoMin 0,3 | 0,176 · 0,408 · 7,9 · 87 / 27 / 30 · 45 | 0,138 · 0,355 · 8,8 · 105 · 49 |
| (b) IoMin 0,4 | 0,177 · 0,408 · 7,8 · 88 / 26 / 30 · 45 | 0,141 · 0,368 · 8,9 · 107 · 48 |
| **(c) top 7** | **0,217** [0,14–0,28] · 0,408 [0,30–0,50] · **6,4** · **61** / 23 / 28 · 45 (+1) | **0,168** · 0,355 · **7,2** · **77** · 49 (+2) |
| (b + c) IoMin 0,3 · top 7 | 0,210 · 0,395 · 6,4 · 60 / 24 / 29 · 46 | 0,157 · 0,329 · 7,1 · 78 · 51 |
| (a + b + c) k = 8 · IoMin 0,4 · top 7 | 0,208 · 0,395 · 6,4 · 62 / 23 / 29 · 46 | 0,164 · 0,342 · 7,1 · 76 · 50 |
| (e) chỉ giữ tầng "chắc" | 0,218 · **0,158** · 2,5 · 15 / 11 / 17 · **64** | 0,262 · 0,224 · 3,0 · 18 · 59 |
**Bổ sung (d) / (f) sau 2 lượt GPT thêm** (QĐ 124; 46 lượt, **0,396 USD** — giá V2; lượt `run-20261104t045629z-b9fabd`; chấm lại `…050055z-7db2dd` / `…050057z-ff37c7`):
| Cấu hình | seed 0: P @ 0,5 [KTC] · R @ 0,5 · box / ảnh · box phải xoá · vết mất | seed 1: P · R · box phải xoá · vết mất |
|---|---|---|
| (d) cổng ảnh mềm | 0,188 · 0,421 · 7,6 · 84 · 44 | 0,149 · 0,382 · 101 · 47 |
| (f) đồng ý cục bộ | 0,187 · 0,421 · 7,7 · 85 · 44 | 0,147 · 0,382 · 103 · 47 |
| **(f') chỉ giữ box GPT lặp ≥ 2 / 3 lượt** | 0,206 · **0,434** · 7,2 · **75** · **43 (−1)** | 0,160 · 0,395 · 95 · 46 (−1) |
| **(c + f') top 7 · GPT lặp ≥ 2 / 3** | **0,250** [0,17–0,32] · **0,421** [0,30–0,53] · **5,7** · **48** · 44 | **0,189** · 0,368 · **67** · 48 (+1) |
| (a + c + f') mask k = 8 · top 7 · GPT lặp | 0,250 · 0,421 · 5,7 · 48 · 44 | 0,192 · 0,368 · 65 · 48 |
| (a + c + d) mask k = 8 · top 7 · cổng mềm | 0,223 · 0,408 · 6,2 · 57 · 45 | 0,174 · 0,355 · 71 · 49 |
**Đọc thêm:** (d) / (f) theo luật khoá trước gần như không tác dụng (−3 / −4 box). Nhưng **"GPT lặp ≥ 2 / 3 lượt" dùng một mình (f')** bớt 10–13 box xoá **không mất vết** (R còn tăng nhẹ: bỏ box GPT lẻ làm box RF-DETR khớp hơn được giữ). **Top 7 + GPT lặp (c + f')** là cấu hình tốt nhất bước 2: seed 0 box phải xoá **88 → 48 (−45 %)**, P 0,184 → **0,250**, R giữ nguyên; seed 1 105 → 67 (−36 %), mất 1 vết. Giá: **3 lượt GPT / ảnh** (~0,026 USD / ảnh, giá V2). Cấu hình này **thêm sau khi xem số (f')** → khám phá thuần, cần xác nhận ở bước 4.
LOVO (bỏ từng lượt quay) R @ 0,5: U2 0,38–0,44 · top 7 0,38–0,43 · c + f' 0,38–0,44 (seed 0). Đủ cấu hình (cả (b + c) / (a + b + c) với IoMin còn lại): [loc.json](loc.json).

**Đọc nhanh (V0, khám phá trên 23 ảnh — chọn sau khi xem, không phải số xác nhận):**
1. **Top 7 là phép duy nhất bớt rõ công xoá:** seed 0 −27 box phải xoá (88 → 61), −1,4 box / ảnh, mất **1 vết**; seed 1 −28 box xoá, mất 2 vết. Cùng hướng ở 2 seed. P tăng ~+0,03 (0,18 → 0,22) — **không đạt** mức ứng viên Δp ≥ 0,10.
2. **IoMin 0,3 / 0,4 không giúp, hơi kém** (cả 2 seed): hạ IoMin trong RF-DETR làm top 10 lấp bằng box khác → box / ảnh không giảm, mất thêm vết. Khớp audit: box thừa trên vết là **từng đoạn không chồng nhau**, IoMin không gom được.
3. **Lọc mask sợi k = 8:** −5 / −7 box xoá, **0 vết mất** (k = 0 mất 1) — lợi nhỏ, rủi ro 0 trên pilot.
4. **Chỉ giữ tầng "chắc" = mất quá nhiều vết** (R 0,42 → 0,16) — chỉ dùng làm cờ ưu tiên duyệt, không dùng để xoá.
5. **Không phép lọc nào chạm 25 box "trùng trên vết"** (GPT vẽ nhiều đoạn cho một vết dài) — đây là phần box sai lớn thứ hai sau "trên thân cáp"; người duyệt chỉ cần **xoá nhanh** (đã đúng chỗ vết).
6. **Kết luận tạm bước 2:** thuật toán rẻ chỉ bớt được **~30 % box phải xoá** (top 7 + mask k = 8), P vẫn ~0,2. Phần còn lại (trên thân cáp 71 box, ảnh không vết 12) cần **(d) / (f)** (GPT 3 lượt) và **bộ xác minh** (bước 3).

### 4.3 Bước 3 bộ xác minh — `CV-pilot` khám phá, **nhãn âm = nhãn mắt Claude, CHƯA Andy kiểm** (QĐ 124; GPU, 0 USD, < 1 phút)
Lượt `run-20261104t050217z-3f51df` · tệp [xacminh.json](xacminh.json). Mẫu: 156 box máy U2 seed 0 (86 trên vết = đúng + trùng + lệch hình · 70 không vết = nền · kết cấu sợi · bóng · đường tối · ngoài cáp · ảnh không vết; bỏ 18 "khác" và 5 bất định) + 76 box người vẽ. Kiểm chéo **bỏ-một-lượt-quay**; crop = box + lề 50 % (≥ 64 px); VRAM đỉnh 4,4 GB.

![Bộ xác minh: bỏ box sai ↔ mất box đúng](figs/xacminh_duong.png)

| Bộ xác minh | AUROC (có vết vs không) | AUROC theo nhóm âm | box sai bỏ được khi mất 0 / ≤ 2 / ≤ 4 box đúng | bỏ 35 / 70 box sai thì mất |
|---|---|---|---|---|
| DINOv2-small + logistic, học **box máy** | 0,664 | ảnh không vết 0,81 · đường tối 0,71 · ngoài cáp 0,68 · kết cấu 0,63 · nền 0,62 · bóng 0,58 | 1 / 10 / 10 | 10 box đúng + 21 box trên vết |
| DINOv2-small + logistic, dương = **box người vẽ** | **0,714** | ngoài cáp 0,86 · ảnh không vết 0,86 · đường tối 0,74 · nền 0,67 · kết cấu 0,65 · bóng 0,65 | **11** / 13 / 29 | 7 + 17 |
| Qwen3-VL 2B có / không (prompt khoá [prompt_xacminh_qwen.txt](prompt_xacminh_qwen.txt)) | 0,585 | ngoài cáp 0,76 · kết cấu 0,69 · ảnh không vết 0,68 · bóng 0,51 · nền 0,47 · đường tối 0,37 | 0 / 5 / 5 | 16 + 12 |
**Đọc nhanh:** **chưa dùng được** — tốt nhất (DINOv2 học box người vẽ) chỉ bỏ không mất vết được **11 / 70** box sai; muốn bỏ một nửa phải mất 7 box đúng. **Qwen 2B gần như đoán mò** (0,59; < 0,5 ở nền và đường tối). Nhóm khó nhất là **bóng / kết cấu / nền trên thân cáp** — đúng phần box sai lớn nhất. Cách tiếp (D13 P3): mẫu âm thật từ **box người xoá** ở Stage 1 (FID-009) rồi đo lại; 70 âm / 23 ảnh quá ít. Vì nhãn âm chưa Andy kiểm, số này có thể đổi.

### 4.4 Bước 4 chuẩn bị — lô quyết định `old_old_defect_folder` (QĐ 124)
[kiem_lo_moi.py](kiem_lo_moi.py) → [kiem_lo_moi.json](kiem_lo_moi.json): dHash 256 bit, 39 ảnh lô so 2.202 ảnh còn lại của kho — Hamming nhỏ nhất **62** (trung vị 77) → **0 ảnh gần trùng** với kho, pilot, E2, E3 (≤ 20 hoặc ≤ 40). Trong lô có **4 cặp gần trùng nhau** (≤ 20) → khi chấm gom cặp đó vào một cụm. ~~Lô dùng được làm thước quyết định~~ — **CA-030 (04/11): nguồn này đang CÁCH LY** trong `configs/gold_registry.yaml` (R18 "khác cỡ + PNG + toàn anomaly, nguồn chưa rõ"); kiểm lại: 39 / 39 ảnh **PNG đuôi .jpg**, cỡ lẻ ~1.670 × 935 (ảnh camera LineVue: JPEG 1.920 × 1.080) → khác phân bố ảnh pipeline sẽ gặp. **Chưa tạo task, chưa chạy.** Andy chọn: gỡ cách ly có ghi giới hạn · mở một phần `_09` / `_14` · hoặc không có lô độc lập (`deployment-shift unverified`).
**Lô quyết định (QĐ 126, Andy "c"):** 30 ảnh kho chưa xem — [chon_lo_moi.py](chon_lo_moi.py) seed 20261104: 1.415 ứng viên sau khi loại `_09` / `_14` / cách ly + 50 cụm khung có ảnh pilot / E2 / E3 + gần trùng (dHash ≤ 20); 13 lượt quay · 12 anomaly / 18 good · 1 ảnh / cụm; khoá `runs/ALN-EXP-032/lo_quyet_dinh.json` `6c8739bc…`. CVAT local **project 13 · task 52** (vẽ mù). Giới hạn: cùng lượt quay với pilot → `deployment-shift unverified`. Không train trước khi chấm xong.
**Cấu hình khoá cho bước 4 (QĐ 125, Andy "ok"):** top 7 + chỉ giữ box GPT lặp ≥ 2 / 3 lượt + lọc mask sợi k = 8; không dùng bộ xác minh.

### 4.5 Bước 4 — MỘT lượt chấm trên lô quyết định Q4 (QĐ 125 khoá · QĐ 126 lô · QĐ 127 tiền; 2026-11-04)
Lượt: dải cáp `run-20261104t120933z-91752d` (30 / 30, SAM 3 iou 0,96–0,99; 3 box Andy chạm mép khung cắt: Q14 / Q23 / Q28) · GPT `…121132z-5a31d5` (90 lượt, 0 lỗi, **0,732 USD**, giá V2) · RF-DETR `p23_hydro1` s0–s2 của EXP-027 (train cả 23 ảnh pilot, không train lại) `…122101z-a2633a` · chấm `…122133z-264a45`. Tệp [q4_ket_qua.json](q4_ket_qua.json). Nhãn Q4: 30 ảnh · 55 vết (crushed 26 · long scratch 22 · deposit 7) · 8 ảnh không vết · khoá `a5a13fa8…`.

| Cấu hình (TB 3 seed [min–max]) | P @ 0,5 | R @ 0,5 | R tâm | box / ảnh | box phải xoá | trùng | kéo | vết mất |
|---|---|---|---|---|---|---|---|---|
| **U2 gốc** (EXP-027) | 0,049 [0,047–0,051] | 0,170 [0,16–0,18] | 0,818 | 6,4 | 81,0 [66–95] | 62,7 | 35,7 | 45,7 |
| chẩn đoán: top 7 | 0,059 | 0,170 | 0,782 | 5,3 | 63,3 [55–69] | 51,3 | 33,7 | 45,7 |
| chẩn đoán: GPT lặp ≥ 2 / 3 | 0,049 | 0,164 | 0,812 | 6,2 | 79,0 [64–93] | 60,3 | 35,7 | 46,0 |
| **QĐ 125 KHOÁ** (top 7 · GPT lặp · mask k = 8) | **0,060** [0,056–0,067] | 0,164 [0,15–0,18] | 0,776 | **5,0** | **57,7** [50–62] | 48,7 | 33,7 | 46,0 |
KTC 95 % theo lượt quay (seed 0): U2 P 0,02–0,08 · R 0,08–0,25; khoá P 0,03–0,09 · R 0,08–0,25 — **chồng hoàn toàn**. LOVO R: 0,14–0,19 cả hai.

![Cỡ box Andy vẽ: pilot / E3 / Q4](figs/q4_co_box.png)

![Q4: box Andy (xanh lá) vs nháp cấu hình khoá](figs/q4_vi_du.png)

**Đọc (V0):**
1. **Cấu hình khoá bớt ~29 % box phải xoá** (81 → 58, cả 3 seed cùng chiều) và box / ảnh 6,4 → 5,0, **không mất thêm vết đáng kể** (+0,3 vết TB) — nhưng P chỉ +0,011, **dưới** mức ứng viên Δp 0,10; KTC chồng nhau.
2. **Gần hết lợi đến từ top 7** (81 → 63). **"GPT lặp ≥ 2 / 3" gần như không thêm** trên ảnh mới (81 → 79) — kết quả pilot (−13 box) **không lặp lại**; đúng cảnh báo "chọn sau khi xem".
3. **Số chính IoU 0,5 trên Q4 thấp bất thường** (R 0,17 vs E3 0,38 · pilot 0,42) trong khi **R tâm 0,82** — nháp **trúng chỗ vết** nhưng **không cùng hình**: ở Q4 Andy vẽ **box dài trùm cả đoạn sợi** (cạnh dài trung vị **292 px**, 40 % > 400 px; pilot 180 px / 17 %, E3 145 px / 25 %), nháp vẽ nhiều đoạn → tính "trùng" (62,7 box) / "lệch hình". Đây là **lệch quy ước vẽ giữa các lô**, không phải model kém đi.

**bắt buộc báo (các bước sau):** `fp_xoa` · `fp_trung` · `fp_keo` · vết mất (theo lớp, theo số vết / ảnh) · box / ảnh · KEEP / DELETE / ADD % · nhãn tập (`CV-pilot` / *locked diagnostic* / quyết định).

### Giới hạn gold E3
`CUNG_VIDEO_KHAC_KHUNG`: gold E3 cùng 14 lượt quay với ảnh pilot, khác cụm khung — **không phải "độc lập theo video"**; đọc lần 2 ở đây = *locked diagnostic re-evaluation*. P17 / P19 (cùng cụm gold) loại khỏi mọi bước học / chọn. Andy vẽ cả pilot lẫn gold. Chỉ 4 ảnh gold không có vết lớp (1 ảnh sạch thật) → box trên ảnh sạch là xu hướng; ảnh sạch xác nhận thêm = ALN-161 (§7a câu 5).

## 5. Kết luận
**KẾT LUẬN: KHÔNG ĐẠT** mục tiêu tăng precision (P @ 0,5 +0,011, dưới Δp ứng viên 0,10) — **đạt một phần** mục tiêu giảm công xoá (−29 % box phải xoá, R giữ).
**Theo luật ghi trước (§2):** trên lô quyết định Q4, cấu hình khoá **KHÔNG GIÚP theo P** (P +0,011 < Δp ứng viên 0,10; KTC chồng) — nhưng **giúp vừa theo công xoá**: −29 % box phải xoá, không mất thêm vết đáng kể (3 seed cùng chiều). Giới hạn: `deployment-shift unverified` (cùng lượt quay với pilot) · 30 ảnh / 55 vết · nhãn âm bước 3 chưa Andy kiểm.
- **Q1 (box sai từ đâu):** ~40 % nằm trên vết thật (nhiều đoạn / lệch hình); còn lại trên thân cáp (kết cấu sợi, mép, bóng) + box GPT trên ảnh không vết.
- **Q2 (lọc thuật toán):** **top 7** là phép duy nhất giúp ổn định (pilot −27 box xoá; Q4 −18); mask k = 8 vô hại, lợi nhỏ; IoMin thấp không giúp; **GPT lặp ≥ 2 / 3 không lặp lại trên ảnh mới** → không đáng 3 lượt GPT (×3 tiền).
- **Q3 (bộ xác minh):** chưa dùng được (AUROC DINOv2 ≤ 0,71, Qwen 2B 0,59) trên 70 mẫu âm.
- **Phát hiện chính:** thước IoU 0,5 **phụ thuộc mạnh vào cách người vẽ box vết dài** — Q4 (box dài trùm đoạn sợi) cho R @ 0,5 0,17 trong khi R tâm 0,82. Không khoá quy ước vẽ thì số chính **không so được giữa các lô**.
**Đề xuất (Andy quyết):** (1) nháp Stage 1 = **U2 + top 7 + mask k = 8, GPT 1 lượt** (bỏ 3 lượt); (2) **chốt quy ước vẽ vết dài** trong FID-014 (một box dài vs nhiều đoạn) — P0 trước mọi phép đo tiếp; (3) bộ xác minh đo lại khi Stage 1 có box người xoá (D13 P3). **Không** dùng EXP-032 để nói chất lượng gọi lớp (EXP-029).

## 6. Đánh giá, bài học, vì sao không chọn phương án khác
**Bài học:** (1) cấu hình chọn **sau khi xem** trên 23 ảnh (f', thêm ở bước 2) **không lặp lại** trên ảnh mới — đúng lý do GPT tư vấn đòi khoá trước + lô độc lập; lô Q4 đã bắt được việc này với 0,73 USD. (2) Quy ước vẽ là biến ẩn lớn nhất của thước IoU 0,5 — cần khoá trong FID-014 và kiểm cỡ box mỗi lô nhãn mới. (3) Chọn tập dữ liệu phải đọc `gold_registry.yaml` trước (CA-030). (4) Ước tiền theo đơn giá đo được, không ước nhẩm (QĐ 127 sửa ước 0,35 → 0,78 USD).
**Không:** nối box dọc sợi (đã hỏng) · chỉnh top K / ngưỡng trên gold E3 (Copilot đề xuất — không nhận) · IoMin 0,6 / 0,7 (Copilot — sai hướng: nâng ngưỡng là lọc yếu đi) · hỏi GPT có / không từng box (Copilot — tốn tiền + "đồng ý giả"; GPT bổ sung R khi gộp: EXP-023 R 0,34 → 0,51) · thay model chính · cascade giao chặt GPT ∩ RF-DETR (mất R lớn; làm mềm bằng phân tầng).

## 7. Câu hỏi
### 7a. Cho Andy (trả lời trước khi duyệt v0.3)
1. **Lô quyết định (bước 4b)** — kho còn 3 nguồn chưa dùng (§2): (a) **`old_old_defect_folder` 39 ảnh** (không rõ lượt quay; Andy vẽ mù ~80 phút; phải kiểm gần trùng với kho) · (b) mở một phần `_09` / `_14` (đụng niêm phong nghiệm thu / bàn giao) · (c) chờ lô Stage 1 ở lượt quay đã dùng (không độc lập video → chỉ là chẩn đoán). **Đề xuất: (a)** — kiểm gần trùng trước; trùng nhiều → (c) và ghi `deployment-shift unverified`.
2. **Chép DINOv2-small 85 MB** từ dự án trước vào `models/`? **Đề xuất có.**
3. **3 lượt GPT trên pilot** (~0,3 USD) cho (d) + (f)? **Đề xuất có** (dùng chung cho EXP-029 nhất quán 3 lượt).
4. **Phân xử nguyên nhân** (QĐ 121): Claude sơ bộ → Andy kiểm ~20 % + hết nhóm âm — **đã duyệt**.
5. **Ảnh sạch xác nhận thêm** (Copilot; ALN-161): Andy xác nhận 30–50 ảnh sạch (chỉ bấm "không lỗi", ~10 phút) để đo box trên ảnh sạch chắc hơn — làm trong EXP-032 hay để Stage 1? **Đề xuất: để Stage 1** (ảnh sạch người bấm qua FID-009), EXP-032 ghi giới hạn.

### 7b. Đã gửi tư vấn (v0.2) — xử lý ở v0.3
| AI | Nguyên văn | Kết quả |
|---|---|---|
| GPT | [tu_van/gpt_20261104.md](tu_van/gpt_20261104.md) (15.172 B, `f799bfc4…`) | trả lời đủ T1–T7; **nhận 11 sửa §3** (1 chỗ trượt: "chưa đủ phân biệt 7 class" — bộ xác minh chỉ vết / không vết; ý đúng: dương chỉ đại diện 4 lớp có trong pilot) |
| Copilot | [tu_van/copilot_20261104.md](tu_van/copilot_20261104.md) (3.046 B, `6d537b0d…`) | không theo T1–T7; 10 ý: 3 đúng · 3 nhận (ảnh sạch · KEEP / DELETE / ADD · Δp 0,10 / Δr 0,03 ứng viên) · 4 không nhận (chỉnh trên E3 · IoMin 0,6 / 0,7 · GPT xác minh · "top 5 R giảm ít"); số trộn R tâm với P @ 0,3 |

## 8. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| **v1.0 DONE** | 2026-11-04 | **Bước 4 chạy một lượt trên lô Q4** (QĐ 125–127): cấu hình khoá −29 % box phải xoá, R không đổi đáng kể, P +0,011 → KHÔNG GIÚP theo P / giúp vừa theo công xoá; GPT lặp không lặp lại trên ảnh mới; **R @ 0,5 Q4 0,17 vs R tâm 0,82 do Andy vẽ box dài hơn hẳn** (cạnh dài TV 292 px vs 145–180) → đề xuất chốt quy ước vẽ (FID-014), nháp Stage 1 = U2 + top 7 + mask k = 8, GPT 1 lượt. Tổng GPT EXP-032: 1,128 USD (0,396 + 0,732) |
| v0.3 APPROVED · §4.2–4.4 | 2026-11-04 | **QĐ 124** (Andy "đồng ý"): 2 lượt GPT thêm (0,396 USD) → (d) / (f) gần như không tác dụng; **(f') GPT lặp ≥ 2 / 3** + top 7 = tốt nhất bước 2 (box xoá 88 → 48, P 0,25, R giữ) · chép DINOv2 · **bước 3** bộ xác minh: DINOv2 AUROC 0,66–0,71, Qwen 0,59 → chưa dùng được · lô quyết định 39 ảnh: 0 gần trùng kho, chờ Andy vẽ mù |
| v0.3 APPROVED · §4.2 | 2026-11-04 | **QĐ 123** (Andy "vì sao cứ giới hạn? … không bị illegal gì"): bỏ mốc v0.4 trước bước 2–3. **Bước 2 lọc chạy** (a / b / c / e + ghép, 2 seed, CV-pilot khám phá): top 7 bớt ~27 box xoá / mất 1–2 vết · mask k = 8 bớt 5–7, 0 vết · IoMin 0,3 / 0,4 kém hơn · tầng "chắc" mất R. (d) / (f) chờ 0,3 USD |
| v0.3 APPROVED · §4.1 | 2026-11-04 | **Bước 1 audit chạy xong** (`CV-pilot`, 0 USD): 179 box U2 / 23 ảnh — 32 đúng · 25 trùng · 29 lệch hình · 12 ảnh không vết (toàn GPT) · 5 ngoài cáp · 71 trên thân cáp (Claude gán mắt, mù nguồn; 20 nghi vết thật). Lọc vùng cáp tác dụng nhỏ; tầng "chắc" P 0,21 ≈ toàn bộ. Đề xuất v0.4: bỏ `trung` khỏi âm bước 3. **Chờ Andy kiểm** [audit_andy_kiem.md](audit_andy_kiem.md) |
| v0.3 APPROVED | 2026-11-04 | **QĐ 122** (Andy "duyệt chính README v0.3") — chạy bước 1 audit |
| v0.3 | 2026-11-04 | **QĐ 121** (Andy "duyệt cập nhật vào đồng thuận. ý kiến đề xuất cuối cùng claude"): nhận 11 sửa GPT (`fp_trung` tách `fp_keo` · `bat_dinh` không FP / âm · `mask_clipped_defect` · từng phép lọc riêng, ≤ 2 cấu hình cuối · "gần đó" định nghĩa bằng ghép · dương người / máy riêng · khoá crop / context / prompt Qwen · t_low / t_high · lô video chưa dùng = quyết định, E3 = chẩn đoán có khoá · train-on-23 · báo thao tác) + 2 ý Copilot (ảnh sạch · KEEP / DELETE / ADD; Δp / Δr ứng viên) · Andy kiểm ~20 % nguyên nhân + hết nhóm âm · kiểm kho: 3 nguồn chưa dùng (§2) · ngưỡng chuyển sang **v0.4**. Vẫn DRAFT, chưa code |
| v0.2 | 2026-11-04 | Tự đủ để gửi AI tư vấn (Phụ lục A / B, §7b T1–T7); sửa L1–L5 theo D13 |
| v0.1 | 2026-11-04 | DRAFT (QĐ 119) — chưa code, chưa chạy |

## Phụ lục A — Bối cảnh (cho AI tư vấn)
**Dự án:** AutoLine = pipeline **tự gán nhãn lỗi trên ảnh dây cáp điện cao thế** cho khách (LineVue / Kinectrics). Lưu đồ khách (James, Kinectrics) đề xuất, **linh hoạt**: Stage 0 (0 nhãn khách) VLM / detector ra nháp → chấm trên gold → Stage 1 người sửa nháp trong CVAT → Stage 2 train detector khách. Mục đích cuối: **giảm công người gán nhãn** (QĐ 107). Chuẩn nhãn = 7 lớp chuyên gia Hydro-Québec.

**Dữ liệu (LineVue, ảnh 1.920 × 1.080, cáp chạy dọc ảnh):**
| Bộ | Số lượng | Vai trò |
|---|---|---|
| **Pilot T11** (Andy vẽ mù) | 25 ảnh / 82 vết + 8 `bat_dinh` (crushed 33 · long scratch 39 · deposit 9 · welded 1) · 15 lượt quay; bỏ P17 / P19 → 23 ảnh | train RF-DETR + **tập chọn duy nhất** của EXP-032 |
| **Gold E3** (Andy vẽ mù, không bao giờ train) | 20 ảnh / 60 vết + 20 `bat_dinh` · 14 lượt quay · 4 ảnh không vết lớp | thước cổng ô 5 (EXP-027, đã đọc 1 lần) |
| E2 (Andy vẽ tay) | 10 ảnh / 27 box · 10 lượt quay | train nhánh phụ p23e2 |
| Kho (18 nguồn / 2.241 ảnh) | 15 nguồn đã chạm · chưa dùng: `_09` 194 / `_14` 226 (niêm phong) · `old_old_defect_folder` 39 | lô Stage 1 · lô quyết định |
Người vẽ: Andy, **một người, không phải chuyên gia**. Gold E3 cùng 14 lượt quay với pilot, khác cụm khung (cụm = ảnh cách ≤ 30 khung cùng lượt quay); guard code chặn mọi `.train(` chạm cụm gold.

**Cách tạo nháp hiện tại:**
- **Dải cáp:** Qwen3-VL 2B tìm box "the cable" → SAM 3 → mask sợi cáp → cắt khung bao mask + lề 16 px (cáp chiếm 73–92 % khung, còn lại đất / cỏ / khung đỡ).
- **GPT v2.3** (API, zero-shot, prompt không tên lớp, **không có điểm tin cậy**) trên dải cáp.
- **RF-DETR Small khởi tạo Hydro 1 lớp**, học 23 ảnh pilot, chạy trên ô vuông 512 px chồng 10 %; lấy nháp: **cổng ảnh** (điểm cao nhất < 0,3 → ảnh coi là sạch, bỏ hết) · gộp box lồng IoMin ≥ 0,5 · top 10 / ảnh — chọn trên dự đoán kiểm chéo pilot.
- **Gộp U2** = hợp hai tập, bỏ box trùng IoMin ≥ 0,5, giữ box GPT khi trùng.

**Kết quả trên gold E3 (EXP-027, TB 3 seed, V0):**
| Nguồn | R tâm | R @ 0,3 | **R @ 0,5** | P @ 0,3 | box / ảnh | box trên 4 ảnh không vết |
|---|---|---|---|---|---|---|
| RF-DETR Hydro 1 | 0,567 | 0,422 | 0,283 | 0,226 | 6,0 | 23,3 |
| GPT v2.3 | 0,550 | 0,367 | 0,283 | 0,328 | 3,7 | 14,0 |
| **Gộp U2** | **0,722** | **0,517** | **0,378** | 0,237 | 7,1 | 29,7 |
Nhìn ảnh: ảnh sạch thật GPT ra 5 box sai, RF-DETR 0 (cổng ảnh) → gộp **kế thừa box sai GPT** · quanh vệt đen to RF-DETR thêm ~8 box nhỏ sai · vết xiên dài: box thẳng không ôm → R @ 0,5 thấp.

**Box sai đến từ đâu (RPT-015 §3b, pilot 15 ảnh kiểm, IoU 0,3, từng nguồn — chưa có cho U2, vì thế cần bước 1):** RF-DETR 150 box / 14 đúng → 40 trên ảnh sạch · 34 + 4 thừa trên vết đã có · **48 trên nền (~35 %)** · 10 trong `bat_dinh`. GPT 65 box / 14 đúng → 11 ảnh sạch · 18 + 2 thừa trên vết · 17 nền.

**Thước (FID-000 v0.8, QĐ 120 / 121):** số chính **P / R @ IoU 0,5**, ghép 1–1 Hungarian; R ghép tâm + IoU 0,3 chẩn đoán · box sai tách `fp_xoa` (tâm ngoài mọi vết + `bat_dinh` → **xoá**) / `fp_trung` (trùng trên vết đã khớp → **xoá**) / `fp_keo` (tâm trong vết chưa khớp, IoU < 0,5 → **kéo sửa**) · bộ xác minh báo AUROC + false acceptance / rejection · KTC bootstrap 2.000 lần theo lượt quay + leave-one-video-out. Máy: 1 GPU 6 GB.

## Phụ lục B — Đã chốt ở tư vấn CONS-044 (v1.1 APPROVED, QĐ 119)
| Mã | Nội dung đã chốt | Ai góp |
|---|---|---|
| D13 P1 | thuật toán: lọc theo mask sợi cáp (giữ dải sát mép) · phân tầng đồng thuận "chắc / nghi" (không xoá box) · đồng ý cục bộ cho box GPT | Claude · Copilot (cascade làm mềm) |
| D13 P2 | bộ xác minh song song: DINOv2 + phân loại nhẹ · Qwen3-VL 2B có / không | Claude · GPT |
| D13 P3 / P4 | mẫu âm khó = box người xoá ở Stage 1 (FID-009 lưu lý do xoá) · detector box xoay để sau | GPT · Claude |
| lưới | top 7 (top 5 đã thử: mất R) · IoMin 0,3 / 0,4 (lọc mạnh = hạ ngưỡng; Andy "0,4 cũng ổn") · cổng ảnh mềm | Copilot vòng 3 |
| D13.a | thứ tự 5 tầng: tìm vùng + lọc cáp → xác minh defect / not_defect / uncertain → phân loại → hiệu chỉnh tin cậy + từ chối theo lớp → đánh giá kết hợp | GPT vòng 3 |
| D13.b | bước 1 = audit toàn bộ box sai U2 trên pilot; **ngưỡng đặt SAU audit**, khoá trước chấm | GPT vòng 3 |
| D13.c | âm có kiểm soát theo nhóm, mỗi nhóm có dương đối chứng; không lấy vùng AI không báo làm âm | GPT vòng 3 |
| D13.d | `not_defect_candidate` của bộ xác minh không phải nhãn âm | GPT vòng 3 |
| D13.h | lô đánh giá cuối lấy từ lượt quay chưa dùng | GPT vòng 3 |
| D13.i | lỗi chính đo được = box sai (sai lớp chưa đo) → giảm box sai trước | Claude (Andy chốt) |
