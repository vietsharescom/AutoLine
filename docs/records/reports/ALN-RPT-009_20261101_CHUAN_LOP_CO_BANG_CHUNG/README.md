# ALN-RPT-009 — Chuẩn lớp có bằng chứng: bảng khoảng trống 7 lớp × 21 cặp × mức S1 · ca khó · bài kiểm mù nội bộ · card nhãn nguồn
ID: ALN-RPT-009 | Version: v0.3 | Status: DRAFT | Date: 2026-11-01
Truy vết: SRS-DATA-001, SRS-DATA-002, SRS-CS-001 · QĐ 62, 63, 67, 68 · ALN-REF-014 v1.2
Owner: Andy Phan | Author: Claude AutoLine | Project: AutoLine (`project_id: autoline`)
Backlog: **ALN-126** · Andy #417 đồng ý tạo · số đo từ [ALN-EXP-016](../../../../experiments/ALN-EXP-016_20261101_HYDRO_DATA_CHUAN_LOP/README.md) · khung v0.3 theo [ALN-CONS-032](../../consultations/ALN-CONS-032_20261101_CONSULTATION_REPORT_GPT_KIEM_RPT009.md) §4 (QĐ 68)

## 1. Tóm tắt + nguyên tắc nguồn và phạm vi kết luận (QĐ 68 — CONS-032 P0.2)
*(Tóm tắt điền sau EXP-016.)* Báo cáo này là **nơi duy nhất** ghi kết quả ALN-126 (QĐ 63, REF-014 §3). Andy quyết luật; nhãn chuyên gia Hydro kiểm; Claude đo / dựng / chấm.
**Nhãn chuyên gia Hydro là mốc đối chiếu có nguồn gốc chuyên gia, KHÔNG phải tài liệu định nghĩa đầy đủ 7 lớp.** Mọi kết luận ghi đúng một nhãn nguồn:
- `HYDRO_SOURCE` — nội dung Hydro **công bố** (tên lớp, mức, bảng S1).
- `HYDRO_DATA` — số **đo mô tả** trên box chuyên gia (EXP-016); một thuộc tính / phân bố tìm thấy ở đây **không phải tiêu chí Hydro chính thức**.
- `AUTOLINE_OPERATIONAL` — luật vận hành AutoLine đã qua **bài kiểm mù nội bộ** (§4), tiêu chí đăng ký trước.
- `HYPOTHESIS` — giả thuyết (kể cả phát hiện `EXPLORATORY` §6), chỉ dùng trong thí nghiệm.
- `UNRESOLVED` — chưa đủ căn cứ.
**`AUTOLINE_OPERATIONAL` ≠ "chuyên gia Hydro xác nhận".** Dự án không có chuyên gia (QĐ 62).

## 2. Bảng khoảng trống (REF-014 bước 1) — cột tách, không gộp (CONS-032 P0.1)
*(chờ EXP-016)* Mỗi ô lớp × mức và mỗi cặp ghi **riêng từng cột** — không dùng một chữ "trạng thái" cho nhiều nghĩa:
| Cột | Nội dung | Giá trị |
|---|---|---|
| `nguon` | nguồn định nghĩa | `HYDRO_SOURCE` / `HYDRO_DATA` / — + tham chiếu |
| `so_nhom` · `fold` | số nhóm vết độc lập + phân bố theo fold | số · 5 số |
| `so_do` | số đo / quan hệ quan sát được (EXP-016 M2–M4) | trung vị + IQR, hoặc — |
| `quan_he_cap` | (chỉ cặp) xem §2.2 | 4 số tách |
| `bang_chung` | **trạng thái bằng chứng** | `DU` (≥ 10 nhóm, đo đạt Q1–Q5) · `INSUFFICIENT_EVIDENCE` · `NOT_TESTED` |
| `luat` | **trạng thái luật** (không thay cho `bang_chung`) | `CHUA_CO` · `H-nn` (giả thuyết, §3) · `AUTOLINE_OPERATIONAL` · `UNRESOLVED` |
| `can` | việc tiếp | `can_andy` · `can_bai_kiem` · `can_chuyen_gia — không có (QĐ 62) → UNRESOLVED` |
| `ket_qua` | nguồn gốc kết quả (QĐ 67) | `PRE_REGISTERED` / `EXPLORATORY` / `INSUFFICIENT_EVIDENCE` / `NOT_TESTED` |
### 2.1 7 lớp × mức S1
### 2.2 21 cặp lớp — bốn nghĩa của "cặp", báo tách (CONS-032 P1.1)
| Nghĩa | Đo bằng | **Không** được suy ra |
|---|---|---|
| (a) cùng có mặt trong một **nhóm vết** | EXP-016 M3: số nhóm vết có cả 2 lớp | (a) cao ≠ hai lớp phân biệt được / không được |
| (b) cùng xuất hiện trong một **khung** | số khung có box cả 2 lớp | (b) ≠ cùng một vùng |
| (c) hai box **chồng nhau hình học** | IoU box khác lớp cùng khung (chỉ tả — FID-007 B3) | IoU cao ≠ khó phân biệt |
| (d) **khó phân biệt bằng mắt** | **chỉ** từ bài kiểm mù nội bộ §4 (nhầm giữa 2 lớp) | không lấy từ (a)–(c) |

## 3. Giả thuyết + luật Andy đặt (REF-014 bước 3) — mỗi luật một mã `H-nn` (CONS-032 P0.4)
*(chưa có)* Mỗi giả thuyết một dòng, đủ chuỗi truy vết:
| Trường | Ghi |
|---|---|
| `H-nn` | mã giả thuyết, không dùng lại |
| cặp / lớp | — |
| phát hiện gốc | từ EXP-016 (mục, số) hoặc §6 khám phá (mã) |
| nhóm vết + fold đã xem khi tạo | danh sách (từ `scripts/so_nhin.py`) |
| thời điểm tạo giả thuyết | — |
| luật (1 câu, lời Andy nguyên văn) + phiên bản | v1, v2… (sửa = phiên bản mới, giữ bản cũ) |
| điều kiện `uncertain` | — |
| thời điểm **khoá luật** | trước khi mở tập kiểm |
| tập kiểm mù (mã, §4) | đã khoá trước luật |
| kết quả | PASS / FAIL / INCONCLUSIVE / UNRESOLVED (§4) |
| card (phiên bản) | §5 |

## 4. Bài kiểm mù NỘI BỘ (REF-014 bước 4) — 4 điều kiện (CONS-032 P0.3)
*(chưa có)*
1. **Tập kiểm khoá TRƯỚC khi Andy đặt luật** — chọn bằng seed từ fold dành riêng (luật người: một lần chia, QĐ 67), ghi mã tập + danh sách nhóm vết + thời điểm khoá; không dùng nhóm vết nào của tập để tạo / chọn / sửa luật.
2. **Người áp luật không thấy nhãn chuyên gia** của crop trước khi ghi kết quả (trang kiểm không hiện lớp; đáp án mở sau khi nộp).
3. **Ghi tiếp xúc trước:** loại mọi nhóm vết Andy đã xem (REF-011 bài kiểm 1, 2, bảng mẫu; trang ca khó §3); phần còn lại ghi "Andy chưa xem" kèm nguồn đối chiếu.
4. **Bốn kết quả:** **PASS** — đạt tiêu chí đăng ký trước · **FAIL** — đủ bằng chứng không đạt · **INCONCLUSIVE** — mẫu quá ít / KTC rộng, không phân biệt được PASS với FAIL · **UNRESOLVED** — chưa có luật đáng tin. Tiêu chí (ngưỡng + KTC theo nhóm vết) **chốt trước** khi Andy làm.
Andy vừa đặt vừa áp luật → đây là **bài kiểm mù nội bộ đối với nhãn tham chiếu**, **không** phải xác nhận độc lập bởi chuyên gia. PASS chỉ nâng lên `AUTOLINE_OPERATIONAL`. Sau khi Andy làm, tập này **đã bị nhìn** đối với luật của Andy (vẫn dùng được để đo người mới / GPT — ghi sổ lượt nhìn).

## 5. Card 7 lớp — truy từng trường tới bằng chứng (REF-014 bước 5, CONS-032 P1.2)
*(chưa có)* Bản cuối đưa vào `configs/class_cards/hydro7_tu_dien.yaml` (FID-014 v1.2 §3.1b). Mỗi trường mang nguồn riêng; **thiếu bằng chứng → `UNRESOLVED`, không điền cho đủ**:
| Trường card | Nguồn được phép |
|---|---|
| `dinh_nghia_lop` | `HYDRO_SOURCE` (ghép mức S1, không thêm ý) hoặc `AUTOLINE_OPERATIONAL` đã kiểm |
| `muc_s1` | `HYDRO_SOURCE` |
| `dau_hieu` (dương) | ảnh chuyên gia + nhóm vết + fold; luật `AUTOLINE_OPERATIONAL` |
| `khong_phai_trong_lop` (âm) | bằng chứng phân biệt với lớp dễ nhầm (§4) |
| `lien_quan` (lớp dễ nhầm) | §2.2 (d) — **không** từ (a)–(c) |
| luật chuyên gia | **không có** (QĐ 62) |
| `bat_dinh` | luật vận hành + điều kiện thiếu bằng chứng (FID-007 D1b) |
| `bang_chung` | EXP-016 mục · nhóm vết · fold · mã bài kiểm · `H-nn` |

## 6. Kết quả khám phá (`EXPLORATORY`) — QĐ 67, 68
*(chưa có)* Mỗi phát hiện một mã `E-nn`: phát hiện ban đầu · nhóm vết + fold đã xem · thời điểm · câu hỏi / giả thuyết phát sinh (→ `H-nn` §3) · phiên bản luật tạo ra · thời điểm khoá luật · tập kiểm dự kiến · kết quả bài kiểm. **Không** chuyển thành luật / định nghĩa khi chưa qua §4.

## 7. Sai lệch so với kế hoạch + nhật ký tiếp xúc dữ liệu — QĐ 67, 68
*(chưa có)* (a) Mọi thay đổi so với README EXP-016 / REF-014 sau khi đã xem kết quả: sửa gì · vì sao · phiên bản / lượt mới · ảnh hưởng tới kết luận. (b) **Nhật ký tiếp xúc** từ `scripts/so_nhin.py`: thời điểm · fold · tệp · loại nội dung (số liệu / ảnh / nhãn) · người · quyết định bị ảnh hưởng · số lần nhìn mỗi fold. Đã xem tập kiểm trước khi khoá luật → ghi **nhiễm thông tin**, tập đó **không** còn được gọi là tập kiểm mù.
Đếm lượt nhìn là **dấu vết kiểm toán**, không tự xoá rò rỉ đã xảy ra.

## 8. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.3 | 2026-11-01 | QĐ 68 (Andy #428 "ok", CONS-032 §4): §1 nguyên tắc nguồn + phạm vi kết luận · §2 cột tách (bằng chứng ≠ luật) · §2.2 bốn nghĩa của cặp · §3 mã giả thuyết `H-nn` + chuỗi truy vết + thời điểm · §4 bốn điều kiện + PASS / FAIL / INCONCLUSIVE / UNRESOLVED + "nội bộ" · §5 card truy từng trường · §6 mã `E-nn` · §7 nhật ký tiếp xúc |
| v0.2 | 2026-11-01 | QĐ 67: §6 kết quả khám phá · §7 sai lệch so với kế hoạch + số lần nhìn fold |
| v0.1 | 2026-11-01 | Khung (Andy #417 đồng ý tạo EXP-016 + RPT-009 cho ALN-126) |
