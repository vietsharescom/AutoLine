# ALN-REF-014 — Hướng dẫn: xây chuẩn lớp có bằng chứng khi không có chuyên gia (7 lớp Hydro)
ID: ALN-REF-014 | Version: v1.2 | Status: APPROVED | Date: 2026-11-01
Nguồn: QĐ 62, QĐ 63 (Andy #398–#401) · tư vấn GPT [ALN-CONS-030](../consultations/ALN-CONS-030_20261101_CONSULTATION_REPORT_GPT_FID007_CHUAN_LOP.md) · FID-007 · FID-014 · REF-011 | Độ tin cậy: quy trình đã duyệt (QĐ 63); số liệu điền khi chạy | Thẻ: lớp, định nghĩa, bằng chứng, hướng dẫn
Dự án: AutoLine (project_id: autoline)

## 1. Vấn đề hướng dẫn này giải
Muốn người mới và AI nhìn cùng một vùng ảnh và gán **cùng một lớp**, cần định nghĩa lớp áp dụng được. Nhưng:
- Hydro chỉ cho **tên 7 lớp + bảng S1 định nghĩa mức** (light / important…), không cho định nghĩa nhận diện lớp. Ví dụ S1 nói bent light = "lệch nhỏ hơn bề rộng 1 sợi", nhưng không nói bent khác spaced thế nào.
- **Không có chuyên gia cáp** (QĐ 62). Viết thêm chữ do AI suy ra rồi gọi là "chuẩn Hydro" là sai.
- **Bằng chứng chuyên gia duy nhất có trong tay:** bảng S1 + **3.864 box chuyên gia Hydro** (chuyên gia đã vẽ và gán lớp, mức).

→ Cách làm: **định nghĩa lớp bằng ví dụ chuyên gia + phép đo trên dữ liệu chuyên gia + luật 1 câu do Andy đặt, và chỉ giữ luật nào qua bài kiểm mù.**

**Ai làm gì (QĐ 63, Andy #404 "ok 63"):** Andy **quyết luật** (thay chuyên gia) · **nhãn chuyên gia Hydro kiểm luật** (bài kiểm mù) · Claude **chỉ đo, dựng bài, chấm** — không quyết luật, không phán đúng / sai.

## 2. Năm nhãn nguồn — mỗi dòng card / luật phải mang đúng một nhãn
| Nhãn | Nghĩa | Ví dụ | Dùng làm luật cho model? |
|---|---|---|---|
| `HYDRO_SOURCE` | nguyên văn Hydro (tên lớp, mức, bảng S1) | "Distortion smaller than the width of a strand." | có |
| `HYDRO_DATA` | mẫu **đo được** trên box chuyên gia Hydro (EXP-016) — mô tả, **không** phải tiêu chí Hydro chính thức | dạng: "vết crushed dài trung vị … sợi" (số LVL 2,4 / 18,8 là V2 — **chờ EXP-016 đo lại**, chưa dùng) | có, khi đã qua bài kiểm mù |
| `AUTOLINE_OPERATIONAL` | luật 1 câu Andy đặt (thay chuyên gia), **đã qua bài kiểm mù nội bộ** (§3 bước 4) — **không** phải chuyên gia xác nhận | (để trống — không đưa luật mẫu, tránh dẫn dắt người đặt luật) | có |
| `HYPOTHESIS` | giả thuyết máy, đo bằng thí nghiệm | 12 thuộc tính G5 → 7 lớp (N1) | chỉ trong thí nghiệm |
| `UNRESOLVED` | chưa có căn cứ | cặp chưa tách được | **không** — engine trả `uncertain` |
Không dùng nhãn "chuyên gia phân xử": dự án không có chuyên gia (QĐ 62).

## 3. Quy trình 5 bước
| # | Claude làm | Andy làm | Đầu ra | Giờ Andy |
|---|---|---|---|---|
| 1 | **Bảng phân tích khoảng trống**: 7 lớp × 21 cặp × mức S1; mỗi ô **cột tách** (QĐ 68): nguồn · số nhóm vết + fold · số đo · quan hệ cặp (4 nghĩa, RPT-009 §2.2) · **trạng thái bằng chứng** · **trạng thái luật** (không gộp) · việc tiếp (cần Andy / cần bài kiểm / cần chuyên gia — không có, QĐ 62) · nguồn gốc kết quả | xem danh sách ô "cần Andy" | bảng (REF / RPT riêng) | ~10 phút |
| 2 | **Đo `HYDRO_DATA`** trên 3.864 box: cặp lớp đi cùng nhau trong một vết · cỡ (dài, cao theo bề rộng sợi) theo lớp × mức · chồng box giữa lớp · tỉ lệ đo ứng với light / important | — | số đo + hình, nguồn `HYDRO_DATA` | 0 |
| 3 | **Trang ca khó** (HTML, khuôn bảng mẫu REF-011): mỗi cặp khó đặt ảnh chuyên gia lớp A cạnh lớp B, lấy từ **nhiều nhóm vết khác nhau**, kèm số đo bước 2 | nhìn → viết **luật 1 câu**, hoặc chọn **"không tách được → uncertain"** | luật nháp | ~10 phút / cặp |
| 4 | **Bài kiểm mù NỘI BỘ** (khuôn bài kiểm REF-011 + chấm tự động): 30–40 crop chuyên gia; **(1) tập kiểm khoá TRƯỚC khi Andy đặt luật** (seed, fold dành riêng) · (2) Andy không thấy nhãn chuyên gia trước khi nộp · (3) loại nhóm vết Andy đã xem (REF-011, bước 3) · (4) tiêu chí + KTC chốt trước; kết quả **PASS / FAIL / INCONCLUSIVE / UNRESOLVED** | làm bài theo luật mình đặt | điểm theo luật, theo lớp | ~20 phút |
| 5 | Mỗi luật một mã **`H-nn`**, truy được: phát hiện → giả thuyết → luật vN (thời điểm khoá) → tập kiểm (khoá trước) → kết quả → card. **PASS** → card nhãn `AUTOLINE_OPERATIONAL` + số kiểm · FAIL / INCONCLUSIVE / UNRESOLVED → `UNRESOLVED`; card **truy từng trường** tới bằng chứng, thiếu → `UNRESOLVED` (RPT-009 §5); sửa FID-007 / FID-014 theo kết quả | duyệt | card có nguồn từng trường | ~10 phút |
Tổng ~1–1,5 giờ của Andy, 2–3 lần ngồi.

## 4. Mức (light / important) trên ảnh
- Mức đã có định nghĩa đo được ở S1 (`HYDRO_SOURCE`). Thiếu là **cách đo**: đặt thước bề rộng sợi tham chiếu lên ảnh (FID-007 C4), đọc tỉ lệ.
- Bước 2 kiểm cách đo bằng dữ liệu: trên box chuyên gia, tỉ lệ đo được có tách light / important đúng như S1 không. Không tách → ghi `dung_ranh_gioi` / `khong_do_duoc` (FID-007 C5), không sửa S1. Kết quả này là **mức tương ứng** giữa cỡ đo được và mức chuyên gia gán — **không** dùng để kết luận chuyên gia gán sai (CONS-031).
- Sau này máy đo từ mask (CONS-028 F10).

## 5. Luật không được vi phạm
1. Không dùng model / GPT / Claude để **tạo** định nghĩa lớp; chỉ đo, dựng, chấm.
2. Không dùng anchor hay prompt thay định nghĩa; prompt chỉ truyền đạt chuẩn đã có.
3. Ảnh dùng ở trang ca khó **không** dùng lại ở bài kiểm mù; ảnh bài kiểm không làm anchor.
4. Không gọi nhãn của Andy là "chuyên gia"; trên LineVue chỉ có **bộ kiểm vận hành**, không tuyên bố "đúng chuẩn Hydro" (QĐ 62).
5. Kết quả trên Hydro **không** tự suy cho LineVue.
6. Lớp / mức ít vết độc lập (vd bent important: 1 vết) → **"chưa đủ bằng chứng"**, không lấy nhiều khung cùng vết làm đa dạng.
7. **(v1.1, QĐ 67) Chống hậu nghiệm hoá** — áp cho EXP-016, RPT-009, card, anchor, prompt, N1: (a) câu hỏi, phép đo, tiêu chí, luật kết luận **chốt trước** khi xem số · (b) kết quả ghi 1 trong 4 trạng thái `PRE_REGISTERED` / `EXPLORATORY` / `INSUFFICIENT_EVIDENCE` / `NOT_TESTED`; mẫu hình thấy sau khi xem số **chỉ** là `EXPLORATORY` → giả thuyết mới · (c) luật **máy** đặt từ train fold k để chấm fold k; luật **người** một lần chia (ca khó 4 fold, bài kiểm mù fold còn lại, bỏ nhóm vết Andy đã xem ở REF-011) · (d) không xem cả 5 fold rồi chọn ngưỡng đẹp và báo CV như độc lập · (e) mỗi lần mô tả / đặt luật / chấm trên fold Hydro ghi `scripts/so_nhin.py` (sổ `docs/records/SO_NHIN_FOLD.jsonl`, chuỗi sha chống sửa) và báo cáo ghi "đã nhìn N lần".
8. **(v1.2, QĐ 68) Nhãn chuyên gia Hydro ≠ định nghĩa lớp Hydro:** nhãn là mốc đối chiếu; thuộc tính / phân bố tìm thấy trong `HYDRO_DATA` **không** được gọi là tiêu chí Hydro chính thức; `AUTOLINE_OPERATIONAL` ≠ chuyên gia xác nhận.
9. **(v1.2, QĐ 68) "Cặp lớp" có 4 nghĩa, báo tách:** cùng nhóm vết · cùng khung · box chồng nhau (chỉ tả) · khó phân biệt bằng mắt (**chỉ** từ bài kiểm mù) — không suy nghĩa sau từ nghĩa trước.
10. **(v1.2, QĐ 68) Nhật ký tiếp xúc dữ liệu:** `scripts/so_nhin.py` ghi fold · tệp · loại nội dung (số liệu / ảnh / nhãn) · người · quyết định bị ảnh hưởng; đặt luật bắt buộc ghi quyết định. Xem tập kiểm trước khi khoá luật → **nhiễm thông tin**, tập đó không còn là tập kiểm mù. Đếm lượt nhìn là dấu vết kiểm toán, không tự xoá rò rỉ.

## 6. Người mới / AI dùng chuẩn này thế nào
Với một vùng cần gán: (1) so với **ảnh mẫu chuyên gia** của các lớp ứng viên · (2) áp **luật 1 câu** (nhãn `HYDRO_SOURCE` / `HYDRO_DATA` / `AUTOLINE_OPERATIONAL`) · (3) nếu rơi vào ô `UNRESOLVED` hoặc thiếu thông tin → **`uncertain`** kèm mã lý do (FID-007 D1b) · (4) đo mức bằng thước bề rộng sợi. Bài kiểm mù bước 4 cũng dùng được để đo người mới và GPT (N1) — nhưng sau khi Andy làm, tập đó **đã bị nhìn** đối với luật của Andy; mỗi lần dùng ghi `scripts/so_nhin.py`.

## Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v1.2 | 2026-11-01 | QĐ 68 (Andy #428 "ok" — CONS-032 §4 + rà REF-014 #427): (1) bỏ luật mẫu do Claude viết (tránh dẫn dắt) · (2) ví dụ `HYDRO_DATA` ghi rõ số LVL V2 chờ EXP-016 · (3) bước 1 cột tách · (4) bước 4 bài kiểm mù nội bộ 4 điều kiện + 4 kết quả · (5) bước 5 mã `H-nn` + chuỗi truy vết + card truy từng trường · (6) §4 mức tương ứng, §6 tập đã bị nhìn · (7) §5 sắp lại số + luật 8, 9, 10. **APPROVED** — Andy #429 "duyệt văn bản REF-014 v1.2" (bổ sung nguồn QĐ 68) |
| v1.1 | 2026-11-01 | QĐ 67 (Andy #425): §5 luật 7 chống hậu nghiệm hoá (5 khoá GPT + một lần chia cho luật người + sổ đếm lượt nhìn) |
| v1.0 | 2026-11-01 | Bản đầu theo QĐ 63 (Andy #401 "đồng ý. ghi vào báo cáo và hướng dẫn") |
