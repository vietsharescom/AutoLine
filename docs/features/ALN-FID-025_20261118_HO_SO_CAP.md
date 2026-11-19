# ALN-FID-025 — Hồ sơ cáp / miền + thư viện K0 (bản AS-BUILT — phần đang chạy là hồ sơ cáp A / B / C LineVue)
ID: ALN-FID-025 | Version: v0.1 | Status: DRAFT (as-built) | Date: 2026-11-18
Truy vết: SRS-KT-004 | Bước pipeline: lưu đồ kiến trúc ô 09 · K0 · TASK v0.2 **T18**
Owner: Andy Phan | Author: Claude | Làm ở (đang chạy): `configs/stage1_nhap.yaml` (`loai_cap`) · `configs/chuan_v02_khoa.yaml` (`soi_px_theo_cap`, 3 vùng theo cáp) · `src/autoline/ap_chuan.py` (`soi_px`, `nguong_ba_vung(ck, cap)`, `vung_abrasion`) · `scripts/stage1_xu_ly_lo.py` (ngưỡng theo cáp từ nhãn lô)
Hai bảng (QĐ 336 / 337): dữ liệu = [DATASET_TABLE](../../data/DATASET_TABLE.xlsx) ← `configs/data_sources.yaml` · đặc tả = [Sổ đặc tính REF-018 V3](../records/references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (DT01 · DT15)
Dự án: AutoLine · Căn cứ: QĐ 319 (ô 09 hồ sơ cáp) · QĐ 324 (K0) · QĐ 374 (giai đoạn 1 chỉ LineVue) · QĐ 382 (ngưỡng YAML Claude chỉnh + báo) · Andy Tin #2435 / #2436

> **Vì sao viết bây giờ (Tin #2435):** TASK v0.2 ghi FID-025 "chưa viết" vì chờ EXP-122 (gán hồ sơ nền bỏ-1-video, README chưa duyệt). Thực tế phần **hồ sơ cáp theo loại (A / B / C)** đã chạy trong EXP-141 + Stage 1 → FID này ghi phần đang chạy; phần tự nhận diện miền (MATCH / NEAR / OOD / COLD_START) và K0 vẫn chưa làm.

## 1. Mục tiêu
Mỗi ảnh / video biết **thuộc cáp nào** và mang **thông số nền của cáp đó** (px / sợi, ngưỡng theo cáp) để mọi số đo + luật dùng đúng thang — tránh lỗi cũ dùng 69,3 px / sợi cố định cho cả cáp B / C.

## 2. Phạm vi
| Làm (đang chạy) | Chưa làm |
|---|---|
| Loại cáp A / B / C LineVue: bảng theo video, video chưa có trong bảng → theo bề rộng dải cáp (px) (`stage1_nhap.yaml loai_cap`) | **Tự nhận** cáp / miền từ ảnh (đo nền: bề rộng, hướng sợi, màu, nhám → MATCH / NEAR / OOD / COLD_START) — cần EXP-122 |
| px / sợi theo cáp: A 69,3 · B 56,0 · C 43,6 | Thư viện K0 (tri thức nền: hồ sơ mẫu, ví dụ đã xác nhận) |
| Ngưỡng 3 vùng + vùng ABRASION đọc theo cáp (`nguong_ba_vung(ck, cap)`) | Hồ sơ Hydro / khách mới (giai đoạn 2) |
| Chỉ số + ngưỡng theo cáp từ nhãn lô (`stage1_xu_ly_lo.py --tong --ap`, cần ≥ 20 box / cáp) | Góc lệch sợi (T30) |

## 3. Cách làm (as-built)
`video → loai_cap (YAML: bảng theo video, dự phòng theo bề rộng dải px) → ap_chuan.soi_px(loai_cap) → mọi số đo theo sợi (FID-024) + ngưỡng 3 vùng theo cáp → lô Stage 1 có nhãn → stage1_xu_ly_lo tính lại ngưỡng từng cáp → Claude áp YAML có phiên bản + báo Andy (QĐ 382)`.

## 4. Tiêu chí đạt
| Tiêu chí | Hiện trạng |
|---|---|
| Mọi ảnh lô có loại cáp | ✅ (bảng theo video + dự phòng bề rộng dải) |
| Số đo dùng px / sợi đúng cáp | ✅ chuỗi EXP-141 + Stage 1 |
| Ngưỡng theo cáp có số từ nhãn người | ❌ 0 cáp (chưa lô nào chấm) |
| Tự nhận cáp / OOD trên video lạ | ❌ chưa làm (EXP-122) |

## 5. Test
`tests/test_ap_chuan.py` (ngưỡng 3 vùng theo cáp · soi_px). **Thiếu:** test cáp không khai báo → hành vi mặc định phải báo rõ, không âm thầm dùng cáp A.

## 6. Rủi ro + việc tiếp
- Cohort 917 ảnh: "chắc lỗi" cao nhất ở cáp C (0,57 / ảnh, toàn ảnh good) → ngưỡng `sang` chung đang gọi phản xạ cáp nhỏ là lỗi → chỉnh theo cáp khi có nhãn lô (B: đo trong vận hành).
- Dự phòng theo bề rộng dải chỉ phân A / B / C LineVue; khách / cáp mới cần bước tự nhận miền + OOD (EXP-122) trước giai đoạn 2.

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.1 | 2026-11-18 | Bản as-built đầu (Andy Tin #2435 / #2436): ghi phần hồ sơ cáp A / B / C đang chạy + phần thiếu (tự nhận miền · K0) |
