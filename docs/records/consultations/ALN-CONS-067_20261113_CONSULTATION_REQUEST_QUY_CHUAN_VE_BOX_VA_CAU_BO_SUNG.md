# ALN-CONS-067 — Phiếu xin tư vấn bổ sung CONS-066: quy chuẩn vẽ box có số · RF ở vùng dày đặc · dùng lại nhãn Hydro · ranh giới crush / abrasion / gouge · khe tách / liền · VLM chạy trên máy
ID: ALN-CONS-067 | Version: v0.1 | Status: DONE — đã gửi, đủ 3 AI trả lời: Copilot (Tin #1375) · Grok (Tin #1376) · GPT (Tin #1377) | Date: 2026-11-13
Loại: PHIẾU YÊU CẦU
Gửi: GPT · Grok · Copilot (đã trả lời CONS-066 — tệp này tự đủ, không cần gửi kèm tệp khác)
Liên quan: [phiếu CONS-066 v0.6 §2](ALN-CONS-066_20261113_CONSULTATION_REQUEST_QUY_CHUAN_GT_DAC_TINH_KY_THUAT.md) (rà sau tư vấn: S1–S5, A1–A4) · [báo cáo tổng hợp CONS-066 v0.9](ALN-CONS-066_20261113_CONSULTATION_REPORT_TONG_HOP_TU_VAN_DAC_TINH_KY_THUAT.md) · QĐ 164 / 201 / 215 / 217 / 259 / 266 / 275 · EXP-021 / 064 / 099 / 100 / 102 / 109

## 1. Phiếu yêu cầu tư vấn
Ai soạn: Claude (AutoLine), theo yêu cầu chủ dự án Andy Phan (Tin #1373 / #1374)

**Đọc trước — một đoạn.** Phiếu CONS-066 các bạn đã trả lời. Rà lại, chúng tôi thấy phiếu đó **còn thiếu 4 câu chủ dự án đã nói** và **có 2 chỗ chúng tôi tự giới hạn câu hỏi**. Phiếu này chỉ hỏi phần thiếu. **Lưu ý về số liệu:** mọi số P / R / IoU / "phủ %" của LineVue dưới đây đo so với **box chủ dự án vẽ bằng mắt, chưa có quy chuẩn** (pilot 23 ảnh / 76 vết · Q4 30 / 55 · E3 20 / 60) — chỉ là số tương đối, không phải đáp án chuẩn. Phiếu CONS-066 trước đó tự đặt sẵn thứ tự "scratch trước" và nói "nghiêng về phương án B"; **phiếu này không nghiêng phương án nào** — các bạn được bác bỏ mọi giả định trong phiếu.

### 1.1 Mục đích
- Dự án: giảm công + chi phí người gán nhãn lỗi cáp điện cao thế — máy điền sẵn box + lớp + mask, người chỉ xác nhận / sửa. Thước cuối = **công người / ảnh**.
- Phiếu này: có **quy chuẩn vẽ box bằng số** để (1) người vẽ nhất quán, (2) máy vẽ box giống quy chuẩn, (3) đặc tính kỹ thuật có vùng đo đúng. Chủ dự án (nguyên văn, Tin #1334): *"hiện nay toàn bộ box andy vẽ gt là khg chuẩn bởi vì chưa định nghĩa vết size nào mức độ thế nào? khoản cách bao nhiêu sợi vẽ tách box hay liền box...vậy thì ground truth này chưa có ý nghĩa. không bám vào đây mà phải tìm cách khác"*.

### 1.2 Hiện trạng (số đã đo — nguồn trong ngoặc)
| Mục | Hiện trạng |
|---|---|
| Dữ liệu Hydro (CableInspect-AD, công khai) | 4.798 khung · 3 cáp · 7 lớp (deposit · long scratch · crushed · welded strand · spaced · bent · broken) · box + một phần mask do chuyên gia vẽ **theo mắt** (chủ dự án, Tin #1335: *"gt của hydro, họ cũng vẽ theo mắt người mà không theo phân tích pixel"*). Khảo sát scratch: 515 box · 24 vết · 142 mask |
| Dữ liệu LineVue (khách) | 2.241 ảnh / 18 video drone; 1.408 ảnh đã lọc trùng; bề rộng 1 sợi: cáp A 69,3 px · B 56,0 px · C 43,6 px; lỗi chính scratch · deposit · crush (nghiêng về abrasion); lỗi phụ chấm đen · bóng · đổi màu; **vùng scratch dày đặc nhiều lỗi trộn** |
| Detector | RF-DETR Small `p23_hydro1`: khởi tạo từ Hydro, tinh chỉnh trên 23 ảnh LineVue; **1 lớp** (chỉ tìm vùng); chạy trên **ô cắt từ dải cáp** (cách ô theo EXP-021: ô 512 px, chồng 0,10); ra ~105–116 box / ảnh trước lọc (EXP-102) |
| RF tìm vùng tốt cỡ nào (EXP-102) | phủ vết @IoU 0,3: 95–97 %; nhưng @IoU 0,5 chỉ 0,44–0,75 theo mật độ (1–2 · 3–5 · ≥ 6 vết / ảnh). **Giới hạn:** chỉ LineVue pilot + Q4, Q4 chung 9 / 10 video với ảnh train → không độc lập; **chưa đo riêng vùng dày đặc**, chưa đo Hydro, chưa đo video mới |
| Luật gộp box hiện hành (QĐ 164) | hai box gộp khi chồng ngang ≥ 50 % box hẹp **và** khe dọc trục cáp ≤ **0,5 sợi**, lặp tới khi ổn định — là luật **máy** (nối mảnh vết dài), **không phải** luật vẽ của người |
| EXP-109 (8 biến thể luật gộp) | luật QĐ 164 thực chất đang **bỏ box trùng** hơn là nối mảnh; vết dài ≥ 3 sợi bị mất nhiều nhất ở luật này — **đo trên box vẽ tay** |
| Vỡ mảnh vết dài (EXP-064) | Q4: 62 % vết dài bị RF chia nhiều mảnh |
| Mask từ box (EXP-099, QĐ 266) | SAM 3 mask từ box đạt mức nháp (IoU trung vị ≥ 0,45, precision ≥ 0,65) cho welded · broken · deposit · crushed; **không đạt** scratch (IoU 0,22) · spaced · bent |
| Góc trục scratch (EXP-100) | vùng pixel lệch nền: 69 % vết lệch sợi > 10° (30 box LineVue) |
| Ngưỡng "thấy rõ" (QĐ 217) | tương phản (nền − vết) / nền ≥ 0,30 cho vết tối — chủ dự án xác nhận trên tấm kiểm 35 ô |
| Abrasion (QĐ 215) | lớp riêng LineVue: sáng nổi + phá vân + bóng mịn, mức nhẹ / rõ / nặng; sáng mà vân còn nguyên = loá (không lỗi) |
| Máy / người | RTX 2060 6 GB · không tốn tiền GPU / API (QĐ 201) · VLM **chạy trên máy** (vd Qwen-VL nhỏ) **được dùng**, chưa đo trong dự án · người: chủ dự án ít thời gian; người gán nhãn Kinectrics **có thể** tham gia (chưa chắc) |

### 1.3 Vấn đề
1. **Không có quy chuẩn vẽ box có số**: cỡ tối thiểu, thang mức độ, khe bao nhiêu sợi thì tách / liền → nhãn người không nhất quán → không thể làm thước, không thể dạy máy vẽ đúng.
2. **Chưa biết RF tìm vùng ở vùng dày đặc tốt hay kém** — số "phủ 95–97 %" chỉ trên ảnh chung video với ảnh train, không tách vùng dày đặc.
3. **Nhãn Hydro vẽ theo mắt** — chưa rõ dùng lại 4.798 khung thế nào cho đúng (vị trí? lớp? hình học?).
4. **Ranh giới crush ↔ abrasion ↔ gouge / nick** ở LineVue chưa có đặc tính phân biệt.
5. **Luật khe 0,5 sợi (QĐ 164)** được đặt cho máy, chưa được kiểm như luật vẽ cho người.
6. Lỗi phụ (chấm đen · bóng · đổi màu) cần đặt tên — **chưa xét VLM chạy trên máy**.

### 1.4 Hướng chúng tôi đề xuất (các hướng đang có, **không xếp hạng** — xin chọn, sửa, hoặc bác)
| Vấn đề | Hướng H-a | Hướng H-b | Hướng H-c |
|---|---|---|---|
| 1 quy chuẩn vẽ | quy chuẩn bằng **số đo pixel** (cỡ theo sợi, khe theo sợi, mức theo tương phản / diện tích) | quy chuẩn bằng **ảnh mẫu** (thẻ "vẽ thế này / không thế này") + vài số | quy chuẩn theo **mục đích dùng** (box cho người xem nhanh ≠ box để đo đặc tính ≠ box để train) |
| 2 RF vùng dày đặc | giữ RF, thêm **ô nhỏ hơn / độ phân giải cao hơn** ở vùng dày | RF chỉ khoanh **vùng xem** (Review ROI), tách từng vết bằng pixel | tạo tập kiểm riêng vùng dày đặc, đo trước rồi quyết |
| 3 dùng lại Hydro | chỉ dùng **vị trí** (tâm / vùng), vẽ lại hình bằng luật pixel | dùng nguyên box làm nhãn train detector, không làm thước hình học | dùng **lớp + mức độ** chuyên gia làm nhãn ngữ nghĩa, bỏ hình học |
| 4 crush / abrasion / gouge | đặc tính hình học (biến dạng tiết diện, lõm) | đặc tính bề mặt (phá vân, sáng, độ sắc mép) | gộp thành 1 nhóm "mất vật liệu" + thuộc tính mức |
| 5 khe tách / liền | giữ 0,5 sợi cho cả người | luật người khác luật máy | khe theo **hướng + hình thái**, không chỉ khoảng cách |
| 6 lỗi phụ | VLM chạy máy gợi tên | chỉ đặc tính pixel | VLM + đặc tính, mâu thuẫn → người |

### 1.5 Kế hoạch thử nghiệm (sẽ làm sau khi có tư vấn — xin góp ý)
1. Viết **quy chuẩn vẽ box v0.1** (số + ảnh mẫu) → chủ dự án + 1 người khác vẽ mù **cùng 30 vùng** theo quy chuẩn → đo mức đồng thuận (IoU giữa 2 người, khớp số box / vùng) → sửa quy chuẩn.
2. Lập **tập kiểm vùng dày đặc** (LineVue, video không dùng train) → đo RF tìm vùng theo mật độ, so ô / độ phân giải khác nhau.
3. Trên Hydro: so box chuyên gia với hình vẽ lại bằng luật pixel (IoU, lệch cỡ) theo lớp.
4. Đo đặc tính phân biệt crush / abrasion / gouge trên mẫu người xác nhận (AUC, confusion matrix, bỏ-1-video).
5. Thử VLM chạy máy đặt tên lỗi phụ trên vùng RF đã tìm (đúng / sai so người xác nhận, giây / ảnh, VRAM).
Mọi phép chấm: theo **công người / ảnh** và **người xác nhận trên video mới**, không lấy box vẽ tay cũ làm đáp án.

### 1.6 Câu hỏi
Trả lời theo mã **Q1 … Q6**. Mỗi câu: trả lời ngắn (1–3 dòng) → lý do / bằng chứng → việc cụ thể (**con số đề xuất**, đo gì, bao nhiêu mẫu) → rủi ro. Ghi rõ chỗ nào là **ý kiến**, chỗ nào là **chuẩn / tài liệu có thật** (nêu tên). Được bác bỏ giả định trong phiếu.

**Q1. Quy chuẩn vẽ box có số** (vấn đề 1): xin **con số cụ thể** (hoặc cách tìm ra con số) cho: (a) **cỡ tối thiểu** để vẽ một vết (dài / rộng theo sợi, tương phản tối thiểu — có dùng QĐ 217 ≥ 0,30 không?); (b) **thang mức độ** nhẹ / rõ / nặng cho scratch · deposit · abrasion LineVue — dựa trên đại lượng nào; (c) **khe bao nhiêu sợi thì tách hai box / liền một box**, có khác theo hướng vết (dọc / xiên sợi) và theo lớp không; (d) box ôm **sát vết** hay chừa **lề** bao nhiêu sợi; (e) vết dài vỡ mảnh: vẽ một box dài hay nhiều box. Có quy chuẩn ngành nào về vẽ nhãn lỗi bề mặt (labeling guideline) để tham khảo không? Chọn H-a / H-b / H-c (§1.4) hay cách khác?
**Q2. Khe 0,5 sợi (QĐ 164)**: con số này có hợp làm luật **vẽ cho người** không, hay luật người và luật máy nên khác nhau? Nếu khác, luật nối mảnh của máy nên dựa vào gì (khe · hướng · liên tục skeleton · tương phản dọc đường nối)?
**Q3. RF ở vùng scratch dày đặc** (Tin #1330: *"bản chất rf là thuật toán patch thành tile và tìm regional proposal … ảnh vùng dày đặc scratch"*): RF-DETR (DETR, truy vấn cố định) có giới hạn gì khi một ô có rất nhiều vết mảnh sát nhau? Nên thử gì trước (ô nhỏ hơn · độ phân giải cao hơn · tăng số truy vấn · RF chỉ khoanh vùng rồi tách bằng pixel)? Tập kiểm vùng dày đặc cần bao nhiêu vùng / video để đo tin được?
**Q4. Dùng lại nhãn Hydro vẽ theo mắt**: với 4.798 khung có box chuyên gia (vị trí + lớp đáng tin hơn hình học), dùng phần nào cho việc nào — (i) train detector · (ii) đặc tính kỹ thuật / ngưỡng · (iii) thước chấm? Có nên vẽ lại hình học Hydro bằng luật pixel trước khi dùng không, và kiểm cách vẽ lại đó thế nào?
**Q5. Ranh giới crush ↔ abrasion ↔ gouge / nick** (LineVue; chủ dự án: crush ở LineVue "nghiêng về abrasion", gouge sâu hơn scratch nhưng nhẹ hơn crushed): đặc tính nào phân biệt được trên ảnh RGB 2D (hình học tiết diện · phá vân · độ sắc mép · sáng / tối · diện tích theo sợi²)? Nếu không tách được chắc chắn, nên gộp thành nhóm + thuộc tính mức, hay giữ lớp riêng và cho trạng thái "không chắc"?
**Q6. VLM chạy trên máy cho lỗi phụ** (chấm đen · bóng · đổi màu; RTX 2060 6 GB, không API trả tiền): có đáng thử VLM nhỏ để **gợi tên / mô tả** vùng RF đã tìm không, so với chỉ dùng đặc tính pixel? Cách đặt câu hỏi cho VLM (ảnh cắt + ảnh mẫu), cách chấm (người xác nhận trên video mới), và khi VLM mâu thuẫn đặc tính thì xử lý thế nào? Cũng xin ý kiến: có nên thêm **người chấm thứ 2** (người gán nhãn Kinectrics) cho quy chuẩn Q1 không, tối thiểu bao nhiêu vùng?
