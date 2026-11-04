# ALN-CONS-045 — Phiếu yêu cầu tư vấn: rà README ALN-EXP-032 (tăng precision nháp) so với D13 đã tư vấn ở CONS-044 — chỉ hỏi phần mới / chỗ lệch
ID: ALN-CONS-045 | Version: v0.2 | Status: DRAFT | Date: 2026-11-04
Loại: PHIẾU YÊU CẦU
Liên quan: [ALN-EXP-032](../../../experiments/ALN-EXP-032_20261104_TANG_PRECISION_NHAP/README.md) v0.1 DRAFT (ALN-169) · **căn cứ chính: [ALN-CONS-044](ALN-CONS-044_20261104_CONSULTATION_REPORT_TONG_HOP_STAGE0_KET_QUA_VA_VIEC_TIEP.md) v1.1 APPROVED (QĐ 119) — D13 + D13.a–i, §2.5 Copilot vòng 3, §2.6 GPT vòng 3** · [ALN-EXP-027](../../../experiments/ALN-EXP-027_20261103_STAGE0_GOLD_E3/README.md) v1.2 · [ALN-RPT-015](../reports/ALN-RPT-015_20261103_THU_NGHIEM_A_RFDETR_AP_DUNG/README.md) §3b · [ALN-FID-000](../../features/ALN-FID-000_20261029_THUOC_DO.md) v0.7 §3.15 (QĐ 120)
Nguồn được hỏi: GPT · Copilot (Andy gửi) — nguyên văn lưu `ALN-CONS-045/` (không sửa)
Dự án: AutoLine (project_id: autoline)

<!-- Andy phiên 20 (04/11): "viết cons request experiments/ALN-EXP-032…/README.md" → "có khác nhau gì nhiều không" · "trước đây chưa có thì viết mới" · "căn cứ vào file báo cáo tư vấn cuối cùng viết cho sát chuẩn".
     Căn cứ = CONS-044 v1.1 (tư vấn cuối, APPROVED QĐ 119). EXP-032 = hiện thực D13 → 2 AI đã góp ý vòng 3; phiếu này KHÔNG hỏi lại phần đã chốt, chỉ hỏi (a) chỗ README v0.1 lệch D13 · (b) phần D13 chưa nói (luật chọn, ngưỡng, thước xác nhận).
     §1 TỰ ĐỦ — AI đã tư vấn CONS-043 chỉ cần tệp này; AI mới gửi kèm ALN-REF-013. Không đính ảnh khách. Không trích số nhãn LineVue v1.5 (QĐ 92). Số V0 = từ README / báo cáo EXP-019 … 027, RPT-015. EXP-032 CHƯA code, CHƯA chạy. -->

## 1. Phiếu yêu cầu tư vấn (dán nguyên phần này cho AI)
Ai soạn: Claude AutoLine (trưởng kỹ thuật), theo yêu cầu Andy (chủ dự án). Dự án **thử nghiệm**. Bạn đã góp ý "tăng precision" ở **vòng 3 của phiếu CONS-043**; tổng hợp đã được Andy duyệt (CONS-044, QĐ 119). Phiếu này đưa **README thí nghiệm viết từ góp ý đó** (ALN-EXP-032) để bạn rà **trước khi chạy**.

### 1.1 Mục đích
QĐ 119: AutoLine = **máy điền sẵn box + lớp + mask, người chỉ xác nhận / sửa; thước đo = công người kiểm / ảnh**. Precision thấp là **nút thắt vận hành số 1** (cả 3 AI đồng ý ở CONS-044). EXP-032 tìm cách **bớt box sai mà không mất vết**, bằng thuật toán + model song song, **không thay** hai nguồn nháp.
Nhờ bạn: **(1) kiểm README v0.1 có làm đúng D13 đã chốt không** (§1.3 liệt kê chỗ Claude thấy lệch) · **(2) góp ý phần D13 chưa nói**: luật chọn cấu hình trên tập nhỏ, cách đặt ngưỡng sau audit, thước xác nhận (§1.6).

### 1.2 Hiện trạng
**Dữ liệu (LineVue, ảnh 1.920 × 1.080, cáp dọc ảnh):**
| Bộ | Số lượng | Vai trò trong EXP-032 |
|---|---|---|
| **Pilot T11** (Andy vẽ mù) | 25 ảnh / 82 vết + 8 `bat_dinh`; **bỏ P17 / P19** (cùng cụm khung với gold) → **23 ảnh** | **tập chọn duy nhất**: audit, lưới, train bộ xác minh |
| **Gold E3** (Andy vẽ mù, không bao giờ train) | 20 ảnh / 60 vết + 20 `bat_dinh` · 14 lượt quay · 4 ảnh không có vết lớp | đã đọc 1 lần (EXP-027); EXP-032 đề xuất đọc lần 2 |
| Kho chưa xem / niêm phong `_09` `_14` | 1.544 ảnh / 194 + 226 ảnh | lô Stage 1 · lượt quay **chưa dùng** |
Người vẽ: Andy, một người, **không phải chuyên gia**. Gold E3 cùng 14 lượt quay với pilot, khác cụm khung.

**Nháp hiện tại (EXP-027):** GPT v2.3 zero-shot (không có điểm tin cậy) + RF-DETR Small khởi tạo Hydro 1 lớp, học 23 ảnh pilot (cổng ảnh 0,3 · IoMin 0,5 · top 10) → **gộp U2** (hợp, bỏ trùng IoMin ≥ 0,5, giữ box GPT). Trên gold E3 (TB 3 seed):
| Nguồn | R tâm | R @ 0,5 | P @ 0,3 | box / ảnh | box trên 4 ảnh không vết |
|---|---|---|---|---|---|
| RF-DETR Hydro 1 | 0,567 | 0,283 | 0,226 | 6,0 | 23,3 |
| GPT v2.3 | 0,550 | 0,283 | 0,328 | 3,7 | 14,0 |
| **Gộp U2** | **0,722** | **0,378** | 0,237 | 7,1 | 29,7 |

**Box sai đến từ đâu (RPT-015 §3b, pilot 15 ảnh kiểm, IoU 0,3, từng nguồn riêng — chưa có cho U2):** RF-DETR 150 box / 14 đúng → 40 trên ảnh sạch · 34 + 4 thừa trên vết đã có · **48 trên nền (~35 %)** · 10 trong `bat_dinh`. GPT 65 box / 14 đúng → 11 ảnh sạch · 18 + 2 thừa trên vết · 17 nền.

**Đã chốt ở CONS-044 (không cần góp ý lại):**
| Mã | Nội dung đã chốt | Ai góp |
|---|---|---|
| D13 P1 | thuật toán: **lọc theo mask sợi cáp** (giữ dải sát mép) · **phân tầng đồng thuận "chắc / nghi"** (không xoá box) · **đồng ý cục bộ** cho box GPT (giữ khi RF-DETR có box gần đó hoặc GPT lặp ≥ 2 / 3 lượt) | Claude · Copilot P4 (dạng mềm) |
| D13 P2 | **bộ xác minh song song**: DINOv2 + phân loại nhẹ · Qwen3-VL 2B có / không | Claude · GPT |
| D13 P3 / P4 | mẫu âm khó = box người xoá ở Stage 1 · detector box xoay để sau | GPT · Claude |
| lưới | top **7** (top 5 đã thử: mất R) · IoMin **0,3 / 0,4** (lọc mạnh = hạ ngưỡng; Andy "0,4 cũng ổn") · **cổng ảnh mềm** (RF-DETR thấp **và** GPT không lặp 2 / 3 lượt) | Copilot vòng 3 |
| D13.a | thứ tự 5 tầng: tìm vùng + lọc cáp → **xác minh defect / not_defect / uncertain** → phân loại → hiệu chỉnh tin cậy + từ chối theo lớp → đánh giá kết hợp | GPT vòng 3 |
| D13.b | **bước 1 = audit toàn bộ box sai U2 trên pilot**; **ngưỡng đặt SAU audit**, khoá trước chấm | GPT vòng 3 |
| D13.c | tập âm **có kiểm soát 6 nhóm** (kết cấu sợi · phản xạ / bóng · bẩn giống deposit · khe sợi · đường tối mảnh · mép cáp / nền), **mỗi nhóm có dương đối chứng**; không lấy vùng AI không báo làm âm | GPT vòng 3 |
| D13.d | `not_defect_candidate` của bộ xác minh **không phải nhãn âm** | GPT vòng 3 |
| D13.e | 3 loại precision + false acceptance rate + chi phí / ảnh → đã vào FID-000 v0.7 (N2, N9, N11) | GPT vòng 3 |
| D13.h | lô đánh giá cuối lấy từ **lượt quay chưa dùng** | GPT vòng 3 |
| D13.i | lỗi chính hiện đo được = **box sai** (B sai lớp chưa đo) → giảm box sai trước | Claude (Andy chốt) |
| thước | số chính **P / R @ IoU 0,5**; tách `fp_xoa` (người xoá) / `fp_keo` (người kéo sửa) (FID-000 v0.7 N1 / N3) | CONS-044 · QĐ 120 |

### 1.3 Vấn đề — cần tư vấn
**(a) Chỗ README EXP-032 v0.1 lệch D13 (Claude tự rà; đề xuất sửa ở v0.2):**
| # | D13 nói | README v0.1 đang ghi | Đề xuất sửa |
|---|---|---|---|
| L1 | D13.a: bộ xác minh **3 đầu ra** defect / not_defect / **uncertain** (cho từ chối) | bộ xác minh **nhị phân** có / không | thêm vùng `uncertain` giữa 2 ngưỡng; box `uncertain` giữ lại, gắn cờ |
| L2 | D13.c: âm **6 nhóm có kiểm soát**, mỗi nhóm có **dương đối chứng** | âm = box máy tâm ngoài vết + ô sợi trên ảnh sạch (không chia nhóm, không đối chứng) | âm gán nhóm từ bảng audit bước 1; báo AUROC **theo nhóm**; dương đối chứng = vết thật nhìn giống nhóm đó (vd vết đen thật ↔ đường tối mảnh) |
| L3 | D13 P1: **đồng ý cục bộ** cho box GPT | chỉ có cổng ảnh **cả ảnh** mềm | thêm lựa chọn (f) đồng ý cục bộ vào lưới bước 2 |
| L4 | D13.h: lô đánh giá cuối = **lượt quay chưa dùng** | chấm xác nhận trên gold E3 (đọc lần 2), lô mới "khi có" | xem Q5 |
| L5 | D13.b: audit **8 nguyên nhân** (ảnh sạch · thừa trên vết · nền · ngoài cáp · bóng / phản xạ · kết cấu sợi · đường tối mảnh · lệch hình) | 4 tự động + 6 bằng mắt (`ban`, `khe_soi`, `khac` thêm; "nền" và "lệch hình" không có tên riêng) | dùng đúng 8 nhóm D13.b + `khac`; "lệch hình" = `fp_keo` |

**(b) Phần D13 chưa nói:**
1. **Luật chọn cấu hình** trên 23 ảnh pilot khi lưới có hàng chục ô (k mép × IoMin × top K × g × tầng × đồng ý cục bộ) → nguy cơ chọn quá khớp.
2. **Lệch tập chọn ↔ tập chạy:** dự đoán RF-DETR trên pilot là **kiểm chéo** (model 4 / 5 pilot), còn model chạy thật học cả 23 ảnh → phân bố box sai có thể khác.
3. **Bộ xác minh ít mẫu:** ~80 dương, 4 lớp lẫn; dương lấy từ box **người vẽ**, lúc chạy là crop box **máy** (lệch vị trí / cỡ) → AUROC có thể lạc quan.
4. **Ngưỡng Δp / Δr / p* / a* / b* / c* "đặt sau audit"** — nhưng theo căn cứ gì; QĐ 119 nói thước là **công người**, trong khi luật GIÚP đang dựa P / R.
5. **Gán nguyên nhân bằng mắt** do Claude làm (Andy kiểm lưới ảnh) — có thể thiên lệch.
**Ngoài phạm vi:** thay GPT / RF-DETR · hỏi GPT có / không từng box · nối box dọc sợi · chỉnh trên gold · phân loại lớp (EXP-029) · mask (EXP-030).

### 1.4 Hướng chúng tôi đề xuất
- **A (Claude nghiêng về):** sửa README → **v0.2 theo L1–L5** · bước 1 audit trên pilot rồi **dừng** → Andy duyệt **v0.3** (luật chọn + ngưỡng theo audit) → bước 2–3 trên pilot → bước 4 chấm **một lượt**; lặp lại trên lô lượt quay chưa dùng khi Stage 1 có nhãn.
- **B:** chỉ P1 thuật toán (bước 2); để bộ xác minh tới Stage 1 khi có box người xoá (mẫu âm thật, D13 P3).
- **C:** không xoá box nào; chỉ **phân tầng "chắc / nghi"** + đồng ý cục bộ làm cờ hiển thị, đo lợi ích bằng nhật ký thao tác Stage 1 (FID-009 / Kinectrics).

### 1.5 Kế hoạch thử nghiệm đề xuất — nhờ tư vấn
(README EXP-032 v0.1 + sửa L1–L5; chưa chạy. Đơn vị đếm: box máy · vết · `bat_dinh` = vùng bỏ qua. Chia: mọi lựa chọn trên pilot 23 ảnh; bộ xác minh kiểm chéo **theo lượt quay**; P17 / P19 loại; guard cụm khung trước mọi fit.)
| Bước | Làm gì | Ra | Chi phí |
|---|---|---|---|
| **1 audit** | mọi box sai U2 trên pilot (IoU 0,5) → 8 nhóm D13.b + `khac`; tự động: ảnh sạch · ngoài cáp (tâm ngoài mask sợi) · thừa trên vết / lệch hình (`fp_keo`) · trong `bat_dinh`; còn lại xem crop | bảng nguyên nhân + lưới ảnh Andy kiểm → **README v0.3** (luật chọn + ngưỡng) | 0 USD |
| **2 lọc** | (a) lọc mask sợi, giữ dải mép k ∈ {0, 8, 16} px · (b) IoMin ∈ {0,3; 0,4; 0,5} · (c) top K ∈ {7, 10} · (d) cổng ảnh mềm · (e) phân tầng "chắc / nghi" · (f) đồng ý cục bộ box GPT | P / R @ 0,5 · `fp_xoa` · `fp_keo` · box / ảnh · P tầng "chắc" | (d) / (f) cần **3 lượt GPT pilot ~0,3 USD** |
| **3 xác minh** | dương ~80 vết pilot · âm theo nhóm audit + dương đối chứng · (a) DINOv2-small + logistic · (b) Qwen3-VL 2B có / không (prompt khoá) · 3 đầu ra với vùng `uncertain` | AUROC tổng + theo nhóm âm · đường "% box sai bỏ được ↔ số vết mất" · false acceptance / rejection | 0 USD · GPU < 1 giờ · chép DINOv2-small 85 MB |
| **4 chấm** | cấu hình + ngưỡng đã khoá → **một lượt** trên thước xác nhận (Q5) | bảng §4 + hình box trên ảnh thật | 0 USD (dự đoán đã lưu EXP-027) |
**Mức ghi trước (dạng luật, số ở v0.3):** **GIÚP** = P @ 0,5 tăng ≥ Δp **và** R @ 0,5 giảm ≤ Δr, **hoặc** tầng "chắc" đạt P ≥ p* với R toàn bộ không đổi · **KHÔNG GIÚP** = không cấu hình nào giữ R mà tăng P ≥ Δp · **CHƯA RÕ** = trong KTC (bootstrap theo lượt quay + leave-one-video-out). Bộ xác minh **dùng được** khi AUROC ≥ a* **và** bỏ ≥ b* % box sai mà mất ≤ c* vết.

### 1.6 Câu hỏi + khuôn trả lời
Trả lời **từng câu**: **Quan điểm** (đồng ý / không / sửa) · **Lý do** · **Nguồn** (có link nếu có) · **Độ tin cậy** (cao / vừa / thấp) · **Thay đổi cụ thể** (số, luật, bước) · **Ưu tiên** (P0 phải sửa trước khi chạy / P1 nên / P2 có thể). **Bắt buộc:** chỉ ra chỗ chúng tôi có thể sai. **Không cần** nhắc lại phần đã chốt ở §1.2 trừ khi bạn thấy nó sai.
- **Q0 — Chọn A / B / C ở §1.4** (hoặc khác)?
- **Q1 — L1–L5 (§1.3a):** sửa như cột "Đề xuất sửa" đã đúng ý D13 chưa? Còn chỗ nào README lệch D13 mà Claude chưa thấy?
- **Q2 — Luật chọn cấu hình trên 23 ảnh pilot:** nên giới hạn lưới thế nào và chọn theo luật gì để không quá khớp (ràng buộc R rồi tối đa P · chọn cấu hình đơn giản nhất nằm trong KTC của tốt nhất · kiểm chéo lồng theo lượt quay · …)?
- **Q3 — Lệch kiểm chéo ↔ model thật (§1.3b.2):** có cần xử lý không, và bằng cách nào (vd audit thêm trên dự đoán model 23 ảnh cho E2 10 ảnh)?
- **Q4 — Bộ xác minh:** dương nên lấy box **máy đã khớp vết** thay box người vẽ? ~80 dương có đủ cho DINOv2 + logistic? Crop rộng bao nhiêu quanh box cho Qwen 2B? Đặt vùng `uncertain` thế nào?
- **Q5 — Thước xác nhận (L4):** chấm gold E3 lần 2 ngay (0 USD, cùng lượt quay với pilot) **hay** chờ lô lượt quay chưa dùng (D13.h; cần người gán trước)? Nếu cả hai, cái nào là số quyết định?
- **Q6 — Đặt ngưỡng theo công người (§1.3b.4):** nên quy đổi `fp_xoa` / `fp_keo` / vết mất ra một **chi phí** (vd 1 vết mất = n lần xoá) để luật GIÚP bám thước QĐ 119? Gợi ý tỉ lệ ban đầu khi Kinectrics chưa có số giờ?
- **Q7 — Cờ đỏ:** ngoài §1.3, rủi ro nào phải sửa trước khi chạy (gán nguyên nhân bằng mắt, rò qua mask sợi cáp, 3 lượt GPT cho cả (d) và (f), …)?

## 2. Đã gửi cho ai · trả lời ở đâu
| Ngày | AI | Kèm | Trả lời (nguyên văn) |
|---|---|---|---|
| — | GPT (Andy gửi) | tệp này (AI mới: + ALN-REF-013) | `ALN-CONS-045/gpt_YYYYMMDD.md` |
| — | Copilot (Andy gửi) | tệp này | `ALN-CONS-045/copilot_YYYYMMDD.md` |

## 3. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.2 | 2026-11-04 | Viết lại **căn cứ CONS-044 v1.1** (Andy "căn cứ vào file báo cáo tư vấn cuối cùng viết cho sát chuẩn"): bảng **đã chốt** D13 / D13.a–i (không hỏi lại) · **5 chỗ README lệch D13** (L1 bộ xác minh 3 đầu ra · L2 âm 6 nhóm + dương đối chứng · L3 đồng ý cục bộ · L4 lô lượt quay chưa dùng · L5 8 nhóm audit) · nguồn box sai RPT-015 · đủ mục 1.4 / 1.5 theo mẫu phiếu · 8 câu Q0–Q7 |
| v0.1 | 2026-11-04 | Tạo (Andy phiên 20) — bản đầu, chưa đối chiếu D13 |
