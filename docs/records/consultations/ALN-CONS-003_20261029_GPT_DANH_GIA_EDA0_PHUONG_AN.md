# ALN-CONS-003 — GPT đánh giá EDA-0 + phương án: Hydro / LineVue tách hay gộp, thứ tự FID
ID: ALN-CONS-003 | Version: v0.1 | Status: DRAFT | Date: 2026-10-29
Liên quan: ALN-EXP-000 v1.0 · ALN-FID-000 v0.1 · ALN-CONS-002 · QĐ 4 / 5 / 15 / 19 · SRS-DATA-013, SRS-DATA-014, SRS-S1-003, SRS-S1-004 · ALN-RPT-004
Nguồn được hỏi: GPT (Andy dán vào `Andy_Note/GPT.md`, note tạm) — nguyên văn ở `ALN-CONS-003/goc/` (không sửa)
Dự án: AutoLine (project_id: autoline)

**Nguyên văn:** [gpt_eda0_dia_20261029.md](ALN-CONS-003/goc/gpt_eda0_dia_20261029.md) — 9.526 B · sha256 `f63cfd515004…` (khác bản GPT ở ALN-CONS-001).

## 1. Câu hỏi (dán nguyên phần này cho AI / dev)
Không do Claude soạn. Andy đưa kết quả EDA-0 (ALN-EXP-000) cho GPT và nhờ đánh giá phương án; Andy hỏi Claude (tin #90): "đọc phân tích gpt".

## 2. Bảng đối chiếu (Claude điền — mỗi ý một dòng)
| Q | Ai nói | Ý kiến (tóm tắt) | Claude kiểm chứng (V0 đo lại / V1 đọc nguồn / SAI / chưa kiểm — V3) | Nhận? | Đưa vào |
|---|---|---|---|---|---|
| G1 | GPT | Chưa gộp Hydro + LineVue train chung; Hydro = nguồn có nhãn chuyên gia, LineVue gold = cổng chuyển giao; gộp chỉ khi có bằng chứng | V1: đã là kế hoạch — QĐ 4 (gộp có điều kiện SRS-DATA-013), QĐ 5 (model nền chỉ dùng khi qua cổng LineVue), kho gộp ở P3 / E8 sau phân xử N3 | Nhận (đã có) | — |
| G2 | GPT | Hydro chia theo (cáp, `anomaly_id`) gộp A / B; LineVue theo "video và cụm"; lưu manifest + hash nhóm | V0 EXP-000: 5 vết hai mặt · `group_keys.csv` | Nhận, LineVue chặt hơn | LineVue chia theo **video** (ALN-CONS-002 N1b) |
| G3 | GPT | 2.241 / 4.798 không phải số mẫu độc lập; nhãn từng khung giúp train định vị nhưng không thổi phồng cỡ mẫu | V0: 193 vết → 3.290 vết–khung | Nhận (đã có) | FID-000 §3.2 |
| G4 | GPT | LineVue gold nhỏ nhưng đáng tin, xác minh cả ảnh `good`; holdout `_09` + `_14` chỉ là ứng viên | V1 SRS-DATA-014 | Nhận | FID-002 (+ vẽ đủ khung + mã vết — ALN-CONS-002) |
| G5 | GPT | So **A zero-shot · B model train trên Hydro · C Hydro + LineVue** trên cùng LineVue gold **trước** khi gộp | Kế hoạch hiện có: EXP-004 lát mỏng = baseline A (RF-DETR LVL, nhãn v1.5 — chỉ tham chiếu, QĐ 12) + zero-shot; **chưa có nhánh B "chỉ Hydro"** trước P3. LVL V0: model train Hydro chạy LineVue → 125 / 137 box ngoài cáp (CT-012) → B có thể kém, nhưng chưa đo trên gold mới | **Nhận — điểm mới** | đề xuất thêm nhánh B vào EXP-004 (cần checkpoint chỉ Hydro — §3) |
| G6 | GPT | FID-003: sửa tìm dải cáp LineVue, kiểm bằng ảnh chọn tay; **chưa tự động loại ảnh theo độ nét / khoảng cách khung** | V0 EXP-000 T5 / T6: dải cáp LineVue không tin được | Nhận phần dải cáp · **Không nhận nguyên** phần "không loại ảnh" | §4 |
| G7 | GPT | Báo kết quả 3 nhóm: kỹ thuật · rủi ro thực tế (vết sót, báo nhầm trên ảnh good, **theo video**, điều kiện ảnh) · lợi ích quy trình (giờ sửa, tài nguyên, tái lập) | phần lớn đã có (S1-004 giờ, P1-005 VRAM, FID-000 báo nhầm ảnh good); **thiếu báo theo video** | Nhận | FID-000 v0.2: thêm khối báo theo video + 3 nhóm |
| G8 | GPT | Ngưỡng cải thiện (vd −20 %) phải chốt trước khi chạy | V1: S1-004 + FID-000 §3.8 đã ghi trước | Nhận (đã có) | — |
| G9 | GPT | `git_dirty: true` → commit code + config trước lượt sau | V0 RUN_INFO EXP-000 | Nhận | làm N7: `run_exp.py` từ chối khi cây bẩn (CT-009, BH-P4) |
| G10 | GPT | Đánh số: "EXP-001 = so baseline vs Hydro-pretrained" | trong AutoLine, EXP-001 = thu gọn khung (thu_tu) | Không đổi số | ghi chú: nhánh B vào EXP-004 |

## 3. Kết luận + việc
GPT **xác nhận** hướng hiện tại: tách hai nguồn, chia theo nhóm, LineVue gold độc lập, gộp chỉ khi có bằng chứng (QĐ 4 / 5). Ba điểm mới đáng làm:
1. **Nhánh B "model chỉ train trên Hydro"** trong EXP-004 lát mỏng, cạnh zero-shot và baseline A. Cần một checkpoint chỉ Hydro: nhập checkpoint Hydro của LVL nếu có (thẻ DS / SO_KE_THUA, Andy duyệt) hoặc train ngắn sau FID-005 / 006 (GPU). → câu hỏi Andy.
2. **FID-000 v0.2:** thêm báo **theo video** + khối 3 nhóm (kỹ thuật · rủi ro · lợi ích quy trình), gộp cùng đợt sửa của ALN-CONS-002 (Coverage Recall, báo riêng từng bộ).
3. **N7:** `run_exp.py` từ chối chạy khi git bẩn (trừ `--allow-dirty` ghi lý do) + test — làm trước lượt EXP kế tiếp.

## 4. Không nhận — vì sao (để lần sau không hỏi lại)
- **"Chưa tự động loại ảnh theo độ nét / khoảng cách khung"** áp lên thu gọn khung: không nhận nguyên. Thu gọn khung (EXP-001, SRS-DATA-005, QĐ 169) **không xoá ảnh khỏi kho**; nó chỉ chọn khung đưa người vẽ, với luật thắng ghi trước (phủ vết ≥ 99 % Hydro / 100 % clip LineVue) và hậu kiểm 2–3 video Andy vẽ đủ (CT-014 B6). Phần nhận: **không dùng số T5 / T6 hiện tại** để chọn khung — chờ FID-003 có bộ tìm dải cáp đã kiểm bằng ảnh chọn tay.
- **Đổi số EXP-001** theo cách gọi của GPT: không, giữ `thu_tu` hiện có.

## 5. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.1 | 2026-10-29 | Tạo (Andy tin #90) — chép nguyên byte GPT.md bản đánh giá EDA-0 + đối chiếu với kế hoạch / QĐ hiện có |
