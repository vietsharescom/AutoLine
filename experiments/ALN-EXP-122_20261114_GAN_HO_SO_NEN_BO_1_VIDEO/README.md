# ALN-EXP-122 — Thử gán hồ sơ nền theo cách bỏ-1-video: máy có tự nhận ra "data mới thuộc miền / loại cáp nào" không?
ID: ALN-EXP-122 | Version: v0.1 | Status: **DRAFT — chờ Andy duyệt (QĐ 109)** | Date: 2026-11-14
Truy vết: [QĐ 314](../../docs/records/source/20261114_andy_aln_qd314_duyet_huong_du_lieu_moi_so_ho_so.md) (hướng so hồ sơ) · [QĐ 315](../../docs/records/source/20261114_andy_aln_qd315_duyet_quy_trinh_7_buoc_cold_start.md) bước 2 (hồ sơ nền, 5 trạng thái) · [ALN-CONS-071](../../docs/records/consultations/ALN-CONS-071_20261114_CONSULTATION_REPORT_TONG_HOP_COLD_START_HO_SO.md) §3 / §4 mục 5 (GPT "profile matching pilot", Grok) · EXP-044 (bề rộng sợi) · EXP-095 (đặc tính nền 2 nguồn) | Backlog: ALN-323 | Bước: cold start khách / miền mới
Owner: Andy Phan | Author: Claude | Phần nặng: `runs/ALN-EXP-122/` | Train: KHÔNG | Chi phí: 0 USD, CPU máy Andy (QĐ 201)

---

## 0. Vì sao
QĐ 315 bước 2: data mới vào → đo **đặc tính nền** → so hồ sơ có sẵn → MATCH / NEAR_MATCH / AMBIGUOUS / OUT_OF_DOMAIN / COLD_START. Đây là lõi kiến trúc Andy cho khách / cáp mới (Tin #1607) nhưng **chưa từng đo**. Thử rẻ nhất: giả mỗi video đang có là "data mới" và xem máy gán đúng không.

## 1. Câu hỏi
Chỉ dùng đặc tính **nền cáp** (không dùng vết, không dùng nhãn), máy có nhận đúng một video thuộc **LineVue cáp A / B / C** hay **Hydro** không — và khi không chắc, có biết nói "không chắc" (AMBIGUOUS / OUT_OF_DOMAIN) thay vì gán sai?

## 2. Dữ liệu (đã có, không vẽ mới)
| Miền | Video | Ghi chú |
|---|---|---|
| LineVue cáp **A** (~69 px / sợi) | 11 video `inspection_04 · 05 · 15 · 19 · 20 · 22 · 29 · 40 · 46 · 47 · 49` | 3 video (04 · 05 · 40) bề rộng sợi bảng EXP-044 là **suy theo loại**, không đo → đo lại ở đây |
| LineVue cáp **B** (~56 px) | 3 video `old_old_video_2 · 3 · 4` | |
| LineVue cáp **C** (~44 px) | 1 video `old_old_video_1` | chỉ 1 video → khi bỏ ra, **không còn hồ sơ C** → đáp án đúng = **OUT_OF_DOMAIN** (kiểm khả năng "biết mình không biết") |
| **Hydro** | 3 cáp (theo chia cáp `split/hydro.py`) | ảnh công khai |
⛔ Không `inspection_09` (nghiệm thu) · không `inspection_14` (test niêm phong, kể cả ảnh Shadow) · không E3 làm nguồn hồ sơ · ảnh lấy mẫu đều theo khung (tối đa 20 ảnh / video, seed cố định).
"Đáp án" = loại cáp đã biết (EXP-044, Andy xác nhận phiên 27) + nguồn — **không** dùng nhãn lỗi.

## 3. Cách làm (khoá trước)
1. **Đo nền mỗi ảnh** trên mask dải cáp (đã có: LineVue Qwen + SAM 3, Hydro dải cáp), chỉ vùng nền (không trong box nháp RF):
   - hình học: bề rộng sợi (máy đo `be_rong_soi.soi_cho_anh`), hướng sợi so trục ảnh, bề rộng dải / ảnh;
   - màu / sáng: L* trung vị + p10 / p90, a*, b*, C*;
   - texture: nhám (|Laplace|), năng lượng cạnh, coh (độ đồng hướng vân) — công thức họ `z_mad` của EXP-095 / REF-018 V3 (phiên bản code ghi lại).
2. **Vector video** = trung vị đặc tính các ảnh của video (+ IQR).
3. **Hồ sơ** = mỗi miền (A · B · C · Hydro): trung vị + MAD của các video trong miền.
4. **Bỏ-1-video:** với mỗi video v: dựng hồ sơ từ các video còn lại (không có v) → khoảng cách robust của v tới từng hồ sơ: `d = trung vị_đặc tính |x − median| / (1,4826 · MAD)` theo **3 nhóm** (hình học · màu · texture).
5. **Quyết định** (ngưỡng khoá trước, không chỉnh sau khi xem kết quả):
   | Trạng thái | Điều kiện |
   |---|---|
   | MATCH | hồ sơ gần nhất có d ≤ 2 ở **cả 3 nhóm** và cách hồ sơ thứ 2 ≥ 1 |
   | NEAR_MATCH | d ≤ 3 ở cả 3 nhóm, không đạt MATCH |
   | AMBIGUOUS | 2 hồ sơ chênh < 1, hoặc các nhóm chỉ về hồ sơ khác nhau |
   | OUT_OF_DOMAIN | mọi hồ sơ có d > 3 ở ≥ 1 nhóm |
   | COLD_START | đo được < 5 ảnh hợp lệ trong video |
6. Báo phụ (khám phá, không quyết): cùng phép trên **từng nhóm riêng** + chỉ bề rộng sợi — biết nhóm nào gánh việc nhận miền.

## 4. Đánh giá · tiêu chí (ghi trước — Andy duyệt)
Mỗi video × trạng thái × đáp án → bảng nhầm.
- **Gán sai nguy hiểm** = MATCH / NEAR_MATCH vào **sai** miền.
- **ĐẠT:** gán sai nguy hiểm **0 / 18** video **và** ≥ 70 % video A / B / Hydro được MATCH / NEAR_MATCH đúng **và** `old_old_video_1` (C) ra OUT_OF_DOMAIN hoặc AMBIGUOUS.
- **MỘT PHẦN:** gán sai nguy hiểm ≤ 1 nhưng nhiều AMBIGUOUS (< 70 % gán đúng) → cơ chế an toàn nhưng chưa đủ phân biệt.
- **KHÔNG ĐẠT:** ≥ 2 video gán sai nguy hiểm → so hồ sơ nền chưa dùng được; xem lại đặc tính / chuẩn hoá ảnh trước khi xây module.
Không có ý nghĩa thống kê mạnh (18 video) — kết quả là **bằng chứng ban đầu**, ghi rõ.

## 5. Đầu ra
`runs/ALN-EXP-122/dac_tinh_nen.csv` (ảnh × đặc tính) · `ket_qua.json` · `figs/khoang_cach.png` (video × hồ sơ, 3 nhóm) · `figs/pca_nen.png` (video tô màu theo miền) · bảng nhầm · test `tests/test_exp122.py` (khoảng cách robust · luật trạng thái · bỏ-1-video không dùng video đang chấm).

## 6. Rủi ro / giới hạn
- Cáp C chỉ 1 video, cáp B 3 video → hồ sơ mỏng; MAD với 2 video không ổn định → ghi "thấp tin cậy".
- Ánh sáng LineVue đổi mạnh giữa video (EXP-095) → màu có thể lấn hình học; vì vậy luật đòi **cả 3 nhóm**.
- Hydro khác LineVue rất rõ (nền xanh, sợi nhỏ) → phân biệt Hydro ↔ LineVue dễ; phần khó là **A ↔ B**.
- Không đo đặc tính vết (Defect Feature Profile) — việc sau.

## Lịch sử
| Version | Ngày | Thay đổi |
|---|---|---|
| v0.1 DRAFT | 2026-11-14 | Tạo (Andy Tin #1626) — theo CONS-071 §3 + QĐ 315 bước 2 |
