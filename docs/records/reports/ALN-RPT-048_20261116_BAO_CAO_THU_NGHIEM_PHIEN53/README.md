# ALN-RPT-048 — Báo cáo toàn bộ thử nghiệm phiên 53 (15–16/11) · đối chiếu V1–V4 / RPT-046 · việc phiên mới
ID: ALN-RPT-048 | Version: v1.0 | Status: DONE | Date: 2026-11-16
Truy vết: SRS-KT-005 · SRS-S1-005 · QĐ 347 / 348 / 349 · TASK v0.2 T32 / T32b / T32c / T32d · AIMS §11
Owner: Andy Phan | Author: Claude | Yêu cầu: Andy Tin #1875 *"claude chạy báo cáo toàn bộ thử nghiệm hôm nay đúng quy trình kiểm tra lại từ v1, v2, v3, v4, rpt 046 tới đâu, còn gì nữa và task công việc kế hoạch kế tiếp trong phiên mới là gì? và end"*
Kế hoạch đối chiếu: [ALN-RPT-046 KE_HOACH_CHUAN v1.6](../ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/ALN-RPT-046_KE_HOACH_CHUAN_v1.6.md) · [TASK v0.2](../ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/KE_HOACH_CHI_TIET_TASK_v0.2.md) §2 đường găng · §6b thứ tự
Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (sheet 11 thêm `exp137_may_c3_hydro` · `exp138_may_khoi_lv`) · đặc tả = [Sổ đặc tính REF-018 V3](../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx)

---

## 1. Tóm tắt phiên
- 53 tin Andy (#1823 – #1875) · **QĐ 347 / 348 / 349** · **0 USD** (không gọi GPT trong phiên; GPT chỉ tra kết quả cũ) · test 1.405 xanh · chưa commit.
- Cả phiên đi **một nhánh**: task **T32** (gọi lớp — lưu đồ ô 15 → 16 → 17). Kết luận chính: **máy (DINOv2 + chỉ tiêu pixel) gọi lớp tốt hơn GPT ≈ +0,2 macro-F1** ở cả Hydro và LineVue, 0 USD; GPT chỉ mạnh ở SCRATCH.
- **Đường găng P1 của RPT-046 (T36 · T07 · T01 / T02 V4) KHÔNG tiến** trong phiên này (§3).

## 2. Thử nghiệm trong phiên
| # | Thử nghiệm | Trạng thái | Số chính | Báo cáo |
|---|---|---|---|---|
| 1 | **EXP-134 v1.1** GPT gọi tên 3 lớp LineVue (chạy phiên 52) | DONE — báo cáo Word phiên này | A 0,362 → B (+ Feature Card) 0,446 · GPT gạt lỗi thật NON_DEFECT 47–57 % · **nguyên nhân: dòng Severity "no-defect < 0,25 sợi"** (93 / 126 lý do) | [báo cáo](../../../../experiments/ALN-EXP-134_20261115_GPT_GOI_TEN_NHAP_B/bao_cao/BAO_CAO_THU_NGHIEM.md) + Word |
| 1b | EXP-134 §12 prompt **v2.1** (bỏ Severity) + test chặn câu lọc ngầm | 0 USD xong · **chạy GPT ⏸** (Andy chọn máy trước) | chạy khô khớp bộ hỏi v1.1 | [README §12](../../../../experiments/ALN-EXP-134_20261115_GPT_GOI_TEN_NHAP_B/README.md) |
| 2 | **EXP-136** GPT 7 lớp Hydro | README v0.2 DRAFT ⏸ | bảng GPT cũ 8 lớp × 4 kiểu prompt (0 USD): kiểu "chọn lớp đóng + class card" tốt nhất 6 / 8 lớp | [README §3b](../../../../experiments/ALN-EXP-136_20261115_GPT_GOI_TEN_8_LOP_HY_LV/README.md) |
| 3 | **EXP-137 v1.1** máy gọi 7 lớp Hydro (QĐ 347) | DONE **ĐẠT** | C3 **0,744** [0,67–0,81] ↔ GPT M1 0,567 · lớp gợi ý mạnh SPACED · BROKEN · WELDED | [báo cáo + Word v1.1](../../../../experiments/ALN-EXP-137_20261115_BO_GOI_LOP_MAY_8_LOP/BAO_CAO_THU_NGHIEM.md) |
| 3b | EXP-137 v1.2 (QĐ 348): bỏ-1-cáp · khe BENT · luật ô 17 | DONE | **cáp lạ 0,607** (MỘT PHẦN) · BENT C5 0,47 (MỘT PHẦN) · luật ô 17 đạt LineVue, không đạt Hydro → chưa chọn | như trên |
| 3c | Khảo sát BENT (Andy xem 15 vết) | XONG gom mẫu · §15 v1.3 DRAFT ⏸ | Andy chỉ **5 dấu hiệu** + **2 / 15 box chuyên gia lệch** (C3:108_00 · C3:105_00) → *"ground truth của người sai không đồng nhất → phương pháp pixel"* | [nguồn](../../source/20261115_andy_aln_quan_sat_bent.md) · [EXP-137 §15](../../../../experiments/ALN-EXP-137_20261115_BO_GOI_LOP_MAY_8_LOP/README.md) |
| 4 | **EXP-138** gọi lớp LineVue: khối pixel ↔ box (QĐ 349) | DONE | khối ↔ box **NGANG** (−0,014) · khối giúp ABRASION (C2 0,59 → 0,65) · **máy 0,69 ↔ GPT 0,47** trên 216 box | [báo cáo + Word](../../../../experiments/ALN-EXP-138_20261115_GOI_LOP_KHOI_PIXEL_LV/BAO_CAO_THU_NGHIEM.md) |

![máy ↔ GPT LineVue](../../../../experiments/ALN-EXP-138_20261115_GOI_LOP_KHOI_PIXEL_LV/figs/H1_may_vs_gpt.png)
*Hình 1. 216 box LineVue (box máy đặt, lớp Andy gán). Máy không gọi GPT.*

![cáp quen ↔ cáp lạ Hydro](../../../../experiments/ALN-EXP-137_20261115_BO_GOI_LOP_MAY_8_LOP/figs/H5_cap_quen_cap_la.png)
*Hình 2. Hydro 236 vết: máy trên cáp quen 0,744 → cáp lạ 0,607; GPT M1 0,567.*

## 3. Đối chiếu quy trình V1 → V4 · RPT-046 (đường găng TASK v0.2 §2)
| Bước | Nội dung | Trạng thái 16/11 | Phiên 53 đóng góp |
|---|---|---|---|
| **V1** cây lớp | 8 lớp + OTHER (QĐ 278–291) | ✅ | — |
| **V2** Sổ đặc tính REF-018 V3 | DT00–DT27, Spec Pack (phiên 52) | ✅ | thêm nguồn quan sát BENT (chưa sửa YAML — chờ Andy) |
| **V3** kiểm kê + chia tập | V3.1 (QĐ 327 / 328), T44 khép | ✅ | — |
| **V4** quy chuẩn vẽ box (EXP-113 + FID-022 trang vẽ) | T01 / T02 | ⏳ **chưa bắt đầu** | phát hiện box người / máy lệch → củng cố lý do V4 + pixel-first |
| P1 T28a cổng VLM | FID-026 | ✅ | — |
| P1 T36 FID-000 v1.0 · T07 FID-002 v0.7 | 2 cổng · vai trò data | ⏳ **chưa làm** (§6b bước 2) | — |
| P1 T03 / T34 / T04 | Candidate Store · pixel candidate · máy đo đặc tính | ⏳ | EXP-138 dùng `nen_theo_soi_v3` = gần T34 / T04 |
| P2 **T32** cổng gọi lớp A/B | EXP-134 | ✅ **xong phần đo** | + nhánh máy EXP-137 / 138 (T32c / T32d) · EXP-136 DRAFT (T32b) |
| P2 T31 EXP-133 GPT Discovery | | ⏸ README | — |
| P3 T19 nối bộ gọi lớp vào cổng (ô 17) | | ⏳ | **số để chọn nguồn theo lớp** đã có (§2) |
| P4 Gold `_14` · T20 EXP-112 công người | | ⏳ | đề xuất luật vào T20: "chỉ điền khi máy = GPT" (sai 5–7 %) |

→ **Phiên 53 đi sâu nhánh T32 (gọi lớp) theo câu hỏi của Andy; §6b bước 2 – 3 (T36 · T07 · V4 T01 / T02) vẫn là việc tiếp theo trên đường găng.**

## 4. Còn gì — chờ Andy
| # | Việc | Vì sao cần |
|---|---|---|
| A1 | 219 box gốc `exp118_cong_lop` có vị trí từ các lượt GPT LVL cũ (RPT-026) — **dùng tiếp hay loại** (Tin #1872) | `cam_dung.yaml` khoá **số** LVL-EXP-038 / 053 / 054; box GPT thô không phải nhãn v1.5 — Claude hiểu là được dùng |
| A2 | **122 ảnh cắt** của box vòng 1–3 nằm trong `Andy1011/` (thư mục chờ xoá) · registry ghi tên gốc nhưng sha + box là ảnh cắt | **xoá `Andy1011/` = mất 122 box đã gán lớp** → chép vào kho + sửa registry trước (cần Andy đồng ý — di chuyển tệp) |
| A3 | Duyệt **EXP-137 §15** đo BENT theo 5 dấu hiệu Andy (0 USD) | BENT là lớp yếu nhất (máy 33 %) |
| A4 | CA cho lỗi **lặp câu loại trừ trong prompt** (lần 3: SRS-CS-004 · RPT-013 §6) | bài học quy trình |
| A5 | Quyết **ô 17**: luật vào T20 = "chỉ điền khi máy = GPT" hay luật lai | `o17_v1` không đạt Hydro |
| A6 | T29 scratch dọc / chéo · lệnh **commit** (phiên 52 + 53 chưa commit) | §6b bước 0 |
| A7 | GPT prompt v2.1 (EXP-134 §12 ≈ 1,8 USD / EXP-136 ≈ 3–5 USD) — **để sau** hay chạy | Andy chọn máy trước (Tin #1839 / #1841) |

## 5. Việc phiên mới (thứ tự đề xuất — theo TASK v0.2 §6b)
1. **Andy quyết A1 – A6** (đầu phiên, 0 USD).
2. **§6b bước 2 — T36 FID-000 v1.0** (2 cổng: chất lượng Gold + công người) + **T07 FID-002 v0.7** (vai trò data, giữ chỗ Gold, tập đo công) — Claude viết, 0 USD.
3. **§6b bước 3 — V4:** README **EXP-113 v1.1** (G1–G3, 5 loại box, scratch; thêm bài học box lệch BENT) + **FID-022** trang vẽ → Andy duyệt → V4 Bước 0 (**T01 / T02**).
4. **T32 / T19 — ô 17 Decision Policy:** viết đề xuất QĐ chọn nguồn theo lớp từ số EXP-137 / 138 (SCRATCH GPT hoặc máy · DEPOSIT máy · ABRASION máy khối · hư sợi máy khi cáp quen · BENT người).
5. Nếu Andy duyệt A3: **EXP-137 §15 BENT** (0 USD).
6. Nếu Andy duyệt A2: chép 122 ảnh cắt vào kho + sửa registry `exp118_cong_lop` → `data_table.py`.

## Lịch sử
| Version | Ngày | Thay đổi |
|---|---|---|
| v1.0 | 2026-11-16 | Tạo (Andy Tin #1875) |
