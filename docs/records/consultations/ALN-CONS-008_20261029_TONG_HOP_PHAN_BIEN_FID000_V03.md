# ALN-CONS-008 — Tổng hợp tư vấn: GPT phản biện FID-000 v0.3 (cross-check)
ID: ALN-CONS-008 | Version: v0.1 | Status: DRAFT | Date: 2026-10-29
Loại: TỔNG HỢP TƯ VẤN
Liên quan: ALN-FID-000 v0.3 DRAFT · phiếu ALN-CONS-006 / tổng hợp ALN-CONS-007 · SRS-S1-004, SRS-S1-007 · FID-010 / EXP-006 (đo giờ người) · QĐ 11
Nguồn tư vấn: GPT — nguyên văn ở `ALN-CONS-008/goc/` (không sửa)
Dự án: AutoLine (project_id: autoline)

## 1. Nguồn tư vấn
| Nguồn | Tệp nguyên văn (byte, sha256) | Trả lời cho câu hỏi nào | Ngày |
|---|---|---|---|
| GPT | [gpt_phan_bien_fid000_v03_20261029.md](ALN-CONS-008/goc/gpt_phan_bien_fid000_v03_20261029.md) — 21.982 B · `ae19d02e326e…` | Andy tự hỏi: gửi FID-000 v0.3 cho GPT phản biện; Andy tin #143 "phản biện cross check. Báo cáo so sánh và đánh giá vì sao?" | 2026-10-29 |

## 2. Phân tích từng báo cáo
### 2.1 GPT (phản biện FID-000 v0.3)
- **Ý chính:** v0.3 là nền tốt (4 tầng, phân tầng đơn vị, không gộp Hydro với LineVue, 3 trạng thái, chống rò) nhưng **chưa nên code**. Lỗ hổng lớn nhất: thước đo tốt chất lượng phát hiện box, nhưng **chưa nối với hiệu quả người sửa** (giờ sửa, box phải xoá / chỉnh / thêm). Đề xuất: **khoá đại lượng và cách đo trước, chưa khoá ngưỡng.**
- **6 vấn đề:**
  1. Recall (nhóm, lớp) "≥ 1 khung" phải gọi đúng tên là "phát hiện ít nhất một lần".
  2. Coverage Hydro (mọi khung) và LineVue (khung sau thu gọn) là **hai đại lượng khác nhau** → tách **Raw-frame Coverage** và **Workflow Coverage**.
  3. Precision 0,30 nghĩa là **2,33 box sai / box đúng** (v0.3 viết "~2", sai); gánh nặng báo nhầm trên khung sạch nên vào chính sách nghiệm thu.
  4. Ngưỡng 0,50 / 0,50 / 0,30 chưa có cơ sở nghiệp vụ → đo **tiết kiệm thời gian** so với vẽ tay.
  5. Hydro phải bootstrap theo **114 cụm**, không theo 193 nhóm; precision và khung sạch cần **đơn vị lấy mẫu lại riêng**.
  6. Lớp hiếm không được biến mất khỏi quyết định → phải khai báo **phạm vi lớp hỗ trợ**.
- **Ý kỹ thuật khác:**
  - **không tự gộp** 85 box cùng lớp / cùng nhóm / cùng khung (có thể là 2 vết thật);
  - IoU 0,5 chính, IoU 0,75 + ghép tâm là chẩn đoán;
  - **FID-000 bản đầu chỉ khoá box** (OBB, mask để sau);
  - R@10 phải khoá cách tính (10 box / ảnh, NMS trước hay sau, canary 2 vết sát nhau), chỉ là số phụ;
  - ngưỡng confidence chọn trên **tập hiệu chỉnh** riêng, ngưỡng riêng theo miền thì cần tập hiệu chỉnh của miền đó, không dùng gold.
- **Thứ tự đề xuất:** Metric Contract Review (v0.4, chưa code) → kiểm khả thi đo → chốt ngưỡng và cổng → kiểm bằng dữ liệu dựng tay → đóng băng FID-000 → FID-005 code.
- **Điểm mạnh:** đọc kỹ từng dòng; bắt được **3 lỗi thật** của v0.3 (phép tính 2,33 · Coverage hai nghĩa · bootstrap 193 nhóm thay vì 114 cụm) và **1 quy tắc rủi ro** (tự gộp 85 box).
- **Điểm yếu:**
  - **Nói sai rằng FID-000 không đo thời gian người sửa.** V1: v0.3 §3.10 đã có luật S1-004 "giờ −20 % so mốc vẽ tay, không giảm recall", mốc giờ là SRS-S1-007; box xoá / vẽ thêm và % ảnh nháp vô ích đã có ở FID-010 / EXP-006 (`pipeline_map` E7). Ý đúng của GPT là lớp hiệu quả quy trình **chưa được nâng thành tầng ngang hàng** trong FID-000.
  - Gọi "EXP-000A" (đúng là EXP-010).
  - Chưa tính rằng SRS-S1-004 đã có ngưỡng nghiệp vụ (−20 % giờ người).

## 3. So sánh các báo cáo
So ý GPT với FID-000 v0.3 và tài liệu đã có.
| # | Ý GPT | Trong v0.3 | Claude kiểm chứng | Kết luận |
|---|---|---|---|---|
| 1 | Đổi tên recall thành "phát hiện ít nhất một lần" | định nghĩa đúng, tên chưa rõ | V1 §3.3 | **Nhận**: đổi tên "Recall phát hiện (nhóm, lớp)" |
| 2 | Tách **Raw-frame Coverage** / **Workflow Coverage** | gộp một tên, hai mẫu số | **đúng, lỗi thật** (V1 §3.3: Hydro mọi khung, LineVue khung thu gọn) | **Nhận**: hai chỉ số; mẫu số = box gold có mặt trong khung đủ điều kiện chấm; lượt không có quan sát vết không bị tính là sót |
| 3a | Precision 0,30 = **2,33** FP / TP, không phải "~2" | "~2 box sai / box đúng" | **đúng, lỗi tính của Claude**: (1 − 0,3) / 0,3 = 2,33 | **Nhận**: sửa lời giải thích |
| 3b | Gánh nặng báo nhầm trên khung sạch vào chính sách nghiệm thu | chỉ báo | đúng về nguyên tắc; tập sạch đã xác nhận (CT-019) chưa có | **Nhận có điều kiện**: thành điều kiện cổng **khi có tập CT-019**; ngưỡng lấy từ số đo công sửa, không chọn tuỳ ý |
| 4 | Chưa khoá 0,50 / 0,50 / 0,30; đo tiết kiệm thời gian | ngưỡng V3 chờ duyệt; S1-004 có trong §3.10 | **GPT sót**: S1-004 (−20 % giờ, không giảm recall) + S1-007 (mốc giờ vẽ tay) đã là ngưỡng nghiệp vụ trong SRS | **Nhận một phần**: tách **2 tầng nghiệm thu**: (a) tầng kỹ thuật, ngưỡng **tạm** (V3), dùng cho lát mỏng EXP-004; (b) **tầng quy trình = cổng thật**: S1-004 trên mốc S1-007 (EXP-006). Ngưỡng kỹ thuật chốt lại sau khi có số giờ người |
| 5a | Bootstrap Hydro theo **114 cụm** | "theo nhóm, giữ nguyên cụm" (mập mờ) | **đúng**: nhóm trong cùng cụm chung khung, không độc lập | **Nhận**: lấy mẫu lại theo cụm |
| 5b | Mỗi chỉ số có đơn vị lấy mẫu lại riêng (precision, khung sạch) | một đơn vị chung | đúng: FP trên khung sạch không gắn với nhóm vết | **Nhận**: recall / Coverage theo cụm (Hydro) hoặc vết (LineVue); precision và báo nhầm theo khung, giữ cấu trúc video / đoạn sạch |
| 5c | "LineVue đạt" phải giới hạn trong 2 video gold | có ghi giới hạn KTC | V1 | **Nhận**: câu kết luận bắt buộc ghi "trên tập video gold vX" |
| 6 | Khai báo **phạm vi lớp hỗ trợ**; lớp thiếu dữ liệu không được biến mất khỏi tuyên bố | lớp < 30 nhóm "chưa đủ", không cổng | đúng: 4 / 7 lớp Hydro < 30 nhóm | **Nhận**: thêm "phạm vi lớp" khai trước khi chấm; báo trạng thái từng lớp; không tuyên bố "hỗ trợ 7 lớp" khi lớp nào INCONCLUSIVE. Giữ mốc 30 của **QĐ 11** (Andy quyết), thêm độ rộng KTC làm căn cứ |
| 7 | **Không tự gộp** 85 box cùng lớp / nhóm / khung | tự gộp | đúng: Tin #97 em chưa xem ảnh 34 ca; có thể là 2 vết thật | **Nhận**: không tự gộp; giữ nguyên gold chuyên gia; báo riêng số ca; nếu cần thì Andy xem ảnh mẫu để phân xử |
| 8 | FID-000 bản đầu **chỉ khoá box**; OBB / mask để sau | có cả box / OBB / mask | đúng: đầu ra hiện tại là box | **Nhận**: v0.4 chỉ box; OBB / mask là phần mở rộng khi có |
| 9 | Khoá cách tính R@10 + canary 2 vết sát nhau; R@10 không làm cổng | chưa khoá chi tiết; không cổng | V1 | **Nhận**: 10 box / ảnh tổng, NMS cùng lớp **trước** khi lấy top 10, nhóm–lớp tìm thấy khi ≥ 1 khung có box trong top 10; thêm canary |
| 10 | Ngưỡng confidence chọn trên **tập hiệu chỉnh**; ngưỡng theo miền cần tập hiệu chỉnh riêng, không dùng gold | chọn trên validation Hydro | đúng: confidence trên Hydro có thể không đúng trên LineVue | **Nhận**: v0.4 ghi rõ; tập hiệu chỉnh LineVue (video khác gold) chưa có → mặc định dùng ngưỡng Hydro, ghi rõ trong báo cáo |
| 11 | Workflow KPI: giờ sửa, tỉ lệ box xoá / chỉnh / thêm | S1-004 có; box xoá / thêm ở FID-010 | **GPT sót** phần đã có; đúng ở chỗ nên nâng thành tầng riêng của FID-000 | **Nhận**: FID-000 có **tầng quy trình**, trỏ FID-010 / EXP-006 làm nơi đo |
| 12 | Thứ tự: hợp đồng chỉ số → kiểm khả thi → ngưỡng → kiểm dựng tay → đóng băng → code | v0.3 chờ duyệt cả gói | hợp lý; kiểm khả thi đã làm một phần ở EXP-010 | **Nhận**: v0.4 = **hợp đồng chỉ số** (định nghĩa, mẫu số, đơn vị, KTC); ngưỡng để **tạm, chưa khoá** |
| 13 | Không gộp các chỉ số thành một điểm tổng | đã không gộp | V1 | đã có |

## 4. Phương án tốt nhất + kế hoạch thử nghiệm đề xuất
- **Phương án tốt nhất:** viết **FID-000 v0.4 "hợp đồng chỉ số"**, gồm:
  - (1) **2 tầng**: chất lượng kỹ thuật + hiệu quả quy trình (giờ người S1-004 / S1-007, box xoá / chỉnh / thêm — nơi đo FID-010 / EXP-006);
  - (2) đổi tên Recall phát hiện; tách Raw-frame / Workflow Coverage và chốt mẫu số;
  - (3) sửa 2,33;
  - (4) bootstrap theo cụm (Hydro) / vết (LineVue), mỗi chỉ số một đơn vị lấy mẫu lại;
  - (5) phạm vi lớp hỗ trợ;
  - (6) không tự gộp box;
  - (7) chỉ box;
  - (8) R@10 khoá cách tính;
  - (9) tập hiệu chỉnh ngưỡng confidence;
  - (10) **ngưỡng kỹ thuật để tạm, chưa khoá**; cổng thật = tầng quy trình S1-004.
- **Cần thử nghiệm?** Không cần thử nghiệm mới để viết v0.4. Kiểm bằng dữ liệu dựng tay (canary) khi code FID-005. Ngưỡng chốt sau khi có **mốc giờ vẽ tay (S1-007)** lúc Andy vẽ FID-002 và số EXP-004 / EXP-006.
- **Andy cần quyết:** duyệt hướng v0.4; đồng ý **chưa khoá ngưỡng 0,50 / 0,50 / 0,30 và δ** (để tạm cho lát mỏng) và đặt cổng thật ở tầng quy trình S1-004.

## 5. Không nhận — vì sao (để lần sau không hỏi lại)
- "FID-000 chưa có phép đo thời gian người sửa": **sai**. S1-004 / S1-007 đã có trong SRS và trong v0.3 §3.10; box xoá / thêm ở FID-010. Chỉ nhận ý nâng thành tầng riêng.
- Bỏ mốc 30 nhóm của QĐ 11: không tự bỏ; đây là quyết định của Andy. Chỉ thêm độ rộng KTC làm căn cứ.

## 6. Việc tiếp theo
- Andy duyệt → FID-000 v0.4 (hợp đồng chỉ số) → Andy duyệt định nghĩa → FID-001.
- Ghi việc sau: chốt ngưỡng kỹ thuật + δ sau khi có S1-007 / EXP-004 / EXP-006; tập hiệu chỉnh LineVue (video khác gold) khi có phần train LineVue.

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.1 | 2026-10-29 | Tạo (Andy tin #143): chép nguyên byte GPT phản biện FID-000 v0.3 + đối chiếu 13 ý với v0.3, SRS, `pipeline_map` |
