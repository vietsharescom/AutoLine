# ALN-FID-002 — Thước LineVue: nghiệm thu một lần (~10 ảnh chấm điểm mù) + cổng trên lô sửa đầu — khách mới không vẽ lại
ID: ALN-FID-002 | Version: v0.4 | Status: DRAFT | Date: 2026-11-01
Truy vết: SRS-CS-002, SRS-CS-003, SRS-CS-009, SRS-CS-010, SRS-CS-011, SRS-S1-003, SRS-S1-004, SRS-DATA-004, SRS-DATA-005, SRS-DATA-012 | Bước pipeline: 5 · J02
Owner: Andy Phan | Author: Claude AutoLine | Làm ở: `src/autoline/split/linevue.py` (mới) · `configs/gold_registry.yaml` (thêm mục LineVue) · `tests/test_split_linevue.py` · đầu ra `projects/autoline/split/linevue/`
Dự án: AutoLine (project_id: autoline)

<!-- v0.2 viết lại theo QĐ 57 (Andy 2026-11-01 "tôi đồng ý", ALN-CONS-026 §4.24; source/20261101_andy_aln_qd57_khach_moi_khong_ve_lai.md): không có chuyên gia; Andy không vẽ từ đầu,
     chỉ kiểm / sửa đề xuất của model Hydro (+ GPT); khách mới không vẽ gold. Giữ từ QĐ 56: chọn khung theo cụm thời gian, `_09` / `_14` cách ly, lớp trọng yếu ≥ ~30 vết, luật thắng.
     Bản v0.1 (vẽ mù gold đầy đủ) bị thay — lịch sử §7. Hợp đồng FID-007 D1 (bất định) là ràng buộc. -->

## 1. Mục tiêu
Có **đánh giá vận hành LineVue trung thực** (không phải gold / recall ground truth — CONS-028 F21) **mà không bắt ai vẽ lại theo chuẩn Hydro**: (a) **nghiệm thu một lần** cho AutoLine — ~10 ảnh Andy **chấm điểm mù** chỗ có lỗi trước khi xem đề xuất, rồi kiểm / sửa đề xuất model → biết model bỏ sót bao nhiêu · (b) **cổng "Good enough?" cho mọi khách** = số đo trên **lô sửa đầu** (người kiểm đề xuất thì số đo tự sinh ra). Gold vẽ riêng cho khách = tuỳ chọn.

## 2. Phạm vi — làm / không làm
**Làm:** chọn khung 2 video cách ly (`new_inspection_09`, `new_inspection_14`) theo cụm thời gian · quy trình chấm điểm mù ~10 ảnh · quy trình kiểm đề xuất (≥ 2 nguồn, ẩn nguồn) · trường dữ liệu `human_added`, `proposal_source`, 3 trạng thái ảnh · chỉ số lô sửa đầu · khoá + chặn rò · cờ lạc quan.
**Không làm:** vẽ gold từ đầu (bỏ — QĐ 57) · thu gọn khung cho train (FID-015, không chặn) · train model nền (FID-011) · luật chấm vùng bất định lên FP / FN (FID-000) · thiết kế thí nghiệm giờ người (EXP-006) · dùng nhãn v1.5 (QĐ 10, 12).

## 3. Cách làm
### 3.1 Chọn khung (giữ từ QĐ 56)
Gom **mọi** khung (cả `anomaly` lẫn `good` — 82–88 % ảnh "good" có vết thật) của mỗi video theo số khung, cách ≤ 30 khung = cùng cụm; mỗi cụm lấy **khung giữa** (mờ / che → khung kề gần nhất đạt); cụm > 90 khung lấy 2 khung cách ≥ 30. Script tính lại số cụm (EXP-000 mới gom cụm ảnh `anomaly`: `_09` 11 · `_14` 8). Luật cố định, chạy lại ra cùng danh sách.
### 3.2 Nghiệm thu một lần — `_09` (bước N-1 → N-3)
- **N-1 Chấm điểm mù (~10 ảnh, bốc có seed từ khung đã chọn):** trước khi thấy bất kỳ đề xuất nào, Andy **chỉ đặt một điểm** vào mỗi chỗ thấy lỗi trên cáp. Không vẽ box theo chuẩn, không chọn lớp, không mức → không đụng chuẩn Hydro. Lưu `diem_mu.json`.
- **N-2 Kiểm đề xuất:** đề xuất từ **≥ 2 nguồn** — model nền Hydro (FID-011, khi có) + GPT cắt dải ×2 — gộp, **ẩn tên nguồn**. Andy: giữ / xoá / sửa hình box; lớp chọn trong lớp model đề xuất hoặc `uncertain` (đổi lớp chỉ khi thuộc tính khớp luật G5 — FID-014); **quét cáp từng đoạn** thêm vết sót → box thêm gắn `human_added = true`.
- **N-3 Đo:** (i) **độ bỏ sót mà thước không thấy** = số điểm mù (N-1) không trùng box nào sau N-2 · (ii) tỉ lệ `human_added` · (iii) **độ phủ** của từng nguồn so điểm đánh dấu trước đề xuất (không gọi là recall — CONS-028 F21) · (iv) cờ **"lạc quan — thước dựng từ đề xuất của chính nguồn này"** gắn vào số của mọi nguồn đã góp đề xuất (số (i) cho biết lạc quan bao nhiêu).
### 3.3 Holdout bàn giao — `_14`
Không mở tới khi pipeline khoá. Khi bàn giao: chạy **một lần** cùng N-1 → N-3 trên ~10 ảnh `_14` (SRS-CS-009 mới). Sổ lượt đọc từ chối lần hai.
### 3.4 Cổng "Good enough?" cho mọi khách — lô sửa đầu (SRS-S1-003 / S1-004 mới)
Trên **lô đầu** (ảnh train của khách, không phải ảnh nghiệm thu), người kiểm đề xuất như N-2; code tự ghi: % box giữ nguyên · % xoá · % sửa hình · % đổi lớp · số box `human_added` / ảnh · phút / ảnh. So **mốc vẽ tay** (~10 ảnh, SRS-S1-007 mới; nhãn vẽ tay không vào train). Luật (QĐ 56): giờ ≤ −20 % **và** box `human_added` không vượt mức chốt trước (thay "recall giảm ≤ 0,05" khi không có thước độc lập) → YES: sửa nháp · NO: người tự gán. Chi tiết thiết kế đo: EXP-006.
### 3.5 Dữ liệu ghi
`proposal_source` (rfdetr_hydro / gpt / human) · `human_added` · `vet_id` (`<video>#cumN#vK`, cùng vết ở 2 khung cùng cụm → cùng mã) · trạng thái ảnh `confirmed_clean / labeled / unknown` (thư mục `good` không là nhãn âm; ảnh `confirmed_clean` dùng đo báo nhầm trên cáp sạch — CT-019) · bất định theo FID-007 D1 (cấp vùng, có lý do; `khong_chac_lop` ghi 2 lớp ứng viên) · cờ vùng `ngoai_pham_vi` (không lớp, không train) · nhật ký đổi lớp (lớp model, lớp cuối, lý do, version model).
### 3.6 Khoá + chặn rò
Tệp khoá `projects/autoline/split/linevue/nghiem_thu_v1.json` (ảnh + sha256, cụm, phần, điểm mù, sha nhãn, version FID / model / prompt). `configs/gold_registry.yaml`: **toàn bộ khung 2 video** cấm vào train / ảnh mẫu / prompt (đã cách ly theo video — QĐ 30). Sửa sau khoá → v2, không sửa đè.

## 4. Tiêu chí đạt (chốt trước)
1. Danh sách khung 2 video: 100 % cụm có khung hoặc lý do loại; chạy lại ra cùng kết quả.
2. N-1 xong **trước** N-2 trên cùng ảnh (thời điểm ghi trong tệp).
3. Mọi box có lớp ∈ 7 lớp manifest + mức hợp lệ, hoặc là bất định có lý do; 0 nhãn v1.5; `proposal_source` + `human_added` đủ 100 %.
4. Có 4 số N-3 (i)–(iv); số mọi nguồn đã góp đề xuất mang cờ lạc quan.
5. Khoá sha256 xong; test chặn rò xanh; `_14` chưa đọc lần nào.
→ Đạt 1–5 = FID-002 DONE (phần nghiệm thu). Phần 3.4 DONE khi EXP-006 dùng được bộ chỉ số.

## 5. Test / phép đo (đỏ trước)
`test_split_linevue.py`: gom cụm cả `anomaly` + `good` · chọn khung giữa, cụm > 90 khung ra 2 khung · lặp ra cùng kết quả · 0 khung 2 video lọt train (`leak_guard`) · chấm `_14` lần 2 bị từ chối · N-2 không mở được khi chưa có `diem_mu.json` của ảnh đó · tính (i) đúng trên fixture (điểm mù trùng / không trùng box) · ẩn nguồn: bản xem không có trường `proposal_source`. Canary FID-007 D1: box chắc + bất định + `ngoai_pham_vi` → đọc / train / chấm giữ đúng loại.

## 6. Rủi ro + câu hỏi cho Andy (khuyến nghị in đậm)
**Rủi ro:** (R1) ~10 ảnh nghiệm thu → số rất thô, KTC rộng; chỉ để biết mức lạc quan, không để xếp hạng model · (R2) Andy từng xem ảnh 2 video ở LVL → nhớ nhãn cũ; giảm bằng chấm điểm (không lớp) + không mở v1.5 · (R3) lớp trên LineVue = "model Hydro đề xuất + Andy kiểm", **không phải chuẩn chuyên gia đã xác nhận** → báo khách là *"operational reference labels"* · (R4) N-2 cần model nền Hydro → nghiệm thu đầy đủ chờ FID-003 code + FID-011 train; có thể làm trước N-1 + đề xuất GPT.
**Câu hỏi:**
1. Cỡ nghiệm thu: **khuyến nghị 10 ảnh `_09`** (thêm 10 nếu (i) > 20 % số điểm mù — chốt trước).
2. Mức `human_added` tối đa cho cổng lô sửa đầu: **khuyến nghị chốt sau khi có N-3 (dùng (ii) làm mốc)**, trước khi chạy khách thật.
3. Có kiểm hình box (so phân bố box chuyên gia Hydro theo lớp, chỉ cờ) cho box `human_added` không? **Khuyến nghị: có.**
**Yêu cầu thêm (QĐ 87 — CONS-036 §4.3 câu 3, chờ viết vào §3 khi duyệt bản sau):** dựng **bộ vùng `not_defect` đã xác nhận** ở bước này — 50–80 vùng hard negative + thường (phản xạ, bóng, chấm đen, kẹp / phụ kiện, nền) từ **nhiều video không gold**, xác nhận ở **cấp vùng** (không suy cả ảnh âm), lưu người xác nhận; đo GPT / model: FP trên vùng `not_defect` · cảnh báo sai / ảnh · tỉ lệ lỗi thật bị gọi `not_defect` · coverage · selective accuracy. 8 vùng pilot T11 không dùng để kết luận (0 lỗi trên 8 → cận trên 95 % vẫn ~31 %). [Nguồn](../records/source/20261102_andy_aln_qd87_duyet_cons036.md)
Bài học áp dụng: ALN-REF-008 (LVL: gold dựng từ ứng viên máy → có lợi cho nguồn đó — CONS-025 F5; rò video VALID CA-075) · CA-016 (không áp luật nghiệm thu như quy trình cho mọi khách).

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.4 | 2026-11-02 | QĐ 87 (CONS-036 câu 3): §6 ghi yêu cầu bộ vùng `not_defect` đã xác nhận làm ở bước gold LineVue. Vẫn DRAFT |
| v0.3 | 2026-11-01 | Theo CONS-028 v0.5 (GPT kiểm lần 2): độ phủ thay recall; đánh giá vận hành, không gold. Chi tiết còn lại (tự nhất quán ~5 ảnh, GPT chạy trên `_09`, luật dừng +10 ảnh) theo CONS-028 F21 — đồng bộ khi duyệt |
| v0.2 | 2026-11-01 | **Viết lại theo QĐ 57**: bỏ vẽ gold từ đầu (G2 đếm, G3 hiệu chỉnh, G4 vẽ mù, G5 vẽ lại của v0.1) → nghiệm thu một lần N-1 chấm điểm mù ~10 ảnh + N-2 kiểm đề xuất ≥ 2 nguồn ẩn nguồn + N-3 đo độ bỏ sót / `human_added` / cờ lạc quan · `_14` holdout chạy một lần cùng cách · cổng mọi khách = lô sửa đầu (§3.4) · giữ chọn khung theo cụm, dữ liệu ghi, chặn rò từ v0.1 |
| v0.1 | 2026-11-01 | Bản đầu theo QĐ 56 (vẽ mù gold G1–G6, P-a, lớp trọng yếu) + §3.5b mã vết xuyên khung, 3 trạng thái nhãn, tập sạch CT-019 — **bị thay bởi v0.2** |
