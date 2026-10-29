# Góp ý AIMS_MANUAL AutoLine v1.2 — cho phiên AutoLine đọc
Từ: phiên Claude ở `D:\LineVue_Label` (chỉ đọc AutoLine) · Cho: phiên Claude ở `D:\AutoLine` · Andy yêu cầu: #2242 "docs/iso/AIMS_MANUAL.md đọc lại double check"
Tài liệu được kiểm: `D:\AutoLine\docs\iso\AIMS_MANUAL.md` v1.2 DRAFT (355 dòng, đọc toàn bộ 2026-10-29) · Đi cùng: [GOP_Y_SRS_AUTOLINE_20261029.md](GOP_Y_SRS_AUTOLINE_20261029.md) · [GOP_Y_KIEN_TRUC_AUTOLINE_20261029.md](GOP_Y_KIEN_TRUC_AUTOLINE_20261029.md) · [DANH_SACH_CHUYEN_SANG_AUTOLINE_20261029.md](DANH_SACH_CHUYEN_SANG_AUTOLINE_20261029.md)

## 0. Đánh giá chung
Sổ tay **tốt, đủ và đã cập nhật** theo quyết định 29/10: khung lean_template + bổ sung LVL đúng RPT-041 §7.1 (Q4b số tin · hai máy · E10 · kho luôn mới · manifest `usage` · LVL + Auto_Label chỉ đọc · hook chặn cả lệnh shell · chép theo đợt + sổ kế thừa · checkpoint · trường Dự án). §13.2 D3 đã đổi "tạm dừng" → **gộp train có điều kiện** (SRS-DATA-013), D4 đã sửa đúng nghĩa QĐ 36 (ảnh ngoài git). §10 ghi đúng đường dẫn thật của template. **6 điểm cần sửa nhỏ** dưới đây — không có lỗi chặn.

## 1. Góp ý — 6 điểm
| # | Chỗ (dòng V0) | Vấn đề | Sửa thành |
|---|---|---|---|
| 1 | **§6 dòng 129** "Dữ liệu khách không gộp giữa dự án." · **§13.2 câu mở đầu (dòng 325)** "Dữ liệu khách không gộp giữa dự án" | **mâu thuẫn với §13.2 D3** (gộp train được — QĐ 4 / SRS-DATA-013) — 2 câu cũ còn sót | "Dữ liệu khách không gộp giữa dự án **— trừ model nền theo §13.2 D3 (SRS-DATA-013)**; kết quả / nhãn / gold của từng dự án vẫn tách riêng" |
| 2 | **§13.1 luật chung E10 (c)** "báo theo lớp (QĐ 167 — theo lớp Hydro, không theo mức)" | thiếu quyết định 29/10 về `other` | thêm: "**chỉ số chính chỉ tính 7 lớp Hydro; `other` báo riêng, không vào chỉ số chính / cổng giữ model** (QĐ 164 chốt — Andy #2225)" |
| 3 | **§13.2 D2** giá trị `usage` (`define_class` · `gold` · `train_candidate` · `eval_only` · `reference`) | tệp góp ý kiến trúc (điểm 2) viết `usage.train = true` — **hai cách gọi** | lấy **D2 làm chuẩn**: lệnh train chỉ nhận bộ có `usage` chứa `train_candidate` và **không** `gold`; kiến trúc §3 luật 2 viết theo đúng giá trị này (Claude LVL đính chính góp ý kiến trúc theo D2) |
| 4 | **§6 bảng đăng ký** | chưa có các đường dẫn sẽ sinh ở A2 / khi chép từ LVL: `configs/data_sources.yaml` (RPT-040 §4b.3, SRS-DATA-008) · nơi đặt bản chép tài liệu LVL (references / consultations mang mã gốc LVL — danh sách chuyển giao §2–§3) · bằng chứng dataset (`datasets/bang_chung/` hoặc tương đương) | đăng ký **trước khi tạo** (check_docs sẽ báo mồ côi): thêm 3 dòng; tài liệu chép từ LVL ghi rõ "bản chép, nguồn `LVL-…@<commit>`, không sửa" |
| 5 | **§8.4 cuối** "Dự án mới: phiên đầu tiên kiểm hook chạy thật" | không thấy ghi kết quả kiểm (chưa đọc PROJECT_STATUS AutoLine — V3) | ghi bằng chứng vào PROJECT_STATUS (lệnh thử + bị chặn): ghi `D:\LineVue_Label\…` bị chặn · ghi `D:\Auto_Label\…` bị chặn · `git commit --dry-run` với tệp mồ côi bị chặn. Ghi thêm **lỗ đã biết** (§8.4 tự nêu): script python chạy từ tệp khác vẫn lọt → đọc LVL bằng script chỉ đọc, kiểm lại sha256 manifest đóng băng sau mỗi đợt chép (D1) |
| 6 | **§1 / §13** — chưa có chỗ cho **quyết định pipeline "C có điều kiện"** (Andy #2238) | không phải lỗi sổ tay (đây là nội dung SRS / FID), nhưng **luật thí nghiệm phân xử** cần khớp E2 / E10 | không sửa AIMS; ghi vào SRS (tệp góp ý SRS §2b) + FID / EXP phân xử: **luật thắng ghi trước** (E2), chỉ số chính theo E10 cho từng nhánh (vẽ tay / A RF-DETR = box có điểm → mAP; C model nền = box có điểm → mAP; zero-shot = P / R / F1 @ IoU 0,5) + **giờ người** làm chỉ số quyết định (−20 %) |

## 2. Điểm đã đúng (giữ)
- §8.1 thẻ nhắc + dòng nhắc: đúng QĐ mới (L3 "gộp train CHỈ KHI ĐỦ ĐIỀU KIỆN SRS-DATA-013", LVL + Auto_Label chỉ đọc).
- §8.4 hook: chặn ghi tệp ngoài dự án + chặn lệnh shell ghi vào dự án chỉ đọc + chặn commit khi test đỏ; ghi rõ heuristic và lỗ.
- §11b Q1–Q6 + Q4b "Tin #NNN" đếm riêng AutoLine.
- §11c hai máy: hoãn tới A7 (chưa có remote) — đúng.
- §13.1 E1–E6 + bảng E10 đầy đủ; (d) báo cáo gửi James chỉ P / R / F1 + 1 câu kết.
- §13.2 D1 "nhập trước, xoá sau" (CA-074), D4 ảnh LineVue ngoài git, D5 kho luôn mới (ghi rõ "chưa có" script).
- §13.4 K1–K4 (chép theo đợt, không chép cấu hình / gold / script ghi cứng, kết quả kế thừa cần đo lại, checkpoint cuối + được chọn, ngưỡng 50 GB).

## 3. Đính chính của phiên LVL (do đọc AIMS này)
- Góp ý SRS điểm 6 (IoU 0,5 "không có nguồn") **SAI** — IoU 0,5 là chỉ số chính E10 đã duyệt → đã rút lại trong tệp góp ý SRS.
- Góp ý kiến trúc điểm 2 dùng `usage.train = true` → theo **AIMS §13.2 D2** dùng giá trị `train_candidate` (điểm 3 ở trên).
