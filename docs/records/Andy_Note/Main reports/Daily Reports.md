# SỔ CÁI — Báo cáo tổng dự án + nhật ký hàng ngày (LVL → AutoLine)
> **ĐÃ GỘP (2026-10-30, Andy Tin #164 "gom chung 1 sổ"):** sổ cái duy nhất là [SO_CAI_AUTOLINE.md](SO_CAI_AUTOLINE.md); `Daily Reports.docx` nay sinh từ sổ đó. Tệp này giữ lại để tra cứu, không ghi thêm.

Chủ sổ: Andy Phan | Người ghi: Claude (phiên LVL) | Mở sổ: 2026-10-30
**Cách dùng:** mỗi ngày thêm **một mục mới ở đầu Phần B**, không sửa mục cũ (sai thì ghi đính chính ở mục ngày mới). Mỗi mục có 3 phần: **Làm gì** · **Nổi bật** · **Hình minh hoạ** (nằm trong `figs/` của thư mục này). Số liệu ghi mức **V0** (đo / đếm trực tiếp) · **V1** (đọc tài liệu / lời người) · **V2** (suy ra) · **V3** (đề xuất / ước).
**Nguồn ảnh minh hoạ:** CableInspect-AD © Hydro-Québec (CC BY-NC-SA 4.0), bản đã nhập vào AutoLine `D:\AutoLine\data\raw\cableinspect_ad\` (chỉ đọc). Script vẽ nằm ở [scripts/](scripts/), chạy lại được.

---

## Phần A — Tổng dự án (trạng thái tới 2026-10-30)
| Mục | Trạng thái | Nguồn |
|---|---|---|
| Đề bài | 3 slide James 09/10: cold start lớp mới (VLM + SAM 3 + gold) → vòng gán nhãn 2 stage với model pre-label riêng dự án; Phase 1 thử GPT, đo VLM Qwen tại chỗ, pipeline một người dùng | `docs/records/source/` |
| **LVL** (`D:\LineVue_Label`) | **ĐÓNG BĂNG** từ 2026-10-28 (QĐ 170 sửa lần 3) — chỉ tra cứu; mốc tag `lvl-v1.5-final` | `CLAUDE.md` |
| **AutoLine** (`D:\AutoLine`) | dự án làm tiếp; đã nhập dữ liệu (ALN-DS-001…006 + SAM 3 + baseline A), SRS / AIMS / kiến trúc APPROVED; đang ở E2 "Thước đo + gold" (0 / 8 cổng): EXP-000 EDA-0, EXP-010 EDA theo vết, FID-000 thước đo, phiếu chia gold Hydro (ALN-CONS-009) | `D:\AutoLine\configs\pipeline_map.yaml` · ALN-RPT-004 |
| Quan hệ LVL ↔ AutoLine | **QĐ 176 (2026-10-29):** LVL **chỉ đọc** AutoLine, không sửa / xoá; đề nghị ghi vào [NHAP_GUI_AUTOLINE_20261029.md](../../reports/LVL-RPT-041_20261028_BAN_GIAO_LVL_SANG_AUTOLINE/NHAP_GUI_AUTOLINE_20261029.md) (có link + lệnh kiểm), AutoLine tự chép / lưu / kiểm. QĐ 175 (LVL ghi thẳng ALN-RPT-002) hết hiệu lực | [nguồn QĐ 176](../../source/20261029_andy_qd176_lvl_chi_doc_autoline_ghi_nhap.md) |
| Dữ liệu chính | **Hydro** 4.798 ảnh · 193 vết · 114 cụm chung khung · 7 lớp (chuẩn nhãn + gold) · **LineVue** 2.241 ảnh · 18 nhóm video · 107 cụm anomaly · chưa có nhãn chuẩn mới (QĐ 10 / 12) | V0 (Phần B) |
| Git LVL | HEAD `de096d2`, 3 commit chưa push; nhiều tệp chưa commit (chờ Andy) | `git status` |

### Dòng thời gian dự án (tóm tắt — chi tiết từng ngày ở Phần B)
| Chặng | Ngày | Điểm chính |
|---|---|---|
| 0. Đề bài | 09/10 | 3 slide James (cold start lớp mới → Stage 1 / Stage 2 → pipeline Phase 1) |
| 1. Dựng nền | 10–11/10 | repo + bộ ISO tinh gọn (SRS, kiến trúc, AIMS), hook + check_docs; 6 FID APPROVED; zero-shot Qwen 2B trên Hydro F1 0,31 vs GPT 0,74 |
| 2. Thử từng khâu trên Hydro | 12–17/10 | Qwen box / point → SAM 3; Stage 2 RF-DETR train lại F1 0,64–0,66 ≫ zero-shot Qwen 0,07–0,09; đường học 200 ảnh / lớp |
| 3. Chuyển sang LineVue | 17–20/10 | bộ sạch LineVue 2.230 ảnh; Gold LineVue v1 (50 ảnh); pipeline chạy thông suốt thật; **nháp Qwen zero-shot F1 ≈ 0,01 → Phase 1B KHÔNG ĐẠT** |
| 4. Dừng Qwen, tìm nguồn nháp | 21–24/10 | Qwen 13 cấu hình F1 ≤ 0,19 → dừng tối ưu Qwen (QĐ 94); GPT S2 0,44; gold v1 thiếu vết + thiên lệch → GT3 vẽ mù: nháp chỉ tìm 21–28 % vết |
| 5. RF-DETR thành nguồn nháp chính | 25–27/10 | RF-DETR ô dải cáp R@10 0,52 (PROVISIONAL_WINNER); pipeline FID-019 9 / 9 bước code; nháp vẫn chưa tốt (~4 FP / ảnh) |
| 6. Chuẩn Hydro + đóng băng | 28/10 | 7 lớp Hydro + `other` (QĐ 164); nhãn LineVue v1.5 tự vẽ "sai chuẩn" → **đóng băng LVL**, chuyển sang AutoLine (QĐ 170) |
| 7. Bàn giao + giám sát AutoLine | 29–30/10 | rà A–I tài liệu AutoLine; QĐ 174 / 176 (LVL chỉ đọc); phản biện kế hoạch, dataset, EDA, chia gold, rò dữ liệu |


> **Hình — Hành trình toàn dự án 09/10 → 30/10** (V1, vẽ từ bảng trên — `scripts/hanh_trinh_du_an.py`). **Cách đọc:** mỗi thanh là một chặng, chữ bên phải là kết quả chính. Xanh lá = hướng hiệu quả (model train riêng) · đỏ = không đạt (nháp zero-shot) · cam = có tiến bộ nhưng chưa đủ tốt · xanh dương = chuyển sang AutoLine theo chuẩn Hydro.

![hanh_trinh](figs/NK-TONG_QUAN_DU_AN/hanh_trinh_du_an.png)

---

## Phần B — Nhật ký theo ngày (mới nhất ở trên)

### 2026-10-30 — Chia gold Hydro: vì sao không chia 70/15/15, rò dữ liệu, cụm chung khung (LVL #2320–#2331)
**Làm gì**
- Giải thích cột `cum_chung_khung` trong `D:\AutoLine\experiments\ALN-EXP-010_20261029_GROUP_EDA\results\group_summary.csv`: là **mã cụm** (0–113), không phải số vết; vết cùng cụm lặp cùng mã (cụm 0 = 9 vết … cụm 40–113 = 1 vết). Mã xếp theo cỡ cụm giảm dần (`group_eda.py` dòng 75).
- **Mô phỏng rò dữ liệu** khi chia Hydro theo 3 cách (20 lần, phần chấm 30 %) — [scripts/leak_sim.py](scripts/leak_sim.py), số ở [figs/H4_leak_sim.json](figs/H4_leak_sim.json).
- Lập **bảng 8 nguồn rò L1–L8** cho Hydro.
- Kiểm: khung 16 / 17 / 19 / 20 "mất" là do Hydro **lấy 1 / 3 khung** (30 → 10 fps — bài báo tr. 4, V1), không phải chuyên gia xoá trùng; 0 ảnh trùng y hệt (manifest sha256, V0).
- Theo dõi vết C1:001_00 qua khung và lượt (hình H6, H3b).

**Nổi bật**
1. **Chia ngẫu nhiên theo ảnh = 99,9 % ảnh chấm có vết đã thấy ở train** (V0) → điểm cao giả. Chia theo vết vẫn rò **31,4 %** (vì **511 ảnh chứa ≥ 2 vết**). Chia theo **cụm chung khung** → **0 %**. Còn **22,5 %** ảnh chấm có khung kề ±3 ở train → lý do có vùng đệm (CT-018 AutoLine).

> **Hình H4 — Rò dữ liệu theo 3 cách chia** (V0, 4.798 ảnh, trung bình 20 lần chia, 30 % làm phần chấm). **Cách đọc:** mỗi nhóm cột là một cách chia; cột càng cao thì phần chấm càng "đã thấy đề" ở train. Cột xanh dương = % ảnh chấm có vết đã gặp ở train: chia ngẫu nhiên gần 100 %, chia theo vết còn 31 %, chia theo cụm về 0. Cột xanh lá còn 22,5 % ở cách chia theo cụm: đó là khung kề (cùng đoạn dây, cùng nền) → vẫn cần vùng đệm.

![H4](figs/H4_ro_theo_cach_chia.png)

2. **Cụm chung khung** = các vết nối với nhau qua ảnh chứa ≥ 2 vết; là **đơn vị nhỏ nhất được chia** (cả cụm đi cùng một phía). 193 vết → 114 cụm (V0, khớp AutoLine EXP-010).

> **Hình H2 — Khung dùng chung và chuỗi cụm mã 4.** **Cách đọc:** ảnh trái (`C01_A02_frame_000015`) chứa **2 vết** cùng lúc: 000_02 (khung xanh) và 001_00 (khung đỏ) — đó là "khung dùng chung". Ảnh phải chứa 001_01 (vàng) + 001_04 (xanh lá). Dải dưới: 4 vết nối thành chuỗi qua số khung chung (12 · 5 · 5). 000_02 và 001_04 không có ảnh chung, nhưng vẫn cùng cụm vì nối qua giữa. Nếu tách chuỗi này ra 2 phía, cùng một ảnh sẽ vừa ở train vừa ở chấm.

![H2](figs/H2_khung_dung_chung_cum4.png)

3. **Mức (gradation) đổi theo góc nhìn / lượt:** cùng chỗ welded của C1:001_00 — lượt A02 gán **partial**, lượt A03 gán **superficial**; 53 / 193 vết có > 1 mức; 103 vết chỉ light, 72 vết có mức nặng (V0). → chấm theo **lớp**, mức chỉ để báo cáo + **phân tầng** khi chia (đề xuất V3 — AutoLine chưa phân tầng theo mức).

> **Hình H1 — Một vết C1:001_00, hai lớp, mức khác nhau theo lượt.** **Cách đọc:** cả 3 khung đỏ là **cùng một vết vật lý**. Ở lượt A02 chuyên gia gán 'spaced strand / light' (trái); ở lượt A03 cùng chỗ đó được gán 'welded strand / superficial' (giữa, phải). Một vết có thể mang 2 lớp và mức đổi theo góc nhìn → không chấm theo mức.

![H1](figs/H1_C1_001_00_muc.png)

> **Hình H3b — Cùng chỗ welded, 2 lượt quay, 2 mức khác nhau.** **Cách đọc:** trái = lượt 2 (A02 frame 27), phải = lượt 3 (A03 frame 18). Khung đứt đỏ là **cùng một chỗ welded**: bên trái gán 'partial', bên phải gán 'superficial'. Hai ảnh khác nhau (cáp xoay, sáng khác) nhưng là cùng vết → nếu chia ngẫu nhiên, 1 ảnh vào train, 1 ảnh vào chấm là rò (L2).

![H3b](figs/H3b_cung_vet_khac_luot.png)

4. Bước khung: 16 / 18 video bước 3; **C01_A03 + C01_B03 bước 1** (667 + 585 ảnh — trái mô tả bài báo, chưa giải thích); 2 khoảng hở lẻ C02_A01 (27) · C02_A03 (114) (V0).

> **Hình H6 — C1:001_00 qua các khung liên tiếp và ở lượt khác.** **Cách đọc:** 3 ô A02 frame 15 → 18 → 21 (bước 3 khung — không có frame 16, 17, 19, 20 vì Hydro chỉ giữ 1 / 3 khung). Camera trôi dọc dây nên vết đi từ mép phải sang trái; từ frame 18 mới thấy thêm phần welded (khung đứt). Nét liền = spaced, nét đứt = welded. Ô cuối A03 frame 18 **không phải** A02 15: nó chụp lại đúng chỗ của A02 frame ~27 ở lượt sau.

![H6](figs/H6_A02_vs_A03.png)

5. **Đính chính:** hình H3 cũ (hàng dưới) chọn sai vết → bỏ, thay bằng **H3b** (ở ý 3 trên).

**Bảng 8 nguồn rò (Hydro)**
| # | Nguồn rò | Bằng chứng | Chặn bằng |
|---|---|---|---|
| L1 | Cùng vết, khung kề nhau | trung vị 15 khung / vết (V0); bài báo tr. 30 "consecutive frames overlap" | chia theo vết / cụm |
| L2 | Cùng vết, khác lượt quay (3 lượt / mặt) | H3b, H5; cáp 1: 42 / 76 vết có ≥ 3 lượt (V0) | không tách một vết |
| L3 | Cùng vết, 2 mặt cáp | 5 vết ở cả 2 mặt (V1, ALN-RPT-003) | khoá (cáp, mã vết) gộp 2 mặt |
| L4 | Khung dùng chung giữa 2 vết | H2; 511 ảnh ≥ 2 vết (V0) | **cụm chung khung** |
| L5 | Khung kề khác cụm / khung sạch (cùng nền, ánh sáng) | H4: 22,5 % (V0) | vùng đệm ±N khung |
| L6 | Cùng cáp / buổi quay (cáp 2 mờ ~10–20×) | AutoLine EXP-010 (V1) | chỉ số phụ "bỏ 1 cáp ra" |
| L7 | Dải xanh che băng đánh dấu vết | H1–H3b; bài báo tr. 16 | che dải xanh khi chuẩn hoá |
| L8 | Chọn nhiều lần trên phần chấm / đọc holdout > 1 lần | luật CS-009 / ACC-05 | holdout khoá sha256, đọc 1 lần |

Hình minh hoạ từng nguồn rò: L1 → H6 (khung liền nhau gần giống nhau) · L2 → H5, H3b · L4 → H2 · L5 → H4 (cột xanh lá) · L7 → dải xanh đáy ảnh trong H1 / H2 / H6.

> **Hình H5 — Nguồn rò L2: cùng một vết quay lại ở 3 lượt.** **Cách đọc:** 3 ảnh cắt quanh khung đỏ là **cùng vết C1:022_00** (crushed / light) ở 3 lượt quay mặt B: B01 frame 72 · B02 frame 0 · B03 frame 36. Số khung khác nhau, ảnh khác nhau, nhưng là một vết → cả 3 phải nằm cùng một phía khi chia (không bao giờ tách một vết).

![H5](figs/H5_mot_vet_ba_luot.png)

**Chờ Andy:** chọn (a) ghi "phân tầng theo mức" + bảng L1–L8 vào file nháp AutoLine (N-06) · (b) gom thành trang minh hoạ gửi người khác.

### 2026-10-29 — Phản biện kế hoạch + dataset AutoLine, EDA LineVue, QĐ 176 (LVL #2305–#2319)
**Làm gì**
- Phản biện kế hoạch AutoLine (ALN-RPT-001): thiếu FID thước đo, thiếu kịch bản lớp mới, cỡ bộ kiểm, quy trình vẽ 2 lượt, trình tự cổng → AutoLine đã nhận vào ALN-RPT-004 v0.2.
- Rà bảng dataset → ghi **PL-E.1…E.9** vào ALN-RPT-002 (trước QĐ 176).
- EDA LineVue từ tên tệp, rà README EXP-000, rà 8 cổng E2.
- **QĐ 176:** LVL chỉ đọc AutoLine → mở [file nháp gửi AutoLine](../../reports/LVL-RPT-041_20261028_BAN_GIAO_LVL_SANG_AUTOLINE/NHAP_GUI_AUTOLINE_20261029.md) (N-01…N-05).

**Nổi bật**
1. **Wire Rope có sẵn trên máy** (`D:\Auto_Label\data\raw\Wire Rope Defects.v1i.coco\`, 16.524 ảnh) — hồ sơ AutoLine ghi sai "không có trên máy" (V0).
2. Bị sót: **araz** (drone, thay được DS-007) · **kinectrics_general_sector2** (ống, có nhãn — bộ thử "lớp mới") · mask chuyên gia Hydro (chấm SAM 3) · 2.159 khung sạch (đo báo sai).
3. **LineVue:** tên tệp chứa video + số khung (2.241 / 2.241); **107 cụm anomaly** (khớp LVL-EXP-063); 5 video chỉ anomaly, 4 old_video chỉ normal; holdout `new_inspection_14` chỉ 8 cụm; **39 PNG mang đuôi .jpg** + 11 trùng (V0).
4. **Thu gọn khung không mất vết:** Hydro 1 vết chỉ thấy ở 1 khung, 5 vết ≤ 3 khung (V0) → luật A (phủ dọc dây) / B (khung cô lập) / C (khung nét); phản biện "cách (b)": hậu kiểm sau khi Andy vẽ là **vòng tròn** nếu Andy chỉ vẽ khung đã giữ.
5. Cổng E2: 3 cổng `file:` chỉ kiểm tệp tồn tại (`progress.py` dòng 146–147) → đề nghị kiểm bằng test (N-01).


> **Hình — LineVue: cụm anomaly theo video** (AutoLine EXP-000, V0). **Cách đọc:** mỗi cột là một video, chiều cao = số cụm anomaly (khung cách nhau ≤ 30) → tổng 107 cụm. Hai video ni_19 / ni_20 nhiều nhất; ni_15 / ni_46 chỉ 1 cụm; 4 old_video (ov_) không có cụm nào (chỉ ảnh good).

![2026-10-29](figs/NK-20261029_EDA_LINEVUE/linevue_cum_theo_video.png)

**Chờ Andy:** Y-13…Y-25 (ALN-RPT-002) · gỡ ngoại lệ hook `ALN_RPT_002` (sửa code LVL đóng băng) · commit / push LVL.
> **Các mục từ 28/10 trở về trước:** ghi bù ngày 2026-10-30 từ nhật ký ngày [`docs/records/daily/2026-10/LVL-DAY-*.md`](../../daily/2026-10/) và `git log` — mức **V1** (đọc lại hồ sơ, không đo lại). Số liệu là số tại thời điểm đó; nhiều số về sau bị thay (thước cũ, gold cũ) — xem ghi chú "về sau".

### 2026-10-28 — Chuẩn Hydro, tư vấn 6 phần, đóng băng LVL
**Làm gì:** QĐ 161 (Kinectrics có giấy phép Hydro) · QĐ 162 (mọi cỡ dây, Hydro làm nền) · QĐ 163 (gom 5 dataset ngoài) · QĐ 164 (bộ lớp = **7 lớp Hydro + `other`**) · bảng duyệt overheating 578 dòng · LVL-CONS-051 tách 6 phần, 3 AI phản biện · dọn ổ đĩa · **đóng băng LVL** (QĐ 170) + LVL-RPT-041 bàn giao sang AutoLine.
**Nổi bật:** nhãn LineVue v1.5 do Andy tự vẽ theo "chuẩn Andy" → không dùng làm chuẩn; **Hydro là chuẩn duy nhất**. Số đo cỡ sợi: Hydro 36–38 px, LineVue 72–78 px (~2 lần), LineVue 3 cỡ dây. Dự án làm tiếp ở `D:\AutoLine`.

> **Hình — Chuẩn 7 lớp Hydro** (LVL-RPT-036). **Cách đọc:** mỗi ô là một ví dụ box của chuyên gia Hydro theo lớp / mức. Từ ngày này đây là **chuẩn nhãn duy nhất**; nhãn LineVue v1.5 tự vẽ bị bỏ.

![2026-10-28](figs/NK-20261028_CHUAN_HYDRO_7_LOP/fig3_lop_hydro.png)

### 2026-10-27 — I-gold khoá, RF-DETR giữ R1-tile, chuẩn ngành
**Làm gì:** kéo task 44 / 45 → I-gold khoá 30 ảnh / 113 vết; EXP-056 chính thức; D2 gọi tên bằng ảnh mẫu; CONS-048 → RPT-033 kế hoạch; D9 (FID-019) code đủ 9 / 9 bước + chạy thử GPU; E3 rà báo sai (task 47).
**Nổi bật:** giữ **RF-DETR R1-tile** (QĐ 152); gọi tên ảnh mẫu INCONCLUSIVE; nháp chạy ~4,5 s / ảnh nhưng **chưa tốt** (R@10 0,52, ~4 FP / ảnh); LineVue = robot Kinectrics (camera HD, 7 tham số, 3 cỡ dây); **CA-067:** 132 vết sót trên ảnh đã vẽ, 4 giờ vẽ lại.

> **Hình — Nháp RF-DETR R1-tile trên VALID 15 ảnh / 172 vết** (LVL-RPT-034, EXP-056). **Cách đọc:** trục ngang K = số nháp tối đa / ảnh. K tăng thì recall (cam) lên tới 0,52, nhưng precision (xanh) tụt về ~0,6 và báo nhầm (cột xám) lên ~4 / ảnh → nháp **chưa tốt**.

![2026-10-27](figs/NK-20261027_NHAP_CHUA_TOT/fig2_p_r_theo_k.png)

### 2026-10-26 — RF-DETR thắng tạm, chia theo khối
**Làm gì:** cổng A vòng 2; GPT chia đoạn; CONS-045 (3 AI); chia + khoá I-gold (30 ảnh / 15 khối) và `handover50_v2` (50 ảnh / 16 khối); FID-019 v1.0, EXP-059 / 060 v1.0 duyệt.
**Nổi bật:** RF-DETR ô dải cáp **R@10 0,52 vs 0,29** → `PROVISIONAL_WINNER` (3 / 3 video); GPT chia đoạn tăng recall nhưng FP 0,8 → 3,3 / ảnh; phát hiện `inspection_14` chỉ 8 cụm anomaly và handover v1 đã chiếm hết (CA-065) → chia theo **khối** (QĐ 149).

> **Hình — Recall theo số nháp / ảnh** (LVL-RPT-032). **Cách đọc:** 4 đường = 4 cách chạy RF-DETR. Ô dải cáp (đỏ, xanh) vượt hẳn cả ảnh (xám 0,08); 6 lớp ô dải cáp đạt **0,52** ở K = 10 → được chọn tạm (`PROVISIONAL_WINNER`).

![2026-10-26](figs/NK-20261026_RECALL_THEO_K/fig6_recall_theo_k.png)

### 2026-10-25 — EXP-053 lần A, gỡ ràng buộc, RF-DETR 2 × 2
**Làm gì:** GT3 v1.3 đóng băng (24 ảnh, 254 vết); lô tăng mẫu 60 ảnh; EXP-053 lần A; RPT-031 gỡ ràng buộc (QĐ 128–142); FID-018 v1.4; EXP-056 RF-DETR 2 × 2.
**Nổi bật:** nguồn nháp tốt nhất chỉ chạm **23 %** vết; mold 1 / 82; đúng chỗ + đúng tên 8 % → Andy: **chưa good enough**. RF-DETR ô dải cáp ở độ phân giải gốc: R@10 0,08 → 0,49 (1 lớp), 0,39 → 0,52 (6 lớp).

> **Hình — RF-DETR 2 × 2** (LVL-RPT-032, EXP-056). **Cách đọc:** cùng model, chỉ đổi đầu vào. Nhóm R@10: cả ảnh 1 lớp 0,08 · cả ảnh 6 lớp 0,39 · **ô dải cáp** 1 lớp 0,49 · 6 lớp 0,52 → cắt ô dải cáp ở độ phân giải gốc là tác dụng chính; vẫn dưới mục tiêu 0,55 (đường đứt).

![2026-10-25](figs/NK-20261025_RFDETR_O_DAI_CAP/fig5_rfdetr_2x2.png)

### 2026-10-24 — GT3 thước độc lập, đánh giá tổng
**Làm gì:** làm sạch kho ảnh lành (không đạt); thước box S3 / S4 / S5; GT3 vẽ mù 24 ảnh / 122 box; pilot RF-DETR; RPT-028 đánh giá tổng; dataset LineVue (CVAT task 32–39); Class Card v2.1.
**Nổi bật:** **GT3:** nháp đúng chỗ 54–76 % nhưng chỉ tìm ra **21–28 % vết**; số dev 0,35–0,42 bị **thổi phồng** (gold dev dựng từ chính đề xuất). Kho "good" của khách 82–88 % có vết. Kết luận RPT-028: zero-shot / few-shot thuần **chưa đủ**; nghiệm thu pipeline James trên LineVue chưa đạt (cold start mới "đạt quy trình").

> **Hình — GT3, thước vẽ mù** (LVL-RPT-030). **Cách đọc:** thanh xanh = precision (box nháp trúng vết) 0,54–0,84; thanh cam = recall (vết được tìm thấy) chỉ 0,09–0,25 → mọi nguồn nháp chỉ tìm được khoảng **1 / 4 vết**.

![2026-10-24](figs/NK-20261024_GT3_NHAP_TIM_1_PHAN_4/fig1_gt3_precision_recall.png)

### 2026-10-23 — Gold v1 thiên lệch, chuẩn vết theo Hydro
**Làm gì:** CONS-040; FID-017 v1.2 / FID-008 v1.5; DEC-001 chuẩn vết theo Hydro; F3 / F4 / F5 / F8.1; RPT-026 thước đo; gold_linevue v2 (247 vết).
**Nổi bật:** gold v1 **thiếu vết** (35 % vùng ngẫu nhiên có lỗi) và **nghiêng về nguồn đã đề xuất** → đổi thước là đổi F1 (Qwen 0,194 → 0,419). 88 % ảnh good có vết (task 39).

> **Hình — Đổi thước là đổi F1** (LVL-EXP-048). **Cách đọc:** mỗi nhóm cột = một nguồn nháp; mỗi màu = một bản thước (gold v1, bỏ vết nhỏ, thêm vết…). Cùng một nháp mà điểm nhảy theo thước (Qwen A11 0,19 → 0,42) → gold v1 không đáng tin.

![2026-10-23](figs/NK-20261023_DOI_THUOC_DOI_F1/f1_rulers.png)

### 2026-10-22 — Họp tuần, repo nhóm, kế hoạch Qwen
**Làm gì:** AIMS §15 quy trình họp tuần; bộ họp tuần v0.17 → v0.18; repo nhóm `research/andy/` (QĐ 95); CONS-039 → RPT-024 → FID-017.
**Nổi bật:** RPT-024 kết luận: **dừng Qwen**, song song thuật toán + thước độc lập, Stage 2 là đường local chính. Colab của Andy tái hiện đúng thí nghiệm.

> **Hình — Vì sao cần thước độc lập** (LVL-RPT-022 slide 13). **Cách đọc:** cùng 50 ảnh, cùng đầu ra; chỉ đổi thước (cột xám = nhãn thư mục khách, cột xanh = gold dự án) thì điểm lệch tới 0,35. Gold dựng từ đề xuất của chính model nên không đo được → phải có thước vẽ mù.

![2026-10-22](figs/NK-20261022_CAN_THUOC_DOC_LAP/w_slide_en_13.png)

### 2026-10-21 — Dừng tối ưu Qwen
**Làm gì:** EXP-041 thang A0–A11 (13 cấu hình Qwen3-VL-4B); GPT cùng đường; LVL-RPT-022 deck họp VI + EN.
**Nổi bật:** Qwen tốt nhất **F1 0,194**, cổng FAIL mọi bậc → **dừng tối ưu Qwen (QĐ 94)**; GPT S2 F1 0,44; GPT S2 + bản đồ top 3: 0,58 trên dev (về sau: dev thổi phồng — 23–24/10).

> **Hình — GPT vs Qwen trên cùng ô ảnh** (LVL-RPT-022 slide 10). **Cách đọc:** cùng 50 ảnh, cùng ô cắt: Qwen 4B recall 0,09 (cột trái), GPT 0,33; GPT trên cả dải cáp precision 0,77 → GPT tìm ~4 lần nhiều vết hơn Qwen → **dừng tối ưu Qwen**.

![2026-10-21](figs/NK-20261021_DUNG_QWEN/w_slide_en_10.png)

### 2026-10-20 — Pipeline chạy thật, Phase 1B không đạt
**Làm gì:** RPT-021; FID-008 v1.2 + code; EXP-040 chạy LineVue với Qwen3-VL-4B + SAM 3 gọi thật; EXP-041 K5 / K9.
**Nổi bật:** nháp Qwen zero-shot trên Gold LineVue **F1 ≈ 0,01**; Andy sửa 20 ảnh mất 45 phút → **nháp có hại → Phase 1B KHÔNG ĐẠT**. Lỗi ở đầu vào + cách hỏi + thước chấm (SAM 3 ép méo 1008², độ phân giải hiệu dụng ~46 px / token > vết 42 px). CA-035: lần thử trước không gọi model thật.

> **Hình — Pipeline thật trên Gold LineVue v1** (LVL-EXP-040). **Cách đọc:** gần như không có cột: nháp Qwen3-VL-4B → SAM 3 đạt ~0 ở 4 / 5 lớp, chỉ deposit F1 ~0,06; đường đứt = ngưỡng 0,5 → **Phase 1B KHÔNG ĐẠT**.

![2026-10-20](figs/NK-20261020_PHASE1B_KHONG_DAT/e40_cold_prf.png)

### 2026-10-19 — Gold LineVue v1, GPT trên LineVue
**Làm gì:** FID-008 v1.0 + `stage1.py` + `pipeline.py`; Stage 1 thật trên CVAT; EXP-036 / 037 / 038; LVL-RPT-019 báo cáo tổng VI + EN.
**Nổi bật:** **Gold LineVue v1** (50 ảnh, 188 vết, đóng băng); GPT phóng dải cáp F1 0,44 (P 0,77 / R 0,31), Qwen 4B 0,07; Qwen 4B prompt mở báo lỗi 20 / 20 ảnh; nháp Qwen → SAM 3 đúng 0 / 16. Mốc deploy 19/10 trễ.

> **Hình — GPT trên Gold LineVue v1** (LVL-RPT-022 slide 8). **Cách đọc:** cột cam trái: GPT nhìn dải cáp phóng ×2 đạt F1 **0,44**; GPT cả khung 0,26; Qwen 4B 0,07 → cắt dải cáp giúp GPT tìm gấp đôi vết (29 → 58), nhưng vẫn sót 130 / 188.

![2026-10-19](figs/NK-20261019_GPT_LINEVUE/w_slide_en_8.png)

### 2026-10-18 — Kiểm nhãn, ảnh mẫu, Class Card
**Làm gì:** FID-014 (kiểm nhãn) / 015 (gợi ý nhãn bằng ảnh mẫu) / 016 (Class Card) APPROVED; EXP-031 / 032 / 033 / 035; QĐ 57 tiến độ tự động (`progress.py`).
**Nổi bật:** DINOv2 cả khung AUROC 0,845 > PatchCore 0,778 > Qwen-kNN 0,612; bỏ phiếu ảnh mẫu 0,6 → 0,888.

> **Hình — Bản đồ bất thường trên LineVue** (LVL-EXP-031). **Cách đọc:** khung trái = AUROC (càng dài càng tốt): DINOv2 cả khung **0,845**, PatchCore 0,778, mốc Qwen-kNN 0,612; khung phải = % ảnh good bị báo nhầm.

![2026-10-18](figs/NK-20261018_DINOV2_PATCHCORE/e31_results.png)

### 2026-10-17 — Đường học Stage 2, bộ sạch LineVue
**Làm gì:** EXP-012 / 013 / 014 (GPU); CONS-024; bộ sạch LineVue 2.230 ảnh + phép chia v4; EXP-017 thử cấp ảnh LineVue.
**Nổi bật:** Stage 2: **200 ảnh / lớp → F1 0,66–0,68**; Qwen 2B point không lớp F1 0,49 (Hydro); 5 lỗi / lớp 0,54–0,64.

> **Hình — Đường học Stage 2** (LVL-EXP-012). **Cách đọc:** trục ngang = số ảnh / lớp. F1 tăng đều từ ~0,31 (10 ảnh) lên **0,66–0,68 (200 ảnh)**, chạm 90 % mức train đủ (đường đứt 0,64) → ~200 ảnh / lớp là đủ dùng.

![2026-10-17](figs/NK-20261017_DUONG_HOC_STAGE2/fig1_curve_aggregate.png)

### 2026-10-12 → 10-16 — Thử từng khâu trên Hydro (không có nhật ký ngày; theo `git log`)
**Làm gì:** EXP-002 (Qwen 2B / 4B trên gold v1) · EXP-003 (SAM 3) · EXP-004 (Qwen trả điểm) · EXP-005 / 006 (sửa nháp Stage 1) · EXP-007 (RF-DETR trên GPU) · EXP-009 (checkpoint Auto_Label làm mốc) · EXP-010 (Stage 2 train lại) · FID-006 / 007 APPROVED · `cvat_client`, `stage2.py`.
**Nổi bật:** box hỏng ở Qwen, điểm hỏng ở SAM 3 (RPT-008); sửa nháp tốn ~6–8 lần thao tác so với vẽ từ đầu (EXP-005); **Stage 2 RF-DETR train lại F1 0,641–0,655 vs zero-shot Qwen 0,07–0,09** (EXP-010) → hướng "model riêng dự án" mạnh hơn zero-shot rõ rệt.

> **Hình — Zero-shot vs model train trên nhãn Hydro** (LVL-RPT-011). **Cách đọc:** cột xám Qwen 2B zero-shot 0,33; các cột màu = model có train 0,63–0,70 → **model riêng dự án mạnh gấp ~2 lần**. (Hình tính box không phân lớp, IoU 0,3; số ở ý trên tính theo lớp nên zero-shot thấp hơn.)

![2026-10-12](figs/NK-20261012_STAGE2_TRAIN_VS_ZEROSHOT/fig7_trained_vs_zeroshot.png)

### 2026-10-11 — Làm lại sạch theo 3 slide James, 6 FID
**Làm gì:** làm lại từ đầu theo slide James; kế hoạch end-to-end; FID-001…005, 009 APPROVED; code + 118 test; chép đủ 4.798 ảnh Hydro; EXP-001 đo Qwen3-VL.
**Nổi bật:** **zero-shot Qwen3-VL-2B trên Hydro F1 0,306 vs GPT 0,744**, AUROC ảnh 0,5; 2,19 s / lượt, VRAM 4,4 GB. Andy: mọi yêu cầu chỉ dựa vào `docs/records/source/`.

> **Hình — F1 trên Hydro G-579** (LVL-EXP-001). **Cách đọc:** thanh càng dài càng tốt. Qwen3-VL-2B tại chỗ **30,6** (cam) kém xa GPT **74,4** (tím) và model có train 78–80 (xám).

![2026-10-11](figs/NK-20261011_QWEN_VS_GPT/fig1_f1_models.png)

### 2026-10-10 — Khởi tạo dự án
**Làm gì:** tạo repo LVL từ template ISO, chép hồ sơ CAL; SRS / kiến trúc / AIMS_MANUAL DRAFT; hook + check_docs + run_exp.
**Nổi bật:** hệ thống hồ sơ kiểm bằng code ngay từ ngày đầu.

> **Hình — Khung pipeline theo 3 slide** (vẽ 11/10, LVL-RPT-001). **Cách đọc:** A cold start (vàng = VLM, xanh = SAM 3, cam = người) → cổng "Good enough?" → B Stage 1 người sửa nháp → C Stage 2 model riêng, chỉ giữ khi tốt hơn trên gold.

![2026-10-10](figs/NK-20261010_KHOI_TAO_PIPELINE/pipeline_e2e.png)

### 2026-10-09 — Đề bài
James gửi **3 slide**: cold start cho lớp mới (VLM + SAM 3 + gold, "never trained on") → vòng 2 stage với model pre-label riêng dự án (giữ khi tốt hơn trên gold) → Phase 1: thử GPT, đo VLM Qwen tại chỗ, pipeline một người dùng. Nguồn: `docs/records/source/20261009_james_slides/`.

> **Hình — Đề bài: 3 slide James.** **Cách đọc:** slide 1 cold start lớp mới (VLM + SAM 3 + gold, gold không bao giờ train) → slide 2 vòng 2 stage với model pre-label riêng → slide 3 việc Phase 1.

![2026-10-09](figs/NK-20261009_DE_BAI/all.jpg)

---

## Phần C — Danh mục hình (`figs/`)
| Hình | Nội dung | Dữ liệu | Script |
|---|---|---|---|
| [H1](figs/H1_C1_001_00_muc.png) | C1:001_00 — 1 vết, 2 lớp, mức theo lượt | `cable_1.json` | [leak_figs.py](scripts/leak_figs.py) |
| [H2](figs/H2_khung_dung_chung_cum4.png) | khung dùng chung + chuỗi cụm 4 | `cable_1.json` | [leak_figs.py](scripts/leak_figs.py) |
| [H3b](figs/H3b_cung_vet_khac_luot.png) | cùng vết, 2 lượt (A02 27 / A03 18) | `cable_1.json` | [h3b.py](scripts/h3b.py) |
| [H4](figs/H4_ro_theo_cach_chia.png) + [json](figs/H4_leak_sim.json) | rò theo 3 cách chia | `cable_{1,2,3}.json` | [leak_sim.py](scripts/leak_sim.py) → [leak_figs.py](scripts/leak_figs.py) |
| [H5](figs/H5_mot_vet_ba_luot.png) | 1 vết, 3 lượt mặt B | `cable_1.json` | [h5.py](scripts/h5.py) |
| [H6](figs/H6_A02_vs_A03.png) | 001_00 theo khung + khác lượt | `cable_1.json` | [h6.py](scripts/h6.py) |

**Hình minh hoạ từng ngày** (thêm 2026-10-30, Andy Tin #163). Mỗi ngày có một thư mục `figs/NK-<ngày>_<TÊN>/`; hình chép nguyên byte từ báo cáo gốc LVL (`D:\LineVue_Label\…`, chỉ đọc) hoặc AutoLine; chi tiết xem trong báo cáo gốc.
| Ngày | Thư mục | Hình gốc |
|---|---|---|
| tổng | [NK-TONG_QUAN_DU_AN](figs/NK-TONG_QUAN_DU_AN/) | vẽ mới: [hanh_trinh_du_an.py](scripts/hanh_trinh_du_an.py) |
| 29/10 | [NK-20261029_EDA_LINEVUE](figs/NK-20261029_EDA_LINEVUE/) | AutoLine EXP-000 `linevue_cum_theo_video.png` |
| 28/10 | [NK-20261028_CHUAN_HYDRO_7_LOP](figs/NK-20261028_CHUAN_HYDRO_7_LOP/) | LVL-RPT-036 `fig3_lop_hydro.png` |
| 27/10 | [NK-20261027_NHAP_CHUA_TOT](figs/NK-20261027_NHAP_CHUA_TOT/) | LVL-RPT-034 `fig2_p_r_theo_k.png` |
| 26/10 | [NK-20261026_RECALL_THEO_K](figs/NK-20261026_RECALL_THEO_K/) | LVL-RPT-032 `fig6_recall_theo_k.png` |
| 25/10 | [NK-20261025_RFDETR_O_DAI_CAP](figs/NK-20261025_RFDETR_O_DAI_CAP/) | LVL-RPT-032 `fig5_rfdetr_2x2.png` |
| 24/10 | [NK-20261024_GT3_NHAP_TIM_1_PHAN_4](figs/NK-20261024_GT3_NHAP_TIM_1_PHAN_4/) | LVL-RPT-030 `fig1_gt3_precision_recall.png` |
| 23/10 | [NK-20261023_DOI_THUOC_DOI_F1](figs/NK-20261023_DOI_THUOC_DOI_F1/) | LVL-EXP-048 `f1_rulers.png` |
| 22/10 | [NK-20261022_CAN_THUOC_DOC_LAP](figs/NK-20261022_CAN_THUOC_DOC_LAP/) | LVL-RPT-022 slide 13 |
| 21/10 | [NK-20261021_DUNG_QWEN](figs/NK-20261021_DUNG_QWEN/) | LVL-RPT-022 slide 10 |
| 20/10 | [NK-20261020_PHASE1B_KHONG_DAT](figs/NK-20261020_PHASE1B_KHONG_DAT/) | LVL-EXP-040 `e40_cold_prf.png` |
| 19/10 | [NK-20261019_GPT_LINEVUE](figs/NK-20261019_GPT_LINEVUE/) | LVL-RPT-022 slide 8 |
| 18/10 | [NK-20261018_DINOV2_PATCHCORE](figs/NK-20261018_DINOV2_PATCHCORE/) | LVL-EXP-031 `e31_results.png` |
| 17/10 | [NK-20261017_DUONG_HOC_STAGE2](figs/NK-20261017_DUONG_HOC_STAGE2/) | LVL-EXP-012 `fig1_curve_aggregate.png` |
| 12–16/10 | [NK-20261012_STAGE2_TRAIN_VS_ZEROSHOT](figs/NK-20261012_STAGE2_TRAIN_VS_ZEROSHOT/) | LVL-RPT-011 `fig7_trained_vs_zeroshot.png` |
| 11/10 | [NK-20261011_QWEN_VS_GPT](figs/NK-20261011_QWEN_VS_GPT/) | LVL-EXP-001 `fig1_f1_models.png` |
| 10/10 | [NK-20261010_KHOI_TAO_PIPELINE](figs/NK-20261010_KHOI_TAO_PIPELINE/) | LVL-RPT-001 `pipeline_e2e.png` |
| 09/10 | [NK-20261009_DE_BAI](figs/NK-20261009_DE_BAI/) | `docs/records/source/20261009_james_slides/all.jpg` |

Chạy lại (ví dụ): `python -I "docs/records/Andy_Note/Main reports/scripts/leak_sim.py" out.json` rồi `python -I ".../leak_figs.py" <thư_mục_hình> out.json`. Script chỉ đọc `D:\AutoLine\data\raw\cableinspect_ad\`.
