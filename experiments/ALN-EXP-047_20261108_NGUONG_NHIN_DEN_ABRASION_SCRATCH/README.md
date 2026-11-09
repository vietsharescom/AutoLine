# ALN-EXP-047 — Ngưỡng nhìn v0 cho 3 loại vết dễ lẫn: chấm đen / mốc · abrasion nhẹ (sáng mòn) · scratch nhỏ
ID: ALN-EXP-047 | Version: v0.5 | Status: DRAFT | Date: 2026-11-08
Truy vết: SRS-CS-004 · SRS-S1-004 · QĐ 170 (việc kế EXP-045 §4.2 mục 4) · QĐ 171 (REF-016 v1.1 §3.2b khung ngưỡng — "số đặt ở ALN-195") · QĐ 172 (ALN-197 vẽ lại thước, pilot trước) · [EXP-045](../ALN-EXP-045_20261107_F1_NGUYEN_NHAN_FP_FN_AUDIT/README.md) §4.1 F118 / F120 / F126 / F138 / F147 · §4.2 | Bước pipeline: 8 (Good enough? — chuẩn vẽ thước) · nối B1 chuẩn lớp (ALN-195)
Owner: Andy Phan | Author: Claude | Chạy: `python scripts/run_exp.py ALN-EXP-047 -- python experiments/ALN-EXP-047_20261108_NGUONG_NHIN_DEN_ABRASION_SCRATCH/ng.py --buoc <kiem_ke|do|trang|chon|kiem_q4>` | Phần nặng: `runs/ALN-EXP-047/` (ngoài git)
Dự án: AutoLine (project_id: autoline) | Train gộp nguồn? KHÔNG — không train | Chỉ số chính theo E10 (§13.1): **độ chính xác cân bằng (balanced accuracy) giữ-lại-1-video** của luật ngưỡng so với nhãn Andy "lỗi / không lỗi", theo từng loại
Stage: 0
Backlog: **ALN-215** (con của ALN-195) · 0 USD · không GPU · không gọi GPT · Andy gán bổ sung ~20–30 phút (ước V3)

## 1. Mục tiêu
**Vai trò sau QĐ 174:** **không còn là cổng** vẽ lại pilot (cổng = Class Card v0, [ALN-REF-017](../../docs/records/references/ALN-REF-017_20261108_CLASS_CARD_LINEVUE_V0.md)); chạy **song song**, số ngưỡng ĐẠT → REF-017 v0.2 / REF-016 §3.2b. Mẫu bổ sung chọn **ngoài** 23 ảnh pilot đang vẽ lại để không lẫn.

**Vì sao làm bây giờ:** QĐ 172 mở ALN-197 — Andy sắp vẽ lại thước pilot theo REF-016 v1.1. Nhưng REF-016 v1.1 §3.2b mới có **khung** ngưỡng ("dưới ngưỡng thì không phải lỗi"), **chưa có số**. Không có số → vẽ lại vẫn quyết bằng mắt từng chấm đen / vệt sáng / xước li ti → lặp lại đúng nguồn lệch EXP-045 đã chỉ ra (ghi chú `nho_duoi_nguong` 16 ô · `mold` 12 · `abrasion_nhe` 9 · `den_chua_dinh_nghia` 4). Andy (EXP-045 F118): *"tóm lại có ngưỡng cho abrasion và chấm đen và bề mặt thô"*; F138: *"khả năng detect model … rất nhỏ cũng làm được nhưng do định nghĩa chưa đúng"*.

**Câu hỏi:** với mỗi loại (1) **chấm đen / mốc** (vết tối), (2) **abrasion nhẹ / sáng mòn** (vết sáng), (3) **scratch nhỏ**, có luật số đo đơn giản (**chiều dài theo bề rộng sợi** + **độ tương phản so nền quanh vết**) tách được ô Andy gọi "lỗi" với ô Andy gọi "không lỗi" không? Nếu được → **ngưỡng v0** + ảnh mẫu hai bên ranh giới (Class Card v0) dùng khi vẽ lại pilot; nếu không → chỉ thẻ ảnh mẫu, không số.

**Nguyên tắc — QĐ 173 (Andy 08/11):** ngưỡng là **định nghĩa nhãn theo mắt người** (chuẩn 3 mức: lỗi rõ · không phải lỗi · `bat_dinh`), **nhưng bắt buộc đo mức máy phát hiện ổn định** và báo kèm; **máy hỗ trợ hết, người chỉ xem / duyệt / xác nhận** — box máy dưới ngưỡng **gắn cờ cảnh báo**, không bỏ (QĐ 119). Khả năng máy không dùng để định nghĩa lại lỗi.

**Nhánh D — crushed nhẹ ↔ long scratch nhỏ (thêm ở v0.3, GPT Q21):** đây là bài **phân lớp** giữa 2 loại lỗi, không phải ngưỡng có / không lỗi → chạy **tách riêng**, không trộn 3 nhánh trên. Dữ liệu V0 (ALN-176, Andy xem lại 05/11): crushed giữ — pilot 12 · L01 6; đổi long scratch — pilot 21 · L01 27 (**18 / 48**, dev); 2 crushed gold E3 **không dùng**. Đặc trưng (mô tả, chưa luật): **bề rộng sợi cục bộ** đo bằng lát cắt vuông góc trục sợi (`be_rong_soi.goc_soi` + `do_soi`) so 2 đoạn lân cận · lệch đường mép sợi · độ rõ / liên tục rãnh giữa sợi · cấu trúc sáng–tối hai bên. Mục tiêu nhánh D = Class Card crushed / long scratch + ca dễ nhầm; **không** chốt ngưỡng phân lớp (18 / 48 chỉ đủ thăm dò).

**Không làm:** không đổi detector / pipeline nháp · không gán lớp chi tiết (gouge / nick …) — đó là phần còn lại của ALN-195 · không đặt ngưỡng cho welded / bent (welded dọc **không** bị ngưỡng nhìn loại — lớp cần recall cao).

## 2. Kế hoạch + tiêu chí đạt (chốt TRƯỚC khi chạy — không sửa sau)
### 2.1 Dữ liệu nhãn — kiểm kê đã biết (V0, 08/11, nhãn EXP-045 sau sửa ghi chú)
| Loại (theo thẻ ghi chú / mã N) | có vết (lỗi) | không vết | bất định | số video |
|---|---|---|---|---|
| Chấm đen / mốc (`mold` · `den_chua_dinh_nghia` · `khe_bui` · `vet_doc_bien` · N01) | 8 | 23 | 2 | 13 |
| Sáng mòn (`abrasion_nhe` · `abrasion` · `phan_sang`) | 4 | 7 | 0 | 8 |
| Scratch nhỏ (`nho_duoi_nguong`) | **0** | 14 | 2 | 11 |
→ quá ít mẫu dương, **scratch nhỏ không có mẫu dương nào** (thẻ `nho_duoi_nguong` theo định nghĩa là "dưới ngưỡng"). Cần nguồn dương + lượt gán bổ sung (bước 3).

### 2.2 Chia tập — không rò sang thước kiểm
- **Tập chọn ngưỡng (dev):** ô / box trên ảnh **pilot** (bỏ P17 / P19) · **lô L01** · **ảnh kho chưa nhãn thuộc video được phép train** (lọc `leak_guard.preflight('train', …)`) — **không** E3, **không** Q4, **không** `_09` / `_14`.
- **Ô EXP-045 thuộc Q4 (nhóm C, E):** **không** dùng để chọn; chỉ kiểm **1 lần** ở bước `kiem_q4` (mô tả).
- **Nguồn dương bổ sung (ứng viên, kiểm ở bước 1):** nhãn lớp Andy 702 box (ALN-RPT-030 `danh_dau_andy_v3_20261107.csv` — có lớp abrasion 31, scratch) — **chỉ dùng phần thuộc tập dev** sau lọc rò; **không** dùng box người vẽ trên thước cũ làm mẫu dương để đặt ngưỡng (GPT 08/11: thước cũ thiếu chính các vết nhỏ → phân vị kích thước box người sẽ chép sai lệch cũ vào chuẩn mới) — chỉ báo mô tả.
- Mọi tách / bootstrap theo **video**.

### 2.3 Số đo trên mỗi box (hàm thuần, thử bằng test trước)
Vùng xét = box ∩ mask dải cáp; **nền quanh vết** = vành box giãn 0,5 sợi trừ box, ∩ mask dải cáp; kênh xám.
| Đặc trưng | Định nghĩa |
|---|---|
| `tuong_phan_toi` | (trung vị nền − phân vị 5 % trong box) / MAD nền |
| `tuong_phan_sang` | (phân vị 95 % trong box − trung vị nền) / MAD nền |
| `dai_soi` | đốm lớn nhất (điểm lệch nền > 3 MAD, cùng chiều tối / sáng của loại) chiếu lên **trục sợi θ** (`be_rong_soi.goc_soi`) ÷ bề rộng sợi (bảng EXP-044) |
| `rong_soi` | như trên, trục vuông góc sợi |
| `ti_le_dien_tich` | diện tích đốm / diện tích box |
| `do_sac_mep` *(mô tả)* | trung vị độ lớn gradient trên viền đốm ÷ MAD nền (Grok Q14: scratch có mép, abrasion lan, ít cạnh) |
| `huong_so_soi` *(mô tả)* | góc trục chính đốm so với trục sợi θ; kèm tỉ lệ dài / rộng (Grok Q14: chấm mốc tròn, ít hướng; scratch có hướng) |
Hai số đo *mô tả* **không** vào luật v0 — chỉ báo độ tách 2 nhóm; nếu tách rõ hơn 2 số đo chính → v0.2 của luật (README mới).
| `do_lien_tuc` *(mô tả)* | tỉ lệ chiều dài đốm có điểm lệch nền liên tục dọc trục sợi (GPT Q14: scratch đứt quãng vs mảng abrasion vs đốm rời) |
| `khoang_cach_bien` | khoảng cách tâm đốm tới mép dải cáp gần nhất ÷ bề rộng sợi; **nền vành lấy cùng phía biên** khi đốm trong dải biên 0,5 sợi (GPT Q22) |
Không đo được (mask / góc / sợi thiếu) → ghi lý do, loại khỏi mẫu số. **Phân tầng khi báo và khi chọn mẫu bổ sung (bước 3):** dải biên (≤ 0,5 sợi — chọn tay) / trong · loại cáp A / B / C · **điều kiện bề mặt** theo thẻ người (bình thường / oxy hoá–xỉn / rỗ / chưa xác định — GPT Q23).

### 2.4 Bước
1. **`kiem_ke`** — đếm ô / box mỗi loại × nhãn × nguồn × video **sau lọc rò**; lưu danh sách (sha).
2. **`do`** — tính §2.3 cho mọi ô / box trong kiểm kê.
3. **`trang`** — nếu loại nào có **< 20 dương hoặc < 20 âm** trong dev: chọn thêm box máy / GPT trên ảnh dev (seed 0, theo video) **quanh ranh giới tạm** (ô có `tuong_phan` và `dai_soi` gần trung vị hai nhóm) đến đủ 20 / 20 (tối đa 60 ô thêm cho 3 loại) → trang gán mù (như EXP-045: ảnh cắt + **4 góc xám** vùng xét; nút **lỗi · không lỗi · bất định** + loại đen / sáng / scratch) → Andy gán.
4. **`chon`** — mỗi loại, luật chính **`lỗi ⇔ dai_soi ≥ X và tuong_phan ≥ Y`** (luật chữ nhật — Grok / Claude D11 = A); **so sánh phụ khoá trước:** hồi quy logistic **2 biến** (cùng `dai_soi`, `tuong_phan`) đánh giá cùng cách — chỉ thay luật chữ nhật khi BA giữ-lại-1-video hơn **≥ 0,05** (Copilot D11 = B). Luật chữ nhật (tương phản tối cho đen, sáng cho abrasion, max(tối, sáng) cho scratch); X, Y quét trên lưới phân vị của dev; chọn theo **độ chính xác cân bằng (BA)**; ước BA **giữ-lại-1-video** (chọn X, Y trên các video còn lại, chấm video bỏ ra) + KTC 95 % bootstrap theo video. `bat_dinh` không tính.
5b. **`do_may`** (QĐ 173 — mức máy phát hiện ổn định): trên mọi ô / vết người gán **lỗi** (dev, theo loại): máy có box biểu diễn vết đó không, ở 2 mức — **thô** (dự đoán RF / GPT đã lưu, trước gate / top 7 / U2) và **cuối** (đầu ra pipeline hiện hành) — ghép 1–1 IoU 0,3 + ghép tâm (như EXP-046); báo **recall theo bậc `dai_soi` × `tuong_phan`** (lưới phân vị, mỗi bậc ghi tử / mẫu số + KTC 95 % bootstrap theo video); kèm điểm RF của box khớp. Kết quả = bảng "máy phát hiện ổn định từ cỡ nào" cho từng loại — **mô tả**, không đổi định nghĩa X, Y; **không tuyên bố mức ổn định ở bậc có < 10 vết** (GPT Q20). Giới hạn: vết người xác nhận hiện ít + thước cũ thiếu vết nhỏ → tính lại khi có thước pilot vẽ lại.
5. **`kiem_q4`** — áp X, Y đã khoá lên ô EXP-045 nhóm C / E (Q4) **1 lần**, báo BA (mô tả).
6. Đầu ra: **Class Card v0** = mỗi loại: X, Y + 3 ảnh mẫu "vừa trên ngưỡng" + 3 ảnh "vừa dưới ngưỡng" + ô sát ngưỡng → vẽ **`bat_dinh`** → đề xuất REF-016 v1.2 §3.2b (cần QĐ). **Ngưỡng ghi cả 2 đơn vị**: bề rộng sợi (chuẩn) và pixel theo loại cáp (A 69 · B 56 · C 44 px / sợi — chỉ đúng với độ phân giải đã đo; vd 0,5 sợi = 34,5 / 28 / 22 px). **20 / 20 = cỡ vòng phát triển**, mẫu chọn quanh ranh giới — không đại diện tỉ lệ thực, không phải nghiệm thu.

| ID | Tiêu chí | Ngưỡng (chọn tay — ghi rõ) | Đơn vị |
|---|---|---|---|
| N1 | Đủ mẫu dev | mỗi loại ≥ 20 dương **và** ≥ 20 âm, ≥ 5 video (sau bước 3); thiếu → loại đó INCONCLUSIVE, báo số | ô |
| N2 | Luật tách được | BA giữ-lại-1-video **≥ 0,75** | ô |
| N3 | Ổn định | KTC 95 % (bootstrap video) cận dưới **≥ 0,60**; X, Y giữa các lần giữ-lại-1-video không lệch quá 1 bậc lưới ở ≥ 2 / 3 lần | — |
| N4 | Kiểm Q4 (mô tả) | báo BA trên ô Q4; không dùng để sửa X, Y | ô |
| N5 | Nhất quán người | nếu T5 (EXP-045 gán lặp 10/11) có ô trùng → báo đồng thuận lỗi / không lỗi trên ô đó | ô |
Kết luận **theo từng loại**: **ĐẠT** = N1 + N2 + N3 → ngưỡng v0 có số · **DÙNG CÓ CỜ** = N1 đạt, BA 0,65–0,75 hoặc N3 không đạt → số + mở rộng vùng `bat_dinh` quanh ngưỡng · **INCONCLUSIVE** = N1 không đạt hoặc BA < 0,65 → **chỉ thẻ ảnh mẫu**, không số. Các mức 0,75 / 0,65 / 0,60 / 20 là **chọn tay** (chưa có số nền).

**Kiểm theo bài học LVL (ALN-REF-008 §11c.7 · AIMS E11):**
| Ô | Điền |
|---|---|
| Đơn vị đếm + luật vết nhỏ (BH-M1) | ô / box; không bỏ vết nhỏ (chính là đối tượng đo) |
| Cách ghép: tâm 1–1 + chỉ số E10; số phụ nếu có (BH-M2) | không ghép box — phân loại từng ô theo nhãn Andy |
| IoU + lý do theo cỡ box chuẩn (BH-M3) | không dùng IoU; cỡ đo theo **bề rộng sợi** (A 69 · B 56 · C 44 px) |
| Nguồn gốc thước (BH-M4) | nhãn Andy EXP-045 (1 người, sửa ghi chú, T5 chưa xong) · nhãn lớp Andy RPT-030 · nhãn bổ sung bước 3 (Andy, mù nguồn) |
| Luật kết luận 3 trạng thái + KTC (BH-M5) | §2.4 trên, theo từng loại |
| Chọn cấu hình trên tập nào; test đọc mấy lần (BH-M7 / M8) | chọn trên **dev** (pilot · L01 · kho được train); Q4 đọc **1 lần** |
| Giao nhau train ↔ kiểm theo video + vết (BH-D3 / M9) | `leak_guard` lọc dev; không E3 / Q4 / `_09` / `_14` |
| GPU dài (BH-P3) | không GPU |
| Số trích từ EXP khác (BH-R8, E14) | EXP-045 `ket_qua.json` + CSV `_sua1` · EXP-044 `soi_px.json` · RPT-030 `danh_dau_andy_v3_20261107.csv` |

**Giới hạn biết trước:** mẫu nhỏ, 1 người gán → ngưỡng là **v0**, xem lại khi có T5 + người thứ hai · ô EXP-045 là box máy (có thể lỏng) → đốm lớn nhất có thể không phải vết người nhìn; trang bước 3 dùng 4 góc xám để người gán xét đúng vùng · tương phản phụ thuộc phơi sáng ảnh / loại cáp → báo riêng theo cáp A / B / C nếu đủ mẫu · số đo hình ảnh đơn giản có thể **không đủ** cho ranh giới người (vd mốc vs deposit) — khi đó INCONCLUSIVE là kết quả đúng.

## 3. Cách chạy (dữ liệu + thẻ ALN-DS, model, config.yaml, seed)
- **Test trước** `tests/test_nguong_nhin.py` (đỏ trước khi code): (1) ảnh tổng hợp có đốm tối dài biết trước → `dai_soi`, `tuong_phan_toi` đúng (sai số ≤ 5 %); (2) xoay theo θ → `dai_soi` không đổi; (3) nền chỉ lấy trong mask; (4) luật chọn X, Y tìm đúng ranh giới trên dữ liệu tổng hợp tách được; (5) giữ-lại-1-video không để video bỏ ra vào bước chọn; (6) danh sách dev không chứa ảnh E3 / Q4 / `_09` / `_14` (qua `leak_guard`); (7) hàm thuần không đọc tệp.
- **Code:** `ng.py` dùng lại `be_rong_soi` (`goc_soi`, `soi_cho_anh`), mask dải cáp (EXP-019 / Q4 / L01), trang gán của EXP-045 (`f1.py _sinh_trang`, khung giữa 4 góc xám). Seed 0.
- Không đổi `configs/stage1_nhap.yaml`.

### Giới hạn gold E3
Không dùng E3 trong thí nghiệm này (`CUNG_VIDEO_KHAC_KHUNG` với pilot — QĐ 114 / CA-027).

## 4. Kết quả (số ghi mức V0–V3; hình chèn tại chỗ)
—
## 5. Kết luận: —
## 6. Đánh giá, bài học, vì sao không chọn phương án khác
—
## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.5 DRAFT | 2026-11-08 | Bản cuối trình duyệt (QĐ 174): không còn chặn ALN-197 — chạy song song; ngưỡng ĐẠT → Class Card v0.2 |
| v0.4 DRAFT | 2026-11-08 | **QĐ 173**: nguyên tắc đã quyết (theo người + đo mức máy + máy hỗ trợ hết, người review / verify) · thêm bước **`do_may`** — recall máy theo cỡ vết (thô · cuối) trên ô người xác nhận, KTC theo video, không tuyên bố bậc < 10 vết |
| v0.3 DRAFT | 2026-11-08 | Theo GPT lượt 3–4 (CONS-059 v0.6): nguyên tắc ngưỡng theo mắt người + chuẩn 3 mức (Q20, chờ Andy) · **nhánh D crushed nhẹ ↔ long scratch** (18 / 48 ALN-176, đặc trưng bề rộng sợi cục bộ theo lát cắt) · thêm `do_lien_tuc`, `khoang_cach_bien` (nền cùng phía biên) · phân tầng biên / trong · cáp · điều kiện bề mặt · ngưỡng ghi sợi + pixel · 20 / 20 = phát triển · welded không bị ngưỡng loại |
| v0.2 DRAFT | 2026-11-08 | Theo tư vấn CONS-058 (CONS-059 v0.4): bỏ box người thước cũ khỏi nguồn dương (GPT) · thêm `do_sac_mep`, `huong_so_soi` làm số đo mô tả (Grok Q14) · so sánh phụ logistic 2 biến khoá trước, ngưỡng thay ≥ 0,05 BA (Copilot) · chờ Andy duyệt README (QĐ 109) |
| v0.1 DRAFT | 2026-11-08 | Kế hoạch (Andy "viết ngay vào" — ngưỡng trước khi vẽ lại pilot): 3 loại · số đo dài theo sợi + tương phản so nền · kiểm kê nhãn sẵn có (scratch nhỏ 0 dương) · gán bổ sung quanh ranh giới ≤ 60 ô · chọn trên dev, BA giữ-lại-1-video · Q4 kiểm 1 lần · Class Card v0 → chờ Andy duyệt README (QĐ 109) |
