# ALN-FID-001 — Chia gold Hydro: holdout khoá + 5-fold theo cụm chung khung + tập hiệu chỉnh + chống rò
ID: ALN-FID-001 | Version: v0.1 | Status: DRAFT | Date: 2026-10-29
Truy vết: SRS-CS-002, SRS-CS-003, SRS-CS-009, SRS-CS-010
Owner: Andy Phan | Author: Claude AutoLine | Làm ở: `src/autoline/split/hydro.py` (mới) + `tests/test_split_hydro.py` · đầu ra `projects/autoline/split/` + `projects/autoline/gold/holdout_hydro_lock.json`
> **QĐ 25 (2026-10-30, Andy Tin #183): BỎ holdout Hydro — phương án B; giữ holdout khách.** Mọi chỗ "holdout 20 %" / `holdout_hydro_lock.json` trong bản v0.1 dưới đây **hết hiệu lực**; v0.2 (ALN-025) viết lại: 5-fold theo cụm trên cả 193 nhóm + tệp khoá phép chia.
Dự án: AutoLine (project_id: autoline)
Đầu vào: ALN-FID-000 v0.4 APPROVED (§3.1 giao thức, §3.2 đơn vị, §3.12 chống rò) · ALN-EXP-010 v1.2 (114 cụm, R1–R4, kiểm rò 9 / 9) · QĐ 15 / 22 (B2 giữ holdout + 5-fold theo cụm) · ALN-CONS-005 / 008

## 1. Mục tiêu (1–2 câu)
Tạo **một tệp phân chia Hydro duy nhất, khoá sha256**, trước khi có bất kỳ model nào:
- **holdout** khoảng 20 % cụm, chấm một lần cuối dự án;
- **5-fold theo cụm** trên phần còn lại để phát triển, mỗi fold có tập hiệu chỉnh;
- **không rò** theo nhóm, khung hay cụm.

Mọi lệnh train và lệnh chấm sau này chỉ được đọc tệp này (SRS-CS-003).

## 2. Phạm vi — làm / không làm
**Làm:**
- đọc nhãn chuyên gia `cable_{1,2,3}.json`;
- dựng nhóm và cụm;
- chọn holdout, chia 5-fold, cắt tập hiệu chỉnh;
- gán khung sạch, áp vùng đệm ±15 khung;
- xuất manifest + tệp khoá holdout;
- test chống rò, test tái lập.

**Không làm:**
- chia LineVue (FID-002);
- code chấm điểm `score` (FID-005);
- sổ đếm lượt đọc holdout (thuộc `score` / FID-006, SRS-CS-009 — ở đây chỉ tạo tệp khoá);
- thu gọn khung (Hydro không thu gọn — QĐ 22 B1);
- train model.

## 3. Cách làm (đầu vào → xử lý → đầu ra; lệnh / model / cấu hình)
### 3.1 Đơn vị (theo FID-000 v0.4 §3.2)
- **Nhóm** = (cáp, `anomaly_id`): gộp mặt A / B và mọi lượt; **không bao giờ cắt** một nhóm.
- **Cụm** = thành phần liên thông của các nhóm **có chung ≥ 1 khung**. EXP-010: 114 cụm, cụm lớn nhất 9 nhóm, 74 nhóm đứng riêng. Cụm là **đơn vị gán** vào holdout / fold.
- **Khung có box**: 2.639. **Khung sạch**: 2.159 (EXP-010 v1.2).

### 3.2 Chọn holdout (khoá trước — SRS-CS-009, QĐ 22 B2)
- Lấy ngẫu nhiên các cụm với xác suất 0,20. Tìm 5.000 lần (seed `20261029`), chọn lần có điểm phạt nhỏ nhất. Điểm phạt = Σ_lớp |tỉ lệ nhóm của lớp vào holdout − 0,20| + 3 × |tỉ lệ nhóm vào holdout − 0,20| + 5 × số lớp có 0 nhóm trong holdout. Cùng luật với EXP-010.
- Ràng buộc: **mỗi lớp có ≥ 2 nhóm** trong holdout, và **mỗi lớp còn ≥ 10 nhóm** ở phần phát triển.
- Mốc thử từ EXP-010 (V0, thử khô, không phải kết quả FID): 39 nhóm / 878 box; bent 3 · broken 7 · crushed 6 · deposit 7 · long scratch 6 · spaced 16 · welded 3.
- Holdout **chỉ báo số tổng** (FID-000 §3.1; EXP-010 R3).

### 3.3 Chia 5-fold phần phát triển (QĐ 15 / 22)
- Các cụm còn lại được gán vào 5 fold bằng thuật toán tham lam, cân theo lớp: xếp cụm từ lớn đến nhỏ, mỗi cụm vào fold đang thiếu nhất theo các lớp của cụm đó. Chạy 1.000 thứ tự trộn (seed cố định), chọn cách chia có **tổng số nhóm nhỏ nhất theo lớp qua các fold** lớn nhất; nếu bằng nhau, chọn cách có số nhóm giữa các fold lệch ít nhất.
- **Mỗi nhóm thuộc phần chấm của đúng một fold.**

### 3.4 Tập hiệu chỉnh trong mỗi fold (FID-000 §3.1 · §3.4)
- Với fold chấm k, **tập hiệu chỉnh = fold (k + 1) mod 5**; **train = 3 fold còn lại**.
- Tập hiệu chỉnh dùng để chọn cấu hình, checkpoint, **ngưỡng confidence**. Không dùng phần chấm k hay holdout để chọn bất cứ thứ gì.

### 3.5 Khung sạch và vùng đệm ±15 khung (Andy tin #118; CT-018 xem lại sau)
- **Khung sạch nhận vai trò của nhóm gần nhất cùng video** (tính theo khoảng cách số khung). Hoà thì lấy nhóm có số khung nhỏ hơn.
- **Vùng đệm:** với mỗi vai trò "chấm" / "hiệu chỉnh" / "holdout", mọi khung **train** (cả khung có box lẫn khung sạch) nằm trong **±15 khung cùng video** quanh khung của nhóm thuộc vai trò đó bị đánh dấu `drop` cho fold đó. Không xoá khỏi dữ liệu, chỉ không đưa vào train.
- **Holdout áp vùng đệm cho mọi fold.**

### 3.6 Đầu ra
| Tệp | Nội dung |
|---|---|
| `projects/autoline/split/hydro_split_v1.csv` | mỗi khung 1 dòng: `tep` · `video` · `khung` · `nhom` (danh sách, rỗng nếu sạch) · `cum` · `holdout` (0 / 1) · `vai_tro_f1` … `vai_tro_f5` ∈ {train, hieu_chinh, cham, drop, holdout} |
| `projects/autoline/split/hydro_split_v1.json` | tham số (seed, 0,20, ±15, số lần tìm) · số nhóm / cặp / box theo lớp × vai trò × fold · số box train bị `drop` theo fold · kết quả 4 kiểm rò · phiên bản FID-001 · sha256 nhãn nguồn |
| `projects/autoline/gold/holdout_hydro_lock.json` | danh sách nhóm + khung holdout · **sha256 của danh sách** · sha256 nhãn nguồn · ngày khoá · "chưa đọc lần nào" (sổ lượt đọc do `score` ghi — FID-005 / 006) |
- Lệnh chạy: `python -m autoline.split.hydro --config configs/projects/autoline.project.yaml` (đường dẫn dữ liệu đọc từ cấu hình dự án — QĐ 7).
- **Bất biến:** chạy lại cùng seed và cùng nhãn phải ra **cùng sha256**. Đổi tham số → `hydro_split_v2` + phiên bản FID mới; không ghi đè v1.

### 3.7 Kiểm rò bằng code (FID-000 §3.12) — chạy ngay sau khi chia, thất bại thì không ghi tệp
1. **Nhóm:** không `group_id` nào có mặt ở hai vai trò khác nhau trong cùng fold (và holdout tách khỏi mọi fold).
2. **Khung:** không khung nào chứa box của nhóm train và nhóm chấm / hiệu chỉnh / holdout trong cùng fold.
3. **Cụm:** không cụm nào bị tách.
4. **Vùng đệm:** không khung train nào nằm trong ±15 khung cùng video quanh nhóm chấm / hiệu chỉnh / holdout.
5. **Đủ:** mọi nhóm xuất hiện đúng 1 lần ở holdout **hoặc** đúng 1 lần ở phần chấm của một fold.

## 4. Tiêu chí đạt (chốt TRƯỚC khi chạy; số + đơn vị đếm)
FID-001 DONE khi:
1. Andy duyệt §3.2–§3.5 (tỉ lệ holdout, ràng buộc lớp, tập hiệu chỉnh, luật khung sạch).
2. Code qua toàn bộ test §5.
3. Chạy thật trên Hydro (`data/raw/cableinspect_ad`) ra manifest với **5 / 5 kiểm rò PASS** (V0).
4. Tệp khoá holdout có sha256; chạy lại ra cùng sha256.
5. README ngắn trong `projects/autoline/split/` ghi số nhóm / cặp / box theo lớp × vai trò × fold, và số box train bị `drop`.

## 5. Test / phép đo (test nào, phá thử nào, ghi kết quả vào ALN-RECORD nào)
`tests/test_split_hydro.py`, dữ liệu dựng tay + chạy trên nhãn thật:
- **Cụm:** 3 nhóm, A và B chung 1 khung, C riêng → 2 cụm {A, B}, {C}.
- **Không cắt nhóm:** nhóm có ở 3 lượt / 2 mặt → mọi khung của nó cùng vai trò.
- **Kiểm rò phá thử:** cố ý đặt 1 khung chung vào 2 vai trò → hàm kiểm báo lỗi và **không ghi** tệp.
- **Vùng đệm:** khung train cách nhóm chấm 15 khung → `drop`; 16 khung → giữ.
- **Khung sạch:** cách nhóm X 5 khung, nhóm Y 20 khung (cùng video) → nhận vai trò của X.
- **Tập hiệu chỉnh:** fold chấm 5 → hiệu chỉnh = fold 1.
- **Tái lập:** chạy 2 lần cùng seed → cùng sha256; đổi seed → sha256 khác.
- **Ràng buộc lớp:** holdout mỗi lớp ≥ 2 nhóm; phần phát triển mỗi lớp ≥ 10 nhóm (nhãn thật).
- **Khoá:** sửa 1 dòng trong danh sách holdout → kiểm sha256 báo lệch.
- **Nhãn thật:** 193 nhóm · 114 cụm · 2.639 khung có box · 2.159 khung sạch (khớp EXP-010 v1.2) · 5 / 5 kiểm rò PASS.

## 6. Rủi ro + câu hỏi cho Andy (khuyến nghị in đậm)
1. **Holdout 20 % cụm, mỗi lớp ≥ 2 nhóm trong holdout và ≥ 10 nhóm ở phần phát triển — đồng ý?** (**khuyến nghị: đồng ý**; holdout chỉ báo số tổng.)
2. **Tập hiệu chỉnh = fold kế tiếp (train 3 fold / hiệu chỉnh 1 / chấm 1) — đồng ý?** (**khuyến nghị: đồng ý**; cách khác là cắt 10–15 % cụm từ phần train, nhưng làm số nhóm lớp hiếm trong mỗi phần nhỏ hơn nữa.)
3. **Khung sạch nhận vai trò của nhóm gần nhất cùng video — đồng ý?** (**khuyến nghị: đồng ý**; khung sạch ở rất xa mọi nhóm vẫn có vai trò, nên mẫu âm không bị mất.)
4. Rủi ro: lớp hiếm (bent 15, welded 17) → holdout 2–3 nhóm, phần chấm mỗi fold 2–3 nhóm; số theo lớp sẽ INCONCLUSIVE (đúng theo FID-000 §3.7).
5. Rủi ro: vùng đệm ±15 khung tốn khoảng 200–250 box train / fold (EXP-010); xem lại ở CT-018.
6. Rủi ro: holdout bị "nhìn thấy" sớm → **chọn và khoá ngay trong FID-001**, trước mọi model; không ai xem kết quả trên holdout cho tới khi bàn giao.

Bài học áp dụng: `ALN-REF-008 BH-D3 / BH-M9` (giao nhau theo video + vết = 0, kiểm bằng code) · `BH-M7 / M8` (chọn trên tập hiệu chỉnh, holdout một lần) · `BH-TOP1` (khoá trước, không đổi giữa chừng) · EXP-010 R1–R4.

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.1 | 2026-10-29 | Bản đầu (sau QĐ 23 duyệt FID-000 v0.4; Andy tin #145): holdout 20 % cụm khoá trước · 5-fold theo cụm · tập hiệu chỉnh = fold kế tiếp · khung sạch theo nhóm gần nhất · vùng đệm ±15 · 5 kiểm rò · manifest bất biến + tệp khoá |
