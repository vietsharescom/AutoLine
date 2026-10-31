# ALN-CONS-021 — Tổng hợp tư vấn: GPT kiểm chéo FID-001 v1.2 (chia gold Hydro) trước khi code
ID: ALN-CONS-021 | Version: v0.1 | Status: DRAFT | Date: 2026-10-30
Loại: TỔNG HỢP TƯ VẤN
Liên quan: ALN-FID-001 v1.2 DONE → v1.3 DRAFT · FID-000 v0.6 · FID-005 v1.3 · FID-006 v1.0 · QĐ 25, 26, 35, 36, 51
Nguồn tư vấn: GPT — nguyên văn ở `ALN-CONS-021/` (không sửa)
Dự án: AutoLine (project_id: autoline)

## 1. Nguồn tư vấn
| Nguồn | Tệp nguyên văn (byte, sha256) | Trả lời cho câu hỏi nào (phiếu ALN-CONS-… / Andy tự hỏi: "…") | Ngày |
|---|---|---|---|
| GPT | [gpt_fid001_v12.md](ALN-CONS-021/gpt_fid001_v12.md), `47e6dbe9…` | không có phiếu; Andy phiên 6 "ĐẠY LÀ Ý KIẾN GPT CROSS CHECK FID 000" — nội dung thực là **FID-001 v1.2** (dòng 1 tệp) | 2026-10-30 |

Script kiểm (chỉ đọc): [kiem_fid001.py](ALN-CONS-021/kiem_fid001.py) — chạy `python kiem_fid001.py D:\AutoLine`; dựng lại cụm bằng BFS độc lập, không dùng union-find của `hydro.py`.

## 2. Phân tích từng báo cáo
GPT đọc FID-001 v1.2 (văn bản), **không** có CSV / tệp khoá / code (GPT dòng 327 tự nói). Verdict: "APPROVE THE SPLIT DESIGN, NOT THE CODE-READY CONTRACT". Claude đối chiếu với artefact thật (`projects/autoline/split/`, `hydro.py`, nhãn `cable_N.json`):

| Dòng | GPT nói | Claude kiểm chứng (V0, script trên) | Kết luận |
|---|---|---|---|
| 14–27 | **P0.1** cụm phải bắc cầu; test chỉ có A–B chung, C riêng | BFS độc lập: **114 cụm, trùng từng phần tử tệp khoá**; 120 khung ≥ 3 nhóm, 20 cụm ≥ 3 nhóm; 0 `anomaly_id` trùng giữa 2 cáp. Test bắc cầu **thiếu** (đúng) | Phép chia đúng; thêm test A–B–C, 3 nhóm / khung, `anomaly_id` trùng khác cáp |
| 28–38 | **P0.2** khoá nhóm khớp FID-005, join 2 chiều | thiếu trái 0 · thiếu phải 0 · trùng 0 · nhóm CSV = nhóm nhãn. Hàm khoá dùng chung đã ở FID-005 §3.1 | Đúng sẵn; FID-001 trỏ hàm chung |
| 39–52 | **P0.3** vai chọn / chấm nhập nhằng | Luật đã có (QĐ 26 (2), FID-000 v0.6 A1); câu "cấu hình cuối" dễ hiểu sai | Ghi bảng 5 lượt, 2 chế độ |
| 53–62 | **P0.4** vùng đệm theo khung / thời gian | Code: `|Δ số khung gốc| / 30` trong **cùng video** (video = cáp + mặt + lượt, nên số khung không reset trong video); bao quanh **mọi** khung vai e (cả khung sạch), không chỉ khung có box. 30 = `fps_goc` trong cấu hình dự án (giả định fps không đổi; Hydro không có timestamp) | Ghi rõ định nghĩa; thêm test khác video |
| 63–77 | **P0.5** K1 hoà | 122 khung `gan_nhat_tie_fold_nho` (đã ghi lý do trong CSV); 1.507 khung sạch nằm giữa 2 vết khác fold là bình thường của K1 | **QĐ 51: giữ** |
| 78–91 | **P0.6** sha pixel | FID §3.7 mục 5 ghi "sha tệp **+ pixel**"; `audit()` chỉ so sha **tệp** (`sha_tep`); tệp khoá không có trường pixel | **Lỗ thật** (FID ≠ code): thêm kiểm `image_content_id` |
| 92–99 | **P0.7** 3 chiều nhóm / cụm / khung | 0 khung lệch fold; 4.798 / 4.798 khung trong CSV; 32 khung không fold đều UNKNOWN | Đúng sẵn |
| 102–121 | **P0.8** một dòng / khung không biểu diễn 5 lượt | CSV **có** `drop_f0…f4` (GPT không thấy CSV) nên đủ dữ liệu; nhưng **chưa có hàm duy nhất** sinh vai: **684** khung chấm lượt e nằm trong `drop_f{e+1}` — áp nhầm cột fold chọn là mất khung chấm | **Lỗ thật**: thêm `fold_view()` |
| 122–143 | **P0.9** số 3.102 | = **cộng 5 lượt**; 2.851 khung duy nhất; 250 khung drop ≥ 2 lượt | Sửa câu chữ + bảng theo lượt |
| 144–165 | **P0.10** tái lập | `sha256` chỉ tính `fold_cum` (không timestamp); `test_split_hydro` đã so `fold_cum` với ứng viên từng phần tử | Phần lớn có; thêm sha code + tệp khoá môi trường vào tệp khoá |
| 166–176 | **P0.11** nguồn video từ tên tệp | Hydro chỉ cho video qua `file_name` trong nhãn chuyên gia; không có nguồn khác | Ghi giới hạn, không đổi |
| 177–194 | **P0.12** tệp khoá thiếu phiên bản | Tệp khoá có: fid, seed, thuật toán, K1, đệm, `fold_cum`, sha, sha nhãn, kiểm, r08, bảng lớp. Thiếu: sha manifest ảnh, sha code, tệp khoá môi trường, phiên bản khoá nhóm / K1 / đệm, R07 | Bổ sung (không đổi sha gán cụm) |
| 197–215 | **P1.1** bảng lớp × fold trộn cặp / nhóm | Hàng lớp cộng 236 = cặp; dòng "Tổng nhóm" cộng 193 = nhóm | Sửa nhãn |
| 216–223 | **P1.2** ≥ 3 / lớp / fold ≠ đủ thống kê | Đúng; §3.8 đã ghi lớp < 30 INCONCLUSIVE | Ghi rõ "khả thi ≠ đủ" |
| 224–240 | **P1.3–P1.5** `dataset_nominal`, R08, R07 giữ trạng thái riêng | Tệp khoá có `r08: ACCEPTED_RISK`; **không có** R07 | Thêm `r07: NOT_AVAILABLE` |
| 241–249 | **P1.6** 6 / 6 inventory có expected / observed / delta | `hydro.main()` so dict khớp tuyệt đối, không in bảng | Thêm bảng vào README tệp chia |
| 250–259 | **P1.7** tệp khoá ≠ train đã chặn | Đúng; FID-001 §3.7 đã ghi nối dây đợt B–D | Giữ |
| (Claude) | — | FID §3.7 bảng đầu ra ghi CSV có cột `cum`; CSV thật **không có** | Sửa FID theo tệp thật |

## 3. So sánh các báo cáo
Một nguồn (GPT), chỉ đọc văn bản. Mọi điểm "đúng sẵn" có bằng chứng từ script trên dữ liệu thật; 3 lỗ thật (hàm vai từng lượt, kiểm sha pixel, mô tả cột CSV) do so FID ↔ code ↔ tệp.

## 4. Phương án tốt nhất + kế hoạch thử nghiệm đề xuất
**FID-001 v1.3 DRAFT** — không đổi phép chia đã khoá (`fold_cum`, sha `774c59f3…`, CSV giữ nguyên):
1. `fold_view(outer_fold, mode)` một hàm duy nhất, 2 chế độ (dò hướng train 3 / chọn 1 / chấm 1; cuối train 4 / chấm 1), số liệu từng lượt (§3.3b FID).
2. Kiểm `image_content_id` khác vai (FID-005 tên hash) — code mới, tệp khoá thêm trường kết quả.
3. Sửa văn bản: bảng lớp × fold, số 3.102, cột CSV, định nghĩa vùng đệm.
4. Tệp khoá bổ sung (ghi thêm trường, không đổi `fold_cum` / sha): sha manifest ảnh, sha code, tệp khoá môi trường, phiên bản khoá nhóm / K1 / đệm, `r07`.
5. Test mới: bắc cầu A–B–C · ≥ 3 nhóm / khung · `anomaly_id` trùng khác cáp · khác video · `fold_view` 5 lượt (không khung nào vừa SCORE vừa TRAIN / SELECT, khung chấm không bao giờ DROP).

## 5. Không nhận — vì sao (để lần sau không hỏi lại)
- "Một CSV một dòng / khung không thể biểu diễn 5 lượt" (P0.8): CSV có `drop_f0…f4`, đủ dữ liệu; thiếu là **hàm** dùng chung.
- K1 hoà → REVIEW (P0.5): QĐ 51 giữ luật đã duyệt.
- Nguồn video ngoài tên tệp (P0.11): Hydro không có metadata khác; ghi giới hạn.
- "FID-005 v1.2 đã mô tả nested grouped calibration" (dòng 52): FID-005 không ghi vậy; luật ở QĐ 26 (2) / FID-000 A1 (như CONS-020 §5).

## 6. Việc tiếp theo
Andy duyệt FID-001 v1.3 → code `fold_view` + kiểm sha pixel + bổ sung tệp khoá (cùng đợt với `data` FID-005 3a-1, vì `data` dùng chung hàm khoá nhóm).

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.1 | 2026-10-30 | Tạo (phiên 6; QĐ 51 "ĐỒNG Ý CLAUDE" + "CẦN KHI NÀO HAI LÀM LUÔN") |
