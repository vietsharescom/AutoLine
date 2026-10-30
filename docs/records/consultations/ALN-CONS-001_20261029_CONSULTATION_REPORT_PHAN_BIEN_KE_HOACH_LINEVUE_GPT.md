# ALN-CONS-001 — Phản biện kế hoạch AutoLine v0.1 (bản phản biện "linevue" + đánh giá GPT) → kế hoạch v0.2
ID: ALN-CONS-001 | Version: v1.0 | Status: DONE | Date: 2026-10-29
Liên quan: ALN-RPT-004 (v0.2 §0b) · ALN-RPT-001 · `configs/pipeline_map.yaml` · QĐ 17 · QĐ 14 / 15 (đề xuất được chọn từ bản linevue đầu)
Nguồn được hỏi: phản biện kế hoạch do Andy mang vào (`Andy_Note/linevue.md`, nguồn ngoài phiên AutoLine) · GPT (`Andy_Note/GPT.md`) — nguyên văn ở `ALN-CONS-001/goc/` (không sửa)
Dự án: AutoLine (project_id: autoline)

**Vì sao có hồ sơ này (Andy tin #83):** `docs/records/Andy_Note/` là chỗ Andy ghi note / dán tư vấn bên ngoài **tạm thời, sẽ xoá**. Hồ sơ này giữ nguyên văn mọi bản đã có trong git và trên đĩa (2026-10-29), cùng bảng đối chiếu: ý nào đã áp dụng, áp dụng vào đâu. Tài liệu khác trỏ vào mã này thay vì trỏ vào tệp note.

**Nguyên văn (chép nguyên byte — `goc/`):**
| Tệp | Lấy từ | Cỡ | sha256 |
|---|---|---|---|
| [linevue_git_0fd34f0.md](ALN-CONS-001/goc/linevue_git_0fd34f0.md) | git `0fd34f0` — bản đầu (Y-12 + chia gold) | 2.741 B | `157c5b01be33…` |
| [linevue_git_cefca98.md](ALN-CONS-001/goc/linevue_git_cefca98.md) | git `cefca98` — phản biện kế hoạch A / B / C / D | 8.608 B | `0f5dd04482a6…` |
| [linevue_dia_20261029.md](ALN-CONS-001/goc/linevue_dia_20261029.md) | đĩa `LINEVUE.md` 29/10 — như bản `cefca98`, chỉ khác BOM + khoảng trắng cuối dòng (V0 `git diff`) | 8.698 B | `490b8f20f9e3…` |
| [gpt_git_cefca98.md](ALN-CONS-001/goc/gpt_git_cefca98.md) | git `cefca98` | 18.717 B | `b0f4694c7615…` |
| [gpt_dia_20261029.md](ALN-CONS-001/goc/gpt_dia_20261029.md) | đĩa `GPT.md` 29/10 (git coi như không đổi so `cefca98` → V3: khác xuống dòng) | 18.937 B | `63f873dcd453…` |
`GROK.md` · `PILOT.md` rỗng (0 B) — không chép. Bản linevue "kết hợp cả hai" (sha `9f4944e3…`, 2.771 B) **không còn** trong git hay trên đĩa; nội dung được chọn đã tóm trong `source/20261029_andy_aln_qd14_qd15_co_anh_chia_gold_commit.md`.

## 1. Câu hỏi (dán nguyên phần này cho AI / dev)
Không do Claude AutoLine soạn. Andy đưa vào hai bản phản biện kế hoạch ALN-RPT-001 / RPT-004 v0.1 + bản đồ PDF, rồi hỏi: "đọc góp ý phản biện. phân tích tối ưu báo cáo tôi thế nào" (Tin #49) và "trưởng kỹ thuật… đánh giá tiếp GPT.md" (Tin #50). Câu hỏi nguyên văn mà người phản biện nhận: xem `goc/`.

## 2. Bảng đối chiếu (Claude điền — mỗi ý một dòng)
Kiểm chứng ở phiên ALN Tin #49–#51 (V0 trên repo); kết quả áp dụng ghi tại ALN-RPT-004 v0.2 §0b (Andy tin #51 "a, … tập trung vào việc").
| Q | Ai nói | Ý kiến (tóm tắt) | Claude kiểm chứng (V0 đo lại / V1 đọc nguồn / SAI / chưa kiểm — V3) | Nhận? | Đưa vào |
|---|---|---|---|---|---|
| A1 | linevue | thiếu FID "thước đo"; mỗi FID tự chốt ngưỡng → chỉnh cho vừa kết quả | V1: LVL đổi thước giữa chừng (BH-TOP1) | Nhận | ALN-FID-000 (thu_tu n=1) · cổng E2 |
| A2 | linevue | thiếu kịch bản "lớp mới" — lõi slide 1 | V0: 7 lớp Hydro đều đã có dữ liệu | Nhận | ALN-EXP-009 · cổng E5 |
| A3 / A4 | linevue | FID (b) chưa nói cỡ bộ kiểm; thiếu vẽ mù + lượt rà vết sót | V1: VALID 15 / GT3 24 ảnh ở LVL → INCONCLUSIVE | Nhận | ALN-FID-002 (cỡ mẫu theo KTC, vẽ 2 lượt) |
| A5 | linevue | thiếu việc dựng CVAT riêng | V0: không có mục kế hoạch | Nhận | `ke_hoach` CV (xong 29/10) |
| A6 | linevue | thiếu ngân sách giờ Andy / GPU / tiền | chưa kiểm — V3; AutoLine không ước giờ Andy (CA-067) | Chờ | — |
| B1 | linevue | đường găng khoá sai chỗ (N1 "sau A3–A4") | V0 kế hoạch cũ | Nhận | ALN-RPT-004 §4 đường găng v0.2 |
| B2 | linevue | cổng phase chặn bằng việc chưa cần | V0: FID-004 / EXP-002 cần model đã train | Nhận | FID-004 / EXP-002 → P3 (E8) |
| B3 | linevue | quá nhiều hạ tầng trước tín hiệu đầu | — | Nhận | EXP-004 lát mỏng · chép code theo nhu cầu (A3) |
| B4 | linevue | hỏi James gộp dữ liệu để tới A6 là muộn | — | Nhận, sau đó thay | lúc đầu PA-004 sớm → **QĐ 19** (Andy + Claude quyết, không hỏi James) |
| C1–C4 | linevue | lỗi trang tự sinh ("dữ liệu đến ." trống, bước kho / SAM 3 lệch, cột Liên quan) | V0 trên `pipeline.html` | Nhận | `progress.py` + test C1 |
| G-R1…R5 | GPT | chia theo video / vết trước; khoá holdout sha256; holdout không vào chọn model; k-fold; Hydro / LineVue chấm riêng | V1: đã có trong QĐ 15 / SRS-CS-009 | Nhận (đã có) | cổng file khoá holdout E2 |
| G-bảo vệ LVL | GPT | hook chặn `..` / junction; test âm ghi LVL | V0: chưa có test junction | Nhận | `test_hooks` junction / `..` · cổng G7 `test_no_runtime_lvl.py` |
| G-quyền OS | GPT | giới hạn quyền ghi LVL ở mức tài khoản | — | Không | §4 |
| G-tiến độ | GPT | báo cáo tiến độ chưa phản ánh đủ thực tế | V0 | Nhận | cổng kiểm bằng code thay `tay` · CT-015 khối tự sinh RPT-004 |

## 3. Kết luận + việc
- Thay đổi trong dự án: ALN-RPT-004 v0.2 (§0b) → v0.3 · `pipeline_map.yaml` (FID-000, EXP-009, CV, đường găng, P3) · `progress.py` + test · QĐ 17 (Claude = trưởng kỹ thuật, quyết theo phản biện).
- Từ bản linevue đầu (`0fd34f0`): đề xuất Y-12 (cỡ sợi) + chia gold → **QĐ 14 / 15**.
- Việc mới: không. A6 (ngân sách) để Andy quyết khi cần.

## 4. Không nhận — vì sao (để lần sau không hỏi lại)
- **Quyền chỉ đọc LVL ở mức hệ điều hành** (GPT): Andy tin #51 "a" — đủ với hook + test, không đổi quyền máy.
- **Số "626 test / 295 tệp"** (GPT): số cũ; LVL đóng băng = 625 passed + 2 skipped (SO_KE_THUA).

## 5. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v1.0 | 2026-10-29 | Tạo (Andy tin #83 "Andy_Note … tạm thời và sẽ xoá. claude xem nên copy lưu làm báo cáo riêng") — chép nguyên byte 5 bản (git + đĩa) + bảng đối chiếu từ phân tích Tin #49–#51 / ALN-RPT-004 §0b |
