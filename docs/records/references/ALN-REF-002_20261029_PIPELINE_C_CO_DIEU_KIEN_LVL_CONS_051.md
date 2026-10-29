# ALN-REF-002 — Căn cứ pipeline "C có điều kiện" (LVL-CONS-051 DANH_GIA_PHAN_2 + LVL-DAY-20261028 §7–§8)
ID: ALN-REF-002 | Version: v1.0 | Status: DONE | Date: 2026-10-29
Nguồn: LVL-CONS-051 `DANH_GIA_PHAN_2.md` (đánh giá 3 AI Pilot / Grok / GPT, Phần 2) + LVL-DAY-20261028 — chép nguyên byte | Độ tin cậy: tệp gốc V1; kết luận Claude trong đó V3 tới khi đo | Thẻ: pipeline, model nền, thí nghiệm phân xử
Dự án: AutoLine (project_id: autoline)

## 1. Tóm tắt (3–5 dòng điều cần nhớ)
- **Andy duyệt 2026-10-29 (#2237–#2238 → QĐ 5):** pipeline AutoLine = **"C có điều kiện"** theo DANH_GIA_PHAN_2 §4 dòng "Phương án chọn" + "Tổng hợp Bổ sung 1" (nguồn: `source/20261029_andy_pipeline_autoline_c_co_dieu_kien.md`).
- Giữ khung 3 slide James; **zero-shot Qwen / GPT chạy thật ở cold start**, hiện rõ trong báo cáo; **model nền (B2)** làm nguồn nháp Stage 0 **chỉ khi qua cổng LineVue**, không qua → nhánh dự phòng; thử thêm B2 → B4 → B3 → B1 (B4: hỏi khách 3 câu trước).
- Sau Bổ sung 1: **A (RF-DETR LineVue 1 lớp v1.5) là baseline nghiêm túc, C là giả thuyết cần chứng minh**; số 0,52 / 0,60 chỉ là baseline lịch sử thước v1.5.
- **Thứ tự làm:** ~~chấm lại VALID theo Hydro → khoá VALID v2~~ → **(QĐ 10) vẽ mới bộ kiểm LineVue theo Hydro → khoá** → đo lại A → zero-shot trên VALID v2 → **thí nghiệm phân xử vẽ tay / A / C** (vị trí không phân lớp; luật thắng ghi trước: giờ người −20 %, không giảm recall lớp trọng yếu; chênh nhỏ → INCONCLUSIVE) → P7.
- LVL-DAY-20261028 **§7–§8** = bảng thiết kế thí nghiệm phân xử (ảnh, nhánh, chống thiên lệch, thước, luật thắng) — trích khi viết EXP phân xử AutoLine, ghi nguồn. Phần khác của DAY là lịch sử LVL.

## 2. Dùng cho
QĐ 5 · SRS-P1-006, SRS-S1-003, SRS-DATA-012 · SOFTWARE_ARCHITECTURE §1 (2 mức model) · kế hoạch N2 / N3 (`configs/pipeline_map.yaml`).

## 3. Nội dung (tệp gốc trong ALN-REF-002/, chép nguyên byte 2026-10-29; liên kết tương đối bên trong trỏ hồ sơ LVL — tra ở `D:\LineVue_Label`)
| Tệp (trong thư mục REF) | Nguồn LVL (`D:\LineVue_Label\…`) | sha256 | Bytes |
|---|---|---|---|
| `LVL-CONS-051_DANH_GIA_PHAN_2.md` | `docs/records/consultations/LVL-CONS-051/DANH_GIA_PHAN_2.md` | `199572086e54d3c11b157b597faeb2efaae51c32cfbffb61423f8121dc1995a6` | 28068 |
| `LVL-DAY-20261028.md` | `docs/records/daily/2026-10/LVL-DAY-20261028.md` | `17669ce306ca94095c87b74eec986d1da5d9ca0511651614a486f07080c2c39e` | 23224 |
