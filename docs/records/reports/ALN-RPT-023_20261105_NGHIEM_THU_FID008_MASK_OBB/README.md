# ALN-RPT-023 — Nghiệm thu ALN-FID-008: box → mask → OBB (`mask_obb.py`)
ID: ALN-RPT-023 | Version: v1.0 | Status: DONE | Date: 2026-11-05
Truy vết: SRS-S1-004, SRS-CS-006 · [ALN-FID-008](../../../features/ALN-FID-008_20261104_MASK_OBB.md) v1.0 DONE §4 T1–T10 · §5 phá thử · QĐ 140 / 141 / 143 / 144 / 148 / 149 / **150** · backlog ALN-180 · bước pipeline 7 (ô 4 slide A James)
Owner: Andy Phan | Author: Claude AutoLine | Project: AutoLine (`project_id: autoline`)
Stage: 0 (bước 7)
Yêu cầu: Andy phiên 23 — *"ALN-180 l code xong rồi chạy nghiệm thu"* (QĐ 150) · *"kết quả nghiệm thu thì viết báo áo theo chuẩn docs/features/ALN-FID-008_20261104_MASK_OBB.md"*

## 0. Tóm tắt
| Câu hỏi | Trả lời (V0 — chạy thật 2026-11-05) |
|---|---|
| Kiểm gì | **Code** `src/autoline/mask_obb.py` làm **đúng đặc tả** FID-008 (crop / phóng có ánh xạ toạ độ · SAM 3 P1 / P2 · OBB robust 3 trạng thái · gộp + co hình học · loang) — **không** phải đo "SAM / loang có ích" (việc đó là EXP-030) |
| Tiêu chí §4 | **9 / 9 tiêu chí có cổng ĐẠT** (T1–T7 · T9 · T10) · T8 = số đo, **đã đo** |
| Test | `tests/test_mask_obb.py` **55 passed** trong 5,6 s, không GPU · cả bộ `pytest tests` **1044 passed** |
| Phá thử §5 | percentile 2 / 98 → 0 / 100 (vá trong bộ nhớ, không sửa tệp) → **2 test đỏ** (T2 chấm xa trục · T3) → test bắt được lỗi |
| Chạy thật SAM 3 | T7 thử khô 4 box pilot × 3 chế độ ĐẠT · EXP-030 b1 / b1e / b2 chạy hết 76 box pilot + 161 box Q4 không lỗi (sau sửa kẹp mép, §2) |
| Dùng trong Stage 1 | **Không** trong luồng mặc định — EXP-030 v1.0: không nhánh nào hơn box nháp thô A (QĐ 148); Stage 1 giao box / OBB + lớp (QĐ 149). Giữ làm công cụ hình học tuỳ chọn |

![Nghiệm thu](figs/nghiem_thu_fid008.png)
*Số test đạt theo tiêu chí (xanh) · T7 / T8 = số đo chạy SAM 3 thật trong EXP-030 (xám) · phá thử: 2 test đỏ như mong muốn (đỏ). Script: `docs/records/Andy_Note/Main reports/scripts/fig_qd150_nghiem_thu_fid008.py`.*

## 1. Mục tiêu (FID-008 §1)
Một module **thuần, có test** biến box nháp thành box / OBB gọn hơn theo hai đường: **(B) gộp + co hình học, không SAM** và **(C / D) SAM 3 → mask → OBB**; v0.4 thêm **(E) loang cục bộ** — để EXP-030 đo SAM / loang góp thêm gì so với hình học. Mask chỉ là trung gian (U1).

## 2. Phạm vi (FID-008 §2) — đã làm / không làm
| Hạng mục FID §2 | Hàm / lớp | Trạng thái |
|---|---|---|
| (1) crop / phóng đầu vào SAM 3 + ánh xạ mask về ảnh gốc | `crop_vuong` · `dan_mask` · `Sam3Crop` (chế độ `full` / `crop` / `crop_zoom`) | XONG |
| (2) điểm dương dọc trục (P2) | `diem_truc` | XONG |
| (3) OBB robust 3 trạng thái | `obb_robust` | XONG |
| (4) gộp box cùng trục | `gop_cung_truc` | XONG |
| (5) co bề ngang theo mặt cắt độ sáng | `co_be_ngang` | XONG |
| (6) metadata đủ cho EXP-030 | `xu_ly` → bản ghi §3.5 + mask `.npz` | XONG |
| v0.4 §3.6 loang | `loang` · `xu_ly(…, che_do="loang")` | XONG |
| **Không làm** (§2): mask giao khách U2 · CVAT · FID-000 N12 · train · vùng bất thường | — | Đúng phạm vi; U2 **bỏ** (QĐ 149); N12 → **ALN-188** |

**Lỗi tìm ra khi chạy thật (đã sửa trước nghiệm thu):** EXP-030 b1 lượt `run-20261105t134954z-815718` dừng sau 8 ảnh — box người vẽ lố mép ảnh (y0 = −2,9) → `crop_vuong` báo lỗi. Sửa `xu_ly`: kẹp box trong ảnh trước khi cắt (`box_goc` giữ nguyên) + test `test_box_vuot_mep_anh_duoc_kep` (đỏ → xanh). Lỗi bắt được nhờ chạy dữ liệu thật — test tổng hợp ban đầu không có box lố mép.

## 3. Tiêu chí đạt (FID-008 §4) — kết quả
| # | Tiêu chí | Bằng chứng | Kết quả |
|---|---|---|---|
| T1 | Khứ hồi crop ↔ ảnh gốc mọi `S`, sát mép | `test_T1_crop_khu_hoi` (S 64 / 256 / 2000 × 4 box có sát mép) · `test_T1_cat_anh_pad_khong_meo` · `test_v03_crop_khung_khong_phong_va_zoom` · `test_diem_truc_box_dung_va_obb` — 15 test | **ĐẠT** |
| T2 | 7 mask tổng hợp → đúng trạng thái + trục ± 2° / dài ± 5 % | `test_T2_thang` · `cong` · `dut_doan_tren_truc` · `hai_vet_song_song_sat_nhau` · `cham_xa_truc` · `be_rong_khong_deu` · `rong` — 7 test | **ĐẠT** |
| T3 | Chấm đen xa trục không kéo dài OBB > 5 % | `test_T3_cham_dau_truc_khong_keo_dai` · `test_T3_cham_2_den_5_pt_khong_loc_duoc_theo_luat_fid` (ghi rõ giới hạn: chấm 2–5 % diện tích không lọc được theo luật FID) — 2 test | **ĐẠT** |
| T4 | Gộp cùng trục: gộp / song song xa / lệch 20° / hở > g / bất biến thứ tự | 5 test `test_T4_*` | **ĐẠT** |
| T5 | Co bề ngang vào vạch 3 px · nền phẳng không co · box không thuôn không co | 3 test `test_T5_*` | **ĐẠT** |
| T6 | Số box vào = ra · toạ độ trong ảnh · không NaN | `test_T6_xu_ly` (P1 / P2 × full / crop / crop_zoom, SAM giả) · `test_box_vuot_mep_anh_duoc_kep` (3 chế độ) — 9 test | **ĐẠT** |
| T7 | Thử khô 4 box pilot × 3 chế độ trên SAM 3 thật, đủ metadata | EXP-030 `thu` run `run-20261105t134818z-467ae5`: tensor 1.008² · mask thô 288² · `mask_hw` = ảnh gốc · B hệ số 1, C 3,94 (S 256) · ~0,4 s / box · VRAM 1,1 GB | **ĐẠT** |
| T8 | Nhất quán P1 ↔ P2 (số đo, không cổng) | EXP-030 b2 run `run-20261105t185508z-78cea8`: IoU đa giác OBB trung vị pilot **0,80** (p10 0,58) · Q4 **0,81** (p10 0,64) | **ĐÃ ĐO** |
| T9 | Ca biên v0.2 (vết mảnh 40 % · mask xiên 18° · lệch 20° · khe mép) | 4 test `test_T9_*` + `test_uncertain_qua_ngan` · `test_uncertain_nhieu_manh` — 6 test | **ĐẠT** |
| T10 | Loang: vạch tối / sáng → mask 2–5 px · nền phẳng → fallback · khe mép không loang · mask trong box mở rộng | `test_T10_vach_mo_ra_mask_manh[-12 / +12]` · `nen_phang_fallback` · `khe_mep_khong_loang_vao_khe` · `mask_trong_box_mo_rong` · `gioi_han_tuong_phan_manh_mask_rong_hon` · `test_xu_ly_che_do_loang_khong_can_sam` · `test_loang_meta_d_max` — 8 test | **ĐẠT** |

![OBB robust 8 ca](figs/obb_robust_8_ca.png)
*Mask tổng hợp trong test (không dữ liệu thật) → OBB robust + trạng thái. Script: `docs/records/Andy_Note/Main reports/scripts/fig_fid008_obb.py`.*

![T7 thử khô](figs/thu_4box_ABC.jpg)
*T7: 4 box pilot P01 × chế độ A (full) / B (crop) / C (crop_zoom) trên SAM 3 thật · tím = mask · xanh = box người vẽ (prompt).*

## 4. Test / phép đo (FID-008 §5)
| Mục | Lệnh / cách | Kết quả |
|---|---|---|
| Test viết trước | `tests/test_mask_obb.py` viết đỏ trước code (QĐ 141, SC-20261105-08); thêm T10 đỏ trước `loang` (QĐ 144) | đúng quy trình |
| Chạy test | `python -m pytest tests/test_mask_obb.py -q` | **55 passed**, 5,6 s |
| Phá thử | vá `mask_obb.NGUONG["pct"] = (0, 100)` trong bộ nhớ rồi chạy `-k "T3 or T2"` | **2 failed / 9** (`test_T2_cham_xa_truc` · `test_T3_cham_dau_truc_khong_keo_dai`) — `git diff src/autoline/mask_obb.py` rỗng sau phá thử |
| Cả bộ | `python -m pytest tests -q` (gồm `check_docs`) | **1044 passed** |

## 5. Đọc kết quả — giới hạn
- Nghiệm thu **code đúng đặc tả**, không nói gì về **ích lợi**: EXP-030 v1.0 (QĐ 148) đo trên pilot + Q4 — box nháp thô A cao nhất (R @ IoU 0,5 pilot 0,408 · Q4 0,164), gộp / co / SAM / loang đều thấp hơn.
- Test T1–T6 / T9 / T10 dùng **mask / ảnh tổng hợp** và SAM giả — không thay được chạy thật; chạy thật chỉ có T7 (4 box) + EXP-030 (76 box pilot + 161 box Q4).
- Ngưỡng §3.3 / §3.4 / §3.6 vẫn **V3 PROVISIONAL** (không chỉnh sau khi xem Q4). b1e: nhánh E fallback 33 / 76 box pilot vì σₙ (MAD trong box) bị vân sợi làm phồng — giới hạn của luật, không phải lỗi code.
- SAM 3 trên vết LineVue (~2,5 px) cho mask phủ **dải sợi** 17–21 px (EXP-030 b1) — module làm đúng việc, nhưng mask không mảnh như vết.

### Giới hạn gold E3
Nghiệm thu này **không đọc gold E3** (test dùng mask / ảnh tổng hợp; T7 / T8 lấy từ EXP-030 trên pilot + Q4). `CUNG_VIDEO_KHAC_KHUNG`: pilot và Q4 cùng các lượt quay (khác cụm khung) — số T8 không độc lập theo video.

![EXP-030 b2](figs/b2_R05_nhanh.png)
*Bối cảnh dùng: R @ IoU 0,5 theo nhánh trên pilot / Q4 (EXP-030 b2) — lý do Stage 1 không dùng module trong luồng mặc định.*

## 6. Rủi ro + việc còn lại (FID-008 §6)
| Việc | Ai |
|---|---|
| FID-000 N12 — IoU đa giác vào `score.py` (số phụ tuỳ chọn, QĐ 142) → **ALN-188** Backlog ưu tiên 6 | Claude, khi cần |
| Nếu sau này dùng OBB / mask trong Stage 1: chọn lại ngưỡng trên pilot mới + tập xác nhận chưa mở (không dùng Q4 đã đọc) | theo QĐ mới |
| Luật loang: σₙ bị vân sợi làm phồng — sửa = FID-008 v1.1 + thăm dò riêng (QĐ 145) | để sau |

## Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v1.0 DONE | 2026-11-05 | Nghiệm thu FID-008 (QĐ 150): T1–T7 · T9 · T10 ĐẠT · T8 đã đo · phá thử đạt · 55 test; Word `ALN-RPT-023_NGHIEM_THU_FID008_v1.0.docx` |
