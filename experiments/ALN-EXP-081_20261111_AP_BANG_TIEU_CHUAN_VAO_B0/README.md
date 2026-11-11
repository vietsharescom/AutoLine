# ALN-EXP-081 — Áp bảng đặc tính kỹ thuật vào đầu ra B0: gợi ý lớp · cờ · gom vùng cùng lớp (không xoá box)
ID: ALN-EXP-081 | Version: v0.1 | Status: APPROVED — QĐ 239 (Andy "viết ngay làm cho tôi thấy ngay") · ĐÃ CHẠY 11/11 · README viết ngay sau | Date: 2026-11-11
Truy vết: SRS-CS-004 · SRS-S1-004 · QĐ 109 (ngoại lệ QĐ 239) / 161 / 192 / 201 / 238 · CA-044 · [EXP-079](../ALN-EXP-079_20261111_AP_DAC_TINH_KIEM_BOX_B0/README.md) · bảng [tieu_chuan_ky_thuat.yaml](../../configs/tieu_chuan_ky_thuat.yaml) | Bước pipeline: 8 (ô 5)
Owner: Andy Phan | Author: Claude | Code: [ap_tieu_chuan.py](ap_tieu_chuan.py) | Phần nặng: `runs/ALN-EXP-081/` (run `v1`)
Loại: hậu xử lý offline trên B0 có sẵn | Train? KHÔNG · GPT gọi mới? KHÔNG · E3? KHÔNG · 0 USD · không đổi `stage1_nhap.yaml`
⚠️ Chạy trước, README sau (QĐ 239). Cây quyết định §2 là Claude sắp xếp **trước** khi chạy, không sửa sau khi xem số.

## 1. Mục đích
Andy: *"tại sao tôi nói áp dụng đặc tính kỹ thuật vào mà cứ lần quần hoài?"* (CA-044). Thí nghiệm áp **đúng các dòng có số** trong bảng tiêu chuẩn vào box cuối của B0, làm đúng việc bảng ghi (gợi ý lớp / cờ / gom vùng), và **không xoá box nào**.
**Gỡ lỗi nào trên B0:** (1) công gán lớp (L01: 5,8 thao tác / ảnh, phần công lớn nhất) · (2) box rác cần người xem · (3) vết dày đặc bị vỡ thành nhiều box.

## 2. Luật — mỗi số đọc từ một mã dòng (code kiểm chữ có trong dòng, lệch thì DỪNG)
| Bước | Dòng bảng | Luật áp lên box B0 | Hành động |
|---|---|---|---|
| 1 | T2-S15 | Không có vết lệch ≥ 0,30 so với nền dài ≥ 0,15 sợi | cờ `khong_thay_vet`, không gợi ý lớp |
| 2 | T2-G12 + T2-01 / T2-B1 | dài / rộng ≥ 3,5 → **scratch**; nếu ngang < 0,25 hoặc dài < 1 sợi thì thêm cờ `sat_nguong` | gợi ý lớp |
| 3 | T2-S16 + T2-03 | Vết tối ≥ 0,014 sợi² và ngang ≥ 0,35 sợi → **deposit**; vùng chồng lấn 0,01–0,03: ΔL* ≤ −35 và C* ≤ 6 → deposit · C* ≥ 10 → cờ `moc_bui` · còn lại → cờ `xem_deposit_moc` | gợi ý lớp / cờ |
| 4 | T2-S16 | Vết tối < 0,014 sợi² và C* ≥ 10 | cờ `moc_bui` |
| 5 | T2-G12 | dài ≤ 1,5 sợi (box gọn) | **crushed** + cờ `xem_crushed` |
| 6 | T2-01 / T2-B1 | Còn lại: đủ cỡ → scratch, không đủ → cờ `sat_nguong` | gợi ý lớp / cờ |
| Sau | T2-G4 | ≥ 3 box **cùng lớp gợi ý**, khe ≤ 0,5 sợi → gom thành 1 box vùng | gom (biến thể riêng) |
Phần Claude tự chọn: thứ tự các bước; "dài ≥ 0,15 sợi" đo bằng cạnh dài của thành phần vết. T2-G11 vỏ bao không áp vì đã đo trước đó: 0 box nằm ngoài vỏ bao ([vo_bao.json](../../docs/records/references/ALN-REF-018/vo_bao.json)).
**Đường cơ sở để so:** "máy đoán mọi box = scratch" (LineVue phần lớn là scratch).

## 3. Dữ liệu
pilot T11 23 ảnh OOF, 2 seed (GT có lớp, gồm 52 box trúng crushed) · L01 10 ảnh (GPT + RF; nhãn do người sửa từ nháp, nghiêng theo máy) · E2 10 ảnh (chỉ RF, không GPT). Lớp gốc của GT: long scratch → scratch.

## 4. Kết quả (V0 — [ket_qua.json](ket_qua.json))
![so sánh](figs/so_sanh.png)
| Bộ | Box trúng vết | Lớp đúng: **theo bảng** · đoán mọi box = scratch | Gán lớp / ảnh: người gán hết · đoán scratch · **theo bảng** | F1 @0,3: B0 → + vùng cùng lớp | R @0,3: B0 → + vùng |
|---|---|---|---|---|---|
| pilot | 131 | **0,65** · 0,48 | 2,85 · 1,48 · **1,00** | 0,41 → 0,41 | 0,55 → 0,55 |
| L01 | 51 | **0,78** · 0,88 | 5,10 · 0,60 · **1,10** | 0,83 → **0,71** | 0,85 → **0,68** |
| E2 | 21 | **0,57** · 1,00 | 2,10 · 0,00 · **0,90** | 0,36 → 0,36 | 0,37 → 0,37 |

**Cờ — tỉ lệ box bị cờ là box rác thật:**
| Cờ (dòng) | pilot | L01 | E2 |
|---|---|---|---|
| `khong_thay_vet` (T2-S15) | **17 / 17 = 100 %** | 0 box | 0 box |
| `moc_bui` (T2-S16) | **13 / 14 = 93 %** | 0 / 2 | 0 / 1 |
| `xem_deposit_moc` (T2-S16) | 3 / 3 | — | — |
| `xem_crushed` (T2-G12) | 11 / 33 = 33 % | 5 / 14 | 3 / 7 |
| `sat_nguong` (T2-B1) | 8 / 30 = 27 % | 0 / 9 | 2 / 2 |
Nhầm lớp chính: pilot crushed → scratch 24 · crushed → deposit 8 · L01 / E2 scratch → crushed 9 · scratch → deposit 7.

![ảnh](figs/anh.png)

### 4b. Chỉ số TP / FP / FN · P / R / F1 (Andy hỏi, phiên 36 — [chi_so.json](chi_so.json); pilot = trung bình 2 seed / lượt)
**(a) Box B0, không xét lớp (IoU 0,3; box trong vùng bất định bỏ qua):**
| Bộ | TP | FP | FN | P | R | F1 |
|---|---|---|---|---|---|---|
| pilot | 41,5 | 85,5 | 34,5 | 0,33 | 0,55 | 0,41 |
| L01 | 51 | 12 | 9 | 0,81 | 0,85 | 0,83 |
| E2 | 10 | 19 | 17 | 0,35 | 0,37 | 0,36 |
**(b) Lớp gợi ý** (chỉ box trúng vết) — theo bảng ‖ đoán mọi box = scratch:
| Bộ | Lớp | TP · FP · FN theo bảng | P · R · **F1** theo bảng | P · R · **F1** mọi box = scratch |
|---|---|---|---|---|
| pilot | scratch | 29,5 · 16 · 2 | 0,65 · 0,94 · **0,77** | 0,48 · 1,00 · **0,65** |
| pilot | crushed | 10 · 1 · 16 | 0,91 · 0,38 · **0,54** | 0 · 0 · **0** |
| pilot | deposit | 3 · 5,5 · 4 | 0,35 · 0,43 · **0,39** | 0 · 0 · **0** |
| L01 | scratch | 36 · 1 · 9 | 0,97 · 0,80 · **0,88** | 0,88 · 1,00 · **0,94** |
| L01 | crushed | 4 · 5 · 2 | 0,44 · 0,67 · **0,53** | 0 · 0 · **0** |
| L01 | deposit | 0 · 3 · 0 | 0 · — · **0** | — |
| E2 | scratch | 12 · 0 · 9 | 1,00 · 0,57 · **0,73** | 1,00 · 1,00 · **1,00** |
| E2 | crushed / deposit | 0 · 4 · 0 / 0 · 4 · 0 | 0 | — |
**(c) Cờ = máy bắt box rác** (rác = box không trúng vết nào kể cả theo tâm):
| Cờ | pilot TP · FP · FN → P · R · F1 | L01 | E2 |
|---|---|---|---|
| không thấy vết (T2-S15) | 8,5 · 0 · 56,5 → **1,00 · 0,13 · 0,23** | không bật | không bật |
| mốc / bụi (T2-S16) | 6,5 · 0,5 · 58,5 → **0,93 · 0,10 · 0,18** | 0 · 2 · 12 → 0 | 0 · 1 · 16 → 0 |
| **2 cờ gộp** | 15 · 0,5 · 50 → **0,97 · 0,23 · 0,37** | 0 · 2 · 12 → 0 | 0 · 1 · 16 → 0 |
| xem crushed (T2-G12) | 5,5 · 11 · 59,5 → 0,33 · 0,08 · 0,14 | 0,36 · 0,42 · 0,39 | 0,43 · 0,19 · 0,26 |
| sát ngưỡng (T2-B1) | 4 · 11 · 61 → 0,27 · 0,06 · 0,10 | 0 | 1,00 · 0,13 · 0,22 |
⚠️ §4 bảng cờ trên đếm cộng 2 seed pilot (17 / 17, 13 / 14); tính theo 1 lượt là 8,5 / 8,5 và 6,5 / 7, tỉ lệ không đổi.

## 5. Kết luận
1. **Gợi ý lớp theo bảng chỉ thắng đường cơ sở ở pilot** (0,65 so với 0,48, vì pilot có nhiều crushed). Ở L01 và E2, gần như toàn scratch, nên luật bảng **thua** "đoán mọi box = scratch" (0,78 < 0,88 · 0,57 < 1,00). Nguyên nhân: luật box gọn → crushed (T2-G12) và vết tối → deposit (T2-S16 / T2-03) gắn nhầm lớp cho scratch ngắn hoặc tối.
2. **Hai cờ có giá trị thật trên pilot:** `khong_thay_vet` (T2-S15) trúng 17 / 17 box rác, `moc_bui` (T2-S16) trúng 13 / 14. Trên L01 / E2 hai cờ này hầu như không bật, nên chưa kiểm được ở đó.
3. **Gom vùng cùng lớp (T2-G4) gây hại ở L01:** R 0,85 → 0,68, thao tác 2,1 → 3,1. Pilot / E2 gần như không đổi. **Không dùng.**
4. Các ngưỡng chọn lớp trong bảng được đo **trong box chuyên gia** (vết ↔ nền), chưa được đo để **tách lớp này với lớp kia trên box máy**. Áp nguyên văn thì tách scratch ↔ crushed ↔ deposit chưa đủ tốt.

**Đề xuất việc kế:** giữ 2 cờ `khong_thay_vet` + `moc_bui` (đưa box bị cờ xuống cuối danh sách, không xoá), kiểm thêm trên bộ có nhiều box rác. Gợi ý lớp: mặc định scratch, chỉ đổi sang crushed / deposit khi đặc trưng tách lớp đạt ngưỡng đo trên box máy.
**Giới hạn:** chạy trước README · số lượng nhỏ (E2 21 box, L01 51 box) · nhãn L01 nghiêng theo máy · thao tác gán lớp là ước tính của máy · pilot là bộ đã dùng nhiều lần.

## 6. Lịch sử
| Phiên bản | Ngày | Thay đổi |
|---|---|---|
| v0.1 | 2026-11-11 | QĐ 239 — chạy trước, README + kết quả viết ngay sau |
