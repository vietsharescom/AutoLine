# ALN-RPT-030 — Bảng quan sát so sánh bằng mắt: nhóm lỗi · tên con GPT · nguồn Hydro / LineVue · tất cả ảnh GPT detect
ID: ALN-RPT-030 | Version: v1.0 | Status: DONE | Date: 2026-11-06
Truy vết: SRS-CS-001 (khai báo lớp) · SRS-CS-004 (VLM tìm vùng) · [ALN-RPT-026](../ALN-RPT-026_20261106_KHAO_SAT_GPT_LINEVUE/README.md) · [ALN-RPT-027](../ALN-RPT-027_20261106_PARETO_TEN_GPT_LINEVUE/README.md) · [ALN-EXP-039](../../../../experiments/ALN-EXP-039_20261106_GPT_GOI_TEN_HYDRO/README.md) · [ALN-EXP-040](../../../../experiments/ALN-EXP-040_20261106_BAN_DO_DINH_NGHIA_LOI/README.md) (đầu vào) · bước pipeline 2 · J01
Owner: Andy Phan | Author: Claude AutoLine | Project: AutoLine (`project_id: autoline`)

Yêu cầu Andy (phiên 25, nguyên văn): *"tổng hợp lại cho andy bảng quan sát so sánh bằng mắt. cột tên list defect (ví dụ scratch), cột nhóm sub (ví dụ long scratch, gouging …), cột nguồn hydro - linevue, và cột all hình ảnh mà gpt detect được. có mã gốc hình ảnh và gpt đặt tên …"* · trước đó: *"những hình ảnh hôm nay đã thống kê … chỉ cần tổng hợp lại … lấy hình rõ nét nhất"*.

## 1. Tệp
| Tệp | Nội dung |
|---|---|
| **[bang_quan_sat.html](bang_quan_sat.html)** (mở bằng trình duyệt) | bảng: **Nhóm lỗi** · **Tên con** (tên GPT chuẩn hoá) · **Nguồn** (LineVue / Hydro) · **Số box** · **tất cả ảnh** — mỗi ảnh ghi ID · **mã ảnh gốc** · *tên GPT nguyên văn* · rộng × dài px · hình · (Hydro) lớp chuyên gia tại box; trong ô xếp **nét → mờ** (phương sai Laplacian trong box) |
| [bang_quan_sat.xlsx](bang_quan_sat.xlsx) | cùng dữ liệu dạng bảng lọc được (702 dòng) + cột Andy ghi chú / đúng loại |
| `crop/<ID>.jpg` | 702 ảnh cắt (khung cam = LineVue · khung xanh = Hydro) |
| **[danh_dau.html](danh_dau.html)** · [danh_dau.py](danh_dau.py) | trang **đánh dấu nhanh** (ALN-200, phiên 26): chọn lớp ở hàng nút / phím 1–9, 0 → bấm ảnh để gán; lọc theo bộ / nhóm / trạng thái; tự lưu trong trình duyệt; "Tải kết quả" → `danh_dau_andy.csv`. Không sửa cột tên GPT |
| [bang.py](bang.py) · [ket_qua.json](ket_qua.json) | script (0 USD, chỉ đọc box đã lưu) · số đếm |

## 2. Nguồn (không gom nguồn mới)
- LineVue: 438 box GPT có tên — RPT-026 (ID `A*-nnn`, trùng [figs/ten](../ALN-RPT-026_20261106_KHAO_SAT_GPT_LINEVUE/figs/ten/)).
- Hydro: 264 box GPT có tên — EXP-039 (ID `HA*-nnn`, trùng [EXP-039 figs/ten](../../../../experiments/ALN-EXP-039_20261106_GPT_GOI_TEN_HYDRO/figs/ten/)).
- Nhóm lỗi = 8 nhóm A1–A8 (RPT-026 `ten_gpt.NHOM`): scratch · abrasion · gouge · scrape · dent / crush · hư sợi · ăn mòn / bẩn · khác. **Nhóm do Claude gom theo chữ trong tên GPT**, chưa phải chuẩn lớp (chuẩn v1 chốt ở RPT-029 B1).

- **Lưu ý rò:** 24 / 438 ảnh LineVue thuộc video **`new_inspection_09`** (video nghiệm thu `_09`, log GPT cũ của LVL). Bảng này **chỉ để quan sát**; khi chọn ảnh mẫu / ảnh train cho chuẩn v1 (RPT-029) **loại các ảnh `_09`** (và `_14`, cụm gold).

## 3. Số đếm
| Nhóm | LineVue | Hydro |
|---|---|---|
| scratch (xước) | 169 | 2 |
| abrasion (mài mòn) | 68 | 52 |
| gouge (khoét / rãnh) | 85 | 42 |
| scrape (cạo) | 79 | 0 |
| dent / crush (dập / lõm) | 5 | 1 |
| hư sợi (đứt / nứt / tách / sứt) | 15 | 122 |
| ăn mòn / bẩn / vật lạ | 11 | 7 |
| khác | 6 | 38 |
| **Tổng** | **438** (38 tên) | **264** (29 tên) |
49 tên con khác nhau (gộp 2 bộ).

## 4. Cách dùng
Andy cuộn theo nhóm → so cùng tên con giữa LineVue (cam) và Hydro (xanh) → ghi ý kiến vào cột cuối Excel theo ID. Ý kiến Andy + bảng này là đầu vào **B1 chuẩn lớp v1** và EXP-040 (bản đồ định nghĩa).

**Nghĩa các lớp đặc biệt trong `danh_dau` (Andy, phiên 26, 07/11):**
- **không lỗi** = GPT báo sai: không thấy vết, hoặc box lệch khỏi vết / ra nền (vd A1-119, A1-123, A2-013, A2-040) → không vào bộ train; đếm là box sai của GPT.
- **abrasion (mòn bề mặt)** = vết mòn / cào bề mặt, không thuộc 7 lớp Hydro + gouge.
- **khác (corrosion / bóc lớp)** = dây bị bóc lớp, có thể là ăn mòn; ít mẫu (5) → chỉ ghi nhận.
- Bản nhãn: `danh_dau_andy.csv` (v1, 8:31) · `danh_dau_andy_v2_20261107.csv` (v2, + abrasion / khác) — trang nạp bản vN mới nhất.

## Lịch sử phiên bản
| Phiên bản | Ngày | Nội dung |
|---|---|---|
| v1.0 | 2026-11-06 | Tạo theo yêu cầu Andy phiên 25; 702 ảnh, 49 tên, 0 USD |
