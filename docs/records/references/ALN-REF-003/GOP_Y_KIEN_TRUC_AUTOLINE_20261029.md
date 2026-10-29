# Góp ý SOFTWARE_ARCHITECTURE AutoLine v0.1 — cho phiên AutoLine đọc
Từ: phiên Claude ở `D:\LineVue_Label` (chỉ đọc AutoLine) · Cho: phiên Claude ở `D:\AutoLine` · Andy yêu cầu: #2231 "tiếp `D:\AutoLine\docs\iso\SOFTWARE_ARCHITECTURE.md`"
Tài liệu được kiểm: `D:\AutoLine\docs\iso\SOFTWARE_ARCHITECTURE.md` v0.1 DRAFT (đọc 2026-10-29) · Đi cùng: [GOP_Y_SRS_AUTOLINE_20261029.md](GOP_Y_SRS_AUTOLINE_20261029.md) (sửa SRS trước, kiến trúc theo sau)

## 0. Việc phiên AutoLine cần làm
1. Sửa SRS theo tệp góp ý SRS trước (kiến trúc dựa trên SRS).
2. Sửa kiến trúc theo 8 điểm §1 → v0.2 → báo Andy duyệt (điểm 1 cần Andy quyết thiết kế).
3. check_docs + test.

## 1. Góp ý — 8 điểm
| # | Chỗ | Vấn đề | Sửa thành |
|---|---|---|---|
| 1 | §1 Tổng quan — **thiếu "model nền"** | Andy #2227–#2228: gộp Hydro + LineVue + dataset ngoài để train **model nền** dùng cả cho **khách mới ít dữ liệu**. Kiến trúc v0.1 chỉ có **một mức model / một dự án** (Stage 2 theo slide) | Thêm **2 mức model**: **(a) model nền** — train trên kho gộp (nguồn có `usage.train = true`), không thuộc riêng khách nào, có phiên bản + sổ nguồn dữ liệu · **(b) model dự án** — Stage 2 của từng `project_id`, khởi từ model nền, chỉ giữ khi tốt hơn trên **gold của dự án đó** (SL2). Ghi rõ đây là thiết kế mới theo D-13 → **cần Andy duyệt + FID riêng** trước khi code |
| 2 | §3 luật 2 "Không gộp dữ liệu train giữa nguồn khi SRS-DATA-009 còn hiệu lực; cấu hình train nhiều nguồn → lỗi" | sai sau quyết định gộp (#2227–#2228) | đổi thành: **lệnh train chỉ nhận nguồn có `usage` chứa `train_candidate` (giá trị theo AIMS §13.2 D2) và không chứa `gold`; thiếu / sai → lỗi** (đây là cổng thay cho cấm gộp); gold không bao giờ là nguồn train *(đính chính #2242: bản trước viết `usage.train = true`)* |
| 3 | §3 luật 5 "`allowed_for_client: false` tới khi OPN-02 đóng" | OPN-02 đã trả lời (#2226: văn bản giấy phép do Kinectrics lưu) | model có dữ liệu Hydro **được giao Kinectrics** (QĐ 161); mỗi model ghi **sổ nguồn + licence** (attribution Hydro-Québec, SRS-NFR-001); nguồn licence chưa kiểm (DS-007) → `usage.train = false` |
| 4 | §2 T0 "cấu hình `projects/<project_id>/<project_id>.project.yaml`" | **khác quy ước code sẽ chép**: LVL `pipeline.open_project` đọc `configs/projects/<project_id>.project.yaml`; `ProjectStore` dùng kho `projects/<project_id>/{data, gold, preds, scores, models, cache, logs, reports, state, split}` (V0 `src/lvl/pipeline.py:984-991`, `store.py:13`, `:96-103`) | chọn một: **(khuyến nghị) giữ quy ước LVL** — cấu hình trong `configs/projects/`, kho trong `projects/<id>/` → ít sửa code, test cũ chạy được · hoặc đổi code + test (ghi trong sổ kế thừa). Ghi rõ trong §2 + §4b |
| 5 | §2 xếp module sai tầng | V0 docstring: **`prep`** = chuẩn bị ảnh cho **nguồn nháp** (cắt dải cáp, ô, zoom — FID-008 §3.10b) → thuộc **T2**, không phải T0 · **`fuse`** = **gộp nguồn nháp cho CVAT** (FID-017 F4) → thuộc **T2 / Stage 1**, không phải "chấm" | T0: `manifest` `data` `provenance` `project` `store` · T2: `prep` `fuse` `geometry` `masks` `score` `score_mask` `decide` (+ VLM / SAM 3 ở A5) |
| 6 | §2 thiếu thành phần đã có ở SRS / LVL | không có chỗ cho: **gọi tên lớp bằng ảnh mẫu** (`anchors`, `class_card` — SL1 "anchors") · **CVAT** (`cvat_client`, Stage 1 / 2 người sửa) · **chọn lô / vai trò dữ liệu / giữ-bỏ model** (`batch_select`, `data_roles`, `promotion`) · **chuẩn hoá dataset S1–S5 + thu gọn khung video** (SRS-DATA-005 / 006 / 007) | thêm vào bảng tầng: T0 thêm "chuẩn hoá S1–S5 + thu gọn khung (EXP)" · T2 thêm `anchors` `class_card` `cvat_client` · T3 thêm `batch_select` `data_roles` `promotion` `stage2*` `rfdetr_tiles` |
| 7 | §3 luật 1 "mọi lệnh train gọi `split_audit` trước" | thiếu lớp bảo vệ mạnh hơn đã có ở LVL: **thư mục gold chỉ mở qua `gold.read_for_scoring` (khoá `GOLD_KEY`)** — `store.path("gold")` không có khoá → `IsolationError` (V0 `store.py:109-114`, `gold.py:12, 221`) | luật 1 = **hai lớp**: (a) store khoá thư mục gold (chặn ở mức đường dẫn) · (b) `split_audit` kiểm giao nhau train / gold trước train. Kèm test |
| 8 | §3 luật 4 "không đường dẫn cứng tới dự án khác" | đúng; thêm **cách kiểm**: test grep `LineVue_Label` / `Auto_Label` / `projects/linevue` / `lvl` trong `src/` + `configs/` = 0 (danh sách kiểm 5 mục, RPT-040 §5) | thêm câu "kiểm bằng test" |

## 2. Điểm đã đúng (giữ)
- Tầng theo slide (cold start → Stage 1 → Stage 2 → pipeline), có cột SRS truy vết.
- Nhãn Hydro chỉ đọc + sổ bất đồng (luật 3).
- §4b code ở đâu + sổ kế thừa; hình phải chèn bằng cú pháp ảnh (check_docs).
- Ngoài phạm vi: deploy, nhiều người dùng.

## 3. Cần Andy quyết (từ điểm 1 và 4)
| # | Câu hỏi | Đề xuất |
|---|---|---|
| K-1 | **Model nền + model dự án** (2 mức) như điểm 1 — đúng ý Andy "train có model chạy … khách mới ít data"? | **ĐÃ DUYỆT gián tiếp (#2237–#2238):** Andy duyệt pipeline "C có điều kiện" (DANH_GIA_PHAN_2) = model nền làm nguồn nháp Stage 0 qua cổng LineVue → viết FID "model nền" trước A6; xem tệp góp ý SRS §2b |
| K-2 | Quy ước đường dẫn cấu hình / kho: giữ như LVL (`configs/projects/` + `projects/<id>/`) hay đổi? | giữ như LVL |
