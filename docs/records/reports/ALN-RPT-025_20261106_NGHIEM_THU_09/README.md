# ALN-RPT-025 — Nghiệm thu LineVue `_09` một lần (ALN-030 · QĐ 156)
ID: ALN-RPT-025 | Version: v1.0 | Status: DONE | Date: 2026-11-06
Truy vết: SRS-CS-002, SRS-CS-003 · [ALN-FID-002 v0.6](../../../features/ALN-FID-002_20261101_GOLD_LINEVUE.md) §3.3 – §3.4 · [QĐ 156](../../source/20261106_andy_aln_qd156_nghiem_thu_chi_09.md) (sửa QĐ 154 mục 2) · QĐ 57 · ALN-030 · bước pipeline 5 / 8 · J02 / J05
Owner: Andy Phan | Author: Claude AutoLine | Project: AutoLine (`project_id: autoline`)

## 1. Mục đích
Đo một lần pipeline nháp hiện hành trên **video máy chưa từng thấy** (`new_inspection_09`): máy có tìm ra chỗ lỗi Andy đã chấm không. E3 / Q4 **không chạy lại** (số đã có ở EXP-027 / EXP-032).

## 2. Đầu vào (khoá sha trước khi chạy — [khoa_nghiem_thu.json](khoa_nghiem_thu.json))
| Mục | Giá trị |
|---|---|
| Ảnh | 10 khung `_09` ([chon_09_v1.json](../../../../projects/autoline/split/linevue/chon_09_v1.json) `8ade79f9…`): 8 cụm anomaly + 2 cụm good |
| Đáp án | Andy chấm điểm mù CVAT task 57 ([cham_diem_09_v1.json](../../../../projects/autoline/split/linevue/cham_diem_09_v1.json) `377a930d…`): 23 điểm lỗi · 4 `bat_dinh` · 2 ảnh không lỗi |
| Cấu hình | [configs/stage1_nhap.yaml](../../../../configs/stage1_nhap.yaml) `5a827421…` = pipeline v0 |
| Model | dải cáp Qwen → SAM 3 · GPT v2.3 1 lượt (prompt `cd98bbdb…`) · RF-DETR Hydro 1 lớp `p23_hydro1_s0` (checkpoint `bac8e5ec…`) cổng 0,3 · IoMin 0,5 · top 7 · gộp U2 · giữ box có tâm trong dải cáp giãn 8 px |
| Code | [scripts/nghiem_thu_09.py](../../../../scripts/nghiem_thu_09.py) → `stage1_lo.nhap` (đúng đường Stage 1) → `autoline.split.linevue.cham_diem` |
| Thước | điểm `loi` nằm trong ≥ 1 box máy = **trúng** · ngoài mọi box = **sót** · box không chứa điểm nào = **thừa**; `bat_dinh` không tính trúng / sót |

## 3. Kết quả (V2 — chạy thật, [ket_qua.json](ket_qua.json))
| | Số |
|---|---|
| **Trúng** | **17 / 23 điểm lỗi (0,74)** |
| Sót | 6 |
| Box máy | 65 (6,5 / ảnh) — GPT 36 · RF-DETR 29 |
| Box thừa (không chứa điểm) | 46 |
| Box trên 2 ảnh không lỗi | 4 |
| Chi phí | GPT 0,084 USD · GPU vài phút |

| Ảnh | Điểm lỗi | Trúng | Box (GPT / RF) | Thừa |
|---|---|---|---|---|
| N09-01 | 2 | 1 | 1 (1 / 0) | 0 |
| N09-02 | 5 | 5 | 7 (1 / 6) | 3 |
| N09-03 | 4 | 4 | 11 (7 / 4) | 7 |
| N09-04 | 3 | 1 | 10 (3 / 7) | 9 |
| N09-05 | 0 (1 bat_dinh) | 0 | 8 (3 / 5) | 7 |
| N09-06 | 2 | 2 | 4 (2 / 2) | 2 |
| N09-07 | 2 | 1 | 11 (10 / 1) | 9 |
| N09-08 | 5 | 3 | 9 (5 / 4) | 5 |
| N09-09 (không lỗi) | 0 | 0 | 2 (2 / 0) | 2 |
| N09-10 (không lỗi) | 0 | 0 | 2 (2 / 0) | 2 |

Hình: cam = GPT · xanh dương = RF-DETR · vòng xanh lá = điểm lỗi Andy · vòng tím = `bat_dinh`.

![N09-04](figs/N09-04.jpg)
![N09-02](figs/N09-02.jpg)

Đủ 10 hình: [N09-01](figs/N09-01.jpg) · [N09-02](figs/N09-02.jpg) · [N09-03](figs/N09-03.jpg) · [N09-04](figs/N09-04.jpg) · [N09-05](figs/N09-05.jpg) · [N09-06](figs/N09-06.jpg) · [N09-07](figs/N09-07.jpg) · [N09-08](figs/N09-08.jpg) · [N09-09](figs/N09-09.jpg) · [N09-10](figs/N09-10.jpg) · [ghép 10 ảnh](figs/tong_10_anh.jpg).

## 4. Đánh giá
1. **Tìm vết trên video mới: 17 / 23 (0,74)** — cùng mức với số tâm trên Q4 (R tâm 0,82, EXP-032; thước khác nên chỉ so hướng). Không thấy rơi mạnh khi sang video chưa thấy.
2. **"Thừa" 46 / 65 KHÔNG phải số box sai.** Andy xem hình N09-03 (phiên 25) nhận xét: (a) GPT vẫn tìm được **vết mảnh**; (b) box nhỏ GPT / RF-DETR là **các đoạn tách ra từ một box lớn Andy vẽ** — chỉ đoạn chứa tâm box Andy được tính trúng, các đoạn còn lại bị đếm "thừa"; (c) **Andy vẽ thiếu nhiều vết** — box máy ở vết Andy không vẽ bị đếm "thừa". → Số "thừa" là **cận trên**, precision thật chưa biết; đáp án chấm điểm `_09` không đủ để đo box sai.
3. Ảnh không lỗi: 2 box / ảnh, đều từ GPT.
4. Sót 6 điểm: N09-04 (2, sát mép cáp / sát cạnh box), N09-08 (2), N09-01 (1), N09-07 (1).

**Kết luận:** pipeline v0 (`stage1_nhap.yaml`) **dùng được làm nháp Stage 1** trên video mới — tìm ~3 / 4 chỗ lỗi Andy chấm, và còn tìm thêm vết Andy bỏ sót (Andy nhận xét trên hình); số box sai thật chưa đo được bằng thước chấm điểm. Đề xuất: chốt `stage1_nhap.yaml` làm pipeline v0 (FID-009 §7.4 câu 2) → FID-002 DONE → sang bước 9 Stage 1. **Andy quyết.**

## 5. Giới hạn
- 10 ảnh / 23 điểm — số thô, KTC rộng; 1 video.
- Chấm điểm không đo độ khít box (không có box chuẩn — QĐ 57). Điểm `_09` = **tâm box tím Andy vẽ** trên CVAT task 57 (`cvat_09.py`); một box máy trùm nhiều điểm vẫn tính trúng từng điểm — vd N09-02: 1 box GPT trùm 2 vết Andy (Andy xác nhận trên hình, phiên 25).
- Sổ đọc `_09` có 2 dòng cho lượt này: lần 1 dừng ở bộ chặn E1 (`nap_lv` chặn `_09`) **trước khi** chạy model nào; sửa bằng hàm nạp chỉ cho qua đúng 10 khung đã khoá (`_14` vẫn chặn), lần 2 chạy trọn. Không có lượt máy nào khác trên `_09`.
- Không qua `run_exp.py` (công cụ đó chỉ nhận thư mục EXP có README APPROVED); thay bằng tệp khoá sha + sổ đọc.
