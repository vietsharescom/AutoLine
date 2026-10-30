# ALN-EXP-013 — Vùng cáp theo thân cáp nghiêng · gần trùng khác vai · thước lộ trên dải xanh (CPU, không model)
ID: ALN-EXP-013 | Version: v1.1 | Status: DONE | Date: 2026-10-30
Truy vết: SRS-CS-002, SRS-CS-003, SRS-CS-010, SRS-CS-011, FID ALN-FID-001
Owner: Andy Phan | Author: Claude AutoLine | Chạy (sau APPROVED): `python scripts/run_exp.py ALN-EXP-013 -- python experiments/ALN-EXP-013_20261030_VUNG_CAP_GAN_TRUNG_THUOC_LO/kiem.py --config experiments/ALN-EXP-013_20261030_VUNG_CAP_GAN_TRUNG_THUOC_LO/config.yaml` | Phần nặng: `runs/ALN-EXP-013/` (ngoài git)
Dự án: AutoLine (project_id: autoline) | Train gộp nguồn? KHÔNG (không train) | Chỉ số chính theo E10: **không áp dụng** — không có model, không có dự đoán
Backlog: **ALN-027** · Thay cho Phần D, E, G và T7, T8, T9 của [ALN-EXP-012](../ALN-EXP-012_20261030_CHIA_HYDRO_PHUONG_AN_B/README.md) (AIMS E4). Giữ nguyên T1–T6 và phép chia ứng viên S1 + K1 của EXP-012.

## 1. Mục tiêu
**Vì sao làm:** ALN-028 khoá phép chia cần câu trả lời cho 2 câu EXP-012 chưa trả lời được. Kết quả dùng cho FID-001 v0.2 (phần 6) và FID-003.

| # | Câu hỏi | Tiêu chí | Kết quả dùng để |
|---|---|---|---|
| 1 | Có ảnh gần trùng nằm ở 2 vai của phép chia ứng viên không (R08)? | N1 (tiền điều kiện) · N2 | quyết định sửa phép chia hay khoá được |
| 2 | Thước đánh dấu có lộ trên dải xanh không, ở đâu, cần cắt tới hàng nào (R14)? | N3 | thông số cắt / che cho FID-003 trước lần train đầu |
| 3 | Độ nét cáp 1 / 2 / 3 thật sự chênh bao nhiêu (đóng CA-007)? | N1 (tiền điều kiện), chỉ báo cáo | đính chính RPT-007 R09, R02 |

**Không làm:** chia lại · đổi fold · sửa dữ liệu · chọn cỡ đệm cuối · LineVue.

**Tiền kiểm giả định (CA-008; chạy trước khi trình, mẫu nhỏ, V0; công khai E11-5 — [tien_kiem/](tien_kiem/)):**
- **Vùng cáp EXP-012 là dải ngang, cáp nằm nghiêng:** nghiêng 50–60 px trung vị trên chiều rộng ảnh, tới 262 px. README EXP-012 ghi "thành phần lớn nhất" nhưng code dùng dải hàng. Đây là sai khác chưa ghi; câu "vùng dò đúng thân cáp" ở EXP-012 §4 không đúng hết. Nguyên nhân T9 FAIL có **2 phần**: dải ngang sai + sợi đứt vốn chìa khỏi thân.
- **Vùng theo thân nghiêng** (khép mặt nạ không xanh, lấy thành phần lớn nhất, khớp 2 đường thẳng RANSAC): trên 360 ảnh (20 ảnh × 18 tầng cáp × mặt × lượt) tâm box **không** phải `broken strand` trong vùng 99 / 99 · 62 / 62 · 78 / 78; gồm cả `broken strand`: 97,2 / 80,7 / 92,4 %. Bề rộng p5–p95: 291–317 · 285–303 · 289–297 px. Xem 9 ảnh: mép bám thân cáp. Lần thử đầu của tôi sai vì rãnh sợi tối bị tính là nền (khớp 10 % cột), đã sửa bằng phép khép dọc.
  ![Vùng cáp nghiêng, 9 ảnh](figs/tk_vung_cap_nghieng_9.jpg)
- **Thước lộ:** 7 dải đáy ảnh thấy thước dây, có vạch và chữ "3 m", ngay trên dải xanh. Đếm thô điểm trắng ở hàng 840–899, lấy mỗi 10 ảnh: **144 / 480 ảnh**, tập trung ở vài video (C03_B01 18 / 18, C03_B02 15 / 15, C01_A0x 0). **T8 EXP-012 nhiều khả năng FAIL.** Số này là đếm thô, chưa xem hết.
  ![Thước lộ trên dải xanh, 7 dải đáy ảnh](figs/tk_thuoc_lo_7.jpg)
- **Xem tay gần trùng phân biệt được không:** cáp có vân lặp, 3 cặp SSIM cao nhất nhìn rất giống ở 640 px; 2 / 3 cặp phân biệt được nhờ vết nhỏ. Vì vậy cần xem ảnh căn chỉnh độ phân giải gốc, và cần lớp "không có dấu phân biệt". 89 cặp EXP-012: 31 cùng video · 26 cùng cáp + mặt · 31 cùng cáp khác mặt · 1 khác cáp.

## 2. Kế hoạch + tiêu chí đạt (chốt TRƯỚC khi chạy — không sửa sau)
**Bước 1 — vùng cáp mới, toàn bộ 4.798 ảnh:** thuật toán như tiền kiểm. Đo lại độ nét + độ sáng + bề rộng theo cáp × lượt (Phần G cũ). Báo tỉ lệ tâm box trong vùng theo lớp × cáp, cả cách cũ lẫn mới: chỉ chẩn đoán, **không có ngưỡng** (T9 bỏ vì `broken strand` chìa ra là đúng bản chất).

**Bước 2 — gần trùng:** nắn thẳng thân cáp theo vùng mới → hash trong vùng → mọi cặp khác vai của phép chia ứng viên, Hamming ≤ 6 (ngưỡng T4 EXP-000) → ứng viên mới. **Số ứng viên có thể khác 89** vì vùng đổi. Mỗi cặp không kề: 2 dải gốc căn chỉnh + ảnh hiệu, Claude xem hết, Andy xác nhận. Xếp một trong:
- `SAME_VIDEO_ADJACENT`: cùng video, cách ≤ 0,5 s;
- `NEAR_DUPLICATE_CONFIRMED`: cùng một lần chụp: vết nhỏ, ánh sáng, vị trí trùng khít;
- `SAME_PHYSICAL_SEGMENT`: cùng đoạn cáp, khác lần chụp: vết nhỏ trùng, ánh sáng hoặc vị trí khác;
- `SIMILAR_BUT_NOT_DUPLICATE`: thấy vết nhỏ khác nhau;
- `NO_DISTINGUISHING_MARK`: không có dấu nào để phân biệt.

**Bước 3 — thước + dấu lạ trên nền (Andy Tin #345):** trên toàn bộ ảnh, dò mọi vùng không xanh ngoài thân cáp, cả nền trên và dưới cáp, phía trên dải: có / không · vị trí · hàng cao nhất · theo video · tỉ lệ ở khung có box / không box. Xem tay 60 ảnh (`mau_dai_xanh_60.json` của EXP-012, giữ nguyên danh sách), Claude xem, Andy xác nhận. Tách 3 câu: thước lộ · số / vạch đọc được · phần che có cắt vào cáp hoặc box không.

| Tiêu chí | Phục vụ câu | Ngưỡng | Đơn vị đếm |
|---|---|---|---|
| N1 vùng cáp đúng vật | 1, 3 | xem tay 60 ảnh (18 tầng × 3 + 6 ảnh nghiêng / rộng lệch nhất; không trùng 360 ảnh tiền kiểm; Claude xem, Andy xác nhận): **0 ảnh** có mép lệch thân cáp > 20 px ngoài chỗ sợi chìa. Ảnh rộng ngoài 250–350 px ghi `ROI_UNRELIABLE`; ≤ 1 % toàn bộ | ảnh |
| N2 gần trùng | 1 | 0 `NEAR_DUPLICATE_CONFIRMED` · xem hết ứng viên · `NO_DISTINGUISHING_MARK` ≤ 10 % cặp không kề. `SAME_PHYSICAL_SEGMENT`: báo số, không tính FAIL (thuộc R07, xử lý ở FID-001) | cặp ảnh |
| N3 thước | 2 | **Đo, không có cổng đạt.** Ra được hàng cắt an toàn: mọi ảnh hết thước dưới hàng đó, đếm box + phần thân cáp bị cắt. Có ảnh thước lộ = R14 mở, bắt buộc xử lý ở FID-003 | ảnh, box |

**Luật cả lượt:** ĐẠT khi N1, N2 đạt và N3 ra được hàng cắt. N1 không đạt → N2 + số độ nét INCONCLUSIVE, không dùng. Ngưỡng 20 px (≈ 7 % bề rộng cáp), 250–350 px và 10 % là đề xuất của Claude, chỉ có căn cứ từ tiền kiểm trên.

**Kết quả nào cũng có việc tiếp (CA-008):**
| Kết quả | Kết luận + việc tiếp |
|---|---|
| ĐẠT | R08 "không phát hiện trong ứng viên" · FID-001 v0.2 → ALN-028 khoá |
| N2 có cặp `NEAR_DUPLICATE_CONFIRMED` | ghi cặp vào FID-001, gom vào cùng vai hoặc loại, Andy chọn; kiểm lại trên manifest sau |
| N2 quá 10 % không phân biệt được | R08 ghi "không kiểm được bằng mắt", Andy quyết giữ làm giới hạn hay tìm cách đo khác |
| N1 không đạt | sửa thuật toán vùng, mã EXP mới, không nới ngưỡng |
| Thước lộ nhiều | FID-003 cắt theo hàng đo được; zero-shot VLM cũng phải dùng ảnh đã cắt |

**Giới hạn:** hash chỉ sinh ứng viên, không chứng minh không bỏ sót. Xem tay 60 ảnh cho "không phát hiện trong mẫu". Không kiểm được tương quan vật lý dọc cáp (R07) và độc lập thật của 114 cụm (R10). Không có kết luận `LEAK_FREE`.

**Kiểm theo bài học LVL (ALN-REF-008 §11c.7 · AIMS E11):**
| Ô | Điền |
|---|---|
| Đơn vị đếm + luật vết nhỏ (BH-M1) | ảnh, cặp ảnh, box; không chấm vết |
| Cách ghép: tâm 1–1 + chỉ số E10; số phụ nếu có (BH-M2) | không áp dụng: không có dự đoán |
| IoU + lý do theo cỡ box chuẩn (BH-M3) | không áp dụng |
| Nguồn gốc thước (người / model nào vẽ; không do ứng viên sinh) (BH-M4) | mắt người: Claude xem, Andy xác nhận; box chuyên gia `cable_{1,2,3}.json` chỉ chẩn đoán |
| Luật kết luận 3 trạng thái ĐẠT / KHÔNG ĐẠT / INCONCLUSIVE + KTC (BH-M5) | luật cả lượt §2; KTC không áp dụng (đếm) |
| Chọn cấu hình / checkpoint trên tập nào; test / holdout đọc mấy lần (BH-M7 / M8) | không có model; không đụng gold LineVue |
| Giao nhau train ↔ tập kiểm theo video + vết = 0 (lệnh kiểm) (BH-D3 / M9) | đã kiểm ở EXP-012 T2 (0 vi phạm); phép chia không đổi, kiểm khớp sha `phep_chia_ung_vien.json` |
| GPU dài: đã thử khô trên vài ảnh đúng bản code? ghi kết quả dần? (BH-P3) | CPU; thử khô 60 ảnh trước, ghi kết quả theo bước |
| Số trích từ EXP khác ghi mã + lượt (thử / chính thức) + dòng (BH-R8, AIMS E14) | EXP-012 v1.0 lượt chính thức 1, README §4; tiền kiểm ghi riêng ở §1 |

## 3. Cách chạy (dữ liệu + thẻ ALN-DS, model, config.yaml, seed)
Dữ liệu: `data/raw/cableinspect_ad` (ALN-DS-002), chỉ đọc. Không model, không GPU. Tham số: [config.yaml](config.yaml). `kiem.py` viết **sau khi** README APPROVED, dùng lại `load` · `ssim_aligned` của `split_sim.py` EXP-012. Ước công (V3): chạy ~15 phút CPU; phần xem tay phụ thuộc số ứng viên.

## 4. Kết quả (số ghi mức V0–V3; hình chèn tại chỗ)
**Lượt chính thức 1** (V0, chạy 2026-10-30 từ 21:13 UTC, `RUN_INFO.json`, `git_dirty: true`, `code_sha256` trong [ket_qua_exp013.json](results/ket_qua_exp013.json)), Andy cho chạy toàn bộ ở QĐ 33 / 34:
| Tiêu chí | Kết quả | Số |
|---|---|---|
| **N1** | **KHÔNG ĐẠT** | 88 / 4.798 ảnh `ROI_UNRELIABLE` = **1,83 %** (cần ≤ 1 %), rộng 351–459 px, 0 ảnh lỗi dò. Xem lưới 5 (mẫu lệch nhất): mép lệch > 20 px ở đoạn cáp phình, sợi mở ra; đường thẳng không ôm được thân cong. Chưa xem hết 4 lưới còn lại vì đã đủ để kết luận |
| N2 | INCONCLUSIVE theo luật | Ứng viên Hamming ≤ 2 / 4 / 6 / 8: 0 / 3 / 52 / 430; 2 kề + 50 chờ xem; 88 ảnh không được hash; **chưa xem tay** |
| N3 | Đo xong | Thước lộ **1.280 / 4.798 = 26,7 %**; có box 24,9 %, không box 28,8 %. Theo video 0 / 667 (C01_A03) tới 152 / 153 (C03_B02). Hàng cao nhất 830; tô từ hàng 820: 7 box chạm, 1 tâm box, 29 ảnh chạm thân cáp |
| Độ nét | INCONCLUSIVE theo luật | trung vị cáp 1 / 2 / 3: 4.141–5.130 · 6.473–6.947 · 7.653–9.010; 98,2 % ảnh dùng vùng tin cậy |

Dấu lạ khác trên nền: 167 dấu / 87 ảnh; lưới 12 ảnh cho thấy đa số là sợi đứt chìa, không phải dấu ngoại lai (mới xem 12 ảnh). Box tâm trong vùng mới: `broken strand` 35–57 %; các lớp khác ≥ 85,7 % theo cáp × lớp.
Đếm mảng trắng trên thân cáp (ngoài kế hoạch, mỗi 5 ảnh): đa số là ánh bóng trên sợi, không dùng được; một số mảng trắng ở `n1_04` chưa rõ là gì, cần xem tay.

Hình: [mẫu lệch nhất](figs/n1_mau_lech_nhat.jpg) · [ảnh không tin cậy](figs/n1_anh_khong_tin_cay.jpg) · [thước mẫu](figs/n3_thuoc_mau.jpg) · [dấu lạ](figs/n3_dau_la.jpg) · [chẩn đoán mảng trắng](figs/chan_doan_manh_trang.jpg).

**Thử khô 60 ảnh trước đó** (V0, `runs/ALN-EXP-013/dry/`), không phải kết quả chính thức:
- Vùng cáp: 0 / 60 ROI_UNRELIABLE; xem 12 ảnh, mép bám thân cáp. Chưa xem đủ 60 ảnh mẫu N1.
- Thước: 16 / 60 ảnh, hàng cao nhất 864; hàng tô thử 854: 0 ảnh chạm mép thân cáp theo đường khớp, 2 box có đáy bị tô, 0 tâm box bị tô (tính trên toàn bộ 3.864 box).
- Xem 12 dải đáy ảnh: thân cáp xuống tới khoảng hàng 835 ở ảnh box gần đáy, sát hàng tô. Câu "thân cáp khoảng hàng 380–680" ở Tin #339 / #333 là sai.
- Gần trùng: 0 ứng viên trên 60 ảnh, **không có giá trị**: phép so cần toàn bộ ảnh. R08 vẫn CHƯA KIỂM.
- Độ nét trung vị theo cáp 4.234–5.110 / 6.396–7.646 / 7.626–9.257 (mẫu 3–15 ảnh mỗi ô): cáp 2 không mờ hơn, khớp hướng CA-007, chưa đóng CA-007.

**Thử tô xám ngoài mask (ngoài kế hoạch, Andy Tin #361 "thử nhưng không làm mất gốc dataset"; [thu_nen.py](tien_kiem/thu_nen.py), V0):** 180 ảnh có box Hydro, chỉ đọc `data/raw`, mask theo màu nới 12 px. Tâm box trong mask: lớp khác 193 / 193 · `broken strand` 93,96 % trên 149 box, phủ box trung bình 82 %, 12 box phủ < 50 %. 6 ảnh xem: hết thước và dải xanh; còn viền xanh quanh cáp; đầu sợi chìa xa bị tô một phần.
![Tô xám ngoài mask, 6 ảnh](figs/thu_to_xam_6.jpg)

## 5. Kết luận: ĐẠT / KHÔNG ĐẠT
**KHÔNG ĐẠT** (N1). Không nới ngưỡng. N2 và độ nét INCONCLUSIVE theo luật cả lượt, R08 vẫn **CHƯA KIỂM**, ALN-028 chưa khoá được. CA-007 giữ mở.

**Trả lời 3 câu §1:** (1) R08: chưa trả lời được · (2) R14: thước lộ thật ở 26,7 % ảnh, theo video rõ, không đi cùng box ở mức tổng; mặt A cáp 1 không lộ; hàng tô đơn thuần 820 chạm 29 ảnh thân cáp nên không sạch, nghiêng về tô ngoài mask (QĐ 33) · (3) độ nét: hướng cáp 2 không mờ, chưa đóng CA-007.

**Việc tiếp:** Andy quyết bỏ qua R08 (QĐ 35, Tin #393): không mở EXP mới; 52 ứng viên không xem tay. R14 chuyển FID-003.

## 6. Đánh giá, bài học, vì sao không chọn phương án khác
Không giữ T9 với ngưỡng nới: giả định "tâm box nằm trong thân cáp" sai với `broken strand`, nới ngưỡng không sửa được dải ngang. E13: T9 là ràng buộc tự đặt, không phải giới hạn dữ liệu, nên bỏ thay vì thêm luật.

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.1 | 2026-10-30 | Kế hoạch theo kế hoạch 4 bước Andy duyệt (Tin #329): mỗi tiêu chí ghi phục vụ câu nào, giả định đã tiền kiểm, mỗi kết quả có việc tiếp (CA-008) |
| v1.0 APPROVED | 2026-10-30 | **Andy duyệt** (QĐ 32, Tin #347 "ok"): bỏ T9 · N1–N3 · ngưỡng 20 px, 250–350 px, 10 % · bước 3 dò dấu lạ toàn nền |
| v1.1 DONE | 2026-10-30 | Lượt chính thức 1: KHÔNG ĐẠT (N1 1,83 % > 1 %); N3 đo xong |
