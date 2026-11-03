# AUTOLINE — KẾ HOẠCH THỰC THI E1–E3 (trả lời ALN-NEXT-EXECUTION-001)

> **PHỤ LỤC CHI TIẾT — KẾ HOẠCH CHÍNH Ở [pipeline.html](Main%20reports/pipeline.html)** (sinh từ `configs/pipeline_map.yaml` + `configs/backlog.yaml`, Andy #695).
>
> **⚠️ THỐNG NHẤT phiên 19 (2026-11-03, Andy #932, theo QĐ 112) — đọc trước bảng bên dưới:** "E3" ở tệp này (sửa nháp ~20 ảnh bấm giờ) **không còn là 20 ảnh E3 đã khoá**. 20 ảnh E3 (`runs/ALN-135/e2_e3_danh_sach.json` sha `8489faa9…`) = **GOLD E3** (Andy vẽ mù phiên 18, chấm độ đúng, không bao giờ train, không bấm giờ). Phần đo giờ = **bước 2b** của [kế hoạch thử nghiệm §00e](ke_hoach_thu_nghiem_sau_LVL.md): **E2** 10 ảnh vẽ tay bấm giờ → T_manual (ALN-031) + **lô sửa nháp ~20 ảnh MỚI** bấm giờ → T_assisted (ALN-071) → cổng F26; chỉ chạy khi bước 2a (ALN-156) cho các nguồn gần ngang; mỗi bước cần README Andy duyệt (QĐ 109). Thiết kế đo (bootstrap theo lượt quay, D9 sau E2, xen kẽ / đảo thứ tự) ở §1.2 / §1.4 vẫn dùng cho bước 2b.
>
> **Mã việc:**
> - ALN-134 — Andy quyết D1–D12 (**xong — QĐ 91**)
> - ALN-136 — chuẩn hoá hồ sơ (D12, không chặn thí nghiệm)
> - ALN-132 — E1
> - ALN-135 — chuẩn bị E2 / E3
> - ALN-031 — E2
> - ALN-133 — pipeline v0 tối thiểu
> - ALN-071 — E3 + F26
>
> Kế hoạch `EV` trong `pipeline_map.yaml`. Khi hai nơi lệch nhau, **pipeline.html đúng**.

| Mục | Giá trị |
|---|---|
| Trả lời | [gpt_audit.md](gpt_audit.md) dòng 1325–1465 (ALN-NEXT-EXECUTION-001) |
| Đánh giá | GPT dòng 1466–1567: **đồng ý duyệt có điều kiện** để chuẩn bị thực thi; chưa duyệt chạy |
| Baseline | [audit_v3_consolidated.md](audit_v3_consolidated.md) v1.0 |
| Phiên bản | **v0.2 — APPROVED để chuẩn bị (QĐ 91). CHƯA DUYỆT CHẠY E1–E3** |
| Ngày | 2026-11-02 (phiên 14) |
| Quyết định | [QĐ 91](../source/20261102_andy_aln_qd91_duyet_ke_hoach_e1_e3.md) — Andy duyệt kế hoạch theo đánh giá GPT; D1–D12 chốt (trừ D9 chờ số E2, D11 chờ số E1–E3) |

**Nhãn:** `FACT` có nguồn · `INFERENCE` suy luận · `UNKNOWN` chưa biết · `PROPOSED` đề xuất chưa duyệt · `APPROVED` đã có QĐ.

---

## 0. Tóm tắt cho Andy

**Mục tiêu giai đoạn này:** trả lời đúng một câu — **có nên bật "AI vẽ nháp" (GPT) trong quy trình gán nhãn LineVue không.**

| Mã | Câu hỏi | Làm gì | Ai |
|---|---|---|---|
| **E1** | GPT tìm vết tốt đến đâu? | GPT cắt dải cáp ×1 và ×2, chạy trên 25 ảnh pilot LineVue (nhãn Andy khoá) và Hydro (cấp khung đã xem / chưa xem) | Claude (máy) |
| **E2** | Vẽ tay mất bao lâu? | Andy vẽ tay ~10 ảnh LineVue mới, bấm giờ | Andy |
| **E3** | Sửa nháp GPT có nhanh hơn vẽ tay không? | Andy sửa nháp GPT (box + lớp gợi ý M1) trên ~20 ảnh khác E2, bấm giờ | Andy + Claude |

**Cổng F26:**
- **PASS:** cận trên KTC của R < −0,20;
- **FAIL:** cận dưới ≥ 0;
- **INCONCLUSIVE:** các trường hợp còn lại.

**Kết luận sẽ là một trong ba:** bật tạm / không bật / chưa đủ bằng chứng.

**Thay đổi v0.1 → v0.2 (QĐ 91, theo đánh giá GPT):**
1. D1–D12 chốt (§2).
2. Dải cáp 12 ảnh còn thiếu: dùng Qwen + SAM 3 cùng cấu hình LVL (D4-b).
3. Quy tắc ignore hình học cho `bat_dinh` (§1.1-a).
4. Hydro: đã xem / chưa xem ở **cấp khung**, báo riêng khung hỗn hợp (§1.1-b).
5. Bootstrap R theo **cụm video** (§1.5).
6. E3 ghi riêng 6 loại thao tác (§1.4).
7. D1 = (i): E3 không chờ model nền Hydro.
8. Việc sửa hồ sơ (D12) tách thành ALN-136, không chặn thí nghiệm.

---

## 1. EXECUTION CHECKLIST E1–E3

### 1.1 E1 — GPT tìm vùng (khâu A, không lớp)

| Mục | Nội dung | Trạng thái |
|---|---|---|
| Câu hỏi | GPT crop ×1, ×2 tìm được bao nhiêu vết, bao nhiêu box sai — **báo riêng** LineVue (thước vận hành) và Hydro (thước chuyên gia, chẩn đoán) | `APPROVED` (CONS-028 F05 N2 · F28 đợt 1 · QĐ 59) · không phạm QĐ 88 (**D2, QĐ 91**) |
| **E1-LV: ảnh** | 25 ảnh pilot P01–P25 · `runs/ALN-044/pilot/danh_sach.json` (seed 20261031, có sha) · 15 video, **không `_09` / `_14`** · 15 `anomaly` + 10 `good` | `FACT` |
| E1-LV: nhãn tham chiếu | Andy vẽ mù vòng 1, khoá `runs/ALN-044/cvat/vong1_khoa_20261102_b2.json` (sha `1354d48b9079…`): **82 box lớp + 8 `bat_dinh`**. **Operational reference, không phải expert gold** | `FACT` |
| **§1.1-a: quy tắc `bat_dinh` (ignore)** | Khoá trong README trước khi chạy. **Đề xuất (Andy duyệt cùng README):**<br>(1) Ghép 1–1 IoU ≥ 0,5 với **box xác nhận (82) trước**.<br>(2) Box GPT chưa ghép mà có **IoU ≥ 0,5 với một vùng `bat_dinh`**, hoặc **≥ 50 % diện tích nằm trong** vùng đó → **ignore**: không TP, không FP.<br>(3) Vùng `bat_dinh` không bao giờ tính FN.<br>(4) Box GPT giao cả box xác nhận lẫn `bat_dinh` → bước (1) ưu tiên; không ghép được thì xét (2).<br>(5) Báo riêng số box bị ignore. | Nguyên tắc `APPROVED` (QĐ 91) · chi tiết hình học **trình trong README E1** |
| E1-LV: giới hạn | 1 người vẽ, không chuyên gia; 25 ảnh / 15 video → KTC rộng. Andy đã thấy gợi ý **lớp** GPT M1 sau khi khoá — không ảnh hưởng **vị trí** | `FACT` |
| **E1-LV: dải cáp** | Bản đồ LVL (`D:\LineVue_Label\data\clean\LineVue_v1_cable\cable_map_full.csv`, Qwen + SAM 3) phủ 13 / 25. **12 ảnh còn lại: chạy cùng pipeline Qwen + SAM 3, cùng phiên bản + cấu hình** (LVL-EXP-022, `qwen_box_xywh`, `sam3_iou`, `crop_xyxy`), rồi kiểm chất lượng dải (xem ảnh + cờ `sam3_iou`). Cần đối chiếu phiên bản code / model LVL trước khi chạy | **D4 = (b), `APPROVED` (QĐ 91)** · cấu hình cụ thể ghi trong README |
| E1-HY: ảnh | 226 khung đại diện EXP-017 (`runs/ALN-EXP-017/chinh/don_vi.jsonl`), tham chiếu = **mọi box chuyên gia trên khung** · + ~40 khung `CONFIRMED_CLEAN` (seed cố định) | `PROPOSED` — chốt trong README |
| **§1.1-b: đã xem / chưa xem cấp khung** | Ánh xạ mọi box trên mỗi khung → nhóm vết → cờ `da_xem`.<br>**Khung chưa xem** = mọi box thuộc nhóm chưa xem.<br>**Khung đã xem** = mọi box thuộc nhóm đã xem.<br>**Khung hỗn hợp** = có cả hai → báo riêng, không gộp vào "chưa xem".<br>Số đơn vị hiện có: 141 chưa xem / 126 nhóm · 95 đã xem / 67 nhóm — **chưa có số cấp khung (tính ở bước chuẩn bị)** | Quy tắc `APPROVED` (QĐ 91) · số = `UNKNOWN` tới khi tính |
| E1-HY: phạm vi kết luận | **Bằng chứng chẩn đoán** theo đã xem / chưa xem; **không** là đánh giá tổng quát hoá độc lập (QĐ 25: không holdout Hydro) | `APPROVED` (QĐ 91) |
| E1-HY: dải cáp | Mask M_CORE FID-003 (4.798 / 4.798 ĐẠT, RPT-011) — có sẵn | `FACT` |
| Model | `gpt-6.1-sol` (như EXP-017, LVL-EXP-037 / 038); không đặt `temperature` | `FACT` |
| Prompt | Nội dung F05: trung tính, quét cáp đầu → cuối, mọi vết kể cả nhẹ, không giới hạn số, **không tên lớp**, không bỏ ứng viên vì chưa rõ loại, chỉ xét cáp. **Văn bản viết trong README E1, khoá sha** | **D3 `APPROVED`:** Claude viết, **Andy duyệt trước khi chạy** |
| Crop | ×1 = cắt dải giữ cỡ · ×2 = cắt dải + phóng ×2 LANCZOS (như LVL-EXP-038 `exp038.py`); box quy về toạ độ gốc | `APPROVED` (F05) |
| Lặp | 1 lượt / ảnh / crop + 3 lượt trên 5 ảnh để đo độ ổn định | `PROPOSED` — chốt trong README |
| Ghép | **IoU 0,5 ghép 1–1 trong khung, bỏ lớp** (chính) · chẩn đoán: ghép tâm, IoU 0,3 | `APPROVED` (FID-000 v0.6 §3.4–§3.5 · F16) |
| Metric | P, R, F1 · TP / FP / FN / ignore · ảnh không box · box / ảnh · box ngoài cáp · theo lớp tham chiếu + cỡ vết (khi đủ mẫu) · giây · token · USD | `APPROVED` (directive §4) |
| KTC | Bootstrap 2.000 lần theo **video** (LineVue) / **cụm** (Hydro), seed cố định | `PROPOSED` (như EXP-017) — chốt trong README |
| Chi phí | Ước 3–5 USD (V3, giá chưa xác nhận). Tính cả token vào / ra, lỗi gọi lại; code dừng khi vượt trần | **D5 = 10 USD cho E1 + E3, `APPROVED` (QĐ 91)** |
| Lưu | `danh_sach.json` · `config.yaml` · `prompt.txt` (sha) · `goi.jsonl` thô · `ket_qua.json` · `RUN_INFO.json` qua `run_exp.py` · log lỗi | `FACT` |
| Ngưỡng dừng | E1-LV ×2: recall < 0,2 **và** precision < 0,5 → không chạy E3, kết luận "không bật". Đây là **cổng dừng pilot**, không phải tiêu chuẩn chất lượng sản phẩm | **D6 `APPROVED` (QĐ 91)** |
| Không kết luận | Toàn bộ zero-shot · cả chuỗi · chất lượng sản phẩm · gộp Hydro + LineVue | directive §2 |

### 1.2 E2 — Benchmark vẽ tay (F25 tập 1)

| Mục | Nội dung | Trạng thái |
|---|---|---|
| Câu hỏi | T_manual: phút / ảnh vẽ tay LineVue theo chuẩn 7 lớp | `APPROVED` (F25, QĐ 57 / 58 D-B) · **ALN-031** |
| Kho ảnh | 15 video, **1.782 ảnh** = 2.241 − `_09` 194 − `_14` 226 − `old_defect_folder` 39 | `FACT` |
| Loại khỏi kho | 25 ảnh pilot · **50 ảnh Gold LineVue v1 LVL** · khung cùng cụm ≤ 30 khung với các ảnh trên | **D10 `APPROVED` (QĐ 91)** |
| Cỡ / cân bằng | ~10 ảnh, cân bằng video / cụm / độ khó, gán ngẫu nhiên vào E2 / E3 · ít video → dễ INCONCLUSIVE | `APPROVED` (F25) |
| Người vẽ | Andy | `FACT` |
| Nhãn | Chỉ đo giờ — không vào train, không làm thước | `APPROVED` (QĐ 58) |
| Ghi | Bắt đầu / kết thúc mỗi ảnh · phút / ảnh · số box · số thao tác · độ khó (1–3) · video / cụm · gián đoạn | `APPROVED` (directive §5) |
| Công cụ ghi giờ | **Script bấm giờ từng ảnh, ghi JSON** (Claude viết — ALN-135) | **D7 = (a), `APPROVED` (QĐ 91)** |
| Thứ tự | Phiên E2 / E3 xen kẽ, đảo thứ tự | `APPROVED` (F25) |

### 1.3 Pipeline v0 tối thiểu (chỉ để chạy E3) — ALN-133

| Thành phần | Đã có | Phải làm |
|---|---|---|
| Nhận nháp | box E1 · `t11_m1.py` (GPT gọi lớp trên box) | nối box E1 → M1 → bản nháp (**D8: có lớp gợi ý**) |
| Đẩy vào CVAT | `cvat_t11.py` tạo task + 7 lớp | đẩy annotation nháp, gắn `source=draft` |
| Người sửa / xoá / thêm / đổi lớp / bất định | CVAT | — |
| Lấy kết quả | `cvat_t11.py` | dùng lại |
| Đếm 6 loại thao tác | — | so nháp ↔ bản sửa (§1.4) |
| Ghi giờ + API + chi phí | token / giây có trong log GPT | script bấm giờ (D7) |
| Retrain · auto-accept · active learning | — | **không làm** |

### 1.4 E3 — Benchmark sửa nháp (F25 tập 2, EXP-006) — ALN-071

| Mục | Nội dung | Trạng thái |
|---|---|---|
| Câu hỏi | T_assisted + chỉ số vận hành khi sửa nháp GPT | `APPROVED` (F25 tập 2, F26) |
| Ảnh | Cùng kho E2, **tách hẳn** E2 (không ảnh chung, không cùng cụm) | `APPROVED` (F25) |
| Cỡ lô | **~20 ảnh, ≥ 8 video** — quy mô thử nghiệm thực dụng, **không bảo đảm KTC đủ hẹp** | **D10 `APPROVED` (QĐ 91)** |
| Nguồn nháp | **Chỉ GPT** (cấu hình tốt hơn ở E1) + lớp gợi ý M1. RF-DETR / model nền Hydro **không vào E3** khi chưa có bằng chứng LineVue hợp lệ — chỉ giới hạn phạm vi E1–E3, không loại RF-DETR khỏi kiến trúc | **D1 = (i), D8 `APPROVED` (QĐ 91)** |
| Người sửa | Andy, được thêm vết sót tối thiểu, gắn `human_added` | `APPROVED` (QĐ 58 D-A) |
| T_assisted | Gồm chạy đề xuất, chờ API, kiểm tra, thêm vết sót, sửa, xác nhận — không loại phần nào | `APPROVED` (F26) |
| **6 loại thao tác (ghi riêng)** | (1) giữ nguyên box + lớp · (2) sửa hình học box · (3) xoá box · (4) đổi lớp · (5) thêm box mới (`human_added`) · (6) đánh dấu bất định (`uncertain`) | **`APPROVED` (QĐ 91)** |
| Ghi thêm | phân bố phút / ảnh · box ngoài cáp · số thao tác · USD · giây máy | `APPROVED` (F25 · directive §7) |
| Recall | Ảnh mới, không có nhãn tham chiếu độc lập → **không báo recall** | `APPROVED` (F26) |
| Ngưỡng `human_added` / `uncertain` | đăng ký **sau E2, trước khi mở E3** | **D9 — chờ số E2** |

### 1.5 Cổng F26

| Mục | Nội dung | Trạng thái |
|---|---|---|
| Công thức | R = (T_assisted − T_manual) / T_manual · đơn vị phút / ảnh · hai tập độc lập, không ghép cặp | `APPROVED` (F26) |
| **Bootstrap** | Mỗi lần: **lấy mẫu lại cụm video** (có hoàn lại) **riêng trong E2 và riêng trong E3** → tính T_manual, T_assisted (trung bình phút / ảnh trên ảnh của các video được rút) → R. 2.000 lần, KTC 95 % phân vị. **Không bootstrap từng ảnh** | **`APPROVED` (QĐ 91)** |
| Báo cáo | trung vị + phân bố phút / ảnh mỗi tập · số video thực tế · R + KTC | `APPROVED` (QĐ 91) |
| Giờ | PASS: cận trên < −0,20 · FAIL: cận dưới ≥ 0 · còn lại / KTC quá rộng → **INCONCLUSIVE, không tự hạ tiêu chuẩn** | `APPROVED` (F26 · QĐ 91) |
| Vận hành | `human_added` / ảnh, `uncertain` / ảnh ≤ ngưỡng D9 | phương pháp `APPROVED` · số = D9 |
| Không được nói | "không giảm recall" · "đạt chất lượng sản phẩm" | `APPROVED` (F26) |
| Xác nhận | nghiệm thu `_09` một lần sau khoá pipeline v0 — **ngoài phạm vi E1–E3** | `APPROVED` (F21 / F22) |

### 1.6 Quy tắc dữ liệu (kiểm bằng code trước mỗi lượt)
- Không ảnh `_09` / `_14` trong danh sách E1–E3 (`configs/gold_registry.yaml` + `leak_guard`).
- Không nhãn v1.5. Không 50 ảnh Gold LVL trong E2 / E3.
- Prompt / ngưỡng không chỉnh sau khi xem số E1 trên phần chấm. Đổi = phiên bản README mới + lượt mới.
- Hydro: không train; prompt không dùng box chuyên gia; **không dùng anchor** ở E1.

---

## 2. DECISION LOG

| # | Quyết định | Trạng thái | Nội dung chốt / nguồn |
|---|---|---|---|
| D0 | Zero-shot là baseline chính | ĐÃ CÓ | QĐ 29 |
| D0b | Cổng = F26 trên lô sửa đầu; vẽ tay ~10 ảnh chỉ đo giờ; người thêm vết sót tối thiểu | ĐÃ CÓ | QĐ 57, 58, 59 |
| D0c | Khâu A: IoU 0,5 ghép 1–1 bỏ lớp | ĐÃ CÓ | FID-000 v0.6 · F16 |
| D0d | GPT tìm vùng: prompt trung tính, ×2 là mốc | ĐÃ CÓ | F05 |
| D0e | `_09` nghiệm thu 1 lần, `_14` niêm phong | ĐÃ CÓ | F21 / F22 |
| D0f | GPT / API dùng được mọi bộ dữ liệu | ĐÃ CÓ | QĐ 89 |
| **D1** | Phạm vi E1–E3 | **ĐÃ DUYỆT (QĐ 91)** | **(i):** E3 chỉ GPT draft; RF-DETR chưa vào E3. Không loại RF-DETR khỏi kiến trúc. ALN-071 không chờ ALN-051 / ALN-121 |
| D2 | E1 có phạm QĐ 88? | **ĐÃ DUYỆT (QĐ 91)** | Không — E1 tìm vùng là phép đo riêng |
| D3 | README + prompt E1 | **ĐÃ DUYỆT cách làm (QĐ 91)** | Claude viết → **Andy duyệt README trước khi chạy** (chưa duyệt) |
| D4 | Dải cáp 12 / 25 ảnh | **ĐÃ DUYỆT (QĐ 91)** | (b) Qwen + SAM 3 cùng phiên bản / cấu hình LVL, kiểm chất lượng dải |
| D5 | Trần chi phí | **ĐÃ DUYỆT (QĐ 91)** | 10 USD cho E1 + E3; tính cả lỗi gọi lại |
| D6 | Ngưỡng dừng sau E1 | **ĐÃ DUYỆT (QĐ 91)** | R < 0,2 và P < 0,5 (×2, LineVue) — cổng dừng pilot |
| D7 | Ghi giờ | **ĐÃ DUYỆT (QĐ 91)** | (a) script bấm giờ từng ảnh, JSON |
| D8 | Lớp gợi ý trong nháp E3 | **ĐÃ DUYỆT (QĐ 91)** | Có (GPT M1) |
| D9 | Ngưỡng `human_added` / `uncertain` | **CHỜ SỐ E2** | đăng ký sau E2, trước E3 |
| D10 | Cỡ E3 + loại ảnh | **ĐÃ DUYỆT (QĐ 91)** | ~20 ảnh, ≥ 8 video; loại 50 ảnh Gold LVL |
| D11 | Bật / không bật GPT draft | **CHỜ SỐ E1–E3** | — |
| D12 | Chuẩn hoá hồ sơ | **ĐÃ DUYỆT (QĐ 91)** | giữ lịch sử + provenance; tách khỏi thí nghiệm (ALN-136) |

### 2.1 D1 — trích nguyên văn (giữ để truy vết)

| Nguồn | Văn bản |
|---|---|
| **QĐ 5** | "giữ khung 3 slide James; **zero-shot chạy thật ở cold start**; **model nền (B2) làm nguồn nháp Stage 0 chỉ khi qua cổng LineVue**, có nhánh dự phòng" |
| **QĐ 59 / F03** | "**Được làm nguồn nháp ngay; cổng F26 / F27**" |
| **QĐ 57** | "khách mới không vẽ lại — **model Hydro đề xuất**, người kiểm / sửa" |
| **QĐ 88** | "Đi tiếp kế hoạch gốc **detector-first**: … EXP-004 (model nền RF-DETR 7 lớp Hydro)" |
| **QĐ 91** | **Chọn (i) cho phạm vi E1–E3:** E3 chỉ GPT draft; RF-DETR chưa vào E3 khi chưa có bằng chứng LineVue hợp lệ. Hướng kiến trúc tổng thể (phối hợp GPT / Qwen / RF-DETR) **không đổi bởi QĐ này** |

---

## 3. BẢNG KẾT QUẢ E1–E3 (khuôn — điền sau khi chạy)

| Bằng chứng | Run ID | Tệp nguồn | Số chính | KTC 95 % | n (ảnh / video hoặc cụm / vết) | Trạng thái |
|---|---|---|---|---|---|---|
| E1-LV ×1 | — | — | P / R / F1 @ IoU 0,5 bỏ lớp (+ số ignore) | — | 25 / 15 / 82 | CHƯA CHẠY |
| E1-LV ×2 | — | — | như trên | — | 25 / 15 / 82 | CHƯA CHẠY |
| E1-HY ×1 (chưa xem / đã xem / hỗn hợp) | — | — | như trên | — | ~226 khung + ảnh sạch / 114 cụm | CHƯA CHẠY |
| E1-HY ×2 (chưa xem / đã xem / hỗn hợp) | — | — | như trên | — | như trên | CHƯA CHẠY |
| E2 T_manual | — | — | phút / ảnh (trung vị, phân bố) | — | ~10 / ? video | CHƯA CHẠY |
| E3 T_assisted + 6 thao tác | — | — | phút / ảnh · giữ / sửa hình / xoá / đổi lớp / thêm / bất định | — | ~20 / ≥ 8 video | CHƯA CHẠY |
| F26 R | — | — | R (bootstrap theo cụm video) | — | — | CHƯA TÍNH |

---

## 4. KẾT LUẬN HIỆN TẠI
**CHƯA ĐỦ BẰNG CHỨNG** để bật hay không bật GPT draft. `FACT`: E1–E3 chưa chạy.

---

## 5. TRÌNH TỰ SAU QĐ 91 (theo GPT §4)

| # | Việc | Ai | Mã | Xong khi |
|---|---|---|---|---|
| 1 | Viết README E1: prompt, cấu hình, quy tắc `bat_dinh` (§1.1-a), danh sách ảnh + sha, ngưỡng dừng, ngân sách | Claude | ALN-132 | README E1 v0.1 trình Andy |
| 2 | Tính đã xem / chưa xem Hydro **cấp khung** · dựng dải cáp 12 ảnh còn thiếu (D4-b) + kiểm chất lượng · chọn + khoá tập E2 / E3 · script bấm giờ | Claude | ALN-132 · ALN-135 | số khung theo 3 nhóm · 25 / 25 dải cáp · 2 danh sách khoá sha · script có test |
| 3 | **Andy duyệt README E1 + danh sách ảnh** — chưa chạy EXP trước bước này | Andy | ALN-132 · ALN-135 | README APPROVED |
| 4 | Chạy E1 · Andy làm E2 song song → báo cáo + sổ cái ngay | Claude · Andy | ALN-132 · ALN-031 | bảng §3 có số E1, E2 |
| 5 | Nếu E1 không chạm ngưỡng dừng D6: chốt D9 → pipeline v0 tối thiểu → E3 | Claude → Andy | ALN-133 · ALN-071 | bảng §3 có số E3 |
| 6 | Tính F26 → kết luận bật tạm / không bật / chưa đủ | Claude | ALN-071 | báo cáo + sổ cái |

**Song song, không chặn thí nghiệm:** ALN-136 chuẩn hoá hồ sơ (D12), giữ lịch sử + provenance:
- EXP-018 → REJECTED cho mục tiêu Hydro → LineVue, giữ dataset v2 + code dataset;
- EXP-003 4B ghi INVALID RUN do crash (không phải OOM / benchmark chất lượng);
- sổ tiếp xúc `_09` / `_14`;
- audit cũ → SUPERSEDED.

**Ngoài phạm vi:** retrain · auto-accept · active learning · model nền Hydro trong E3 · nghiệm thu `_09` · EXP mới ngoài E1–E3.

## 6. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.1 | 2026-11-02 | Checklist chuẩn bị E1–E3 + decision log D0–D12 (trả lời ALN-NEXT-EXECUTION-001) |
| v0.2 | 2026-11-02 | **QĐ 91** (Andy duyệt theo đánh giá GPT dòng 1466–1567): D1–D12 chốt trừ D9 / D11 · quy tắc ignore `bat_dinh` · đã xem / chưa xem cấp khung + Hydro chỉ chẩn đoán · bootstrap R theo cụm video · E3 6 loại thao tác · D4-b dải cáp Qwen + SAM 3 · ALN-135, ALN-136 mới · trình tự §5. **Chưa duyệt chạy** |
