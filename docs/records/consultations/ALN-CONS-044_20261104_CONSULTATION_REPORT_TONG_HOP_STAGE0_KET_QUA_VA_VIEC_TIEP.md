# ALN-CONS-044 — Tổng hợp tư vấn: kết quả Stage 0 đến 04/11 (EXP-019 … 027) và việc tiếp (gọi tên lớp · mask SAM 3 · đưa nháp cho người sửa)
ID: ALN-CONS-044 | Version: v1.1 | Status: APPROVED | Date: 2026-11-04
Loại: TỔNG HỢP TƯ VẤN
Liên quan: phiếu [ALN-CONS-043](ALN-CONS-043_20261104_CONSULTATION_REQUEST_STAGE0_KET_QUA_VA_VIEC_TIEP.md) v0.1 · [ALN-EXP-027](../../../experiments/ALN-EXP-027_20261103_STAGE0_GOLD_E3/README.md) v1.1 DONE · [EXP-029](../../../experiments/ALN-EXP-029_20261104_GOI_TEN_LOP_GOLD_E3/README.md) v0.2 DRAFT · [EXP-030](../../../experiments/ALN-EXP-030_20261104_SAM3_MASK_VET_LV/README.md) v0.1 DRAFT · ALN-133 · ALN-156 · QĐ 94 / CONS-040 X2
Nguồn tư vấn: **Copilot** (2 vòng) + **GPT** (2 vòng) + đánh giá **Claude** — nguyên văn ở `ALN-CONS-043/` (không sửa).
Dự án: AutoLine (project_id: autoline)

<!-- Andy phiên 19 (04/11): "phân tích đánh giá COPILOT.md" → "ghi nhận vào báo cáo tổng hợp" → "rất chuẩn [nguyên tắc GPT dòng 264]. đánh giá chi tiết từng dòng gpt báo cáo tôi đúng sai".
     DRAFT — không ra QĐ từ tệp này cho tới khi Andy "ok" (trao đổi ≠ quyết định).
     Andy phiên 19: "cập nhật những ý đúng hợp lý combine và đề xuất cuối cùng của claude vào báo cáo trình duyệt" → §0. -->

> **APPROVED — QĐ 119 (Andy "duyệt 0-B + 0-F", 2026-11-04)** — [nguồn](../source/20261104_andy_aln_qd119_duyet_cons044_tu_dong_hoa.md). Chi tiết D1–D13 áp dụng **theo 0-F** (máy điền sẵn, người kiểm; auto-accept mở dần theo lớp). Còn mở: D13.g (mask sau duyệt box) · D13.i (lỗi chính A / B) · K4 CLIP · gold đợt 2 A / B.

## 0. TRÌNH DUYỆT — PHƯƠNG ÁN TỐT NHẤT (tổng hợp 3 AI: GPT · Copilot · Claude) + Ý KIẾN CLAUDE
Nguồn: GPT vòng 1 (Stage 0 → 1) + vòng 2 (gán lớp) · Copilot vòng 1 + vòng 2 · Claude (đánh giá từng dòng §2.1–§2.4 + số đo EXP-019 … 027). Chi tiết từng ý có nguồn ở **§0-D (D1–D12)** ngay dưới.

### 0-F. ĐỊNH HƯỚNG ANDY: TỰ ĐỘNG HOÁ CAO NHẤT — người chỉ kiểm tra và chỉnh (thay các mục "người chọn lớp" ở 0-B / D1 / D6 / D12 khi Andy duyệt)
**Andy (04/11, nguyên văn):** *"mục đích của autoline là giảm công reviewer. kể cả vẽ lại xoá hay là chọn lớp. vấn đề là khả năng thuật toán model làm đến đâu tối ưu thế nào. chứ không phải là có human lo. tóm lại là đề xuất khả năng tự động cao nhất chính xác nhất. người chỉ là hỗ trợ chỉnh và kiểm tra."* · *"auto label, tự động gán nhãn là vậy. nếu autoline làm tự động cả detect và dán đúng lớp thì reviewer ngồi chơi tiết kiệm công."* — [nguồn](../source/20261104_andy_aln_tu_dong_hoa_cao_nhat.md)
**Hệ quả với phương án:** máy phải **điền sẵn mọi thứ** (box · lớp · mask) ở chất lượng cao nhất có thể; người **xác nhận một lần hoặc sửa**, không làm từ đầu. Nguyên tắc D1.1 vẫn giữ theo nghĩa: nhãn giao khách là nhãn **đã qua người kiểm** — nhưng việc kiểm là **xác nhận / sửa đề xuất của máy**, không phải tự gán.

**0-F.1 Thước đo mục tiêu duy nhất = công người kiểm trên mỗi ảnh**
| Chỉ số | Định nghĩa | Hướng |
|---|---|---|
| **% ảnh chấp nhận nguyên** | ảnh người bấm "đúng" không sửa gì | tăng |
| **thao tác / ảnh** | xoá box + thêm box + sửa hình + đổi lớp + sửa mask | giảm |
| **phút / ảnh** (active) | đo tại Kinectrics (D3) | giảm |
| **lỗi lọt qua người** | nhãn sai người vẫn chấp nhận — đo bằng **ảnh gold cài ẩn** trong lô (người không biết) | ≤ ngưỡng chốt trước |
Mọi tối ưu model (tìm vùng, xác minh, phân lớp, mask) được chọn theo **mức giảm thao tác / ảnh**, không theo một số P hay R riêng lẻ.

**0-F.2 Mức tự động cho từng đầu ra — lộ trình lên dần theo bằng chứng**
| Mức | Ý nghĩa | Box | Lớp | Mask |
|---|---|---|---|---|
| **L1 — máy nháp, người sửa** | máy vẽ, người xoá / thêm / kéo | **hiện tại** (U2 + lọc) | — | — |
| **L2 — máy điền sẵn, người xác nhận** | máy điền đầy đủ, người bấm xác nhận hoặc sửa | khi bộ xác minh đạt (EXP-032) | **ngay** cho lớp đạt mức Human-assist ở EXP-029: **điền sẵn lớp tốt nhất + độ tin cậy** (không để trống); lớp tin cậy thấp → điền sẵn + đánh dấu "kiểm kỹ" | khi EXP-030 đạt (theo lớp) |
| **L3 — máy tự chấp nhận, người kiểm mẫu** | đầu ra tin cậy cao vào thẳng nhãn; người chỉ kiểm **mẫu ngẫu nhiên** + ảnh gold cài ẩn | box tin cậy cao khi precision (cận dưới) đạt ngưỡng qua **nhiều lô mới** | **theo từng lớp**, khi precision lớp đạt ngưỡng qua nhiều lô + tỉ lệ lỗi lọt ≤ ngưỡng | theo lớp |
Ngưỡng L2 → L3 chốt **trước** lô đánh giá, theo GPT vòng 3 (sau khi audit phân bố lỗi + chi phí bỏ sót từng lớp). **Auto-accept không đóng vĩnh viễn** — mở **dần theo lớp** khi số đo cho phép (sửa D7.6 / D1.3: "đóng ở Stage 1" → "mở theo lớp khi đạt").

**0-F.3 Ngăn xếp kỹ thuật cho độ chính xác cao nhất (máy làm tối đa)**
| Tầng | Kỹ thuật tốt nhất hiện có → hướng tối ưu | Thử nghiệm |
|---|---|---|
| 1 Tìm vùng | U2 (GPT v2.3 + RF-DETR Hydro 1) + **lọc vùng cáp** + IoMin 0,3–0,4 + cổng ảnh mềm (đồng ý 3 lượt GPT) | EXP-032 |
| 2 Xác minh "có vết không" | **bộ xác minh song song**: DINOv2 + phân loại nhẹ (mẫu dương / âm 6 nhóm) · Qwen 2B local có / không — giữ bộ tốt nhất hoặc cả hai | EXP-032 |
| 3 Gọi lớp | chọn **kỹ thuật tốt nhất theo từng lớp** (K1 GPT M1 · K2 DINOv2-kNN · K3 RF-DETR đầu lớp · R7k Hydro 7); **kết hợp khi đồng ý → độ tin cậy cao hơn**; hiệu chỉnh tin cậy theo lớp | EXP-029 |
| 4 Hình học | SAM 3, kiểu prompt tốt nhất theo lớp (hộp thẳng / theo OBB / OBB + điểm ±) | EXP-030 |
| 5 Học liên tục | **mỗi thao tác sửa của người = dữ liệu**: box xoá → mẫu âm khó · lớp đổi → mẫu khó cho phân lớp · box thêm → vết bị sót; **chọn lô tiếp theo bằng active learning** (ưu tiên ảnh máy kém chắc nhất → mỗi giờ người sửa cải thiện model nhiều nhất); train lại RF-DETR / bộ xác minh / ngân hàng kNN theo lô | vòng Stage 1 (FID-009 / FID-010) |
| 6 Detector khách (Stage 2) | RF-DETR học nhãn khách đã kiểm (khởi tạo Hydro) dần thay U2; box xoay (OBB) nếu số Kinectrics cho thấy người tốn công sửa hình | P6 · FID-011 |

**0-F.4 Rủi ro của tự động cao và cách giữ chính xác**
| Rủi ro | Cách kiểm soát |
|---|---|
| **Người tin máy quá** (bấm chấp nhận cả khi máy sai — automation bias) | cài **ảnh gold ẩn** vào mỗi lô → đo % lỗi lọt; nếu vượt ngưỡng → hạ mức tự động của lớp / box đó |
| Lớp khó (crushed ↔ long scratch) điền sẵn sai hàng loạt | điền sẵn + cờ "kiểm kỹ" + 2 ứng viên cho cặp dễ nhầm; L3 không mở cho lớp chưa đạt |
| Model tự học lại lỗi của chính nó | chỉ nhãn **đã qua người kiểm** vào train (D1.4); `not_defect` của AI không phải nhãn âm (D13.d) |
| Đo tự động trên dữ liệu đã thấy | đánh giá mức tự động trên **lô / lượt quay chưa dùng** (D13.h) |

**Thay đổi so với bản trước (khi Andy duyệt 0-F):** D1.3 "không auto-accept" → **"auto-accept mở dần theo lớp khi đạt ngưỡng (L3)"** · D2.4 / D6.2 / D12.2 "gợi ý không chọn sẵn / người chọn lớp" → **"điền sẵn lớp tốt nhất + độ tin cậy, người xác nhận / sửa"** · D6.6 mask "tắt" → **"điền sẵn khi EXP-030 đạt"** · thêm chỉ số 0-F.1 vào FID-000 v0.7 · FID-009 hỗ trợ **ảnh gold ẩn** + **chọn lô active learning**.

### 0-A. Ba AI nói gì — theo chủ đề
| Chủ đề | GPT | Copilot | Claude (số đo / kiểm) | Đồng thuận? |
|---|---|---|---|---|
| **Phương án chung** | C có bổ sung: box nháp có giám sát, lớp do người, mask theo EXP-030 | A có điều kiện: đi Stage 1 nhưng chưa tuyên bố thắng | hai phương án **cùng nội dung** | ✅ 3 / 3 |
| **Cổng ô 5** | "YES có giới hạn"; cờ: R tâm thay IoU | "Operational YES", không production ready | YES theo luật đã duyệt, nhưng **lệch QĐ 94** (IoU 0,5: U2 0,378) → CA | ✅ 3 / 3 (YES có giới hạn) |
| **Tìm vùng Stage 0** | GPT + RF-DETR Hydro 1 có giám sát | v1: U2 · v2: "GPT riêng" (tự mâu thuẫn) | EXP-027: chỉ **U2 (gộp)** đạt; GPT riêng 0,550 không đạt | ✅ 2 / 3 + số đo → **U2** |
| **Khoá nguồn nháp** | chưa — đo thao tác / giờ trước | chưa — "U2 thắng recall ≠ tốt nhất" | đúng; giữ U2 / Hydro 1 / Hydro 7 / U5 | ✅ 3 / 3 |
| **Gọi lớp Stage 0 / 1** | người chọn; AI gợi ý "unverified"; khoá crushed | người chọn (Class = Human) | đúng — crushed 0 / 33, M1 LineVue 54 % | ✅ 3 / 3 |
| **Kỹ thuật gợi ý lớp** | v2: crop + phân cấp + nhiều bộ phân loại + tầng quyết định + abstention; GPT M1 · RF-DETR · DINOv2-kNN · CLIP · classifier crop | v2: so GPT M1 · RF Hydro 7 đầu lớp · DINOv2-kNN; bảng **2 cột Hydro + Gold E3** | K1 GPT M1 · K2 DINOv2-kNN ngân hàng mẫu lớn dần · K3 RF-DETR đầu lớp; chọn **theo từng lớp** | ✅ 3 / 3 (cùng 3 kỹ thuật chính) |
| **Đo gọi lớp (EXP-029)** | bỏ G2; chống selection bias; coverage / selective / uncertain; **3 mức** thay PASS | thêm **cột Hydro**; **đo toàn chuỗi** detect × class | nhận cả hai; RF Hydro 7 cột Hydro chỉ khi 0 giao nhau | ✅ bổ sung nhau |
| **Phân cấp lớp** | nhóm A cấu trúc / B bề mặt / C bám — có điều kiện | không gộp; cảnh báo lớp cha | chỉ khi ma trận nhầm cho thấy tách được; không đổi taxonomy | ✅ (có điều kiện) |
| **Mask SAM 3 (EXP-030)** | 3 kiểu prompt (hộp thẳng / theo OBB / OBB + điểm ±); Đ / S / H không đủ một mình | + box + điểm dương | nhận GPT; mask tắt mặc định tới khi đạt | ✅ 3 / 3 |
| **Giờ người** | Kinectrics đo; 7 thứ phải log; thiết kế A / B; active ≠ working_time | Kinectrics đo; 4 thứ phải log | đúng — E3 117 phút đồng hồ vs 41 phút working_time | ✅ 3 / 3 |
| **Thứ tự** | khoá kết quả → ALN-133 box-only + 029 + 030 song song → Stage 1 + benchmark | ALN-133 → 029 → 030 | FID ALN-133 **song song** 029 / 030 (rẻ, quyết ALN-133 đẩy gì) | ✅ (khác nhẹ thứ tự) |
| **Cờ đỏ chọn trên pilot** | pilot không phải bằng chứng | "làm số gold lạc quan" | GPT đúng; Copilot đọc ngược | GPT + Claude |

### 0-B. PHƯƠNG ÁN TỐT NHẤT (hợp nhất)
**Tên:** *Stage 1 — tự động hoá cao nhất, người kiểm tra* (theo 0-F): **máy điền sẵn box + lớp + mask ở độ chính xác cao nhất; người xác nhận hoặc sửa; mức tự động lên dần theo lớp (L1 → L2 → L3) khi số đo cho phép; thước đo = công người kiểm / ảnh.**

| Thành phần | Chọn | Căn cứ |
|---|---|---|
| **Nguyên tắc** | đề xuất **vùng** được trước khi đủ năng lực gọi lớp; đề xuất **lớp** chưa kiểm chứng **không** thành nhãn khách; không auto-accept; chỉ nhãn duyệt vào train; gold E3 khoá | GPT 264 · Andy "rất chuẩn" · 3 / 3 AI |
| **Cổng ô 5** | **YES có giới hạn** (vận hành) — chưa chứng minh giảm giờ, chưa đủ triển khai; báo kèm IoU 0,5 | 3 / 3 AI + CA |
| **Tìm vùng** | **U2 = GPT v2.3 + RF-DETR Hydro 1**; Hydro 1 / Hydro 7 / U5 chạy cạnh để so | EXP-027 |
| **Tăng precision** | **P1 thuật toán** (lọc mask sợi cáp · phân tầng đồng thuận "chắc / nghi" · đồng ý cục bộ cho box GPT) + **P2 model song song** (bộ xác minh từng box: DINOv2 dương / âm · Qwen local có / không) → EXP-032; **P3** mẫu âm khó (box người xoá) + thêm nhãn ở Stage 1; **P4** detector box xoay để sau | D13 · RPT-015 §3b |
| **Gọi lớp** | **máy điền sẵn lớp tốt nhất + độ tin cậy** (kỹ thuật tốt nhất theo từng lớp); người xác nhận / sửa; lớp tin cậy thấp hoặc cặp dễ nhầm → điền sẵn + cờ "kiểm kỹ" + 2 ứng viên; tự chấp nhận (L3) mở theo lớp khi đạt | Andy 0-F · 3 / 3 AI (kỹ thuật) |
| **Kỹ thuật gợi ý lớp** | K1 GPT M1 · K2 DINOv2-kNN (ngân hàng mẫu lớn dần, 0 USD) · K3 RF-DETR đầu lớp → chọn **theo từng lớp** bằng EXP-029; K2b classifier crop khi đủ mẫu; K4 CLIP tuỳ chọn | GPT v2 · Copilot v2 · Claude |
| **Mask** | **điền sẵn** theo lớp khi EXP-030 đạt (kiểu prompt tốt nhất); lớp chưa đạt → chỉ box | Andy 0-F · 3 / 3 AI |
| **Công cụ** | **ALN-133**: đẩy box nháp vào CVAT + nguồn / version từng box + log thao tác / thời điểm + lưu riêng gốc / cuối + round-trip CVAT | GPT · Copilot |
| **Giờ người** | **Kinectrics đo** theo thiết kế A / B (vẽ tay vs sửa nháp, ngẫu nhiên, đảo thứ tự), tách active / idle | Andy · 3 / 3 AI |
| **Thứ tự** | (1) commit / khoá kết quả → (2) QĐ + CA + bộ FINAL → (3) FID ALN-133 ∥ EXP-029 v0.3 ∥ EXP-030 v0.2 → (4) code ALN-133 + round-trip → (5) lô Stage 1 + benchmark Kinectrics → (6) gold đợt 2 → (7) Stage 2 | GPT · Copilot · Claude |

### 0-C. Ý KIẾN CLAUDE (trình Andy)
1. **Đồng ý phương án 0-B.** Ba AI hội tụ về cùng một kiến trúc; chỗ khác nhau chỉ là thứ tự và tên gọi. Số đo EXP-027 ủng hộ: không nguồn đơn nào đạt, gộp đạt sát ngưỡng với P thấp → đúng là "đủ để người sửa, chưa đủ để tin".
2. **Claude tự nhận lỗi (CA):** README EXP-027 đặt R ghép tâm làm số cổng chính, lệch QĐ 94. Không sửa số; từ nay mọi cổng nháp lấy **IoU 0,5 làm số chính** và báo kèm R tâm. Tính theo IoU 0,5 thì U2 chỉ 0,378 — đây là lý do thêm để gọi "YES **có giới hạn**".
3. **Rủi ro lớn nhất còn lại** không phải model mà là **dữ liệu chấm**: gold 20 ảnh cùng lượt quay với pilot, một người vẽ. Mọi so sánh nguồn (tìm vùng hay gọi lớp) trên gold E3 chỉ là xu hướng → gold đợt 2 (lượt quay chưa dùng) và số đo vận hành tại Kinectrics mới là bằng chứng quyết định.
4. **Gọi lớp:** Claude dự đoán (V3, chưa đo) K2 (so ảnh mẫu đã duyệt) sẽ có ích nhất ở Stage 1 vì tự tốt lên theo nhãn của chính khách, còn crushed sẽ khó với mọi kỹ thuật ở cỡ mẫu hiện tại — nên thiết kế CVAT phải chạy tốt **cả khi không có gợi ý lớp**.
5. **Không nhận:** chỉnh top K / cổng ảnh trên gold · "Stage 0 tìm vùng = GPT riêng" · định nghĩa lớp do GPT tự diễn giải · baseline người chọn lại lớp bằng chính Andy.
6. **Precision thấp là nút thắt vận hành số 1** (cả 3 AI đồng ý): Claude đề xuất **không thay model**, mà thêm **thuật toán hậu xử lý + bộ xác minh song song** (D13, EXP-032, 0 USD) và để **mẫu âm từ box người xoá** ở Stage 1 sửa gốc rễ; detector box xoay chỉ khi số Kinectrics cho thấy cần.
7. **Theo định hướng Andy (0-F):** mục tiêu là **tự động cao nhất**; "người chọn lớp" chỉ là mức khởi đầu cho lớp máy chưa đạt, không phải thiết kế đích. Claude đề xuất **lộ trình L1 → L2 → L3 theo lớp**, đo bằng **công người / ảnh** + **ảnh gold cài ẩn** để tự động hoá không làm giảm chính xác.
8. **Đề nghị Andy duyệt** theo một trong hai cách: **"duyệt 0-B + 0-F"** (duyệt phương án, Claude ghi QĐ + CA và chi tiết theo D1–D13, sửa các mục theo 0-F), hoặc duyệt / sửa từng mục **D1–D13** bên dưới.

### 0-G. DANH MỤC FID / THỬ NGHIỆM PHÁT SINH — xếp theo ưu tiên (sau QĐ 119; Andy: "list toàn bộ các fid liên quan … mục đích giải quyết gì, data / đầu vào, đầu ra mong đợi, sắp xếp theo thứ tự ưu tiên")
Mỗi mục vẫn phải có tài liệu riêng Andy duyệt trước khi làm (QĐ 109). Trạng thái tại 2026-11-04.

| Ưu tiên | Mã | Loại | Mục đích — giải quyết gì | Dữ liệu / nguồn đầu vào | Đầu ra mong đợi | Phụ thuộc · khi nào | Trạng thái |
|---|---|---|---|---|---|---|---|
| **1** | **FID-000 v0.7** thước đo | FID (sửa) | Một thước cho mọi thử nghiệm sau: **IoU 0,5 là số chính** (sửa lệch CA-029); thêm chỉ số cho tự động hoá: 3 loại precision · box xoá / kéo · gọi lớp (macro-F1, coverage, selective, uncertain, ECE) · mức tự động L2 / L3 · công người kiểm · lỗi lọt · bộ xác minh · leave-one-video-out · chi phí | QĐ 94 / 119 · CONS-044 · `score.py` / `stats.py` hiện có | Đặc tả §3.15 (N1–N11) duyệt → code thêm hàm + canary C29–C36 | Không phụ thuộc · **ngay** | §3.15 **viết xong** — chờ duyệt ([FID-000](../../features/ALN-FID-000_20261029_THUOC_DO.md)) |
| **2** | **EXP-032** tăng precision | Thử nghiệm | Nút thắt vận hành số 1: nháp gộp **P 0,237** → người xoá nhiều. Tìm cách **bớt box sai, không mất vết**, không thay model | Pilot 23 ảnh (dự đoán kiểm chéo EXP-026 + GPT v2.3 E1 + mask sợi cáp); xác nhận một lượt gold E3 (dự đoán EXP-027) | Bảng nguyên nhân box sai · cấu hình lọc tốt nhất (lọc vùng cáp · IoMin 0,3–0,4 · top 7 · cổng mềm · tầng "chắc / nghi") · bộ xác minh DINOv2 / Qwen với AUROC + % box sai bỏ được / vết mất | FID-000 v0.7 (thước) · **ngay**, 0 USD | README **v0.1 viết xong** — chờ duyệt ([EXP-032](../../../experiments/ALN-EXP-032_20261104_TANG_PRECISION_NHAP/README.md); ngưỡng ở v0.2 sau audit) |
| **3** | **EXP-029 v0.3** gán lớp | Thử nghiệm | Chọn **kỹ thuật gán lớp tốt nhất theo từng lớp** để máy **điền sẵn lớp** (QĐ 119); biết lớp nào lên L2 được, crushed có cứu được không | 60 vết gold E3 (box gold) · 236 đơn vị vết Hydro (EXP-017, nhãn chuyên gia) · 80 vết pilot làm mẫu kNN · 12 model EXP-027 | Bảng engine × lớp (Hydro + gold E3): GPT M1 · DINOv2-kNN · RF-DETR 4 lớp · Hydro 7 giữ đầu 7 lớp (· CLIP tuỳ chọn); ma trận nhầm · coverage / selective · mức Research / Human-assist / Auto-accept theo lớp · toàn chuỗi detect × class | FID-000 v0.7 · **ngay**, ~0,8 USD · ~30–50 phút GPU | **v0.3 viết xong** — chờ duyệt ([README](../../../experiments/ALN-EXP-029_20261104_GOI_TEN_LOP_GOLD_E3/README.md)) |
| **4** | **EXP-030 v0.2** mask SAM 3 | Thử nghiệm | Biết **lớp nào giao mask tự động được** (L2 mask) — vết mảnh xiên dễ ra mask xấu | 60 box gold E3 (32 % box xoay) · SAM 3 local | 3 kiểu prompt (hộp thẳng / theo OBB / OBB + điểm ±) × lớp: số đo máy (mask / box, tràn) + Andy Đ / S / H → kết luận theo lớp: giao mask / + cờ / chỉ box | **ngay**, 0 USD · Andy ~10 phút | **v0.2 viết xong** — chờ duyệt ([README](../../../experiments/ALN-EXP-030_20261104_SAM3_MASK_VET_LV/README.md)) |
| **5** | **FID-009** Stage 1 + CVAT | FID (mới) | Công cụ **đưa nháp máy vào CVAT** để người kiểm và để **đo công người** (thước mục tiêu QĐ 119) | Nháp tốt nhất (EXP-032) · lớp điền sẵn (EXP-029) · mask (EXP-030) · lô ảnh LineVue chưa dùng | Đẩy box + lớp + mask + độ tin cậy + **nguồn / version từng box** · log thao tác / thời gian / người · lưu gốc vs cuối · **ảnh gold cài ẩn** · **chọn lô active learning** · round-trip CVAT · box người xoá → mẫu âm | Viết song song 1–4; **code sau** khi FID APPROVED | **v0.1 viết xong** — chờ duyệt ([FID-009](../../features/ALN-FID-009_20261104_STAGE1_CVAT_NHAP_TU_DONG.md)) |
| **6** | **FID-014** khai báo lớp (sửa) | FID (sửa) | **Bảng định nghĩa lớp + cặp dễ nhầm** làm nền cho prompt GPT, ngân hàng mẫu kNN, hướng dẫn người kiểm (gộp ALN-129) | FID-007 / thẻ lớp `hydro7_tu_dien` · ví dụ LineVue đã duyệt (pilot / lô Stage 1, không gold) · kết quả EXP-029 | Mỗi lớp: định nghĩa · dấu hiệu nhận / loại trừ · ví dụ dương / dễ nhầm; cặp crushed ↔ long scratch · bent ↔ spaced · crushed ↔ broken; schema gợi ý lớp (`suggested_class` · `alternative_classes` · `uncertain` · `confidence` theo kỹ thuật) | Song song EXP-029 | **§3.13 (v1.5 DRAFT) viết xong** — chờ duyệt ([FID-014](../../features/ALN-FID-014_20261031_KHAI_BAO_LOP.md)) |
| 7 | EXP-027 bổ sung (CA-029) | Phân tích | Đóng CA-029: độ nhạy theo lượt quay | Dự đoán đã lưu EXP-027 | Leave-one-video-out cho R / P @ 0,5 → README EXP-027 v1.3 | Sau FID-000 v0.7 code | chờ |
| 8 | **FID-008** SAM 3 box → mask → OBB | FID (mới) | Module mask chính thức cho pipeline | Kết quả EXP-030 (kiểu prompt thắng theo lớp) | Code mask + OBB, bật theo lớp, `mask_approved` riêng | Sau EXP-030 | chưa |
| 9 | **FID-010** phân xử nguồn nháp + gợi ý lớp + mức tự động | FID (mới) | Tầng quyết định: chọn nguồn nháp, kỹ thuật gán lớp **theo lớp**, ngưỡng L2 / L3, luật hiển thị | Kết quả EXP-029 · EXP-032 · số vận hành (EXP-031) | Luật + cấu hình khoá: nguồn nháp · engine lớp theo lớp · ngưỡng hiệu chỉnh · điều kiện mở L3 | Sau EXP-029 / 032 (+ số Kinectrics để mở L3) | chưa |
| 10 | **EXP-031** benchmark vận hành tại Kinectrics | Thử nghiệm (giao thức) | Đo **công người thật** — câu Kinectrics quan tâm: nháp có làm người nhanh hơn không | Lô ảnh mới (lượt quay chưa dùng) · FID-009 · ảnh gold ẩn | A vẽ tay vs B kiểm nháp (U2 / Hydro 1 / U5), ngẫu nhiên + đảo thứ tự: % ảnh chấp nhận nguyên · thao tác / ảnh · phút active / ảnh · lỗi lọt, theo lớp | Sau FID-009 code | chưa |
| 11 | **ALN-164** gold đợt 2 + chấm lại | Dữ liệu + thử nghiệm | Gold độc lập hơn để **chọn kiến trúc dài hạn** + hiệu chỉnh kết luận 2a | A: 30–40 ảnh chưa xem · B: lượt quay `_09` / `_14` (chưa dùng — nghiêng B) | Gold 50–60 ảnh khoá + chấm lại các nhánh tìm vùng / gán lớp | Giai đoạn cải tiến; Andy chọn A / B | chưa |
| 12 | K2b classifier nhỏ trên crop | Thử nghiệm | Gán lớp mạnh hơn kNN khi đủ mẫu | Crop vết đã duyệt từ lô Stage 1 | Classifier (vd đầu tuyến tính trên DINOv2) theo lớp, so K1 / K2 / K3 | Stage 1 khi đủ mẫu | chưa |
| 13 | EXP-028 tô nền dải cáp | Thử nghiệm | Bớt nền trong dải cáp (8–27 %) | Pilot + gold E3 + mask sợi | Màu tương phản (ΔE2000) · so có / không tô | **Hoãn** (Andy) | README v0.1 hoãn |
| 14 | P6 đường học RF-DETR (ALN-152) | Thử nghiệm | Bao nhiêu nhãn thì detector khách đủ thay / bù GPT | Nhãn đã kiểm ở Stage 1 (~50 / 100 / 170 ảnh) | Đường R / P theo số ảnh | Stage 1 → 2 | chưa |
| 15 | **FID-011** Stage 2 detector khách | FID (sửa) | Detector học nhãn khách thay dần U2 | Nhãn đã kiểm · khởi tạo Hydro | Train / split theo video + validation · cổng theo lớp · retrain theo lô | Stage 2 | chưa |
| 16 | FID-012 pipeline một lệnh | FID (mới) | Bàn giao người dùng đơn (slide C) | Toàn bộ module trên | Một lệnh chạy đầu → cuối | Cuối | chưa |

### 0-E. Phương án 0-B sinh ra bao nhiêu FID / thử nghiệm (EXP) *(bản trước — 0-G thay khi lệch)*
Mã FID lấy theo danh mục đã đặt sẵn trong `configs/pipeline_map.yaml` (FID-008 / 009 / 010 / 011 / 012 chưa viết); EXP-031 là mã mới dự kiến. Mỗi FID / EXP vẫn phải viết riêng và Andy duyệt trước khi làm (QĐ 109).

**FID — 5 trong kế hoạch gần + 2 về sau**
| # | FID | Mới / sửa | Nội dung | Từ mục | Khi nào |
|---|---|---|---|---|---|
| 1 | **FID-009** Stage 1 — lô + CVAT (ALN-133) | **mới** | đẩy box nháp vào CVAT (box-first) · nguồn + version từng box · gợi ý lớp tuỳ chọn "unverified" (2 ứng viên, cảnh báo lớp cha) · lưu riêng gốc / cuối · trạng thái box / mask riêng · log thao tác + thời điểm + người / phiên · **round-trip CVAT** | D6 · D12.2 | **ngay** (P0) |
| 2 | **FID-000 v0.7** hợp đồng chỉ số (ALN-122) | sửa | **IoU 0,5 là số chính** (ghép tâm chẩn đoán) · FP / ảnh · chỉ số gọi lớp (macro-F1, balanced accuracy, P / R theo lớp, coverage, selective accuracy, uncertain, nhất quán 3 lượt) · **toàn chuỗi** detect × class · leave-one-video-out | D4.6 · D5.3 · D7.5 · D12.7b | ngay (trước EXP-029 chấm) |
| 3 | **FID-014** khai báo lớp | sửa | bảng định nghĩa lớp + dấu hiệu nhận / loại trừ + **cặp dễ nhầm** (crushed ↔ long scratch, bent ↔ spaced, crushed ↔ broken) + ví dụ LineVue đã duyệt · schema gợi ý lớp (`suggested_class` · `alternative_classes` · `uncertain` · `confidence` theo kỹ thuật) | D12.6 · D12.5d (gộp ALN-129) | song song EXP-029 |
| 4 | **FID-008** SAM 3 box → mask → OBB | **mới** | prompt thắng ở EXP-030 · bật theo lớp · `mask_approved` riêng | D8 | **sau** EXP-030 |
| 5 | **FID-010** phân xử nguồn nháp + gợi ý lớp | **mới** | tầng quyết định: nguồn tìm vùng (U2 / Hydro 1 / Hydro 7 / U5) + kỹ thuật gợi ý lớp **theo từng lớp** (K1 / K2 / K3, K2b, K4) + luật hiển thị + ngưỡng theo lớp | D5 · D12.1–D12.5 | **sau** EXP-029 + số vận hành Kinectrics |
| 6 | FID-011 Stage 2 — detector khách | sửa (nội dung cũ QĐ 57 đã lỗi thời) | train trên nhãn duyệt, khởi tạo Hydro, split theo video / nhóm vết + validation, cổng theo lớp | D2.5 | về sau |
| 7 | FID-012 pipeline một lệnh (slide C) | mới | bàn giao người dùng đơn | D9 bước 8 | về sau |

**Thử nghiệm (EXP) — 3 trong kế hoạch gần + 1 phân tích bổ sung + 4 về sau**
| # | EXP | Mới / sửa | Đo gì | Chi phí | Khi nào |
|---|---|---|---|---|---|
| 1 | **EXP-029 v0.3** gọi tên lớp | sửa README | K1 GPT M1 · K2 DINOv2-kNN · K3 RF-DETR 4 lớp (box gold + toàn chuỗi) · R7k Hydro 7 giữ đầu 7 lớp · K4 CLIP (tuỳ chọn); **2 cột thước Hydro 236 đơn vị + Gold E3**; 3 mức Research / Human-assist / Auto-accept (đóng) | ~0,8 USD · ~30–50 phút GPU | ngay sau duyệt |
| 2 | **EXP-030 v0.2** mask SAM 3 | sửa README | 3 kiểu prompt (hộp thẳng / theo OBB / OBB + điểm ±) trên 60 box gold; số đo máy + Andy Đ / S / H theo lớp | 0 USD · ~10 phút GPU · Andy ~10 phút | ngay sau duyệt |
| 2b | **EXP-032** tăng precision (mới) | P1 lọc mask cáp · phân tầng đồng thuận · đồng ý cục bộ + P2 bộ xác minh DINOv2 / Qwen; chọn trên pilot, chấm một lượt | 0 USD · < 1 giờ GPU | ngay sau duyệt (song song 029 / 030) |
| 3 | **EXP-031** benchmark vận hành tại Kinectrics | **mới** (AutoLine viết README / giao thức, Kinectrics chạy) | A vẽ tay vs B sửa nháp (U2 / Hydro 1 / U5), ngẫu nhiên, đảo thứ tự; phút / ảnh, phút / vết, thao tác, % giữ / xoá / thêm, theo lớp; active / idle | công Kinectrics | sau FID-009 code xong |
| — | EXP-027 bổ sung (không phải EXP mới) | phân tích lại dự đoán đã lưu | R @ IoU 0,5 + leave-one-video-out → README EXP-027 v1.2 + CA | 0 USD | ngay (cùng CA) |
| 4 | chấm lại trên **gold đợt 2** (ALN-164) | mới | hiệu chỉnh kết luận 2a + chọn kiến trúc dài hạn | 0 USD + công Andy vẽ | giai đoạn cải tiến |
| 5 | **K2b** classifier nhỏ trên crop | mới | khi ngân hàng mẫu Stage 1 đủ | 0 USD | Stage 1 |
| 6 | **EXP-028** tô nền dải cáp | đã có README (hoãn) | tô nền màu tương phản | ~0,16 USD | khi Andy mở lại |
| 7 | **P6** đường học RF-DETR ~50 / 100 / 170 ảnh (ALN-152) | đã có trong kế hoạch | khi nào detector khách đủ thay / bù GPT | GPU | Stage 1 → 2 |

**Tổng:** kế hoạch gần (sau "duyệt 0-B") = **3 FID** (FID-009 mới · FID-000 sửa · FID-014 sửa) + **3 EXP chạy ngay** (029 · 030 · 032) + **1 phân tích bổ sung** (EXP-027 v1.2); tiếp theo **2 FID** (008 · 010) + **1 EXP** (031 Kinectrics). Về sau: 2 FID (011 · 012) + 4 EXP (gold đợt 2 · K2b · 028 · P6).

## 0-D. CHI TIẾT TRÌNH DUYỆT D1–D12 (mỗi ý một dòng, có nguồn)
**Một câu:** Stage 0 **đủ để mở Stage 1 có người giám sát** (box nháp), **chưa đủ** để máy gọi tên lớp, giao mask, hay tuyên bố tiết kiệm giờ. AutoLine làm tiếp **công cụ đưa nháp vào CVAT có ghi nhật ký** (để Kinectrics đo giờ thật) và **hai phép đo rẻ song song** (gọi tên lớp · mask SAM 3).

**Căn cứ (V0):** EXP-027 trên gold E3 (20 ảnh / 60 vết / 14 lượt quay): gộp U2 (GPT v2.3 + RF-DETR Hydro 1) R ghép tâm 0,722 (3 seed 0,717–0,733) · KTC dưới 0,615 · R @ IoU 0,3 0,517 · **R @ IoU 0,5 0,378** · **P @ 0,3 0,237** · 7,1 box / ảnh · 29,7 box **tổng** trên 4 ảnh không có vết lớp (~7,4 / ảnh); không nguồn đơn nào đạt (Hydro 1 / Hydro 7 0,567 · GPT 0,550 · COCO 0,433). Gọi tên: GPT M1 Hydro 0,579 · M2 thuộc tính 0,252 FAIL · M1 LineVue pilot 44 / 82 = 54 % · **crushed 0 / 33** (25 → long scratch). Mask LineVue chưa đo (Hydro dự án trước: trần box chuyên gia 0,483 · box GPT 0,425 · long scratch 0,32–0,40). Giờ: nhật ký CVAT E2 `working_time` 20,3 phút / 10 ảnh · E3 đồng hồ 117 phút vs `working_time` 41 phút.
Ký hiệu nguồn: **C** = Copilot (câu Q) · **G** = GPT (dòng) · **A** = Andy · **Cl** = Claude bổ sung / chỉnh.

### D1 — Nguyên tắc kiến trúc (đề xuất ghi QĐ)
| # | Nội dung | Nguồn |
|---|---|---|
| D1.1 | AutoLine được **đề xuất vùng** trước khi đủ năng lực gọi tên lớp; **không** biến một đề xuất **lớp** chưa kiểm chứng thành nhãn khách hàng | G 264 · A "rất chuẩn" |
| D1.2 | Tách 3 chức năng, đo và duyệt riêng, không suy chéo: **tìm vùng** (localization) · **gọi tên lớp** (classification) · **hình học** (mask / OBB). Kết quả tốt ở tìm vùng không suy ra gọi tên tốt | G 2–4, 35–38 |
| D1.3 | **Không auto-accept** box, lớp hay mask ở Stage 0 / 1 | G 29, 109, 235 |
| D1.4 | **Chỉ nhãn người duyệt** vào tập train; không dùng pseudo-label chưa duyệt | G 70, 197 |
| D1.5 | **Gold E3 khoá** theo FID-013: không train, không chỉnh prompt, không chọn ngưỡng / top K / cổng / checkpoint trên E3 | G 112, 198, 222 · C Q2 (Cl chỉnh) |
| D1.6 | **Không gộp** crushed ↔ long scratch trong taxonomy; lớp cha chỉ dùng cho giao diện / báo cáo; không tạo lớp mới để cải thiện số | G 126–133 · C Q3 |

### D2 — Cổng ô 5 (đề xuất ghi QĐ)
| # | Nội dung | Nguồn |
|---|---|---|
| D2.1 | Cổng ô 5 = **"YES có giới hạn"** (Copilot: "Operational YES"): nháp gộp U2 tìm đủ vết để người sửa — **không** phải "production ready" | C Q1 · G 25, 231 |
| D2.2 | Ghi rõ trong mọi báo cáo: **chưa** chứng minh giảm giờ người · **chưa** đủ để triển khai cho khách · tên lớp tự động **chưa đạt** · mask **chưa** xác nhận trên LineVue | C Q1 · G 24–32, 232–235 |
| D2.3 | Stage 1 gọi là **"supervised annotation-assistance pilot"**, không gọi "tự gán nhãn hoàn chỉnh" | G 199 |
| D2.4 | Stage 1 **không chờ** gọi tên lớp đạt: bắt đầu bằng box nháp + người tự chọn lớp | G 200, 254 |
| D2.5 | **Stage 2 chưa mở**: chỉ mở khi đủ nhãn khách đã duyệt + split độc lập theo video / nhóm vết + validation rõ + gold không rò; model mới phải tốt hơn trên gold theo từng lớp trọng yếu | G 245–247, 211 |

### D3 — Giờ người: Kinectrics đo thực tế (đề xuất ghi QĐ; sửa bộ FINAL cùng lượt)
| # | Nội dung | Nguồn |
|---|---|---|
| D3.1 | Bỏ cổng giờ F26 ("−20 %") khỏi điều kiện khép Stage 0 ở AutoLine; **không** đặt cổng giờ trên 10 ảnh Andy (chỉ là mốc nội bộ) | A · C Q5 · G 155 |
| D3.2 | AutoLine giao cho Kinectrics **thiết kế đo A / B**: nhóm A vẽ từ đầu · nhóm B sửa nháp; hai nhóm tương đương về lượt quay, lớp, cỡ, độ khó; **phân công ngẫu nhiên + đảo thứ tự** giữa người (giảm học / mệt); **không** để cùng một người làm cùng ảnh ở cả hai nhánh | G 166–169 |
| D3.3 | Kinectrics báo: phút / ảnh · **phút / vết đã xác minh** · số thao tác xoá / thêm / sửa / đổi lớp · % box giữ nguyên · % vết model bỏ sót người phải thêm · thời gian xử lý mask riêng · theo lớp (nhất là crushed, long scratch) | G 171–178 · C (kết luận: keep / delete / add %) |
| D3.4 | `working_time` CVAT **không** phải giờ lao động: tách **active / idle / chờ API / việc ngoài CVAT**; phần không đo được ghi giới hạn. Bằng chứng: E3 117 phút đồng hồ vs 41 phút `working_time` | G 179 · Cl (số E3) |

### D4 — CA: lỗi Claude ở EXP-027 (đề xuất ghi CA)
| # | Nội dung | Nguồn |
|---|---|---|
| D4.1 | README EXP-027 (Claude soạn, Andy duyệt QĐ 118) lấy **R ghép tâm** làm số cổng chính — **lệch QĐ 94 / CONS-040 X2** (ghép tâm chỉ chẩn đoán, số chính IoU 0,5) | G 208 · Cl kiểm |
| D4.2 | **Không sửa số đã chạy** (tôn trọng luật ghi trước — kết luận vẫn "YES theo luật đã duyệt", ghi rõ lệch FINAL) | C Q1 · G 227 |
| D4.3 | README EXP-027 v1.2 + mọi báo cáo kèm **R @ IoU 0,5** (U2 0,378; GPT 0,283; Hydro 1 0,283) cạnh R tâm | G 208 |
| D4.4 | Thêm phân tích **leave-one-video-out** (độ nhạy theo lượt quay) tính lại từ dự đoán đã lưu — không chấm cấu hình mới | G 213 |
| D4.5 | Sửa câu chữ: "29,7 box **tổng** trên 4 ảnh không có vết lớp (~7,4 / ảnh)" (phiếu CONS-043 viết mập mờ → GPT đọc sai) | Cl (G 17) |
| D4.6 | README EXP sau (cổng nháp): **IoU 0,5 là số chính**, ghép tâm chẩn đoán | G 208 · QĐ 94 |

### D5 — Nguồn nháp: không khoá sớm (đề xuất ghi QĐ)
| # | Nội dung | Nguồn |
|---|---|---|
| D5.1 | "U2 thắng recall" **≠** "U2 là nguồn nháp tốt nhất" — chưa khoá nguồn tới khi có % giữ / xoá / thêm và thời gian sửa thật | C (kết luận) · G 18, 252 |
| D5.2 | Đo vận hành giữ **U2 (gộp) · Hydro 1 · Hydro 7 · U5 (gộp + cổng ảnh RF-DETR chặn box GPT ảnh sạch)** cạnh nhau; ALN-133 ghi nguồn từng box để so | C (kết luận, Q2b) · G 194 |
| D5.3 | Thêm **FP / ảnh** (box trên ảnh sạch) vào tiêu chí mọi cổng nháp sau | C Q2c |
| D5.4 | Tăng P: **không** chỉnh trên E3; khám phá luật trên pilot (vd thêm top 7 vào lưới; top 5 đã thử: R tâm 0,746 → 0,539) → khoá → kiểm trên **batch mới**; ưu tiên bỏ box sai có bằng chứng rõ, không dùng cổng ảnh quá mạnh làm mất recall | C Q2a (Cl chỉnh) · G 222 |
| D5.5 | Pilot **không phải bằng chứng** hiệu quả (chỉ dùng chọn cấu hình) | G 210 |

### D6 — ALN-133: công cụ đưa nháp vào CVAT (P0 — viết FID, code sau FID APPROVED)
| # | Nội dung | Nguồn |
|---|---|---|
| D6.1 | **Box-first:** đẩy box nháp vào CVAT, hiển thị rõ **nguồn** (GPT / Hydro 1 / Hydro 7 / U2 / U5) + **model / prompt version** từng box; không tự coi box là đúng | G 53, 159, 194 · C Q5 |
| D6.2 | Gợi ý lớp **tuỳ chọn**: hiện "AI suggestion – unverified", **không chọn sẵn**, có **2 lớp ứng viên** khi nhập nhằng + **cảnh báo lớp cha** (vd "scratch-like damage") khi crushed ↔ long scratch; schema: `suggested_class` · `alternative_classes` · `uncertain` · `evidence_attributes` · `model_version` | G 57–62, 133, 195 · C Q0, Q3 |
| D6.3 | Người: giữ / xoá / sửa hình / thêm / đổi lớp / đánh `uncertain`; **lưu riêng** box + lớp **gốc của model** và box + lớp **cuối người duyệt**; trạng thái **box và mask tách riêng** (`box_approved` / `mask_approved`, CONS-040 X8) | G 66–70, 162–163 |
| D6.4 | Log tối thiểu: `image_id` · `video_id` (lượt quay) · `batch_id` · thời điểm mở / bắt đầu / kết thúc / chuyển ảnh · từng thao tác · người thao tác + phiên (mã ẩn danh nếu cần) | G 158–164 · C Q5 |
| D6.5 | **Kiểm round-trip CVAT** trước khi giao: toạ độ · góc xoay / OBB · mask · class ID · ID nguồn không đổi sau xuất / nhập (bài học CA-024: xuất CVAT mất góc xoay, 24 / 90 box) | G 186 · Cl (CA-024) |
| D6.6 | Mask **mặc định tắt** tới khi EXP-030 đạt theo lớp | G 196 |
| D6.7 | Kèm tài liệu D3.2–D3.4 cho Kinectrics | G §6 |

### D7 — EXP-029 v0.3: gọi tên lớp (sửa README → trình lại; ~0,8 USD · ~30 phút GPU · đọc gold lần 2)
| # | Nội dung | Nguồn |
|---|---|---|
| D7.1 | Giữ: **GPT M1** trên crop box gold · **RF-DETR 4 lớp** · **Hydro 7 giữ đầu 7 lớp** (kiểm đúng ánh xạ 7 lớp ↔ ID, đầu phân lớp, dữ liệu train) · **DINOv2-kNN** (baseline phụ; mẫu chỉ từ pilot, loại ảnh cùng cụm gold P17 / P19) | G 78, 81, 82 · C Q3 |
| D7.2 | Bỏ: **G2** (tên tự do → từ điển) khỏi vòng này · **Grounding DINO** · M2 thuộc tính (không đầu tư thêm) | G 79 · C Q3 |
| D7.3 | Thêm: RF-DETR **chấm lớp trên crop box gold** (chống selection bias); bài chấm "lớp trên vết máy tự tìm" báo **riêng** | G 80 |
| D7.4 | Trả lời 4 câu: đúng lớp bao nhiêu trên vùng đã biết · nhầm sang lớp nào · có biết từ chối không · nếu chỉ nhận gợi ý tin cậy cao thì lỗi còn bao nhiêu / độ phủ giảm bao nhiêu | G 86–89 |
| D7.5 | Chỉ số bắt buộc: **macro-F1** · **balanced accuracy** · **P / R theo lớp** (crushed, long scratch, deposit) · **ma trận nhầm** · **coverage** · **selective accuracy** · **uncertain rate** · **nhất quán 3 lượt**; không dùng một số macro top-1 để quyết | G 90–100 |
| D7.6 | Thay PASS bằng **3 mức**: **Research signal** (hơn baseline, chưa hiện trong CVAT) · **Human-assist candidate** (được hiện gợi ý, không chọn sẵn) · **Auto-accept** (**đóng** ở Stage 1 — chỉ xét sau nhiều batch mới + đánh giá độc lập + cận dưới precision theo lớp vượt ngưỡng đã duyệt); **không** để macro bù lớp trọng yếu; **crushed khoá** ở mức không tự gợi ý như nhãn tin cậy tới khi có bằng chứng mới | G 106–110 |
| D7.7 | Chống rò: chấm 60 vết **một lượt**; mọi lựa chọn (k, ngưỡng, từ điển) chỉ trên pilot; không chọn nhánh thắng rồi báo cùng E3 như xác nhận độc lập; ghi "gold nội bộ, không độc lập theo video"; ghi giới hạn trí nhớ người | G 112–120 |
| D7.8 | "Tỉ lệ người đổi lớp" → đo ở ALN-133 / Kinectrics (không đo offline được) | G 101 (Cl chuyển) |
| D7.9 | Baseline "người chọn lớp không thấy gợi ý": **để sau** khi có người thứ hai (cùng Andy chỉ đo nhất quán có trí nhớ) | G 84 (Cl chỉnh) |

### D8 — EXP-030 v0.2: mask SAM 3 (sửa README → trình lại; 0 USD · ~10 phút GPU)
| # | Nội dung | Nguồn |
|---|---|---|
| D8.1 | 60 box gold E3; kết quả chia **theo lớp, cỡ, góc xoay** | G 139 |
| D8.2 | So **3 kiểu prompt**: (1) hộp thẳng (baseline) · (2) theo OBB: nhiều điểm dương / box nhỏ dọc trục vết · (3) OBB + điểm dương / **âm** (sợi bên cạnh / nền) theo **quy tắc cố định**, không chọn điểm sau khi xem mask; không mặc định (3) tốt hơn | G 140–143 · C Q4 (box + điểm dương) |
| D8.3 | Đo: Đ / S / H (Andy xem) **+** số đo máy: tỉ lệ mask bỏ sót phần vết · tỉ lệ mask **tràn sang sợi lân cận / ngoài box** · mask / box; theo dõi riêng long scratch, crushed, welded, deposit | G 145–150 · C Q4 |
| D8.4 | Đ / S / H **không** là tiêu chí duy nhất; đủ để quyết "giao mask hay chỉ box", **không** đủ làm benchmark chất lượng mask | G 135 · C Q4 |
| D8.5 | Mask chuẩn người vẽ (mask IoU độc lập, không vòng tròn SAM 3 chấm SAM 3): **tuỳ chọn, không làm lần này** (Andy phải vẽ mask ~20 vết) | G 145, 151 (Cl chỉnh) |
| D8.6 | Quyết theo lớp: giao mask / giao + cờ "kiểm kỹ" / **chỉ giao box**; mask hỏng thì Stage 1 vẫn chạy với box | G 153 |
| D8.7 | Thời gian sửa mask vs chỉ sửa box → đo ở ALN-133 / Kinectrics | G 149 (Cl chuyển) |

### D9 — Thứ tự việc (đề xuất ghi QĐ / kế hoạch)
| Bước | Việc | Nguồn |
|---|---|---|
| 1 | **Khoá kết quả** EXP-019 … 027 + provenance (đã có RUN_INFO / sha) → **commit** phiên 19 (Andy duyệt commit) | G 183, 258 |
| 2 | Ghi QĐ / CA (D1–D5, D9, D10) + cập nhật bộ FINAL (cổng ô 5, giờ người) + kế hoạch + pipeline | Cl |
| 3 | **Song song:** FID ALN-133 (D6) · EXP-029 v0.3 (D7) · EXP-030 v0.2 (D8) | G 226 · C Q6 (Cl chỉnh: song song) |
| 4 | Code ALN-133 + **round-trip CVAT** (D6.5) | G 186 |
| 5 | Lô Stage 1 có giám sát (box nháp, người duyệt toàn bộ) + benchmark tại Kinectrics (D3) | G 188–189 |
| 6 | **Gold đợt 2** (ALN-164): ưu tiên ảnh chưa xem, **lượt quay chưa dùng**, nhiều loại dây — để đánh giá độc lập hơn | G 190, 205 · C Q7 |
| 7 | DINOv2-kNN mở rộng / open-vocab / **tô nền (EXP-028, hoãn)**: chỉ tiếp tục nếu EXP-029 hoặc Stage 1 cho thấy giá trị | G 191 · C Q6 |
| 8 | Thu nhãn LineVue đã duyệt → mở Stage 2 (D2.5) | G 263 |

### D10 — Giới hạn bắt buộc trong mọi báo cáo cho khách
| # | Nội dung | Nguồn |
|---|---|---|
| D10.1 | Gold E3 chỉ 20 ảnh / 60 vết, **cùng 14 lượt quay** với pilot (khác cụm khung) — không độc lập theo video | G 20, 205 · C Q7 |
| D10.2 | **Người vẽ = người duyệt** (Andy, không chuyên); báo độ nhất quán; khi có người, **review thứ hai** cho lớp khó | G 212 · C Q7 |
| D10.3 | Chỉ **4 ảnh không có vết lớp** → chưa ước được báo nhầm trên ảnh sạch (→ ALN-161) | G 209 |
| D10.4 | P 0,237 → phải đo số box sai người xoá + thời gian sửa trước khi giao rộng | G 206 |
| D10.5 | KTC bootstrap theo 14 lượt quay có phụ thuộc → kèm leave-one-video-out | G 213 |
| D10.6 | welded 3 vết · deposit 7 vết → chỉ xu hướng | Cl (EXP-027) |

### D11 — Việc Claude tự làm thêm (không cần QĐ)
| # | Nội dung | Nguồn |
|---|---|---|
| D11.1 | Đọc `Andy_Note/audit*.md` để kiểm 3 ý GPT trích (VLM tìm vùng LineVue đo chưa đúng · dùng kết quả ngoài lưu đồ đổi kiến trúc · thiếu bằng chứng độc lập chuyển giai đoạn) → báo Andy | G 215 |
| D11.2 | Cập nhật REF-013 v1.2 (bối cảnh cho AI mới): bỏ thiết kế cũ + số lấy từ nhãn v1.5 | Cl |

### D12 — GIẢI PHÁP KỸ THUẬT GÁN LỚP (classes) — theo giai đoạn (đề xuất Claude; Andy hỏi "dùng kỹ thuật nào để gán classes")
**Nguyên tắc chung (D1):** ở Stage 0 / 1 **người gán lớp cuối cùng** trong CVAT; máy chỉ **gợi ý** (unverified). Kỹ thuật gợi ý được chọn **theo từng lớp** bằng số đo EXP-029, không chọn một model cho cả 7 lớp. Khi nhãn đã duyệt đủ, **detector của khách tự gán lớp** (Stage 2) và chỉ được giữ khi qua cổng theo lớp.

**D12.1 — Ba kỹ thuật gợi ý lớp ứng viên (đo ở EXP-029 v0.3, chưa chọn):**
| Kỹ thuật | Cách gán lớp | Học từ gì | Ưu | Nhược / bằng chứng hiện có |
|---|---|---|---|---|
| **K1 — VLM chọn lớp (GPT M1)** | crop quanh box (+ khung ngoài) → GPT chọn **1 trong 7 lớp** theo thẻ định nghĩa lớp (hồ sơ hydro7), được trả `uncertain`; **3 lượt, đa số ≥ 2 / 3**, lệch → `uncertain` | không học — zero-shot (thẻ lớp chữ) | dùng ngay cho khách mới, không cần nhãn | Hydro 0,579 · LineVue pilot 54 % · **crushed 0 / 33** (25 → long scratch) · tốn tiền / lượt |
| **K2 — So ảnh mẫu (DINOv2-kNN)** | embedding DINOv2 của crop vết → tìm **k = 5 vết mẫu gần nhất** (cosine) trong **ngân hàng vết đã duyệt** → bỏ phiếu theo khoảng cách; xa mọi mẫu → `uncertain` | ví dụ đã duyệt của chính khách (hiện 80 vết pilot; **lớn dần theo mỗi lô Stage 1**, không cần train) | 0 USD, tự tốt lên khi có thêm nhãn duyệt, học đúng "kiểu vết của khách" | chỉ biết lớp có mẫu (hiện 4 / 7 lớp); dự án trước trên Hydro 0,70 (tập khác — chỉ hướng); chưa đo LineVue |
| **K3 — Detector có đầu phân lớp (RF-DETR)** | detector trả **box + lớp + điểm** trong một lượt; lớp lấy từ đầu phân lớp | nhãn LineVue đã duyệt (hiện 23 ảnh pilot; khởi tạo Hydro 7 lớp để mang tri thức 7 lớp) | một model cho cả tìm + gọi tên; là đích của Stage 2 | cần nhiều nhãn; Hydro 7 dùng thẳng trên LineVue không tín hiệu; lớp gọi trên vết máy tìm có selection bias (đo thêm trên crop gold) |

**D12.2 — Cách đưa gợi ý vào CVAT (ALN-133) — luật hiển thị:**
| Tình huống | Hiển thị cho người duyệt |
|---|---|
| kỹ thuật tốt nhất của **lớp đó** đạt mức **Human-assist candidate** (EXP-029) và tự tin | 1 lớp gợi ý "AI suggestion – unverified", **không chọn sẵn** |
| hai kỹ thuật **bất đồng**, hoặc cặp dễ nhầm (crushed ↔ long scratch) | **2 lớp ứng viên** + **cảnh báo lớp cha** ("scratch-like damage") |
| tất cả `uncertain` / lớp chỉ đạt **Research signal** / lớp bị khoá (crushed hiện tại) | **không gợi ý lớp** — người chọn từ đầu (danh sách 7 lớp thứ tự cố định) |
| mọi trường hợp | lưu `suggested_class` · `alternative_classes` · `uncertain` · `model_version` + lớp cuối người chọn (đo tỉ lệ người đổi lớp) |
(Kết hợp K1 + K2 bằng đồng thuận là **đề xuất Claude, chưa đo** — EXP-029 báo thêm số "khi hai kỹ thuật đồng ý" để kiểm.)

**D12.3 — Lộ trình theo giai đoạn:**
| Giai đoạn | Ai gán lớp | Kỹ thuật gợi ý | Điều kiện chuyển |
|---|---|---|---|
| **Stage 0 / đầu Stage 1** (hiện tại) | **người** | K1 / K2 / K3 chỉ ở lớp đạt Human-assist; crushed **không gợi ý** | — |
| **Stage 1 chạy lô** | **người** | **K2 ngân hàng mẫu lớn dần** sau mỗi lô (rẻ, cập nhật ngay) · K1 cho lớp K2 chưa có mẫu · đo lại theo lớp định kỳ trên gold | lớp đủ vết độc lập (ngưỡng theo đường học, X5) |
| **Stage 2** | **detector khách (K3)** gợi ý box + lớp; người vẫn duyệt | RF-DETR train trên nhãn đã duyệt (khởi tạo Hydro), retrain theo lô | **cổng theo lớp** (X5: định vị theo tổng vết, gọi tên theo lớp) trên gold; **Auto-accept** lớp nào chỉ mở khi cận dưới precision lớp đó vượt ngưỡng đã duyệt qua nhiều batch mới |

**D12.5 — Bổ sung từ GPT vòng 2 (§2.3):**
| # | Nội dung | Nguồn |
|---|---|---|
| D12.5a | **K2b — classifier nhỏ trên crop** (vd đầu tuyến tính trên DINOv2) train trên crop đã duyệt: thêm ở Stage 1 khi ngân hàng mẫu đủ (bước giữa kNN và detector) | G2 13 |
| D12.5b | **K4 — CLIP so crop với mô tả lớp** (zero-shot ảnh–chữ): nhánh **tuỳ chọn** trong EXP-029 (0 USD; cần chép checkpoint `ViT-L-14-336px` ~0,9 GB từ dự án trước — Andy duyệt) | G2 30, 34 |
| D12.5c | **Tầng nhóm (phân cấp)**: A cấu trúc sợi (broken · welded · bent · spaced) · B hư bề mặt (long scratch · crushed) · C bám (deposit) — **chỉ** thêm khi ma trận nhầm EXP-029 cho thấy nhóm tách được; dùng để hiển thị / cảnh báo lớp cha, **không** đổi taxonomy 7 lớp | G2 35–54, 60 · Cl (điều kiện) |
| D12.5d | `ai_confidence` **theo từng kỹ thuật** (K1 tỉ lệ phiếu 3 lượt · K2 khoảng cách kNN · K3 điểm detector — không so thẳng); ngưỡng **hiệu chỉnh theo lớp**, kèm tỉ lệ người sửa | G2 65–83 · Cl |
| D12.5e | Đánh giá gọi lớp cuối cùng trên **batch mới**, người gán **độc lập trước khi xem AI** | G2 62 |

**D12.6 — Bảng định nghĩa lớp + cặp dễ nhầm (việc mới, gộp ALN-129):** mỗi lớp: định nghĩa (từ FID-007 / thẻ lớp FID-014 — **không** dùng định nghĩa GPT tự diễn giải) · dấu hiệu nhận biết · dấu hiệu loại trừ · **ví dụ LineVue** đã duyệt (dương + dễ nhầm, chỉ từ pilot / lô Stage 1, không từ gold) · cặp dễ nhầm ưu tiên **crushed ↔ long scratch**, **bent ↔ spaced**, crushed ↔ broken (ALN-129). Dùng cho: thẻ lớp prompt K1 · ngân hàng mẫu K2 · hướng dẫn người duyệt (CVAT) · đọc ma trận nhầm. Andy là người chốt nội dung (không có chuyên gia).

**D12.7 — Bổ sung từ Copilot vòng 2 (§2.4):**
| # | Nội dung | Nguồn |
|---|---|---|
| D12.7a | Bảng chọn **engine gọi tên** trong EXP-029 có **2 cột thước**: **Hydro** (nhãn chuyên gia, **cùng 236 đơn vị vết EXP-017**: M1 đã có 0,579; DINOv2-kNN chạy lại trên đơn vị AutoLine, mẫu theo fold, không lấy fold đang chấm) và **Gold E3** (60 vết LineVue). RF Hydro 7 vào cột Hydro **chỉ khi** kiểm 0 giao nhau giữa dữ liệu train của checkpoint và 236 đơn vị (nếu không kiểm được → để trống, ghi lý do) | C2 169–181 · Cl (rò) |
| D12.7b | Đo **toàn chuỗi** trên gold E3: tìm vùng (U2 / Hydro 1 / Hydro 7) × gọi lớp (K1 / K2 / K3) → "% vết **tìm được và gọi đúng lớp**" + ma trận nhầm trên vết tìm được; báo cạnh số gọi lớp trên box gold | C2 216–223 · G 80 |
| D12.7c | Bảng lộ trình theo giai đoạn ghi rõ **3 cột: Tìm vùng · Gọi lớp · Mask** (bảng dưới) | C2 229–256 |

**Bảng lộ trình 3 cột (thay D12.3 khi Andy duyệt):**
| Giai đoạn | Tìm vùng (nháp box) | Gọi lớp | Mask |
|---|---|---|---|
| **Stage 0 → đầu Stage 1** (hiện tại) | **U2 = GPT v2.3 + RF-DETR Hydro 1** (đạt cổng có giới hạn); giữ Hydro 1 / Hydro 7 / U5 để so ở vận hành (D5) | **người chọn**; gợi ý K1 / K2 / K3 **chỉ** ở lớp đạt Human-assist (EXP-029); crushed không gợi ý | **tắt** tới khi EXP-030 đạt theo lớp |
| **Stage 1 chạy lô** | nguồn thắng ở đo vận hành (thao tác / giờ tại Kinectrics) | **người chọn**; K2 ngân hàng mẫu lớn dần · K2b classifier crop khi đủ mẫu · K1 cho lớp chưa có mẫu | theo lớp đã qua EXP-030 |
| **Stage 2** | RF-DETR khách (train nhãn duyệt, khởi tạo Hydro) | RF-DETR đầu lớp **hoặc** engine thắng ở bảng D12.7a, gợi ý → **người chốt**; auto-accept theo lớp chỉ khi precision lớp đạt qua nhiều batch | SAM 3 từ box detector (prompt thắng ở EXP-030) |

**D12.4 — Kỹ thuật đã loại cho gán lớp (có bằng chứng, không thử lại):**
| Kỹ thuật | Vì sao loại |
|---|---|
| GPT trích **thuộc tính → luật** suy lớp (M2 / G5) | EXP-017: 0,252 → FAIL (F07) |
| GPT **đặt tên tự do → từ điển** quy về lớp | tên trôi, cùng từ cho ảnh lỗi và ảnh tốt, "gouge" trỏ 2 lớp (dự án trước) — GPT 79 bỏ khỏi vòng này |
| **Hỏi từng lớp** một ("có crushed không?") | "đồng ý giả": F1 0,69 → 0,20 (dự án trước) |
| **Điểm (point)** thay box để gọi tên | Qwen điểm theo lớp F1 ≤ 0,25 ở 6 / 7 lớp (dự án trước); GPT điểm tìm vết 0,32 vs box 0,69 |
| **Qwen** tự đặt tên / gọi lớp | lặp từ trong prompt, không dùng được (dự án trước) |
| **RF-DETR Hydro 7 dùng thẳng** (không học nhãn khách) | EXP-020: P 0,05 · R 0,01 |
| **Gộp lớp** crushed + long scratch để số đẹp | che lỗi nhận diện, mất thông tin cho detector khách (C Q3 · G 126–133) |
| Grounding DINO / open-vocabulary (đợt này) | chưa có bằng chứng; để sau nếu EXP-029 / Stage 1 cho thấy cần (C Q3 · G 191) |

### D13 — GIẢI PHÁP TĂNG PRECISION (đề xuất Claude; Andy hỏi "cải thiện thế nào, dùng model khác, thuật toán khác hay model song song?")
**Box sai đến từ đâu (đã đo — RPT-015 §3b, pilot 15 ảnh kiểm, IoU 0,3, V0):** RF-DETR top 10: 150 box / 14 đúng → **40 trên ảnh sạch** (ép đủ 10 nháp) · **34 + 4 box thừa trên vết đã có** (vết dài mảnh bị cắt nhiều box) · **48 trên nền** (model chưa biết) · 10 trong vùng bất định. GPT v2.3: 65 box / 14 đúng → 11 ảnh sạch · 18 + 2 thừa trên vết · 17 nền. Gold E3 (EXP-027, nhìn ảnh): GPT vẽ box sai trên ảnh sạch (vệt sáng / bóng), RF-DETR thêm box nhỏ quanh vết thật; vết xiên dài → box thẳng lệch hình (R @ 0,5 thấp).
**Đã thử rồi (không lặp lại):** cổng ảnh theo điểm + IoMin-NMS → P 0,10 → 0,18 (đang dùng, QĐ 104) · **nối box dọc sợi → hỏng** (P 0,10 → 0,05: Andy vẽ từng đoạn) · top 5 → mất recall (R tâm 0,746 → 0,539) · cổng ảnh RF-DETR chặn box GPT (U5) → đánh đổi, mất ~1 vết · khởi tạo Hydro (P 0,10 → 0,23–0,28) · ô phóng ×2 → P giảm.

**Trả lời thẳng:** dùng **cả ba** — nhưng theo thứ tự rẻ → đắt và có bằng chứng:
| Mức | Loại | Giải pháp | Nhắm vào box sai loại nào | Bằng chứng / rủi ro | Chi phí |
|---|---|---|---|---|---|
| **P1** | **Thuật toán** (không train) | **Lọc theo mask sợi cáp:** bỏ box có tâm nằm ngoài mask SAM 3 của sợi cáp (mask đã có cho pilot / E3 / E2) | box trên nền ngoài thân cáp (đất, khung đỡ trong lề 16 px) | chưa đo; rủi ro: sợi lòi / sợi đứt chìa ra ngoài mask → giữ dải sát mép (như vùng `U`, FID-003) | 0 USD, vài phút |
| **P1** | **Thuật toán** | **Phân tầng theo đồng thuận** (thay "gộp phẳng" U2): box **cả GPT và RF-DETR cùng thấy** (trùng IoMin ≥ 0,5) → tầng **"chắc"** hiện rõ; box **một nguồn** → tầng **"nghi"** hiện mờ / bật tắt được trong CVAT. Recall giữ nguyên (không xoá box), người duyệt xử lý tầng "chắc" trước | box thừa của từng nguồn (GPT ảnh sạch, RF-DETR box nhỏ quanh vết) | chưa đo; P **của tầng "chắc"** dự đoán cao hơn nhiều (V3) — đo offline trên pilot | 0 USD |
| **P1** | **Thuật toán** | **Đồng ý cục bộ thay cổng cả ảnh:** box GPT chỉ giữ khi RF-DETR có **bất kỳ** box (kể cả điểm thấp) gần đó, hoặc GPT tự trả ≥ 2 / 3 lượt cùng chỗ | box GPT trên ảnh sạch (vệt sáng / bóng) | U5 (chặn cả ảnh) mất ~1 vết; làm cục bộ mềm hơn — chưa đo | 0 USD (GPT 3 lượt ~0,3 USD) |
| **P2** | **Model song song** (bộ xác minh, không thay model chính) | **Bộ xác minh từng box** chạy sau tìm vùng, trả "có vết / không" cho crop từng box: **(a) DINOv2 + phân loại nhẹ** học **mẫu dương** (vết đã duyệt) và **mẫu âm** (box sai đã biết trên pilot + dải cáp sạch) · **(b) Qwen3-VL 2B local** hỏi có / không trên crop | box trên nền + box thừa — loại "model chưa biết" (~35 % box sai RF-DETR) | (b): dự án trước Qwen hợp **xác minh vùng có sẵn** (AUROC 0,78, V2) dù **kém tìm vùng**; (a): chưa đo, nhưng **tự tốt lên ở Stage 1**: mỗi box người xoá = 1 mẫu âm khó miễn phí. Rủi ro: hỏi có / không dễ "đồng ý giả" (đã thấy ở hỏi lớp) → đo AUROC trước khi dùng | 0 USD · GPU vài phút |
| **P3** | **Huấn luyện** (cùng model) | **Mẫu âm khó + thêm nhãn:** đưa box người **xoá** ở Stage 1 + ảnh sạch đã xác nhận (ALN-161) vào train RF-DETR làm nền; train lại theo mốc ~50 / 100 / 170 ảnh (P6) | box trên nền (gốc rễ) — đòn bẩy dài hạn lớn nhất | dự án trước: đường học còn tăng ở 170 ảnh (V2); cần dữ liệu Stage 1 | GPU, theo lô |
| **P4** | **Model khác** (về sau) | **Detector box xoay (OBB)** cho vết mảnh xiên — box ôm đúng hình → bớt "box lệch hình bị tính sai" và bớt việc kéo sửa | vết xiên dài (32 % box gold xoay; R @ 0,5 thấp) | chưa có bằng chứng cần; chỉ làm khi số Kinectrics cho thấy người tốn nhiều công **sửa hình** box | đổi model — để sau |
| — | **Không làm** | thay GPT / RF-DETR bằng model mới ngay · hỏi GPT có / không từng box (tốn tiền + đồng ý giả) · nối box dọc sợi (đã hỏng) · chỉnh ngưỡng trên gold E3 | — | — | — |

**Bổ sung từ Copilot vòng 3 (§2.5) vào lưới chọn của EXP-032 (chỉ trên pilot):** top **7** (top 5 đã thử: mất recall) · IoMin **0,3 / 0,4** (lọc mạnh hơn — **không** phải 0,6 / 0,7 như Copilot ghi: code giữ box khi IoMin < ngưỡng) · **cổng ảnh mềm**: chặn ảnh chỉ khi RF-DETR điểm thấp **và** box GPT không lặp lại ở ≥ 2 / 3 lượt GPT.

**Đo tách "box sai" thành 2 loại cho người duyệt:** (1) **xoá** (box không có vết) · (2) **chỉ cần kéo sửa** (box trên vết nhưng lệch hình). P @ IoU 0,3 gộp cả hai thành "sai" — báo thêm **P theo tâm** (tâm box máy nằm trong vết) để biết bao nhiêu % "sai" thật ra chỉ là lệch hình. Công người khác nhau nhiều giữa xoá và kéo sửa.

**Kế hoạch đề xuất — EXP-032 "tăng P không mất recall" (README riêng, Andy duyệt):** P1 (lọc mask cáp · phân tầng đồng thuận · đồng ý cục bộ) + P2 (bộ xác minh DINOv2 dương / âm · Qwen có / không) — **chọn tham số trên dự đoán kiểm chéo pilot** (EXP-026, GPT E1 pilot; mẫu âm chỉ từ pilot) → khoá → chấm **một lượt** (gold E3 lần đọc mới — Andy duyệt — hoặc lô Stage 1 đầu). Mức ghi trước (đề xuất): **P tầng "chắc" ≥ 0,40 với R tâm toàn bộ không giảm** (vì không xoá box) · bộ xác minh: AUROC ≥ 0,75 và bỏ ≥ 30 % box sai khi mất ≤ 1 vết. 0 USD (Qwen local) · < 1 giờ GPU. P3 nằm trong vòng Stage 1 (FID-009 lưu box xoá làm mẫu âm), P4 chờ số Kinectrics.

**D13 — chỉnh theo GPT vòng 3 (§2.6) + Andy:**
| # | Chỉnh | Nguồn |
|---|---|---|
| D13.a | **Thứ tự 5 tầng** (GPT): (1) tìm vùng + **lọc vùng cáp** → (2) **bộ xác minh nhị phân** (defect / not_defect / uncertain) + mẫu âm khó → (3) phân loại crop 7 lớp → (4) **hiệu chỉnh tin cậy + từ chối theo lớp** → (5) **cuối cùng** mới đánh giá kết hợp (toàn chuỗi). Đo riêng từng tầng được chạy song song (EXP-029 phân loại trên box gold · EXP-032 lọc + xác minh); **chỉ phần kết hợp** chờ tầng trước | G3 153–158 · Cl |
| D13.b | **EXP-032 bước 1 = audit toàn bộ box sai của U2 trên pilot** (nguyên nhân: ảnh sạch · thừa trên vết · nền · ngoài cáp · bóng / phản xạ · kết cấu sợi · đường tối mảnh · lệch hình) → bảng nguyên nhân; **ngưỡng mục tiêu đặt SAU audit**, khoá trước khi chấm (bỏ các ngưỡng đặt sẵn ở D13 kế hoạch đề xuất) | G3 119, 159 |
| D13.c | Tập âm **có kiểm soát** theo 6 nhóm (kết cấu sợi · phản xạ / bóng · bẩn giống deposit · khe sợi bình thường · đường tối mảnh · mép cáp / nền), **mỗi nhóm có mẫu dương đối chứng**; **không** lấy vùng AI không báo làm âm | G3 63–76 |
| D13.d | **`not_defect_candidate` của bộ xác minh là kết quả lọc AI — không phải nhãn âm**; chỉ box **người xoá / đánh not_defect** mới thành mẫu âm (FID-009 lưu lý do xoá) | G3 46, 84 |
| D13.e | Báo **3 loại precision**: `box_precision` · `class_precision` (trên box đúng vùng) · `end_to_end_precision`; thêm **false acceptance rate** (bộ xác minh) · **chi phí API / ảnh** → FID-000 v0.7 | G3 99–113 |
| D13.f | **IoMin:** lưới pilot thử 0,3 / **0,4** / 0,5 — **Andy: "nếu lên được IoMin 0,4 cũng ổn"** (chọn trên pilot, không trên gold) | A · C3 |
| D13.g | **Mask sau khi duyệt box** (GPT): SAM 3 chỉ chạy cho box người đã giữ — phương án mặc định Stage 1 đề xuất; lưu đồ James đặt SAM 3 trước người duyệt → đổi thứ tự cần Andy chốt | G3 55, 146–148 |
| D13.h | Batch đánh giá cuối lấy từ **lượt quay chưa dùng** (pilot / E3 chưa có) → nghiêng phương án **B** của gold đợt 2 (`_09` / `_14`) | G3 126 |
| D13.i | Trả lời câu hỏi GPT (đề xuất Claude, Andy chốt): lỗi chính hiện đo được là **A (box sai)** — P 0,237 là số bỏ lớp; **B (sai lớp) chưa đo** → ưu tiên **giảm box sai trước** | G3 160–182 · Cl |

### Không nhận (chi tiết §5)
chỉnh top K / cổng ảnh trên gold (C Q2a) · "chọn điểm làm việc trên pilot làm số gold lạc quan" (C Q7) · định nghĩa crushed / long scratch do GPT diễn giải vào taxonomy (G 129–130) · baseline người chọn lại lớp bằng chính Andy (G 84).

**Andy trả lời:** "duyệt D1–D13" hoặc ghi số mục sửa / bỏ (vd "D8.5 làm luôn"). Sau khi duyệt, Claude ghi **cùng lượt**: QĐ (D1, D2, D3, D5, D9, D12) · CA (D4) · cập nhật bộ FINAL (ALN-RPT-012 · CONS-040 · lưu đồ · bảng kết quả) + CLAUDE.md + kế hoạch + pipeline · README EXP-027 v1.2 · EXP-029 v0.3 · EXP-030 v0.2 · FID ALN-133 DRAFT · sổ cái.

## 1. Nguồn tư vấn
| Nguồn | Tệp nguyên văn (byte, sha256) | Trả lời cho câu hỏi nào | Ngày |
|---|---|---|---|
| Copilot | [ALN-CONS-043/copilot_20261104.md](ALN-CONS-043/copilot_20261104.md) (6.077 B, `4bafdae3…`) — chép từ `Andy_Note/COPILOT.md` | Q0–Q7 | 2026-11-04 |
| GPT vòng 3 | [ALN-CONS-043/gpt_20261104_precision.md](ALN-CONS-043/gpt_20261104_precision.md) (10.530 B, `bb7a710d…`) | tăng precision | 2026-11-04 |
| Copilot vòng 3 | [ALN-CONS-043/copilot_20261104_precision.md](ALN-CONS-043/copilot_20261104_precision.md) (4.027 B, `2b1641b3…`) | tăng precision | 2026-11-04 |
| Copilot vòng 2 | [ALN-CONS-043/copilot_20261104_gan_lop.md](ALN-CONS-043/copilot_20261104_gan_lop.md) (3.357 B, `8ce4668e…`) | gán class | 2026-11-04 |
| GPT vòng 2 | [ALN-CONS-043/gpt_20261104_gan_lop.md](ALN-CONS-043/gpt_20261104_gan_lop.md) (5.415 B, `b5138327…`) | kỹ thuật gán class | 2026-11-04 |
| GPT | [ALN-CONS-043/gpt_20261104.md](ALN-CONS-043/gpt_20261104.md) (24.403 B, `574b42cd…`) — chép từ `Andy_Note/GPT.md`; GPT ghi có đọc kèm tệp đính (audit.md, CONS-028 …) | Q0–Q7 + cổng Stage 0 → 1 | 2026-11-04 |

## 2. Phân tích từng báo cáo
### 2.1 Copilot
**Kết luận điều hành (nguyên ý):** **A có điều kiện** — chạy ngay EXP-029, EXP-030, ALN-133 nhưng **chưa tuyên bố Stage 0 thắng hoàn toàn** tới khi có phép đo vận hành (thao tác / giờ sửa). "Đã chứng minh tìm được vết; chưa chứng minh người sửa nhanh hơn."

| Câu | Copilot nói | Claude kiểm (V0 = đối chiếu tệp kết quả) | Nhận? |
|---|---|---|---|
| Q1 | YES → gọi **"Operational YES"**, không "Production Ready"; báo cáo ghi rõ không chứng minh giảm giờ / chưa đủ triển khai | khớp EXP-027 §5 | **NHẬN** |
| Q2a | top 10 → **top 5–7**, đo lại | **đã thử trên pilot** (`runs/ALN-EXP-027/diem_lam_viec.json`): cổng 0,3 · top 10 R tâm 0,746 / P 0,248 → top 5 R tâm **0,539** / P 0,368. Đo lại trên gold = chỉnh trên tập chấm | **SỬA**: không đo trên gold; top 7 thêm vào lưới pilot nếu cần |
| Q2b | cổng ảnh RF-DETR chặn box GPT trên ảnh sạch | **đã thử = U5 (EXP-024, QĐ 111)** → đánh đổi (mất ~1 vết); gold E3-16: GPT 5 box sai, RF-DETR 0 | **NHẬN làm phương án so** (U2 vs U5) ở đo vận hành |
| Q2c | đưa **FP / ảnh** vào tiêu chí | hợp lý | **NHẬN** cho cổng sau |
| Q3 | giữ M1 · DINOv2-kNN · RF 4 lớp · RF Hydro 7; **bỏ Grounding DINO**; không gộp crushed / long scratch, hiện **"cảnh báo lớp cha"** | nhầm nhỏ: 0,579 là M1 **Hydro** (LineVue 54 %) | **NHẬN** |
| Q4 | thêm **box + điểm dương** vs box, 20–30 ca; Đ / S / H đủ để quyết giao mask, không đủ làm benchmark | chưa từng thử box + điểm | **NHẬN** (điểm đặt dọc trục `obb`) |
| Q5 | Kinectrics đo giờ; AutoLine giao: `working_time` · **nguồn mỗi box** · thao tác keep / delete / add / edit / change class · mã ảnh / video | khớp ALN-133 | **NHẬN** |
| Q6 | ALN-133 → 029 → 030 → gold 2 → tô nền | lý do đúng; 029 / 030 rẻ và quyết ALN-133 đẩy gì | **SỬA**: FID ALN-133 song song 029 / 030 |
| Q0 | A có điều kiện; gợi ý lớp **tuỳ chọn** | — | **NHẬN** |
| Q7-2 | "chọn điểm làm việc trên pilot = cờ đỏ lớn nhất → kết quả Stage 0 lạc quan" | **đọc ngược** — chọn trên pilot, chấm trên gold khác cụm là đúng quy tắc; cấu hình chọn = mặc định | **KHÔNG NHẬN** |
| Q7 khác | gold đọc 2 lần không nghiêm trọng · người vẽ = người duyệt ghi rõ · đồng ý cụm khung · đồng ý checkpoint cuối | — | ghi nhận |
| Kết | **"U2 thắng recall ≠ U2 là nguồn nháp tốt nhất"**; giữ cuộc đua Hydro 1 · Hydro 7 · U2 tới khi có dữ liệu vận hành | ý giá trị nhất của Copilot | **NHẬN** — ALN-133 ghi nguồn từng box |

### 2.2 GPT (đánh giá từng dòng — Andy: "đánh giá chi tiết từng dòng gpt báo cáo đúng sai")
**Kết luận điều hành (nguyên ý):** **C có bổ sung** — Stage 1 = *supervised annotation-assistance pilot*: box nháp GPT + RF-DETR Hydro 1 có giám sát · **lớp do người chọn** (AI gợi ý "unverified", không chọn sẵn) · mask chỉ bật khi EXP-030 đạt · không auto-accept · chỉ nhãn người duyệt vào train. Nguyên tắc (dòng 264): **"AutoLine được phép đề xuất vùng trước khi đủ năng lực gọi tên lớp; nhưng không được biến một đề xuất lớp chưa được kiểm chứng thành nhãn khách hàng."** — Andy: "rất chuẩn".

| Dòng | GPT nói | Đúng / sai (Claude kiểm) | Nhận? |
|---|---|---|---|
| 2–4 | tách tìm vùng khỏi gọi tên; không gộp vào một "Good enough?" | **ĐÚNG** — EXP-027 chỉ chấm khâu A (bỏ lớp) | NHẬN |
| 12–16 | U2: R tâm 0,722 · KTC dưới 0,615 · R @ 0,3 0,517 · R @ 0,5 0,378 · P 0,237 · 7,1 box / ảnh | **ĐÚNG** (khớp `ket_qua.json`) | — |
| 17 | "29,7 box **trên mỗi ảnh** trong nhóm 4 ảnh không có vết lớp" | **SAI** — 29,7 là **tổng** trên 4 ảnh (~7,4 / ảnh). Do phiếu CONS-043 viết mập mờ | sửa câu chữ ở các báo cáo sau |
| 18 | R tâm cao không bù được P thấp nếu người phải xoá / sửa nhiều | **ĐÚNG** | NHẬN |
| 20 | E3 cùng 14 lượt quay với pilot (cả 14 có ảnh pilot), khác cụm khung, Andy vẽ cả hai → giá trị nội bộ | **ĐÚNG** (DATASET_TABLE: 14 / 14 lượt có pilot) | NHẬN |
| 24–32 | vùng YES có giới hạn · box có giám sát · mask chỉ khi EXP-030 đạt · lớp tự động chưa đạt · không auto-accept · giờ đo tại Kinectrics | **ĐÚNG**, khớp ý Andy | NHẬN |
| 35–38 | 3 chức năng localization / classification / geometry, không suy chéo | **ĐÚNG** | NHẬN |
| 41–45 | M1 Hydro 0,579 · M2 0,252 · M1 LineVue 44 / 82 · crushed 0 / 33 (25 → long scratch) · Hydro 7 dùng thẳng P 0,05 R 0,01 | **ĐÚNG** | — |
| 46 | "RF-DETR học pilot, **đầu 4 lớp**, R @ 0,3 0,33–0,56" | **GẦN ĐÚNG** — số pilot đúng; EXP-022 / 026 Hydro 7 **giữ đầu 7 lớp**, chỉ EXP-027 đầu 4 lớp; trên gold 0,26–0,42 | ghi chú |
| 48 | crushed 0 / 33 đủ để không cho GPT tự điền crushed; không gộp lớp | **ĐÚNG** | NHẬN |
| 51–70 | box có nguồn + version → model trả `suggested_class` · `alternative_classes` · `uncertain` · `evidence_attributes` · `model_version` → người giữ / đổi / uncertain → lưu **riêng** lớp đề xuất và lớp cuối; chỉ nhãn duyệt vào train | **ĐÚNG**, khớp SRS-S1-005 + thiết kế CONS-026 / FID-014 | NHẬN → FID ALN-133 |
| 75 | không duyệt nguyên EXP-029; macro đẹp có thể che crushed | **ĐÚNG** | NHẬN |
| 78 | G (M1 trên crop box gold): giữ | **ĐÚNG** | NHẬN |
| 79 | G2 (tên tự do → từ điển 80 vết pilot): bỏ khỏi vòng quyết định | **ĐÚNG** — dự án trước: tên tự do trôi, "gouge" trỏ 2 lớp | NHẬN |
| 80 | R chấm lớp trên box máy tìm → **selection bias**; tách bài đo | **ĐÚNG** — vết bị bỏ sót không được chấm lớp | NHẬN: thêm R chấm lớp **trên crop box gold** |
| 81 | R7k: kiểm mapping 7 lớp / đầu / dữ liệu | **ĐÚNG** | NHẬN |
| 82 | K (DINOv2-kNN): baseline phụ; 80 vết ít; chống trùng cụm; exemplar chỉ từ train | **ĐÚNG** — đã loại P17 / P19 | NHẬN |
| 84 | thêm baseline **người chọn lớp không thấy gợi ý** | **MỘT PHẦN** — lớp gold E3 **chính là** Andy chọn mù; làm lại bằng cùng người chỉ đo độ nhất quán (có trí nhớ). Giá trị thật cần **người thứ hai** | để sau (Kinectrics / người thứ hai) |
| 86–101 | chỉ số: macro-F1, balanced accuracy, P / R theo lớp, ma trận nhầm, **coverage, selective accuracy, uncertain rate**, nhất quán 3 lượt, tỉ lệ người đổi lớp | **ĐÚNG**, chặt hơn EXP-029 v0.2; "tỉ lệ người đổi lớp" chỉ đo ở vận hành | NHẬN (dòng cuối → ALN-133) |
| 104–110 | macro ≥ 0,60 / crushed ≥ 0,50 chưa đủ; 3 mức **Research signal · Human-assist candidate · Auto-accept (chưa mở)**; không để macro bù lớp trọng yếu; khoá crushed | **ĐÚNG** | NHẬN — thay luật EXP-029 |
| 112–120 | chấm 60 vết một lượt; không dựng từ điển / chọn k / ngưỡng trên E3; trí nhớ người không chặn được bằng code | **ĐÚNG**, đã là cách làm | ghi nhận |
| 126–133 | không gộp crushed / long scratch; lớp cha chỉ cho giao diện; cho 2 ứng viên hoặc uncertain | **ĐÚNG** (trùng Copilot) | NHẬN |
| 129–130 | định nghĩa crushed = biến dạng hình học; long scratch = hư bề mặt dạng xước dài | **CHƯA KIỂM** — Hydro không công bố định nghĩa lớp (FID-007); là diễn giải của GPT | không đưa vào taxonomy |
| 135 | không dùng Đ / S / H một người chấm làm tiêu chí duy nhất | **ĐÚNG về nguyên tắc** | NHẬN — Đ / S / H + số đo máy |
| 137 | 32 % box gold xoay → hộp thẳng có thể ôm sợi bên cạnh / nền | **ĐÚNG** | NHẬN |
| 139–143 | 3 kiểu prompt: hộp thẳng · theo OBB (điểm dương / box nhỏ dọc trục) · OBB + điểm ± theo quy tắc cố định; không mặc định kiểu 3 tốt hơn | **ĐÚNG**, chi tiết hơn Copilot; SAM 3 tracker nhận box + điểm | NHẬN — EXP-030 v0.2 |
| 145, 151 | mask IoU với **mask chuẩn người tạo**; không chấm SAM 3 bằng mask SAM 3 | **ĐÚNG về nguyên tắc**; LineVue **chưa có mask chuẩn** (Andy phải vẽ, tốn công) | tuỳ chọn: Andy vẽ mask ~20 vết |
| 149 | thời gian sửa mask vs chỉ sửa box | **ĐÚNG**, đo ở vận hành | → ALN-133 |
| 153 | 60 vết đủ sàng lọc prompt, chưa đủ tuyên bố chất lượng; mask hỏng thì vẫn giao box | **ĐÚNG** | NHẬN |
| 155 | không đặt cổng "−20 % giờ" trên 10 ảnh Andy | **ĐÚNG** | NHẬN |
| 157–164 | log tối thiểu: image / video / batch id · nguồn + version mỗi box · thời điểm mở / chuyển ảnh · thêm / xoá / sửa / đổi lớp / uncertain · box gốc + box cuối · trạng thái box / mask riêng · người + phiên | **ĐÚNG**, đủ hơn Copilot | NHẬN → FID ALN-133 |
| 166–178 | thiết kế tại khách: nhóm A vẽ tay / B sửa nháp tương đương, ngẫu nhiên + đảo thứ tự, không cùng người cùng ảnh; báo phút / ảnh, phút / vết, thao tác, % giữ, % người thêm, giờ mask, theo lớp | **ĐÚNG** | NHẬN → tài liệu giao Kinectrics |
| 179 | không coi `working_time` CVAT là giờ lao động; tách active / idle / chờ API / ngoài CVAT | **ĐÚNG — có bằng chứng:** E3 đồng hồ 117 phút vs `working_time` 41 phút (`runs/ALN-135/gio_tu_nhat_ky_cvat.json`) | NHẬN |
| 183 | P0 khoá kết quả EXP-019–027 + provenance | **ĐÚNG** — có RUN_INFO / sha; còn **commit** thay đổi phiên 19 | việc Andy (commit) |
| 186 | P0 kiểm **round-trip CVAT** (toạ độ, OBB, mask, class ID, nguồn) | **ĐÚNG — có tiền lệ CA-024** (xuất CVAT mất góc xoay, 24 / 90 box) | NHẬN → tiêu chí FID ALN-133 |
| 191 | P2 DINOv2-kNN / open-vocab / tô nền | **MÂU THUẪN NHẸ** với dòng 82 (giữ K) | giữ K trong EXP-029 (0 USD) |
| 194–200 | Stage 1: box có giám sát hiện nguồn · lớp người chọn, gợi ý "AI suggestion – unverified" · mask tắt mặc định · train chỉ nhãn duyệt · E3 khoá · gọi *supervised annotation-assistance pilot*; Stage 1 không chờ gọi tên đạt | **ĐÚNG**, trùng nguyên tắc Andy | NHẬN |
| 204–207 | cờ: U2 YES sát ngưỡng P thấp · gold 20 ảnh cùng 14 video · P 0,237 · crushed 0 / 33 | **ĐÚNG** | NHẬN |
| 208 | **R @ 0,5 thấp hơn R tâm nhiều — "không dùng center-hit thay IoU"** | **ĐÚNG — và là lỗi của Claude:** QĐ 94 / CONS-040 X2 (bộ FINAL) chốt **ghép tâm chỉ chẩn đoán, số chính IoU 0,5**; README EXP-027 (Claude soạn, Andy duyệt QĐ 118) lại đặt **R tâm làm số cổng chính**. Theo IoU 0,5: U2 = **0,378** (3 seed 0,367–0,383) | NHẬN — đề xuất **CA**; báo cáo kèm số IoU 0,5; không sửa số đã chạy |
| 209 | chỉ 4 ảnh không vết — chưa ước được báo nhầm ảnh sạch | **ĐÚNG** → ALN-161 | NHẬN |
| 210 | điểm làm việc chọn trên pilot đã train → pilot không phải bằng chứng; kiểm batch mới | **ĐÚNG** (đặt đúng hơn Copilot) | NHẬN |
| 211 | Stage 2: split theo nhóm / video + validation rõ, checkpoint không nhìn gold | **ĐÚNG** (cho Stage 2) | NHẬN khi tới Stage 2 |
| 212 | Andy vẽ = duyệt → báo nhất quán, review thứ hai lớp khó | **ĐÚNG** | NHẬN (→ Kinectrics) |
| 213 | bootstrap 14 lượt quay phụ thuộc → kiểm **leave-one-video-out** | **ĐÚNG**, rẻ (tính từ dự đoán đã lưu) | NHẬN — phân tích bổ sung EXP-027 |
| 215 | "phù hợp audit.md: chưa đo đúng VLM tìm vùng LineVue, dùng kết quả ngoài lưu đồ đổi kiến trúc, thiếu bằng chứng độc lập chuyển giai đoạn" | **CHƯA KIỂM** — trích tệp audit Andy đính kèm, không có trong phiếu | Claude đọc `Andy_Note/audit*.md` ở bản sau |
| 220–247 | bảng QĐ Q0–Q7 + cổng Stage 0 YES có giới hạn / Stage 1 supervised assistance / Stage 2 chưa mở | **ĐÚNG** | NHẬN |
| 258–263 | thứ tự: khoá báo cáo → ALN-133 box-only + log → EXP-029 → EXP-030 → batch Stage 1 + benchmark Kinectrics → nhãn duyệt → Stage 2 | **ĐÚNG** | NHẬN |
| 264 | nguyên tắc vùng được / lớp chưa kiểm chứng không thành nhãn khách | **ĐÚNG** — Andy "rất chuẩn" | đề xuất **QĐ** |
**Tóm tắt GPT (41 ý kiểm):** 35 đúng / nhận · 3 một phần / chưa kiểm (dòng 84, 129–130, 215) · 2 sai / mâu thuẫn nhỏ (dòng 17 đọc sai số do phiếu mập mờ · dòng 191 mâu thuẫn dòng 82) · 1 gần đúng (dòng 46).

### 2.3 GPT vòng 2 — "kỹ thuật gán class" (Andy hỏi lại sau D12)
Nguyên văn: [ALN-CONS-043/gpt_20261104_gan_lop.md](ALN-CONS-043/gpt_20261104_gan_lop.md) (5.415 B, `b5138327…`, chép từ `Andy_Note/GPT.md` ngày 04/11).
**Kết luận GPT (nguyên ý):** *crop-based classification + hierarchical classification + human-in-the-loop + abstention*; 4 tầng: (1) tìm vùng → (2) phân loại crop bằng nhiều phương pháp độc lập → (3) tầng quyết định (kết hợp, kiểm taxonomy, `uncertain`) → (4) người duyệt, lưu riêng AI / lớp cuối. Không auto-accept kể cả khi confidence cao.

| Dòng | GPT nói | Đúng / sai (Claude kiểm) | Nhận? |
|---|---|---|---|
| 1 | không để VLM nhìn toàn ảnh rồi tự quyết lớp; crushed / long scratch / spaced dễ nhầm | **ĐÚNG** (crushed 0 / 33); spaced: LineVue chưa có vết nào (pilot / gold 0) — nhầm spaced là bằng chứng Hydro | NHẬN |
| 3–22 | 4 tầng: tìm vùng · phân loại crop (GPT M1 · supervised RF-DETR / classifier riêng · DINOv2-kNN) · tầng quyết định · người duyệt | **ĐÚNG** và **trùng D12** (K1 / K3 / K2 + luật hiển thị + người); trùng **CONS-040 X10** (kiến trúc 4 tầng đã có trong bộ FINAL: định vị · phân loại theo hồ sơ · hình học · kiểm soát) | NHẬN (đã có) |
| 13 | "classifier riêng" train trên crop đã duyệt (ngoài RF-DETR) | **HỢP LÝ, MỚI** — một classifier ảnh nhỏ trên crop (vd đầu tuyến tính trên DINOv2) là bước giữa kNN và detector; chưa thử | NHẬN làm **K2b** (khi ngân hàng mẫu đủ, Stage 1) |
| 30 | **CLIP / image-text** so crop với mô tả lớp — "đáng thử" | **CHƯA CÓ BẰNG CHỨNG** cho gọi lớp (dự án trước chỉ dùng CLIP cho bất thường: WinCLIP / AnomalyCLIP); checkpoint `ViT-L-14-336px` có ở dự án trước (~0,9 GB, chỉ đọc) | NHẬN làm **K4 tuỳ chọn** trong EXP-029 (0 USD, cần Andy duyệt chép model) |
| 31, 35–54 | **phân loại theo nhóm**: A cấu trúc sợi (broken · welded · bent · spaced) · B hư bề mặt (long scratch · crushed) · C bám (deposit); vẫn giữ crushed / long scratch riêng, không đủ thì `uncertain` | **MỘT PHẦN** — nhóm B khớp CIGRE (nick / scratch / dent / smashed cùng nhóm "hư bề mặt", CONS-033); nhưng **mâu thuẫn chính GPT vòng 1** (dòng 129: "crushed là biến dạng hình học của sợi"). GPT tự ghi "cần xác nhận bằng taxonomy" | NHẬN **có điều kiện**: chỉ thêm tầng nhóm khi ma trận nhầm EXP-029 cho thấy nhóm tách được (GPT dòng 60); nhóm = để hiển thị / cảnh báo lớp cha, **không** đổi taxonomy |
| 34 | chưa có bằng chứng CLIP / hierarchical tốt hơn — chỉ là đề xuất thử | **ĐÚNG** (tự nhận giới hạn) | ghi nhận |
| 57 | chuẩn hoá taxonomy: mỗi lớp có định nghĩa · dấu hiệu nhận biết · dấu hiệu loại trừ · ví dụ dương · ví dụ dễ nhầm | **ĐÚNG, phần đã có:** FID-007 (7 lớp + mức + luật vẽ) · FID-014 thẻ lớp (`configs/class_cards/hydro7_tu_dien.yaml`) · bảng 51 ảnh mẫu Hydro (REF-011, chỉ cho người) — **chưa có:** ví dụ **LineVue** + bảng cặp dễ nhầm | NHẬN → **D12.6** |
| 58 | crop dataset từ box đã duyệt, lưu ảnh gốc + crop | **ĐÚNG**, rẻ | NHẬN (ngân hàng mẫu K2) |
| 59–61 | EXP-029 so GPT M1 · RF-DETR · RF-DETR 7 lớp · DINOv2-kNN; thêm tầng quyết định (lớp chính · lớp thay thế · uncertain) | **ĐÚNG**, khớp D7 / D12 | — |
| 62 | đánh giá trên **batch mới**, người gán **độc lập trước khi xem AI** | **ĐÚNG** (khớp GPT vòng 1 dòng 84 / 210) | NHẬN — Stage 1 / Kinectrics |
| 63 | "U2 R tâm 0,722 nhưng P 0,237 → box đúng khu vực không đồng nghĩa đúng lớp" | **KẾT LUẬN ĐÚNG, LẬP LUẬN LẪN** — P 0,237 là số **tìm vùng** (box thừa), không phải số gọi lớp; câu đúng: EXP-027 chưa đo lớp | ghi chú |
| 65–80 | mẫu JSON: `bbox` · `ai_class` · `ai_alternative_classes` · `ai_confidence` · `ai_evidence` · `final_class` · `review_status` · `class_approved` | **ĐÚNG**, khớp D6.2 / D6.3; lưu ý **GPT không trả điểm tin cậy** → `ai_confidence` của K1 = tỉ lệ phiếu 3 lượt, K2 = khoảng cách kNN, K3 = điểm detector (thang khác nhau — không so thẳng) | NHẬN → schema FID ALN-133 |
| 83 | không dùng một ngưỡng confidence chung để auto-accept; **hiệu chỉnh ngưỡng theo lớp** + theo dõi tỉ lệ người sửa | **ĐÚNG** | NHẬN (D12.3) |
| 85–87 | Stage 1 AI đề xuất lớp, người xác nhận; chưa auto-accept; chỉ nhãn duyệt vào train | **ĐÚNG** (= D1) | — |
| 89 | việc kế: **bảng định nghĩa lớp + cặp dễ nhầm**, nhất là crushed ↔ long scratch, bent ↔ spaced | **ĐÚNG**; trùng một phần **ALN-129** (bài kiểm mù crushed ↔ broken, Waiting Andy) | NHẬN → **D12.6**, gộp ALN-129 |
**Tóm tắt GPT vòng 2 (14 ý):** 10 đúng / nhận · 2 một phần / có điều kiện (nhóm phân cấp mâu thuẫn GPT vòng 1; CLIP chưa có bằng chứng) · 1 lập luận lẫn (dòng 63) · 1 tự nhận giới hạn. **Không có ý nào trái D12** — GPT vòng 2 xác nhận D12 và thêm: K2b classifier trên crop · K4 CLIP (tuỳ chọn) · tầng nhóm có điều kiện · bảng định nghĩa + cặp dễ nhầm.

### 2.4 Copilot vòng 2 — "gán class bằng gì"
Nguyên văn: [ALN-CONS-043/copilot_20261104_gan_lop.md](ALN-CONS-043/copilot_20261104_gan_lop.md) (3.357 B, `8ce4668e…`, chép từ `Andy_Note/COPILOT.md` ngày 04/11). Copilot viết như thể báo cáo **chưa có** phần gán lớp — có thể đọc bản trước D12.
**Kết luận Copilot (nguyên ý):** đã rõ nguồn **tìm vùng**, chưa chốt nguồn **gán lớp**; roadmap: Stage 0 Detect = GPT, Class = người · Stage 1 Detect = Hydro 1 / Hydro 7, Class = người · Stage 2 so GPT M1 · RF Hydro 7 đầu lớp · DINOv2-kNN để chọn "engine gọi tên chính thức".

| Dòng | Copilot nói | Đúng / sai (Claude kiểm) | Nhận? |
|---|---|---|---|
| 1–25 | lỗ hổng lớn nhất: chưa chốt "có box rồi gán lớp bằng gì" | **ĐÚNG với bản trước v0.4**; nay đã có **D12** | đã xử lý (D12) |
| 28–58 | GPT M1: Hydro macro ≈ 0,579 · crushed 10 / 29 · bent 2 / 15 · LineVue crushed 0 / 33 | **ĐÚNG** (bảng kết quả N8 / H16: crushed 10 / 29 · bent 2 / 15) | — |
| 59–76 | M2 thuộc tính → luật 0,252 FAIL, hướng đóng | **ĐÚNG** | — (D12.4) |
| 78–89 | RF-DETR nhiều lớp = hướng detector chuẩn; **chưa** thử gọi tên trên gold E3 | **ĐÚNG** | — (D7, K3) |
| 91–105 | DINOv2-kNN Hydro ~0,70 "không được đưa vào roadmap gần đây" | **SAI một phần** — đã ở EXP-029 nhánh K từ v0.1 và D12 K2; số 0,70 là dự án trước trên **tập khác** (không so thẳng 0,579) | — |
| 126–168 | roadmap: **Stage 0 Detect = GPT** · Stage 1 Detect = Hydro 1 / 7 · Class = người ở Stage 0 / 1 | **Class = người: ĐÚNG** (= D1). **Detect Stage 0 = GPT riêng: TRÁI số đo** — EXP-027: GPT riêng 0,550 không đạt; chỉ gộp U2 đạt; và trái chính Copilot vòng 1 (giữ U2) | nhận "Class = người"; **không** nhận "Detect = GPT riêng" |
| 151–168 | Stage 2: RF-DETR box + (đầu lớp RF-DETR **hoặc** GPT M1) gợi ý → người chốt | **ĐÚNG**, khớp D12.3 | — |
| 169–181 | thêm bảng chọn **"engine gọi tên chính thức"**: GPT M1 · RF Hydro 7 · DINOv2-kNN × cột **Hydro** và **Gold E3** | **HỢP LÝ, có ý mới:** cột **Hydro** (nhãn chuyên gia) là thước mạnh hơn gold E3 cho gọi tên — dùng **cùng 236 đơn vị vết của EXP-017** (M1 đã có 0,579; DINOv2 có embedding dự án trước — cần ánh xạ về đơn vị AutoLine). **Rủi ro rò:** checkpoint Hydro 7 (LVL-EXP-010) đã train trên Hydro theo phép chia dự án trước → có thể đã thấy 236 đơn vị đó → cột Hydro của RF Hydro 7 **không** chấm được nếu chưa kiểm giao nhau | NHẬN → **D12.7a** (cột Hydro cho M1 + kNN; RF Hydro 7 chỉ khi kiểm 0 giao nhau) |
| 196–223 | **nghi ngờ lớn nhất:** "Hydro 1 = 1 lớp nên không giúp gọi tên; nếu dùng Hydro 1 detect + GPT M1 class thì phải **đo lại toàn chuỗi**" | **Tiền đề sai một phần:** "Hydro 1" ở EXP-027 chỉ là **khởi tạo** 1 lớp; sau khi train trên pilot model có **đầu 4 lớp** (config: mọi nhánh đầu phân lớp mới). **Kết luận đúng và quan trọng:** phải đo **toàn chuỗi** (tìm vùng nguồn X + gọi lớp nguồn Y) — "% vết tìm được **và** gọi đúng lớp" trên gold | NHẬN → **D12.7b** |
| 229–256 | roadmap cần ghi rõ theo giai đoạn: Detect / Class | **ĐÚNG** — D12.3 có cột "ai gán lớp" nhưng chưa có cột **tìm vùng** | NHẬN → **D12.7c** |
**Tóm tắt Copilot vòng 2 (10 ý):** 6 đúng · 2 đúng một phần (DINOv2 "không có trong roadmap"; tiền đề "Hydro 1 = 1 lớp") · 1 trái số đo ("Stage 0 Detect = GPT riêng") · 1 đã xử lý bởi D12. Ý mới đáng giá: **cột Hydro (nhãn chuyên gia) cho bảng chọn engine** · **đo toàn chuỗi detect + class**.

### 2.5 Copilot vòng 3 — "tăng precision"
Nguyên văn: [ALN-CONS-043/copilot_20261104_precision.md](ALN-CONS-043/copilot_20261104_precision.md) (4.027 B, `2b1641b3…`, chép từ `Andy_Note/COPILOT.md` ngày 04/11).
**Kết luận Copilot (nguyên ý):** nút thắt là P (0,23–0,28), không phải R; **đo KEEP / DELETE / ADD / EDIT trước**, chưa tối ưu detector lớn; chỉ chạy thử nhỏ top 5 / 7 / 10; P thấp chưa chắc làm tăng giờ người.

| Dòng | Copilot nói | Đúng / sai (Claude kiểm) | Nhận? |
|---|---|---|---|
| 1–22 | R đã lên 0,56 (Hydro 1) / 0,72 (U2), P chỉ 0,23–0,28 → 100 box có 72–78 box sai, người xoá nhiều | **ĐÚNG hướng, số trộn:** 0,56 là R @ 0,3 **pilot**, 0,72 là R **tâm gold** (khác thước, khác tập). "Box sai" ở IoU 0,3 gồm cả box **trên vết nhưng lệch hình** (chỉ cần kéo sửa, không xoá) → "72–78 box phải xoá" là ước **cao** | ghi chú (D13: tách xoá / kéo sửa) |
| 28–36 | nguồn FP số 1: GPT báo rộng, nhất là ảnh sạch | **ĐÚNG** (gold E3-16: GPT 5 box sai) | — |
| 38–55 | RF-DETR 3–5 box nhỏ quanh một lỗi | **ĐÚNG** (RPT-015: 34 + 4 box thừa trên vết) | — |
| 56–77 | U2 là hợp (union) → TP cộng chậm, FP cộng nhanh | **ĐÚNG** | — |
| (thiếu) | — | **Bỏ sót nguồn FP lớn nhất của RF-DETR:** **box trên nền** 48 / 136 box sai (~35 %, "model chưa biết") — không sửa được bằng top K / NMS; cần bộ xác minh / mẫu âm (D13 P2–P3) | Claude bổ sung |
| 80–101 | P0: đo KEEP / DELETE / ADD / EDIT "trong E3" trước khi tối ưu; P 0,25 mà DELETE 10 % vẫn dùng được | **ĐÚNG về nội dung, sai tên:** "E3" theo kế hoạch cũ (E3 = sửa nháp); nay **E3 là gold** (Andy đã vẽ mù, đã nhớ vết → không dùng đo sửa nháp). Đo thao tác = **lô Stage 1 mới / EXP-031 tại Kinectrics** (Andy: giờ do Kinectrics đo) — cần ALN-133 trước | NHẬN (đổi tên: EXP-031) |
| 103–126 | P1: top 5 / 7 / 10 offline — "recall giảm rất ít, precision tăng nhiều", thử rẻ nhất | **MỘT PHẦN SAI:** top 5 **đã thử trên pilot**: R tâm **0,746 → 0,539** (giảm nhiều), P 0,248 → 0,368. **Top 7 chưa thử** → đáng thêm vào lưới pilot. Không thử trên gold | NHẬN top 7 trên pilot (EXP-032) |
| 128–145 | P2: IoMin "mạnh hơn" 0,6 / 0,7 để giảm 1 lỗi → nhiều box | **SAI HƯỚNG:** code giữ box khi IoMin **< ngưỡng** → nâng lên 0,6 / 0,7 là **lọc yếu đi** (giữ thêm box trùng). Muốn lọc mạnh phải **hạ** (0,3 / 0,4). Và box thừa dọc vết mảnh thường **không chồng nhau** (từng đoạn) → IoMin ít tác dụng; nối dọc sợi đã thử và **hỏng** | NHẬN có sửa: thử IoMin **0,3 / 0,4** trên lưới pilot |
| 146–166 | P3: cổng ảnh mềm — chặn ảnh khi **RF điểm thấp + GPT chỉ 1–2 box yếu**, không chặn cứng mọi box GPT | **HỢP LÝ**, gần D13 "đồng ý cục bộ"; lưu ý GPT **không có điểm tin cậy** → "box yếu" phải định nghĩa bằng **tỉ lệ đồng ý 3 lượt GPT** | NHẬN (gộp vào D13 P1 / EXP-032) |
| 168–200 | P4: **cascade** — RF phát hiện → GPT xác minh, hoặc ngược lại; chỉ giữ box hai nguồn đồng ý; P tăng mạnh, R giảm | **ĐÚNG về đánh đổi**, nhưng hai nguồn **bắt vết khác nhau** (EXP-023 / 027: gộp > từng nguồn) → giao chặt sẽ mất recall lớn. D13 làm **mềm hơn**: tầng "chắc" = phần giao (≈ cascade), tầng "nghi" = phần còn lại, **không xoá** | NHẬN dạng phân tầng (D13) |
| 202–230 | P5: Hydro 1 tìm vùng, Hydro 7 chỉ xếp hạng lớp, không tham gia tìm — "thường tốt cho P" | **Tiền đề sai** (lặp vòng 2): Hydro 1 sau train có đầu 4 lớp. Gold: Hydro 1 P 0,226 > Hydro 7 0,189 — khớp ý "Hydro 1 tìm vùng"; Hydro 7 xếp hạng lớp = nhánh R7k EXP-029. "Thường tốt cho P": **không có bằng chứng** | NHẬN phần trùng (đã có) |
| 232–246 | ưu tiên đo thao tác + top K + IoMin trước L-d, H-b, thử nghiệm lớn | **ĐÚNG** (L-d / H-b đã xếp cuối kế hoạch) | NHẬN |
| 247–272 | **bỏ sót: P thấp có thật làm tăng giờ người không** — P 0,20 vẫn có ích nếu R đủ cao và DELETE nhanh | **ĐÚNG — ý giá trị nhất vòng này**; khớp QĐ 107 + D13 (tách xoá / kéo sửa) + đo tại Kinectrics | NHẬN |
| 273–297 | chấp nhận YES · đi đo thao tác ngay · chưa tối ưu detector lớn · chỉ thử top K | **ĐÚNG** phần lớn; nhưng "đi ngay" cần **ALN-133** (công cụ đẩy nháp + log) trước; EXP-032 (0 USD) chạy song song không làm chậm | NHẬN có sửa |
**Tóm tắt Copilot vòng 3 (14 ý):** 8 đúng · 3 đúng có sửa (đổi tên E3 → EXP-031; top K chỉ top 7 mới; "đi ngay" cần ALN-133) · 1 sai hướng (IoMin 0,6 / 0,7) · 1 một phần sai (top 5 "recall giảm rất ít" — đã đo giảm 0,21) · 1 tiền đề sai lặp lại (Hydro 1 = 1 lớp) · bỏ sót nguồn FP lớn nhất (box trên nền). **Ý mới nhận:** top 7 · IoMin 0,3 / 0,4 · cổng ảnh mềm theo đồng ý 3 lượt GPT.

### 2.6 GPT vòng 3 — "tăng precision" (Andy: "đáng phân tích giải pháp này của gpt, phân tích từng dòng")
Nguyên văn: [ALN-CONS-043/gpt_20261104_precision.md](ALN-CONS-043/gpt_20261104_precision.md) (10.530 B, `bb7a710d…`, chép từ `Andy_Note/GPT.md` ngày 04/11).
**Kết luận GPT (nguyên ý):** không sửa prompt tiếp; đổi kiến trúc: **giảm FP ở tầng tạo vùng → xác minh "có phải vết không" → mới phân loại lớp**. Thứ tự: (1) tối ưu detector + **lọc vùng cáp** → (2) **bộ xác minh nhị phân** với mẫu âm khó → (3) tối ưu bộ phân loại 7 lớp trên crop → (4) **hiệu chỉnh độ tin cậy + từ chối theo từng lớp** → (5) **sau đó** mới đánh giá kết hợp (ensemble).

| Dòng | GPT nói | Đúng / sai (Claude kiểm) | Nhận? |
|---|---|---|---|
| 1 | không sửa prompt tiếp; đổi kiến trúc | **ĐÚNG** — E1: 3 prompt = 3 điểm trên một đường đánh đổi P ↔ R (QĐ 99 dừng sửa prompt) | — |
| 3–6 | P thấp có 2 nguồn: **định vị** (box thừa / ngoài cáp / lệch) và **phân lớp** (đúng vùng sai lớp); xử lý riêng | **ĐÚNG** — và **P 0,237 hiện tại 100 % là định vị** (EXP-027 chấm bỏ lớp); P phân lớp **chưa đo** (EXP-029) | NHẬN |
| 10–15 | bảng U2: R tâm 0,722 · R @ 0,3 0,517 · R @ 0,5 0,378 · P 0,237 · 7,1 box / ảnh · 29,7 box **trên 4 ảnh** | **ĐÚNG** (lần này đọc đúng "tổng trên 4 ảnh") | — |
| 17 | ưu tiên giảm box sai, không tăng recall; kết quả nội bộ, không độc lập theo video | **ĐÚNG** | — |
| 20–46 | **Giải pháp 1:** chèn tầng **"có phải vết không?"** (B) giữa tìm vùng (A) và gọi lớp (C); ra `defect_candidate / not_defect_candidate / uncertain`; **`not_defect_candidate` là kết quả lọc AI, không phải nhãn âm chính thức — chỉ người mới xác nhận không phải vết** | **ĐÚNG** = D13 P2; câu quản trị dữ liệu cuối **rất quan trọng** (tránh biến lọc AI thành nhãn âm). Lưu ý dòng 21 "pipeline buộc mọi vùng nhận 1 trong 7 lớp": hiện **không** (tìm vùng bỏ lớp; M1 hồ sơ cho phép `uncertain` / `not_defect`) — rủi ro chỉ khi thêm gọi lớp | NHẬN — quy tắc vào FID-009 / FID-010 |
| 49–62 | **Giải pháp 2:** 4 module riêng: detector · bộ xác minh nhị phân · bộ phân loại crop · hình học; **SAM 3 chỉ chạy sau khi box được duyệt** | **ĐÚNG** (= D12 + D13, CONS-040 X10). **Mới:** mask **sau** duyệt box (James: SAM 3 trước người duyệt) → tiết kiệm GPU + người không xem mask của box sẽ bị xoá; đổi thứ tự lưu đồ là **được phép** (QĐ 107 linh hoạt) | NHẬN làm **phương án mặc định Stage 1** (mask sau duyệt box) — Andy chốt |
| 63 | thử **nhị phân trước 7 lớp**; **tập âm có kiểm soát — không lấy mọi vùng AI không phát hiện làm âm** | **ĐÚNG** — vùng AI không báo chưa chắc sạch (vết bị sót) | NHẬN |
| 65–76 | **Giải pháp 3:** tập âm theo nhóm: kết cấu sợi bình thường · phản xạ / bóng · bẩn giống deposit · khe sợi bình thường (≠ spaced) · **đường tối mảnh** (≠ xước) · mép cáp / nền; **mỗi nhóm âm có mẫu dương đối chứng** (vd xước mảnh thật) | **ĐÚNG**, khớp danh sách loại trừ prompt v2.3 + quan sát gold (vệt sáng / bóng ở E3-16) | NHẬN → EXP-032 / FID-014 bảng cặp dễ nhầm |
| 78 | không giải P bằng cách bỏ hết xước mảnh; v2.2 sót, v2.3 FP tăng → không chọn một prompt làm đích cuối | **ĐÚNG** | — |
| 79–93 | **Giải pháp 4:** mẫu âm khó + **active learning**: chạy batch chưa dùng → thu box người xoá / sửa thành not_defect → phân loại nguyên nhân → chọn **đại diện, bỏ gần trùng** → thêm vào bộ xác minh → train lại → kiểm trên video / batch chưa dùng; hard examples cho phân loại: crushed ↔ long scratch · bent ↔ spaced · deposit ↔ bẩn | **ĐÚNG** = D13 P3, chi tiết hơn (bỏ gần trùng theo cụm khung, phân loại nguyên nhân) | NHẬN → FID-009 lưu lý do xoá |
| 95 | không gộp crushed / long scratch; chưa đủ bằng chứng → uncertain | **ĐÚNG** (3 / 3 AI) | — |
| 96–113 | **Giải pháp 5:** chọn model theo nhiều nhóm số; tách **box_precision · class_precision · end_to_end_precision**; thêm false acceptance rate (bộ xác minh), chi phí API / ảnh | **ĐÚNG** = D12.7b + FID-000 v0.7; thêm `false acceptance rate` + `API cost / ảnh` | NHẬN → FID-000 v0.7 |
| 115–124 | kế hoạch P0 **audit toàn bộ FP của U2** → P1 tập âm + dương đối chứng → P2 train / test bộ xác minh → P3 chạy M1 / RF-DETR / R7k / DINOv2 trên cùng crop → P4 kết hợp xác minh + phân loại → P5 benchmark với người gán | **ĐÚNG**; P0 audit FP phải làm trên **pilot** (đã có một phần: RPT-015 §3b cho RF-DETR / GPT riêng, **chưa có cho U2**) — audit trên gold E3 chỉ được **mô tả**, không dùng chỉnh | NHẬN — EXP-032 bước 1 = audit FP U2 trên pilot |
| 126 | không dùng lại gold E3 để chỉnh prompt / ngưỡng / train rồi báo E3 như kiểm chứng; cần **batch mới từ video chưa xuất hiện** trong pilot / E3 | **ĐÚNG** — khớp gold đợt 2 phương án B (`_09` / `_14` chưa ai dùng) | NHẬN → nghiêng **B** cho ALN-164 (Andy quyết) |
| 127–148 | kiến trúc Stage 1: detector → **lọc vùng cáp / âm** → **bộ xác minh nhị phân (cho từ chối)** → phân loại 7 lớp (chính + thay thế + bằng chứng) → người duyệt box và lớp độc lập → SAM 3 cho vùng đã duyệt, duyệt mask riêng | **ĐÚNG**, trùng D12 + D13 + phương án 0-B | NHẬN |
| 151 | không thay GPT ngay; "RF-DETR Hydro trước đây **125 / 137 box ngoài cáp**" nên không mặc định RF-DETR giải được P | **NỬA ĐÚNG:** 125 / 137 là RF-DETR **train Hydro, dùng thẳng** trên **cả khung** LineVue (dự án trước, LVL-EXP-038 S6) — **không** phải RF-DETR AutoLine đã học nhãn LineVue trên **dải cáp** (EXP-021 … 027, ô trong dải → hầu như không thể ra ngoài cáp). Kết luận "không mặc định RF-DETR giải được P" vẫn đúng (gold: RF-DETR P 0,16–0,23) | ghi chú |
| 153–158 | **thứ tự 1 → 5:** detector + lọc vùng cáp → bộ xác minh + mẫu âm khó → phân loại crop 7 lớp → hiệu chỉnh tin cậy + từ chối theo lớp → **cuối cùng** mới ensemble | **ĐÚNG về logic phụ thuộc** (tầng sau chỉ nhận box tầng trước cho qua). Khác D13 ở chỗ: D13 chạy EXP-032 (lọc + xác minh) và EXP-029 (phân loại) **song song** — được vì EXP-029 phân loại trên **box gold** (không phụ thuộc bộ xác minh); chỉ **phần kết hợp** (toàn chuỗi) phải chờ | NHẬN thứ tự cho **phần kết hợp**; giữ song song cho đo riêng từng tầng |
| 159 | **không đặt ngưỡng P tuỳ ý trước khi biết phân bố lỗi và chi phí bỏ sót từng lớp**; ngưỡng khoá trước batch đánh giá mới | **ĐÚNG — sửa đề xuất của Claude:** D13 đặt sẵn "P tầng chắc ≥ 0,40 · AUROC ≥ 0,75 · bỏ ≥ 30 % box sai" khi chưa audit FP U2 → **đổi**: audit FP (pilot) trước → đặt ngưỡng → khoá → chấm | NHẬN — sửa D13 / EXP-032 |
| 160–182 | câu hỏi cho Andy: lỗi chính là **A** box sai / **B** sai lớp / C cả hai / D chưa tách; ưu tiên giảm box sai hay tăng đúng lớp | **Claude trả lời (đề xuất):** P 0,237 hiện tại = **A** (đo bỏ lớp); **B chưa đo** (EXP-029) → về số đo là **"A + D cho B"**. Ưu tiên: **giảm box sai trước** (giảm công review) — vì lớp đã do **người chọn** (nguyên tắc D1) | **Andy chọn** (Claude khuyên: A, giảm box sai trước) |
**Tóm tắt GPT vòng 3 (17 ý):** 15 đúng / nhận (trong đó 1 **sửa đề xuất của Claude** — không đặt ngưỡng trước audit FP) · 1 nửa đúng (125 / 137 là RF-DETR Hydro dùng thẳng cả khung, không phải RF-DETR AutoLine) · 1 rủi ro mô tả quá tay (dòng 21). **Ý mới nhận:** `not_defect_candidate` không phải nhãn âm · tập âm có kiểm soát + dương đối chứng theo 6 nhóm · audit FP U2 trước · mask **sau** khi duyệt box · ba loại precision · ngưỡng đặt sau audit.

## 3. So sánh các báo cáo
| Chủ đề | Copilot | GPT | Hợp nhất (đề xuất Claude) |
|---|---|---|---|
| Phương án | A có điều kiện | C có bổ sung | **cùng nội dung:** box nháp U2 có giám sát + lớp do người chọn (gợi ý tuỳ chọn, "unverified") + mask theo EXP-030 + không auto-accept |
| Cổng ô 5 | "Operational YES" | "YES có giới hạn"; **cờ R tâm thay IoU** | YES (vận hành / có giới hạn) + ghi lệch QĐ 94 (IoU 0,5 = 0,378) |
| Tăng P | top 5–7, cổng ảnh GPT, FP / ảnh vào tiêu chí | không tối ưu trên E3; chọn trên pilot, kiểm batch mới | không chỉnh trên E3; so U2 / U5 ở đo vận hành; FP / ảnh vào cổng sau |
| EXP-029 | giữ M1 · K · R4 · R7; bỏ G-DINO; cảnh báo lớp cha | bỏ G2; R có selection bias; coverage / selective / uncertain; 3 mức thay PASS | EXP-029 v0.3 theo GPT + cảnh báo lớp cha |
| EXP-030 | + box + điểm dương | 3 kiểu prompt; Đ / S / H không đủ một mình | EXP-030 v0.2 theo GPT; mask chuẩn người vẽ = tuỳ chọn |
| Giờ người | Kinectrics; 4 thứ phải log | Kinectrics; 7 thứ phải log + thiết kế A / B + active / idle | FID ALN-133 theo GPT |
| Thứ tự | ALN-133 → 029 → 030 | ALN-133 box-only + 029 + 030 song song; round-trip CVAT P0 | commit / khoá → FID ALN-133 (+ round-trip) song song EXP-029 / 030 |
| Chọn trên pilot | "lạc quan" (đọc ngược) | "pilot không phải bằng chứng" (đúng) | theo GPT |

## 4. Phương án tốt nhất + kế hoạch đề xuất (Claude, hợp nhất Copilot + GPT — chờ Andy "ok")
1. **Nguyên tắc (đề xuất QĐ):** "AutoLine được đề xuất vùng trước khi đủ năng lực gọi tên lớp; không biến đề xuất lớp chưa kiểm chứng thành nhãn khách hàng" (GPT dòng 264, Andy "rất chuẩn").
2. **Cổng ô 5 = "YES có giới hạn (vận hành)"** — nháp gộp U2 đủ vết để người sửa; **chưa** chứng minh giảm giờ, **chưa** đủ triển khai; gọi Stage 1 là *supervised annotation-assistance pilot*. Gộp với ý Andy "giờ người do Kinectrics đo thực tế".
3. **CA (đề xuất):** EXP-027 lấy R ghép tâm làm số cổng chính, lệch QĐ 94 / CONS-040 X2 → mọi báo cáo kèm **R @ IoU 0,5 (U2 0,378)**; thêm leave-one-video-out từ dự đoán đã lưu; không sửa số đã chạy.
4. **Không khoá nguồn nháp:** đo vận hành giữ U2 · Hydro 1 · (U5) cạnh nhau; FP / ảnh vào cổng sau; không chỉnh top K / cổng trên E3.
5. **FID ALN-133:** đẩy box nháp vào CVAT (box-first) · **nguồn + version từng box** · lớp gợi ý tuỳ chọn ("unverified", không chọn sẵn, cảnh báo lớp cha) · log theo GPT dòng 157–164 · lưu riêng box / lớp gốc và cuối · trạng thái box / mask riêng · **round-trip CVAT** (bài học CA-024) · tài liệu thiết kế đo A / B cho Kinectrics (active / idle).
6. **EXP-029 v0.3:** bỏ G2 · thêm R chấm lớp trên crop box gold · chỉ số coverage / selective accuracy / uncertain / nhất quán 3 lượt / ma trận nhầm · 3 mức Research signal / Human-assist candidate / Auto-accept (đóng) thay PASS · không để macro bù crushed.
7. **EXP-030 v0.2:** 3 kiểu prompt (hộp thẳng · điểm dương dọc trục `obb` · `obb` + điểm ± theo quy tắc cố định) + số đo máy + Đ / S / H; mask chuẩn người vẽ = tuỳ chọn.
8. **Thứ tự:** commit / khoá kết quả (Andy) → FID ALN-133 song song EXP-029 v0.3 / EXP-030 v0.2 → code ALN-133 → batch Stage 1 + benchmark Kinectrics → gold đợt 2.

## 5. Không nhận — vì sao (để lần sau không hỏi lại)
| Ý | Nguồn | Vì sao không nhận |
|---|---|---|
| "Chọn điểm làm việc trên pilot làm kết quả gold lạc quan" | Copilot Q7 | chọn trên tập tách rời rồi chấm gold là đúng quy tắc; cấu hình chọn = mặc định |
| "Đo lại top 5–7" (trên gold) | Copilot Q2 | chọn trên tập chấm; top 5 đã thử trên pilot |
| Định nghĩa crushed / long scratch của GPT vào taxonomy | GPT dòng 129–130 | không có nguồn chuyên gia Hydro |
| Baseline người chọn lớp lại (cùng Andy) | GPT dòng 84 | cùng người = đo nhất quán có trí nhớ; chờ người thứ hai |

## 6. Việc tiếp theo
| Việc | Ai | Trạng thái |
|---|---|---|
| Andy "ok" / sửa §4 → QĐ (nguyên tắc · YES có giới hạn · giờ người Kinectrics · không khoá nguồn nháp) + CA (R tâm vs IoU 0,5) | Andy | chờ |
| EXP-029 v0.3 · EXP-030 v0.2 → Andy duyệt → chạy | Claude · Andy | sau "ok" |
| FID ALN-133 | Claude viết · Andy duyệt | sau "ok" |
| Đọc `Andy_Note/audit*.md` (GPT dòng 215) | Claude | bản sau |

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v1.1 | 2026-11-04 | + **0-G danh mục 16 FID / thử nghiệm xếp ưu tiên** (mục đích · đầu vào · đầu ra · phụ thuộc · trạng thái) — Andy "list toàn bộ các fid … sắp xếp theo thứ tự ưu tiên"; không đổi nội dung đã duyệt |
| v1.0 | 2026-11-04 | **APPROVED — QĐ 119** (Andy "duyệt 0-B + 0-F") |
| v0.12 | 2026-11-04 | + **0-F định hướng Andy "tự động hoá cao nhất, người chỉ kiểm tra"**: thước đo công người / ảnh + ảnh gold cài ẩn · mức tự động L1 / L2 / L3 theo box / lớp / mask · ngăn xếp kỹ thuật 6 tầng + active learning · rủi ro automation bias · 0-B đổi "người chọn lớp" → "máy điền sẵn, người xác nhận / sửa"; auto-accept mở dần theo lớp |
| v0.11 | 2026-11-04 | + §2.6 GPT vòng 3 (tăng P, 17 ý: 15 đúng — 1 sửa đề xuất Claude "không đặt ngưỡng trước audit FP" · 1 nửa đúng 125 / 137 · 1 mô tả quá tay) · D13.a–i (thứ tự 5 tầng · audit FP U2 trên pilot trước · tập âm có kiểm soát 6 nhóm · not_defect không phải nhãn âm · 3 loại precision · IoMin 0,4 Andy "cũng ổn" · mask sau duyệt box · batch lượt quay chưa dùng · trả lời câu hỏi A / B) |
| v0.10 | 2026-11-04 | + §2.5 Copilot vòng 3 (tăng P, 14 ý: 8 đúng · 3 đúng có sửa · 1 sai hướng IoMin 0,6 / 0,7 · 1 một phần sai top 5 · 1 tiền đề sai lặp · bỏ sót FP trên nền) · D13 thêm top 7 · IoMin 0,3 / 0,4 · cổng ảnh mềm vào lưới EXP-032 |
| v0.9 | 2026-11-04 | + **D13 giải pháp tăng precision** (Andy "chưa thấy giải pháp cải thiện precision thấp — model khác, thuật toán khác hay model song song?"): nguồn box sai (RPT-015) · đã thử · P1 thuật toán · P2 bộ xác minh song song · P3 mẫu âm khó · P4 detector box xoay · EXP-032 · 0-B / 0-C / 0-E cập nhật |
| v0.8 | 2026-11-04 | §0-E danh mục FID / EXP phương án 0-B sinh ra (Andy "gộp hết vào chung báo cáo … sẽ có bao nhiêu fid thử nghiệm"): gần 3 FID + 2 EXP + 1 phân tích bổ sung; tiếp 2 FID + 1 EXP; về sau 2 FID + 4 EXP |
| v0.7 | 2026-11-04 | §0-A so sánh 3 AI theo 12 chủ đề · §0-B **phương án tốt nhất hợp nhất** · §0-C ý kiến Claude (Andy "cập nhật báo cáo phương án tốt nhất tổng hợp của 3 ai và ý kiến của claude trình duyệt"); D1–D12 thành §0-D chi tiết |
| v0.6 | 2026-11-04 | + §2.4 Copilot vòng 2 (gán class, 10 ý: 6 đúng · 2 một phần · 1 trái số đo "Stage 0 Detect = GPT riêng" · 1 đã xử lý) · D12.7 (bảng engine gọi tên 2 cột Hydro 236 đơn vị + Gold E3 · đo toàn chuỗi detect × class · bảng lộ trình 3 cột Tìm vùng / Gọi lớp / Mask) |
| v0.5 | 2026-11-04 | + §2.3 GPT vòng 2 (gán class, 14 ý: 10 đúng · 2 có điều kiện · 1 lập luận lẫn · 1 tự nhận giới hạn — không trái D12) · D12.5 (K2b classifier crop · K4 CLIP tuỳ chọn · tầng nhóm có điều kiện · confidence theo kỹ thuật · đánh giá batch mới) · D12.6 bảng định nghĩa lớp + cặp dễ nhầm (gộp ALN-129) |
| v0.4 | 2026-11-04 | + **D12 giải pháp kỹ thuật gán lớp** (Andy "báo cáo chưa đề cập dùng kỹ thuật nào để gán classes"): 3 kỹ thuật gợi ý K1 GPT M1 · K2 DINOv2-kNN ngân hàng mẫu lớn dần · K3 RF-DETR đầu phân lớp · luật hiển thị CVAT · lộ trình Stage 0 → 1 → 2 · kỹ thuật đã loại |
| v0.3 | 2026-11-04 | §0 TRÌNH DUYỆT chi tiết (Andy "chi tiết không bỏ sót"): D1–D11, mỗi ý đúng / hợp lý của Copilot + GPT một dòng có nguồn (C Q / G dòng) — chờ Andy duyệt |
| v0.2 | 2026-11-04 | + GPT đánh giá từng dòng (41 ý: 35 đúng · 3 một phần / chưa kiểm · 2 sai nhỏ · 1 gần đúng) · §3 so sánh · §4 hợp nhất (nguyên tắc QĐ · CA R tâm vs IoU 0,5 · EXP-029 v0.3 · EXP-030 v0.2 · FID ALN-133) |
| v0.1 | 2026-11-04 | DRAFT — Copilot (1 nguồn); Andy "ghi nhận vào báo cáo tổng hợp" |
