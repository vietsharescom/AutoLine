# Danh sách tài liệu đã chốt cần chuyển sang AutoLine (2026-10-29)
Từ: phiên Claude ở `D:\LineVue_Label` · Cho: phiên Claude ở `D:\AutoLine` · Andy yêu cầu #2239: "kiểm tra lại tài liệu nào bàn thảo đã chốt lại và cần cho autoline sử dụng thì chuyển sang cho autoline"
**Vì sao là danh sách, không chép thẳng:** hook LVL chặn ghi ra ngoài `D:\LineVue_Label` (LVL đóng băng, RPT-041 §1). Phiên AutoLine **đọc** LVL được → chép theo bảng dưới, so sha256 (16 ký tự đầu, đo 2026-10-29 — V0), ghi COPY_MANIFEST + sổ kế thừa AutoLine. Tệp đổi sau ngày đo → sha lệch → chép bản mới + ghi lại sha.
Gốc mọi đường dẫn: `D:\LineVue_Label\`.

## 1. Nguồn yêu cầu → chép NGUYÊN vào `D:\AutoLine\docs\records\source\`
| Tệp | sha256 (16) | Nội dung | AutoLine đã có? (V0 29/10) |
|---|---|---|---|
| `docs/records/source/20261029_andy_pipeline_autoline_c_co_dieu_kien.md` | `387c7251b6f5acd2` | lời Andy #2225–#2238: QĐ 164 theo Hydro · licence Kinectrics lưu · gộp train được · **pipeline = C có điều kiện** | **chưa** (AutoLine có `20261029_andy_qd164_licence_gop_train.md` — thiếu phần pipeline #2232–#2238) |
| `docs/records/source/20261009_james_slides/` · `20261017_andy_quyen_du_lieu_linevue.md` · `20261027_andy_hydro_kinectrics_giay_phep_day_nen_camera.md` · `20261028_andy_qd163_…` · `20261028_andy_qd164_…` · `20261028_andy_rpt037_…` · `20261028_andy_qd170_v3_…` | (đã chép) | đề bài + QĐ 36, 161–171 | **có** |
| `docs/records/source/20260916_james_scope/` | — | scope James 16/09 | **Andy quyết** (OPN-08) |

## 2. Căn cứ ĐÃ CHỐT → chép vào AutoLine (references / consultations), giữ mã gốc LVL trong tên hoặc dòng đầu
| Tệp | Trạng thái | sha256 (16) | Vì sao AutoLine cần | Chép vào (đề xuất) |
|---|---|---|---|---|
| `docs/records/consultations/LVL-CONS-051/DANH_GIA_PHAN_2.md` | **căn cứ pipeline Andy duyệt #2238** | `199572086e54d3c1` | nội dung "C có điều kiện" + thứ tự làm | `consultations/LVL-CONS-051_DANH_GIA_PHAN_2.md` |
| `docs/records/daily/2026-10/LVL-DAY-20261028.md` **§7–§8** | căn cứ (phần thiết kế thí nghiệm phân xử) | `17669ce306ca9409` | bảng thiết kế phân xử A / C (ảnh, nhánh, chống thiên lệch, thước, **luật thắng**) | trích §7–§8 vào FID / EXP phân xử của AutoLine, ghi nguồn |
| `docs/records/reports/LVL-RPT-040_…/README.md` | **APPROVED** v0.8 | `b369ce6b47691a10` | kế hoạch A0–A7, §3 module, §4b dataset, §6 quyền | `references/LVL-RPT-040_…md` |
| `docs/records/reports/LVL-RPT-041_…/README.md` | bàn giao v0.5 (§8 đã trả lời 3 câu) | `b286ab64221452dc` | trạng thái, luật, câu hỏi mở | `references/LVL-RPT-041_…md` |
| `docs/records/reports/LVL-RPT-041_…/GOP_Y_SRS_AUTOLINE_20261029.md` | góp ý (dùng để sửa SRS) | `53e6ce8f677c24ea` | 8 điểm + §2b pipeline + §2c | dùng xong ghi vào hồ sơ tư vấn / sửa SRS |
| `docs/records/reports/LVL-RPT-041_…/GOP_Y_KIEN_TRUC_AUTOLINE_20261029.md` | góp ý | `a2e314e6637c9516` | 8 điểm kiến trúc | như trên |
| `docs/records/references/LVL-REF-007_20261027_NGUON_VA_TU_KHOA_CHUAN_DATASET_GOLD.md` (+ thư mục `LVL-REF-007/`) | **căn cứ chuẩn nhãn** — QĐ 166: "định nghĩa Hydro REF-007 §3.3 chép nguyên văn = luật gán nhãn" | `89432395e1a56418` | định nghĩa 7 lớp + mức của chuyên gia Hydro | `references/` (ALN-REF mới, ghi gốc LVL-REF-007) |
| `docs/records/datasets/LVL-DS-001…007_*.md` | thẻ dataset (đã cập nhật xoá / nơi còn) | DS-001 `a6b9431c7009b441` · 002 `e850175f2e8d0605` · 003 `15e4f4974371ebe5` · 004 `e77da27a6f9bb33f` · 005 `c23e1eb1d2ed4a07` · 006 `1113bd371e0cfeb1` · 007 `1fd00b90e6924e73` | nguồn, licence, số ảnh, nơi còn | căn cứ viết thẻ **ALN-DS** mới (A2) — không chép nguyên |
| `docs/records/reports/LVL-RPT-040_…/kiem_ke_dataset_20261028.json` + `bang_chung_xoa_data_raw/` | bằng chứng | `1d1f11d9a59ae434` (json) | kiểm lại DS-003 / 004 khi tải lại Roboflow (sha256 zip + nhãn, tên + cỡ từng tệp) | `datasets/bang_chung/` (A2) |

## 3. Căn cứ NHÁP nhưng là cơ sở của QĐ đã chốt → chép làm tham chiếu (ghi rõ DRAFT, AutoLine chốt lại khi dùng)
| Tệp | Trạng thái | sha256 (16) | QĐ dựa vào | Dùng ở |
|---|---|---|---|---|
| `docs/records/reports/LVL-RPT-037_…/README.md` | DRAFT v0.4 | `832698d953fcac10` | QĐ 168 / 169; pipeline C (§6.2 "fine-tune model nền (C)") | thuật ngữ, bảng dataset, ground truth 7 lớp, **chấm lại 4 đợt A–D**, **kho gộp v1–v4**, thu gọn khung → SRS DATA-010 / 011, A2, N2 |
| `docs/records/reports/LVL-RPT-036_…/README.md` | DRAFT v0.9 | `5b6dfb7b0d989471` | QĐ 165 (chuẩn hoá **S1–S5**), QĐ 162 (mọi đường kính dây) | SRS DATA-006 / 007, A2 |
| `experiments/LVL-EXP-063_20261028_THU_GON_KHUNG_VIDEO/README.md` | DRAFT v0.1 | `cf8811da2eea97ef` | QĐ 169 | N1 → EXP AutoLine mới (mã ALN-) |
| `docs/records/references/LVL-REF-006_…_BANG_LICENCE_THANH_PHAN_PIPELINE.md` | DRAFT v0.3 | `cbd44ab220e8fa71` | licence model (SAM 3, RF-DETR, …) | manifest `usage` / licence model, A5 |
| `runs/OVERHEAT_CERT/` (ngoài git, 15 MB) | dữ liệu duyệt | — (thư mục) | QĐ 166: phần Hydro → **sổ bất đồng** | nhập ở A2 (sổ bất đồng Hydro) |

## 4. CHỈ TRỎ LINK (không chép — lịch sử / đã bị thay)
| Tệp | Vì sao không chép |
|---|---|
| `LVL-RPT-038` (tách nhà, dự phòng) | bị RPT-040 thay |
| `LVL-RPT-039` (rà trộn lẫn) | phân tích cho phương án "ở lại LVL" — đã bỏ; phần cần đã vào góp ý SRS §2c |
| `LVL-CONS-052` / `LVL-CONS-053` | tư vấn về cách tổ chức — đã kết luận vào RPT-040 |
| `LVL-CONS-050`, `LVL-RPT-035` | giai đoạn khảo sát trước QĐ 164 (7 tham số Kinectrics, `surface_dirt` — đã bỏ) |
| `LVL-CONS-051` request + `{pilot, grok, gpt}_phan*.md` | nguyên văn tư vấn — tra khi cần; kết luận đã ở DANH_GIA_PHAN_2 |
| `LVL-REF-004` (mức độ nghiêm trọng) · `LVL-REF-005` (tiêu chuẩn gold, DRAFT) | tham khảo; QĐ 167 không train theo mức |
| EXP / RPT / FID cũ (v1.5) | kết quả v1.5 — chỉ trích số khi so (ghi `@lvl-v1.5-final`) |

## 5. Cách làm ở AutoLine (đề xuất)
1. Chép mục 1 trước (nguồn) → COPY_MANIFEST.
2. Ghi QĐ AutoLine cho pipeline C (từ nguồn mục 1).
3. Chép mục 2 + 3 → mỗi tệp một dòng COPY_MANIFEST (đường dẫn LVL + sha256 + `@` commit LVL) + sổ kế thừa nếu là "kết quả được kế thừa".
4. Sửa SRS / kiến trúc theo 2 tệp góp ý.
5. check_docs + test → báo Andy.
