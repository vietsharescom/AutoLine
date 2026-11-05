# ALN-FID-009 — Stage 1: đưa nháp tự động (box + lớp + mask) vào CVAT cho người kiểm · nhật ký công người · ảnh gold ẩn · chọn lô active learning · round-trip
ID: ALN-FID-009 | Version: v0.2 | Status: APPROVED | Date: 2026-11-04
Truy vết: QĐ 119 (tự động gán nhãn cao nhất, người kiểm; thước đo công người / ảnh) · SRS-S1-004 · SRS-S1-005 · CONS-040 X8 · [ALN-CONS-044](../records/consultations/ALN-CONS-044_20261104_CONSULTATION_REPORT_TONG_HOP_STAGE0_KET_QUA_VA_VIEC_TIEP.md) v1.1 D6 / 0-F / D13.d · FID-000 v0.7 §3.15 N7 / N8 · FID-013 (gold) · CA-024 (CVAT mất góc xoay) | Bước pipeline: 9 (Stage 1)
Owner: Andy Phan | Author: Claude | Làm ở: `src/autoline/stage1.py` (mới) · `scripts/stage1_lo.py` (mới) · dùng lại `scripts/cvat_t11.py` (`doc_task`) · `autoline.classes` · `autoline.leak_guard`
Dự án: AutoLine (project_id: autoline) · Backlog **ALN-133**

<!-- Andy phiên 19: QĐ 119 "duyệt 0-B + 0-F" → "viết từng fid thử nghiệm theo trình tự ưu tiên" (thứ 5). DRAFT — code chỉ sau APPROVED. -->

> **v0.2 — QĐ 131 ([nguồn](../records/source/20261104_andy_aln_qd131_duyet_fid009_phan_a.md)): APPROVED chỉ cho PHẦN A** (§7.2: §3.1 chọn lô ngẫu nhiên phân tầng · §3.2 cấu hình khoá **tạm** U2 + top 7 + lọc dải cáp, lớp để trống `nhap`, không mask · §3.3 đẩy CVAT không gold ẩn · §3.4–§3.8 · T1–T7). **Phần B vẫn DRAFT** (lớp / mask theo lớp · gold ẩn · active learning) — chờ EXP-029 / 030 + gold đợt 2. Câu 5 = **bắt chọn lý do xoá**: CVAT không ghi được thuộc tính của box đã xoá → người **không xoá box**, mà chọn `loai_bo` (1 / 6 lý do) trên box; script tính là xoá. Box bị xoá thẳng vẫn tính xoá, lý do `khong_ghi`, ghi vi phạm. Câu 2 · 3 · 4 · 6 chưa quyết. Code: `src/autoline/stage1.py` · `tests/test_stage1.py`. **CVAT tiếng Anh** (Andy phiên 21 "cvat tiếng anh"): nhãn `draft` (box máy chưa lớp) · 7 lớp · `uncertain`; thuộc tính `box_id` · `source` · `tier` · `reject_reason` = `none` | `shadow` · `texture` · `dirt` · `gap` · `dark_line` · `background` (bóng · kết cấu · bẩn · khe · đường tối · nền) · **`duplicate`** (trùng / thừa trên vết đã có box — QĐ 132, từ lô sau L01). Nghiệm thu phần A: [ALN-RPT-020](../records/reports/ALN-RPT-020_20261104_NGHIEM_THU_FID009_PHAN_A/README.md) (Andy "đạt đi tiếp"). Nhãn lô L01 → bộ `stage1_L01` (train, QĐ 132). **QĐ 136 (phần B):** máy **luôn điền sẵn lớp top-1** (không để `draft`), kèm tin cậy; tin cậy thấp → cờ "kiểm kỹ"; engine lớp chọn ở EXP-029.

## 1. Mục tiêu (1–2 câu)
Một công cụ đưa **nháp máy đầy đủ** (box + lớp điền sẵn + mask + độ tin cậy + nguồn) vào CVAT để người **chỉ xác nhận / sửa**, và **ghi lại mọi thao tác + thời gian** để đo công người kiểm (thước mục tiêu QĐ 119) — đồng thời biến mỗi lần sửa thành dữ liệu học cho lô sau.

## 2. Phạm vi — làm / không làm
**Làm:** (1) chọn lô ảnh (active learning, loại ảnh gold / cụm gold / niêm phong) · (2) chạy nháp theo **cấu hình khoá** (nguồn tìm vùng · bộ lọc / xác minh · engine lớp theo lớp · mask theo lớp) · (3) đẩy vào CVAT kèm thuộc tính · (4) **cài ảnh gold ẩn** · (5) kéo kết quả + **so gốc ↔ cuối** → đếm thao tác · (6) nhật ký thời gian · (7) **round-trip** kiểm không mất dữ liệu · (8) xuất **mẫu âm / mẫu khó** cho vòng sau · (9) báo cáo lô theo FID-000 v0.7 N7 / N8.
**Không làm:** chọn model / ngưỡng (do EXP-029 / 030 / 032 + FID-010 quyết, FID này chỉ **đọc cấu hình khoá**) · train lại model (vòng Stage 2 / FID-011) · giao diện riêng ngoài CVAT · đo giờ tại Kinectrics (EXP-031 dùng công cụ này) · tự động chấp nhận L3 (chỉ bật khi FID-010 cho phép theo lớp).

## 3. Cách làm (đầu vào → xử lý → đầu ra)
**3.1 Chọn lô** — `stage1_lo.py chon --n N --seed S`
- Kho: ảnh LineVue chưa dùng (ALN-135 `con_lai` trừ E2 / E3 / cụm gold) · **guard FID-013** (gold E3 + cụm khung + `_09` / `_14` niêm phong) chặn trước.
- **Active learning:** điểm ưu tiên = độ **không chắc** của nháp (bộ xác minh gần 0,5 · lớp tin cậy thấp · nguồn bất đồng) + **đa dạng** (≤ k ảnh / lượt quay, cách ≥ 30 khung — luật cụm FID-013) → mỗi giờ người sửa cải thiện model nhiều nhất. Lô đầu (chưa có model ổn) = **ngẫu nhiên phân tầng theo lượt quay** để có số đo không lệch.
- Ra: `runs/STAGE1/lo_<id>/danh_sach.json` + sha (khoá).

**3.2 Chạy nháp** — đọc `configs/stage1_nhap.yaml` (**khoá, có sha**; nội dung do FID-010 / EXP quyết): nguồn tìm vùng (U2 / Hydro 1 / Hydro 7 / U5) · bộ lọc (vùng cáp · IoMin · top K · cổng mềm) · bộ xác minh + ngưỡng · engine lớp **theo lớp** + mức (L1 / L2 / L3) · kiểu prompt mask **theo lớp**. Mỗi box ghi:
```
{box_id, image_id, video_id, batch_id, bbox, obb?, nguon: "gpt_v23|hydro1|...", cau_hinh_sha,
 tang: "chac|nghi", xac_minh: {diem, ket_qua: defect|not_defect|uncertain},
 lop: {ai_class, ai_alternative_classes, ai_confidence, ky_thuat: "K1|K2|K3|...", muc: "L1|L2|L3|kiem_ky"},
 mask: {rle?, kieu_prompt?, muc} }
```
`not_defect` của bộ xác minh **không** tự xoá box nếu cấu hình chưa cho; và **không bao giờ** là nhãn âm (D13.d).

**3.3 Đẩy CVAT** — task mới / lô; box + lớp **điền sẵn** (L2: lớp đã chọn; `kiem_ky`: lớp đã chọn + cờ + thuộc tính `ung_vien_2`); thuộc tính: `nguon` · `tang` · `ai_confidence` · `muc` · `box_id`; mask (nếu lớp đạt) dạng polygon / RLE; **box xoay giữ `rotation`** (CA-024). Ảnh **gold ẩn** trộn vào lô, cùng giao diện (không đánh dấu), số lượng ~5–10 % lô, đăng ký `gold_registry` (không bao giờ train).

**3.4 Kéo kết quả + đếm thao tác** — `stage1_lo.py keo --lo <id>`: đọc annotation (tái dùng `doc_task`, **có `rotation`**), **so với gốc theo `box_id`**:
| Thao tác | Định nghĩa |
|---|---|
| giữ nguyên | box còn, IoU gốc ↔ cuối ≥ 0,95, lớp giữ |
| xoá | box gốc không còn → **mẫu âm** (kèm lý do nếu người chọn: bóng / kết cấu / bẩn / khe / đường tối / nền) |
| sửa hình | IoU gốc ↔ cuối < 0,95 |
| đổi lớp | lớp cuối ≠ `ai_class` → **mẫu khó phân lớp** |
| thêm | box cuối không có `box_id` → **vết máy sót** |
| sửa mask | mask cuối ≠ mask gốc (IoU < 0,9) |
| đánh `uncertain` | người gắn `bat_dinh` |

**3.5 Nhật ký thời gian** — xuất sự kiện CVAT (`/api/events`: `change:frame` · `send:working_time` · `draw` / `edit`) → **phút theo ảnh**, tách **active / idle** (khoảng lặng > 120 s = idle) · ghi `nguoi` (mã ẩn danh) + `phien`. `working_time` CVAT **không** được báo như giờ lao động (GPT vòng 1 dòng 179; E3: 117 phút đồng hồ vs 41 phút `working_time`).

**3.6 Round-trip** — trước khi giao lô: đẩy → kéo ngay (chưa sửa) → so: toạ độ (sai ≤ 0,5 px) · `rotation` · mask · class ID · `box_id` / `nguon` khớp **100 %**; lệch → dừng.

**3.7 Báo cáo lô** (FID-000 v0.7): % ảnh chấp nhận nguyên · thao tác / ảnh (từng loại) · phút active / ảnh · **lỗi lọt** (trên ảnh gold ẩn, theo lớp) · theo nguồn nháp · theo lớp · theo tầng chắc / nghi → `runs/STAGE1/lo_<id>/bao_cao.json` + `.md`.

**3.8 Dữ liệu cho vòng sau** — `mau_am.json` (box người xoá + lý do) · `mau_kho_lop.json` (lớp bị đổi) · `vet_sot.json` (box người thêm) · `nhan_da_kiem.json` (nhãn cuối — **chỉ phần này** vào train / giao khách).

## 4. Tiêu chí đạt (chốt TRƯỚC khi code nghiệm thu)
| # | Tiêu chí | Ngưỡng |
|---|---|---|
| T1 | Round-trip trên 1 lô thử (≥ 10 ảnh, có box xoay + mask) | 100 % khớp (toạ độ ≤ 0,5 px · rotation · class · box_id) |
| T2 | Đếm thao tác đúng trên **lô dựng sẵn** (script tự sửa: xoá k, thêm m, đổi lớp n, kéo p) | đếm đúng 100 % từng loại |
| T3 | Guard: ảnh gold / cụm gold / niêm phong **không** vào lô; ảnh gold ẩn đăng ký và **không** vào `nhan_da_kiem` train | test đỏ nếu lọt |
| T4 | `not_defect` của AI không xuất hiện trong `mau_am.json` (chỉ box người xoá) | 0 |
| T5 | Nhật ký thời gian tách active / idle, khớp tổng `working_time` CVAT ± 10 % trên lô thử | đạt |
| T6 | Cấu hình nháp đọc từ tệp khoá (sha ghi vào mọi box) — đổi cấu hình giữa lô bị phát hiện | đạt |
| T7 | Báo cáo lô đủ chỉ số N7 / N8 (FID-000 v0.7) | đạt |

## 5. Test / phép đo
- `tests/test_stage1.py` (viết **trước** code — AIMS §9): T2 so gốc ↔ cuối trên dữ liệu giả · T3 guard (canary ảnh E3 thật) · T4 · T6 · phá thử: xoá `rotation` khi đọc → T1 phải đỏ (bài học CA-024).
- Lô thử trên CVAT local (Andy ~10 phút) → T1 / T5 → ghi vào ALN-RPT nghiệm thu FID-009.
Bài học áp dụng: **CA-024** (rotation) · **CA-027 / QĐ 114** (cụm gold) · ALN-REF-008 BH-D3 (giao nhau) · GPT vòng 1 dòng 179 (working_time).

## 6. Rủi ro + câu hỏi cho Andy (khuyến nghị in đậm)
| Rủi ro | Xử lý |
|---|---|
| Người tin lớp / box điền sẵn (automation bias) | ảnh gold ẩn → lỗi lọt; vượt ngưỡng → FID-010 hạ mức lớp đó |
| Lô active learning lệch phân bố → số đo công người lạc quan / bi quan | lô **đo** (EXP-031) chọn ngẫu nhiên phân tầng; lô **học** chọn active learning — tách hai loại lô |
| CVAT phiên bản đổi API sự kiện | kiểm khi round-trip; ghi phiên bản CVAT vào báo cáo |
**Câu hỏi:**
1. **Mask chạy trước hay sau khi người duyệt box** (D13.g)? **Khuyến nghị: điền sẵn mask ngay cho lớp đã đạt EXP-030 (một lần sửa); lớp chưa đạt → không mask** — đúng QĐ 119 "máy điền sẵn mọi thứ".
2. Tỉ lệ **ảnh gold ẩn** / lô: **khuyến nghị 5–10 %** (lấy từ gold đợt 2, không dùng gold E3 đã lộ).
3. Lý do xoá: **khuyến nghị bắt người chọn 1 trong 6 lý do khi xoá** (thêm ~1–2 giây / box, nhưng cho mẫu âm có nhãn nguyên nhân).
4. Lô đầu Stage 1: **khuyến nghị ~20–30 ảnh, ngẫu nhiên phân tầng theo lượt quay chưa dùng**.

## 7. Tờ trình duyệt — tổng hợp (đọc phần này là đủ để quyết)

### 7.1. Việc gì, vì sao
Đây là **công cụ vận hành Stage 1**, không phải thí nghiệm: đưa nháp máy (box + lớp + mask) vào CVAT, người chỉ xác nhận / sửa, máy **đếm từng thao tác + phút người** (thước mục tiêu QĐ 119: công người / ảnh) và cài **ảnh gold ẩn** để đo lỗi lọt qua người (automation bias). Không có công cụ này thì không đo được "tự động hoá tiết kiệm bao nhiêu công" — mục đích dự án (QĐ 107) — và EXP-031 (Kinectrics đo giờ) không có gì để chạy.

### 7.2. Phụ thuộc — cái gì đã có, cái gì chưa
| Thành phần | Nguồn quyết | Trạng thái |
|---|---|---|
| Nguồn tìm vùng + bộ lọc box | EXP-027 / 032 | **Có đề xuất, chờ Andy:** nháp Stage 1 = U2 + top 7 + mask k = 8, GPT 1 lượt (EXP-032 v1.0 DONE: −29 % box phải xoá; "GPT lặp" không lặp lại) |
| Lớp điền sẵn theo lớp (L2 / kiểm kỹ / để trống) | **EXP-029** | chưa chạy (tờ trình §9) |
| Mask theo lớp | **EXP-030** | chưa chạy (tờ trình §9) |
| Thước công người N7 / lỗi lọt N8 | FID-000 (v0.9 APPROVED; N7 / N8 không đổi từ v0.7) | đặc tả có; code báo cáo lô làm trong FID này |
| Ảnh gold ẩn | gold đợt 2 | **chưa có** — gold E3 đã lộ (sổ đọc 6 lần, Andy vẽ); Q4 do Andy vẽ → không "ẩn" được với Andy, chỉ ẩn được với người kiểm khác (Kinectrics) |
| CVAT local · `cvat_t11.py doc_task` (giữ `rotation`, CA-024) | đã có | dùng lại |

→ **Đề xuất chia 2 phần** để không chờ nhau:
- **Phần A (làm ngay sau duyệt, không phụ thuộc EXP):** chọn lô + guard FID-013 · đẩy / kéo CVAT · **round-trip** · đếm thao tác theo `box_id` · nhật ký active / idle · báo cáo lô · xuất mẫu âm / mẫu khó. Nghiệm thu T1–T7 trên **lô dựng sẵn** (script tự sửa) + 1 lô thử ~10 ảnh trên CVAT local. Cấu hình nháp = tệp khoá **tạm** (U2 + top 7, lớp để trống, không mask).
- **Phần B (sau EXP-029 / 030 + Andy chọn nháp):** thay tệp cấu hình khoá → lớp L2 / kiểm kỹ + mask theo lớp; bật gold ẩn khi có gold đợt 2.

### 7.3. Chi phí · rủi ro
- **0 USD** (không gọi API ở phần A; nháp GPT ở lô thật tính theo lô, xin duyệt riêng) · Andy **~10 phút** lô thử (T1 / T5).
- **Rủi ro:** người tin nháp (automation bias) → cần gold ẩn — chưa có nguồn gold chưa lộ cho Andy; lô active learning làm lệch số đo → tách **lô đo** (ngẫu nhiên phân tầng, EXP-031) và **lô học** (active learning); CVAT đổi API sự kiện → kiểm ở round-trip.
- **Không thay đổi:** không train (Stage 2 / FID-011); không tự chấp nhận L3.

### 7.4. Andy cần quyết
| # | Câu | Khuyến nghị |
|---|---|---|
| 1 | Duyệt FID-009 — **phần A làm ngay**, phần B cắm cấu hình sau EXP-029 / 030 | **Duyệt, chia A / B** |
| 2 | Cấu hình nháp Stage 1 (từ EXP-032): U2 + top 7 + mask k = 8, GPT 1 lượt | **Đồng ý** (chờ từ phiên 20) |
| 3 | Mask điền sẵn ngay (lớp đạt EXP-030) hay sau khi người duyệt box (D13.g; = câu 5 EXP-030) | **Điền sẵn ngay cho lớp đạt**, lớp chưa đạt không mask |
| 4 | Gold ẩn 5–10 % lô, lấy từ **gold đợt 2** (chưa có) — lô đầu chạy **không gold ẩn** và ghi rõ | **Đồng ý**; gold đợt 2 → việc riêng |
| 5 | Bắt chọn 1 / 6 lý do khi xoá box (~1–2 giây / box) | **Có** |
| 6 | Lô đầu ~20–30 ảnh, ngẫu nhiên phân tầng theo lượt quay chưa dùng | **Có** |

### 7.5. Sau khi duyệt (phần A)
`tests/test_stage1.py` viết trước (T2 / T3 / T4 / T6 + phá thử bỏ `rotation`) → `src/autoline/stage1.py` + `scripts/stage1_lo.py` → lô dựng sẵn → lô thử CVAT ~10 ảnh (Andy ~10 phút) → báo cáo nghiệm thu ALN-RPT + sổ cái.

## 8. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.2 **APPROVED (phần A)** | 2026-11-04 | **QĐ 131** — Andy chọn "Duyệt câu 1" + câu 5 "Có, bắt chọn": phần A làm ngay, phần B DRAFT; lý do xoá = thuộc tính `loai_bo` (không xoá box). Test viết trước `tests/test_stage1.py` (20 test: T1 khứ hồi + phá thử rotation · T2 · T3 · T4 · T6 · nhật ký · báo cáo N7 / N8) → `src/autoline/stage1.py` |
| v0.1 + tờ trình | 2026-11-04 | Andy phiên 21 "viết trình kế hoạch các phần này" → thêm **§8 tờ trình duyệt**: bảng phụ thuộc (EXP-029 / 030 / 032 · gold ẩn chưa có nguồn) · đề xuất chia phần A (hạ tầng CVAT + đếm thao tác + round-trip, làm ngay) / phần B (cắm cấu hình lớp + mask sau EXP) · 6 câu quyết. FID-000 tham chiếu: v0.9 (N7 / N8 không đổi). §1–§6 chưa sửa |
| v0.1 | 2026-11-04 | DRAFT (QĐ 119 · CONS-044 D6 / 0-F; Andy "viết từng fid thử nghiệm theo trình tự ưu tiên") |
