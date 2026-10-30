# ALN-CONS-004 — Tổng hợp tư vấn: khảo sát dataset Hydro trước khi split (PILOT · Grok · GPT)
ID: ALN-CONS-004 | Version: v0.4 | Status: DONE | Date: 2026-10-29
Loại: TỔNG HỢP TƯ VẤN
Liên quan: không có phiếu (Andy tự hỏi) · ALN-EXP-000 v1.0 · ALN-EXP-010 v0.1 DRAFT · FID-000 / 001 · EXP-001 · QĐ 11 · QĐ 20
Nguồn tư vấn: PILOT · Grok · GPT — nguyên văn ở `ALN-CONS-004/goc/` (không sửa)
Dự án: AutoLine (project_id: autoline)

## 1. Nguồn tư vấn
| Nguồn | Tệp nguyên văn (byte, sha256) | Trả lời cho câu hỏi nào | Ngày |
|---|---|---|---|
| PILOT (lần 2) | [pilot_lan2_20261029.md](ALN-CONS-004/goc/pilot_lan2_20261029.md) — 3.791 B · `5f045fc11525…` | Andy tự hỏi: đưa các tin #91–#102 (histogram khung / vết, `anomaly_id`, ảnh 3 lượt `C2:040_00`, cáp xoay) và hỏi nên hiểu và khảo sát gì trước khi split | 2026-10-29 |
| Grok | [grok_group_eda_20261029.md](ALN-CONS-004/goc/grok_group_eda_20261029.md) — 4.080 B · `9564d31d9366…` | như trên | 2026-10-29 |
| GPT | [gpt_group_eda_20261029.md](ALN-CONS-004/goc/gpt_group_eda_20261029.md) — 13.700 B · `6f4cce69e660…` | như trên | 2026-10-29 |
Chưa có phiếu yêu cầu, vì đây là lượt trước QĐ 20. Ba bản kiểm lại lúc lập báo cáo: sha256 vẫn trùng `Andy_Note/` (V0).

## 2. Phân tích từng báo cáo
### 2.1 PILOT (lần 2)
- **Ý chính:**
  - `anomaly_id` là một **chỗ hỏng** (damage site) được theo dõi xuyên khung và xuyên lượt, không phải một khung hay một box.
  - Nên gọi là "193 nhóm vết độc lập", không gọi "193 defect".
  - 236 − 193 = 43 lượt gán lớp thêm.
- **Đề xuất cụ thể:**
  - Split theo nhóm vết; mọi lượt A01 + A02 + A03 của một nhóm đi chung một phía.
  - Trong một lượt, giữ 1–2 khung đại diện.
  - Khảo sát S1 độ phức tạp · S2 box / nhóm · S3 khung / lượt · S4 giống nhau trong lượt và giữa lượt · S5 số nhóm theo lớp.
- **Điểm mạnh:** chỉ đúng phần lặp thật là **trong** một lượt, còn các lượt khác nhau mang thông tin hình học khác nhau (dựa trên ảnh `C2:040_00`).
- **Điểm yếu / sai:**
  - **SAI** cách đọc histogram "x = 9, y = 15 nghĩa là 15 nhóm thấy trên khoảng 9 khung". Mỗi cột rộng 1,75 nên gộp hai số nguyên; cột cao 15 là x = 22–23, tại x = 9 chỉ có 3 nhóm; số khung còn cộng dồn qua các lượt (V0 Tin #91).
  - Chốt "1–2 khung / lượt" khi chưa đo.
  - Không bàn: các nhóm có chung khung, lớp ít mẫu, phụ thuộc theo cáp.

### 2.2 Grok
- **Ý chính:** đồng ý với PILOT; có bảng "khái niệm cũ → khái niệm đúng".
- **Đề xuất cụ thể:**
  - Thứ tự ưu tiên: S5 + S1 → S3 → S2 → S4 → luật split.
  - Luật split tạm: đơn vị là nhóm vết, mọi lượt đi chung một fold, 1–2 khung / lượt (chốt sau S3 + S4), **khung sạch xử lý riêng** (lấy mẫu theo video / lượt).
  - S4 đo bằng dHash, tương quan pha, IoU mask.
  - Hỏi: chạy S1 + S5 trước, hay thiết kế đủ rồi chạy một lượt.
- **Điểm mạnh:** là nguồn duy nhất nhắc tới **khung sạch** (2.159 khung không có box, V0 EXP-000). Khung sạch cũng phải được chia, nếu không chúng gây rò bối cảnh.
- **Điểm yếu:**
  - Không có luật quyết định khi nào dùng holdout, khi nào dùng k-fold.
  - Không bàn nhóm có chung khung, cáp, cỡ mẫu phía chấm.
  - Bảng của Grok bị vỡ định dạng ở bản dán (nhiều dòng trống), nhưng nội dung vẫn đọc được.

### 2.3 GPT
- **Ý chính:**
  - Phân biệt 4 đơn vị: khung · box · nhóm vết · cặp (nhóm, lớp).
  - **"43" không có nghĩa là 43 nhóm đa nhãn.**
  - 193 nhóm **chưa chứng minh độc lập** về vật lý hay điều kiện quay.
- **Đề xuất cụ thể:**
  - Một thí nghiệm "EXP-000A" gồm S1–S5, cộng **S6** (đóng góp của từng lượt, mức thấy vết) và **S7** (độ nhạy split ở 3 tầng: nhóm · cáp · lượt / phiên).
  - S2 tách box thành 3 nguồn (một vết vẽ thành nhiều phần · nhiều lớp · nhiều khung / lượt).
  - S4 dùng dHash + SSIM + đặc trưng, không kết luận trùng bằng một ngưỡng duy nhất.
  - So sánh thu gọn khung F0 / F1 / F2 (giữ hết / 1 / 2 khung mỗi lượt) theo độ phủ nhóm, lớp, box, lượt.
  - 8 tệp đầu ra kèm RUN_INFO.
  - Liệt kê **7 quyết định chưa được chốt**.
- **Điểm mạnh:** đầy đủ nhất; là nguồn duy nhất nêu phụ thuộc theo **cáp / phiên** và tách nguồn box; giữ kỷ luật "chưa chốt".
- **Điểm yếu:**
  - Không có **luật quyết định** cụ thể (cỡ phía chấm bao nhiêu thì chuyển sang k-fold).
  - Gộp phần thu gọn khung F0 / F1 / F2 vào khảo sát, trong khi việc đó có luật thắng riêng ở EXP-001.
  - S7 không nói rõ chuyện **các nhóm có chung khung**.
  - Đặt tên "EXP-000A" không khớp cách đánh số của dự án.
  - Bản dán có ghi "mdpi.com" lạc chỗ, không có link, nên phải coi như **không có nguồn**.

## 3. So sánh các báo cáo
| Chủ đề | PILOT | Grok | GPT | Claude kiểm chứng | Kết luận |
|---|---|---|---|---|---|
| `anomaly_id` = chỗ hỏng xuyên khung / lượt | có | có | có | V0 Tin #93–#95: `C1:024_05` có 9 box / 9 khung / 2 lượt | **Nhận** |
| Đơn vị split = nhóm vết, mọi lượt đi chung | có | có | có (+ cáp / phiên ở S7) | V0 Tin #101: 125 / 193 nhóm có mặt ở 3 lượt | **Nhận** |
| **Các nhóm có chung khung** (một ảnh chứa ≥ 2 nhóm) | không nói | không nói | không nói rõ | **V0 Tin #91: 511 / 2.639 khung có box chứa 2–5 nhóm.** Chia theo từng nhóm riêng thì cùng một ảnh sẽ rơi vào cả train lẫn test | **Thiếu ở cả 3**: đơn vị chia phải là **cụm nhóm có chung khung** |
| Khung sạch (không box) | không | có | không | V0 EXP-000: 2.159 khung sạch | **Nhận (Grok)**: phải gán vào phía của nhóm gần nhất hoặc bỏ trong vùng đệm |
| Phụ thuộc theo cáp / phiên | không | không | có, không bắt chia theo cáp | V0 EXP-000 T3: 3 cáp, có lớp chỉ 3–4 nhóm ở một cáp (bent 3 / 8 / 4) | **Nhận (GPT)**: báo số, không mặc định chia theo cáp |
| Lớp ít mẫu ảnh hưởng tới phía chấm | ngầm (S5) | ngầm (S5) | có ("chưa kết luận 193 đủ cho 7 lớp") | V0 EXP-000: 4 / 7 lớp < 30 nhóm (QĐ 11) | **Nhận**, nhưng cần **luật số** (cả 3 đều không có) |
| Thu gọn: 1–2 khung / lượt | chốt luôn | chốt sau S3 + S4 | **chưa chốt**, so F0 / F1 / F2 | V0: khung / (nhóm, lượt) trung vị 5 (Tin #91) | **Nhận hướng của GPT**: thuộc EXP-001, ở đây chỉ đo đầu vào |
| S4 trong lượt so với giữa lượt | đo | dHash · pha · IoU mask | dHash · SSIM · đặc trưng, không dùng một ngưỡng | V2 Tin #99: A01 nhìn chính diện, A03 ở mép | **Nhận**: đo nhiều chỉ số, chỉ báo số |
| Tách box thành 3 nguồn | không | không | có | V0 Tin #94: 441 ca khác lớp · 34 ca cùng lớp tách box | **Nhận (GPT)** |
| Cách đọc histogram cũ | x = 9 → 15 nhóm | — | — | **SAI** (V0 Tin #91) | Không nhận |
| 43 = ? | lượt gán thêm | — | không phải 43 nhóm | V0: 37 nhóm nhiều lớp (31 × 2 lớp + 6 × 3 lớp → 43 lượt) | **Nhận cách nói của GPT** |
| Luật chọn holdout hay k-fold | không | không | không | — | **Thiếu ở cả 3**: Claude đề xuất luật ở §4 |
| **Khung trùng nội dung (cùng đoạn cáp sạch, ảnh gần như giống hệt): xác định thế nào** (Andy tin #114–#115) | "giữ 1–2 khung / lượt" (khung có vết) | "khung sạch lấy mẫu theo video / lượt" | dHash / SSIM, "không gộp vì giống" | V0 Tin #102 / #115: Hydro chỉ **trích đều 3 khung lấy 1** (16 / 18 video), không lọc theo nội dung, khung liền nhau còn chồng ~75–80 % · LineVue cặp `anomaly` liền nhau cách **trung vị 6 khung**, `good` 78 · vân sợi lặp đều nên **độ giống ảnh không chứng minh cùng đoạn cáp** | **Thiếu ở cả 3**: phải đo **vị trí dọc cáp** (độ dịch giữa khung) rồi bỏ khung có đoạn cáp đã được phủ. Khách mới gửi ảnh kiểu LineVue → đây là **bước tiền xử lý của pipeline** |
Ghi chú: các số V0 ở trên lấy từ Tin #91–#102 (đếm trực tiếp từ JSON trong phiên), **không** lấy từ bản thăm dò `EXP-000/bo_sung/phan_tich_split.py` (CA-003).

## 4. Phương án tốt nhất + kế hoạch thử nghiệm đề xuất
**Phương án tốt nhất (Claude, V3 — chờ số EXP-010):**
1. **Đơn vị chia = cụm nhóm vết có chung ≥ 1 khung.** Đây là đồng thuận của cả 3 nguồn (theo nhóm, mọi lượt đi chung), cộng phần cả 3 bỏ sót (511 khung chứa ≥ 2 nhóm).
2. **Khung sạch và khung sát vết test:** khung train nằm trong vùng đệm quanh nhóm test thì **bỏ khỏi train**, thay vì gộp thêm cụm. Khung sạch còn lại gán theo đoạn video (Grok).
3. **Chưa chốt** holdout hay k-fold, cũng **chưa chốt** số khung / lượt (GPT §6). Cả hai do thử nghiệm quyết.

**Cần thử nghiệm? Có.** Đây là thống kê trên nhãn, CPU, khoảng vài phút, không train. Kế hoạch đã viết thành [ALN-EXP-010 README v0.1 DRAFT](../../../experiments/ALN-EXP-010_20261029_GROUP_EDA/README.md):
- **Mục tiêu:** có số theo nhóm để chốt FID-001 và đưa đầu vào cho EXP-001.
- **Đo:** S1–S5 (cả 3 nguồn) · S6 đóng góp từng lượt (GPT) · S7 độ nhạy split: cụm chung khung, vùng đệm, cáp, so sánh holdout · k-fold · giữ 1 cáp (GPT + Claude) · L1–L3 LineVue: độ dài cụm, đoạn good, khoảng giữa cụm (Andy tin #103).
- **Luật quyết định viết trước** (phần cả 3 nguồn thiếu):
  - R1: chia theo cụm chung khung.
  - R2: lớp có < 10 nhóm ở phía chấm thì không kết luận theo lớp.
  - R3: nếu holdout làm ≥ 4 / 7 lớp rơi vào R2 thì dùng k-fold theo cụm, holdout chỉ báo số tổng.
  - R4: chỉ giữ 1 cáp làm test khi mọi lớp có ≥ 10 nhóm ở cáp đó.
- **Không làm ở EXP-010:** F0 / F1 / F2, vì thuộc EXP-001.
- **Kiểm rò:** 0 khung dùng chung giữa hai phía sau khi bỏ vùng đệm.

**Thử nghiệm thứ hai — khung trùng nội dung** (bổ sung Andy tin #114–#118). Kế hoạch: [ALN-EXP-011](../../../experiments/ALN-EXP-011_20261029_LV_TRUNG_NOI_DUNG/README.md):
- **Câu hỏi:** trên LineVue có đo được độ dịch dọc cáp giữa hai khung liền nhau một cách tin được không, khi chưa có bộ tìm dải cáp? Bỏ được bao nhiêu khung mà vẫn phủ 100 % chiều dài cáp?
- **Cách đo:** che phần đứng yên theo thời gian (giá kim loại, chữ in trên ảnh — nguyên nhân EXP-000 T6 thất bại) → tương quan pha → cộng dồn thành vị trí dọc cáp → khung có đoạn cáp đã được phủ ≥ X % thì đánh dấu "trùng nội dung". Không xoá ảnh; ghép thất bại thì giữ khung.
- **Tiêu chí:**
  - T1 đối chứng Hydro: độ dịch 380–480 px, ≥ 90 % cặp ghép được.
  - T2: ≥ 80 % cặp LineVue ghép được.
  - T3 tự nhất quán bộ ba khung: sai ≤ 10 %.
  - T4: không bám vật đứng yên, ≤ 5 %.
  - T5 Andy chấm bằng mắt 30 cặp: sai ≤ 1 / 20.
  - T6: báo mức giảm khung ở X = 100 % / 80 %.
- **Kết quả dẫn tới:** ĐẠT thì đưa vào FID-003 / EXP-001 làm bước tiền xử lý cho khách mới; INCONCLUSIVE thì chờ bộ tìm dải cáp FID-003.

**Andy đã quyết (tin #118 "bổ sung luôn các phần ở trên vào đây duyệt luôn để làm thử nghiệm"):**
- (a) **Duyệt** EXP-010 và EXP-011.
- (b) Vùng đệm theo đề xuất: gộp cụm theo **chung khung**, và **bỏ khung train trong ±15 khung** quanh nhóm test.
- (c) Holdout **20 %**, k = **5**.
- (d) **Không gửi phiếu** cho kế hoạch. Chỉ gửi phiếu (mẫu QĐ 20) cho quyết định split nếu số EXP-010 vẫn chưa rõ, hoặc cho cách tìm khung trùng nếu EXP-011 ra INCONCLUSIVE.

## 5. Không nhận — vì sao (để lần sau không hỏi lại)
- **Cách đọc histogram của PILOT:** cột không ứng với số nguyên, số khung cộng dồn qua các lượt.
- **"1–2 khung / lượt" chốt ngay (PILOT):** chưa có số, EXP-001 chốt.
- ~~**F0 / F1 / F2 trong khảo sát (GPT):** thuộc EXP-001~~ → **đổi (v0.4, Andy tin #120):** đưa vào EXP-010 thành S8, **chỉ so sánh**; quyết định số khung vẫn ở EXP-001 với luật thắng riêng.
- **Tên "EXP-000A" (GPT):** EXP-000 đã DONE (E4), dự án đánh số tuần tự nên là EXP-010.
- **"mdpi.com" (GPT):** không có link hay trang cụ thể, không dùng làm nguồn.

## 6. Việc tiếp theo
- Andy đã duyệt (tin #118). Claude viết `group_eda.py` (EXP-010) và `dich_chuyen.py` (EXP-011), thử khô, chạy `run_exp.py`, ghi kết quả vào README. EXP-011 T5 cần Andy chấm 30 cặp ảnh.
- Có số EXP-010 thì viết FID-001 (split Hydro). Nếu còn phân vân thì soạn phiếu yêu cầu (mẫu QĐ 20) cho riêng quyết định split.
- Đóng CA-003 khi EXP-010 chạy chính thức.

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.4 DONE | 2026-10-29 | Andy tin #120 "làm hết các đề xuất của gpt": rà lại từng dòng GPT → EXP-010 v0.3 thêm S1+ · S3+ khung không box trong khoảng theo dõi · S4+ SSIM căn chỉnh / ORB / cỡ / vị trí trong dải cáp · S6+ · S7+ tầng lượt + điều kiện ảnh · S8 F0 / F1 / F2 (chỉ so sánh). Chỉ còn không làm: đặc trưng bằng model học sâu (chưa có model; dùng ORB) |
| v0.3 DONE | 2026-10-29 | Bổ sung chủ đề "khung trùng nội dung" (§3) + thử nghiệm thứ hai EXP-011 (§4) theo Andy tin #114–#118; **Andy duyệt** (a)–(d), EXP-010 + EXP-011 được chạy |
| v0.2 | 2026-10-29 | Viết lại theo mẫu **tổng hợp tư vấn** (Andy tin #112–#113): phân tích từng báo cáo · so sánh 12 chủ đề · nêu 2 điểm cả 3 nguồn bỏ sót (nhóm chung khung, luật chọn holdout / k-fold) · phương án tốt nhất + kế hoạch EXP-010 · 4 việc Andy quyết |
| v0.1 | 2026-10-29 | Tạo (Andy tin #103): chép nguyên byte 3 bản + bảng đối chiếu |
