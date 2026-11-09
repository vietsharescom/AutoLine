# ALN-REF-018 — Đặc tả kỹ thuật (Technical Specification) cho model: DETECT lỗi gì · ĐẶT TÊN gì
ID: ALN-REF-018 | Version: v0.3 | Status: DRAFT — trình Andy | Date: 2026-11-09
Truy vết: SRS-DATA-001 / 002 / 003 · SRS-CS-004 · QĐ 9 / 82 / 84 / 138 / 164 / 173 / 175 · bước pipeline 2 (Define class) + 8 · Word: [ALN-REF-018_DAC_TA_v0.3.docx](ALN-REF-018/ALN-REF-018_DAC_TA_v0.3.docx)
Nguồn: [REF-015](ALN-REF-015_20261101_CHUAN_7_LOP_CO_HINH.md) chuẩn Hydro 7 lớp + mức S1 (APPROVED QĐ 82) · [REF-017](ALN-REF-017_20261108_CLASS_CARD_LINEVUE_V0.md) Class Card LineVue (APPROVED QĐ 175) · [REF-016](ALN-REF-016_20261107_PROTOCOL_VE_BOX_LINEVUE_V1.md) cách vẽ box · [RPT-028](../reports/ALN-RPT-028_20261106_GPT_THAY_GI_SO_DINH_NGHIA/README.md) GPT gọi tên đúng bao nhiêu · [RPT-031](../reports/ALN-RPT-031_20261106_BAN_DO_DAC_TRUNG_TEN_GPT/README.md) tên GPT tự dùng · EXP-044 bề rộng sợi · EXP-047 ngưỡng nhìn · EXP-064 vỡ mảnh
Dự án: AutoLine (project_id: autoline) · Andy phiên 31: *"model detect cũng phải có standard specification technical … 2 phần chính 1. detect lỗi gì 2. đặt tên gì … cột yêu cầu thông số kỹ thuật từng defect … cái nào đã có cái nào chưa … ngưỡng nào chưa có … dự tính làm gì"*

> **BẢNG YÊU CẦU KỸ THUẬT (một bảng, 3 tầng, có ngưỡng + link ảnh / tài liệu):** [ALN-REF-018_TIEU_CHUAN_KY_THUAT.xlsx](ALN-REF-018/ALN-REF-018_TIEU_CHUAN_KY_THUAT.xlsx) — sinh từ nguồn duy nhất [configs/tieu_chuan_ky_thuat.yaml](../../../configs/tieu_chuan_ky_thuat.yaml) bằng `python scripts/tieu_chuan.py` (test `tests/test_tieu_chuan.py` chặn link chết / trùng mã). **Đổi ngưỡng = sửa YAML**, không sửa tay Excel.

## 0. Quy ước đo (áp cho mọi dòng)
- **Đơn vị = bề rộng 1 sợi** (để không phụ thuộc camera / độ phóng): LineVue cáp A **69 px** · B **56 px** · C **44 px** / sợi (EXP-044, V0, khoá sha QĐ 164). 1/3 sợi ≈ 23 / 19 / 15 px · 0,5 sợi ≈ 35 / 28 / 22 px.
- **Nhóm (REF-017):** **A** = lớp lỗi, luôn vẽ box · **B** = lỗi khi vượt ngưỡng, dưới ngưỡng không vẽ · **C** = tình trạng bề mặt, không box, gắn thẻ cả ảnh · **D** = không phải lỗi, không vẽ.
- **Mức (severity)** = mức Hydro S1 nguyên văn (REF-015). Model hiện **train theo lớp, không tách mức** (QĐ 167); mức do người gán.
- **Ký hiệu trạng thái:** ✅ có, đã duyệt / đã đo · 🟡 có một phần (chữ / ảnh, chưa số) · ❌ chưa có.

## 0b. Ảnh CÓ BOX — nguồn đặc trưng thật của model (Andy: "không có image thì trích xuất đặc trưng thế nào?")
Model **không đọc chữ mô tả** — nó trích đặc trưng từ **ảnh có box người vẽ**. Chữ ở Phần 1 chỉ để người vẽ box thống nhất. Vì vậy mỗi dòng phải có: (1) **ảnh mẫu** để người hiểu · (2) **đủ box trong tập học** để máy học. Bảng dưới = số box LineVue thật đang có trong **tập học** (pilot T11 trừ P17 / P19 + lô L01, nhãn khoá QĐ 138 — [lv_mau.json](ALN-REF-018/hinh/lv_mau.json), sinh bằng [tao_mau_lv.py](ALN-REF-018/tao_mau_lv.py)); ảnh mẫu ở §1.5.

| # | Lớp / dấu hiệu | Ảnh mẫu (§1.5) | Box LineVue trong tập học | Hydro (khởi tạo) | Máy học được chưa? |
|---|---|---|---|---|---|
| 1 | long scratch | Hydro [hy](ALN-REF-018/hinh/hy_long_scratch.png) · LineVue [lv](ALN-REF-018/hinh/lv_long_scratch.png) | **108** (pilot 55 · L01 53) | có | **✅ đủ để bắt đầu** |
| 2 | crushed | [hy](ALN-REF-018/hinh/hy_crushed.png) · [lv](ALN-REF-018/hinh/lv_crushed.png) · [lẫn crush / scratch](ALN-REF-018/hinh/mix_chong_crush_scratch.png) | **18** (12 · 6) | có | 🟡 ít |
| 3 | deposit | [hy](ALN-REF-018/hinh/hy_deposit.png) · [lv](ALN-REF-018/hinh/lv_deposit.png) | **9** (8 · 1) | có | 🟡 rất ít |
| 4 | welded strand | [Hydro Figure 1](ALN-REF-018/hinh/hy_hydro_figure1.png) · [lv](ALN-REF-018/hinh/lv_welded_strand.png) · [welded dọc F079](ALN-REF-018/hinh/F079_welded_doc_day.png) | **1** | có | ❌ gần như chưa |
| 5 | broken strand | [hy](ALN-REF-018/hinh/hy_broken_strand.png) | **0** | có | ❌ (LineVue chưa gặp) |
| 6 | bent strand | [hy](ALN-REF-018/hinh/hy_bent_strand.png) | **0** | có | ❌ |
| 7 | spaced strand | [hy](ALN-REF-018/hinh/hy_spaced_strand.png) | **0** | có | ❌ — cần ảnh LineVue |
| 8 | abrasion | [F147](ALN-REF-018/hinh/F147_dai_dien_abrasion_mai_mon.png) | **0** (31 ảnh Andy đánh dấu, **chưa có box**) | không có lớp | ❌ |
| 9 | vùng dày đặc | [F142](ALN-REF-018/hinh/F142_dai_dien_day_dac_li_ti.png) · [F146](ALN-REF-018/hinh/F146_dai_dien_mix_day_dac_may_tach_tot.png) | chưa tách | — | ❌ |
| 10–12 | nhóm B (scratch nhỏ · vệt sáng · crushed nhẹ) | [scratch nhỏ](ALN-REF-018/hinh/scratch_rat_nho_nguong.png) · [F118](ALN-REF-018/hinh/F118_nguong_sang_cham_den_be_mat_tho.png) | lẫn trong long scratch | — | 🟡 ranh giới chưa rõ |
| 13–20 | **không lỗi** (mốc · chấm biên · thô · khe bụi · biến màu · oxy hoá · phản sáng · phụ kiện) | [F120](ALN-REF-018/hinh/F120_scratch_vs_cham_den_bui.png) · [F126](ALN-REF-018/hinh/F126_not_den_hang_deu_sang_nhe.png) · [F141](ALN-REF-018/hinh/F141_dai_dien_linevue_cham_bien_scratch_dut.png) · [khe bụi](ALN-REF-018/hinh/khe_den_bui_linevue.png) · [F136](ALN-REF-018/hinh/F136_discoloration_hong_gi.png) · [oxy hoá](ALN-REF-018/hinh/cap_oxy_hoa_ro_mat.png) | **0 mẫu âm có xác nhận** (chỉ là vùng không vẽ) | — | ❌ → **nguyên nhân box rác** |
**Đọc bảng:** máy hiện chỉ học tốt **long scratch** (108 box). Các lớp khác có **0–18 box** → không đủ ảnh để trích đặc trưng → đây là lý do máy gọi crushed / deposit kém và nhầm rác. **Yêu cầu tối thiểu đề xuất (V3, cần đo đường học):** ≥ 30–50 box / lớp + ≥ 50 mẫu âm có xác nhận, lấy từ các lô Stage 1.

---

## PHẦN 1 — DETECT LỖI GÌ

### 1.1 Lỗi phải báo (nhóm A — luôn vẽ box)
| # | Lớp (mã) | Nguồn | Hình dạng / dấu hiệu nhận | Kích thước · mức (theo sợi) | Sáng / tối / màu / bóng | Vị trí · hướng | Ảnh mẫu | Thông số có chưa | Ngưỡng có chưa | Dự tính làm gì |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | **long scratch** (`long_scratch`) | Hydro + LineVue | rãnh / vạch **mảnh, dài**, chạy **dọc hướng sợi**; có thể đứt quãng | light: bề rộng **< 1/3 sợi** · important: **> 1/3 sợi**. LineVue đo: trung vị box GPT "scratch" 19 × 128 px, dài / rộng ≈ 5,4 | thường **vạch sáng** (phản xạ) trong rãnh giữa sợi | dọc sợi; vết đứt quãng **khe ≤ 0,5 sợi → 1 box**, > 0,5 → tách box (QĐ 164 / REF-016) | ✅ REF-015 + REF-017 | 🟡 định nghĩa + mức có; chiều dài tối thiểu để báo **chưa** | ❌ ngưỡng "nhỏ nhất phải báo" (nhóm B dòng 12) | đo chiều dài tối thiểu trên vết Andy giữ / bỏ (EXP-047 v0.8, đo bằng mask SAM 3 thay đốm) |
| 2 | **crushed** (`crushed`) | Hydro + LineVue | sợi **bị ép bẹp / lõm / biến dạng do lực nén**; **phải thấy biến dạng** (QĐ 138 — không thấy biến dạng → long scratch) | light: vùng ép **< 1 sợi** · important: **> 1 sợi** | lõm tạo vùng tối / mép sáng bất thường | cục bộ trên sợi | ✅ REF-015 · REF-017 (ảnh lẫn crush + scratch) | 🟡 | ❌ ngưỡng "biến dạng đủ để gọi crushed" | Nhánh D EXP-047 (tín hiệu hình học crushed ↔ scratch); hiện 18 crushed / 48 scratch trong pilot + L01 |
| 3 | **deposit** (`deposit`) | Hydro + LineVue | **lớp vật liệu bám phủ lên** sợi, ranh giới rõ, có độ dày / khối; sợi dưới còn nguyên; sém nhiệt nhẹ chưa hư kim loại vẫn là deposit | light: **< 1 sợi** · important: **> 1 sợi** | thường **tối**, có khối, có thể có mép sáng | bám trên bề mặt | ✅ | 🟡 | ❌ ranh giới với **mốc / bụi** (D) và với **welded** (H-02 UNRESOLVED) | ảnh mẫu cặp deposit ↔ mốc do Andy chỉ (REF-017 §3.3 đã có mốc); kiểm H-02 |
| 4 | **welded strand** (`welded_strand`) | Hydro + LineVue | **kim loại chảy do nhiệt** làm sợi dính / rỗ / đứt tại chỗ hàn. LineVue có dạng **welded dọc theo dây** ("cực quan trọng" — Andy F079) | superficial: từng sợi còn nhận ra · partial: **sợi dính liền** · deep: **một sợi bị đứt rời do chảy** | bề mặt **chảy, bóng, rỗ**, có thể sém | bất kỳ; LineVue: chạy dọc | ✅ Hydro Figure 1 · REF-017 F079 | 🟡 | ✅ **không bao giờ loại vì mờ / dưới ngưỡng** (REF-017: lớp cần recall cao) | thêm ảnh mẫu welded LineVue (hiện 4 vết) |
| 5 | **broken strand** (`broken_strand`) | Hydro | sợi **đứt / bị cắt**, kể cả đoạn sợi **lòi ra ngoài** cáp | partial: còn nối · complete: đứt hẳn, còn tại chỗ · extracted: đứt, một phần nằm ngoài cáp | đầu sợi đứt, khe tối | bất kỳ | ✅ REF-015 | ✅ (Hydro) | ✅ mức S1 (chữ) | LineVue **chưa gặp** → giữ chuẩn Hydro; thêm ảnh khi Stage 1 gặp |
| 6 | **bent strand** (`bent_strand`) | Hydro | một sợi **cong / lệch** khỏi đường đi; **cong / gập ngay tại khe** (khe hình thang) | light: lệch **< 1 sợi** · important: **> 1 sợi** | — | tại khe giữa sợi | ✅ REF-015 | ✅ (Hydro, H-01 T01 16 / 18) | ✅ mức S1 (chữ) | LineVue chưa gặp |
| 7 | **spaced strand** (`spaced_strand`) | Hydro | **khe hở bất thường giữa 2 sợi liền kề**, 2 sợi **vẫn song song**, sợi nguyên | light: hở nhẹ, **không thấy lớp sợi bên dưới** · important: **thấy lớp sợi bên dưới** | khe **tối** | giữa 2 sợi, dọc cáp | ✅ REF-015 (Hydro) · ❌ LineVue | 🟡 tiêu chí chữ có; **độ rộng khe (px / sợi) chưa đo** | ❌ ngưỡng khe "bình thường vs bất thường" cho LineVue | Andy chỉ 3–5 ảnh LineVue có / không hở → đo độ rộng khe theo sợi; phân biệt với **khe đen bụi** (D, dòng 16) |
| 8 | **abrasion** (`abrasion`) — **lớp do Andy thêm** (không có ở Hydro) | LineVue | **mảng sáng / mài phẳng** trên một vùng, ít cạnh sắc, **không biến dạng sợi** | GPT "abrasion" LineVue: box to, trung vị 84 × 357 px (≈ 1,2–1,5 × 5 sợi) | **sáng / bóng mờ** | thường **gần kẹp / bu-lông** | ✅ REF-017 F147 · 31 ảnh Andy đánh dấu (RPT-030 v3) | 🟡 | ❌ ranh giới với **vệt sáng nhẹ** (B dòng 13) | chưa có trong model 4 lớp → quyết đưa vào bộ lớp v1 (ALN-195) + gom ảnh |
| 9 | **vùng dày đặc** (`region`, kiểu COCO iscrowd) | LineVue | **nhiều vết li ti cùng loại** sát nhau | ≥ 3 vết cùng lớp, khe ≤ 0,5 sợi (EXP-062 F) | — | — | ✅ REF-017 F142 / F146 | 🟡 quy ước vẽ có (REF-016 V8 / V8b) | 🟡 | chấm theo vùng (ALN-210) — sau bàn giao |

### 1.2 Lỗi báo khi vượt ngưỡng (nhóm B)
| # | Dấu hiệu | Hình dạng | Sáng / tối | Ngưỡng báo | Có chưa | Dự tính |
|---|---|---|---|---|---|---|
| 10 | **scratch rất nhỏ / đứt quãng** | vạch rất mảnh, ngắn, có thể đứt | sáng nhẹ (do phản xạ) | dài ≥ ? sợi · rộng ≥ ? | 🟡 ảnh + lời Andy ("dưới ngưỡng này thì không cho là lỗi"); ❌ số | EXP-047 v0.8 (đo lại bằng mask) |
| 11 | **mòn nhẹ / vệt sáng nhẹ** | mảng sáng nhỏ, không rõ cạnh | hơi sáng hơn bình thường | độ sáng / diện tích ≥ ? | 🟡 ảnh F118 ("hơi sáng chưa phải abrasion"); ❌ số | EXP-047 v0.8 |
| 12 | **crushed nhẹ** | lõm rất nhẹ | — | biến dạng ≥ ? | ❌ | EXP-047 nhánh D |

### 1.3 Không phải lỗi — không báo (nhóm C / D) — model phải học BỎ QUA
| # | Dấu hiệu | Nhóm | Hình dạng / màu | Phân biệt với lỗi nào | Ảnh mẫu | Có chưa | Dự tính |
|---|---|---|---|---|---|---|---|
| 13 | **chấm đen / bụi / mốc** | D | chấm tròn / méo, rời, **chỉ tối**, không mép sáng, không độ dày | deposit (có khối, ranh giới rõ) | ✅ F120 · F126 · F141 | 🟡 ảnh có; **đo cho thấy "tối hơn" KHÔNG tách được** (ô không lỗi còn tối hơn — EXP-047) | thêm **mẫu âm có xác nhận** vào tập học (58 ô EXP-047 sẵn) |
| 14 | **chấm đen dọc biên cáp** | D | dãy chấm sát mép cáp | scratch biên | ✅ F141 | 🟡 | như 13 |
| 15 | **bề mặt thô / gồ ghề** | C | nhiều chấm đen li ti phủ đều | — | ✅ F118 | 🟡 | thẻ cả ảnh |
| 16 | **khe đen bụi giữa 2 sợi** | D | khe tối do bụi bám lâu ngày | **spaced strand** (khe hở thật, thấy lớp dưới) | ✅ REF-017 | 🟡 | cặp ảnh khe bụi ↔ spaced (cùng việc dòng 7) |
| 17 | **discoloration (biến màu hồng / gỉ nhẹ)** | C | đổi màu một vùng, không hư bề mặt | deposit | ✅ F136 | 🟡 | thẻ cả ảnh |
| 18 | **oxy hoá / rỗ mặt** | C (tạm) | mờ, rỗ li ti | abrasion | ✅ REF-017 | 🟡 | chờ Andy chốt C hay A |
| 19 | **bóng / phản sáng** | D | vệt sáng theo ánh đèn, đổi theo khung | scratch (sáng) | ❌ ảnh riêng | ❌ | dùng khung liền kề: phản sáng đổi vị trí, vết thật không |
| 20 | **phụ kiện: kẹp, bu-lông, băng dính** | D | vật thể ngoài sợi | abrasion (thường gần kẹp) | 🟡 (RPT-031: "ăn mòn / bẩn" gần kẹp, băng đen) | 🟡 | loại theo mask dải cáp (đã có) + mẫu âm |

### 1.4 Yêu cầu chung để DETECT tốt (không theo lớp)
| Yêu cầu | Có chưa | Ghi chú / dự tính |
|---|---|---|
| Ảnh chuẩn hoá: cắt dải cáp + cùng cỡ sợi | ✅ | Qwen + SAM 3, ô 512 px |
| Cỡ vết nhỏ nhất máy phải thấy | ❌ | vết < 20 px: GPT 0 / 18 (E1); RF chưa đo theo cỡ → đo recall theo cỡ vết |
| Một vết dài = **một box** (không vỡ mảnh) | 🟡 luật gộp ≤ 0,5 sợi có; **máy vẫn vỡ 3–4 mảnh / vết** (EXP-064) | gộp mảnh (ALN-219) |
| Nhãn học vẽ **đúng** đặc tả này | 🟡 pilot vẽ trước REF-017 | gán lại có máy điền sẵn — Andy quyết người làm (QĐ 192) |
| Đủ **mẫu âm** (dòng 13–20) trong tập học | ❌ | gom từ Stage 1 + 58 ô EXP-047 |
| Chấm theo IoU 0,3 (LineVue) + R tâm | ✅ | QĐ 161 |

### 1.5 Ảnh mẫu từng dòng (khung vàng = box người vẽ)
**Hydro — box chuyên gia (REF-015):**

![Hydro long scratch](ALN-REF-018/hinh/hy_long_scratch.png)
*Hydro — long scratch (box chuyên gia).*

![Hydro crushed](ALN-REF-018/hinh/hy_crushed.png)
*Hydro — crushed (box chuyên gia).*

![Hydro deposit](ALN-REF-018/hinh/hy_deposit.png)
*Hydro — deposit (box chuyên gia).*


![Hydro broken strand](ALN-REF-018/hinh/hy_broken_strand.png)
*Hydro — broken strand (box chuyên gia).*

![Hydro bent strand](ALN-REF-018/hinh/hy_bent_strand.png)
*Hydro — bent strand (box chuyên gia).*

![Hydro spaced strand](ALN-REF-018/hinh/hy_spaced_strand.png)
*Hydro — spaced strand (box chuyên gia).*


![Hydro Figure 1 — gồm welded strand](ALN-REF-018/hinh/hy_hydro_figure1.png)
*Hydro Figure 1 (bài báo tr. 2) — ví dụ có welded strand (P).*

**LineVue — box trong tập học (Andy vẽ, nhãn QĐ 138; ghi mã ảnh · cỡ box · mức):**

![LV long scratch](ALN-REF-018/hinh/lv_long_scratch.png)
*Dòng 1 — long scratch (108 box học).*

![LV crushed](ALN-REF-018/hinh/lv_crushed.png)
*Dòng 2 — crushed (18 box học).*

![LV deposit](ALN-REF-018/hinh/lv_deposit.png)
*Dòng 3 — deposit (9 box học).*

![LV welded](ALN-REF-018/hinh/lv_welded_strand.png)

![welded dọc](ALN-REF-018/hinh/F079_welded_doc_day.png)
*Dòng 4 — welded strand (1 box học) · welded dọc dây LineVue (Andy F079 "cực quan trọng").*

![abrasion](ALN-REF-018/hinh/F147_dai_dien_abrasion_mai_mon.png)
*Dòng 8 — abrasion (Andy F147; chưa có box học).*

![dày đặc li ti](ALN-REF-018/hinh/F142_dai_dien_day_dac_li_ti.png)

![dày đặc lẫn](ALN-REF-018/hinh/F146_dai_dien_mix_day_dac_may_tach_tot.png)
*Dòng 9 — vùng dày đặc (F142 cùng loại · F146 lẫn loại).*

![scratch rất nhỏ](ALN-REF-018/hinh/scratch_rat_nho_nguong.png)

![vệt sáng / thô](ALN-REF-018/hinh/F118_nguong_sang_cham_den_be_mat_tho.png)
*Dòng 10–11 / 15 — scratch rất nhỏ (dưới ngưỡng không báo) · vệt sáng nhẹ + bề mặt thô (F118).*

![chấm đen vs scratch](ALN-REF-018/hinh/F120_scratch_vs_cham_den_bui.png)

![nốt đen](ALN-REF-018/hinh/F126_not_den_hang_deu_sang_nhe.png)
*Dòng 13 — mốc / bụi chấm đen: KHÔNG lỗi (F120: "chỉ có 1 là scratch"; F126).*

![chấm biên + scratch đứt](ALN-REF-018/hinh/F141_dai_dien_linevue_cham_bien_scratch_dut.png)

![khe bụi](ALN-REF-018/hinh/khe_den_bui_linevue.png)
*Dòng 14 / 16 — chấm đen dọc biên · khe đen bụi giữa 2 sợi (KHÔNG phải spaced).*

![biến màu](ALN-REF-018/hinh/F136_discoloration_hong_gi.png)

![oxy hoá](ALN-REF-018/hinh/cap_oxy_hoa_ro_mat.png)
*Dòng 17 / 18 — biến màu hồng / gỉ nhẹ · oxy hoá rỗ mặt (thẻ cả ảnh).*

![lẫn crush + scratch](ALN-REF-018/hinh/mix_chong_crush_scratch.png)
*Cặp hay nhầm crushed ↔ long scratch.*

**Chưa có ảnh (phải bổ sung):** spaced / bent / broken trên LineVue · phản sáng (dòng 19) · phụ kiện kẹp / bu-lông (dòng 20) · cặp deposit ↔ mốc đặt cạnh nhau.

---

## PHẦN 2 — ĐẶT TÊN GÌ (để model gọi đúng tên lớp)

### 2.1 Yêu cầu để gọi tên chính xác
| # | Yêu cầu | Vì sao | Có chưa | Dự tính |
|---|---|---|---|---|
| N1 | **Danh sách lớp đóng, có mã** (không cho tên tự do) | GPT tự đặt 29 tên trên Hydro; "gouge" ≈ "scrape" (giống hình 0,97–0,99) | ✅ 7 lớp Hydro + 4 lớp LineVue trong model; ❌ abrasion chưa vào model | chốt **bộ lớp v1** (ALN-195): 7 Hydro + abrasion; không có `other` (QĐ 18) — dùng `uncertain` |
| N2 | **Định nghĩa + dấu hiệu nhận + dấu hiệu loại trừ** từng lớp | để người và máy cùng một nghĩa | ✅ REF-015 / REF-017 (chữ + ảnh) | thêm ảnh LineVue cho spaced / broken / bent |
| N3 | **Luật phân biệt từng cặp hay nhầm** | GPT / RF nhầm nhiều nhất ở cặp | ✅ bent ↔ spaced · spaced ↔ broken · spaced ↔ welded (đã kiểm); ❌ deposit ↔ welded · **crushed ↔ long scratch** · crushed ↔ broken (UNRESOLVED) | kiểm cặp chưa giải bằng bài mù ngắn (Andy) hoặc đặc trưng hình học (EXP-047 D) |
| N4 | **Bảng quy đổi chữ mô tả → mã lớp** (khi GPT nói tự do) | GPT tả "lỗ có kim loại chảy" chứ không nói "welded strand" | 🟡 có thống kê từ khoá (RPT-028 / 031), **chưa thành bảng dùng chạy** | dùng bảng §2.2 → code `ten_lop.py` (test trước) |
| N5 | **Thuộc tính đo kèm** (rộng / dài theo sợi, tỉ lệ, vị trí, khe) để kiểm tên | tên GPT phụ thuộc cỡ box (RPT-031) | 🟡 đo được; chưa nối vào khâu gán tên | dùng làm **luật kiểm** (vd "abrasion" mà box < 1 sợi → cờ) |
| N6 | **Đường thoát `uncertain` + cờ "kiểm"** | không ép tên khi không chắc | ✅ mọi box có cờ "kiểm" (QĐ 136) | giữ |
| N7 | **Model gọi tên học từ nhãn đúng lớp** (RF-DETR đầu lớp) | gọi tên ổn định, 0 USD | 🟡 RF 4 lớp; EXP-029 INCONCLUSIVE (crushed ↔ long scratch) | train lại khi nhãn đồng bộ + thêm lô Stage 1 |
| N8 | **Đo độ chính xác gọi tên** theo lớp, trên gold | biết lớp nào tin được | ✅ GPT trên Hydro / LineVue (bảng §2.3); ❌ RF theo lớp trên E3 | chấm khi nghiệm thu |

### 2.2 Bảng quy đổi chữ GPT → lớp (đề xuất v0, từ khoá thật GPT đã dùng — RPT-028 / 031)
| GPT nói (tiếng Anh) | → Lớp | Kiểm thêm trước khi nhận | Nếu kiểm không qua |
|---|---|---|---|
| *fused · melt · melted · weld · bead · flowing metal · hole with molten metal* | **welded_strand** | sợi **dính / chảy / rỗ** (không chỉ sém mặt) | chỉ sém / phủ mặt → **deposit** + cờ (H-02) |
| *gap · separate · spacing · opening between strands* | **spaced_strand** | 2 sợi **song song**, thấy lớp dưới | khe tối do bụi → **bỏ (D)**; sợi cong tại khe → **bent** |
| *dent · flatten · crush · pressed · deformed* | **crushed** | **thấy biến dạng** (QĐ 138) | không biến dạng → **long_scratch** |
| *scratch · bright line · groove · score* | **long_scratch** | dài / rộng ≥ ~3, dọc sợi | ngắn, rộng → xem gouge |
| *gouge · scrape · nick* | **long_scratch** (mặc định LineVue) | LineVue: gouge ≈ scrape ≈ scratch về hình | có biến dạng → **crushed**; Hydro "gouge" = lỗ tối → kiểm **broken** |
| *deposit · coating · residue · buildup · contamination* | **deposit** | có khối, ranh giới rõ, > chấm | chấm tròn rời chỉ tối → **bỏ (D)** mốc / bụi |
| *abrasion · worn · polished · rubbed* | **abrasion** (LineVue) | vùng **sáng / mài phẳng**, box ≥ ~1 sợi rộng | Hydro "abrasion" phần lớn là **deposit** (RPT-031) → cờ; hơi sáng nhỏ → dưới ngưỡng (B) |
| *broken · cut · snapped · frayed · loose strand* | **broken_strand** | đầu sợi đứt / sợi lòi | chỉ chảy → welded |
| *bent · kinked · misaligned* | **bent_strand** | cong **tại khe** | khe song song → spaced |
| *dirt · stain · spot · dark spot · mold* | **không phải lỗi (D)** | — | — |
| *corrosion · rust · discoloration* | **thẻ cả ảnh (C)** | — | Andy chốt nếu là lỗi |
| bất kỳ chữ khác / phủ định ("no visible …") | **uncertain** | — | người gán |
→ **Ví dụ Andy hỏi:** GPT tả *"a hole with flowing / melted metal"* → khớp từ khoá *melt / flowing metal* → **welded_strand** → kiểm "sợi có dính / chảy thật không" → có: nhận `welded_strand` + mức (superficial / partial / deep theo S1) · không (chỉ sém mặt): đổi `deposit` + cờ "kiểm".

### 2.3 Độ chính xác gọi tên hiện đo được (khi đưa box đúng chỗ — RPT-028, V0)
| Lớp | GPT gọi đúng — Hydro | GPT gọi đúng — LineVue | Nhầm sang |
|---|---|---|---|
| long scratch | **90 %** | **97 %** | — |
| spaced strand | **83 %** | — | — |
| welded strand | 63 % | 3 / 3 | (Hydro) nói "đầu sợi đứt" |
| broken strand | 61 % | — | bent |
| deposit | 59 % | 37 % | — |
| crushed | 33 % | **0 / 99** | **long scratch** (81) |
| bent strand | **11 %** | — | spaced · broken |
Hỏi GPT theo **thuộc tính** ("có khe không", "có ép bẹp không") **kém hơn** chọn thẳng tên (0,25 vs 0,58 — EXP-017) → giữ **chọn tên trong danh sách đóng + bảng quy đổi + luật kiểm**.

---

## 3. Tóm tắt: còn thiếu gì — làm gì
| Thiếu | Ảnh hưởng | Làm gì | Ai |
|---|---|---|---|
| Ngưỡng số nhóm B (scratch nhỏ, vệt sáng, crushed nhẹ) | người vẽ không đều → máy học không đều | EXP-047 v0.8 đo bằng mask SAM 3 | Claude (máy) |
| Spaced strand LineVue: ảnh + độ rộng khe | máy không phân biệt khe bụi ↔ spaced | Andy chỉ 3–5 ảnh → đo khe / sợi | Andy chỉ ảnh, Claude đo |
| Mẫu âm (mốc, bụi, khe đen, phản sáng) trong tập học | **nhiều box rác** (EXP-062) | 58 ô EXP-047 + lô Stage 1, người bấm đúng / sai | cần người xác nhận — Andy quyết |
| Nhãn học vẽ theo REF-017 | máy học ranh giới lệch | gán lại, máy điền sẵn | cần người xác nhận — Andy quyết |
| Abrasion chưa vào model | máy không gọi được abrasion | bộ lớp v1 (ALN-195) | Andy duyệt |
| Bảng quy đổi §2.2 chưa thành code | tên GPT tự do không vào được lớp | `src/autoline/ten_lop.py` + test | Claude, sau khi Andy duyệt bản này |
| Cặp nhầm chưa giải (deposit ↔ welded, crushed ↔ scratch) | tên sai ở 2 cặp này | bài kiểm mù ngắn / đặc trưng hình học | Andy + Claude |

## 5. Khảo sát dữ liệu cáp NGOÀI Hydro / LineVue (09/11 — chỉ đọc, 0 USD)
Script [khao_sat_data_ngoai.py](ALN-REF-018/khao_sat_data_ngoai.py) → [khao_sat_data_ngoai.json](ALN-REF-018/khao_sat_data_ngoai.json); ảnh mẫu có box `ALN-REF-018/hinh/ngoai_*.png`. Nhãn LineVue thật theo sợi: [khao_sat_nhan.json](ALN-REF-018/khao_sat_nhan.json) ([khao_sat_nhan.py](ALN-REF-018/khao_sat_nhan.py)).

### 5.1 Bảng bộ dữ liệu
| Thẻ | Bộ | Ảnh | Lớp nhãn gốc (số box) | Kiểu ảnh | Licence | Liên quan cáp điện? |
|---|---|---|---|---|---|---|
| DS-004 | ds005_transmission_line | 1.185 (640 × 640) | **Defect** 2.798 (1 lớp chung) | **chụp sát dây dẫn nhôm bện — thấy rõ sợi** (giống Hydro / LineVue) | CC BY 4.0 | **CAO** — cùng loại sản phẩm; phải gán lại lớp |
| DS-007 | wire_rope | 16.524 (640 / 1104 × 480) | broken_wire 12.815 · wear 6.525 · mechanical_damage 4.182 · unknown 745 · **bird_caging 661** · **kink 396** | chụp sát **cáp thép** bện; có ảnh **nhiễu muối tiêu do Roboflow tăng cường** | MIT | **VỪA** — cùng cấu trúc bện, khác vật liệu; nhiều ảnh là bản tăng cường |
| DS-008 | araz | 1.980 (800 × 800) | broken_cable 2.023 | **drone chụp xa** — dây vài px, không thấy sợi | CC BY 4.0 | **THẤP cho robot chụp sát**; hợp tầng "chụp xa" sau này |
| DS-005 | ds006_high_voltage_lines | 1.278 (540 × 960) | Metal_Cable 404 · Stains 400 · Cracks 86 | dây nằm trên nền đá, nhìn từ trên | CC BY 4.0 | **THẤP** — "Metal_Cable" là vật thể, không phải lỗi |
| DS-009 | Kinectrics sector 2 | 2.496 | Corrosion · Pitting · crack · hole … (11 lớp) | **ống**, không phải cáp | CC BY 4.0 | chỉ đánh giá lớp mới (không train) |

![DS-004 transmission line](ALN-REF-018/hinh/ngoai_DS-004_Defect.png)
*DS-004 — dây dẫn nhôm bện chụp sát, box "Defect": sợi đứt / hư / bám bẩn — cùng loại sản phẩm với LineVue / Hydro.*

![DS-007 bird caging](ALN-REF-018/hinh/ngoai_DS-007_bird_caging.png)
*DS-007 — bird caging (sợi bung ra ngoài): lớp chưa có trong chuẩn.*

![DS-007 kink](ALN-REF-018/hinh/ngoai_DS-007_kink.png)
*DS-007 — kink (gập / xoắn méo cáp): lớp chưa có trong chuẩn.*

![DS-007 broken wire](ALN-REF-018/hinh/ngoai_DS-007_broken_wire.png)
*DS-007 — broken wire (≈ broken strand); thấy nhiễu muối tiêu do tăng cường ảnh.*

![DS-007 wear](ALN-REF-018/hinh/ngoai_DS-007_wear.png)
*DS-007 — wear (mòn ≈ abrasion).*

![DS-008 broken cable](ALN-REF-018/hinh/ngoai_DS-008_broken_cable.png)
*DS-008 — drone chụp xa: đứt / bung cả dây — tầng ảnh khác.*

![DS-005 stains](ALN-REF-018/hinh/ngoai_DS-005_Moderate_condition_Stains.png)
*DS-005 — dây nằm trên đất, box ôm cả dây — ít giá trị cho detect vết.*

### 5.2 Khác biệt → điều chỉnh chuẩn
| Điểm | Phát hiện | Điều chỉnh chuẩn chung |
|---|---|---|
| **Tầng ảnh (khoảng cách chụp)** | 2 nhóm: **chụp sát** (thấy sợi: LineVue · Hydro · DS-004 · DS-007) vs **chụp xa** (drone, dây vài px: DS-008 · DS-005) | thêm tham số **tầng ảnh**: chụp sát → đo theo **bề rộng sợi**; chụp xa → đo theo **đường kính cáp**. Lớp vết nhỏ (scratch, crushed) **chỉ áp cho chụp sát** |
| **Vật liệu** | nhôm bện (LineVue / Hydro / DS-004) vs thép bện (DS-007) | ghi vào **hồ sơ bộ** (tầng 3); định nghĩa hình học (đứt, bung, gập) dùng chung |
| **Lớp mới** | **bird caging** (sợi bung lồng chim) · **kink** (gập xoắn) · **wear** (≈ abrasion) · **broken cable** (đứt cả dây — chụp xa) · **corrosion** (Andy đã thấy 5 ảnh LineVue "khác"; DS-009 ống) | đề xuất thêm vào danh sách lớp chung: `bird_caging` · `kink` · `corrosion`; `wear` → gộp `abrasion`; `broken_cable` → tầng chụp xa |
| **Quy đổi nhãn** | DS-007 broken_wire → `broken_strand` · mechanical_damage → `crushed` (cần xem) · wear → `abrasion` · bird_caging / kink → lớp mới · DS-004 "Defect" → **phải gán lại lớp** | bảng quy đổi từng bộ (tầng 3) |
| **Chất lượng nhãn** | DS-004 chỉ 1 lớp; DS-007 nhiều ảnh tăng cường (trùng gốc) | khử trùng (dHash) + gán lại lớp có người xác nhận trước khi train |
| **Dải cỡ box** | px rất khác (DS-004 trung vị 50 × 90 · DS-007 53 × 80 · DS-008 154 × 480 ở ảnh 640–800) | **chưa đo px / sợi** cho bộ ngoài → việc kế: đo bề rộng sợi (DS-004 / 007) rồi quy về đơn vị sợi |

### 5.3 Đề xuất dùng
1. **DS-004 — ĐỂ SAU** (Andy 09/11: "để sau. không giống lắm" — link `universe.roboflow.com/james-hif1g/transmission-line-za0xt`, ảnh kéo giãn 640 × 640). Ghi cũ: (cùng sản phẩm, 2.798 box): gán lại lớp theo chuẩn (máy điền sẵn + người xác nhận) → nguồn lớn nhất cho broken / deposit / strand damage + mẫu đa dạng.
2. **DS-007** (lấy mẫu có chọn, khử ảnh tăng cường): nguồn cho **bird caging · kink · broken · wear** — các lớp LineVue không có.
3. **DS-008 / DS-005**: để cho tầng "chụp xa" sau này, không trộn vào model chụp sát.
4. **DS-009**: giữ đánh giá lớp mới (không train).
Licence CC BY 4.0 / MIT — cần Andy xác nhận dùng (luật dự án: licence hỏi Andy trước). Mọi gộp: train gộp, **chấm riêng LineVue**, giữ nếu LineVue không kém đi.

## 4. Lịch sử
| Phiên bản | Ngày | Thay đổi |
|---|---|---|
| v0.3 DRAFT | 2026-11-09 | Andy: "MỤC ĐÍCH … DÂY CÁP … KHẢO SÁT … THÊM CLASSES … THÊM DATASET" → §5 khảo sát 5 bộ ngoài (DS-004 / 005 / 007 / 008 / 009): lớp · số box · kiểu ảnh · licence · 7 tấm ảnh mẫu · khác biệt (tầng ảnh chụp sát / xa · vật liệu · lớp mới bird caging / kink / corrosion) · đề xuất dùng |
| v0.2 DRAFT | 2026-11-09 | Andy: "BÁO CÁO CHƯA CÓ HÌNH ẢNH LINK BOX … KHÔNG CÓ IMAGE THÌ TRÍCH XUẤT ĐẶC TRƯNG THẾ NÀO?" → §0b bảng ảnh + **số box học thật theo lớp** (long scratch 108 · crushed 18 · deposit 9 · welded 1 · còn lại 0) · §1.5 ảnh mẫu có box (6 Hydro + 4 tấm LineVue cắt từ tập học + 13 ảnh REF-017) · danh sách ảnh còn thiếu |
| v0.1 DRAFT | 2026-11-09 | Andy phiên 31: đặc tả kỹ thuật 2 phần (detect · đặt tên) — tổng hợp REF-015 / 016 / 017 + RPT-028 / 031 + EXP-044 / 047 / 064; 20 dòng dấu hiệu, 8 yêu cầu gọi tên, bảng quy đổi chữ GPT → lớp |
