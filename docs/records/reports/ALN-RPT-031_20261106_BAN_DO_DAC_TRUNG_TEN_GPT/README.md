# ALN-RPT-031 — Bản đồ đặc trưng từng nhóm tên GPT (LineVue + Hydro): mỗi tên GPT "nghĩa là" vết thế nào · khác nhau ra sao
ID: ALN-RPT-031 | Version: v1.0 | Status: DONE | Date: 2026-11-06
Truy vết: SRS-CS-001 (khai báo lớp) · SRS-CS-004 (VLM tìm vùng) · [ALN-RPT-030](../ALN-RPT-030_20261106_BANG_QUAN_SAT_TEN_GPT/README.md) (nhóm + ảnh) · [ALN-EXP-040](../../../../experiments/ALN-EXP-040_20261106_BAN_DO_DINH_NGHIA_LOI/README.md) (đặc điểm đã đo, QĐ 158) · [ALN-RPT-029](../ALN-RPT-029_20261106_KE_HOACH_BO_TRAIN_CHUAN_V1/README.md) (B1) · bước pipeline 2 · J01
Owner: Andy Phan | Author: Claude AutoLine | Project: AutoLine (`project_id: autoline`)

Yêu cầu Andy (phiên 25, nguyên văn): *"file này đã gom tập trung các nhóm cùng lỗi mà gpt detect ra … ví dụ nhóm đầu tiên là scratch claude phân tích tất cả ảnh của nhóm này lấy đặc trưng của nó. và tương tự cho các nhóm khác. ví dụ abrasion surface abrasion của cả linevue và hydro … phân tích xem có gì khác biệt với scratch … sẽ tạo ra bản đồ đặc trưng cho từng defect do chính thuật toán gpt làm. tương tự làm vậy với rf detr"*.

## 1. Cách làm (0 USD)
- Nhóm = 8 nhóm tên GPT của RPT-030 (gom theo chữ trong tên). Box: GPT-LineVue 414 (bỏ 24 box video `_09`) · GPT-Hydro 264 (nhóm < 5 box không phân tích: scratch Hydro 2, dent Hydro 1).
- Đặc điểm mỗi box = số đo đã có ở EXP-040 (`runs/ALN-EXP-040/do.json`): bề rộng · dài · tỉ lệ dài / rộng · sáng / tối so vành quanh box · độ nhám · mật độ cạnh · bão hoà màu so vành.
- "Khác nhau" giữa 2 nhóm = **Cohen d** (chênh trung bình / độ lệch chuẩn gộp; |d| ≥ 0,8 = khác rõ, 0,5 = vừa, < 0,3 = gần như không); cỡ dùng log.
- **Giống hình** = cos giữa tâm DINOv2 của 2 nhóm (1 = giống hệt).
- Ảnh điển hình = 8 box gần tâm DINOv2 của nhóm.
- **Lưu ý đọc số:** "sáng / tối so vành" và "bão hoà" bị nhiễu khi box to ôm cả cáp — vành dính **nền** (Hydro: nền xanh) → hai số này khi đó đo "box phủ hết bề ngang cáp", không đo bề mặt vết (đính chính EXP-040 §6).
- Đây là **hành vi GPT** (ảnh → tên), không phải bên trong GPT (model đóng — EXP-040 §1).

## 2. Chân dung từng nhóm tên GPT
![Ảnh điển hình](figs/h3_dien_hinh.png)

| Nhóm tên GPT | Bộ | Box | Rộng × dài TV (px) | Dài / rộng | Hình nhiều nhất | Nhìn ảnh (V1) | Chuyên gia tại box (Hydro) |
|---|---|---|---|---|---|---|---|
| **scratch** | LineVue | 165 | **19 × 128** | **5,4** | dài mảnh 65 % | vạch sáng **rất mảnh** chạy dọc rãnh giữa sợi | — |
| **gouge** | LineVue | 68 | 33 × 131 | 3,5 | gọn 43 % | vạch / khía ngắn hơi rộng, có chỗ lõm sáng | — |
| **scrape** | LineVue | 78 | 29 × 93 | 3,4 | gọn 40 % | vết cào ngắn, **nhiều nét song song**, sần | — |
| dent / crush | LineVue | 5 | 25 × 48 | 2,5 | ngắn nhỏ | chỗ lõm ngắn, chấm sáng | — |
| hư sợi | LineVue | 14 | 39 × 158 | 3,1 | gọn | khía / mảnh bong nhỏ | — |
| **abrasion** | LineVue | 68 | **84 × 357** | 3,7 | to dày 56 % | box to ôm **đoạn sợi**, nhiều box sát **kẹp / bu-lông** | — |
| ăn mòn / bẩn | LineVue | 11 | 96 × 445 | 3,5 | to dày 91 % | box dài ôm cả cáp gần kẹp; băng đen (*tape*) | — |
| **abrasion** | Hydro | 52 | **121 × 439** | 3,8 | to dày 98 % | box ôm **cả bề ngang cáp**, vùng trầy / mờ rộng | deposit 20 · không trúng 11 |
| **gouge** | Hydro | 42 | 43 × 147 | 2,3 | to dày 38 % | **lỗ / khe tối sắc cạnh** giữa sợi | không trúng 18 · crushed 9 |
| **hư sợi** | Hydro | 122 | 74 × 156 | 2,1 | to dày 60 % | **sợi đứt / bong / chảy** rõ | broken 31 · welded 22 |
| ăn mòn / bẩn | Hydro | 7 | 133 × 419 | 2,8 | to dày | **mảng vàng cam** bám trên sợi | deposit 6 |
| khác | Hydro | 38 | 114 × 430 | 4,1 | to dày 76 % | *loose strand* = sợi bung (box dài) · *surface damage* = mảng đen | deposit 12 · spaced 9 |

## 3. Nhóm này khác nhóm kia thế nào (cùng bộ)
### 3.1 LineVue
| So | Khác rõ nhất (Cohen d) | Đọc |
|---|---|---|
| scratch → **abrasion** | rộng **+1,64** · dài **+1,25** · cạnh −0,75 | abrasion = box **to gấp ~4 lần**, ít cạnh sắc → GPT gọi abrasion cho **vùng rộng**, scratch cho **vạch mảnh** |
| scratch → **scrape** | dài / rộng **−1,09** · nhám +0,70 · rộng +0,49 | scrape **ngắn hơn, nhám hơn** — vết cào nhiều nét |
| scratch → **gouge** | dài / rộng −0,82 · rộng +0,65 · nhám +0,43 | gouge **ngắn hơn, rộng hơn** chút |
| **gouge ↔ scrape** | mọi đặc điểm \|d\| ≤ 0,39 | **gần như không khác** — 2 tên cho cùng một loại vết |
| scratch → hư sợi | rộng +0,74 · dài / rộng −0,56 | hư sợi rộng hơn, ngắn hơn (ít mẫu, 14) |
| abrasion → gouge / scrape | dài **−1,25 / −1,41** · rộng **−1,21 / −1,22** | ngược lại dòng 1 |

### 3.2 Hydro
| So | Khác rõ nhất | Đọc |
|---|---|---|
| abrasion → gouge | rộng **−1,86** · dài **−1,81** · bão hoà +1,71 | gouge Hydro = vết **nhỏ cục bộ**; abrasion = box ôm cả cáp |
| abrasion → hư sợi | bão hoà +1,24 · dài −1,16 · tối +1,04 | hư sợi = vết gọn, không ôm cả cáp |
| gouge ↔ hư sợi | nhám −0,73 · rộng +0,69 | hư sợi to hơn, ít nhám hơn; **giống hình 0,97** |

## 4. Cùng tên, khác bộ (LineVue → Hydro)
| Tên | Giống hình (cos) | Khác rõ nhất | Đọc |
|---|---|---|---|
| abrasion | **0,65** | bão hoà −1,46 · cạnh +1,27 · rộng +0,64 | **khác loại vết**: LineVue = đoạn sợi trầy gần kẹp; Hydro = vùng rộng trên cáp, phần lớn là **deposit** |
| gouge | **0,66** | cạnh +0,94 · rộng +0,69 · dài / rộng −0,62 | LineVue = khía mảnh; Hydro = **lỗ tối** |
| hư sợi | 0,64 | cạnh +1,05 · rộng +1,04 | LineVue = khía nhỏ; Hydro = **sợi đứt / chảy** |
| ăn mòn / bẩn | 0,62 | nhám −1,60 · cạnh +1,41 | LineVue = box cả cáp / băng; Hydro = mảng vàng cam |

## 5. Độ giống hình giữa các nhóm (DINOv2)
![Giống hình](figs/h2_giong_hinh.png)
- **Trong LineVue:** scratch · gouge · scrape · hư sợi giống nhau **0,97–0,99** → về hình là **một loại vết**; abrasion · ăn mòn tách ra (0,79–0,91 so scratch).
- **Trong Hydro:** gouge ≈ hư sợi (0,97); abrasion ≈ khác ≈ ăn mòn (0,94–0,97) — nhóm box to.
- **Cùng tên khác bộ: 0,57–0,66** — **thấp hơn** khác tên cùng bộ → **bộ dữ liệu quyết định hình nhiều hơn tên GPT**.

Hình số đo chi tiết từng đặc điểm: [figs/h1_dac_diem.png](figs/h1_dac_diem.png).

## 6. Kết luận — "định nghĩa" GPT tự dùng (suy từ hành vi)
1. GPT đặt tên **chủ yếu theo cỡ và dạng box**: vạch mảnh dài → *scratch*; ngắn hơi rộng / nhiều nét → *gouge / scrape* (hai tên này **không phân biệt được**); vùng rộng → *abrasion*; vết gọn có biến dạng rõ (Hydro) → *broken strand / strand damage*.
2. **Cùng tên nhưng khác bộ là khác loại vết** (giống hình chỉ 0,57–0,66): *abrasion* LineVue ≠ *abrasion* Hydro; *gouge* LineVue (khía) ≠ *gouge* Hydro (lỗ tối).
3. Trên LineVue, **scratch / gouge / scrape / hư sợi về hình là một dạng** (0,97–0,99) — khác nhau chỉ ở cỡ (scratch mảnh dài hơn). → Chuẩn v1: **một lớp "xước / khía mảnh"**; nếu tách *gouge / nick* thì phải định nghĩa bằng **cỡ** (ngắn, rộng ≥ ~30 px, dài / rộng ≤ ~3,5) và Andy xác nhận bằng ảnh, không dựa tên GPT.
4. Tên GPT hữu ích làm **gợi ý tìm vùng + phân loại thô theo cỡ**, không làm định nghĩa lớp (khớp EXP-040: cây đoán tên GPT kém đoán bừa).

## 7. RF-DETR
Phần RF-DETR cần **chạy model mới** (RF-DETR 7 lớp Hydro dự đoán trên ảnh Hydro E1 + ảnh LineVue bộ train, rồi lập chân dung từng lớp RF-DETR như §2–5) → theo QĐ 109 tách thành [ALN-EXP-041](../../../../experiments/ALN-EXP-041_20261106_BAN_DO_DAC_TRUNG_RFDETR/README.md) v0.1 DRAFT, chờ Andy duyệt. Có sẵn từ EXP-040 (đã chạy): RF-DETR 7 lớp đúng lớp chuyên gia 76 / 99 box Hydro, nhầm bent → spaced.

## Lịch sử phiên bản
| Phiên bản | Ngày | Nội dung |
|---|---|---|
| v1.0 | 2026-11-06 | Tạo theo yêu cầu Andy phiên 25; 0 USD; phần RF-DETR tách EXP-041 |
