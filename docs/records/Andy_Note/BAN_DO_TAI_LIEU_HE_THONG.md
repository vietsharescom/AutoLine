# Bản đồ tài liệu hệ thống AutoLine — file nguồn + file phải luôn cập nhật
**Máy tự sinh — không sửa tay.** Sinh lại mỗi lần mở phiên và sau mỗi thay đổi (`scripts/progress.py` gọi `scripts/ban_do_tai_lieu.py`); tệp có phiên bản trong tên tự trỏ bản mới nhất · Andy Tin #1694–#1696

**Luật:** đổi lớp trên → sửa các lớp dưới **cùng lượt** (bộ FINAL luật 8). Thứ tự đọc: **2 Kiến trúc → 4 Kế hoạch → trạng thái (pipeline.html + PROJECT_STATUS)**. Chỗ mâu thuẫn: lớp số nhỏ thắng (1 > 2 > 3 …); trong lớp 2, tệp 0 kiến trúc đích thắng CONS-040 (QĐ 324).

## 1 · Nguồn yêu cầu
*gốc mọi yêu cầu — chỉ lời Andy + 3 slide James*

| Tên | Mở | Đường dẫn đầy đủ | Vai trò | Phiên bản / trạng thái |
|---|---|---|---|---|
| Thư mục nguồn (QĐ + lời Andy) | [mở](../source) | `D:\AutoLine\docs\records\source` | mọi QĐ nguyên văn; thiết kế chỉ dựa vào đây | thư mục · 428 mục |
| 3 slide James | [mở](../source/20261009_james_slides) | `D:\AutoLine\docs\records\source\20261009_james_slides` | đề bài gốc (cold start · Stage 1 · Stage 2) | thư mục · 4 mục |
| QĐ 319 kiến trúc đích | [mở](../source/20261114_andy_aln_qd319_duyet_kien_truc_dich.md) | `D:\AutoLine\docs\records\source\20261114_andy_aln_qd319_duyet_kien_truc_dich.md` | duyệt kiến trúc | v1.0 |
| QĐ 322 Gold là cổng chấm | [mở](../source/20261115_andy_aln_qd322_gold_la_cong_khong_la_dieu_kien_bat_dau.md) | `D:\AutoLine\docs\records\source\20261115_andy_aln_qd322_gold_la_cong_khong_la_dieu_kien_bat_dau.md` | Gold giữ chỗ video, vẽ ô 28a | v1.2 |
| QĐ 324 chuẩn = đặc tả | [mở](../source/20261115_andy_aln_qd324_chuan_la_dac_ta_khong_la_hydro.md) | `D:\AutoLine\docs\records\source\20261115_andy_aln_qd324_chuan_la_dac_ta_khong_la_hydro.md` | chuẩn = cây lớp + đặc tả; Hydro không là chuẩn | — |
| QĐ 325 G1–G3 · ô 54 · ô 15a | [mở](../source/20261115_andy_aln_qd325_gold_tro_giup_ban_giao_o_rag.md) | `D:\AutoLine\docs\records\source\20261115_andy_aln_qd325_gold_tro_giup_ban_giao_o_rag.md` | Gold có trợ giúp · bàn giao · RAG chưa bật | v1.5 |

## 2 · Kiến trúc (tệp 0 bộ FINAL — thắng mọi tài liệu cũ)
*hệ thống làm gì, làm thế nào*

| Tên | Mở | Đường dẫn đầy đủ | Vai trò | Phiên bản / trạng thái |
|---|---|---|---|---|
| Lưu đồ kiến trúc đích (ảnh) | [mở](KIEN_TRUC_DICH_QD319.png) | `D:\AutoLine\docs\records\Andy_Note\KIEN_TRUC_DICH_QD319.png` | 54 ô + 02a / 02b / 15a / 28a / 35a / K0 | tệp |
| Lưu đồ kiến trúc đích (nguồn mermaid) | [mở](KIEN_TRUC_DICH_QD319.mmd) | `D:\AutoLine\docs\records\Andy_Note\KIEN_TRUC_DICH_QD319.mmd` | sửa ở đây rồi vẽ lại ảnh; dòng đầu ghi phiên bản | v1.6b |
| SOFTWARE_ARCHITECTURE (kiến trúc phần mềm) | [mở](../../iso/SOFTWARE_ARCHITECTURE.md) | `D:\AutoLine\docs\iso\SOFTWARE_ARCHITECTURE.md` | THẾ NÀO — ISO/IEC/IEEE 42010 + 1016 | v1.6b |
| SRS (yêu cầu hệ thống) | [mở](../../iso/SRS.md) | `D:\AutoLine\docs\iso\SRS.md` | CÁI GÌ — ISO/IEC/IEEE 29148; nhóm KT = kiến trúc đích | v3.12 |

## 3 · Đặc tả (chuẩn chung người + máy)
*lớp gì, đo thế nào, dùng đặc tính vào việc gì*

| Tên | Mở | Đường dẫn đầy đủ | Vai trò | Phiên bản / trạng thái |
|---|---|---|---|---|
| Cây lớp AutoLine | [mở](../../../configs/taxonomy/canonical_classes_v0.1.yaml) | `D:\AutoLine\configs\taxonomy\canonical_classes_v0.1.yaml` | 8 lớp + OTHER; taxonomy 1.1.0 | v0.1 |
| Ánh xạ tên nguồn → lớp | [mở](../../../configs/taxonomy/source_class_mapping_v0.1.yaml) | `D:\AutoLine\configs\taxonomy\source_class_mapping_v0.1.yaml` | 7 lớp Hydro / tên GPT → cây lớp | v0.1 |
| REF-018 V3 đặc tả (máy đọc) | [mở](../../../configs/ref018_v3) | `D:\AutoLine\configs\ref018_v3` | Phần A định nghĩa · B vẽ · C máy đo · D quyết định | thư mục · 9 mục |
| REF-018 V3 (báo cáo người đọc) | [mở](../reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/V2_REF018_V3/README.md) | `D:\AutoLine\docs\records\reports\ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066\V2_REF018_V3\README.md` | giải thích V3 | v1.2 |
| Annotation Spec V4 — README EXP-113 | [mở](../../../experiments/ALN-EXP-113_20261113_EXP_A_QUY_CHUAN_VE_BOX/README.md) | `D:\AutoLine\experiments\ALN-EXP-113_20261113_EXP_A_QUY_CHUAN_VE_BOX\README.md` | quy chuẩn vẽ box (G1–G3 sẽ ghi vào đây) | v0.1 · APPROVED — |
| Class Card LineVue REF-017 | [mở](../references/ALN-REF-017_20261108_CLASS_CARD_LINEVUE_V0.md) | `D:\AutoLine\docs\records\references\ALN-REF-017_20261108_CLASS_CARD_LINEVUE_V0.md` | định nghĩa + ảnh mẫu cho người | v0.2 · APPROVED (QĐ 175, [nguồn](../source/20261 |
| Bảng mức tự động theo lớp (cong_lop.yaml) | [mở](../../../configs/cong_lop.yaml) | `D:\AutoLine\configs\cong_lop.yaml` | L1 / L2 / L3 từng lớp — CHƯA TẠO (FID-026) | v0.3 |

## 4 · Kế hoạch triển khai
*làm gì, thứ tự nào*

| Tên | Mở | Đường dẫn đầy đủ | Vai trò | Phiên bản / trạng thái |
|---|---|---|---|---|
| Kế hoạch chuẩn RPT-046 | [mở](../reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/ALN-RPT-046_KE_HOACH_CHUAN_v1.6.md) | `D:\AutoLine\docs\records\reports\ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066\ALN-RPT-046_KE_HOACH_CHUAN_v1.6.md` | V1–V19 · giai đoạn 1–5 · §4a kiến trúc (tự chọn bản mới nhất) — v1.5 chưa theo QĐ 320–325, cần v1.6 | — |
| Kế hoạch chi tiết theo task | [mở](../reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/KE_HOACH_CHI_TIET_TASK_v0.2.md) | `D:\AutoLine\docs\records\reports\ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066\KE_HOACH_CHI_TIET_TASK_v0.2.md` | T01–T27 (tự chọn bản mới nhất) — v0.1 DRAFT, cần v0.2 (ALN-324) | v0.2 |
| Bản đồ bước pipeline | [mở](../../../configs/pipeline_map.yaml) | `D:\AutoLine\configs\pipeline_map.yaml` | bước · FID / EXP · dang_lam (sửa tay) | — |
| Backlog việc ALN | [mở](../../../configs/backlog.yaml) | `D:\AutoLine\configs\backlog.yaml` | mã ALN-nnn · trạng thái · DoD | — |
| Trang kế hoạch (máy sinh) | [mở](Main%20reports/pipeline.html) | `D:\AutoLine\docs\records\Andy_Note\Main reports\pipeline.html` | xem trạng thái; sinh bằng scripts/progress.py | tệp |

## 5 · Điều hành (giữ Claude đi đúng đường)
*nhắc, ghi, kiểm*

| Tên | Mở | Đường dẫn đầy đủ | Vai trò | Phiên bản / trạng thái |
|---|---|---|---|---|
| CLAUDE.md | [mở](../../../CLAUDE.md) | `D:\AutoLine\CLAUDE.md` | hợp đồng vận hành Claude đọc mỗi phiên — 10 phần, thứ bậc thẩm quyền, bảng nguồn sự thật (Andy Tin #2420) | — |
| MASTER EXECUTION DIRECTIVE | [mở](../../operations/MASTER_EXECUTION_DIRECTIVE.md) | `D:\AutoLine\docs\operations\MASTER_EXECUTION_DIRECTIVE.md` | chỉ thị điều hành cấp cao, nguyên văn Andy (Tin #2407) | — |
| Bảng tiến độ V1–V19 + release checklist | [mở](../../operations/TIEN_DO_V1_V19.md) | `D:\AutoLine\docs\operations\TIEN_DO_V1_V19.md` | nguồn DUY NHẤT Bảng A (Andy D4, Tin #2420) | — |
| PROJECT_STATUS | [mở](../../../PROJECT_STATUS.md) | `D:\AutoLine\PROJECT_STATUS.md` | WORKING_ON · hàng đợi phiên · quyết định · sai sót | — |
| AIMS (sổ tay quản lý) | [mở](../../iso/AIMS_MANUAL.md) | `D:\AutoLine\docs\iso\AIMS_MANUAL.md` | quy trình · hồ sơ · 5 lớp kiểm soát AI K1–K5 | v2.29 |
| Bộ FINAL — mục lục RPT-012 | [mở](../BO_CHOT/README.md) | `D:\AutoLine\docs\records\BO_CHOT\README.md` | thứ bậc văn bản; tệp 0 = kiến trúc đích | v1.5 · APPROVED |
| Bộ FINAL — danh sách máy kiểm | [mở](../../../configs/bo_chot.yaml) | `D:\AutoLine\configs\bo_chot.yaml` | test_bo_chot đỏ khi lệch | — |
| CONS-040 (thiết kế cũ, còn hiệu lực một phần) | [mở](../BO_CHOT/ALN-CONS-040_20261102_CONSULTATION_REPORT_TONG_HOP_PIPELINE_MODEL_DATA_GOLD.md) | `D:\AutoLine\docs\records\BO_CHOT\ALN-CONS-040_20261102_CONSULTATION_REPORT_TONG_HOP_PIPELINE_MODEL_DATA_GOLD.md` | A1 / A3–A6 hết hiệu lực (QĐ 324) | v1.7 · APPROVED |
| Sổ cái dự án | [mở](Main%20reports/SO_CAI_AUTOLINE.md) | `D:\AutoLine\docs\records\Andy_Note\Main reports\SO_CAI_AUTOLINE.md` | mỗi sự kiện chính 1 mục + hình | — |
| Bối cảnh gửi AI tư vấn REF-013 | [mở](../references/ALN-REF-013_20261101_BOI_CANH_DU_AN_CHO_AI_TU_VAN.md) | `D:\AutoLine\docs\records\references\ALN-REF-013_20261101_BOI_CANH_DU_AN_CHO_AI_TU_VAN.md` | dán cho AI mới trước khi hỏi | v2.5 · DONE |
| Rà chéo kiến trúc ↔ ISO RPT-047 | [mở](../reports/ALN-RPT-047_20261115_RA_CHEO_KIEN_TRUC_ISO_QD319/README.md) | `D:\AutoLine\docs\records\reports\ALN-RPT-047_20261115_RA_CHEO_KIEN_TRUC_ISO_QD319\README.md` | báo cáo một lần: lệch gì, đã sửa gì (§00) | v0.2 · DRAFT |
| Tranh luận Andy ↔ Claude RPT-038 §9b | [mở](../reports/ALN-RPT-038_20261111_TONG_KET_PHIEN36_VA_KE_HOACH/README.md) | `D:\AutoLine\docs\records\reports\ALN-RPT-038_20261111_TONG_KET_PHIEN36_VA_KE_HOACH\README.md` | dòng T1…T39 | v1.5 · DRAFT — chờ Andy đọc |

## 6 · Thực thi
*từng việc cụ thể*

| Tên | Mở | Đường dẫn đầy đủ | Vai trò | Phiên bản / trạng thái |
|---|---|---|---|---|
| FID cổng VLM (FID-026) | [mở](../../features/ALN-FID-026_20261115_CONG_VLM_GOI_TEN.md) | `D:\AutoLine\docs\features\ALN-FID-026_20261115_CONG_VLM_GOI_TEN.md` | DRAFT chờ duyệt (ALN-325) | v0.3 · APPROVED |
| Thư mục FID | [mở](../../features) | `D:\AutoLine\docs\features` | thiết kế từng phần; FID-022…025 chưa viết | thư mục · 19 mục |
| README EXP-123 RAG vết dài mảnh | [mở](../../../experiments/ALN-EXP-123_20261115_RAG_VET_DAI_MANH/README.md) | `D:\AutoLine\experiments\ALN-EXP-123_20261115_RAG_VET_DAI_MANH\README.md` | DRAFT chờ duyệt | v0.1 · DRAFT — chờ Andy duyệt (QĐ 109) |
| README EXP-121 Qwen + class card | [mở](../../../experiments/ALN-EXP-121_20261114_GOI_LOP_ZERO_SHOT_CLASS_CARD/README.md) | `D:\AutoLine\experiments\ALN-EXP-121_20261114_GOI_LOP_ZERO_SHOT_CLASS_CARD\README.md` | DRAFT chờ duyệt | v0.1 · DRAFT — chờ Andy duyệt (QĐ 109) |
| Cấu hình nháp đang vận hành (nháp B) | [mở](../../../configs/stage1_nhap.yaml) | `D:\AutoLine\configs\stage1_nhap.yaml` | RF 1 lớp + top-7, GPT tắt — hệ chạy thật hôm nay | v0.2 |
| Code | [mở](../../../src/autoline) | `D:\AutoLine\src\autoline` | module theo tầng (SOFTWARE_ARCHITECTURE §2) | thư mục · 33 mục |
| Test | [mở](../../../tests) | `D:\AutoLine\tests` | pytest — gồm test_bo_chot, test_leak_guard | thư mục · 117 mục |

## Kiểm tra
Mọi đường dẫn đều có thật.
