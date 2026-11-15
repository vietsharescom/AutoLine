# ALN-CONS-074 — Phiếu xin rà chéo V3: kiểm kê dữ liệu LineVue theo video + chia tập (DEV / nghiệm thu / test / so sánh) — có rò không, có khớp kiến trúc mới không
ID: ALN-CONS-074 | Version: v0.1 | Status: DONE — GPT trả lời 15/11 (nguyên văn ALN-CONS-074/gpt_20261115.md); Andy rà chéo phiên 51; báo cáo tổng hợp sau | Date: 2026-11-15
Loại: PHIẾU YÊU CẦU
Gửi: GPT · Grok · Copilot — **tệp tự đủ** (không cần đọc kho mã)
Ai soạn: Claude (AutoLine), theo Andy Tin #1702 / #1703 (*"V3 đã được cross check chưa?"* · *"1 file cần cross check V3 (có đề cập context cho tư vấn biết)"*)
Liên quan: ALN-RPT-046 V3 (`V3_KIEM_KE/README.md` v1.1) · QĐ 153 / 154 / 295 / 319 / 322 / 325 · CA-049 · ALN-CONS-073 (tình hình chung)

---

## 0. Bối cảnh ngắn cho người rà (đọc trước)
**AutoLine** = pipeline tự gán nhãn ảnh lỗi cáp điện cao thế cho khách **LineVue** (camera robot chạy dọc cáp, ảnh là khung trích từ video quay). Một người làm + AI. Mục đích: giảm công người gán nhãn.
Vì sao chia tập quan trọng: (1) **Gold không bao giờ được train** và phải **độc lập** với mọi thứ dùng để phát triển, nếu không số đánh giá sẽ cao giả; (2) khung liền nhau trong cùng video **gần giống nhau** → chia theo khung ngẫu nhiên là rò → phải **chia theo video** (một "video" = một lượt quay); (3) kiến trúc mới (QĐ 319 / 322) cần 4 vai trò dữ liệu: **DEV** (phát triển) · **CALIBRATION** (chỉnh ngưỡng / prompt / hồ sơ) · **tập đo công** (đo giây / thao tác người, người đo chưa thấy ảnh) · **Gold** (giữ chỗ video ngay lúc nhận ảnh, chưa ai xem nháp; vẽ khi cần chấm, theo quy chuẩn V4 có trợ giúp G1 thước đo / G2 hai lượt / G3 gợi ý ngoài hệ đang chấm).
V3 được làm **trước** khi có các vai trò mới này (13/11, QĐ 295). Cho tới nay V3 **chỉ được Claude tự rà** (chạy lại script ra y nguyên, kiểm không có rò mới) — **chưa có người / AI khác rà chéo**.

## 1. Phiếu yêu cầu tư vấn

### 1.1 Mục đích
Nhờ rà chéo độc lập bản kiểm kê + chia tập V3: (a) có rò dữ liệu nào giữa phát triển và đánh giá mà chúng tôi bỏ sót; (b) cách chia có dùng được cho kiến trúc mới (DEV / CALIBRATION / tập đo công / Gold) không, nếu không thì chia lại thế nào; (c) cần kiểm thêm gì bằng máy trước khi vẽ Gold.

### 1.2 Hiện trạng (V0 — chạy `scripts/kiem_ke_v3.py`, kết quả khớp kho `data/raw` theo sha256)
**Kho LineVue:** 2.241 ảnh = 17 video + thư mục `old_old_defect_folder` (39 ảnh, không mã video, nguồn chưa rõ, 3 cặp trùng hệt). Tên tệp có mã lượt quay + số khung. Thư mục khách chia sẵn `anomaly` / `good` (nhãn thư mục khách, không phải nhãn chuyên gia).

**Bảng theo video (số ảnh đã dùng ở từng tập):**
| Video | Ảnh | pilot | E2 | E3 | Q4 | L01 | RPT-030 | EXP-065 | Andy1011 | Bề rộng sợi (px) |
|---|---|---|---|---|---|---|---|---|---|---|
| inspection_04 | 173 | 2 | 0 | 2 | 4 | 1 | 4 | 7 | 2 | 69,3 |
| inspection_05 | 148 | 2 | 0 | 2 | 4 | 1 | 3 | 5 | 20 | 69,3 |
| **inspection_09** | 194 | 0 | 0 | 0 | 0 | 0 | **1** | **1** | 0 | (chưa đo) |
| **inspection_14** | 226 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **225** | (chưa đo) |
| inspection_15 | 119 | 3 | 0 | 2 | 1 | 1 | 7 | 7 | 1 | 63,8 |
| inspection_19 | 284 | 2 | 1 | 1 | 4 | 1 | 10 | 10 | 0 | 65,7 |
| inspection_20 | 252 | 1 | 1 | 1 | 1 | 0 | 3 | 4 | 0 | 70,4 |
| inspection_22 | 107 | 2 | 1 | 1 | 2 | 0 | 2 | 4 | 0 | 67,5 |
| inspection_29 | 255 | 2 | 1 | 1 | 3 | 1 | 14 | 16 | 0 | 68,3 |
| inspection_40 | 138 | 2 | 1 | 1 | 3 | 1 | 4 | 5 | 0 | 69,3 |
| inspection_46 | 11 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 72,3 |
| inspection_47 | 73 | 2 | 1 | 1 | 1 | 0 | 6 | 8 | 31 | 71,1 |
| inspection_49 | 22 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 73,7 |
| old_video_1 | 73 | 1 | 1 | 2 | 2 | 1 | 2 | 2 | 73 | **43,6** (cáp C) |
| old_video_2 | 65 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | 36 | 55,6 (cáp B) |
| old_video_3 | 40 | 1 | 1 | 2 | 2 | 1 | 1 | 1 | 24 | 55,5 (cáp B) |
| old_video_4 | 22 | 1 | 1 | 2 | 2 | 1 | 0 | 0 | 0 | 56,6 (cáp B) |
| old_old_defect_folder | 39 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | — |
Ghi chú tập: **pilot** 25 ảnh = đã dùng **train** RF-DETR + chọn luật · **E2** 10 · **E3** 20 ảnh / 60 vết (người vẽ mù, gọi là "gold") · **Q4** 30 / 55 (vẽ mù, đã xem nhiều lần) · **L01** 10 (lô Stage 1 đầu) · **RPT-030** 57 ảnh GPT gọi tên · **EXP-065** 71 ảnh khảo sát đặc tính · **Andy1011** = thư mục chủ dự án tự xếp ảnh theo nhóm (tìm theo sha256). Cáp: 11 video `inspection_*` sợi 64–74 px (gọi cáp A) · old_video_2 / 3 / 4 ≈ 56 px (B) · old_video_1 43,6 px (C).

**Chia tập hiện hành (QĐ 295):**
| Tập | Video | Ảnh | Dùng |
|---|---|---|---|
| Phát triển | 11 `inspection_*` + 4 old_video | 1.762 (+ E3 20) | train / chọn ngưỡng / luật; đánh giá chỉ bỏ-1-video |
| Nghiệm thu | `inspection_09` **bỏ frame 72 (± 30 khung)** | 193 | nghiệm thu (QĐ 154) |
| **Test cuối** | `inspection_14` | 226 | vẽ mù theo quy chuẩn V4 rồi chấm **một lần** |
| E3 so sánh | 20 ảnh rải trong 14 video phát triển (cách ly cụm khung ± 30) | 20 | không train; so model ↔ model, mọi lần đọc ghi sổ; không tuyên bố kết quả cuối |
| Chỉ học | old_old_defect_folder | 39 | chỉ học (QĐ 152) |
| Bỏ (rò) | `inspection_09` frame 72 | 1 | — |

**Đã kiểm (V0):** ảnh trùng hệt (sha256): 9 nhóm, đều **trong cùng 1 video** (khung cách 12), không chéo video / chéo tập · gần trùng giữa 17 video: 0 cặp (QĐ 153, dHash) · ảnh dùng ở EXP mới nhất (EXP-113…118): `_14` 0 · E3 0 · `_09` chỉ 1 ảnh frame 72 đã biết · kho `data/raw` 0 biến động.

**Đã biết là vấn đề:** (1) **`_09` frame 72** từng nằm trong RPT-030 (3 box GPT) và EXP-065 (24 box scratch) → số đo đặc tính scratch có dùng 1 ảnh của video nghiệm thu (CA-049); đã loại ảnh đó khỏi nghiệm thu. (2) **`_14`**: chủ dự án đã xem và xếp **225 / 226 ảnh vào nhóm "bóng" (Shadow)** + 2 "đổi màu" → không còn video nào "chưa ai xem"; mức rò được đánh giá là nhẹ (chỉ xem + xếp nhóm, không vẽ box, không đo). (3) E3 và Q4 **chung video** với pilot (tập train RF) → không độc lập theo video. (4) Hydro chưa đưa vào manifest V3 (có code chia theo cáp / lượt riêng).

### 1.3 Vấn đề
1. Chia theo video có thật sự đủ? Các video `inspection_*` có thể quay **cùng một đoạn cáp** ở các lần khác nhau → hai video khác mã vẫn có thể thấy cùng vết vật lý (chúng tôi **chưa kiểm** điều này).
2. `_14` đã được chủ dự án xem và xếp "bóng" → còn đủ độc lập làm Gold / test cuối không? Việc xếp "bóng" có thể làm người vẽ Gold thiên về bỏ qua vết ở vùng bóng.
3. Kiến trúc mới cần **CALIBRATION** và **tập đo công** riêng — chia tập hiện tại không có. Chỉ có 17 video (1 video cáp C, 3 video cáp B).
4. `_14` và `_09` chưa đo bề rộng sợi → chưa biết thuộc cáp A / B / C; nếu cùng cáp A thì Gold không đại diện cáp B / C.
5. Kiểm rò hiện dựa trên sha256 + dHash + tên tệp; các tập dẫn xuất (ảnh cắt, ảnh đã chuẩn hoá) có thể rò qua đường khác (vd ảnh cắt từ `_14` trong thư mục làm việc).

### 1.4 Hướng chúng tôi đề xuất (Claude, V3)
- Giữ chia theo video. **Thêm kiểm "cùng đoạn cáp"**: so khoảng cách / vị trí trên cáp nếu có metadata, hoặc so đặc trưng ảnh (DINOv2 / dHash theo vùng) giữa các video `inspection_*`; nếu trùng đoạn → gộp nhóm khi chia.
- `_14` = **Gold nghiệm thu** (vẽ theo V4 với G1–G3, không xem nháp hệ đang chấm), ghi rõ giới hạn "đã được xếp nhóm bóng"; xin khách **video mới chưa ai xem** làm Gold v2.
- `_09` sạch = **tập đo công** (người đo khác hoặc Kinectrics; không dùng chọn ngưỡng).
- **CALIBRATION** = giữ riêng 2–3 video phát triển theo cáp (ít nhất 1 cáp A + 1 cáp B), không dùng train RF.
- Đo bề rộng sợi `_09` / `_14`; quét toàn bộ thư mục làm việc + `runs/` tìm ảnh dẫn xuất của `_09` / `_14` / E3 theo sha256 ảnh gốc.

### 1.5 Kế hoạch thử nghiệm
Không phải thử nghiệm mô hình — là **kiểm bằng máy** (0 USD): (a) quét rò dẫn xuất theo sha256 trên mọi thư mục làm việc; (b) kiểm "cùng đoạn cáp" giữa video; (c) đo bề rộng sợi `_09` / `_14`; (d) lập bảng vai trò mới (DEV / CALIBRATION / tập đo công / Gold) + khoá danh sách bằng sha256 vào bộ chặn rò (`gold_lock`). Tiêu chí: 0 ảnh Gold / tập đo công xuất hiện (trực tiếp hoặc dẫn xuất) trong bất kỳ tập phát triển / chọn ngưỡng nào.

### 1.6 Câu hỏi
- **Q1** Cách chia hiện hành (bảng §1.2) có rò nào chúng tôi chưa thấy? Đặc biệt giữa `inspection_*` (cùng cáp A, cùng tuyến?) và giữa 4 old_video.
- **Q2** `_14` đã được chủ dự án xem + xếp "bóng" (225 / 226 ảnh): còn dùng làm Gold / test cuối được không? Nếu được, cần ghi giới hạn và kiểm gì thêm?
- **Q3** Phân vai DEV / CALIBRATION / tập đo công / Gold với 17 video (A 11 · B 3 · C 1 + `_09` / `_14` chưa rõ cáp): đề xuất cụ thể video nào vào vai nào?
- **Q4** E3 (20 ảnh trong video phát triển, cách ly cụm khung ± 30): giữ vai "so sánh có ghi sổ" có hợp lý không, hay bỏ hẳn?
- **Q5** Cách kiểm "cùng đoạn cáp" giữa hai video khác mã khi không có metadata vị trí: phương pháp nào đáng tin, rẻ?
- **Q6** Cỡ Gold tối thiểu để chấm cổng chất lượng theo **từng lớp** (lớp hiếm như welded / bent / spaced rất ít vết trên LineVue): nên nhận "INCONCLUSIVE theo lớp" hay gộp nhóm lớp cha?
- **Q7** Ảnh dẫn xuất (cắt, chuẩn hoá, tô nền) của Gold / tập đo công nằm trong thư mục làm việc: quy tắc khoá nào đủ?
- **Q8** Có bước kiểm nào nên làm **bắt buộc bằng máy** trước khi vẽ Gold mà §1.5 còn thiếu?

**Cách trả lời mong muốn:** theo số câu; mỗi ý ghi **P0** (chặn — phải sửa trước khi vẽ Gold) / **P1** (nên) / **P2** (tuỳ chọn) + **cách kiểm**; tách số đã có và suy đoán.

## Lịch sử
| Version | Ngày | Thay đổi |
|---|---|---|
| v0.1 | 2026-11-15 | Tạo (Andy Tin #1702 / #1703) |
