# ALN-CONS-018 — Tổng hợp tư vấn: Copilot + Grok + GPT phản biện FID-005 v0.2 + kiểm sâu `score`, `data`
ID: ALN-CONS-018 | Version: v1.3 | Status: DONE | Date: 2026-10-30
Loại: TỔNG HỢP TƯ VẤN
Liên quan: ALN-FID-005 v0.2 DRAFT · FID-000 v0.5 · FID-001 (tệp chia khoá) · FID-003 v1.0 · FID-013 · RPT-007 R20 / R21 / R23 / R31
Nguồn tư vấn: Copilot · Grok · GPT — nguyên văn ở `ALN-CONS-018/` (không sửa). Script kiểm chỉ đọc: `ALN-CONS-018/kiem_data_lvl.py`
Dự án: AutoLine (project_id: autoline)

## 1. Nguồn tư vấn
| Nguồn | Tệp nguyên văn (byte, sha256) | Trả lời cho câu hỏi nào (phiếu ALN-CONS-… / Andy tự hỏi: "…") | Ngày |
|---|---|---|---|
| Copilot | [copilot_fid005.md](ALN-CONS-018/copilot_fid005.md), 4.728 byte, `ac74d339…` | không có phiếu; Andy gửi FID-005 v0.2, yêu cầu "xem xét phân tích từng phần" (Tin #471) | 2026-10-30 |
| Grok | [grok_fid005.md](ALN-CONS-018/grok_fid005.md), 6.614 byte, `292ba2af…` | không có phiếu; Andy Tin #473 "phân tích tư vấn grok hãy làm chắc score + data" | 2026-10-30 |
| GPT | [gpt_fid005.md](ALN-CONS-018/gpt_fid005.md), 44.208 byte, `629f961c…` | không có phiếu; Andy Tin #477 "và đây là gpt phân tích FID-005" | 2026-10-30 |
| GPT (kiểm chéo v1.0) | [gpt_fid005_v10_crosscheck.md](ALN-CONS-018/gpt_fid005_v10_crosscheck.md), 22.990 byte, `0133edbe…` | Andy Tin #493 "thật cẩn thận cross check trước code fid 05" | 2026-10-30 |

## 2. Phân tích từng báo cáo
### 2.1 Copilot, theo dòng tệp nguyên văn
Copilot tự ghi là đánh giá kiến trúc, không đọc code (dòng 11). Mọi số Copilot dẫn đều lấy lại từ FID-005, không có số mới.

| Dòng | Copilot nói | Claude kiểm chứng | Kết luận |
|---|---|---|---|
| 13–21 | Chấm điểm 10 / 9 / 10 / 10, APPROVE kèm 2 sửa | Điểm không có thang, không có căn cứ | Bỏ qua điểm |
| 24–59 | FID-005 bảo vệ FID-000: mọi EXP chấm qua cùng `score` | Đúng mục tiêu §1 FID-005 | Nhận |
| 61–92 | Viết mới `score`, giữ `iou`, ghép, NMS | Khớp §3 FID-005. "IoU mặc định 0,3, quét ngưỡng" lấy từ bảng §2 FID-005 (Claude đọc code LVL lúc viết v0.2) | Nhận |
| 94–116 | Ma trận canary mạnh (S1, D1, MF4) | Đúng là phần chính. Nhưng Copilot không chỉ ra canary còn thiếu, xem §2.2 | Nhận một phần |
| 118–131 | `run_exp` không ghi đè quan trọng | Đúng, T6 + R1 | Nhận |
| 134–185 | Tách `bootstrap_ci` sang `stats.py` / `uncertainty.py`: đo lường khác suy luận thống kê | Đúng về ranh giới. Copilot tự ghi "không bắt buộc". Rẻ: canary S4 (bootstrap theo cụm) độc lập với ghép box. API giữ tên FID-000 | **Nhận**: `stats.py`, `score` gọi lại |
| 187–232 | `release_gate()` để stub `NotImplementedError` tới khi FID-000 khoá | **Một nửa.** FID-000 §3.8 ghi **logic đã khoá, chỉ ngưỡng TẠM**. Stub thì logic cổng (tầng 1 + 2, A / D, Hydro không vào cổng) không có canary tới lúc cần dùng, đúng lúc nguy hiểm nhất. FID-005 §2 đã ghi "có code + canary, ngưỡng TẠM, không chạy thật" nhưng chưa nói chặn bằng cách nào | **Nhận ý, đổi cách**: viết đủ logic + canary; khi ngưỡng còn TẠM, `release_gate` chỉ được trả `PROVISIONAL`, không bao giờ `PASS`; canary G-gate phá → đỏ |
| 235–258 | T5 kiểm tự động 4.798 khung, 3.864 box, 193 nhóm | Đúng, số khớp FID-001 / EXP-010 | Nhận |
| 260–284 | Canary MF8: cùng sha khác tên tệp → cùng ảnh; "R21 chứng minh tên tệp không đáng tin" | **Đúng một phần.** R21 (RPT-007 §3e, V0): 11 bản trùng sha / 9 nhóm có tên khác nhau, nhưng **đều trong cùng một video**. Cắt ngang video **đã có code chặn**: `leak_guard.check_cross_video` (R21, sha tệp + sha pixel). Chỗ còn hở là **trong** `manifest`: `physical_units` LVL gộp theo dHash, không theo sha; ảnh trùng sha trong cùng video bị đếm 2 khung khi chấm (`clean_fp`, Coverage theo khung) | **Nhận MF8**, phạm vi: cùng sha → cùng `physical_unit_id`, chấm đếm 1 lần; không lặp lại việc của `leak_guard` |
| 286–305 | FID-005 biến R20, R23, R31 từ "biết" thành "có code bảo vệ" | **SAI một phần.** R23 đã có code ở FID-013 A1 / A2 (`model_status` → `CONTAMINATED`). R20 / R31 chặn ở cổng train FID-006 (`train_gate`). FID-005 chỉ góp `provenance` (P7) và `score` gọi `leak_guard` (S5) | Không nhận câu này |
| 307–322 | EXP-004 phải **không thể**: đổi IoU ngầm · đổi ghép ngầm · đổi nhóm / đơn vị ngầm · quên provenance · ghi đè | **Tiêu chí tốt nhất bài**, dùng làm bài kiểm nghiệm thu. Đối chiếu §5: đơn vị (D1), provenance (P7), ghi đè (R1) có canary. **IoU, ghép: chưa** — S1 chỉ bắt đổi giá trị mặc định; EXP gọi `match(iou=0.3)` rồi báo như số chính thì không canary nào đỏ | **Nhận**, thêm canary S6, S7 (§4) |
| 324–342 | Kết luận: APPROVE với 2 khuyến nghị | Không nhận APPROVE nguyên trạng: còn lỗ IoU / ghép ngầm (Copilot tự nêu ở 307–322 nhưng không đối chiếu §5) và mâu thuẫn với FID-003 bên dưới | Sửa trước khi duyệt |

### 2.2 Lỗi Claude Copilot chưa thấy
- **PR2 `allow_degraded` mâu thuẫn FID-003 v1.0 §3.4** (QĐ 41, sau khi viết FID-005): ảnh mask REVIEW / FAIL không vào train, không vào VLM chính thức. PR2 cho chạy và chỉ đếm riêng. Sửa: `allow_degraded` chỉ cho lượt thử nghiệm; manifest chính thức có ảnh `degraded` → từ chối (canary PR5).
- **§2 "chuẩn hoá ảnh (FID-003)" ghi "không làm"** nhưng `prep.cable_mask` "lấy theo FID-003": FID-003 nay APPROVED, phải ghi `prep` đọc mask + `status` từ manifest dẫn xuất FID-003, không tự tạo mask.
- **`report_block()`**: FID-000 §5 yêu cầu lỗi khi thiếu phần; FID-005 §5 chưa có canary riêng, chỉ dựa vào "5 ca thêm" ở T2. Ghi rõ mã ca.

### 2.3 Grok, theo dòng tệp nguyên văn
Grok cũng không đọc code; số và mô tả lấy lại từ FID-005.

| Dòng | Grok nói | Claude kiểm chứng | Kết luận |
|---|---|---|---|
| 1–11 | `score` khó nhất, `data` dễ sai thầm lặng, canary nhiều dễ viết qua loa | Đúng hướng; §2.4 cho thấy `data` sai thầm lặng thật | Nhận |
| 13 | Code LVL dùng IoU 0,3, **có tự gộp box, NMS sau top-K** | **SAI một nửa** (V0 đọc `D:\LineVue_Label\src\lvl\score.py`, bản làm việc; hook chặn lệnh git ở LVL nên chưa đối chiếu tag): IoU 0,3 đúng. Không có code tự gộp box, không có top-K. Grok đọc nhầm danh sách canary S2 / S3 thành hành vi LVL. Cái LVL có thật mà Grok không thấy: NMS **không theo lớp** trước ghép · **quét ngưỡng confidence, chọn F1 cao nhất trên chính tập chấm** · **dự đoán dạng điểm được tính TP** | Không nhận câu; xem §2.4 |
| 14–18 | Dễ lệch tinh thần (bootstrap theo khung, ghép sai ưu tiên); docstring nêu đơn vị; canary trước | Đúng | **Nhận** |
| 20–22 | Kiểm quy ước toạ độ, mask rỗng / nhiều mảnh | G1, G2, M1–M3 đã có | Nhận, không thêm |
| 23–25 | `data` gộp 2 mặt, D1 phải đỏ thật | V0: 5 / 193 nhóm có cả mặt A và B; khoá LVL `C{cáp}:{anomaly_id}` **đã gộp**. D1 đúng chỗ, nhưng chỗ hở lớn hơn ở khoá nhóm (§2.4 D-a) | Nhận |
| 26–28 | Artefact LVL cũ bị từ chối, cần đường migrate | Chưa có nhu cầu đọc lại artefact LVL (Baseline A không còn là mốc, QĐ 29) | Ghi giới hạn, không làm migrate |
| 32–38 | Canary `score` thiên về "tồn tại" hơn "đúng hợp đồng"; hỏi ghép ưu tiên số cặp · pair vs group · bootstrap theo cụm · `clean_fp` loại khung UNKNOWN | 3 câu đầu đã có ca ở FID-000 §5 (ưu tiên số cặp, C10, bootstrap theo cụm). **Câu 4 đúng và chưa có:** tệp chia có 32 khung `UNKNOWN_OR_UNOBSERVABLE` (V0); không canary nào bắt chúng lọt vào mẫu số | **Nhận câu 4** (S10) |
| 40, 90 | Viết C01–C18 + 5 ca thành test đỏ trước khi viết `score` | Đúng cách làm cho phần dễ lệch nhất | **Nhận**: test-first cho `score`, `data` |
| 80 | Bảng rủi ro: `score` lệch Rất cao · `data` Cao · canary yếu Cao | Khớp | Nhận |
| 81–88 | Duyệt 3 câu §6; ngưỡng TẠM được nếu không hard-code như đã chốt | Khớp đề xuất `PROVISIONAL` (§4 mục 2) | Nhận |
| 91–93 | T2 thêm docstring đơn vị; test anomaly ở cả 2 mặt; liệt kê `COMMON` trong P1 | Rẻ | Nhận |
| 95–101 | Thứ tự geometry → masks → data → score → provenance / manifest → prep / run_exp; "làm chắc score + data" | Khớp §3 FID-005 | Nhận |

### 2.4 Kiểm sâu `score` + `data` (Claude, Andy Tin #473)
Đọc code LVL `score.py` (209 dòng), `data.py` (119 dòng) đối chiếu FID-000 v0.5 từng mục; chạy `kiem_data_lvl.py` chỉ đọc trên `data/raw/cableinspect_ad` + `projects/autoline/split/hydro_split_v1.csv` (V0, 2026-10-30).

**Số khớp:** 4.798 khung · 3.864 box · 193 nhóm · 236 cặp (nhóm, lớp) · 0 box rỗng sau cắt · 0 thiếu `anomaly_id` · 0 trùng tên khung giữa 3 cáp · 4.798 / 4.798 đường dẫn ảnh tồn tại · 3 box cạnh < 16 px. Khớp EXP-000 / EXP-010.

**`data` — 5 chỗ hở:**
| # | Chỗ hở | Bằng chứng | Hậu quả nếu không sửa | Sửa |
|---|---|---|---|---|
| D-a | **Khoá nhóm lệch định dạng:** `data` LVL `C01:000_01`, tệp chia khoá `C1:000_01` | V0: giao nhau **0 / 193** | Nối dự đoán / gold với fold bằng khoá → không nhóm nào khớp; nếu code lùi về "không tìm thấy = bỏ qua" thì chấm trên tập rỗng hoặc sai fold **mà không báo lỗi** | Một hàm khoá nhóm duy nhất, `data` và `split` cùng gọi; nối phải **toàn phần** (mọi nhóm gold có fold, mọi khung tệp chia có trong `data`), thiếu → lỗi. Canary **D4** |
| D-b | **Box gold từ box xoay chưa được định nghĩa trong FID-000.** `data` LVL mặc định `rotation_correct` (bao box xoay rồi cắt theo khung ảnh) | V0: 260 box có góc xoay; **108 box** IoU < 0,5 giữa hai cách lấy box (min 0,07) | Đổi cách lấy box = đổi gold của 108 / 3.864 box (2,8 %) ở ngưỡng chính; hai EXP dùng hai cách sẽ không so được | Ghi cách lấy box vào **phiên bản gold** (FID-000 §3.11 mục 7). **Cần Andy:** sửa FID-000 (thêm 1 dòng định nghĩa) hay ghi ở FID-005 |
| D-c | `Frame.group` chỉ là cáp; không có video, mặt, lượt, số khung, cụm, fold, `clean_status`, `muc` | V0 `data.py` dòng 11–24 | Không tính được Coverage theo (nhóm, lượt) §3.3, không bootstrap theo 114 cụm §3.9, không báo theo video §3.11 | Thêm trường; đọc lượt từ tên khung như `hydro.py`; cụm + fold + `clean_status` từ tệp chia khoá (kiểm sha trước) |
| D-d | Hydro có **2.127 khung `CONFIRMED_CLEAN`** (FID-001 K1) nhưng FID-000 §3.9 ghi "Hydro chưa có tập sạch đã xác nhận" | V0 tệp chia | `clean_fp` Hydro: báo hay không là chưa quyết; mỗi EXP tự quyết thì số không so được | **Cần Andy:** FID-000 bản sau ghi Hydro có tập sạch K1 (đề nghị: báo, không vào cổng) |
| D-e | 32 khung `UNKNOWN_OR_UNOBSERVABLE`: FP trên khung này tính vào Precision box hay không — FID-000 không nói | V0 | Lệch nhỏ (32 / 4.798), nhưng là luật, phải cố định | Đề nghị: **không** vào mẫu số báo nhầm khung sạch; FP trên đó **báo riêng**, không vào Precision box. Canary **S10**. Cần Andy (thuộc FID-000) |

**`score` LVL — hành vi không được mang sang (đã viết mới, nhưng phải có canary cấm):**
| # | Hành vi LVL | Bằng chứng | Trái FID-000 | Canary |
|---|---|---|---|---|
| S-a | **Dự đoán dạng điểm (w = h = 0) được tính TP** nếu nằm trong box gold | V0 `score.py` dòng 31–40; chạy thử: điểm ở tâm gold → `match(thr=0.5)` = (1, 0, 0) | §3.5: ghép tâm chỉ là chẩn đoán, số chính là IoU 0,5 | **S7**: điểm / box rỗng trong số chính → 0 TP (hoặc lỗi) |
| S-b | **Quét ngưỡng confidence 0,05…0,95, chọn F1 cao nhất trên chính tập chấm** | dòng 131–146 | §3.4 mục 6: ngưỡng khoá trước, chọn trên tập hiệu chỉnh | **S9**: `score` số chính nhận **một** ngưỡng từ cấu hình có nguồn (tập hiệu chỉnh); không có đường quét |
| S-c | NMS **không theo lớp** (IoU 0,5) trước khi ghép, bật mặc định | dòng 43–55, 140 | §3.4 không nói NMS trước ghép số chính; §3.6 chỉ cho R@10, **cùng lớp** | **Chỗ hở của FID-000.** Đề nghị: số chính **không** NMS (đầu ra model như vận hành); NMS cùng lớp chỉ trong `r_at_k`. Cần Andy |
| S-d | IoU số thực: `iou((0,0,3,1),(1,0,3,1))` = 0,5 nhưng `iou((0,0,0.3,0.1),(0.1,0,0.3,0.1))` = 0,5000000000000001 | chạy thử | C07 "IoU đúng 0,5 → ghép" phụ thuộc làm tròn; box từ `rotation_correct` là số thực | Quy ước so sánh `iou >= 0.5 - 1e-9`, ghi trong docstring + C07b dùng box số thực |
| S-e | Bootstrap theo chuỗi "đơn vị trên khung" ghép bằng `|`, không theo cụm | dòng 90–110 | §3.9: theo 114 cụm | S4 đã có |

**Phần LVL dùng lại được (V0 đọc + suy luận):** `iou` (đúng cho box thẳng) · `match` Hungarian trọng số N + IoU, N = min(P, G) + 1: k + 1 cặp luôn thắng k cặp vì (k + 1)·N > k·(N + 1) khi N > k — **đúng luật §3.4 mục 3** · `rotated_aabb` (cắt đa giác trước khi bao) · `load_cableinspect` (nhóm `C{cáp}:{anomaly_id}` gộp 2 mặt, đúng 193).

### 2.5 GPT, theo dòng tệp nguyên văn
GPT là bài sâu nhất (APPROVE WITH REQUIRED CHANGES). GPT cũng không đọc code LVL và đọc **FID-003 bản v0.1** (đã lên v1.0, QĐ 41). Nhiều P0 **đã có trong FID-000**, FID-005 chỉ chưa trỏ tới; vài P0 là lỗi thật mà Copilot, Grok, Claude chưa thấy.

| Dòng | GPT nói | Claude kiểm chứng | Kết luận |
|---|---|---|---|
| 14–25 | Giữ: viết mới `score`, hoãn `monitor` / `fuse`, test LVL xanh ≠ tương đương | Khớp §2, §3 FID-005 | Nhận |
| 28–62 | **P0-1** `match` chưa khoá thuật toán; ví dụ tham lam 1 cặp vs tối ưu 2 cặp; thêm tie-break cố định | Thuật toán **đã khoá ở FID-000 §3.4 mục 3** + ca "ghép ưu tiên số cặp" §5; code LVL đúng luật này (§2.4). Ví dụ GPT đúng (tính lại: P1–B 0,70 + P2–A 0,75 = 2 cặp). **Tie-break cố định là mới, đúng** | Nhận: FID-005 trỏ FID-000 §3.4 + dùng đúng ví dụ GPT làm fixture + tie-break theo id |
| 64–95 | **P0-2** tách box coverage / group coverage; mỗi chỉ số trả tử số, mẫu số, trạng thái; mẫu số 0 → `UNDEFINED` | Bảng chỉ số GPT **khác FID-000** (Coverage FID-000 = theo (nhóm, lượt) rồi trung bình theo nhóm, có Raw-frame / Workflow); GPT tự ghi "phải theo FID-000". **Phần trả tử số / mẫu số / `UNDEFINED` đúng và chưa có** | Nhận phần trả kết quả; **không nhận** bảng chỉ số GPT |
| 97–122 | **P0-3** khung không box ≠ khung sạch; cấm suy sạch từ `len(gt) == 0` | Trùng D-d / D-e §2.4. Tên trạng thái **đã có** ở tệp chia FID-001: `DEFECT_PRESENT` · `CONFIRMED_CLEAN` · `UNKNOWN_OR_UNOBSERVABLE` — dùng tên này, không dùng tên GPT | Nhận |
| 124–145 | **P0-4** bootstrap: tách đơn vị quan sát / lấy mẫu / báo cáo; lấy mẫu **cặp gold + dự đoán cùng cụm**; độ nhạy theo cáp; fold không độc lập | Đơn vị lấy mẫu + độ nhạy theo cáp **đã có FID-000 §3.9** (114 cụm, GPT ghi "group" là lệch). **Lấy cặp gold + dự đoán cùng cụm: đúng, chưa có canary** | Nhận canary lấy cặp |
| 147–169 | **P0-5** 3 trạng thái thật; thiếu miền / mẫu số 0 / KTC không tính được → INCONCLUSIVE; `threshold_status = PROVISIONAL` | Logic đã có FID-000 §3.8 (C14, C15). Các ca biên (mẫu số 0, KTC không tính được, miền bắt buộc thiếu) **chưa có canary**. `PROVISIONAL` khớp đề xuất §4 mục 2 | Nhận |
| 171–197 | **P0-6** MF6 (30 / 31 khung) trộn nhóm theo thời gian với nhóm vật lý; tách `source_group_id` · `physical_unit_id` · `independence_cluster_id` | **Đúng.** V0 `manifest.py` LVL: `GAP_FRAMES = 30` là luật **gom cụm ảnh LineVue không có mã vết** (RPT-012 LVL: 107 cụm), không phải luật vật lý. Hydro dùng cụm chung khung từ tệp chia khoá (114) | **Nhận**: đổi MF6 thành ca của giao thức gom cụm LineVue; `data` đọc 3 định danh, không tự suy |
| 199–237 | **P0-7** provenance chỉ kiểm schema; cần `SCHEMA_VALID` / `LINEAGE_VERIFIED`; `licence` có cấu trúc, không tự khai | **Đúng, và là lỗi của Claude:** V0 `provenance.py` LVL `validate()` chỉ kiểm thiếu trường, **không đối chiếu hash với tệp thật**. FID-005 ghi "chép nguyên tệp" nhưng canary P6 (sửa `weights_sha256` → từ chối) **không thể đỏ** với code đó | **Nhận**: thêm tầng đối chiếu hash; `licence` trỏ thẻ DS + SRS-DATA-015 |
| 239–260 | **P0-8** `run_exp` kiểm-rồi-tạo không an toàn khi 2 tiến trình; tạo thư mục nguyên tử, ghi tạm rồi đổi tên, trạng thái RUNNING / COMPLETED / FAILED; không cờ ghi đè | FID-005 đã không cho ghi đè (cờ chỉ tạo lượt **mới**), GPT đọc hơi lệch. Phần nguyên tử + trạng thái + crash **đúng, chưa có** | Nhận |
| 264–304 | **P1-1 / P1-2** `data` quá mỏng; `gt_id` ổn định; chế độ strict mặc định | Trùng D-c §2.4. `gt_id` = `id` annotation COCO Hydro (ổn định) | Nhận |
| 306–322 | **P1-3** "chép nguyên tệp" `geometry` chưa an toàn; khoá quy ước toạ độ, fixture biên | Đúng: chưa ai kiểm quy ước toạ độ của `geometry` LVL | Nhận |
| 323–339 | **P1-4** mask rỗng: tách lỗi dữ liệu / rỗng hợp lệ; RLE round-trip; ghim phiên bản `pycocotools` | V0: `pycocotools` đã cài nhưng không có `__version__` → phải ghim qua tên gói. FID-000 chỉ box; mask phục vụ `prep` / FID-003 | Nhận |
| 340–361 | **P1-5** tách vai trò / quyền dùng / lịch sử truy cập | Lịch sử truy cập gold đã thuộc `leak_guard` (sổ đọc gold, FID-013) — không làm lại ở `manifest` | Nhận phần vai trò / quyền; không lặp sổ đọc |
| 362–376 | **P1-6** `prep` + mask REVIEW; `allow_degraded` chỉ cho chẩn đoán; PR3 nêu rõ đại lượng 5 % | Trùng PR5 §2.2. GPT đọc FID-003 v0.1 (cũ) | Nhận |
| 377–396 | **P1-7** `leak_guard(split)` cần ngữ cảnh chấm; tách "chấm" với "dùng kết quả để chọn" | Đúng; FID-001 đã có `diagnostic_only` (QĐ 26 (4)) | Nhận |
| 421–436 | `match` không tự NMS / top-K; "nếu FID-000 chưa quy định, FID-005 không tự quyết" | Khớp Q2 §4. FID-000 §3.6 **đã** quy định thứ tự cho R@10 (NMS trước top-10); GPT không thấy | Nhận ý; R@10 đã khoá |
| 437–445 | "code LVL có `r_at_k`"; số lịch sử R@10 = 0,52, P = 0,60 | **Không kiểm được:** V0 `score.py` LVL **không có** `r_at_k`; số 0,52 / 0,60 không tìm thấy nguồn trong hồ sơ đã đọc (V3) | Không nhận |
| 446–453 | `compare()` phải ghép cặp theo cụm; không so hai KTC độc lập | **Đã khoá FID-000 §3.10** (paired bootstrap, 3 trạng thái, δ TẠM) | Đã có; thêm `PROVISIONAL` theo δ |
| 454–470 | `report_block` thiếu trường → `INCOMPLETE` | FID-000 §5 yêu cầu lỗi khi thiếu phần; GPT liệt kê đủ hơn (hash cấu hình chấm, trạng thái leak / provenance) | Nhận danh sách |
| 472–504 | 24 canary thêm; "canary phải chứng minh phát hiện lỗi, không chỉ ném exception" | Trùng nhiều với §4 v0.2 nhưng **khác mã** (S6–S10 của GPT ≠ của Claude). MF8 GPT (dẫn xuất gold vào train) thuộc FID-006 `train_gate` | Nhận nội dung; **đánh số lại một bộ** ở v0.3 |
| 506–570 | T4 grep chưa đủ (T4a–d) · **T5 bỏ qua khi thiếu dữ liệu không được tính PASS** · T5 so từng khung / box, không chỉ tổng · T1 bảng từng module | **T5 đúng, quan trọng:** kiểm của Claude ở §2.4 cũng chỉ so tổng. Tổng khớp vẫn che được 1 khung nhân đôi + 1 khung mất | Nhận cả 4 |
| 572–591 | FID-005 không tự cho phép chạy EXP-004 trên gold; cần kiểm trước riêng | Đúng; §1 FID-005 viết "đủ cho EXP-004 chấm zero-shot trên gold" dễ hiểu thành được phép | Nhận: sửa câu §1, kiểm trước thuộc README EXP-004 |
| 593–628 | 4 cổng A–D; khoá schema + manifest + provenance trước khi chấm | Hợp lý, khớp test-first | Nhận |
| 680 | Không để Claude tự sửa expected của canary cho xanh | **QĐ 42** | Đã ghi |

### 2.6 GPT kiểm chéo FID-005 v1.0 trước code (Andy Tin #493)
GPT kiểm đặc tả, không có code. Verdict: "APPROVED AS SPECIFICATION; IMPLEMENTATION STARTABLE WITH BLOCKED ITEMS".

| Dòng | GPT nói | Claude kiểm chứng | Kết luận |
|---|---|---|---|
| 12–34 | **P0-1** Q1–Q3 chưa duyệt nhưng §3.1 ép `box_method = rotation_correct`, §3.2 / S9 mô tả NMS, D8 / S12 / T5 dùng ngữ nghĩa `clean_status` | **Đúng.** Thêm lỗi GPT không thấy: **S9 trích "FID-000 §3.4 mục 9" — mục này chỉ có ở FID-000 v0.6 đã hoàn tác (CA-014)** | Nhận: `BLOCKED_PENDING_Q*`, không tính vào T2 |
| 36–69 | **P0-2** MF8 gộp `physical_unit_id` vì trùng sha là sai: trùng byte ≠ cùng lỗi vật lý; thêm `image_content_id` | **Đúng, lỗi Claude** (MF8 từ Copilot, Claude nhận không kiểm ngữ nghĩa) | Nhận: 4 định danh |
| 71–99 | **P0-3** "Hungarian trọng số N + IoU" chưa đủ: chứng minh N, cạnh không hợp lệ, nút giả, ID trùng, NaN, hoà độc lập thứ tự | Chứng minh N đã có ở §2.4 v0.2, chưa ghi vào FID. `scipy` nhận ma trận chữ nhật, **không cần nút giả** (GPT thừa). Hoà: sắp đầu vào + ghim `scipy` → tất định; không hứa thứ tự từ điển | Nhận, ghi hợp đồng + S15, S16 |
| 101–123 | **P0-4** bootstrap chưa khoá: phương pháp, mức, có hoàn lại, phân tầng, lần lặp mẫu số 0, số cụm tối thiểu, Wilson dùng ở đâu, paired | Đúng. Wilson: FID-000 §3.9 chỉ dùng **ước lượng độ rộng khi lập kế hoạch** | Nhận: bảng hợp đồng; ngưỡng 5 % lần lặp bỏ = đề xuất Claude, hỏi Andy |
| 127–141 | `cluster_id` vs `independence_cluster_id`; fold gán ở đâu; `frame_id` trùng giữa miền | Đúng (tên lệch trong chính v1.0). V0: Hydro 0 trùng tên / 4.798; LineVue + Hydro chưa kiểm chung | Nhận: một tên, fold ở cụm, `frame_id` tiền tố miền |
| 142–152 | Khoá nhóm: chuẩn hoá cáp, phạm vi `anomaly_id`, không tự sửa, không mất / nhân bản khi nối | Đúng | Nhận: D9–D12 |
| 153–164 | Provenance của ngưỡng confidence | Đúng: không quét trên tập chấm vẫn có thể nhận ngưỡng chọn từ tập chấm ở bước trước | Nhận: S17 |
| 165–173 | R@10 tách khỏi số chính | Đúng | Nhận: S18 |
| 174–190 | Provenance: hash cha, cha đổi, cấu hình bị thay, `licence` tra được; dòng dõi sâu dùng chung FID-006 | Đúng | Nhận: P9–P12 |
| 191–209 | Khoá giao diện `leak_guard` với FID-006 | **Đã có:** `preflight(entry, *, manifest, model, split, eval_fold, selection, config_sha, …)` (V0 `leak_guard.py` dòng 435, đợt A1). FID-006 vá bên trong, giữ chữ ký | Nhận ý, chỉ trỏ tới |
| 210–221 | Manifest: tệp đổi / biến mất giữa quét và băm, bị thay giữa build và dùng | Đúng | Nhận: MF11, MF12 |
| 222–233 | `run_exp` crash trước / trong / lúc hoàn tất; trạng thái thư mục bỏ dở | Đúng | Nhận: `INCOMPLETE`, R3, R4 |
| 235–256 | T2 tách ca chờ; T4 thêm import động, subprocess; T5 tách a–g | Đúng | Nhận |
| 258–272 | 12 quyết định giữ nguyên | Khớp | Giữ |
| 288–314 | Làm ngay / chờ / không tuyên bố | Đúng | Nhận: bảng §2 FID |

### 2.7 GPT trả lời câu 6–8 FID-005 v1.1 (Andy Tin #499, từ dòng 330 [gpt_fid005_cau678.md](ALN-CONS-018/gpt_fid005_cau678.md), 28.673 byte, `7ca7f9aa…`)
| Dòng | GPT nói | Claude đối chiếu toàn văn v1.1 | Kết luận |
|---|---|---|---|
| 340–351 | Câu 6 chọn (a) + báo số ảnh trùng, số nhóm, danh sách ID · không xoá / gộp gold · bootstrap theo cụm · tách trùng y hệt với gần giống | Khớp QĐ 45. v1.1 có `image_content_id`, `near_duplicates` chỉ ghi, bootstrap theo cụm; **thiếu** trường báo ảnh trùng trong `report_block` | Thêm vào `report_block` (v1.2) |
| 352–363 | Câu 7: 5 % tạm; số lần thử cố định, **không rút bù**; báo thử / hợp lệ / bỏ; mọi nguyên nhân không tính được → INCONCLUSIVE; 5 % mang PROVISIONAL | v1.1 có "bỏ + đếm + báo", **chưa cấm rút bù**, đầu ra chỉ "số lần lặp hữu hiệu", 5 % chưa gắn cờ tạm | Thêm (v1.2), ST5 mở rộng |
| 364–379 | Câu 8: chỉ duyệt toàn văn khi kiểm được: Q1–Q3 tách · MF8 · ghép · bootstrap · 19 canary có ID / mục tiêu / kết quả · 82 có danh sách, **phân loại âm / dương / mutation** · APPROVED ≠ IMPLEMENTED | Đối chiếu v1.1: Q1–Q3 ✓ (§2, §3.1, BLOCKED) · MF8 ✓ (canary khẳng định `physical_unit_id` không đổi → code cũ đỏ) · ghép ✓ (`by_class`, 1–1, số cặp rồi IoU, hoà tất định) · bootstrap ✓ trừ chỗ rút bù · 82 mã liệt kê từng dòng ✓ · **chưa ghi phân loại loại test** · trạng thái ✓ (§2 "không được tuyên bố") | Thêm câu phân loại (v1.2) |
| 380 | Câu 7 không nhập vào câu 8: 5 % không thành chuẩn chính thức chỉ vì v1.1 duyệt | Đúng | 5 % `tam: true` |
| 389 | Gửi toàn văn v1.1 để GPT kiểm trực tiếp | GPT mới thấy tóm tắt 3 câu, chưa thấy văn bản | Đề nghị Andy gửi tệp FID-005 v1.2 |

### 2.8 GPT kiểm toàn văn FID-005 v1.2 (Andy Tin #505, [gpt_fid005_v12_toanvan.md](ALN-CONS-018/gpt_fid005_v12_toanvan.md), 15.690 byte, `fa915840…`)
Verdict: "APPROVE THE SPECIFICATION, WITH IMPLEMENTATION BLOCKERS". GPT đọc v1.2 trước bản biên tập Tin #503 (nên còn thấy "sau khi duyệt v1.1").

| Dòng | GPT nói | Claude kiểm chứng | Kết luận |
|---|---|---|---|
| 15–28 | 10 phần đã khoá đúng, không mở lại | Khớp | Giữ |
| 31–46 | **P0-1** `frame_id = miền:tên tệp` có thể trùng giữa 2 video cùng miền; `gt_id` cần namespace | V0: Hydro 0 trùng / 4.798, nhưng quy tắc phải đúng cho mọi khách. `gt_id` `{cáp}:{id}` đủ cho Hydro (id duy nhất trong 1 tệp `cable_n.json`), chưa đủ cho miền khác | Nhận: đường dẫn tương đối, namespace, D13, D14 |
| 47–62 | **P0-2** cụm xuyên tầng chưa có luật; ảnh trùng ở 2 cụm bị coi độc lập; model thiếu dự đoán ở cụm | Đúng, cả 3. Ảnh trùng xuyên cụm cần quyết → câu 13 | Nhận: D16, ST10, ST11, câu 13 |
| 63–84 | **P0-3** `MetricResult` chỉ có `DEFINED / UNDEFINED` nhưng bootstrap có INCONCLUSIVE | **Đúng, mâu thuẫn nội bộ v1.2** | Nhận: `value_status` / `ci_status` + 4 trường, ST8, ST9 |
| 85–103 | **P0-4** `source_sha256` byte hay pixel; FID-003 dùng cùng tên; `canonical_pixels` chưa khoá; ảnh sửa sau manifest | Đúng. V0 `leak_guard.canonical_pixels`: `convert("RGB")`, sha của kích thước + byte pixel, không áp EXIF | Nhận: bảng tên hash, D15, MF13, MF14 |
| 104–117 | **P0-5** "ghim theo tên gói" không phải ghim | **Đúng, lỗi Claude.** V0: `pyproject.toml` chỉ có `pillow` không phiên bản; `requirements.txt` không có scipy / numpy / pycocotools. Đang cài: Python 3.11.9 · numpy 2.4.4 · scipy 1.17.1 · pillow 12.2.0 · pycocotools 2.0.11 | Nhận: tệp khoá, R5 |
| 120–127 | **P1-1** phép đo phụ thuộc Q3 không được dùng mẫu số tạm | Precision v0.5 không loại khung → tính được; báo nhầm khung sạch Hydro v0.5 ghi "—" → không tính | Nhận, ghi rõ |
| 128–145 | **P1-2** ghim scipy, S7 thêm chạy lại độc lập; chấm chính thức khoá `iou = 0.5` | Đúng | Nhận: S4, S7 |
| 146–157 | **P1-3** gọi cả 82 là canary âm là quá rộng; 4 loại | Đúng (D6, MF7, S7 là bất biến) | Nhận |
| 158–164 | **P1-4** "đủ cho mọi con số" sai khi Q1–Q3 chờ; "sau khi duyệt v1.1" | Câu 1 đúng → sửa. Câu 2 đã sửa ở biên tập Tin #503 | Nhận |
| 166–181 | Quan hệ FID-003 / 006 / EXP-004; không tuyên bố `LINEAGE_VERIFIED` = an toàn gold, `preflight` thành công ≠ R20 ENFORCED | Khớp v1.2 §2, §3.2 | Giữ |

**Lỗi Claude tự tìm thêm:** mã canary FID-005 trùng chữ với FID-006 (G, D, P, ST khác nghĩa) → tiền tố `005.` / `006.`.

## 3. So sánh các báo cáo
| Chủ đề | Copilot | Grok | GPT | Claude kiểm chứng | Kết luận |
|---|---|---|---|---|---|
| Duyệt v0.2 | APPROVE + 2 sửa | đủ tốt để triển khai | chưa, 8 P0 | 2 lỗi `data` thầm lặng + 3 hành vi LVL chưa có canary cấm + provenance chỉ schema | **Chưa duyệt**, sửa v0.3 |
| `release_gate` | stub | được nếu không hard-code | `PROVISIONAL`, không PASS chính thức | logic đã khoá | `PROVISIONAL` |
| Thuật toán ghép | — | hỏi | P0-1 + tie-break | đã khoá FID-000; code LVL đúng | trỏ FID-000 + tie-break |
| Khung sạch | — | hỏi | P0-3 | 2.127 / 32 / 2.639 khung | tên trạng thái FID-001; Q3 |
| `data` | không nói | gộp 2 mặt | 3 định danh, strict | khoá nhóm lệch 0 / 193; box xoay 108 | §2.4 + GPT P1-1 / P1-2 |
| Provenance | — | migrate | lineage | LVL chỉ schema, P6 không đỏ được | thêm đối chiếu hash |
| T5 | — | khớp tổng | không skip = PASS, so từng phần tử | đồng ý | T5 so từng khung / box |
| Hành vi LVL | IoU 0,3 | + tự gộp, top-K (SAI) | + `r_at_k`, số 0,52 (không kiểm được) | + điểm = TP, quét ngưỡng, NMS không theo lớp | §2.4 |

Hai nguồn cùng ý ≠ đúng (C4). Không nguồn nào đọc code, nên cả ba cùng bỏ sót khoá nhóm lệch, box xoay, điểm = TP; GPT là nguồn duy nhất thấy provenance chỉ kiểm schema (Claude xác nhận bằng code).

## 4. Phương án tốt nhất + kế hoạch thử nghiệm đề xuất
**FID-005 v0.3** (chưa sửa, chờ Andy):
1. Thêm `src/autoline/stats.py`: `bootstrap_ci`, Wilson; `score` gọi lại. 8 module, T1 = 8 / 8.
2. `release_gate`: đủ logic FID-000 §3.8; ngưỡng đọc từ cấu hình có cờ `tam: true`; còn TẠM → chỉ trả `PROVISIONAL`. Canary **S8**: ngưỡng TẠM mà trả `PASS` → đỏ.
3. Canary **S6**: số chính trong `report_block` tính với IoU ≠ 0,5 → lỗi. **S7**: số chính dùng ghép tâm / tự gộp box → lỗi. Mỗi số trong `report_block` ghi `iou`, `matcher`, `unit`.
4. Canary **MF8**: 2 tệp cùng sha khác tên → cùng `physical_unit_id`, chấm đếm 1 lần.
5. Canary **PR5**: ảnh `degraded` / mask REVIEW / FAIL trong manifest chính thức → từ chối (khớp FID-003 §3.4).
6. Thêm tiêu chí **T7 nghiệm thu "không thể làm ngầm"** (Copilot dòng 307–322): 5 việc, mỗi việc ≥ 1 canary đỏ.
7. Sửa câu §2 về FID-003 và nguồn mask của `prep`.

**Thêm từ Grok + kiểm sâu (v0.2):**
8. **`data`:** một hàm khoá nhóm chung với `split` · nối toàn phần với tệp chia khoá (kiểm sha trước) · thêm video, mặt, lượt, số khung, cụm, fold, `clean_status`, `muc` · cách lấy box gold ghi vào phiên bản gold. Canary **D4** (khoá lệch định dạng → lỗi, không bỏ qua) · **D5** (đổi `rotation_correct` ↔ bbox thô → phiên bản gold khác, `compare()` từ chối) · **D6** (nhóm có cả mặt A và B → 1 nhóm; Grok dòng 92) · **D7** (khung thiếu trong tệp chia → lỗi).
9. **`score`:** canary **S7** điểm không thành TP ở số chính · **S9** không có đường quét ngưỡng trên tập chấm · **S10** khung UNKNOWN không vào mẫu số khung sạch · **C07b** IoU 0,5 với box số thực.
10. **Test-first:** viết C01–C18 + ca §5 FID-000 + D4–D7 + S6–S10 thành test đỏ trước khi viết `score`, `data`; T3 mutation trên cả hai.
11. **T5 mở rộng:** `data` nạp Hydro khớp tệp chia khoá: 193 / 193 nhóm có fold, 4.798 / 4.798 khung, 114 cụm, 2.127 / 32 / 2.639 khung theo `clean_status`.
12. Mọi hàm công khai `score`, `data` có docstring nêu đơn vị đếm + điều kiện trước (Grok dòng 91).

**Thêm từ GPT (v0.3):**
13. **`score` trả kết quả truy vết được:** mỗi chỉ số = tên · miền · tử số · mẫu số · giá trị · `DEFINED` / `UNDEFINED` · đơn vị · KTC + đơn vị lấy mẫu + số cụm · phiên bản FID-000 · hash cấu hình chấm. Mẫu số 0 → `UNDEFINED`, không thành 0 / 1. Coverage theo FID-000 (trung bình theo nhóm) giữ cả các tỉ lệ thành phần.
14. **Ghép:** trỏ FID-000 §3.4 mục 3; tie-break theo id dự đoán / gold; fixture = ví dụ GPT (tham lam 1 cặp, đúng 2 cặp). `match` không tự NMS, không tự top-K, không tự gộp.
15. **Bootstrap:** lấy cặp gold + dự đoán theo cùng cụm (canary); cùng seed → cùng KTC; fold không tính là mẫu độc lập.
16. **3 trạng thái:** mẫu số 0 · KTC không tính được · miền bắt buộc thiếu · lớp < 30 nhóm → INCONCLUSIVE; `threshold_status = PROVISIONAL` khi ngưỡng / δ TẠM (cả `release_gate` và `compare`).
17. **`data` + `manifest`:** 3 định danh `source_group_id` · `physical_unit_id` · `independence_cluster_id`, đọc từ dữ liệu / tệp chia khoá, không tự suy; `gt_id` = id annotation gốc; strict mặc định. MF6 (30 / 31 khung) chuyển thành ca của **giao thức gom cụm LineVue** (ảnh không có mã vết), không ảnh hưởng `physical_unit_id`.
18. **`provenance` 2 tầng:** `SCHEMA_VALID` (code LVL) + **`LINEAGE_VERIFIED`** (viết mới: hash khai ↔ tệp thật · cha truy được · cache không provenance → từ chối). `licence` trỏ thẻ DS + bảng SRS-DATA-015, không chuỗi tự khai. **Sửa §3 "nguyên tệp"** → "chép `validate`, viết mới tầng lineage".
19. **`run_exp`:** tạo thư mục lượt nguyên tử (`mkdir` không cho tồn tại) · ghi tạm rồi đổi tên · trạng thái RUNNING / COMPLETED / FAILED · crash không thành COMPLETED · không có cờ ghi đè (cờ chỉ tạo lượt mới, ghi `parent_run_id`).
20. **`geometry`:** khoá quy ước toạ độ (xywh, biên pixel, góc độ / chiều quay) bằng fixture biên: chạm mép, rộng 1 px, ngoài ảnh, 0° và gần 90°. **`masks`:** chính sách rỗng–rỗng / rỗng–có; RLE round-trip; ghim `pycocotools`.
21. **Tiêu chí:** T1 bảng từng module (nguồn · commit · sha · hàm chép / sửa / bỏ · tương thích) · T4 = quét nguồn có danh sách ngoại lệ + quét import AST + chạy khi không có thư mục LVL · **T5 so từng khung / box / lớp / nhóm / mặt / lượt / `muc` với `hydro.py` + tệp chia, không chỉ tổng; thiếu dữ liệu → `SKIPPED_NO_DATA`, FID-005 không được ghi DONE** · T6 thêm 2 tiến trình + crash.
22. **§1 FID-005 sửa câu:** FID-005 cung cấp code cho EXP-004, **không cấp quyền chạy trên gold**; kiểm trước (gold khoá, checkpoint sạch, prompt / ngưỡng / tiền xử lý khoá, `leak_guard` đúng mục đích) thuộc README EXP-004.
23. **Thứ tự theo cổng:** A schema (`data`, `manifest`, `provenance`, quy ước toạ độ) → B đo (`geometry`, `masks`, `data` + T5, `score` + `stats`) → C bảo vệ (lineage, `prep`, `run_exp`) → D kiểm trước EXP-004. Mỗi cổng: test đỏ viết trước, expected tính tay (QĐ 42).
24. **Đánh số lại canary một bộ** (Claude S6–S10 và GPT S6–S15 đang trùng mã khác nghĩa); dẫn xuất gold vào train (MF8 GPT) chuyển FID-006.

**Ba câu thuộc FID-000 (đã APPROVED) — sửa phải có Andy duyệt, bản FID-000 v0.6:**
- **Q1 box gold từ box xoay:** đề nghị `rotation_correct` (bao box xoay, cắt theo ảnh), ghi trong phiên bản gold.
- **Q2 NMS trước ghép số chính:** đề nghị **không**; NMS cùng lớp chỉ trong R@10.
- **Q3 Hydro khung sạch + khung UNKNOWN:** đề nghị báo nhầm khung sạch Hydro trên 2.127 khung K1, chỉ báo, không vào cổng; 32 khung UNKNOWN không vào mẫu số nào, FP trên đó báo riêng.

Không cần EXP: đây là code + canary, đo bằng mutation (T3).

**Hệ quả:** FID-005 v0.3 lớn hơn v0.2 đáng kể (24 mục). Đề nghị **tách FID-005 làm 2 đợt code theo cổng**: 3a-1 = cổng A + B (`geometry`, `masks`, `data`, `score`, `stats`: đủ cho mọi con số) · 3a-2 = cổng C (`manifest`, `provenance` lineage, `prep`, `run_exp`). Một FID, hai đợt, mỗi đợt có T riêng. EXP-004 chờ cả hai.

**Andy cần quyết:** (1) 3 câu FID-000 trên (Q1–Q3) · (2) cho sửa FID-005 lên v0.3 theo §4 (cả 3 nguồn đã có), chia 2 đợt.

## 5. Không nhận — vì sao (để lần sau không hỏi lại)
- Điểm 10 / 9 / 10 / 10: không có thang, không có căn cứ.
- `release_gate` stub `NotImplementedError`: logic đã khoá ở FID-000, stub làm mất canary; thay bằng chỉ trả `PROVISIONAL`.
- "FID-005 biến R20 / R23 / R31 thành có code bảo vệ": R23 đã có code FID-013; R20 / R31 thuộc FID-006.
- APPROVE nguyên trạng v0.2: còn lỗ IoU / ghép ngầm và mâu thuẫn FID-003.
- Grok: "LVL có tự gộp box, NMS sau top-K" — không có trong code LVL; đọc nhầm canary thành hành vi.
- Grok: đường migrate artefact LVL — chưa có nhu cầu.
- GPT: bảng chỉ số box coverage / group coverage — khác FID-000 (Coverage theo (nhóm, lượt)); FID-005 không đổi FID-000.
- GPT: tên trạng thái khung `ANOMALY_ANNOTATED` / `UNANNOTATED`… — đã có tên ở tệp chia FID-001.
- GPT: "code LVL có `r_at_k`", số R@10 0,52 / P 0,60 — không có trong code, không tìm thấy nguồn.
- GPT: lịch sử truy cập gold trong `manifest` — đã thuộc `leak_guard` (FID-013).

## 6. Việc tiếp theo
Andy quyết Q1–Q3 → FID-000 v0.6 → sửa FID-005 v0.3 theo §4 → Andy duyệt (nói rõ "duyệt FID-005") → code test-first theo cổng A → B → C (QĐ 42).

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.1 | 2026-10-30 | Tạo (Andy Tin #471) |
| v0.2 | 2026-10-30 | Thêm Grok + kiểm sâu `score`, `data` trên dữ liệu thật (Andy Tin #473): khoá nhóm lệch 0 / 193 · 108 box đổi theo cách lấy box xoay · điểm = TP · quét ngưỡng · 3 câu FID-000 |
| v0.3 | 2026-10-30 | Thêm GPT (Andy Tin #477): provenance LVL chỉ kiểm schema (P6 không đỏ được) · 3 định danh nhóm · T5 không skip = PASS · `run_exp` nguyên tử · kết quả có tử / mẫu số · kế hoạch v0.3 24 mục, 2 đợt |
| v1.0 | 2026-10-30 | DONE: FID-005 v1.0 APPROVED (QĐ 44, Andy Tin #485). Q1–Q3 FID-000 còn chờ |
| v1.1 | 2026-10-30 | Thêm GPT kiểm chéo v1.0 (§2.6, Andy Tin #493) → FID-005 v1.1 DRAFT |
| v1.2 | 2026-10-30 | Thêm GPT trả lời câu 6–8 (§2.7, Andy Tin #499) → FID-005 v1.2 DRAFT (3 chỗ làm rõ) |
| v1.3 | 2026-10-30 | Thêm GPT kiểm toàn văn v1.2 (§2.8, Andy Tin #505) → FID-005 v1.3 DRAFT (5 P0 + 4 P1, câu 13, 14) |
