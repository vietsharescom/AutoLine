# V2 — REF-018 V3: sổ đặc tính kỹ thuật 3 phần (ALN-301) · **v1.0 APPROVED — bản chính thức (QĐ 292)**

Thuộc: [ALN-RPT-046 kế hoạch chuẩn v1.4](../ALN-RPT-046_KE_HOACH_CHUAN_v1.4.md) §4 V2 · QĐ 277 (D10: ngừng thêm ngưỡng vào V2, dựng V3 3 phần, không xoá số cũ) · cây lớp [V1 v1.0](../V1_CAY_LOP/README.md) (QĐ 287).
Loại việc: máy làm, **không phải thử nghiệm**. Andy xem: **§3 năm dòng mẫu** (~10 phút).

## 1. Đã làm
| Phần | Tệp máy (nguồn) | Nội dung |
|---|---|---|
| A Defect Specification | [defect_spec.yaml](../../../../../configs/ref018_v3/defect_spec.yaml) | 9 mục (8 lớp lỗi theo cây v1.0 + OTHER): định nghĩa · chuẩn nguồn (Hydro S1 / LineVue QĐ) · mức · dấu hiệu dương · ảnh · train (lớp / vùng âm) |
| B Annotation Specification | [annotation_spec.yaml](../../../../../configs/ref018_v3/annotation_spec.yaml) | **khung**: 3 hình học (defect_instance · tight_box · review_roi) · 4 loại vùng đo · OTHER không box; luật vẽ từng lớp = **V4 EXP-A** (chờ README duyệt) |
| C Machine Specification | [machine_spec.yaml](../../../../../configs/ref018_v3/machine_spec.yaml) | **61 / 61 dòng BANG_CHINH V2 chuyển sang, không mất số** (test so từng ô ngưỡng / AUC / n); mỗi dòng: `feature_id` · node cây lớp · vùng đo theo nguồn · trạng thái 7 bậc · quyền dùng · `v2` (giữ cột cũ) |
| Đọc / kiểm | [ref018_v3.py](../../../../../src/autoline/ref018_v3.py) · `tieu_chuan.doc_v3()` | cảnh báo (không chặn): thiếu trường · vùng đo ngoài 4 loại · trạng thái > MEASURED chưa ghi duyệt · quyền vượt trạng thái · node không có trong cây |
| Test | [test_ref018_v3.py](../../../../../tests/test_ref018_v3.py) | 12 xanh |
| Excel xem | [ALN-REF-018_V3_SO_DAC_TINH.xlsx](../../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) | sheet C / A / B; cột `canh_bao`; ô vùng đo **vàng = Claude suy từ chữ V2, cần kiểm** · sinh lại: `python scripts/ref018_v3.py --excel` |

Thang trạng thái (CONS-066 P68) + bậc 0: **CANDIDATE** (chưa đủ) < MEASURED < MEASUREMENT_REVIEWED < SEMANTIC_VALIDATED < THRESHOLD_VALIDATED < TRANSFER_VALIDATED < OPERATIONAL_VALIDATED < FINAL. Quyền dùng tối đa: CANDIDATE = chỉ tham khảo · MEASURED…SEMANTIC = chỉ gắn cờ · THRESHOLD / TRANSFER = xếp hạng · OPERATIONAL / FINAL = quyết định.

## 2. Kết quả chuyển (máy suy, chưa ai duyệt)
| | Số dòng |
|---|---|
| **MEASURED** (có n + vùng đo + nguồn phép đo ở ≥ 1 nguồn) | **10** — đều scratch (khảo sát ALN-278: Hydro mask 140–142 vết · LineVue box 200–209) |
| **CANDIDATE** (có chữ / số nhưng thiếu n hoặc vùng đo dạng cột) | 51 |
| Cao hơn MEASURED | 0 |
| Cảnh báo | 61 / 61 — chung: **chưa có `cong_thuc_version`** (61) · Hydro có n chưa ghi vùng đo (2) |

Theo lớp: scratch 12 · deposit 11 · welded 10 · abrasion 8 · crushed 7 · spaced / bent / broken 4 · corrosion 1. Khớp đánh giá CONS-066 §2.2c (~10–12 dòng MEASURED, 0 dòng VALIDATED).

## 3. Andy xem 5 dòng mẫu
| # | feature_id | Chỉ tiêu | Hydro | LineVue | Trạng thái · quyền | Vì sao |
|---|---|---|---|---|---|---|
| 1 | LONG_SCRATCH.nham | độ nhám | z ≥ 2,37 · AUC 0,89 · n 142 · mask | AUC 0,88 · n 209 · box GPT | **MEASURED** · chỉ gắn cờ | đủ n + vùng đo cả 2 nguồn; **khác vùng đo** (mask ↔ box) → chưa so chung được (RPT-046 §3.4) |
| 2 | LONG_SCRATCH.goc_truc | góc trục vết lệch sợi | ≥ 10° · AUC 0,97 · n 140 · mask | chưa tin cậy (pixel không đạt IoU) · n 200 | **MEASURED** · chỉ gắn cờ | Hydro đủ; LineVue có n nhưng phép đo chưa đạt |
| 3 | ABRASION.coh | phá vân | — (Hydro không có lớp) | 0,96 [0,69–1,04] · 47 box Andy | CANDIDATE · tham khảo | số nằm trong chữ, cột n trống → phải điền n / vùng đo mới lên MEASURED |
| 4 | DEPOSIT.dL | ΔL* (tối) | tối hơn nền, AUC 0,77 (chữ) | −22,94 [−41 … −12] | CANDIDATE · tham khảo | AUC / n không có cột riêng; LineVue đo theo nhóm v1 (cần đo lại theo v5) |
| 5 | BENT_STRAND.goc | góc so với sợi | ≈ 3° vs broken 13°, AUC 0,92, 15 vết (chữ) | — | CANDIDATE · tham khảo | có số tốt nhưng **chỉ trong chữ** → điền n = 15, vùng đo, AUC vào cột là lên MEASURED |

Andy trả lời: "đồng ý cách xếp" hoặc chỉ dòng sai.

## 4. Còn thiếu (ghi thật)
- `cong_thuc_version` cả 61 dòng — cần gắn script + commit tạo số (việc kế V2 bước 2, hoặc khi đo lại ở V5 / V7).
- Vùng đo **Claude suy từ chữ** (ô vàng) — chưa ai kiểm.
- `so_video` · `so_cap` · `transfer_status` trống / CHUA_KIEM — điền khi V3 (kiểm kê + split theo video) xong.
- Số deposit / welded / abrasion LineVue trong V2 đo theo nhóm Andy v1–v3 → đo lại theo **v5** (QĐ 283 / 284) khi dùng.
- Annotation Spec chỉ là khung → V4.

## 5. Việc tiếp
V3 (ALN-302) kiểm kê + split theo video → điền `so_video` / `so_cap` cho Machine Spec · README V4 EXP-A (ALN-303) trình Andy.

## Lịch sử
| Version | Ngày | Thay đổi |
|---|---|---|
| **v1.0 APPROVED** | 2026-11-13 | **QĐ 292** (Andy Tin #1428): V3 chính thức, V2 đóng băng · thêm 9 dòng mức (QĐ 288 / 290) · phần A định nghĩa âm (QĐ 289) |
| v0.1 DRAFT | 2026-11-13 | Tạo (ALN-301, sau QĐ 287 Tin #1413) |
