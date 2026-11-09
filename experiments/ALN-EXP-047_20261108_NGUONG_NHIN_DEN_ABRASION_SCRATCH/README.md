# ALN-EXP-047 — Visual Defect Ontology v0: dấu hiệu nhìn thấy ↔ nghĩa nhãn (chấm đen / mốc · abrasion nhẹ · scratch nhỏ) + nhánh D crushed nhẹ ↔ long scratch
ID: ALN-EXP-047 | Version: v0.8 | Status: APPROVED tới v0.7 (QĐ 189, [nguồn](../../docs/records/source/20261108_andy_aln_qd189_duyet_exp047_v07.md); v0.7 N5 FAIL) — **§2c v0.8 DRAFT** (QĐ 190, [nguồn](../../docs/records/source/20261108_andy_aln_qd190_exp047_v08_draft_abc.md)) chưa code / GPU, chờ Andy duyệt | Date: 2026-11-08
Truy vết: SRS-CS-004 · SRS-S1-004 · QĐ 170 (EXP-045 §4.2 mục 4) · QĐ 173 (ngưỡng theo mắt người + đo mức máy) · QĐ 174 / 175 (Class Card [ALN-REF-017](../../docs/records/references/ALN-REF-017_20261108_CLASS_CARD_LINEVUE_V0.md) v0.2) · QĐ 177 / 180 ([ALN-REF-016](../../docs/records/references/ALN-REF-016_20261107_PROTOCOL_VE_BOX_LINEVUE_V1.md) v1.4) · **QĐ 181** (khung v0.6 — [nguồn](../../docs/records/source/20261108_andy_aln_qd181_exp047_visual_defect_ontology.md)) · tư vấn [ALN-CONS-062](../../docs/records/consultations/ALN-CONS-062_20261108_CONSULTATION_REPORT_GPT_EXP047_NGUONG_NHIN.md) · [CONS-059](../../docs/records/consultations/ALN-CONS-059_20261108_CONSULTATION_REPORT_TONG_HOP_EXP046B_046C.md) Q14 / Q20–Q23 · [EXP-045](../ALN-EXP-045_20261107_F1_NGUYEN_NHAN_FP_FN_AUDIT/README.md) §4.1 | Bước pipeline: 8 (Good enough? — chuẩn vẽ thước) · nối B1 chuẩn lớp (ALN-195)
Owner: Andy Phan | Author: Claude | Chạy: `python scripts/run_exp.py ALN-EXP-047 -- python experiments/ALN-EXP-047_20261108_NGUONG_NHIN_DEN_ABRASION_SCRATCH/ng.py --buoc <kiem_ke|do|trang|anh_xa|chon|nhanh_d|do_may|kiem_q4>` | Phần nặng: `runs/ALN-EXP-047/` (ngoài git)
Dự án: AutoLine (project_id: autoline) | Train gộp nguồn? KHÔNG — không train | Chỉ số chính theo E10 (§13.1): **bảng ánh xạ dấu hiệu → nghĩa nhãn** (tỉ lệ theo video) + **độ chính xác cân bằng (BA) nested giữ-lại-1-video** cho nhánh đủ dữ liệu
Stage: 0
Backlog: **ALN-215** (con của ALN-195) · 0 USD · không GPU · không gọi GPT · **chưa code `ng.py` tới khi v0.6 được cross-check** (QĐ 181) · giờ Andy: 1 lượt gán (ước sau `kiem_ke`, ghi V3)

## 1. Mục tiêu
**Vai trò:** không chặn vẽ lại pilot ALN-197 (QĐ 174) — chạy song song. Kết quả → Class Card REF-017 (ảnh mẫu + số nếu đạt) · cờ cảnh báo ALN-209 · chuẩn lớp v1 ALN-195.

**Vì sao đổi khung (QĐ 181, CONS-062 #16 / điểm 5):** v0.5 trộn 2 tầng — "chấm đen" là **dấu hiệu nhìn thấy**, còn "mốc / bụi / deposit" là **nghĩa nhãn** (bụi / mốc = nhóm D không vẽ · deposit = nhóm A lớp lỗi — REF-017 §3.1). Một ngưỡng tương phản không tách được 2 nghĩa của cùng một dấu hiệu tối. v0.6 tách:
| Tầng | Là gì | Ai quyết |
|---|---|---|
| **T1 — dấu hiệu nhìn thấy** (visual primitive) | hình dạng / sáng tối đo được trên ảnh xám (§2.1) | **máy đo** |
| **T2 — nghĩa nhãn** | nhóm Class Card: **A** lớp lỗi · **B** lỗi khi qua ngưỡng · **C** tình trạng bề mặt · **D** không vẽ · **`bat_dinh`** | **người** (QĐ 173) |

**Câu hỏi:**
1. Mỗi dấu hiệu T1 rơi vào nghĩa T2 nào, bao nhiêu % (theo video)? Dấu hiệu nào **một nghĩa** (máy gắn cờ được) · dấu hiệu nào **nhiều nghĩa** (bắt buộc người xem / cần thêm đặc trưng)?
2. Với 3 nhóm — **(a) chấm đen / mốc** · **(b) abrasion nhẹ** · **(c) scratch nhỏ** — số đo T1 có tách được người gọi "lỗi" với "không lỗi" không? **2 số (dài theo sợi + tương phản) có đủ không**, hay cần thêm đặc trưng hình thái?
3. **Nhánh D** (riêng — bài phân lớp, không phải ngưỡng có / không lỗi): crushed nhẹ ↔ long scratch có tín hiệu hình học nào tách được không?

**Nguyên tắc (QĐ 173 / 181):** ngưỡng = **định nghĩa nhãn theo mắt người**; số X / Y (nếu có) chỉ **tóm lại người vạch ranh giới ở đâu** — dùng cho ảnh mẫu Class Card + **cờ** cho box máy; **không** dùng để xoá box hay đổi nhãn · **`bat_dinh` chỉ người gán**; luật số chỉ gắn cờ **`near_threshold`** (sát ngưỡng — người xem) · khả năng máy (`do_may`) đo **riêng**, không định nghĩa lại lỗi · chỉ ra ngưỡng số cho nhóm **đủ dữ liệu + validation**; không ép mọi nhóm có X / Y.

**Phạm vi (QĐ 181):** 3 nhóm (a)(b)(c) + nhánh D. **Không** mở rộng ontology cho mọi loại lỗi ở v0.6 · không đặt ngưỡng welded / bent (welded không bị ngưỡng nhìn loại) · không gán lớp chi tiết gouge / nick (ALN-195) · không đổi detector / pipeline / ngưỡng / gold / split đã khoá.

## 2. Kế hoạch + tiêu chí đạt (chốt TRƯỚC khi chạy — không sửa sau)
### 2.1 Ontology v0 — giả thuyết ban đầu (V3, chưa đo — thí nghiệm này kiểm)
| Dấu hiệu T1 | Mô tả đo được | Nghĩa T2 có thể (giả thuyết) | Đặc trưng phân biệt nghĩa (giả thuyết) |
|---|---|---|---|
| **S1 chấm tối rời** | đốm tối, tỉ lệ dài / rộng thấp, không hướng | D bụi / mốc (N01) · A deposit · C rỗ | có / không **mép sáng**, **khối / mép rõ** (deposit) vs chỉ tối (bụi) — REF-017 §3.2 · REF-016 §3.2 N01 |
| **S2 vệt tối có hướng** | đốm tối dài, hướng theo / xiên sợi | A scratch · D khe bụi (N03) · B scratch nhẹ | vị trí so **khe sợi** (khe: song song, nằm giữa 2 sợi) · **cặp sáng–tối** (rãnh) · **liên tục** |
| **S3 mảng sáng** | vùng sáng rộng, mép lan | A abrasion · B mòn nhẹ · C discoloration | **diện tích theo sợi²** · tương phản sáng · độ sắc mép thấp |
| **S4 vệt sáng mảnh** | sáng hẹp, dài | D mép sáng sợi / phản xạ (N02) · A scratch (mép sáng của rãnh) | vị trí so **mép sợi** · có tối đi kèm |
| **S5 cặp sáng–tối song song** | 2 dải sáng + tối sát nhau | A scratch | độ dài · liên tục |
| **S6 biến dạng mép sợi** | bề rộng sợi cục bộ đổi, mép lệch | A crushed | nhánh D (§2.7) |
| **S7 nền nhám / rỗ** | nhiều đốm nhỏ khắp vùng | C oxy hoá / rỗ · C thô | phủ diện rộng (cấp ảnh) — **không** tự động hoá (REF-017 §3.1) |
Bảng chỉ là **giả thuyết khởi đầu** để thiết kế số đo; kết quả §4 thay bằng tỉ lệ đo được. Thêm / bỏ dấu hiệu → phiên bản mới.

### 2.2 Dữ liệu nhãn — kiểm kê đã biết (V0, nhãn EXP-045 sau sửa ghi chú) + định nghĩa dương / âm
| Nhóm | lỗi | không lỗi | bất định | số video | **Dương** (nghĩa T2) | **Âm** (nghĩa T2) |
|---|---|---|---|---|---|---|
| (a) chấm đen / mốc (`mold` · `den_chua_dinh_nghia` · `khe_bui` · `vet_doc_bien` · N01) | 8 | 23 | 2 | 13 | Andy gọi lỗi — **phải ghi nghĩa** (deposit A · khác) ở lượt gán | bụi / mốc / khe bụi / vệt biên (D) |
| (b) abrasion nhẹ (`abrasion_nhe` · `abrasion` · `phan_sang`) | 4 | 7 | 0 | 8 | abrasion (A) hoặc mòn qua ngưỡng (B) | vệt sáng nhẹ dưới ngưỡng · mép sáng · phản xạ (D) |
| (c) scratch nhỏ (`nho_duoi_nguong`) | **0** | 14 | 2 | 11 | scratch qua ngưỡng người (B) | dưới ngưỡng (D) |
- **Báo phân tầng (CONS-062 #16):** nhóm (a) báo **theo từng thẻ nguồn** (`mold` / `den_chua_dinh_nghia` / `khe_bui` / `vet_doc_bien` / N01) — không gộp thành 1 kết luận nếu các thẻ khác nghĩa.
- **`nho_duoi_nguong` = nguồn âm cũ** (Andy ghi "dưới ngưỡng" khi chưa có ngưỡng): đánh dấu `nguon_am_cu`, báo riêng; **không** là âm duy nhất để học ngưỡng (CONS-062 #12).
- **Scratch nhỏ (c) = INCONCLUSIVE (QĐ 181 Q2)** tới khi có dương từ **thước pilot vẽ lại theo Class Card** (ALN-197): **không** tạo dương từ box gần ngưỡng · **không** lượt gán riêng. Sau ALN-197 vẫn thiếu → giữ INCONCLUSIVE, **không** phát hành ngưỡng scratch nhỏ. 702 box Andy (RPT-030) **chỉ kiểm** ở `kiem_ke` (đếm theo `dai_soi` + video sau `leak_guard`) — nhãn RPT-030 là tên lớp, không có thông tin "nhỏ".
- `bat_dinh` không bao giờ coi là âm.

### 2.3 Chia tập + nested theo video (CONS-062 #13 / #14, điểm 4)
- **Dev:** ô / box trên ảnh **pilot** (bỏ P17 / P19) · **L01** · ảnh kho chưa nhãn thuộc video được train (`leak_guard.preflight('train', …)`) — **không** E3 / Q4 / `_09` / `_14`. Mẫu bổ sung chọn **ngoài 23 ảnh pilot** đang vẽ lại.
- **Đơn vị video** = `video_id` từ khoá chia `projects/autoline/split/linevue/` (QĐ 153; `old_video_N` = `old_old_video_N`).
- **Chọn mẫu bổ sung KHÔNG dùng nhãn:** box máy / GPT trên ảnh dev → lưới phân vị (`dai_soi` × `tuong_phan`) **phủ đủ dải** (không chỉ quanh ranh giới) → rút đều theo video, seed 0. Không nhìn nhãn ⇒ không rò.
- **Mọi bước nhìn nhãn chạy TRONG từng fold:** chuẩn hoá (nếu có) · chọn X / Y · fit logistic · chọn ngưỡng cờ `near_threshold`. Video giữ lại chỉ chấm cuối fold.
- **Q4 (ô EXP-045 nhóm C / E):** holdout cuối, đọc **1 lần** sau khi khoá — mô tả.

### 2.4 Số đo T1 — 1 bộ chung (hàm thuần, test trước) — vùng đo theo QĐ 181 Q1
**Tìm đốm:** trong box ∩ mask dải cáp, kênh xám: điểm lệch nền > **k MAD** (k = 3, **chọn tay** — báo thêm k = 2,5 / 4 làm độ nhạy), cùng chiều tối / sáng của dấu hiệu → **đốm lớn nhất** + tâm. Box máy **chỉ để tìm**.
**Cửa sổ đo:** hình chữ nhật **cố định theo bề rộng sợi** (`w_soi` theo cáp A 69 · B 56 · C 44 px, EXP-044), trục theo **trục sợi θ** (`be_rong_soi.goc_soi`), đặt tại **tâm đốm**; cỡ **1 × 1 sợi** (giả thuyết, chọn tay — báo thêm 0,5 / 2 sợi làm độ nhạy, **không** chọn theo nhãn). **Nền** = vành 0,5 sợi ngoài cửa sổ ∩ mask, **loại** điểm ngoài cáp + đốm khác > k MAD; vành chạm mép mask → lấy nền **cùng phía biên**. Nền < 50 điểm (chọn tay) hoặc không tìm được đốm / θ / sợi → **`khong_do_duoc` + lý do**, loại khỏi mẫu số (QĐ 181 Q1).
**MAD = MAD thô** (không nhân 1,4826) — ghi rõ (CONS-062 #8).
| Đặc trưng | Định nghĩa | Dùng cho |
|---|---|---|
| `tuong_phan` | (trung vị **điểm đốm trong cửa sổ** − trung vị nền) / MAD nền, có dấu (tối < 0, sáng > 0) — **thay** phân vị 5 / 95 % trong box (CONS-062 #3) | (a)(b)(c) |
| `dai_soi` · `rong_soi` | đốm chiếu lên trục sợi θ / vuông góc ÷ `w_soi` | (a)(c) · tỉ lệ dài / rộng |
| `dien_tich_soi2` | diện tích đốm ÷ `w_soi`² | (b) mảng |
| `huong_so_soi` | góc trục chính đốm so θ | S1 / S2 |
| `do_lien_tuc` | tỉ lệ chiều dài đốm có điểm lệch liên tục dọc trục sợi | S2 / S5 |
| `do_sac_mep` | trung vị độ lớn gradient trên viền đốm ÷ MAD nền | S1 deposit / S3 abrasion |
| `co_mep_sang` | có dải sáng > k MAD sát đốm tối (trong 0,25 sợi) — có / không | S1 · S2 · S5 |
| `vi_tri_khe` | khoảng cách trục đốm tới **khe sợi** gần nhất ÷ `w_soi` (khe từ `do_soi`) | S2 khe bụi |
| `khoang_cach_bien` | tâm đốm tới mép dải cáp gần nhất ÷ `w_soi` — **số liên tục**, không dải 0,5 sợi (REF-017 v0.2 §1.6) | báo phân tầng |
**Phân tầng khi báo:** khoảng cách biên (chia khoảng **sau** khi xem phân bố) · cáp A / B / C · điều kiện bề mặt (thẻ `ca_anh` người gán).

### 2.5 Bước
1. **`kiem_ke`** — đếm ô / box mỗi nhóm × nhãn × nguồn × video **sau `leak_guard`** (sha danh sách) · kiểm 702 box RPT-030 (đếm theo `dai_soi`, video) · **provenance dự đoán cho `do_may`**: mỗi nguồn RF / GPT ghi model / config / seed / train trên ảnh nào — L01 không xác minh được out-of-fold → **loại L01 khỏi `do_may`** (CONS-062 #21) · **kiểm khả thi N1** (số video có dương / âm mỗi nhóm) **trước** khi xin Andy gán — không khả thi → báo Andy trước.
2. **`do`** — tính §2.4 cho mọi ô / box.
3. **`trang`** — chọn mẫu bổ sung theo §2.3 (không nhãn, lưới phủ dải, đều theo video, ngoài pilot; tối đa **60 ô** cho (a)(b), chọn tay) → **1 lượt gán có kiểm soát** (QĐ 181): ảnh cắt + khung cửa sổ đo + 4 góc xám · Andy chọn **nghĩa T2** (A + lớp · B · C · D · `bat_dinh`) — mù nguồn, mù số đo. Nhãn + số đo lưu cùng lượt.
4. **`anh_xa`** — bảng **T1 × T2**: mỗi dấu hiệu (gán theo luật hình dạng §2.1, không nhìn nhãn) × nghĩa người gán → tỉ lệ + KTC 95 % bootstrap theo video. Dấu hiệu **một nghĩa** = ≥ **0,8** mẫu cùng 1 nghĩa và cận dưới KTC ≥ **0,6** (chọn tay) · còn lại = **nhiều nghĩa**.
5. **`chon`** (nhánh (a)(b), nested §2.3) — **giả thuyết luật chữ nhật** `dai_soi ≥ X ∧ |tuong_phan| ≥ Y` ((b) dùng `dien_tich_soi2` thay `dai_soi`) — **không phải chân lý**, chỉ là giả thuyết kiểm với nhãn Andy (CONS-062 #24) · so **trong cùng fold**: (i) luật chữ nhật · (ii) logistic 2 biến · (iii) logistic 2 biến **+ đặc trưng mô tả đúng nhóm** ((a) `do_sac_mep` · `co_mep_sang` · tỉ lệ dài / rộng; (b) `do_sac_mep` · `khoang_cach_bien`) → **(iii) hơn (i) ≥ 0,05 BA** ⇒ ghi **"2 số không đủ cho nhóm này"** (điểm 2 Andy) · (ii) chỉ thay (i) khi hơn ≥ 0,05 BA · cờ **`near_threshold`** = vùng quanh X / Y chứa 20 % mẫu gần ranh giới nhất trong fold (chọn tay) — **cờ, không phải nhãn**.
6. **`nhanh_d`** — §2.7.
7. **`do_may`** (QĐ 173) — trên ô người gán **lỗi** (dev, không L01 nếu §1 loại): máy có box biểu diễn vết không, mức **thô** (RF / GPT đã lưu, trước gate / top 7 / U2) và **cuối** (pipeline hiện hành) — ghép 1–1 IoU 0,3 + ghép tâm (như EXP-046) · recall theo bậc `dai_soi` × `tuong_phan` (tử / mẫu số + KTC video) · **không tuyên bố mức ổn định ở bậc < 10 vết** · mô tả, không đổi định nghĩa.
8. **`kiem_q4`** — áp luật đã khoá lên ô Q4 **1 lần**, mô tả.
9. **Đầu ra:** bảng ontology đo được (thay §2.1) · Class Card: mỗi nhóm ĐẠT → X / Y (sợi + pixel theo cáp) + 3 ảnh trên / 3 dưới ngưỡng + ảnh vùng `near_threshold` · nhóm không đạt → **chỉ ảnh mẫu + mô tả dấu hiệu** · đề xuất REF-017 / REF-016 §3.2b (cần QĐ). **20 / 20 = cỡ vòng phát triển**, không đại diện tỉ lệ thực.

### 2.6 Tiêu chí (chốt trước; mức số đều **chọn tay**)
| ID | Tiêu chí | Ngưỡng | Đơn vị |
|---|---|---|---|
| N1 | Đủ mẫu | mỗi nhóm ≥ 20 dương **và** ≥ 20 âm, ≥ 5 video có dương **và** ≥ 5 video có âm (sau `trang`); thiếu → INCONCLUSIVE | ô |
| N2 | Tách được | BA nested giữ-lại-1-video ≥ **0,75** | ô |
| N3 | Ổn định | cận dưới KTC 95 % (bootstrap video) ≥ **0,60**; X / Y giữa các fold lệch ≤ 1 bậc lưới ở ≥ 2 / 3 fold | — |
| N4 | Phủ (coverage) | báo: số ô rõ · số `near_threshold` · số `bat_dinh` (người) · số `khong_do_duoc` + **sensitivity · specificity · BA** — BA chỉ hợp lệ khi `near_threshold` ≤ **30 %** mẫu (chống "đẩy ca khó ra để BA đẹp") | ô |
| N5 | Đo ổn định | test (8)(9) qua: số đo không đổi > 10 % khi co / giãn box ± 50 % và khi vết chiếm 1–10 % box (ảnh tổng hợp) | — |
| N6 | Kiểm Q4 | báo BA, không sửa X / Y | ô |
| N7 | Nhất quán người | T5 (EXP-045 gán lặp) có ô trùng → báo đồng thuận | ô |
| O1 | Ánh xạ | mỗi dấu hiệu: một nghĩa / nhiều nghĩa theo §2.5 bước 4 | dấu hiệu |
Kết luận **theo từng nhóm**: **ĐẠT** = N1 + N2 + N3 + N4 + N5 · **DÙNG CÓ CỜ** = N1 + N5 đạt, BA 0,65–0,75 hoặc N3 không đạt → số + vùng `near_threshold` rộng hơn · **INCONCLUSIVE** = N1 hoặc N5 không đạt, hoặc BA < 0,65 → chỉ ảnh mẫu, không số. **Scratch nhỏ (c): INCONCLUSIVE cho tới ALN-197** (Q2). Báo theo video: số video có dương / âm · mẫu / video · BA khi bỏ từng video · KTC ít cụm ghi "yếu".

### 2.7 Nhánh D — crushed nhẹ ↔ long scratch (bài phân lớp riêng, mô tả)
- **Dữ liệu (V0, `runs/ALN-176/ket_qua.json`):** box người sau ALN-176 — pilot (crushed 12 · long scratch 21) + L01 (6 · 27) = **18 / 48**; E3 (2 / 24) **không dùng** (gold).
- **Đặc trưng (hình học, không dùng 2 số chính):** trục sợi θ → lát cắt vuông góc trục sợi mỗi 0,25 sợi dọc box → bề rộng sợi từng lát (`do_soi`) → **biến thiên bề rộng cục bộ** so 2 đoạn lân cận ngoài box (÷ `w_soi`) · **lệch mép sợi** (độ lệch vị trí mép so đường thẳng) · **độ rõ rãnh giữa sợi** (tương phản rãnh trong ÷ ngoài box) · tương phản sáng–tối 2 bên.
- **Báo:** phân bố từng đặc trưng crushed vs scratch · AUC từng đặc trưng + KTC bootstrap theo video · ca chồng lấn → ảnh mẫu Class Card crushed / long scratch + ca dễ nhầm.
- **Tiêu chí (mô tả):** đặc trưng có cận dưới KTC AUC > 0,5 → "có tín hiệu" · không có → "ảnh 2D không tách được — giữ luật người: crushed chỉ khi thấy sợi biến dạng (REF-017)". **Không** chốt luật phân lớp (18 crushed chỉ đủ thăm dò). Giới hạn: crushed còn lại sau QĐ 138 có thể là ca rõ nhất.

**Kiểm theo bài học LVL (ALN-REF-008 §11c.7 · AIMS E11):**
| Ô | Điền |
|---|---|
| Đơn vị đếm + luật vết nhỏ (BH-M1) | ô / box; không bỏ vết nhỏ (đối tượng đo) · `khong_do_duoc` ghi lý do |
| Cách ghép: tâm 1–1 + chỉ số E10 (BH-M2) | chỉ ở `do_may` (IoU 0,3 + ghép tâm, như EXP-046); phần còn lại phân loại từng ô theo nhãn Andy |
| IoU + lý do theo cỡ box chuẩn (BH-M3) | cỡ theo **bề rộng sợi** (A 69 · B 56 · C 44 px) |
| Nguồn gốc thước (BH-M4) | nhãn Andy EXP-045 (1 người) · nhãn lớp RPT-030 (chỉ kiểm) · lượt gán `trang` (Andy, mù nguồn) · thước pilot vẽ lại ALN-197 (scratch nhỏ) |
| Luật kết luận 3 trạng thái + KTC (BH-M5) | §2.6, theo từng nhóm |
| Chọn cấu hình trên tập nào; test đọc mấy lần (BH-M7 / M8) | **nested** trên dev; Q4 đọc **1 lần** |
| Giao nhau train ↔ kiểm theo video + vết (BH-D3 / M9) | `leak_guard`; chọn mẫu bổ sung không nhãn; provenance `do_may` |
| GPU dài (BH-P3) | không GPU |
| Số trích từ EXP khác (BH-R8, E14) | EXP-045 `ket_qua.json` + CSV `_sua1` · EXP-044 `soi_px.json` · RPT-030 CSV · ALN-176 `ket_qua.json` |

**Giới hạn biết trước:** 1 người gán → v0, xem lại khi có T5 + người thứ hai · số đo ảnh xám có thể không đủ cho ranh giới người (deposit ↔ bụi) — INCONCLUSIVE là kết quả đúng · tương phản phụ thuộc phơi sáng / cáp → báo theo cáp · mọi mức số §2.4 / §2.6 là **giả thuyết chọn tay**, không phải chuẩn đã xác nhận.

## 2b. v0.7 — đổi phương pháp đo (QĐ 186 / 187 / 188) — **APPROVED QĐ 189**
**Nguyên tắc (QĐ 188 — Andy "máy phải hỗ trợ. tôi chỉ verify và quyết định"):** *The machine measures and presents evidence; the human makes the final defect decision. Human annotation is not a substitute for unreliable machine measurement.* — Máy đo và đưa bằng chứng; người quyết định cuối. Nhãn người **không** thay cho phép đo máy chưa tin được: phép đo trượt N5 → **sửa thuật toán**, không chuyển việc đo sang người.
| Việc | Máy | Người |
|---|---|---|
| Vị trí nghi ngờ | box ứng viên (RF / GPT / đốm tự tìm) | xem |
| Vùng đo | tự tìm đốm trong cửa sổ cố định theo sợi (§2.4b); không chắc → **cờ**, không thay đốm im lặng | chỉnh tâm **chỉ khi** máy báo sai / không chắc |
| Đo dài · diện tích · tương phản | tự đo + chất lượng đo (cờ một đốm rõ / nhiều đốm / sát biên / neo xa) + độ ổn định (N5) | **không đo** |
| So sánh | hiện số đo cạnh mẫu lỗi / không lỗi đã xác nhận (Class Card) | đánh giá bằng chứng |
| Đề xuất | lỗi / không lỗi / không chắc — hoặc **xếp hạng** khi chưa có ngưỡng | xác nhận / sửa (3 trạng thái) |
| Học | lưu quyết định người làm dữ liệu cho bản sau | không gán lại dữ liệu cũ |
**Đầu ra không bắt buộc là ngưỡng:** đặc trưng chưa đủ tách → máy vẫn **xếp hạng ứng viên + hiển thị bằng chứng + mức không chắc** (dùng cho ALN-209 cảnh báo / Stage 1 duyệt nháp); X / Y chỉ khi ĐẠT §2.6.
**Hai loại lượt người (để không lẫn):** (i) **lượt đánh giá máy** (58 ô trang QĐ 185): người chấm **mù** bằng chứng máy, vì nhãn này dùng để **đo xem máy đúng không** — thấy đề xuất máy thì nhãn bị kéo theo máy, không đánh giá được · (ii) **lượt vận hành** (sau khi máy đạt): người xem crop + overlay + số đo + đề xuất máy rồi xác nhận / sửa. Cả hai: người chỉ **quyết định**, không đo.

**Vì sao:** §4.3 — phép đo v0.6 phụ thuộc box (đốm tìm trong box ∩ mask, nền tìm đốm lấy từ vành box) → N5 không đạt trên dữ liệu thật. v0.7 thay **cách tìm đốm + nền**; giữ nguyên định nghĩa đặc trưng §2.4 (tương phản trên cửa sổ đo, dài / rộng theo trục sợi, diện tích theo sợi², …), giữ phạm vi + dữ liệu (QĐ 187 mục 4). Số v0.6 (§4.1) **không** dùng làm kết quả thay thế.

### 2.4b Phép đo độc lập box (định nghĩa — mọi tham số **chọn tay**, cố định, không chỉnh theo kết quả)
| Bước | Định nghĩa v0.7 | Khác v0.6 |
|---|---|---|
| 1. Điểm neo | **P0 = tâm box** (box chỉ cho vị trí ban đầu) | v0.6: box là vùng tìm đốm |
| 2. Cửa sổ tìm | hình vuông **2 × 2 sợi** theo trục sợi θ, tâm P0 — **cỡ không phụ thuộc box** | — |
| 3. Nền tìm | vành **0,5 sợi** ngoài cửa sổ tìm ∩ dải cáp, loại đốm khác ≥ 10 px → trung vị + MAD thô | v0.6: vành quanh box |
| 4. Chọn đốm | các thành phần liên thông lệch > **3 MAD** (đúng chiều nhóm) trong cửa sổ tìm ∩ dải cáp, ≥ 10 px → chọn đốm **gần P0 nhất** (khoảng cách tâm–P0); **luôn ghi** `n_dot_cua_so` (số đốm), `dot_lon_nhat_khac` (đốm lớn nhất ≠ đốm chọn → cờ), `kc_neo_soi` (khoảng cách tâm đốm–P0, sợi; > 0,5 sợi → cờ `neo_xa`) — **không thay đốm im lặng** | v0.6: đốm lớn nhất trong box |
| 5. Mở rộng đốm | từ đốm chọn, lan theo liên thông các điểm lệch > 3 MAD (cùng chiều, cùng nền bước 3) **ra ngoài box và ngoài cửa sổ tìm**, giới hạn **trong dải cáp** và trong bán kính **6 sợi** quanh P0; chạm giới hạn 6 sợi → cờ `cham_gioi_han` | v0.6: đốm bị box cắt |
| 6. Cửa sổ đo + nền đo | như §2.4: **1 × 1 sợi** theo θ tại tâm đốm (sau mở rộng), nền = vành 0,5 sợi ∩ dải cáp, loại đốm khác — **không** dùng vành box | giữ |
| 7. Chạm biên dải cáp | tỉ lệ cửa sổ đo nằm trong dải cáp < 50 % → cờ `cham_bien` (vẫn đo bằng điểm trong dải cáp); nền < 50 điểm → `khong_do_duoc: it_nen` | thêm cờ |
| 8. Không đo được | không đốm trong cửa sổ tìm → `khong_dot` · MAD = 0 → `mad_0` · không θ / sợi → như §2.4; **không** lấy đốm khác bù | giữ |
Đặc trưng đo trên đốm sau bước 5 + cửa sổ bước 6, cùng định nghĩa §2.4. `do_lien_tuc` giữ định nghĩa đã duyệt, ghi "chưa có khả năng phân biệt" (QĐ 185).

### 2.6b Cổng N5 — viết TRƯỚC khi chạy (QĐ 187 mục 2); FAIL → **dừng** phân tích đặc trưng
Chạy trên mọi ô dev đo được bằng v0.7 (W0 = box gốc):
| Phần | Nhiễu box | PASS khi (mỗi đặc trưng: tương phản · dài · diện tích) |
|---|---|---|
| **N5a cỡ** | co / giãn × 0,5 · 0,75 · 1,25 · 1,5, **giữ nguyên tâm đốm** (QĐ 187) | ở **mọi** mức: ≥ **90 %** ô hợp lệ đổi ≤ 10 % so W0 |
| **N5b neo** | dời box ± 0,25 sợi (4 hướng), giữ cỡ — kiểm điểm neo P0 | ở **mọi** hướng: ≥ **80 %** ô hợp lệ đổi ≤ 10 % |
| Hợp lệ | — | ô `khong_do_duoc` ở mức nhiễu ≤ **10 %** số ô W0 |
**Báo kèm (không làm cổng):** số ô hợp lệ từng mức · tỉ lệ ô đổi > 10 % · trung vị thay đổi · tương quan Spearman cạnh box ↔ dài / diện tích — **không làm cổng** vì vết thật to thì người / máy cũng vẽ box to (tương quan có thật, không phải lỗi đo); chỉ báo để so v0.6 (ρ 0,60 / 0,55). Mức 90 % / 80 % / 10 % = **chọn tay**. N5a qua gần như theo cấu trúc (box chỉ còn vai trò neo), nên **N5b là phần kiểm thật**. N5 FAIL → ghi §4, dừng, đề xuất sửa (phiên bản mới + Andy duyệt); không quay lại số v0.6.

### 2.5b M0–M4 — đơn biến trước (thay bước `chon` §2.5 bước 5 khi duyệt; chỉ chạy nếu N5 PASS và nhóm có dữ liệu)
**Giả thuyết + hướng ngưỡng khoá trước:**
| Nhóm | Mã | Đặc trưng | Giả thuyết (hướng) |
|---|---|---|---|
| (a) đen / mốc | **M0** | tương phản (tối) | lỗi ⇔ tương phản ≤ −Y (tối hơn) — giả thuyết ban đầu, v0.6 gợi ý **ngược** |
| | **M1** | dài theo sợi | lỗi ⇔ dài ≥ X |
| | M1b | diện tích (sợi²) | lỗi ⇔ diện tích ≥ A |
| | M2 | dài + tương phản (luật chữ nhật) | đa biến — **chỉ sau** đơn biến |
| | M3 | dài + tương phản + diện tích (logistic) | đa biến — **chỉ sau** đơn biến |
| (b) abrasion nhẹ | **M0** | tương phản (sáng) | lỗi ⇔ tương phản ≥ Y |
| | **M1** | dài theo sợi | lỗi ⇔ dài ≥ X |
| | **M2** | diện tích (sợi²) | lỗi ⇔ diện tích ≥ A |
| | M3 | dài + diện tích | đa biến — chỉ sau |
| | M4 | dài + diện tích + tương phản | đa biến — chỉ sau |
| (c) scratch nhỏ | — | — | **chờ dương ALN-197** (QĐ 181 Q2) |
**Cách chọn ngưỡng (đơn biến):** nested giữ-lại-1-video (§2.3) — trong mỗi fold, ngưỡng = điểm trên lưới phân vị của các video train tối đa BA, theo **hướng khoá ở bảng** (không lật hướng sau khi xem). **Báo mỗi mô hình:** AUC (hướng khoá) + KTC 95 % bootstrap theo video · BA nested · sensitivity · specificity · **theo từng video** (n, BA khi bỏ video đó) · **độ phủ** = ô đo được / ô đã gán · số `bat_dinh` (người) **riêng**, không vào âm · số `khong_do_duoc` theo lý do · cờ `neo_xa` / `cham_bien` / `cham_gioi_han` / `dot_lon_nhat_khac`.
**Cổng sang đa biến:** chỉ khi nhóm đạt N1 (§2.6) **và** ≥ 1 mô hình đơn biến có cận dưới KTC AUC > 0,5 · đa biến so cùng nested, chỉ thay đơn biến tốt nhất khi BA hơn ≥ 0,05 (§2.5 cũ). Kết luận nhóm theo §2.6 (ĐẠT / DÙNG CÓ CỜ / INCONCLUSIVE); X / Y vào Class Card **chỉ khi ĐẠT**.

**Test thêm (viết trước khi code v0.7, đỏ trước):** (20) co / giãn box giữ neo → số đo y hệt (theo cấu trúc) · (21) dời neo ± 0,25 sợi trên vết tổng hợp → đổi ≤ 10 % · (22) vết dài 4 sợi, box chỉ phủ 1 sợi → dài đo được ≈ 4 sợi (mở rộng ra ngoài box) · (23) mở rộng không vượt mask · (24) 2 đốm trong cửa sổ tìm → chọn đốm gần P0, cờ `dot_lon_nhat_khac` khi đốm lớn hơn ở xa · (25) cửa sổ chạm biên → cờ `cham_bien` · (26) M0–M4: hướng ngưỡng khoá, ngưỡng chọn chỉ trên video train của fold · (27) `bat_dinh` không vào âm.
**Code (khi Andy duyệt):** hàm mới `do_o_v07` đặt cạnh `do_o` (v0.6 giữ để truy vết, không xoá) · bước `do --phien v07` · `on_dinh --phien v07` (N5a + N5b) · `don_bien` (M0–M2, sau N5 PASS + nhãn 58 ô).

## 2c. v0.8 DRAFT — so sánh 3 hướng tách vùng vết A / B / C (QĐ 190) — **chưa code, chưa GPU; chờ Andy duyệt**
**Vì sao:** §4.4 — v0.7 bỏ được phụ thuộc cỡ box (ρ 0,08) nhưng **chọn sai / không ổn định vùng đốm** (N5b; 38 / 49 ô có đốm lớn hơn khác; 7 ô lan tới giới hạn). Hai lỗi khác loại: phụ thuộc cỡ box (đã xử lý) ≠ xác định đúng vùng (chưa). v0.7 **giữ** làm baseline thất bại có giá trị chẩn đoán; không chạy M0–M4 trên v0.7, không dùng số v0.6.
**Nguyên tắc (QĐ 188 / 190):** máy tự tìm vùng nghi ngờ, tự đo, đưa bằng chứng; người chỉ sửa khi máy không chắc + quyết định cuối; **không** biến người thành công cụ tách vùng thủ công.

### 2c.1 Ba nhánh (mọi tham số **chọn tay, cố định trước**; đổi = biến thể mới)
| Nhánh | Tách vùng vết | Vai trò | Bằng chứng / rủi ro biết trước |
|---|---|---|---|
| **A** | **SAM 3** nhắc theo box ứng viên + **điểm dương** (neo P0, như prompt P2 FID-008 / `mask_obb`) trên ô cắt phóng (chế độ C FID-008); chọn mask điểm cao nhất; đặc trưng đo trên mask (cùng định nghĩa §2.4; tương phản ở cửa sổ 1 × 1 sợi tại tâm mask, nền vành cửa sổ) | **chính** | EXP-030 b1 (V1): mask SAM 3 hay **phủ cả dải sợi** thay vì vệt xước; SAM không chứng minh mask là vết cần đo (QĐ 190) → đo "đúng vùng" là bắt buộc. GPU ~0,4 s / box, VRAM ~1,1 GB (EXP-030) |
| **B** | như v0.7 §2.4b **nhưng** làm mượt Gauss **σ = 0,1 sợi** trước khi tách + ngưỡng **4 MAD** (thay 3) — một bộ số duy nhất | baseline đơn giản: cần mô hình tách hay không | rủi ro chỉnh tham số theo kết quả → khoá trước, độ nhạy (σ 0,05 / 0,2 · 3,5 / 5 MAD) **chỉ mô tả** |
| **C** | đo trên **box đã ôm sát vết** (REF-016 v1.4 V9) — điểm ảnh lệch > 3 MAD trong box sát, nền vành 0,5 sợi | **baseline bắt buộc** (human-in-the-loop thực dụng): người kéo box sát, máy đo + đưa bằng chứng | phụ thuộc box **theo thiết kế**: vùng đo = box người đã chỉnh, nên N5 không áp; thay bằng đếm công kéo box |
| (v0.7) | §2.4b | baseline thất bại (chẩn đoán) | §4.4 |

### 2c.2 Tập đánh giá + chuẩn "đúng vùng"
- **Chuẩn vùng vết = box người vẽ ôm sát** trên **thước pilot vẽ lại theo REF-016 v1.4** (ALN-197; V9 ôm sát) — máy đo được, không thêm lượt người riêng. **Chưa có ALN-197 → không kết luận "đúng vùng"**; trước đó chỉ chạy được phần ổn định mô tả.
- **Ứng viên:** box máy (RF / GPT) và đốm ứng viên trên ảnh pilot vẽ lại; dev = video train (`leak_guard`); Q4 chỉ kiểm 1 lần; không E3 / `_09` / `_14`.
- Ghép ứng viên ↔ vết thước: 1–1 IoU 0,3 hoặc tâm (như EXP-046) — ứng viên không ghép vết nào = **ứng viên rác** (đo để tính an toàn, không tính đúng vùng).

### 2c.3 Năm tiêu chí (chốt trước; mức số **chọn tay**)
| # | Tiêu chí | Định nghĩa | Đạt khi |
|---|---|---|---|
| T1 | **Đúng vùng** | trên ứng viên đã ghép vết: vùng máy (mask A / đốm B / vùng C) có **IoU ≥ 0,3** với box người sát **và** tâm vùng nằm trong box người | ≥ **80 %** ô |
| T2 | **Ổn định** | N5a (co / giãn × 0,5…1,5) + N5b (dời neo ± 0,25 sợi) như §2.6b, **chỉ tính trên ô T1 đúng vùng ở W0** (không thưởng ổn định khi đo nhầm đốm — QĐ 190); thêm: vùng sau nhiễu vẫn **cùng vết** (IoU ≥ 0,5 với vùng W0) | N5a ≥ 90 % · N5b ≥ 80 % ô (C: không áp — thay T4) |
| T3 | **Độ phủ** | ô đo được / ô ứng viên đã ghép vết | báo; < 70 % → cờ |
| T4 | **Công người** | thao tác / ô để có vùng đúng: A / B = 0 nếu T1 đúng, 1 (sửa / kéo) nếu sai · C = 1 kéo box nếu box máy chưa sát (IoU box máy ↔ box người < 0,7), 0 nếu đã sát; + thao tác bỏ ứng viên rác | báo; so giữa nhánh |
| T5 | **An toàn** | ô **sai vùng** (T1 sai) mà máy **không gắn cờ không chắc** (A: điểm SAM ≥ 0,5 và không cờ; B: không cờ `dot_lon_nhat_khac` / `neo_xa` / `cham_gioi_han`) | ≤ **5 %** ô |
**Chọn nhánh:** nhánh đạt **T1 + T2 + T5** (C: T1 + T5) với **công người T4 thấp nhất**; hoà (< 0,1 thao tác / ô) → ưu tiên A nếu A đạt (máy làm nhiều hơn), không thì C. Không nhánh nào đạt → báo, giữ C làm workflow (người kéo box, máy đo) và không ra ngưỡng. Sau khi chọn **mới** nối nhãn 58 ô + M0–M4 (§2.5b) trên phép đo nhánh thắng.

### 2c.4 Thứ tự + cổng
1. Andy duyệt v0.8 (§2c) — **trước đó không code, không GPU** (QĐ 190).
2. Code + test (đỏ trước): B (CPU) · A (GPU, dùng `mask_obb` FID-008, không sửa hàm cũ) · C · bộ chấm T1–T5.
3. Chạy **mô tả trước ALN-197** (chỉ T2 / T3 trên 30 ô dev EXP-045; ghi "không có chuẩn vùng") — tuỳ Andy cho chạy.
4. **Kết luận A / B / C chỉ sau ALN-197** (có box người ôm sát).
**Không đổi:** luật 50 % `cham_bien` · phạm vi 3 nhóm · scratch nhỏ chờ ALN-197 · Q4 chỉ kiểm · không train · không đổi pipeline production.
**Test dự kiến:** (28) B ≡ v0.7 khi σ = 0 và k = 3 · (29) B làm mượt không đổi tâm vết tổng hợp · (30) A: hàm chọn mask điểm cao nhất + ánh xạ mask về ảnh gốc (dùng lại test FID-008) · (31) T1: vùng lệch sang đốm bên cạnh → sai vùng dù ổn định · (32) T2 chỉ tính trên ô đúng vùng · (33) T5 đếm sai-không-cờ · (34) C: công = 0 khi box máy đã sát.

## 3. Cách chạy (dữ liệu + thẻ ALN-DS, model, config.yaml, seed)
- **Chưa code** tới khi v0.6 được cross-check (QĐ 181) → rồi Andy duyệt README (QĐ 109).
- **Test trước** `tests/test_nguong_nhin.py` (đỏ trước khi code): (1) đốm tối dài biết trước → `dai_soi`, `tuong_phan` đúng (≤ 5 %) · (2) xoay vết + trục sợi cùng nhau → `dai_soi` gần như không đổi · (3) nền chỉ trong mask · (4) luật X / Y tìm đúng ranh giới trên dữ liệu tổng hợp tách được · (5) dev không chứa E3 / Q4 / `_09` / `_14` · (6) hàm thuần không đọc tệp · (7) đảo thứ tự box / ảnh → cùng kết quả · **(8) co / giãn box ± 50 %** → số đo đổi ≤ 10 % · **(9) vết chiếm 1 / 2 / 5 / 10 % box** → `tuong_phan` đúng xu hướng · **(10) MAD ≈ 0** → không chia 0, ra `khong_do_duoc` · **(11) nền nhiễm** (một vùng tối / sáng khác trong vành) → không đảo dấu · **(12) biên cáp** → nền cùng phía, không lấy ngoài cáp · **(13) nhóm 0 dương** → `chon` dừng, ghi INCONCLUSIVE, không tính trung vị giả · **(14) nested**: video giữ lại không vào chọn X / Y / logistic / `near_threshold` · **(15) chọn mẫu bổ sung không đọc nhãn** · **(16) coverage**: báo đủ rõ / `near_threshold` / `bat_dinh` / `khong_do_duoc` · **(17) phơi sáng**: cùng hình dạng × 0,7 / 1,3 độ sáng → `tuong_phan` (chuẩn hoá MAD) gần như không đổi · **(18) nhánh D**: sợi thẳng tổng hợp → biến thiên bề rộng ≈ 0; sợi ép → > 0 · **(19)** luật **không** bao giờ ghi nhãn `bat_dinh`.
- **Code:** `ng.py` dùng lại `be_rong_soi` (`goc_soi`, `do_soi`, `soi_cho_anh`), mask dải cáp (EXP-019 / Q4 / L01), trang gán EXP-045 (`f1.py _sinh_trang`). Seed 0. Không đổi `configs/stage1_nhap.yaml`.

### Giới hạn gold E3
Không dùng E3 (`CUNG_VIDEO_KHAC_KHUNG` với pilot — QĐ 114 / CA-027).

## 4. Kết quả (số ghi mức V0–V3; hình chèn tại chỗ)
### 4.1 Bước `kiem_ke` + `do` (QĐ 182) — run `024747z-e5ba85` (kiểm kê) · `024756z-c4a16b` (đo); code `ng.py`, test `tests/test_nguong_nhin.py` **17 / 17 xanh** (test (1)(2)(3)(5)(6)(8)(9)(10)(11)(12)(17) + nhóm; (4)(7)(13)–(16)(18)(19) viết cùng bước sau)
**Kiểm kê (V0, `kiem_ke.json`):** 147 ô EXP-045 lượt 1 đã gán · dev **75** (pilot + L01, đều qua `leak_guard`) · Q4 72 (chỉ kiểm). Tổng dev + Q4 **khớp bảng §2.2** (a 8 / 23 / 2 · b 4 / 7 / 0 · c 0 / 14 / 2):
| Nhóm | dev lỗi / không / bất định | video có lỗi · có không lỗi | Q4 lỗi / không / bất định | N1 (≥ 20 / 20, ≥ 5 video) |
|---|---|---|---|---|
| (a) đen / mốc | 6 / 9 / 1 | 4 · 8 | 2 / 14 / 1 | **thiếu** 14 lỗi · 11 không lỗi |
| (b) abrasion nhẹ | 2 / 5 / 0 | 2 · 4 | 2 / 2 / 0 | **thiếu** 18 · 15 |
| (c) scratch nhỏ | **0** / 9 / 2 (9 / 9 không lỗi là `nho_duoi_nguong` — nguồn âm cũ) | 0 · 7 | 0 / 5 / 0 | **thiếu** 20 · 11 → INCONCLUSIVE tới ALN-197 (Q2) |
**RPT-030 (702 box Andy, phần LineVue 438; trạng thái theo khoá chia video + gold + Q4):** dev — long scratch **252** (10 video) · abrasion **24** (6 video) · deposit **25** (7 video) · gouge-nick 51 · welded 30 · không lỗi 5 · khác 5. → nguồn dương có sẵn cho (b) abrasion và nghĩa A "deposit" của (a); long scratch chưa biết cỡ (box GPT) — đo `dai_soi` cần mask dải cáp, ảnh kho RPT-030 phần lớn **không có mask** đã lưu (chưa đo).
**Provenance `do_may` (V0):** pilot = RF out-of-fold · Q4 = model train 23 ảnh pilot (Q4 không trong train) · **L01 = cùng model p23, chung 4 video với pilot** (inspection_15, old_old_video_1 / 2 / 4) → **không gọi là độc lập theo video**; `do_may` trên L01 chỉ mô tả, tách riêng.

**Đo T1 (V0, `do_ket_qua.json`, `runs/ALN-EXP-047/do.jsonl`):** **60 dòng** (ô × nhóm) · đo được **30 / 34 dev**, 20 / 26 Q4 *(sửa CA-037 — bản đầu ghi sai "101 dòng · 50 / 54 dev")*; không đo được chỉ vì `khong_dot` (không có đốm lệch > 3 MAD trong box) · góc sợi đo được ở **mọi** ảnh · tham số chọn tay: k = 3 MAD · cửa sổ 1 × 1 sợi · vành 0,5 sợi · nền ≥ 50 điểm. **Mô tả dev (trung vị [p25–p75]; mẫu nhỏ — KHÔNG phải ngưỡng):**
| Nhóm · nhãn Andy | n | tương phản (/MAD) | dài (sợi) | diện tích (sợi²) |
|---|---|---|---|---|
| (a) lỗi | 6 | −6,0 [−7,6; −5,0] | **2,31** [1,06; 4,33] | 0,085 |
| (a) không lỗi | 8 | **−10,9** [−43,8; −4,8] | 0,70 [0,52; 0,90] | 0,041 |
| (b) lỗi | 2 | +6,0 | **2,41** | 0,305 |
| (b) không lỗi | 3 | +5,5 | 0,22 | 0,010 |
| (c) không lỗi | 8 | −5,4 [−19,3; −1,9] | 0,48 [0,15; 0,88] | 0,018 |
**Đọc (V1, mô tả — chưa kiểm định; diễn đạt theo GPT, QĐ 186):** (a) trong mẫu dev hiện tại (6 lỗi, 9 không lỗi), tương phản tối **không** phân biệt hai nhóm theo hướng giả thuyết ban đầu — nhóm gán không lỗi còn tối hơn; chiều dài theo sợi cho khác biệt ban đầu rõ hơn (2,3 so với 0,7 sợi) → **ứng viên đặc trưng có tín hiệu ban đầu trong mẫu dev nhỏ**, chưa đủ để gọi là tiêu chí. (b) (2 lỗi, 5 không lỗi): độ sáng gần như không khác; dài / diện tích có dấu hiệu khác hơn — mẫu quá nhỏ để chọn đặc trưng hay ngưỡng. **Không** dùng khác biệt mô tả này làm tiêu chí tự gán nhãn. **Cảnh báo §4.3:** dài / diện tích hiện **phụ thuộc box** — khác biệt 2,3 / 0,7 sợi có thể một phần do cỡ box. **`do_lien_tuc` = 1,0 ở mọi ô** — đo trên **một** đốm liền nên luôn liên tục theo định nghĩa → đặc trưng này **chưa có thông tin**; phải đo trên **nhiều đốm cùng trục** (scratch đứt quãng) ở bước sau (ghi thật, không sửa định nghĩa đã duyệt khi chưa có QĐ).
### 4.2 Bước `trang` (QĐ 185) — run `025420z-2b36c7`
**Khung ứng viên phân tầng (V0, `trang_ket_qua.json`, `runs/ALN-EXP-047/trang/ung_vien.json`):** (a) deposit RPT-030 23 → chọn **12** · đốm tối 91 → **13** · (b) abrasion RPT-030 23 → **16** · đốm sáng 153 → **17** — **tổng 58** (a 25 / 13 video · b 33 / 13 video; mỗi video ≤ 30 % nhóm). Đốm ứng viên tìm **không dựa box máy**: ảnh L01 trong mask dải cáp + ảnh RPT-030 dev trong vùng ± 3 sợi quanh box (ảnh kho chưa có mask đã lưu), tránh box đã có. **Bỏ 21 box RPT-030** không rõ video / cách ly (`old_old_defect_folder`, ALN-189). Không Q4 / E3 / `_09` / `_14`; không ảnh pilot. Tham số chọn tay: quota 12 / 13 / 16 / 17 · trần video 30 % · ≤ 3 đốm / ảnh / chiều · vùng quanh box 3 sợi. Hàm chọn `chon_phan_tang` **không đọc nhãn** (test (15)).
**Trang gán mù:** `runs/ALN-EXP-047/trang/trang_t.html` (58 ô, mã T001…, chỉ 4 góc xám — **không** vẽ box cũ / GPT / RF, không lộ nguồn / nhóm; kiểm chuỗi trang: 0 từ khoá nguồn). Andy chấm lượt 1: `co_vet` = **lỗi** · `khong_vet` = **không lỗi** · `bat_dinh` (Class Card REF-017 v0.2) → tải CSV `exp047_trang_v1*.csv`. Sau đó Claude nối nhãn với số đo (`do_o`) — số đo ô RPT-030 dùng vùng ± 3 sợi thay mask (ghi giới hạn).
### 4.3 Bước `on_dinh` (QĐ 186 — chẩn đoán N5 trên dữ liệu thật) — run `025828z-8b9365`
Box co / giãn × 0,5 / 0,75 / 1,25 / 1,5, **đặt giữa tại tâm đốm** (luôn chứa tâm), so với W0 (box gốc) trên **30** ô dev đo được (V0, `on_dinh_ket_qua.json`):
| Hệ số box | tương phản: trung vị đổi · ô đổi > 10 % | dài (sợi): trung vị đổi · ô > 10 % | diện tích: trung vị đổi · ô > 10 % | không đo được |
|---|---|---|---|---|
| × 0,5 | 5 % · 12 / 27 | **35 %** · 23 / 27 | **43 %** · 23 / 27 | 3 (`khong_dot`) |
| × 0,75 | 11 % · 14 / 27 | 16 % · 16 / 27 | 19 % · 18 / 27 | 3 |
| × 1,25 | 12 % · 16 / 29 | 25 % · 23 / 29 | 39 % · 24 / 29 | 1 |
| × 1,5 | 15 % · 21 / 30 | **52 %** · 25 / 30 | **87 %** · 26 / 30 | 0 |
Tương quan (Spearman, n = 30) cạnh box (sợi) ↔ **dài ρ = 0,60 (p = 0,0005)** · ↔ **diện tích ρ = 0,55 (p = 0,0017)**.
**Kết luận chẩn đoán (V0 số / V1 đọc):** **N5 KHÔNG ĐẠT trên dữ liệu thật** cho dài / diện tích (đổi > 10 % ở 59–87 % ô) và cả tương phản (44–70 % ô). Lý do: đốm tìm trong box (box cắt / mở rộng vùng tìm → đốm lớn nhất đổi) và nền dùng để tìm đốm lấy từ vành box. Test tổng hợp (8) qua vì vết đơn nằm trọn trong box trên nền sạch — dữ liệu thật nhiều đốm cạnh nhau. → **Khác biệt dài 2,3 / 0,7 sợi ở §4.1 chưa tin được**; cần đổi cách tìm đốm cho độc lập box (vd tìm đốm trong cửa sổ cố định quanh tâm, cho đốm mở rộng ra ngoài box trong dải cáp; nền lấy theo cửa sổ, không theo vành box) = **đổi phép đo → README v0.7 + Andy duyệt** (QĐ 186 (4)). Nhãn Andy gán 58 ô vẫn dùng được (gán mù, không phụ thuộc phép đo).
### 4.4 v0.7 — đo độc lập box + cổng N5 (QĐ 189) — run `031730z-17200f` (đo) · `031751z-b0c038` (N5) — **N5 FAIL → dừng phân tích đặc trưng**
Code: `do_o_v07` (giữ `do_o` v0.6) · test (20)–(25) **đỏ trước rồi xanh** (36 / 36 tệp test). Đo (V0, `do_v07_ket_qua.json`): **60 dòng · đo được 49 (dev 27)**; không đo được: `khong_dot` 11. Cờ trên 49 ô đo được: **`dot_lon_nhat_khac` 38** · **`neo_xa` 20** · `cham_gioi_han` 7 · `cham_bien` 4.
**Cổng N5 (V0, `on_dinh_v07_ket_qua.json`; 27 ô dev W0; tiêu chí §2.6b viết trước):**
| Nhiễu | hợp lệ / không đo được | tương phản: tỉ lệ ô đổi ≤ 10 % · trung vị đổi | dài | diện tích | Đạt? |
|---|---|---|---|---|---|
| N5a × 0,5 / 0,75 / 1,25 / 1,5 (neo = tâm đốm) | 23 / 4 (mọi mức **giống hệt nhau**) | 52 % · 9 % | 30 % · 22 % | 30 % · 39 % | **không** (cần ≥ 90 %) |
| N5b dời neo phải / trái 0,25 sợi | 24 / 3 | 29 % · 22–34 % | 17–21 % · 67–70 % | 13 % · 68–90 % | **không** (cần ≥ 80 %) |
| N5b dời neo xuống / lên 0,25 sợi | 25 / 2 · 27 / 0 | 60 % · 41 % | 40 % · 33 % | 24 % · 26 % | **không** |
Tương quan cạnh box ↔ dài **ρ = 0,08** (p = 0,70) · ↔ diện tích **ρ = 0,00** (p = 0,99) — **đã hết phụ thuộc cỡ box** (v0.6: 0,60 / 0,55).
**Đọc (V0 số / V1 giải thích):** v0.7 **bỏ được phụ thuộc cỡ box** nhưng **rất nhạy với điểm neo**: N5a các mức giống hệt nhau (đúng cấu trúc — box chỉ còn là neo), nhưng khác W0 vì neo dời từ tâm box sang tâm đốm; dời neo 0,25 sợi (≈ 11–17 px) đổi dài / diện tích ở 60–87 % ô. Gốc: bề mặt cáp LineVue có **nhiều đốm sát nhau** (38 / 49 ô cửa sổ tìm có đốm lớn hơn đốm được chọn) và đốm tách bằng ngưỡng 3 MAD **dính theo kết cấu** (7 ô lan tới giới hạn 6 sợi) → "đốm gần neo nhất" đổi khi neo dời chút ít. Cờ `cham_bien` bật 4 ô (mép mask không thẳng / góc ảnh); ở mép thẳng luật 50 % gần như không bật (ghi nhận, chưa đổi luật đã duyệt).
**Kết luận theo §2.6b:** **N5 FAIL — dừng M0–M4**; không dùng số v0.6 thay thế. Hướng sửa thuật toán (cần phiên bản mới + Andy duyệt — QĐ 187 / 188): phép tách đốm bằng ngưỡng điểm ảnh trên bề mặt có kết cấu **không cho vùng vết ổn định**. Ứng viên: (i) tách vết bằng **SAM 3 nhắc theo box / điểm** (FID-008 `mask_obb` đã có — cần GPU) · (ii) làm mượt + ngưỡng cao hơn (biến thể tham số — rủi ro chỉnh theo kết quả) · (iii) đo trên **box sau khi người / máy chỉnh sát** thay vì đốm. Claude nghiêng (i) vì đúng hướng "máy hỗ trợ" và đã có hạ tầng.
**Chưa làm:** nối nhãn + đo ô mới (chờ CSV Andy) · `anh_xa` · `chon` · `nhanh_d` · `do_may` · `kiem_q4` · nhóm (c) chờ ALN-197.
## 5. Kết luận: — (chưa — mới xong kiểm kê + đo mô tả)
## 6. Đánh giá, bài học, vì sao không chọn phương án khác
—
## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.8 DRAFT (§2c) | 2026-11-08 | **QĐ 190**: so sánh 3 hướng tách vùng vết — **A SAM 3** nhắc box + điểm (chính; rủi ro EXP-030: mask phủ cả dải sợi) · **B** làm mượt σ 0,1 sợi + 4 MAD (baseline đơn giản) · **C** đo trên box ôm sát (baseline bắt buộc) · v0.7 baseline thất bại · chuẩn đúng vùng = box người ôm sát ALN-197 · 5 tiêu chí T1 đúng vùng ≥ 80 % · T2 ổn định chỉ trên ô đúng vùng · T3 độ phủ · T4 công người · T5 an toàn ≤ 5 % sai-không-cờ · chọn: đạt T1 + T2 + T5, công thấp nhất · kết luận chỉ sau ALN-197 · test (28)–(34) |
| v0.7 APPROVED — N5 FAIL | 2026-11-08 | `do_o_v07` + test (20)–(25) · §4.4: đo 49 / 60 (dev 27) · **N5 FAIL** (N5a 30–52 % · N5b 13–60 % ô ổn định; cần 90 / 80 %) · hết phụ thuộc cỡ box (ρ 0,08) nhưng nhạy điểm neo — bề mặt nhiều đốm sát, đốm ngưỡng dính kết cấu · **dừng M0–M4** · đề xuất sửa thuật toán (SAM 3 nhắc box / điểm) chờ Andy |
| v0.7 APPROVED | 2026-11-08 | **QĐ 189** Andy "duyệt" — §2.4b · §2.6b · §2.5b nội dung không đổi; 58 ô giữ chấm mù |
| v0.7 DRAFT (§2b, + QĐ 188) | 2026-11-08 | **QĐ 188**: nguyên tắc "máy đo + bằng chứng, người quyết định" · bảng máy – người · đầu ra xếp hạng / bằng chứng khi chưa có ngưỡng · tách lượt đánh giá máy (mù) với lượt vận hành (có bằng chứng) — phép đo §2.4b / N5 / M0–M4 không đổi |
| v0.7 DRAFT (§2b) | 2026-11-08 | **QĐ 187** — đổi phương pháp đo theo QĐ 186: §2.4b phép đo độc lập box (neo P0 = tâm box · cửa sổ tìm 2 × 2 sợi · nền từ vành cửa sổ · chọn đốm gần neo + ghi cờ · mở rộng đốm ra ngoài box trong dải cáp ≤ 6 sợi · cờ chạm biên) · §2.6b cổng N5 viết trước (N5a cỡ ≥ 90 % · **N5b dời neo ± 0,25 sợi ≥ 80 %** · ≤ 10 % không đo được; tương quan cỡ box chỉ báo) · §2.5b M0–M4 đơn biến trước, hướng ngưỡng khoá, nested theo video · test (20)–(27) · chưa code. CA-037 giữ trong lịch sử |
| v0.6 APPROVED — on_dinh | 2026-11-08 | **QĐ 186**: bước `on_dinh` §4.3 — **N5 không đạt trên dữ liệu thật** (dài / diện tích đổi > 10 % ở 59–87 % ô khi co / giãn box; ρ cạnh box ↔ dài 0,60) · sửa diễn đạt §4.1 theo GPT · **CA-037** sửa số "101 dòng · 50 / 54" → 60 · 30 / 34 · `box_quanh_tam` + test |
| v0.6 APPROVED — trang sẵn | 2026-11-08 | **QĐ 185**: bước `trang` — 58 ô phân tầng (a 12 deposit + 13 đốm tối · b 16 abrasion + 17 đốm sáng), rải 13 video / nhóm, bỏ 21 box cách ly · trang gán mù `runs/ALN-EXP-047/trang/trang_t.html` · `chon_phan_tang` + `dot_ung_vien` + test (15)(15b) · phép đo `do_o` giữ nguyên |
| v0.6 APPROVED — kiem_ke + do chạy | 2026-11-08 | `ng.py` (do_o · loc_dev · nhom_cua + 2 bước) · `tests/test_nguong_nhin.py` 17 · §4.1: N1 thiếu ở cả 3 nhóm · RPT-030 có 24 abrasion / 25 deposit / 252 long scratch dev · L01 chung 4 video pilot · đo mô tả: (a) không lỗi tối hơn lỗi, khác ở độ dài · `do_lien_tuc` = 1,0 mọi ô (đặc trưng chưa có thông tin) |
| v0.6 APPROVED | 2026-11-08 | **QĐ 182** — Andy "andy duyệt chạy tiếp" + "không còn việc gì phải chờ. triển khai code ngay": duyệt nội dung v0.6, bỏ cổng cross-check của QĐ 181 (5) |
| v0.6 DRAFT | 2026-11-08 | **QĐ 181** (Andy Q1 · Q2-A · Q3 · Q4-A, CONS-062): đổi khung → **Visual Defect Ontology** (T1 dấu hiệu ↔ T2 nghĩa nhãn, bảng giả thuyết S1–S7, bước `anh_xa`) · **vùng đo = cửa sổ cố định theo sợi tại tâm đốm**, box chỉ để tìm, tương phản = trung vị điểm đốm (bỏ phân vị 5 / 95 % trong box), MAD thô, nền loại đốm khác, `khong_do_duoc` · scratch nhỏ **INCONCLUSIVE tới ALN-197** · **`bat_dinh` chỉ người**, luật chỉ cờ `near_threshold` · chọn mẫu **không nhãn** + **nested** toàn bộ · dương / âm theo nghĩa T2, `nho_duoi_nguong` = nguồn âm cũ · nhóm đen báo theo thẻ nguồn · phép so "2 số có đủ không" khoá trước · **nhánh D đủ bước** (§2.7) · `do_may` provenance, loại L01 nếu không xác minh · `khoang_cach_bien` liên tục (bỏ dải 0,5 sợi) · N4 coverage + N5 đo ổn định · 19 test · REF-016 v1.4 / REF-017 v0.2 · chưa code tới khi cross-check |
| v0.5 DRAFT | 2026-11-08 | Bản cuối trình duyệt (QĐ 174): không còn chặn ALN-197 — chạy song song; ngưỡng ĐẠT → Class Card v0.2 |
| v0.4 DRAFT | 2026-11-08 | **QĐ 173**: nguyên tắc đã quyết (theo người + đo mức máy + máy hỗ trợ hết, người review / verify) · thêm bước **`do_may`** — recall máy theo cỡ vết (thô · cuối) trên ô người xác nhận, KTC theo video, không tuyên bố bậc < 10 vết |
| v0.3 DRAFT | 2026-11-08 | Theo GPT lượt 3–4 (CONS-059 v0.6): nguyên tắc ngưỡng theo mắt người + chuẩn 3 mức (Q20, chờ Andy) · **nhánh D crushed nhẹ ↔ long scratch** (18 / 48 ALN-176, đặc trưng bề rộng sợi cục bộ theo lát cắt) · thêm `do_lien_tuc`, `khoang_cach_bien` (nền cùng phía biên) · phân tầng biên / trong · cáp · điều kiện bề mặt · ngưỡng ghi sợi + pixel · 20 / 20 = phát triển · welded không bị ngưỡng loại |
| v0.2 DRAFT | 2026-11-08 | Theo tư vấn CONS-058 (CONS-059 v0.4): bỏ box người thước cũ khỏi nguồn dương (GPT) · thêm `do_sac_mep`, `huong_so_soi` làm số đo mô tả (Grok Q14) · so sánh phụ logistic 2 biến khoá trước, ngưỡng thay ≥ 0,05 BA (Copilot) · chờ Andy duyệt README (QĐ 109) |
| v0.1 DRAFT | 2026-11-08 | Kế hoạch (Andy "viết ngay vào" — ngưỡng trước khi vẽ lại pilot): 3 loại · số đo dài theo sợi + tương phản so nền · kiểm kê nhãn sẵn có (scratch nhỏ 0 dương) · gán bổ sung quanh ranh giới ≤ 60 ô · chọn trên dev, BA giữ-lại-1-video · Q4 kiểm 1 lần · Class Card v0 → chờ Andy duyệt README (QĐ 109) |
