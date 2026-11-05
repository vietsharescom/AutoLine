# ALN-RPT-020 — Nghiệm thu ALN-FID-009 phần A: lô thử Stage 1 L01 trên CVAT (10 ảnh mới · 69 box nháp)
ID: ALN-RPT-020 | Version: v1.1 | Status: DONE | Date: 2026-11-04
Truy vết: SRS-S1-004, SRS-S1-005 · [ALN-FID-009](../../../features/ALN-FID-009_20261104_STAGE1_CVAT_NHAP_TU_DONG.md) v0.2 APPROVED phần A (QĐ 131) §4 T1–T7 · CA-024 · CA-031 · backlog ALN-133
Owner: Andy Phan | Author: Claude AutoLine | Project: AutoLine (`project_id: autoline`)
Stage: 1
Yêu cầu: Andy phiên 21 — QĐ 131 (duyệt phần A + bắt chọn lý do xoá) · "a" (lô thử 10 ảnh mới, nháp U2 có GPT) · "cvat tiếng anh" · "pull task 54"

## 0. Tóm tắt
| Câu hỏi | Trả lời (V0 — chạy thật 2026-11-04) |
|---|---|
| Kiểm gì | **Công cụ** Stage 1 đo công người đúng không (đếm thao tác · thời gian · không mất dữ liệu) — **không** phải đo độ chính xác máy, **không** phải số năng suất |
| Lô | L01: 10 ảnh LineVue chưa dùng, 10 lượt quay, khoá `89222bc9…`; nháp **69 box** (GPT 47 · Hydro 1 22), lớp để trống; GPT **0,0854 USD** (CA-031) |
| CVAT | project 15 · task 54 (nhãn / thuộc tính **tiếng Anh**: `draft` · `uncertain` · `source` · `tier` · `reject_reason`) |
| Tiêu chí §4 | **6 / 7 ĐẠT**, T1 **đạt một phần** (lô không có box xoay / mask — góc xoay chỉ kiểm bằng test đơn vị) |
| Andy làm | gán lớp **58** · kéo sửa hình **16** · loại bỏ **10** (dirt 8 · background 1 · texture 1, **0** xoá thẳng) · vẽ thêm **3** · 1 box còn `draft` |
| Thời gian | active **19,7 phút** (1,97 phút / ảnh; ảnh đầu 6,1 phút gồm làm quen giao diện) · CVAT `working_time` 20,9 phút → lệch **−5,7 %** (T5 ≤ 10 %) · đồng hồ 23,2 phút |

![Kết quả L01](figs/l01_ket_qua.png)
*(a) phút theo ảnh: xanh = active, xám = khoảng lặng > 120 s. (b) thao tác trên 69 box máy. (c) lý do loại bỏ.*

![Nháp L01](figs/nhap_L01.jpg)
*Nháp máy trước khi Andy kiểm: xanh dương = GPT, cam = Hydro 1.*

## 1. Tiêu chí FID-009 §4
| # | Tiêu chí | Kết quả | Bằng chứng |
|---|---|---|---|
| T1 | Khứ hồi 100 % (toạ độ ≤ 0,5 px · rotation · lớp · box_id) | **Đạt một phần** — 69 → 69 khớp, 2 lần (task 53 tiếng Việt, task 54 tiếng Anh). Lô **không có box xoay, không có mask** | `runs/STAGE1/lo_L01/khu_hoi.json` · góc xoay: `tests/test_stage1.py` (phá thử bỏ rotation → đỏ) |
| T2 | Đếm đúng 100 % trên lô dựng sẵn | **Đạt** | `test_t2_*` (4 test) |
| T3 | Gold / cụm gold / niêm phong không vào lô | **Đạt** — chọn lô loại 962 / 2.202 ảnh; `kiem_lo` chặn lại lần nữa | `danh_sach.json` · `test_t3_*` |
| T4 | Cờ `not_defect` của máy không vào mẫu âm | **Đạt** — 10 / 10 mẫu âm đều do Andy loại bỏ | `mau_am.json` · `test_t4_*` |
| T5 | Thời gian tách active / idle, khớp `working_time` ± 10 % | **Đạt** — −5,7 % | `thoi_gian.json` · `su_kien.csv` |
| T6 | Một cấu hình khoá / lô, sha trên mọi box | **Đạt** | `nhap.json` (`cau_hinh_sha`) · `test_t6_*` |
| T7 | Báo cáo lô đủ N7 / N8 | **Đạt** — N7 đủ; N8 **INCONCLUSIVE** đúng QĐ 131 (lô đầu không có ảnh gold ẩn) | `bao_cao.json` |

## 2. Lỗi tìm ra khi chạy thật
1. **Sự kiện CVAT phần lớn không mang số ảnh** — chỉ `change:frame` có `{from, to}`. Lần kéo đầu ra **0,00 phút / ảnh** (sai). Sửa: theo dõi ảnh đang mở (bắt đầu ảnh 0, đổi khi `change:frame`), gán mọi sự kiện người dùng cho ảnh đó → T5 đạt. Lỗi bắt được vì kết quả vô lý, test đơn vị thêm sau (§4, Andy "đạt đi tiếp").
2. **Thiếu lý do `duplicate`**: 6 lý do chỉ dành cho box "không phải lỗi"; box thừa trên vết đã có box không có lý do đúng. Lô L01 không gặp (Andy không loại box nào vì trùng) — **chờ Andy quyết** thêm lý do thứ 7.
3. Nhãn tiếng Việt khó hiểu với người kiểm → đổi toàn bộ CVAT sang tiếng Anh (Andy), tạo lại task 54 (cùng 69 box, 0 USD).
4. `box_id` lặp tiền tố lô (`L01-L01-03-007`) — chỉ thẩm mỹ, không ảnh hưởng đếm.
5. **CA-031:** chi phí GPT báo trước ~0,03 USD, thực tế 0,0854 USD.

## 3. Đọc kết quả — giới hạn
- **"Chấp nhận nguyên" 0 %** là do thiết kế phần A (lớp để trống → mọi box đều phải gán lớp), không phải nháp tệ.
- Andy giữ **58 / 69 box máy** là vết (84 %), loại 10. **Không** suy ra precision: không có gold cho 10 ảnh này, và lô không có ảnh gold ẩn → không đo được lỗi lọt / tin máy quá mức (N8). Người kiểm là Andy (đã xem nhiều ảnh LineVue) — không đại diện người kiểm Kinectrics.
- 10 ảnh, 1 người, 1 lần → **không** dùng làm số phút / ảnh của dự án; số đo thật = EXP-031 (Kinectrics).
- Lớp gán: crushed 33 · long scratch 26 · deposit 1 (`nhan_da_kiem.json`) — nhãn của Andy trên ảnh mới, **chưa đăng ký** làm bộ nhãn train / thước.

## 4. Việc còn lại
| Việc | Ai |
|---|---|
| Thêm lý do `duplicate`? | Andy quyết |
| ~~Test đơn vị cho đọc CSV sự kiện~~ — **XONG**: `stage1.su_kien_tu_csv` + `test_su_kien_csv_theo_doi_anh_dang_mo`; chạy lại trên `su_kien.csv` L01 ra đúng 1.182 s / 1.254 s | Claude |
| Lô có box xoay + mask để đóng hẳn T1 | phần B (sau EXP-030) |
| Đăng ký `nhan_da_kiem.json` L01 (thước hay train?) | Andy quyết |
| Xoá project 14 / task 53 (nhãn tiếng Việt, không dùng) | Andy cho phép |
| Phần B: lớp / mask theo lớp · gold ẩn | sau EXP-029 / 030 + gold đợt 2 |

## Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v1.1 DONE | 2026-11-04 | Andy "đạt đi tiếp" (chấp nhận nghiệm thu) · test đọc CSV sự kiện XONG |
| v1.0 DONE | 2026-11-04 | Nghiệm thu phần A trên lô thử L01 (Andy sửa task 54, Claude `stage1_lo.py keo`) |
