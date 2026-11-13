# ALN-REF-018 — Đặc tả kỹ thuật (Technical Specification) cho model: DETECT lỗi gì · ĐẶT TÊN gì
ID: ALN-REF-018 | Version: v0.7 | Status: DRAFT — trình Andy | Date: 2026-11-09
Truy vết: SRS-DATA-001 / 002 / 003 · SRS-CS-004 · QĐ 9 / 82 / 84 / 138 / 164 / 173 / 175 · bước pipeline 2 (Define class) + 8 · Word: [ALN-REF-018_DAC_TA_v0.3.docx](ALN-REF-018/ALN-REF-018_DAC_TA_v0.3.docx)
Nguồn: [REF-015](ALN-REF-015_20261101_CHUAN_7_LOP_CO_HINH.md) chuẩn Hydro 7 lớp + mức S1 (APPROVED QĐ 82) · [REF-017](ALN-REF-017_20261108_CLASS_CARD_LINEVUE_V0.md) Class Card LineVue (APPROVED QĐ 175) · [REF-016](ALN-REF-016_20261107_PROTOCOL_VE_BOX_LINEVUE_V1.md) cách vẽ box · [RPT-028](../reports/ALN-RPT-028_20261106_GPT_THAY_GI_SO_DINH_NGHIA/README.md) GPT gọi tên đúng bao nhiêu · [RPT-031](../reports/ALN-RPT-031_20261106_BAN_DO_DAC_TRUNG_TEN_GPT/README.md) tên GPT tự dùng · EXP-044 bề rộng sợi · EXP-047 ngưỡng nhìn · EXP-064 vỡ mảnh
Dự án: AutoLine (project_id: autoline) · Andy phiên 31: *"model detect cũng phải có standard specification technical … 2 phần chính 1. detect lỗi gì 2. đặt tên gì … cột yêu cầu thông số kỹ thuật từng defect … cái nào đã có cái nào chưa … ngưỡng nào chưa có … dự tính làm gì"*

> **⭐ QĐ 262 (2026-11-12): FILE CHÍNH DUY NHẤT = [ALN-REF-018_TIEU_CHUAN_KY_THUAT_V2.xlsx](ALN-REF-018/ALN-REF-018_TIEU_CHUAN_KY_THUAT_V2.xlsx) — sheet đầu `BANG_CHINH` (lớp × chỉ tiêu: HYDRO · LINEVUE · CHUẨN CHUNG · Tầng). Andy sửa thẳng trong Excel; code đọc qua `src/autoline/tieu_chuan.py` (test `tests/test_bang_chinh.py`). Bảng v1 bên dưới = lịch sử.**
>
> ~~BẢNG YÊU CẦU KỸ THUẬT (một bảng, 3 tầng, có ngưỡng + link ảnh / tài liệu):~~ (v1, lịch sử) [ALN-REF-018_TIEU_CHUAN_KY_THUAT.xlsx](ALN-REF-018/ALN-REF-018_TIEU_CHUAN_KY_THUAT.xlsx) — sinh từ nguồn duy nhất [configs/tieu_chuan_ky_thuat.yaml](../../../configs/tieu_chuan_ky_thuat.yaml) bằng `python scripts/tieu_chuan.py` (test `tests/test_tieu_chuan.py` chặn link chết / trùng mã). **Đổi ngưỡng = sửa YAML**, không sửa tay Excel.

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

### 1.6 Nhóm BỀ MẶT — định nghĩa ĐO ĐƯỢC (v0.5, Andy phiên 32)
Andy: *"tiêu chuẩn chưa làm gì sơ sài … abrasion đã định nghĩa chưa? … bề mặt LineVue có nhiều vùng thô ráp không nhận dạng rõ là gì … vùng bóng mờ nhô lên … bề mặt xù xì … vết dơ bụi nhầm lẫn với cặn đen deposit"*.

**Trả lời ngắn:** abrasion **mới có định nghĩa bằng chữ** (REF-017: "mảng sáng / mài phẳng, ít cạnh sắc, không biến dạng sợi"), **chưa có số**. Lần này đo được số trên 29 vùng abrasion + 26 deposit Andy đã đặt lớp, so với 139 cửa sổ nền bình thường. Bụi / thô / bóng mờ nhô lên: **chưa có vùng nào được xác nhận** → chỉ có đặc tính đề xuất, chưa có ngưỡng.

**Cách đo** ([dac_tinh_be_mat.py](ALN-REF-018/dac_tinh_be_mat.py) → [dac_tinh_be_mat.json](ALN-REF-018/dac_tinh_be_mat.json), CPU, 0 USD, V0): vùng = box GPT LineVue có lớp Andy (RPT-030 v3); nền = cửa sổ 1,2 × 5 sợi trong dải cáp 25 ảnh pilot, không chạm box. Mọi số **so với vành 0,5 sợi quanh box** (khử khác ánh sáng giữa video). 7 đặc tính mới:

| Đặc tính | Đo gì | Để nhận ra |
|---|---|---|
| Độ đồng hướng vân (có sẵn) | sợi còn song song đều không (trong / vành; 1 = như xung quanh) | abrasion / deposit **phá vân**; bóng tự nhiên **không phá** |
| Bóng mịn | tỉ lệ điểm vừa sáng (> p75 vành) vừa mịn (gradient thấp) | mặt bị mài bóng |
| Độ nhám | năng lượng chi tiết nhỏ < 0,15 sợi | thô ráp / xù xì |
| Mật độ chấm tối | số chấm tối nhỏ (≤ 0,15 sợi) / sợi² | bụi / mốc / rỗ |
| Khối tối | khối tối liền lớn nhất / diện tích box | deposit (một khối) ↔ bụi (rời rạc) |
| Bão hoà · độ đỏ | màu trong − vành | gỉ / biến màu / cặn có màu |
| Độ đều sáng | lệch sáng trong / vành | mảng phẳng đều ↔ lốm đốm |

**Kết quả** (trung vị, p10–p90):

| | Nền bình thường (139) | abrasion (29) | deposit (26) | long scratch (265) |
|---|---|---|---|---|
| Đồng hướng vân | **1,00** (0,99–1,02) | **0,96** (0,78–0,98) | 0,98 (0,78–1,07) | 1,00 (0,96–1,04) |
| Chênh sáng trong − vành | +5,4 (−3,7–+21,8) | **+14,5** (−0,7–+35,7) | **−7,3** (−70–+15) | +3,9 |
| Bóng mịn | 0,12 (0,03–0,41) | 0,14 (0,05–0,25) | 0,03 (0–0,16) | **0,01** (0–0,11) |
| Mật độ cạnh | 1,01 (0,79–1,27) | 1,33 (1,10–1,67) | 1,26 (0,90–2,55) | 1,73 |
| Chấm tối / sợi² | 0,17 (0–2,05) | **4,05** (0–7,6) | 0 (0–10,9) | 0 |
| Khối tối | 0,03 (0–0,06) | 0,02 | 0,01 (0–**0,39**) | 0 |

Độ tách (AUC cặp): **abrasion ↔ nền**: đồng hướng 0,98 · cạnh 0,88 · sáng nổi 0,84 · **abrasion ↔ long scratch**: bóng mịn 0,90 · đồng hướng 0,88 · **abrasion ↔ deposit**: chênh sáng 0,82 · bóng mịn 0,81 · **deposit ↔ nền**: cạnh 0,78 · bóng mịn 0,76 (yếu).

![So sánh đặc tính bề mặt theo lớp](ALN-REF-018/hinh/be_mat_hop_so_sanh.png)
![Mẫu vùng theo lớp (khung vàng = box đo)](ALN-REF-018/hinh/be_mat_mau_theo_lop.png)
*Hàng 1 nền · 2 abrasion · 3 deposit · 4 khác (corrosion) · 5 "không lỗi". Số trên ô: nhám · chấm · khối · bóng · bão hoà.*

**Định nghĩa đo được (DRAFT — Andy duyệt):**

| Dấu hiệu | Định nghĩa bằng số đo | Ngưỡng | Trạng thái |
|---|---|---|---|
| **Bề mặt bình thường** | mọi đặc tính trong p10–p90 nền. Nền **tự nhiên đã có bóng mịn** (p90 0,41) và chấm tối → *sáng / bóng một mình không phải lỗi* | đề xuất: trong dải nền → không box | TẠM (T2-S0) |
| **abrasion** | **sáng hơn xung quanh + phá vân sợi** + nhiều chấm rỗ nhỏ; không đổi hình sợi | cờ: đồng hướng ≤ 0,98 **và** sáng hơn vành **và** bóng mịn ≥ 0,05 | TẠM (T2-S1) — box GPT lỏng, vài box ôm kẹp → đo lại trên box chặt |
| **Bóng đèn / phản sáng** | sáng, mịn, nhưng **vân còn nguyên** (đồng hướng ≈ 1), chạy theo độ cong sợi | đồng hướng ≥ 0,99 → không phải abrasion | TẠM (T2-D4) |
| **Vùng bóng mờ nhô lên** (vệt trắng đục nổi) | trong nhãn Andy v3 đang nằm **trong abrasion** (ảnh hàng 2: vệt trắng cong cắt ngang vân) | — | **CHƯA** — Andy xác nhận abrasion hay riêng (T2-S2) |
| **Bề mặt thô / xù xì** | nhám + chấm **phủ đều cả ảnh**, vân còn | — | **CHƯA** (0 vùng xác nhận). Chồng với abrasion ở "chấm" → tách bằng: thô = đều khắp + vân còn; abrasion = mảng + vân bị phá (T2-S3) |
| **Bụi / chấm đen / mốc** | **nhiều chấm nhỏ rời** (≤ 0,15 sợi), khối tối nhỏ, mỏng, vân còn | — | **CHƯA** (0 vùng xác nhận) (T2-S4) |
| **deposit** | **một khối tối liền**, có mép, che vân bên dưới | khối tối lớn — chưa chốt số (p90 0,39, trung vị 0,01 vì box lỏng) | **CHƯA** (T2-S4) |
| **Biến màu / corrosion** | bão hoà + độ đỏ cao hơn vành | — | **CHƯA** (5 box = 2 chỗ) (T2-S5) |

**Lỗi nhãn phát hiện khi đo** (T2-S6): 1 box deposit thật ra là **băng dính đen trên kẹp** (phụ kiện, D) · 5 box "khác" là 2 chỗ chụp lặp · 1 box "không lỗi" nằm ngoài cáp · nhiều box abrasion ôm cả kẹp.

**Việc kế (máy làm, không giao CVAT — QĐ 192):** (1) loại box ngoài dải / trên phụ kiện bằng mask dải cáp rồi **cắt box sát** (mask SAM 3) → đo lại abrasion / deposit · (2) **lấy mẫu bụi bằng máy**: chấm tối nhỏ trong nền pilot ngoài box → so khối tối / chấm với deposit · (3) kiểm dải nền trên ảnh L01 (ngoài pilot) · (4) Andy chỉ cần trả lời 1 câu: vệt trắng đục nổi = abrasion?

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

## 6. Vùng dày đặc nhiều lỗi lẫn nhau — phân biệt thế nào (so chẩn đoán hình ảnh y khoa)
Andy phiên 32: *"vùng dày đặc và nhiều defect khác nhau làm thế nào model phân biệt … siêu âm hay chụp cắt lớp … lẫn máu, mỡ, xương … khối u … kỹ thuật nào áp dụng cho detect AutoLine?"* — **đây là tư vấn / giả thuyết, chưa phải QĐ; mỗi dòng "thử" cần README EXP Andy duyệt (QĐ 109).**

### 6.1 Y khoa phân biệt được nhờ 6 thứ (không phải nhờ một model "thông minh hơn")
| # | Y khoa làm gì | Ví dụ |
|---|---|---|
| Y1 | **Thang đo vật lý chuẩn hoá** — cùng một mô cho cùng một số trên mọi máy | CT: mỡ ≈ −100 HU · máu ≈ +40 · xương > +400 → tách được bằng ngưỡng trước khi cần AI |
| Y2 | **Bản đồ giải phẫu (vị trí + bình thường trông thế nào)** | gan ở đâu, mạch chạy thế nào; khối u = chỗ **lệch khỏi giải phẫu bình thường** |
| Y3 | **Tô từng điểm ảnh (segmentation)**, không vẽ box | U-Net / nnU-Net: mỗi pixel một loại mô → vùng chồng nhau vẫn tách được; box chỉ suy ra sau |
| Y4 | **Bộ mô tả chuẩn → xếp loại** | BI-RADS / LI-RADS: bác sĩ ghi bờ, hình, độ đậm, mạch máu… rồi **luật** quy ra loại 1–5, có loại "chưa xác định" |
| Y5 | **Nhiều lát / nhiều pha** | CT nhiều lát liền nhau, pha có thuốc cản quang → một lát mờ thì lát bên cạnh rõ |
| Y6 | **Dữ liệu lớn + người đọc thứ hai** | hàng nghìn → triệu ca có chuyên gia; AI làm "người đọc thứ 2", bác sĩ chốt |

### 6.2 Áp vào AutoLine — kỹ thuật tương ứng
| # | Kỹ thuật cho AutoLine | Tương ứng | Dùng cho | Có chưa (bằng chứng) | Dự tính |
|---|---|---|---|---|---|
| K1 | **Đo theo bề rộng sợi** (px / sợi) + chuẩn sáng theo ảnh | Y1 | Detect · Đặt tên · Kiểm box | ✅ EXP-044 (sợi A 69 · B 56 · C 44 px) · 16 đặc tính × 7 lớp (sheet "Dac tinh theo loi"); 🟡 chuẩn sáng chưa | dùng đặc tính đã đo làm **luật kiểm tên** (N5) |
| K2 | **Mô hình "cáp bình thường"**: sợi bện song song, đều, có chu kỳ → lỗi = chỗ lệch chu kỳ / lệch hướng vân (phát hiện bất thường, vd PatchCore / PaDiM học chỉ trên ảnh không lỗi) | Y2 | Detect (không cần nhiều box lỗi) | 🟡 đặc tính "vân mất đồng hướng" đã đo: điểm nghi crushed **Hydro 13 / 13 ảnh đúng** · LineVue 7 ảnh đúng 50 % (vung_lan_crushed.py, nhãn LineVue vùng lẫn còn lẫn lộn) · ❌ PatchCore chưa thử | README EXP: bản đồ bất thường trên ảnh LineVue sạch → đo recall vết nhỏ / vùng dày đặc; chạy GPU máy (QĐ 201) |
| K3 | **Tô vùng (mask) thay vì box ở vùng dày đặc**, rồi suy box bằng luật gộp QĐ 164 | Y3 | Build box · Detect | 🟡 SAM 3 mask có trong pipeline; EXP-064: vỡ mảnh Q4 62 %, trần gộp −32 % thao tác | đi cùng ALN-219 (gộp mảnh) — chờ QĐ luật kết luận A / B / C / D |
| K4 | **Tách 2 bước: "chỗ này hỏng" (không phân lớp) → đặt tên bằng bộ mô tả + luật** (rộng / dài theo sợi, hướng, sáng / tối, vân) | Y4 | Detect · Đặt tên | 🟡 bộ mô tả = 16 đặc tính đã đo; độ tách tốt nhất Hydro: welded vân 0,90 · long scratch thuôn 0,84 · broken lệch hướng 0,83 · crushed dài 0,80 · spaced diện tích 0,80; **LineVue ≤ 0,72** (ít box) · DINOv2 crop (EXP-048) CHƯA ĐỦ | bảng luật mô tả → lớp, có `uncertain` (không `other`, QĐ 18); test trước, code `ten_lop.py` |
| K5 | **Cho phép 1 vùng mang nhiều nhãn** (crushed + scratch chồng nhau) thay vì ép 1 lớp | Y3 / Y4 | Đặt tên · Chấm | ❌ chuẩn vẽ hiện 1 box 1 lớp | cần Andy quyết (đổi quy ước vẽ) |
| K6 | **Khung video liền kề** (như nhiều lát CT): vết thấy ở khung bên cạnh → cộng bằng chứng | Y5 | Detect · Lọc rác | ❌ chưa thử; LineVue là khung từ video (chia theo video đã khoá) | README EXP sau nghiệm thu L1 |
| K7 | **Máy điền sẵn, người chốt + tăng dữ liệu đúng lớp hiếm** | Y6 | Vận hành | ✅ thiết kế hiện hành (QĐ 119 / 188); ❌ dữ liệu: box học LineVue long scratch 108 · crushed 18 · deposit 9 · welded 1 · còn lại 0 | nguồn thêm: Hydro + bộ ngoài §5 (licence chờ Andy) |

### 6.3 Nhận định
- Khác biệt lớn nhất so với y khoa **không phải thuật toán mà là dữ liệu + thang đo**: y khoa có HU chuẩn và rất nhiều ca chuyên gia; AutoLine có 18 box crushed, 1 box welded trên LineVue. Vì vậy model box thuần (RF-DETR) khó tách vùng dày đặc — đúng như EXP-062 (RF thấy vết nhưng xếp hạng kém) và EXP-063 (train lại lần 4 không thắng `p23`).
- Hướng hợp với ít dữ liệu: **K1 + K4** (đo theo sợi + luật mô tả, chạy CPU, đã có số đo) và **K2** (học "bình thường" — không cần box lỗi). K3 đã nằm trong ALN-219.
- Thứ tự đề xuất (Andy quyết): nghiệm thu B0 trước (ALN-030) → K4 luật đặt tên → K2 thử bất thường.

## 7. Ghi chú ĐO LƯỜNG — đo pixel bề mặt từng bước (Andy phiên 32, 09/11)
Nguồn hỏi – đáp: Andy hỏi lần lượt "vì sao vết rất nhỏ thuật toán nhận ra" → "13,84 tính thế nào" → "vì sao ô 35 × 35" → "đo size strand trước" → "kernel như CNN" → "trung vị 67 để làm gì" → "13,84 ai định nghĩa" → "tính theo từng cáp hay trung bình" → "đã có chuẩn cho Hydro / LineVue / từng cáp chưa". Script: [pixel_vet.py](../../../experiments/ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT/pixel_vet.py) · [giai_thich_vet.py](../../../experiments/ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT/giai_thich_vet.py). Ví dụ: F082 vết 1 (ảnh gốc `anomaly/val_anomaly_new_inspection_29_unspecified_f00069781_000295.jpg`, 1920 × 1080, tâm x 1074 · y 124). **Cả cách đo dưới là V0 — tham số do Claude đặt, CHƯA kiểm (§7.4).**

### 7.1 Các bước
| # | Bước | Tính thế nào | Ví dụ F082 vết 1 |
|---|---|---|---|
| 0 | **Bề rộng sợi** (đo TRƯỚC — mọi cỡ khác tính theo sợi) | khoảng cách khe tối giữa 2 sợi theo hàng ngang, 60 % giữa dải, cần ≥ 20 khoảng cách đều (T1-10, `be_rong_soi.py`) → bảng theo video | 68,3 px |
| 1 | **Độ sáng từng pixel** | trung bình 3 kênh R G B, thang 0 (đen) – 255 (trắng) | RGB (8, 20, 6) → **11,3** |
| 2 | **Nền** của từng pixel | ô vuông **½ sợi** (35 × 35 = 1.225 pixel) **trượt qua từng pixel** → xếp 1.225 giá trị → lấy giá trị thứ 613 (**trung vị**). Mỗi pixel 1 nền riêng (ảnh nền = ảnh mờ) | **67,0** (trung bình cùng ô = 87,6 — bị mép phản quang 251 kéo lên → dùng trung vị) |
| 3 | **Lệch** | độ sáng − nền | 11,3 − 67,0 = **−55,7** |
| 4 | **Độ nhám** (đơn vị) | trung vị của \|lệch\| mọi pixel trong vùng × **1,4826** (đổi sang thang độ lệch chuẩn, không bị điểm cực trị kéo) | 9,33 × 1,4826 = **13,84** (73.188 pixel trong box) |
| 5 | **z** = lệch ÷ độ nhám (bản đồ ô 3 trên hình) | đỏ = tối hơn nền · xanh = sáng hơn | −55,7 ÷ 13,84 = **−4,02** |
| 6 | **Tách pixel vết** | z ≤ −**2,5** | −4,02 ≤ −2,5 → là vết |
| 7 | **Gom thành vết + đo** | pixel liền nhau = 1 vết → dài · rộng (sợi) · độ sâu (z TB) · góc so trục cáp · sắc mép · viền sáng · mức nặng = sâu × diện tích | dài 14 px (0,20 sợi) · rộng 2–3 px · sâu TB 3,58 |

Khối 7 × 7 giữa vết 1 (hàng · cột trên ảnh gốc; gốc → nền → z):
```
GỐC                          NỀN (trung vị 35×35)        z = (gốc − nền) ÷ 13,84
147 122  43   9 105 127  52   63 63 63 63 63 63 62      6.0  4.3 -1.4 -3.9  3.1  4.6 -0.7
145 112  25   5 113 129  51   64 64 64 64 64 64 63      5.8  3.4 -2.8 -4.3  3.5  4.7 -0.9
140  99  12   5 120 129  52   65 65 65 65 65 64 64      5.4  2.5 -3.8 -4.4  4.0  4.7 -0.9
127  82  10  11 124 129  51   67 67 67 67 66 65 65      4.3  1.1 -4.1 -4.0  4.2  4.6 -1.0
115  81  14  11 125 136  50   68 68 68 68 67 67 65      3.4  0.9 -3.9 -4.1  4.2  5.0 -1.1
 98  81  23  13 124 143  51   69 69 69 69 68 68 67      2.1  0.8 -3.3 -4.0  4.1  5.4 -1.2
 87  68  31  22 123 144  53   69 69 69 69 69 69 68      1.3 -0.1 -2.7 -3.4  3.9  5.4 -1.1
```
Đọc: 2 cột giữa z ≈ −3 … −4,4 → bị tách thành vết (rộng 2 px); **hai bên là cột sáng z +3 … +6** → mẫu **sáng – tối – sáng** (đây chính là "viền sáng"). Nhưng ô nền 35 × 35 tại đây trùm cả khe sợi (0,3) lẫn mép phản quang (251) → nền 67 là số **pha trộn** → vết 1 nhiều khả năng là bóng mép khe (CA-040). Hình: [giai_thich_vet_1.png](../../../experiments/ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT/figs/pixel/F082/giai_thich_vet_1.png) (khung xem 136 × 136 px = 2 × 2 sợi; ô xanh lá = ô nền 35 × 35).

### 7.2 Vì sao so với nền tại chỗ (không dùng ngưỡng cố định)
Cáp tròn → sáng tối tự nhiên: cùng hàng y 124, nền = 165 (mặt sợi sáng, x 1034) … 44 (mặt sợi tối, x 1114). Ngưỡng cố định "< 50 = vết" sẽ báo cả mặt sợi tối và bỏ sót vết trên mặt sáng. Ô nền ½ sợi: **to hơn vết** (trung vị bỏ qua được vết chiếm < ½ ô) và **nhỏ hơn độ cong sợi** (ô 1 sợi = nền phẳng → mép sợi tối thành "vết"). Ô trượt giống kernel CNN ở chỗ quét ma trận, khác ở chỗ: không trọng số, người đặt, giải thích được từng số; CNN học trọng số, kernel nhỏ xếp nhiều lớp.

### 7.3 Hai tầng chuẩn hoá (Andy: "theo từng cáp, loại cáp hay trung bình?")
| Số | Tính theo | Lý do |
|---|---|---|
| **Độ nhám** (đơn vị) | **từng video / cáp**, trên **vùng SẠCH** (che khe, xa vết) | camera · ánh sáng · khoảng cách · độ nét · độ cũ khác nhau (F023 9,4 ↔ F082 13,8) |
| **Hệ số k** ("k lần độ nhám = vết") | **một số chung** toàn mẫu → kiểm từng video; tách theo loại cáp A / B / C chỉ khi số cho thấy khác | sau khi chia độ nhám riêng, các video cùng đơn vị |
Mục đích: định nghĩa **bề mặt bình thường của từng cáp** → mọi biến dạng đo bằng "lệch bao nhiêu lần bình thường của chính nó". "Bình thường" = trên ẢNH (vật liệu + camera). Về sau: độ nhám nền cùng cáp tăng giữa 2 lần kiểm tra = lão hoá chung. LineVue chỉ có mã video → tạm 1 video = 1 cáp.

### 7.4 Trạng thái tham số + chuẩn hiện có
| Tham số / chuẩn | Ai đặt | Trạng thái |
|---|---|---|
| Ô nền ½ sợi (35 px) | Claude | chưa kiểm → EXP-065 thử ¼ · ½ · 1 sợi + **nền dọc sợi sau khi che khe** |
| Độ nhám = MAD × 1,4826 trong **box có vết** | Claude (công thức chuẩn) | giả định "> ½ pixel là bình thường" **yếu** → thay bằng vùng sạch theo video (T2-S8) |
| k = 2,5 | Claude (thói quen thống kê 2,5–3) | chưa kiểm → chọn trên vết Andy xác nhận |
| Bề rộng sợi | EXP-044 (QĐ 163) | LineVue theo video ✅ · Hydro 1 số TB ≈ 33 px ⚠️ |
| Bề mặt bình thường | REF-018 §1.6 (T2-S0) | LineVue gộp 25 ảnh pilot ⚠️ · Hydro ❌ · theo cáp ❌ |
| Chuẩn sáng / tương phản (T1-08) | — | LineVue ❌ · Hydro luật màu ⚠️ |
### 7.4b Nguyên lý = TRỪ NỀN, như chụp mạch xoá nền DSA (Andy phiên 32)
| | DSA (y khoa) | Đo pixel v2 AutoLine ([nen_theo_soi_v2.py](../../../experiments/ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT/nen_theo_soi_v2.py), EXP-065 §8.12) |
|---|---|---|
| Ảnh nền | chụp THẬT cùng chỗ, TRƯỚC khi bơm thuốc | TỰ DỰNG từ chính ảnh: trung vị cùng sợi, cùng vị trí ngang, ±2,5 sợi (so mẫu chuẩn — reference) |
| Còn lại sau khi trừ | mạch máu | vết lỗi trên sợi |
| Lỗi điển hình | bệnh nhân cử động → lệch → vệt giả mép xương | v1: khe cong, đoạn nền thẳng → lệch → vệt giả theo khe |
| Sửa | căn chỉnh 2 ảnh (registration) | bám khe TỪNG HÀNG (v2) = bước "căn chỉnh" |
Bước gần DSA thật hơn: **fusion nhiều khung video** cùng vết (ảnh thật cùng chỗ, góc / ánh sáng khác) → đo được độ cao / sâu (K6) — cần README EXP riêng.

### 7.5 Đo được gì — không đo được gì (Andy: "tính được độ sâu, kích thước, hình dạng, độ nhám vật liệu?")
| Đại lượng | Ảnh 2D đo được? | Ghi chú |
|---|---|---|
| Kích thước (dài · rộng · diện tích) | ✅ px → sợi | mm cần đường kính sợi thật (T1-06 CHƯA); mép cáp bị co ngắn (cáp tròn) |
| Hình dạng (dài / rộng · hướng · liền / đứt · chấm / đường / mảng · cụm) | ✅ | cần che khe trước |
| **Độ sâu thật (mm)** | ❌ | "sâu" trong pixel_vet = **độ tối tương phản z** (lần độ nhám), KHÔNG phải mm — phụ thuộc hướng đèn, phản quang; vết dơ tối mà không sâu. Thay thế tương đối: z + dấu nổi (cặp sáng – tối / viền sáng) |
| Độ nhám vật liệu | ❌ trực tiếp | chỉ **độ nhám ảnh** (vật liệu + camera + nén + nét) → so tương đối trong cùng video / camera |
| Cần để có độ sâu / nhám thật | — | nhiều khung video liên tiếp dựng 3D (K6) · biết hướng đèn robot (suy từ bóng) · thiết bị đo biên dạng (không có) |
→ Trong mọi bảng: đọc "độ sâu" của §7 / T2-S7 là **"độ tối tương phản (z)"**.

Lỗi đã biết của bản V0 (CA-040): bắt bóng mép khe sợi thành vết · sót cụm xước dày (cụm chiếm > ½ ô làm nền tối theo) · **dính vết mảnh vào khe rồi bỏ cả hai** (Andy khoanh điểm px 38 trên mặt cắt: x 1044 · y 124 sáng 26, nền 136, z −7,9 — đường tối mảnh 2 px, cách khe x 1050–1060 bởi pixel sáng 161 / 155; bước lấp 3 × 3 nối nó vào cụm khe → cả cụm bị loại là "khe sợi" → vết có thể thật bị vứt).

## 8. TỔNG HỢP đặc tính đã đo + KẾ HOẠCH phần còn lại (phiên 32, 09/11 — Andy: "cập nhật toàn bộ đặc tính kỹ thuật vào bảng báo cáo … list kế hoạch phần đặc tính còn lại … toàn bộ tiêu chuẩn kỹ thuật phải đo lường và lượng hoá")
Nguồn số: [EXP-065 §8](../../../experiments/ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT/README.md) · bảng máy: `configs/tieu_chuan_ky_thuat.yaml` → [Excel](ALN-REF-018/ALN-REF-018_TIEU_CHUAN_KY_THUAT.xlsx) (79 dòng: CÓ 26 · TẠM 35 · CHƯA 18). Mọi số V0 (1 bộ / ít mẫu), tấm kiểm Claude xem trước khi đọc số (CA-040 / 041). Ngưỡng = TẠM, chỉ gắn cờ (QĐ 173 / 209).

### 8.1 Đặc tính từng lớp — đã lượng hoá
| Lớp (QĐ) | Đặc trưng đo được (trung vị) | Tách với (AUC) | Không tách với | Dòng YAML |
|---|---|---|---|---|
| **scratch** (gồm gouge — QĐ 213 / 214; tên xuất `scratch`) | vạch mảnh 0,32 sợi · nhiều cạnh 1,77 · bóng mịn ≈ 0 · dài 1,68 sợi (ngắn 103 · vừa 148 · dài 84) | nền: cạnh 0,90 · bóng mịn 0,88 ‖ deposit: ngang 0,88 ‖ welded: ngang 0,96 ‖ abrasion: 0,70–0,82 | gouge (sâu / mất vật liệu / to 0,52–0,70 → gộp) | T2-01 · T2-S9 · T2-N2 |
| scratch ↔ **long scratch Hydro** (trên vết, cùng 33 px / sợi) | giống: tối / tương phản / nhám / cạnh | khác: bóng mịn 0,92 (LV 0 · HY 0,11) | — | T2-S9 (ngưỡng chỉ LV, bắt 15 % HY) |
| **abrasion** (QĐ 212 / 215, định nghĩa bằng số) | sáng nổi 2,41 · bóng mịn 0,12 · phá vân 0,96 · sáng +17 · ít màu | nền 0,72–0,75 · scratch bóng mịn 0,82 · deposit 0,78–0,81 · welded LV phá vân 0,75 | **crushed Hydro** (bề mặt) · welded LV (chỉ khác cỡ) · loá (chỉ phá vân / sáng nổi) | T2-S1 · T2-S12 |
| **deposit** | tối −25 · có màu +10 · không bóng · mịn · ít cạnh | nền 0,75–0,83 · abrasion 0,78–0,81 · scratch 0,80–0,82 · crushed HY không bóng 0,88 | deposit Hydro (cùng lớp) | T2-S10 |
| deposit — **mức** | S1 cỡ (> 1 sợi) đúng 34,9 % (AUC 0,55–0,60) ✗ · H-05 độ dày / che vân: chênh tối 0,78 · che vân 0,69 ✓ | | | T2-S13 |
| **welded LineVue** | nhiều cạnh 1,42 · thô 1,23 · trắng xám · 39 % sát biên | nền cạnh 0,88 · deposit 0,71–0,72 · **≠ welded Hydro** phá vân 0,88 | abrasion LV (chỉ khác cỡ) | T2-S11 |
| **crush** | LineVue ≈ 0 mẫu (QĐ 215: không lớp riêng LV) · Hydro: mặt dập phẳng sáng + viền tối (hình) | — | abrasion (bề mặt) | T2-S12 |
| **vị trí ngang** | abrasion 0,54 · scratch 0,77 · deposit 0,55 · welded 0,57 (0 biên · 1 giữa) | abrasion vs scratch 0,64 | — | T2-S14 |
| GPT gọi tên | "abrasion" 120 / 702 → đúng 15 % (= "vùng rộng"); gouge / scrape / scraping → scratch | | | T2-N2 · T2-N3 |
| **Đo lường** | độ nhám = MAD × 1,4826 · z = lệch ÷ độ nhám · trừ nền theo sợi (v2, như DSA) · thước + cách đặt cửa sổ riêng từng lớp | | | §7 · T2-S7 · T2-S8 |

### 8.2 KẾ HOẠCH — đặc tính còn phải đo + lượng hoá (backlog ALN-223…233, `configs/backlog.yaml`)
| Mã | Việc | Trạng thái |
|---|---|---|
| ALN-223 | Đo pixel v2 hoàn thiện (vùng đo = mask SAM, bỏ viền bóng mặt trụ, che dải phản quang không lan) → **Andy duyệt mắt** F082 / F023 / ảnh f00082426 → áp mọi lớp | Waiting Andy |
| ALN-224 | **Vệt đen / mốc / bụi / thô** — EXP-065 phần chính (C1 thô · C2 chấm 2 biên · C3a bụi-mốc · C3b khe đen · C3c deposit lâu ngày · C3d scratch): DINOv2 ≥ 30 mẫu / tình huống → AUC + ngưỡng → T2-S2…S4 | To Do |
| ALN-225 | **Bent strand ↔ crushed** (Hydro): hình dạng sợi — độ cong đường khe, khe hình thang (H-01), bề rộng sợi tại vết, mặt dập phẳng | To Do |
| ALN-226 | **Spaced strand**: bề rộng khe giữa 2 sợi (theo sợi) + độ tối đáy khe (thấy lớp dưới = important, S1) | To Do |
| ALN-227 | **Broken strand** (partial / complete / extracted): mép / khe sợi gián đoạn + đoạn sợi lòi ngoài dải | To Do |
| ALN-228 | **Abrasion**: thang mức nhẹ / rõ / nặng · loá ↔ mòn (phá vân v2 + vị trí biên) · abrasion ↔ crush (biến dạng hình sợi + z v2 — giả thuyết Andy) | To Do |
| ALN-229 | **Deposit mức H-05**: chỉ số "che vân" (v2) → Andy quyết H-05 thay S1 | Waiting Andy |
| ALN-230 | **Welded LV ↔ abrasion** gộp / giữ (Andy) + cắt box theo mask | Waiting Andy |
| ALN-231 | **Fusion nhiều khung video** (như DSA thật) → độ cao deposit / độ sâu crush — README EXP riêng | To Do |
| ALN-232 | **Chuẩn Hydro riêng** (ngưỡng bóng mịn, độ nhám, sợi theo khung) + độ nhám nền theo video LineVue (T2-S8) | To Do |
| ALN-233 | **Sửa nhãn** phát hiện (băng dính A7-006 / A8-006, box trùm kẹp / nền, F079, 5 deposit không rõ) | Waiting Andy |
| (cũ) | corrosion / biến màu (T2-S5) · bóng mờ nhô lên (T2-S2) · kích thước vật lý mm (T1-06) · chuẩn sáng LineVue (T1-08) | CHƯA (YAML) |

## 4. Lịch sử
| Phiên bản | Ngày | Thay đổi |
|---|---|---|
| v0.7 DRAFT | 2026-11-09 | Andy phiên 32 "cập nhật toàn bộ đặc tính kỹ thuật vào bảng báo cáo + list kế hoạch phần còn lại" → **§8 tổng hợp** đặc tính đã lượng hoá từng lớp (scratch gồm gouge · abrasion · deposit + mức S1 vs H-05 · welded LV vs Hydro · crush · vị trí biên · GPT gọi tên · đo lường) + **kế hoạch ALN-223…233** · §7.4b trừ nền như DSA · §7.5 đo được / không · QĐ 212–215 · YAML 79 dòng (T2-S9…S14) |
| v0.6 DRAFT | 2026-11-09 | Andy phiên 32 "ghi vào note đo lường và bổ sung vào" → **§7 ghi chú đo lường**: 8 bước đo pixel (bề rộng sợi → độ sáng → nền trung vị ô trượt ½ sợi → lệch → độ nhám MAD × 1,4826 → z → tách → gom + đo) với số thật F082 vết 1 (khối 7 × 7 gốc / nền / z) · vì sao nền tại chỗ · 2 tầng chuẩn hoá (độ nhám theo video, k chung) · trạng thái tham số (Claude đặt, chưa kiểm) + chuẩn hiện có Hydro / LineVue / theo cáp · YAML T2-S7 / T2-S8 (73 dòng) |
| v0.5 DRAFT | 2026-11-09 | Andy phiên 32: "tiêu chuẩn … sơ sài … abrasion đã định nghĩa chưa … thô ráp … bóng mờ nhô lên … xù xì … bụi nhầm deposit" → §1.6 nhóm bề mặt đo được: 7 đặc tính mới ([dac_tinh_be_mat.py](ALN-REF-018/dac_tinh_be_mat.py)) trên 29 abrasion · 26 deposit · 265 long scratch (RPT-030 v3) vs 139 cửa sổ nền pilot; định nghĩa bằng số (DRAFT) 8 dấu hiệu; YAML / Excel thêm T2-S0…S6 (71 dòng); lỗi nhãn phát hiện (băng dính đen = deposit) |
| v0.4 DRAFT | 2026-11-09 | Andy phiên 32: "vùng dày đặc … phân biệt thế nào … siêu âm / chụp cắt lớp … kỹ thuật nào áp dụng" → §6: 6 cách y khoa phân biệt (Y1–Y6) → 7 kỹ thuật AutoLine (K1–K7) kèm Dùng cho / Có chưa / bằng chứng / dự tính. Chưa đưa vào YAML / Excel, Word chưa sinh lại |
| v0.3 DRAFT | 2026-11-09 | Andy: "MỤC ĐÍCH … DÂY CÁP … KHẢO SÁT … THÊM CLASSES … THÊM DATASET" → §5 khảo sát 5 bộ ngoài (DS-004 / 005 / 007 / 008 / 009): lớp · số box · kiểu ảnh · licence · 7 tấm ảnh mẫu · khác biệt (tầng ảnh chụp sát / xa · vật liệu · lớp mới bird caging / kink / corrosion) · đề xuất dùng |
| v0.2 DRAFT | 2026-11-09 | Andy: "BÁO CÁO CHƯA CÓ HÌNH ẢNH LINK BOX … KHÔNG CÓ IMAGE THÌ TRÍCH XUẤT ĐẶC TRƯNG THẾ NÀO?" → §0b bảng ảnh + **số box học thật theo lớp** (long scratch 108 · crushed 18 · deposit 9 · welded 1 · còn lại 0) · §1.5 ảnh mẫu có box (6 Hydro + 4 tấm LineVue cắt từ tập học + 13 ảnh REF-017) · danh sách ảnh còn thiếu |
| v0.1 DRAFT | 2026-11-09 | Andy phiên 31: đặc tả kỹ thuật 2 phần (detect · đặt tên) — tổng hợp REF-015 / 016 / 017 + RPT-028 / 031 + EXP-044 / 047 / 064; 20 dòng dấu hiệu, 8 yêu cầu gọi tên, bảng quy đổi chữ GPT → lớp |
