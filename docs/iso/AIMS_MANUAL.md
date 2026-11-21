# AIMS_MANUAL.md — Sổ tay quản lý dự án AutoLine (ALN) | ISO/IEC 42001 + ISO 9001 Cl.7.5 + ISO/IEC/IEEE 29148 | v2.35 (v2.35 N3b hình + KTC + xác suất; v2.34 N9 notebook có giao diện hình; v2.33 G2b kho dữ liệu + chuan_cham; v2.32 test start chạy nền; v2.31 cờ K4 theo phiên CA-059; v2.30 start nhanh — bỏ T4c + progress chạy lại ở start; v2.29 §16.5 notebook từ memory vào sổ tay; v2.28 RPT-056 §J đồng bộ hệ thống cũ ↔ QĐ 389–394; v2.27 QĐ 391 / 392 K3 / K4 máy chặn; v2.26 QĐ 388 IPO × 5M §16; v2.25 QĐ 381 vòng đời §15; v2.23 QĐ 324 chuẩn đặc tả; v2.22 QĐ 321 đổi tên K1–K5; v2.21 QĐ 275 KHÔNG CHẶN — lệnh Andy; v2.20 APPROVED QĐ 161 phần §13.1 E10; v2.19 APPROVED QĐ 93 phần §8.1 / §6; v2.18 APPROVED QĐ 86 phần E4; v2.16 chờ Andy xác nhận; v2.15 APPROVED)
# Version History:
# v2.35  2026-11-20  Andy Tin #2612 / #2613: §16.5 **N3b** — kết quả chính là hình, mỗi chỉ số kèm KTC 95 % + n, có ô xác suất P(kết quả | chỉ tiêu); mẫu `notebooks/chi_tieu_xuoc.ipynb` (bản phiên 65 Andy chỉ làm chuẩn).
# v2.34  2026-11-20  Andy Tin #2611 "chuẩn xuất qua notebook có giao diện hình ảnh giống xem_chuan_xuoc.ipynb": §16.5 **N9** — khảo sát đặt chuẩn / ngưỡng có ô ① TIÊU CHUẨN (sửa → Run All) · quét ngưỡng · ④ XEM ẢNH TỪNG VÙNG; mẫu `_mau_ipo_5m.ipynb` thêm 2 ô khung.
# v2.33  2026-11-20  Andy Tin #2609 "Có làm P2–P4" (RPT-055 v2 §10): §8.4 cổng Stop thêm **G2b** độ phủ kho dữ liệu (`nhat_ky_doc.phu_kho`) · `kiem_ke` đếm cả box bỏ (`am`) · registry `data_sources.yaml` trường `chuan_cham` cho kho nhãn (S1 / S0 chuẩn vết / S0 thư mục khách / vẽ mù).
# v2.32  2026-11-20  Andy Tin #2605 "cho test chạy nền song song ở start": §11 `start` bước 4 — bộ test nhanh chạy nền ngay lệnh đầu, các bước khác làm trong lúc chờ.
# v2.31  2026-11-20  CA-059 (Andy Tin #2602 "Sửa cờ duyệt theo session_id"): §8.4 cờ quyền K4 riêng từng phiên `runs/_phien/duyet/<session_id>.json` — tệp chung `duyet.json` bị phiên song song ghi đè (Tin #2598).
# v2.30  2026-11-20  Andy Tin #2593 "ok start nhanh": §11 `start` bước 4 = bộ test nhanh (bỏ riêng T4c `test_no_runtime_lvl` ~77 s; bộ đầy đủ vẫn ở git pre-commit + `end` bước 1) · bước 5b chỉ `backlog.py`, không chạy lại `progress.py` (hook SessionStart đã chạy) · §14.4 dòng `start` sửa theo.
# v2.29  2026-11-19  Andy Tin #2579: + §16.5 BÁO CÁO PHÂN TÍCH BẰNG NOTEBOOK (N1–N8) — quy trình Andy Tin #2530–#2535 trước chỉ nằm trong memory `phan-tich-bang-notebook` (tầng 6; Sổ quy tắc xếp nhầm là sở thích M35) → chuyển vào sổ tay; memory trỏ mã A01.
# v2.28  2026-11-19  RPT-056 §J (Andy Tin #2571 "autoline phải luôn tồn tại 1 hệ thống nhất quán" · Tin #2572 "đồng ý làm ngay"): §0 thêm dòng máy chặn QĐ 391–394 (thay phần "không chặn" của QĐ 275 đúng 3 chỗ) + QĐ 109 chỉ PILOT (QĐ 389) · §1 + Sổ quy tắc `configs/quy_tac.yaml` (QĐ 393) · §6 đăng ký tệp phiên 65–66 · §8.3 K1–K5 giữ tên chính + cột tầng RPT-056 + dòng G · §8.4 viết lại đúng hook đang chạy (bản 13/11 sai từ QĐ 392) · `hook_guard` phần LVL chỉ đọc nối vào `chan_hanh_dong` · §13.4 K1–K4 → KT1–KT4 (trùng tên 5 lớp) · §16.4 chuỗi công cụ khảo sát.
# v2.27  2026-11-19  QĐ 391 / 392 (Andy Tin #2557 / #2558 — source/20261119_andy_aln_qd392_luat_phan_xu_va_gd1.md): §8.3 K3 / K4 ghi đúng thực tế + máy chặn RPT-056 GĐ 1 (hook PreToolUse `chan_hanh_dong.py` + cờ duyệt mỗi tin · git pre-commit `git_pre_commit.py`) · luật phân xử "hỏi ↔ làm".
# v2.26  2026-11-19  QĐ 388 (Andy Tin #2536 / #2537 — source/20261119_andy_aln_qd388_quy_trinh_ipo_5m.md): + §16 PHÂN TÍCH YÊU CẦU THEO IPO × 5M — thứ tự A Input → B Process → C Output, ma trận 15 ô (Material · Method · Machine · Money · Man) + nơi tra từng ô · máy ép: /khao-sat · scripts/kiem_ke.py · notebooks/_mau_ipo_5m.ipynb · tests/test_ipo_5m.py.
# v2.25  2026-11-18  QĐ 381 (Andy Tin #2388 — source/20261118_andy_aln_qd381_vong_doi_phat_trien.md): + §15 VÒNG ĐỜI PHÁT TRIỂN PILOT → BUILD → OPERATE → IMPROVE → RELEASE — định nghĩa · cổng chuyển + ai quyết · Stage 1 = OPERATE (quy trình lô không cần README EXP; QĐ 109 áp PILOT) · đo kèm vận hành · IMPROVE · RELEASE · quyền · chống thiên về kiểm chứng (CA-056). Trạng thái máy đọc: configs/lifecycle.yaml.
# v2.24  2026-11-17  QĐ 374 (Andy Tin #2205 / #2214 "cập nhật khi thay đổi hệ thống SAD. làm ngay!" — source/20261117_andy_aln_qd374_pa2_linevue_truoc.md): §8.1 thẻ nhắc + dòng nhắc phạm vi chỉ LineVue (QĐ 374) + mã T (QĐ 373) · **§8.1b danh sách đồng bộ khi đổi SAD** + máy kiểm `check_docs.sad_dong_bo_thieu()` (hook mỗi tin, `tests/test_sad_dong_bo.py`).
# v2.23  2026-11-15  QĐ 324 (Andy Tin #1687 "sửa hết lại cho phù hợp" — source/20261115_andy_aln_qd324_chuan_la_dac_ta_khong_la_hydro.md): §8.1 thẻ nhắc mục 4 (tệp 0 kiến trúc đích, chuẩn = cây lớp + đặc tả) · §8.3 K4 khớp §8.4 (hook không nối) + cổng mức tự động · E10 (c) chỉ số theo cây lớp AutoLine, OTHER báo riêng · dòng Trạng thái sửa.
# v2.22  2026-11-15  QĐ 321 (Andy Tin #1675 "đồng ý" — source/20261115_andy_aln_qd321_doi_ten_5_lop_k1_k5.md): §8 đổi tên 5 lớp kiểm soát AI L1–L5 → K1–K5 (Output · Validation · Governance · Human gate · Audit) để khỏi trùng mức tự động L1 / L2 / L3 (QĐ 320). Chỉ đổi tên, không đổi nội dung. 5 lớp là thiết kế riêng của khuôn ISO_lean_template, không phải điều khoản ISO.
# v2.21  2026-11-13  QĐ 275 (Andy Tin #1361 / #1362 "không có bất cứ chặn nào khi chưa được phép andy. không rule không chặn không cần license" — source/20261113_andy_aln_qd275_khong_chan.md): §0 mới (ĐÈ mọi mục dưới) · §3 bỏ "không làm ④ khi ③ chưa APPROVE" trừ README EXP (QĐ 109) · §8.1 thẻ nhắc + dòng nhắc · §8.2–8.4 / §9 = cảnh báo, không chặn · bỏ licence. Lệnh của Andy.
# v2.20  2026-11-07  QĐ 161 (Andy "ok" — source/20261107_andy_aln_qd161_iou_03_linevue.md): §13.1 E10 — dữ liệu LineVue: ngưỡng IoU chính 0,3 (P / R / F1 @ 0,3; AP30 khi có điểm), kèm IoU 0,5 + ghép tâm; Hydro giữ 0,5.
# v2.19  2026-11-02  QĐ 93 (Andy #724 / #725 — source/20261102_andy_aln_qd93_duyet_bo_final.md): §8.1 thẻ nhắc + dòng nhắc trỏ BỘ FINAL ALN-RPT-012 (bỏ "detector-first"); §6 đăng ký configs/bo_chot.yaml + tests/test_bo_chot.py; QĐ 92: configs/cam_dung.yaml + tests/test_cam_dung.py.
# v1.0  2026-10-28  Tạo dự án từ ISO_lean_template (`D:\ISO\ISO_lean_template`).
# v1.1  2026-10-28  A1 (LVL-RPT-041 §7.1): bổ sung chọn lọc luật LVL sau 11/10 — Q4b số tin (§11b) · hai máy (§11c) · E10 chỉ tiêu theo loại đầu ra (§13.1)
#                   · ngoại lệ dữ liệu LineVue QĐ 171 + kho dữ liệu luôn mới + manifest `usage` (§13.2); luật mới AutoLine: LVL + Auto_Label chỉ đọc,
#                   hook chặn cả lệnh shell (§8.1, §8.4) · gộp train tạm dừng (§13.2) · chép từ LVL + checkpoint (§13.4) · trường Dự án trong 5 mẫu (§4).
#                   Không mang: LVL §14 Jira, §15 báo cáo họp tuần (hỏi Andy khi cần).
# v1.2  2026-10-29  Theo SRS v0.2 / QĐ 2–4: §8.1 L3 + dòng nhắc + §13.2 D3 "gộp train có điều kiện DATA-013" (thay "tạm dừng"); D4 sửa nghĩa QĐ 36 (ảnh ngoài git).
# v1.3  2026-10-29  Góp ý AIMS 6 điểm (ALN-REF-003 GOP_Y_AIMS): §6 + §13.2 "không gộp — trừ model nền D3"; E10 (c) `other` không tính chỉ số chính;
#                   D2 `usage` = tên chuẩn duy nhất (`train_candidate`); §6 đăng ký bản chép LVL (references) + `configs/data_sources.yaml`; §8.4 kết quả kiểm hook
#                   ở PROJECT_STATUS + lỗ đã biết; hook tee / Out-File theo đích. Điểm 6 (luật phân xử) → SRS-S1-004, không sửa sổ tay.
# v1.4  2026-10-29  Phiên ALN (Andy tin #18 "Cho sửa tất cả"; ALN-REF-008 §11b / §11c, nguồn #2288–#2291): §13.1 + luật đo lường E11–E14 (7 luật LVL giữ · gỡ ràng buộc an toàn ·
#                   giá ràng buộc · trích số ghi lượt) · §6 `configs/data_sources.yaml` đã có + `docs/records/BAI_HOC_ALN.md` (khi có bài học mới) · §8.4 lỗ đã biết `git tag --list` (đã sửa M6) ·
#                   §13.2 D3 "vẽ mới theo Hydro" (M3) · D5 + N6 / N7 ghi việc phải làm.
# v2.0  2026-10-29  **APPROVED** — Andy duyệt PA-001 (phiên ALN tin #43–#46 — source/20261029_andy_aln_duyet_pa001.md, QĐ 16). Nội dung = v1.4 (+ bước start 5c / end 4c, data_table — tin #39).
# v2.1  2026-10-29  Bổ sung theo yêu cầu Andy (tin #48 — source/20261029_andy_aln_tien_do_phase_epic_cong.md): tiến độ chuẩn Phase → Epic → Cổng (§6 dòng pipeline_map) ·
#                   hook SessionStart tự sinh lại tiến độ (§8.4). Không đổi quyết định đã duyệt.
# v2.2  2026-10-29  QĐ 17 (Andy tin #50 — source/20261029_andy_aln_qd17_claude_truong_ky_thuat.md): §2 Claude AutoLine = trưởng kỹ thuật; AI / phiên LVL / dev = tham vấn. Quyết định của Andy, không cần duyệt lại.
# v2.3  2026-10-29  QĐ 18 (Andy tin #52): E10 (c) bỏ lớp `other` — chỉ 7 lớp Hydro.
# v2.4  2026-10-29  QĐ 20 (Andy tin #107 — source/20261029_andy_aln_qd20_phieu_cons_request_du_noi_dung.md): §12 C2 phiếu yêu cầu tư vấn bắt buộc 6 phần
#                   + §3 ③ luồng phiếu CONS → EXP (cần thử nghiệm) / FID (không cần). Quyết định của Andy, không cần duyệt lại.
# v2.5  2026-10-29  QĐ 23 (Andy tin #145 duyệt FID-000 v0.4): §13.1 E11-3 số chính = ghép 1–1 IoU 0,5; IoU 0,75 + ghép tâm = chẩn đoán (hết mâu thuẫn với bảng E10).
# v2.6  2026-10-30  Andy Tin #159 (source/20261030_andy_aln_dataset_xlsx_trong_data.md): §13.2 D5 + §6 — thêm **`data/DATASET_TABLE.xlsx`** (bảng Excel dataset duy nhất,
#                   chép từ ALN-RPT-003 v0.3, sinh bằng `scripts/dataset_xlsx.py`) cùng lượt với `DATASET_TABLE.md`; `--check` báo Excel cũ. Lệnh của Andy, không cần duyệt lại.
# v2.7  2026-10-30  Andy Tin #161 (source/20261030_andy_aln_so_cai_du_an.md): **§11d sổ cái dự án** `Andy_Note/Main reports/SO_CAI_AUTOLINE.md` — mục `SC-YYYYMMDD-NN`,
#                   hình theo thư mục `figs/<mã mục>_<TÊN>/`, ghi cùng lượt khi có sự kiện chính, `end` kiểm, `check_docs` kiểm link; §6 đăng ký. Lệnh của Andy, không cần duyệt lại.
# v2.8  2026-10-30  Andy Tin #163 / #164 (source/20261030_andy_aln_so_cai_cuoi_phien.md): §11d — gộp 1 sổ duy nhất toàn dự án + bản Word `Daily Reports.docx` sinh từ sổ;
#                   mỗi mục ≥ 1 hình (ưu tiên biểu đồ, chú thích "Cách đọc" + link); L7 cuối phiên hỏi Andy chi tiết cần cập nhật, không có → Claude tự ghi. Lệnh của Andy, không cần duyệt lại.
# v2.9  2026-10-30  Andy Tin #170 "làm theo chuẩn" / #172 "làm đi" (ALN-RPT-006): §6 **backlog chuẩn** `configs/backlog.yaml` — mã ALN-nnn duy nhất, trạng thái + blocked_by + DoD,
#                   máy tự tính; `pipeline.html` bảng kiểu Jira; mã CT- / PA- / A / N / F0 / cổng thôi dùng. Lệnh của Andy, không cần duyệt lại.
# v2.10 2026-10-30  Andy Tin #173 (source/20261030_andy_aln_chuan_quan_ly_du_an.md): **§14 chuẩn quản lý dự án** — backlog chuẩn (14.1) · sổ cái + Word (14.2) · bảng dataset (14.3) ·
#                   nhịp phiên (14.4) · bộ tệp copy sang dự án mới (14.5) · đưa vào khuôn D:\ISO (14.6, chờ Andy). Mẫu: BACKLOG_TEMPLATE.yaml · SO_CAI_TEMPLATE.md. Lệnh của Andy.
# v2.11 2026-10-30  Andy Tin #199 "vậy thì phải sửa tên để khg nhầm" / #200 "consutation request và report consutation" / #201 "ok": §5 + §4 + §12 tên tệp CONS bắt buộc
#                   `_CONSULTATION_REQUEST_` (phiếu gửi đi) / `_CONSULTATION_REPORT_` (tổng hợp sau tư vấn) ngay sau ngày, khớp dòng `Loại:`; check_docs chặn. CONS-001…010 đổi tên (NAME_MAP). Lệnh của Andy.
# v2.12 2026-10-30  QĐ 30 (Andy Tin #254): §6 đăng ký tệp bộ chặn rò ALN-FID-013. Lệnh của Andy.
# v2.18 2026-11-02  QĐ 86 (Andy #626 "các đề xuất này andy duyệt", CA-021): §13.1 **E4 thu hẹp** — khoá tiêu chí / config / số §4 / kết luận §5; cho bổ sung hình vẽ lại từ chính tệp kết quả, §6 đánh giá, Word (phiên bản phụ, lịch sử ghi "không đổi số"). check_docs: EXP DONE phải có hình trong figs/ (hoặc "Không có hình: <lý do>") + "## 6. Đánh giá".
# v2.17 2026-11-01  QĐ 66 (Andy #414 / #416): §11d sổ cái **cập nhật liên tục cùng lượt**, máy chặn `check_docs.so_cai_thieu` + khối tự sinh Phần A (`progress.py`) + dòng nhắc; L7 cuối phiên chỉ rà; `Daily Reports.docx` **chỉ khi Andy yêu cầu** (§11d, §14.2 R6). Lệnh của Andy.
# v2.16 2026-11-01  Hệ quả ALN-FID-003 v1.2 code (ALN-036, Andy Tin #381 "bắt tay vào làm"): §6 đăng ký `normalize.py`, `configs/transformations.yaml`, `tests/test_normalize.py`. **Chờ Andy xác nhận.**
# v2.15 2026-10-31  Andy hàng đợi #268 "ghi vào quy định hệ thống từ đây bắt buộc phải bám theo html và cập nhật báo cáo": §14.0 L8 (trước việc: thuộc bước; sau việc: dang_lam + sinh lại pipeline.html; cập nhật ALN-RPT-008; ô James J01–J21). **APPROVED v2.13–v2.15 — QĐ 55 (Andy "ok hết").**
# v2.14 2026-10-31  QĐ 54 (Andy "thực hiện cho dự án autoline này đúng bài quản lý dự án này"): §14.0 quản lý theo lưu đồ pipeline — luật L1–L7, epic theo bước, một nguồn thứ tự `quy_trinh` (ALN-REF-012).
# v2.13 2026-10-31  Hệ quả ALN-FID-005 v1.3 đợt 3a-2 (Andy "làm 3a-2"): §6 đăng ký `manifest`, `provenance`, `prep`, test + `tests/mutation_3a2/`; §13.1 cấu trúc lượt `runs/<mã>/run-<run_id>/` + `RUN_INFO_<run_id>.json`, E3 không ghi đè.
# Trạng thái: **v2.23** (QĐ 324, 2026-11-15) — các bản v2.13–v2.23 là lệnh / QĐ của Andy ghi ở từng dòng lịch sử; bản APPROVED theo duyệt riêng gần nhất: v2.20 (QĐ 161). *(Dòng cũ ghi "APPROVED v2.12; v2.13 chờ" — lạc hậu.)* NGUỒN DUY NHẤT cho "làm thế nào, ghi ở đâu, đặt tên gì, ai chịu trách nhiệm".
# Chuẩn chỉ dùng làm khung, không xin chứng nhận.
# ============================================================================

## 0. QĐ 275 — KHÔNG CHẶN (ĐÈ mọi mục dưới khi mâu thuẫn; Andy Tin #1362, 2026-11-13)
Andy nguyên văn: *"không có bất cứ chặn nào khi chưa được phép andy. không rule không chặn không cần license"*.
| | Nội dung |
|---|---|
| **Chỉ dừng hỏi Andy khi** | commit · push · xoá / di chuyển tệp · tiêu tiền (QĐ 201) · gửi ra ngoài · chạy **PILOT** khi README chưa được Andy duyệt (QĐ 109 — **chỉ PILOT**, QĐ 389; OPERATE / phân tích lại không cần README) |
| **Máy chặn — Andy duyệt (QĐ 391–394, thay phần "không chặn" của QĐ 275 cho đúng các dòng này)** | (a) hook PreToolUse chặn commit · push · xoá · di chuyển · ghi ngoài dự án khi tin Andy chưa mở quyền — **bảo vệ quyền Andy, không chặn Andy** · (b) git pre-commit: test đỏ → không commit · (c) **cổng Stop** (QĐ 394): **chỉ khi đang `/khao-sat`**, chặn Claude báo "XONG / kết luận" khi chưa mở đủ nguồn hạng đầu (G2) hoặc báo cáo thiếu trích dẫn (G3); thoát có ghi lý do. Ngoài 3 dòng này: vẫn "không chặn" như QĐ 275 · chi tiết §8.4 |
| **Luôn giữ (Andy đặt)** | gold không bao giờ train · nhãn + số LineVue v1.5 khoá (QĐ 92) |
| **Hết chặn — chỉ còn cảnh báo / gợi ý** | "phải có SRS / FID APPROVED / có trong pipeline.html / chờ Andy nói làm" · "phải ra QĐ mới đổi hướng" · check_docs · sổ cái · bộ FINAL (`test_bo_chot`) · đăng ký §6 · tên hồ sơ · leak_guard với mã không thuộc gold / QĐ 92 (báo `WARN`, làm tiếp) · licence (không cần) · tải > 1 GB |
| **Vẫn làm (để Andy theo dõi)** | ghi PROJECT_STATUS · hàng đợi · sổ cái · pipeline · báo cáo — thiếu thì báo, **không dừng việc** |
| **QĐ cũ / bộ FINAL / kế hoạch** | là ghi kết quả + hướng lúc đó, không phải rào chặn; Andy duyệt hướng mới → QĐ mới tự thay phần cũ (ghi "thay phần X của QĐ Y"), không cần QĐ sửa riêng |
Chữ "bắt buộc / cấm / chặn / không được" ở các mục dưới, nếu không thuộc 3 dòng đầu bảng này, đọc là **"nên — cảnh báo"**.

## 1. BỘ TÀI LIỆU NỀN (chỉ chừng này — thêm loại mới phải sửa sổ tay này trước)
| Tài liệu | Trả lời | Ai sửa | Ai duyệt |
|---|---|---|---|
| [SRS.md](SRS.md) | **Làm CÁI GÌ, vì sao** — vấn đề, mục tiêu BO, yêu cầu SRS-…, truy vết (cột FID + Trạng thái), ràng buộc, rủi ro | Claude | Andy |
| [SOFTWARE_ARCHITECTURE.md](SOFTWARE_ARCHITECTURE.md) | **Làm THẾ NÀO** — tầng, lưu đồ, luật tuyệt đối, code ở đâu, thiết kế theo tầng | Claude | Andy |
| `AIMS_MANUAL.md` (file này) | **Làm việc ra sao** — vai trò, trình tự, hồ sơ, đặt tên, phiên bản, lưu trữ, kiểm soát AI | Claude | Andy |
| [PROJECT_STATUS.md](../../PROJECT_STATUS.md) | **Đang ở đâu** — trạng thái, việc mở, quyết định, sai sót (CA), lịch sử | Claude | Andy xem đầu / cuối phiên |
| [CHANGELOG.md](../../CHANGELOG.md) | Thay đổi nào, khi nào, mã gì | Claude | — |
| `configs/quy_tac.yaml` — **Sổ quy tắc** (QĐ 393, v2.28) | **Quy tắc nào đang nạp vào Claude** — mỗi quy tắc tự nạp (CLAUDE.md · thẻ nhắc · memory) một dòng: nguồn QĐ · tầng thẩm quyền · phạm vi vòng đời · chiều · nơi nạp · bộ kiểm; ngân sách ký tự. **Không tạo luật** — chỉ ghi luật đã có ở QĐ / CLAUDE.md / AIMS | Claude (thêm / sửa dòng khi luật đổi) | Andy (rút / gộp luật) |
| `CLAUDE.md` | Hợp đồng vận hành Claude đọc mỗi phiên — 10 phần, thứ bậc thẩm quyền §2 (dưới QĐ + MASTER / AIMS / SAD / SRS), bảng nguồn sự thật §4 (Andy Tin #2420) · chỉ thị gốc `docs/operations/MASTER_EXECUTION_DIRECTIVE.md` | Claude | — |
Dự án dùng code nền ở repo khác → thêm `docs/iso/<TEN>_REFERENCES.md` (đường dẫn @ commit, chỉ đọc) vào bảng này, `ISO_ALLOWED` của `scripts/check_docs.py` và bước so hash ở `start`.

## 2. VAI TRÒ
| Vai trò | Ai | Quyền / trách nhiệm |
|---|---|---|
| Chủ dự án | **Andy Phan** | Quyết định cuối: phạm vi, yêu cầu, tiêu chí, chuẩn đánh giá; duyệt SRS / FID / quyết định; cho phép commit / push / xoá / gửi ngoài |
| **Trưởng kỹ thuật** + lead developer | **Claude AutoLine** (QĐ 17) | Viết tài liệu, code, test, đo; ghi hồ sơ; **kiểm tra, nghiên cứu, kết luận kỹ thuật đúng / sai** mọi báo cáo / đề xuất / phản biện; quyết thay đổi kế hoạch kỹ thuật (ghi lý do + báo Andy); chủ động cảnh báo; **không** vượt L4 và không đổi QĐ / tiêu chí Andy đã duyệt |
| Tham vấn / kiểm chéo | GPT / Grok / Copilot · phiên Claude LVL · dev khác | Chỉ ý kiến; Claude AutoLine kiểm từng ý (V0 / V1 / SAI / V3 — §12 C4); đồng ý với nhau ≠ kiểm chứng |
| Bên giao đề / khách | **James** (đề bài — 3 slide 09/10, `docs/records/source/20261009_james_slides/`) · khách dữ liệu: LineVue | Đề bài, dữ liệu, trả lời câu hỏi mở; không quyết kỹ thuật |

## 3. TRÌNH TỰ LÀM VIỆC (bắt buộc, kể cả việc nhỏ có đụng code / số đo)
```
① GHI VIỆC      → PROJECT_STATUS "VIỆC MỞ" (PA / CT / TP)
② CÓ YÊU CẦU?   → truy về ≥ 1 dòng SRS-…, mà dòng đó truy về một tệp trong docs/records/source/; chưa có → thêm vào SRS (DRAFT) → Andy duyệt
③ ĐẶC TẢ        → việc cần ý kiến ngoài (§12 C1): phiếu ALN-CONS §1 đủ 6 phần (QĐ 20) → trả lời → đối chiếu → rồi mới:
                   tính năng / code (không cần thử nghiệm): ALN-FID → Andy APPROVE (+ thiết kế vào SOFTWARE_ARCHITECTURE §5)
                   phép đo / thí nghiệm: thư mục experiments/ALN-EXP-…/README.md mục 1–2 (kế hoạch + tiêu chí chốt TRƯỚC) → Andy APPROVE
④ LÀM           → code ở src/ + tests
⑤ KIỂM          → test xanh + check_docs sạch; phép đo → chạy bằng `scripts/run_exp.py` (tự ghi RUN_INFO), số V0
⑥ GHI KẾT QUẢ   → README thí nghiệm mục 4–6 (kết luận ĐẠT / KHÔNG ĐẠT theo tiêu chí ③) → Status DONE; SRS cột FID + Trạng thái; FID → DONE
⑦ ĐÓNG          → CHANGELOG → Andy confirm → commit `<loại>(ALN): … [mã]` → PROJECT_STATUS → cuối phiên ALN-SES, cuối ngày ALN-DAY
```
~~Không làm ④ khi ③ chưa APPROVE.~~ **QĐ 275:** trình tự trên là **gợi ý**, không chặn — chỉ **chạy thử nghiệm** (giai đoạn PILOT) cần README Andy duyệt (QĐ 109) — **lô vận hành OPERATE theo §15.4, không cần README**; code / tài liệu / FID làm luôn, báo Andy. Sửa tài liệu / chính tả thuần → bỏ ②③. Bước nào fail → ghi PROJECT_STATUS, báo Andy, làm tiếp phần còn làm được.

## 4. HỆ THỐNG HỒ SƠ — loại nào, ghi gì, khi nào, ở đâu
| Loại hồ sơ | Mã / tên tệp | Khi nào viết | Nội dung tối thiểu | Ở đâu |
|---|---|---|---|---|
| **Báo cáo phiên** | `ALN-SES-YYYYMMDD-NN.md` (NN = phiên thứ mấy trong ngày) | **cuối mỗi phiên** (`end`) | 1 Tóm tắt · 2 Đã làm (tệp tạo / sửa, lệnh chạy, test) · 3 Quyết định · 4 Việc tiếp · 5 Rủi ro / mang sang | `docs/records/sessions/YYYY-MM/` |
| **Báo cáo hằng ngày** | `ALN-DAY-YYYYMMDD.md` | **cuối ngày làm việc** | các phiên trong ngày (link SES) · việc xong / chưa xong · số đo mới (link EXP) · kế hoạch ngày mai · cần Andy quyết | `docs/records/daily/YYYY-MM/` |
| **Đặc tả tính năng / code** | `ALN-FID-NNN_YYYYMMDD_TEN.md` | trước khi làm | mẫu `docs/features/FID_TEMPLATE.md` | `docs/features/` |
| **Thí nghiệm / đánh giá** (một thư mục) | thư mục `ALN-EXP-NNN_YYYYMMDD_TEN/` (README.md · config.yaml · RUN_INFO.json · results/ · figs/ · report_vX.Y.docx) | **mở thư mục trước khi chạy**, điền kết quả khi xong | mẫu `experiments/EXP_TEMPLATE.md` (§13.1) | `experiments/` (trong git); phần nặng `runs/ALN-EXP-NNN/` ngoài git |
| **Báo cáo tổng hợp / gửi người khác** | thư mục `ALN-RPT-NNN_YYYYMMDD_TEN/` (README.md + figs/ + `_vX.Y.docx`) | khi cần tổng hợp / gửi khách | tóm tắt cho người đọc đó; số trích từ EXP (link) | `docs/records/reports/` |
| **Quyết định lớn** | `ALN-DEC-NNN_YYYYMMDD_TEN.md` | khi Andy chốt điều đổi phạm vi / kiến trúc / chuẩn | bối cảnh · phương án · quyết định · ai, ngày · hệ quả | `docs/records/decisions/` |
| **Tư vấn kiểm chéo** (AI khác / dev) | `ALN-CONS-NNN_YYYYMMDD_CONSULTATION_REQUEST_TEN.md` (phiếu gửi đi) / `ALN-CONS-NNN_YYYYMMDD_CONSULTATION_REPORT_TEN.md` (tổng hợp sau tư vấn) + thư mục nguyên văn `ALN-CONS-NNN/` | khi cần ý kiến ngoài cho quyết định khó (§12) | mẫu `consultations/CONS_TEMPLATE.md` | `docs/records/consultations/` |
| **Thẻ dataset** | `ALN-DS-NNN_YYYYMMDD_TEN.md` | khi đưa một bộ dữ liệu vào dự án | mẫu `datasets/DS_TEMPLATE.md` | `docs/records/datasets/` (dữ liệu ở `data/raw/<tên>/`, ngoài git) |
| **Tài liệu tham khảo** | `ALN-REF-NNN_YYYYMMDD_TEN.md` (+ thư mục tệp gốc `ALN-REF-NNN/`) | khi Andy `lưu tham khảo` / xử lý inbox | mẫu `references/REF_TEMPLATE.md` | `docs/records/references/` |
| **Biên bản họp** | `ALN-MOM-YYYYMMDD-NN.md` | sau họp | người dự · nội dung · quyết định · việc (PA / CT / TP) | `docs/records/meetings/` |
| **Bản đã gửi ra ngoài** | thư mục `YYYYMMDD_<MÃ>/` (bản chép y nguyên) | **cùng lượt** Andy báo đã gửi | tệp đã gửi + 1 dòng ở `docs/records/sent/SENT_LOG.md` | `docs/records/sent/` — **không bao giờ sửa** |
| Việc / câu hỏi / sai sót / quyết định nhỏ | PA / CT / TP / CA-NNN | ngay khi phát sinh | — | `PROJECT_STATUS.md` |
| Thay đổi tệp | dòng CHANGELOG | mỗi thay đổi | ngày · việc · mã | `CHANGELOG.md` |
| Đổi tên / chuyển chỗ tệp | dòng NAME_MAP | **cùng commit** với lần đổi tên | tên cũ → tên mới · ngày · lý do · commit | `docs/records/NAME_MAP.md` |
**Báo cáo phiên / ngày — chuẩn "sống + bất biến":** trạng thái HIỆN TẠI là tài liệu sống, sửa đè (`PROJECT_STATUS.md`); hồ sơ TỪNG PHIÊN / TỪNG NGÀY là bất biến, mỗi phiên một tệp, không sửa (ISO 9001 §7.5.3), gom theo loại rồi **theo tháng**; tệp sống chỉ trỏ link tới tệp bất biến, không chép lại.
**Trường Dự án:** 5 mẫu (FID, EXP, CONS, DS, REF) có dòng `Dự án: AutoLine (project_id: autoline)` ngay dưới header — một repo có thể chứa nhiều `project_id` về sau; dữ liệu / kết quả không lẫn giữa dự án.
**Số thứ tự NNN:** mỗi loại một dãy riêng, tăng dần, không dùng lại số đã cấp. Tra số kế tiếp ở [INDEX.md](../records/INDEX.md).

## 5. ĐẶT TÊN, MÃ PHIÊN BẢN, TÊN CŨ / TÊN MỚI
**Tên tệp:** chữ HOA không dấu cho phần TEN, nối `_`, không dấu cách; ngày `YYYYMMDD` = ngày tạo (không đổi khi sửa). Nguồn đầu vào giữ tên gốc.
**Tên tệp CONS (Andy Tin #199–#201):** ngay sau ngày bắt buộc ghi loại — `_CONSULTATION_REQUEST_` = phiếu gửi đi (`Loại: PHIẾU YÊU CẦU`) · `_CONSULTATION_REPORT_` = báo cáo tổng hợp sau tư vấn (`Loại: TỔNG HỢP TƯ VẤN`). Vd `ALN-CONS-009_20261030_CONSULTATION_REQUEST_CHIA_GOLD_HYDRO.md` → `ALN-CONS-010_20261030_CONSULTATION_REPORT_CHIA_GOLD_HYDRO.md`. Tên lệch dòng `Loại:` → check_docs báo lỗi.
**Header bắt buộc** (FID, EXP, RPT, DEC — dòng 2 và 3):
```
ID: ALN-<LOẠI>-NNN | Version: vX.Y | Status: DRAFT / APPROVED / DONE / SUPERSEDED | Date: YYYY-MM-DD
Truy vết: SRS-… [, SRS-…]   (EXP thêm: FID ALN-FID-NNN)
```
SES / DAY / MOM: dòng 2 `ID: ALN-SES-YYYYMMDD-NN | Date: YYYY-MM-DD` (không cần Truy vết).
**Mã phiên bản `vX.Y`:**
| Tình huống | Version | Status |
|---|---|---|
| Bản nháp đầu | v0.1 | DRAFT |
| Sửa nháp (chưa duyệt) | v0.2, v0.3… | DRAFT |
| Andy duyệt | **v1.0** | APPROVED |
| Sửa nhỏ sau duyệt (chữ, làm rõ, không đổi nội dung quyết định) | v1.1, v1.2… | APPROVED (ghi dòng lịch sử) |
| Đổi nội dung đã duyệt (yêu cầu, tiêu chí, quyết định) | v2.0 | DRAFT → Andy duyệt lại |
| Hết hiệu lực | giữ số cuối | SUPERSEDED — thay bằng `<mã>` |
Mỗi lần đổi version: thêm dòng lịch sử (version · ngày · thay đổi). Bản Word / PDF xuất ra mang đúng version: `<tên>_vX.Y.docx`; bản đã gửi đi là bản đóng băng trong `sent/`.
**Tên cũ / tên mới:** đổi tên hoặc chuyển chỗ tệp → `git mv` + **một dòng trong [NAME_MAP.md](../records/NAME_MAP.md)** cùng commit + sửa mọi liên kết trỏ tới tên cũ. Mã tài liệu (ID) **không bao giờ đổi** khi đổi tên tệp.
**Mã trong văn bản:** BO-NN · SRS-<TẦNG>-NNN (tầng do SRS của dự án định nghĩa) · Q-n trong CONS · ACC-NN · OPN-NN · R-PNN · CA-NNN · PA / CT / TP-NNN.
**Commit:** `<feat|fix|docs|test|chore>(ALN): <mô tả> [<mã>]`. **Cấm:** tên "master / final / synthesis / new / copy".

## 6. LƯU TRỮ — BẢNG ĐĂNG KÝ MỌI ĐƯỜNG DẪN (không có ở đây = thừa → xoá hoặc đăng ký)
Mọi tệp / thư mục giữ lại đều có ý nghĩa, có liên kết và có người cập nhật. `check_docs.py` báo tệp không thuộc dòng nào.

| Đường dẫn | Ý nghĩa | Liên kết từ | Ai cập nhật · khi nào |
|---|---|---|---|
| `CLAUDE.md` | hợp đồng vận hành Claude đọc mỗi phiên (tệp CLAUDE.md DUY NHẤT — không đặt CLAUDE.md ngoài gốc) | tự nạp | Claude · khi bộ tài liệu đổi; đổi nội dung = Andy duyệt (Tin #2420) |
| `README.md` | lối vào: cái gì ở đâu | — (trang đầu) | Claude · khi bộ tài liệu đổi |
| `PROJECT_STATUS.md` | trạng thái, việc mở, quyết định, sai sót, lịch sử | CLAUDE.md, README, start / end | Claude · đầu / cuối phiên, sau mỗi hạng mục |
| `CHANGELOG.md` | nhật ký thay đổi có mã | README, §4 | Claude · mỗi thay đổi |
| `.gitignore` | giữ `data/ models/ runs/ _inbox/` ngoài git | §6 | Claude · khi thêm loại dữ liệu |
| `requirements.txt` | thư viện chạy test (`pytest`, `pyyaml`) | §9 | Claude · khi thêm thư viện |
| `requirements.lock` | phiên bản ghim chính xác cho code đo (numpy, scipy, pillow, pycocotools, opencv) — đổi = cấu hình chấm khác | FID-005 v1.3 §3 | Claude · khi đổi môi trường, Andy biết |
| `pyproject.toml` | khai package `autoline` (src layout) + cấu hình pytest | SOFTWARE_ARCHITECTURE §4b | Claude · khi thêm package / phụ thuộc |
| `configs/backlog.yaml` · `configs/BACKLOG_TEMPLATE.yaml` *(mẫu dự án mới — §14.5)* · `scripts/backlog.py` · `tests/test_backlog.py` | **BACKLOG — nguồn duy nhất của kế hoạch** (chuẩn Jira / WBS, ALN-RPT-006, Andy Tin #170 / #172): mỗi việc **một mã `ALN-nnn`** (dải theo epic) · loại Epic / Story / Task / Decision (sub-task = cha là Story) · trạng thái Backlog / To Do / In Progress / Waiting Andy / Blocked / Done · cha · người · `blocked_by` · DoD · tài liệu · mã cũ · `kiem` (máy tự tính Done; To Do ↔ Blocked theo `blocked_by`; Epic Done khi mọi việc con Done; Done không `kiem` phải có `xac_nhan`). `progress.py` vẽ bảng backlog đầu `pipeline.html` (nhóm Waiting Andy trên cùng, lọc theo trạng thái / chữ). **Claude nói về việc luôn kèm mã ALN**; việc mới = mã kế tiếp trong dải epic; mã CT- / PA- / A1 / N2 / F0 / cổng cũ thôi dùng (tra ngược ALN-RPT-006 §4) | `start` 5b · `end` 4b · `pipeline.html` | Claude · khi việc đổi trạng thái / có việc mới |
| `configs/pipeline_map.yaml` · `scripts/progress.py` · `tests/test_progress.py` | bản đồ pipeline + kế hoạch + **phase → epic → cổng** (nguồn) → sinh khối tự động ALN-RPT-001 + `docs/records/Andy_Note/Main reports/pipeline.html` (cạnh sổ cái — Andy Tin #165; tự chạy mỗi lần mở phiên); `--plan` cho `start`. Luật tiến độ: epic XONG khi mọi cổng đạt; phase QUA khi mọi epic trong phase xong; cổng `tay` chỉ đổi `dat: true` khi có người xác nhận (ghi `xac_nhan`) | README, `start`, `end` | Claude · mỗi `end` và khi thêm EXP / FID |
| `src/autoline/geometry.py` · `src/autoline/masks.py` · `src/autoline/score.py` · `src/autoline/stats.py` · `src/autoline/data.py` · `tests/test_geometry.py` · `tests/test_masks.py` · `tests/test_score.py` · `tests/test_score_v08.py` *(FID-000 v0.8 §3.15, canary C29–C39)* · `tests/test_exp029.py` *(ALN-EXP-029 v0.7: hàm thuần tầng A / B, ánh xạ lớp 4 ↔ Hydro 7, luật quyết §2.5)* · `tests/test_stats.py` · `tests/test_data.py` · `tests/test_data_hydro.py` · `tests/mutation_3a1/` *(script phá thử T3, chạy tay: `python tests/mutation_3a1/mut_b2.py D:\AutoLine`)* | **code đo đợt 3a-1** ALN-FID-005 v1.3 (ALN-040): hình học box / mask, quy ước toạ độ một bản, chính sách mask rỗng · thước FID-000 v0.6 (ghép, chỉ số, cổng, báo cáo) · bootstrap KTC; canary `005.G*`, `005.M*`, `005.S*`, `005.ST*`, `005.GA*`, C01–C28 | FID-005, SO_KE_THUA §A | Claude · khi đổi quy ước / chép thêm (FID mới) |
| `src/autoline/manifest.py` · `src/autoline/provenance.py` · `src/autoline/prep.py` · `tests/test_manifest.py` · `tests/test_provenance.py` · `tests/test_prep.py` · `tests/mutation_3a2/` *(script phá thử T3, chạy tay trên BẢN CHÉP repo: `python tests/mutation_3a2/mut_c1.py <bản chép>`)* | **code bảo vệ đợt 3a-2** ALN-FID-005 v1.3 (ALN-040): manifest ảnh khách (`usage`, vai trò, hash một lần đọc, ghi nguyên tử) · provenance 2 tầng `SCHEMA_VALID` / `LINEAGE_VERIFIED` · chuẩn bị ảnh, mask từ manifest dẫn xuất FID-003, cổng K5; canary `005.MF*`, `005.P*`, `005.PR*`, `005.R*` | FID-005, SO_KE_THUA §A | Claude · khi đổi hợp đồng (FID mới) |
| `src/autoline/normalize.py` · `configs/transformations.yaml` · `tests/test_normalize.py` | **chuẩn hoá ảnh Hydro** ALN-FID-003 v1.2 (ALN-036): 4 vùng `M_CORE` / `M_EXT` / `U` / `BG` bằng màu (không model, không đọc nhãn) · tô chỉ `BG` · trạng thái PASS / REVIEW / FAIL · danh mục phép biến đổi bất biến (hash nội dung) · hợp đồng ghi PNG · dựng lại tất định · manifest `derived` ghi nguyên tử · báo cáo loại trừ; canary `t003_N*` | FID-003 | Claude · khi đổi cấu hình = `transformation_id` mới |
| `src/autoline/split/linevue.py` · `scripts/cvat_09.py` · `tests/test_split_linevue.py` | chia LineVue theo trọn video ALN-FID-002 v0.6 (QĐ 153 / 154 / 155): vai train / nghiệm thu `_09` / test `_14` · chọn ~10 khung `_09` · chấm điểm trúng / sót / thừa · sổ đọc (`_14` một lần) · gần trùng giữa video; khoá `projects/autoline/split/linevue/` | FID-002 | Claude · khi đổi phép chia (phiên bản FID mới) |
| `scripts/nghiem_thu_09.py` | nghiệm thu LineVue `_09` một lần (ALN-030 · QĐ 156 · FID-002 §3.4): khoá sha cấu hình / model / prompt → nháp pipeline v0 qua `stage1_lo.nhap` (chỉ cho qua đúng 10 khung `_09` đã khoá, `_14` vẫn chặn) → `cham_diem` → `runs/ALN-030/` + hình | FID-002 | Claude · chạy một lần (đã chạy 06/11) |
| `src/autoline/split/hydro.py` · `tests/test_split_hydro.py` · `configs/projects/autoline.project.yaml` | chia gold Hydro ALN-FID-001: 6 kiểm toàn vẹn, tệp khoá `projects/autoline/split/` | FID-001, ALN-028 | Claude · khi đổi tham số chia (phiên bản FID mới) |
| `scripts/cvat_t8.py` · `tests/test_cvat_t8.py` | **T8 round-trip CVAT** bộ lớp (FID-007 §4 T8 + T12a, bước 2, QĐ 55): `tao` project thử `ALN-T8` (nhãn từ `classes.cvat_labels`) · `kiem` đọc lại + kiểm · `xoa --chac`; Andy chạy (biến `ALN_CVAT_*`); kết quả `runs/ALN-043/t8/` | FID-007, ALN-043 | Claude · khi đổi cấu hình nhãn CVAT |
| `scripts/cvat_t11.py` · `tests/test_cvat_t11.py` | **T11 pilot LineVue trên CVAT local** (FID-007 §3.7, ALN-044, Andy #535 "làm cvat" thay `ve.html`): `tao --vong N` project `ALN-T11 vòng N` (7 lớp + `bat_dinh` mã người D1b + thẻ `ca_anh` không lỗi / mờ / 6 vướng / ghi chú) + task 25 ảnh `runs/ALN-044/pilot/danh_sach.json` không đề xuất GPT · `kiem --vong N` → `runs/ALN-044/cvat/vong<N>.json` + còn thiếu | FID-007, ALN-044 | Claude · khi đổi cấu hình nhãn / thiết kế T11 |
| `src/autoline/stage1.py` · `tests/test_stage1.py` · `scripts/stage1_lo.py` · `configs/stage1_nhap.yaml` · `docs/features/figs/ALN-FID-009/ve_phan_a.py` | **Stage 1 CVAT phần A** (FID-009 v0.2, QĐ 131): hàm thuần — cấu hình nháp khoá (sha / lô) · box_id · nhãn CVAT `nhap` + lớp + `bat_dinh` với `loai_bo` (lý do xoá bắt buộc) · CVAT ↔ nội bộ (points + rotation, CA-024) · khứ hồi T1 · đếm thao tác T2 / T4 · chọn lô phân tầng + guard T3 · nhật ký active / idle · báo cáo lô N7 / N8. Script `stage1_lo.py chon / nhap / tao / khu_hoi / keo --lo Lnn` → `runs/STAGE1/lo_<id>/` (nháp theo `configs/stage1_nhap.yaml` khoá tạm: U2 + top 7 + dải cáp k = 8, GPT 1 lượt, lớp để trống) |
| `configs/domains/cable/catalog.yaml` · `configs/domains/cable/catalog.lock.json` · `configs/domains/cable/profiles/hydro7.yaml` | **Bộ lớp linh động** (QĐ 84, CONS-034 B02–B04): gói `cable` = danh mục (7 lớp Hydro đọc từ manifest + vòng đời / cha / lớp mới) + khoá định danh (class_id → tên + mức, bất biến) + hồ sơ `hydro7` (bật 7). Template cho gói ngành khác | FID-007 v1.7, ALN-041 | Chuyên gia (lớp mới) · Claude chạy `taxonomy.ghi_khoa_catalog()` khi thêm lớp |
| `src/autoline/taxonomy.py` · `tests/test_taxonomy.py` | Lớp trên `classes.py`: `load_catalog` (bất biến id / tên / mức) · `load_ho_so` · `chieu` (nhãn gốc → nhãn hồ sơ, lớp không bật → `out_of_scope`) · 5 trạng thái + `TU_D1B` · `target` (not_defect = vùng âm, còn lại bỏ qua, `not_assessed` theo ảnh–lớp) · `cvat_labels` (+ other, not_defect) · `kiem_tuong_thich`; `declare.tao_m1_ho_so`. Test = checklist N1–N12 CONS-034 §4.2 | FID-007 v1.7, CONS-034 | Claude · khi đổi B01–B18 |
| `scripts/chon_e2_e3.py` · `tests/test_chon_e2_e3.py` · `configs/loai_gold_lvl_v1_50_anh.json` (chỉ tên + sha 50 ảnh Gold LVL để loại, không nhãn — SO_KE_THUA §C) | **Chọn + khoá tập ảnh E2 / E3** (ALN-135, Gate 2, QĐ 91 D10 / QĐ 99): kho LineVue bỏ video gold / cách ly (gold_registry) · loại pilot T11 + 50 ảnh Gold LVL (chỉ tên) + ảnh cùng lượt cách ≤ 30 khung · ≤ 3 ảnh / lượt ở cụm khác nhau · E2 10 ảnh (mỗi ảnh một video) · E3 20 ảnh ≥ 8 video · kiểm leak_guard R20 / R18 + cụm / khoảng khung → `runs/ALN-135/e2_e3_danh_sach.json` + `.sha256` | ke_hoach_E1_E3 §1.2 / §1.4 / §1.6 | Claude · khi đổi luật chọn |
| `scripts/bam_gio.py` · `tests/test_bam_gio.py` | **Bấm giờ từng ảnh E2 / E3** (D7, QĐ 91; X8 QĐ 93): pha BOX → MASK, tạm dừng không tính giờ, bỏ ảnh có lý do, chạy tiếp bỏ ảnh đã ghi; kiểm sha danh sách khoá → `runs/ALN-135/gio_<tap>.jsonl` | ke_hoach_E1_E3 §1.2 / §1.5 | Claude · khi đổi cách ghi giờ |
| `scripts/cvat_e3.py` | **Gold E3 trên CVAT local** (QĐ 112 bước 1): kiểm sha danh sách E2 / E3 + 20 ảnh → project + task 20 ảnh E3 vẽ mù (nhãn / cờ / đọc annotation dùng lại `cvat_t11`) · `kiem` → `runs/ALN-135/cvat/e3.json`. Gold E3 không bao giờ train |
| `scripts/cvat_crushed.py` · `tests/test_cvat_crushed.py` | **ALN-176 xem lại 139 box crushed** (QĐ 138, ALN-RPT-021): đọc 5 bộ nhãn khoá theo `data_sources.yaml` (kiểm sha; gold E3 ghi sổ chung `so_doc_gold.jsonl`, không chấm) → project + task CVAT chỉ box crushed (2 nhãn crushed / long scratch) + khứ hồi · `kiem` khớp box theo hình → `runs/ALN-176/ket_qua.json` · `khoa` → nhãn bản mới `runs/ALN-176/cvat/<bo>_khoa_<ngày>_qd138.json` (bản cũ giữ) |
| `src/autoline/vlm_gateway.py` · `configs/vlm_gateway.yaml` · `configs/cong_lop.yaml` · `tests/test_vlm_gateway.py` | **Cổng VLM** (FID-026 v0.3, QĐ 331–333): T28a lõi (tên lớp khoá cây lớp v1.1 · schema strict · gọi lại → UNCERTAIN · trần USD · log · `quyet_dinh` Decision Policy — pha 2, chưa dùng) + T28c `AdapterOpenAI` (khoá đọc lúc chạy, không in / ghi). Cấu hình mặc định 0 USD; EXP dùng cấu hình riêng có README + USD duyệt |
| `src/autoline/ap_chuan.py` · `tests/test_ap_chuan.py` | **QĐ 378 (EXP-141 B0b):** áp chuẩn LineVue v0.2 (QĐ 372) — mọi ngưỡng đọc từ `configs/chuan_v02_khoa.yaml` (Sổ DT15), quyền từ `decision_spec.yaml` (DT09); test: số QĐ 372 không nằm trong code, đổi YAML → kết quả đổi, tương đương lô 2 |
| `configs/chuan_v02_khoa.yaml` | **Chuẩn LineVue "là lỗi" (QĐ 372 → 379 / 380):** Ngưỡng 1 `buoc_2_la_loi` (≥ 88) · Ngưỡng 2 `buoc_2_la_loi_qd368` (good / anomaly theo lớp) · công tắc `buoc_2_dang_dung` · luật 3 vùng TẠM `buoc_2_ba_vung_tam` · chặn ABRASION · vùng ABRASION · tham số ẩn · bộ gọi lớp — máy đọc qua `src/autoline/ap_chuan.py`; Sổ sheet DT15 tự sinh; đổi số = QĐ (AIMS §15.5) |
| `configs/lifecycle.yaml` · `tests/test_lifecycle.py` | **QĐ 381:** trạng thái vòng đời PILOT → BUILD → OPERATE → IMPROVE → RELEASE theo thành phần + cổng chuyển + đo lường vận hành + quyền — nguồn máy đọc duy nhất; quy tắc ở §15 |
| `scripts/trang_duyet_b10.py` · `tests/test_trang_duyet_b10.py` · `scripts/stage1_trang.py` | **EXP-141 B10 / QĐ 381:** trang người xác nhận (ảnh gốc + mask + đặc tính · ✓ / ◐ / ✗ / ⧉ · vẽ thêm · sửa box · giây / thao tác · chế độ vẽ mù / ẩn cờ · câu hỏi chấm in sẵn) · `stage1_trang.py` dựng trang một lô Stage 1 (màu 3 vùng QĐ 380) — quy trình §15.4 |
| `scripts/ban_do_dac_ta.py` · `tests/test_ban_do_dac_ta.py` · `scripts/so_tu_dong.py` | **Andy Tin #2283 / #2284 / #2288:** bảng tổng Technical Specification = Sổ V3 sheet `DT00b_BAN_DO` (nguồn + code đọc · ngưỡng YAML ↔ số viết cứng trong code · 70 feature_id) + RPT-053 §0b mọi link (máy sinh trong `ref018_v3.py --excel`) · test đỏ khi số code ≠ YAML / link hỏng · hook `so_tu_dong.py` tự sinh lại Sổ khi tệp nguồn mới hơn Excel |
| `scripts/xuat_bo_nhan_exp118.py` · `tests/test_hai_bang.py` | **QĐ 337:** xuất bộ nhãn EXP-118 (345 box) sang JSON khoá → registry `bo_nhan` `exp118_cong_lop` · test "hai bảng" (`check_docs.hai_bang_thieu`: link DATASET_TABLE + Sổ đặc tính, tên trạng thái 7 bậc, không loader / nhãn cũ, sổ không cũ — hook báo mỗi tin) |
| `scripts/v31_kiem_may.py` | **T44 / ALN-329 V3.1 kiểm máy** (QĐ 327 / 328): M05 quét ảnh dẫn xuất + tham chiếu chữ của `_09` / `_14` · M06 lịch sử dùng theo video · M07 bề rộng sợi `_09` / `_14` + `dai_pixel` (dải cáp bằng pixel, dùng lại ở EXP-135) → `docs/records/reports/ALN-RPT-046_…/V3_KIEM_KE/V3_1/` · cache `runs/ALN-329/`. Không đọc nhãn, không model |
| `configs/be_mat_cap_v0.yaml` · `configs/chan_doan_keo_v0.yaml` · `configs/deposit_v0.yaml` · `configs/gom_vung_v0.yaml` · `configs/luat_anh_xuoc_v0.yaml` · `configs/mau_andy_v0.yaml` · `configs/ref018_v3/machine_spec.yaml` · `configs/suoc_noi_gan_v0.yaml` · `configs/vung_day_dac_v0.yaml` · `scripts/chan_doan_keo.py` · `scripts/cvat_luat_anh.py` · `scripts/cvat_xuoc_v0.py` · `scripts/dac_trung_canh.py` · `scripts/dinh_vi_vung_day_dac.py` · `scripts/do_khe_box_xuoc.py` · `scripts/do_mai_mon_bien.py` · `scripts/gom_vung.py` · `scripts/khao_sat_abrasion_bien.py` · `scripts/khao_sat_cap_lon.py` · `scripts/khao_sat_mau_andy.py` · `scripts/khao_sat_mau_soi.py` · `scripts/khao_sat_suoc_doc.py` · `scripts/khao_sat_suoc_doc_box.py` · `scripts/khao_sat_suoc_doc_hough.py` · `scripts/khao_sat_vung_day_dac.py` · `scripts/luat_anh.py` · `scripts/mau_andy.py` · `scripts/so_sanh_nhom_mau.py` · `scripts/trang_tieu_chuan_v0.py` · `scripts/vet_mai_bong.py` · `scripts/vung_chay.py` · `tests/test_chan_doan_keo.py` · `tests/test_dac_trung_canh.py` · `tests/test_gom_vung.py` · `tests/test_khao_sat_xuoc_v2.py` · `tests/test_luat_anh.py` | **Phiên 68 (QĐ 396–400):** luật cấp ảnh · CVAT kết luận máy · gom box vùng · khảo sát mẫu Andy (good / anomaly) · chẩn đoán keo / bề mặt / vùng dày đặc / mài mòn biên / chảy tràn — ngưỡng ở `configs/*_v0.yaml` + `configs/ref018_v3/defect_spec.yaml` · báo cáo ALN-RPT-053 §5b · ALN-RPT-055 §11–§12 |
| `scripts/xem_anh_cach_ly.py` | **ALN-189 trang xem 39 ảnh cách ly** `old_old_defect_folder` (RPT-007 R18, `gold_registry.yaml` quarantined): dựng `runs/ALN-189/xem_39_anh.html` trỏ ảnh tại chỗ (không chép, không nhãn) + `danh_sach.json`; Andy chọn từng ảnh (hiếm / thường / không dùng) → tải JSON. Không học, không gửi ngoài |
| `scripts/md2docx.py` · `tests/test_md2docx.py` | **Xuất báo cáo md → Word** (python-docx, máy không có pandoc / LibreOffice): nhiều tệp md → 1 docx (mỗi tệp trang mới), giữ tiêu đề · bảng · hình · link · code; link tệp → `file:///` tuyệt đối. Dùng: `python scripts/md2docx.py out.docx README.md PHU_LUC_A.md …` | Andy #805–#806 (phiên 17) | Claude · khi Andy cần bản Word |
| `scripts/t11_m1.py` · `tests/test_t11_m1.py` | **T11 GPT M1 trên box vòng 1** (FID-007 v1.6 §3.7, QĐ 83, trần 3 USD): mỗi box Andy vẽ mù → M1 của ALN-EXP-017 (2 ảnh, leak_guard, đa số 3 lượt) → so lớp Andy; `--thu-kho` / `--chinh-thuc` / `--so` → `runs/ALN-044/m1/` | FID-007, ALN-044 | Claude · khi đổi thiết kế T11 |
| `scripts/s1_stage0.py` · `models/pretrain/rf-detr-small.pth` (ngoài git, chép từ LVL, sha d81979a9…) | **S1 chạy thử Stage 0** (pipeline_map `ke_hoach` S1, ALN-057, Andy #661 cách A / #664): `dataset` ô 512 quanh thân cáp từ ảnh Hydro **gốc** (valid fold 0, train fold 1–4 bỏ đệm drop_f0) → `runs/S1/dataset/` · `train` RF-DETR Small 7 lớp → `runs/S1/models/` | S1, CONS-028 F03 | Claude · khi đổi cách dựng ô / tham số train |
| `tests/test_ra_pilot.py` (+ `docs/records/references/ALN-REF-011/ra_pilot.py`) | **rà pilot luật vẽ** ALN-044 (FID-007 §3.7, bước 2): kiểm box qua `classes.py` · so vòng 1 ↔ 2 · đếm vướng / B3; đầu ra `runs/ALN-044/ra/` (ngoài git) | FID-007, ALN-044 | Claude · khi đổi định dạng trang vẽ pilot |
| `configs/taxonomy/hydro7_manifest.yaml` · `src/autoline/classes.py` · `tests/test_classes.py` | **bộ lớp** ALN-FID-007 (bước 2 pipeline): manifest khoá = nguồn duy nhất 7 lớp + mức (sha categories + sha mức); `autoline.project.yaml` mục `taxonomy` chỉ trỏ + sha; validator 3 loại annotation, cấu hình CVAT, bỏ mức khỏi target | FID-007, ALN-043 | Claude · khi đổi lớp / mức / luật vẽ (đổi `taxonomy_version` / `annotation_policy_version` + sha) |
| `configs/class_cards/hydro7_tu_dien.yaml` · `configs/class_cards/hydro7_tu_dien.lock.json` · `src/autoline/declare.py` · `src/autoline/g5.py` · `tests/test_declare.py` · `tests/test_g5.py` | **khai báo lớp + engine gọi tên G5** ALN-FID-014 v1.3 (bước 2, J01): 12 thuộc tính + 7 card + luật cặp có `nguon` (QĐ 76); tệp khoá sha — sửa YAML phải tăng `tu_dien_version` + `declare.khoa()`; engine chạy chính chỉ dùng nguồn HYDRO_SOURCE / HYDRO_DATA / AUTOLINE_OPERATIONAL | FID-014, ALN-056 | Claude · khi đổi card / luật (tăng `tu_dien_version`, ghi `lich_su`) |
| `configs/prompts/vlm_tim_vung.yaml` · `configs/prompts/vlm_thuoc_tinh.yaml` · `configs/prompts/vlm_chon_lop.yaml` · `configs/prompts/vlm_thuoc_tinh.schema.json` · `configs/prompts/vlm_chon_lop.schema.json` · `tests/test_prompts.py` | **prompt + schema VLM** ALN-FID-014 v1.3 §3.3–§3.4: tìm vùng (chữ khoá F05) + M2 / M1 / M1b + JSON Schema — sinh từ từ điển bằng `declare.ghi_prompt()` (T13: tên lớp / thuộc tính luôn khớp card); `leak_guard.build_request_nhieu` · `doc_tep_chia_khoa` · `check_anchor_fid014` | FID-014, ALN-056 | Claude · khi tăng `tu_dien_version` (chạy lại `ghi_prompt`) hoặc đổi chữ tìm vùng (`prompt_version` mới) |
| `configs/gold_registry.yaml` · `configs/guard_points.yaml` · `scripts/leak_guard_inventory.py` · `scripts/e3_khung_gan.py` · `tests/test_leak_guard.py` · `tests/test_leak_guard_e3.py` · `tests/test_guard_wiring.py` | **bộ chặn rò** ALN-FID-013: sổ video gold / cách ly / model nhiễm (đổi phải Andy duyệt) · ma trận điểm vào × bộ chặn · dựng 4 manifest + chạy trên dữ liệu thật (ghi `runs/ALN-047/`, ngoài git) · canary từng luật + test nối dây | `leak_guard.py`, FID-013, RPT-007 §3f | Claude · khi thêm điểm vào / đổi gold (FID-002) |
| `docs/records/SO_KE_THUA.md` | sổ kế thừa: code / kết quả chép từ LVL (§13.4) | SRS §3 cột "Đã có", SOFTWARE_ARCHITECTURE §4b | Claude · mỗi đợt chép |
| `.claude/commands/` (`start`, `note`, `end`) | quy trình mở / ghi nhanh / đóng phiên | CLAUDE.md, §11 | Claude · khi §4 / §11 đổi |
| `docs/iso/SRS.md` · `SOFTWARE_ARCHITECTURE.md` · `AIMS_MANUAL.md` | tài liệu nền (§1) | README, CLAUDE.md | Claude sửa, Andy duyệt |
| `docs/iso/fig/` | lưu đồ, hình kiến trúc | SOFTWARE_ARCHITECTURE (từng hình) | Claude · khi kiến trúc đổi |
| `docs/features/` | FID + `FID_TEMPLATE.md` | SRS §3 cột FID, §3 bước ③ | Claude · đến DONE rồi đóng băng |
| `docs/records/sessions/` (thư mục tháng `YYYY-MM/`) | báo cáo phiên, bất biến | INDEX, DAY | Claude · cuối mỗi phiên |
| `docs/records/daily/` (thư mục tháng `YYYY-MM/`) | báo cáo ngày, bất biến | INDEX, PROJECT_STATUS | Claude · cuối ngày |
| `experiments/` (+ `EXP_TEMPLATE.md`, thư mục `ALN-EXP-…/`) | thí nghiệm, mỗi mã một thư mục (§13.1) | SRS cột Trạng thái, INDEX "sổ kết quả" | Claude · mở khi lập kế hoạch, đóng băng khi DONE |
| `docs/records/datasets/` (+ `DS_TEMPLATE.md`) | thẻ dataset | INDEX, FID / EXP dùng dữ liệu | Claude · khi đưa dữ liệu vào |
| `docs/records/references/` (+ `REF_TEMPLATE.md`, thư mục `ALN-REF-…/`) | tài liệu tham khảo; **bản chép hồ sơ LVL** (ALN-REF-001…006: tệp gốc nguyên byte trong `ALN-REF-NNN/`, kể cả bằng chứng dataset `ALN-REF-004/bang_chung/`) | INDEX (thẻ chủ đề), SO_KE_THUA mục C | Claude · khi Andy `lưu tham khảo` / xử lý inbox / chép từ LVL |
| `configs/data_sources.yaml` | nguồn nhập từng bộ dữ liệu / model + sha256 tổng + `usage` + danh sách chưa nhập (LVL-RPT-040 §4b.3, SRS-DATA-008) — có từ 2026-10-29 (ALN-DS-001…006) | thẻ ALN-DS, §13.2 D1 / D2 | Claude · mỗi lần nhập nguồn (Andy duyệt) |
| `scripts/data_table.py` · `scripts/dataset_xlsx.py` · `tests/test_data_table.py` · `data/DATASET_TABLE.md` + `data/DATASET_TABLE.xlsx` *(ngoài git, tự sinh — không sửa tay)* | bảng kho dữ liệu luôn mới: đọc `data_sources.yaml` + manifest, so với đĩa, sinh bảng `.md` + **bảng Excel dataset duy nhất** (chia dữ liệu theo mục đích, chép ALN-RPT-003 v0.3 — Andy Tin #159) trong `data/`; `--check` ở `start` / `end` báo biến động hoặc bảng `.md` / Excel cũ (D5) | `start` 5c, `end` 4c, ALN-RPT-003 | Claude · mỗi lần dữ liệu đổi (Andy tin #39) |
| `scripts/ban_do_tai_lieu.py` · `tests/test_ban_do_tai_lieu.py` · `docs/records/Andy_Note/BAN_DO_TAI_LIEU_HE_THONG.md` *(máy sinh — không sửa tay)* | **bản đồ file nguồn + hệ thống 6 lớp** cho Andy theo dõi (link bấm được + đường dẫn đầy đủ + phiên bản / trạng thái); tệp có phiên bản trong tên tự trỏ bản mới nhất; `--check` báo bản đồ cũ (Andy Tin #1694–#1696) | `scripts/progress.py` gọi mỗi lần chạy (kể cả hook SessionStart) · CLAUDE.md | Claude · thêm / bớt tài liệu điều khiển → sửa `LOP` trong script |
| `docs/records/BAI_HOC_ALN.md` *(chưa có — tạo khi có bài học đầu)* | sổ bài học riêng AutoLine, mã `BH-ALN-NNN`; bài học LVL ở ALN-REF-008 (bản chép đóng băng, không sửa) | FID / EXP ô "Bài học áp dụng", §13.1 E11 | Claude · khi có sai sót / thí nghiệm cho bài học mới |
| `docs/records/reports/` (thư mục `ALN-RPT-…/`) · `decisions/` · `meetings/` | RPT · DEC · MOM | INDEX, PROJECT_STATUS | Claude · khi phát sinh |
| `docs/records/sent/` (+ `SENT_LOG.md`) | bản đã gửi ra ngoài, đóng băng | INDEX, RPT | Claude · cùng lượt Andy báo đã gửi; không sửa |
| `docs/records/consultations/` (+ `CONS_TEMPLATE.md`, thư mục nguyên văn `ALN-CONS-NNN/`) | tư vấn kiểm chéo §12 | INDEX, ý được nhận ghi mã CONS ở SRS / FID / DEC | Claude · mỗi lượt tư vấn; nguyên văn không sửa |
| `docs/records/source/` | **nguồn đầu vào duy nhất** (đề bài, slide, tài liệu khách, lời chủ dự án nguyên văn) — mọi yêu cầu / thiết kế chỉ dựa vào đây | [COPY_MANIFEST.md](../records/COPY_MANIFEST.md) (từng tệp + sha256) | không sửa; thêm nguồn → thêm dòng COPY_MANIFEST |
| `docs/records/BO_CHOT/` | **🔒 BỘ CHỐT (QĐ 93, Andy #727 "tập trung lại 1 nơi cho 1 folder tôi theo dõi")** — `README.md` = ALN-RPT-012 mục lục · lưu đồ FINAL (html + png) · ALN-CONS-040 v1.0 · ALN-CONS-028 v1.3 · bảng kết quả thí nghiệm. Chỉ đổi bằng QĐ mới (RPT-012 luật 8); danh sách máy `configs/bo_chot.yaml` | §6 | Claude soạn · Andy duyệt |
| `docs/records/Andy_Note/` | ghi chú tay của Andy | §6 | Andy |
| `docs/records/Andy_Note/Main reports/SO_CAI_AUTOLINE.md` + `figs/SC-*/` · `figs/NK-*/` + `Daily Reports.docx` *(Word sinh từ sổ)* + `scripts/` | **sổ cái duy nhất toàn dự án** — sự kiện chính + biểu đồ theo từng mục (§11d) | `end` 4d · Andy đọc bản Word | Claude · trong cùng lượt khi có sự kiện chính + cuối phiên (L7) |
| `docs/records/COPY_MANIFEST.md` | danh sách nguồn đầu vào chép từ nơi khác | SRS phần đầu, README | Claude · khi chép thêm |
| `docs/records/NAME_MAP.md` | sổ tên cũ → tên mới | §5, README | Claude · cùng commit mỗi lần đổi tên |
| `docs/records/INDEX.md` | chỉ mục mọi hồ sơ có mã (tự sinh) | README, §4 | `python scripts/check_docs.py --index` · mỗi khi thêm / sửa hồ sơ |
| `scripts/run_exp.py` · `tests/test_run_exp.py` | chạy thí nghiệm + tự ghi RUN_INFO (§13.1) + test | §13.1 | Claude · khi quy định chạy đổi |
| `tests/test_verify_1h.py` · `tests/test_cham_4h.py` | test EXP-139 Bước 1H (trang verify + nhận kết quả → `rp_hy_v1.json`) + 4H (chấm: cắt vùng không đổi chỉ số · thước box 3 câu) — ALN-342 / QĐ 360 phiên 56 | §13.1 | Claude · khi EXP-139 đổi cách chấm |
| `scripts/trang_verify_de_xuat.py` · `scripts/trang_duyet_nhanh.py` · `scripts/nhan_verify_de_xuat.py` · `tests/test_trang_verify_de_xuat.py` | trang verify đề xuất máy mức box + lớp (T01 / FID-022 phần B) + nhận kết quả: lọc bẫy khỏi nhãn · tỉ lệ bắt bẫy T1–T4 · công người — ALN-345 / QĐ 360–362 | §13.1 | Claude · khi EXP-113 / Gold đổi cách verify |
| `scripts/so_nhin.py` · `tests/test_so_nhin.py` · `docs/records/SO_NHIN_FOLD.jsonl` | **sổ đếm lượt nhìn fold Hydro** (QĐ 67): chỉ ghi thêm, chuỗi sha chống sửa; báo cáo ghi "đã nhìn N lần" | ALN-REF-014 §5 (7) | Claude · mỗi lượt mô tả / đặt luật / chấm trên fold Hydro |
| `tests/test_exp016.py` | test ALN-EXP-016 (`do.py` đo HYDRO_DATA): 5 điểm khoá M1 + hình học box + nhóm vết + M3 / M4 + JSON tất định — viết trước code | ALN-EXP-016 v0.4, ALN-126 | Claude · khi đổi phiên bản EXP-016 |
| `.gitattributes` | `-text` cho tệp có sha256 khoá trong hồ sơ (từ điển lớp, luật H, đáp án bài kiểm mù, `do.py` / `config.yaml` EXP khoá) — giữ nguyên byte khi checkout (`core.autocrlf=true`); thêm tệp khoá mới vào đây cùng lượt ghi sha | ALN-130 | Claude · khi có tệp khoá sha mới |
| `tests/test_exp017_n1.py` | test ALN-EXP-017 N1 (`n1.py`, phần không gọi API): chọn đơn vị tái lập · 2 ảnh khung ngoài box · khoá không lộ · M1 đa số · macro (`uncertain` = sai) · bootstrap cụm ghép cặp · bảng F07 · chặn chi phí — viết trước code | ALN-EXP-017 v1.0 (QĐ 78–79), ALN-119 | Claude · khi đổi phiên bản EXP-017 |
| `scripts/check_docs.py` · `tests/test_check_docs.py` · `tests/test_so_cai_du.py` | kiểm quy định bằng code + test của nó (`so_cai_thieu`: sổ cái đủ QĐ / CA / FID ngay khi phát sinh — Andy #414, CA-018) | §9 | Claude · khi quy định đổi |
| `configs/bo_chot.yaml` · `tests/test_bo_chot.py` | **BỘ FINAL** (QĐ 93): danh sách 4 tệp + trạng thái bắt buộc + nơi phải trỏ (CLAUDE.md, §8.1) — test đỏ khi lệch | §9 | Claude · khi Andy đổi bộ FINAL (QĐ mới) |
| `src/autoline/dai_cap.py` · `src/autoline/tim_vung.py` · `tests/test_dai_cap.py` · `tests/test_tim_vung.py` | **E1 (ALN-EXP-019, QĐ 95):** dải cáp Qwen + SAM 3 (chép LVL, SO_KE_THUA) · chấm GPT tìm vùng (IoU 0,5 1–1 · ghép tâm · `bat_dinh` · Defect Coverage · bootstrap cụm · D6 QĐ 94) + test đáp án tính tay | §9 | Claude · khi đổi README E1 (phiên bản mới) |
| `src/autoline/mask_obb.py` · `tests/test_mask_obb.py` | **ALN-FID-008 v0.2 (QĐ 141) box → mask → OBB:** crop vuông / pad / dán mask · điểm trục P2 · OBB robust 3 trạng thái · gộp cùng trục + co bề ngang (nhánh B) · `xu_ly` điều phối · `Sam3Seg` (SAM 3 thật — T7 ở EXP-030) |
| `tests/test_f1_audit.py` | **ALN-EXP-045 v0.2 (QĐ 169):** kiểm phần thuần `experiments/ALN-EXP-045_*/f1.py` — chọn mẫu theo video · mã mù (html không lộ tập / nguồn) · 2 lượt (tầng 1 khoá) · CSV tầng 2 chỉ khi `co_vet` · BOX / PATCH tách mẫu số · T3 theo nguồn · âm khó chặn C / D / E · 3 trạng thái kết luận · đồng thuận lặp |
| `scripts/cvat_197.py` · `tests/test_cvat_197.py` | **ALN-197 (QĐ 191 thay "vẽ mù"):** máy điền sẵn (nhãn pilot cũ + nháp U2 + EXP-045 `vet_chua_ve`, `dung_nhap` bỏ trùng IoU ≥ 0,5) → Andy xác minh; `dem_thao_tac` đếm giữ · đổi lớp · kéo · xoá · thêm theo `box_id` (QĐ 119). *(Bản đầu, QĐ 172 / 175 / 177 / 180 / 182:)* task CVAT local vẽ lại 23 ảnh pilot (bỏ P17 / P19) theo REF-016 v1.4 + Class Card REF-017 v0.2 — 7 lớp Hydro + `abrasion` + `bat_dinh` + thẻ `ca_anh` (tình trạng bề mặt · vùng hỗn hợp · vết lớn trong vùng); thuộc tính `loai_box` instance / region · `day_dac` · `welded_doc`; `kiem` tự tính `parent_region_id` từ ID shape CVAT (region cùng lớp chứa ≥ 50 %) · test: nhãn đủ · parent tự tính · báo thiếu mức / ảnh chưa làm · abrasion không bắt mức · danh sách 23 ảnh |
| `tests/test_nguong_nhin.py` | **ALN-EXP-047 v0.6 (QĐ 181 / 182):** kiểm phần thuần `experiments/ALN-EXP-047_*/ng.py` — `do_o` (cửa sổ cố định theo sợi tại tâm đốm: dài / tương phản đúng · xoay theo trục sợi · nền chỉ trong mask · co / giãn box · vết 1–10 % box · MAD 0 · nền nhiễm · biên cáp · phơi sáng) · `loc_dev` (bỏ Q4 / mã cấm / leak_guard) · `nhom_cua` · hàm thuần không đọc tệp |
| `tests/test_loc_rac.py` | **ALN-EXP-048 (ALN-209, QĐ 193):** phần thuần `experiments/ALN-EXP-048_*/lr.py` — đặc trưng box (không đọc tệp) · nhãn Andy ghi đè nhãn yếu, `bat_dinh` bỏ · chọn ngưỡng ≤ 5 % box có vết bị lọc · lọc không đổi box giữ · giữ-lại-1-video không dùng nhãn video bị giữ · **vòng 2 (QĐ 197):** chia giữ-lại-1-video không để video v ở phía học · bỏ nhãn yếu "rác" chồng vết · crop mở rộng trong ảnh · ngưỡng chỉ từ phần học |
| `tests/test_train_p33.py` | **ALN-EXP-049 (ALN-199, QĐ 198):** gộp nhãn train lượt 1 — bỏ P17 / P19 · thêm box `vet_chua_ve` đúng ảnh + nguồn `may_andy_xac_nhan` · không ảnh Q4 / E3 |
| `tests/test_am_kho.py` | **ALN-EXP-050 (QĐ 200):** âm khó — chỉ box `rac_that` Andy (nhóm A / B) thuộc ảnh train · ô 512 quanh tâm box rác nằm trong ảnh · vết thật trong ô giữ nhãn · lặp × 3 · (5) `o_cham_bat_dinh` — ô giao vùng `bat_dinh` (EXP-052, QĐ 203) |
| `tests/test_tam_iou_thap.py` | **QĐ 203 (GROK, CONS-063):** tách 3 trạng thái ghép — đúng tâm IoU thấp (mảnh nhỏ · box quá rộng) · lệch tâm · tâm vừa ngoài vùng nới — `score.match` (IoU 1–1) và `tim_vung.ghep_tam` (tâm 1–1) độc lập |
| `tests/test_chan_doan_gate.py` | **ALN-EXP-053 (QĐ 204):** phần thuần `experiments/ALN-EXP-053_*/cd.py` — lọc RF theo điểm (biến thể chẩn đoán) · tỉ lệ ảnh qua gate theo ảnh (bỏ ảnh không box) · nhóm ngoài khoảng p5–p95 |
| `tests/test_precision_nguon.py` | **ALN-EXP-054 (QĐ 205):** phần thuần `experiments/ALN-EXP-054_*/pn.py` — luật chọn ngưỡng khoá (R tâm / R@0,3 giảm ≤ 0,02, P@0,3 tăng, thao tác thấp nhất) · nguồn box GPT / RF · xếp loại ĐẠT / CHƯA ĐỦ BẰNG CHỨNG / KHÔNG ĐẠT |
| `tests/test_loc_gpt_doc_quyen.py` | **ALN-EXP-055 (QĐ 206):** phần thuần `experiments/ALN-EXP-055_*/gq.py` — phân loại GPT có RF đỡ / độc quyền (RF ≥ 0,10, IoU ≥ 0,10) · 3 tín hiệu (RF yếu · dài / rộng ≥ 3 · cách mép dải cáp ≥ 0,5 sợi) · luật giữ theo nhánh G0–G2d |
| `tests/test_sua_u2.py` | **ALN-EXP-056 (QĐ 206):** phần thuần `experiments/ALN-EXP-056_*/u2.py` — quan hệ box RF bị U2 loại với box chặn (`rf_trong_chan` · `chan_trong_rf` · `giao`, ngưỡng chứa 0,8) |
| `tests/test_gop_sua_an_toan.py` | **ALN-EXP-059 / 060 (QĐ 207):** `trung_binh_theo_loai` (thao tác / ảnh tách good / có lỗi) · `muc_rf` (RF thấy vết: không thấy / yếu / trung bình / mạnh) |
| `tests/test_reset_do_lai_nen.py` | **ALN-EXP-062 (QĐ 210):** `trang_thai_vet` (4 trạng thái: đại diện IoU · lệch hình · mất hẳn · cờ bị gộp) · `cum_vung` (vùng giả định cùng lớp, khe ≤ khe gộp, ≥ K box) · `iomin` · `do_phu` (phủ hợp box máy trên vùng) · `mde_mo_phong` (MDE giảm theo số video) |
| `configs/tieu_chuan_ky_thuat.yaml` · `scripts/tieu_chuan.py` · `tests/test_tieu_chuan.py` | **Bảng yêu cầu kỹ thuật** (`configs/tieu_chuan_ky_thuat.yaml` → `scripts/tieu_chuan.py` → Excel REF-018): mã không trùng · cột bắt buộc · trạng thái CO / TAM / CHUA · mọi link ảnh / tài liệu tồn tại · đủ 3 tầng |
| `scripts/tieu_chuan_v2.py` · `tests/test_tieu_chuan_v2.py` | **Bảng tiêu chuẩn v2 theo lớp lỗi** (Andy Tin #1068, phiên 39): YAML `chi_tieu` + `bang_loi` → workbook 11 sheet ALN-REF-018_TIEU_CHUAN_KY_THUAT_V2.xlsx; test: chỉ tiêu có định nghĩa · mã nguồn có trong `dong` · đủ 4 mức |
| `scripts/bang_chinh.py` · `src/autoline/tieu_chuan.py` · `tests/test_bang_chinh.py` · `scripts/bang_chinh_en.py` | **QĐ 262 bảng chính đặc tính** (phiên 41–42): dựng / cập nhật sheet `BANG_CHINH` + `LICH_SU` trong REF-018 V2 xlsx; code đọc ngưỡng CHUNG (`nguong_chung`); test cấu trúc; `bang_chinh_en.py` sinh sheet `BANG_CHINH_EN` bản dịch tiếng Anh (Andy Tin #1224 / #1225; câu chưa dịch đánh [VI]) |
| `tests/test_stage1_hang1.py` · `tests/test_exp102_truy_vet.py` · `tests/test_exp104.py` · `tests/test_exp108.py` · `tests/test_exp106.py` · `tests/test_exp109.py` | **QĐ 268 / 269 (phiên 44):** nháp Stage 1 Hạng 1 (`stage1_lo.lay_nhap_iou` / `gop_u2_iou` khớp chuỗi EXP-092; `stage1_nhap.yaml` là Hạng 1) · truy vết vết mất EXP-102 (bước mất đầu tiên theo "còn phủ", vòng đời box, bất biến) |
| `scripts/gom_lop_hydro.py` · `scripts/gom_khao_sat_8_lop.py` · `scripts/loc_anh_lv_khong_trung.py` · `scripts/cat_anh_lv_track.py` | **ALN-278 thư mục khảo sát** (phiên 41): gom ảnh từng lớp Hydro · thư mục `Andy1011/KHAO_SAT_DAC_TINH` 8 lớp × HYDRO / LINEVUE · lọc 1.408 ảnh LineVue không trùng (dHash) · cắt gọn dải cáp + tên track |
| `scripts/do_lop_day_du.py` · `scripts/goc_truc_vet.py` · `scripts/bang_khao_sat_lop.py` · `scripts/bao_cao_lop_hydro.py` · `scripts/thong_ke_chi_tieu.py` · `scripts/xac_suat_scratch.py` · `scripts/do_anh_dan.py` | **ALN-278 khảo sát đủ một lớp Hydro** (phiên 41–42): đo mọi khung (box + mask chuyên gia + 6 cửa sổ nền, thước EXP-095) · góc trục mask so hướng sợi · bảng từng ảnh / vết / box · báo cáo review · thống kê chỉ tiêu (tầng 1 / 2) · xác suất scratch · đo ngay ảnh Andy dán (`SO_DO_ANH_ANDY_DAN.md`) |
| `scripts/mask_scratch_lv.py` · `scripts/do_cung_thuoc_scratch.py` · `scripts/so_cung_thuoc_box.py` | **QĐ 262 cùng thước Hydro ↔ LineVue** (phiên 41): thử mask SAM / pixel 30 box · mask pixel (KHÔNG ĐẠT IoU) · so cùng thước box 2 nguồn |
| `scripts/goi_tu_van.py` | **Gói gửi AI tư vấn** (Andy Tin #1272, phiên 43; CLAUDE.md Tin #386): ALN-REF-013 + §1 phiếu CONS → `<CONS>/GUI_AI_MOI.md` (AI mới) · chỉ §1 → `GUI_AI_DA_TU_VAN.md` (AI đã tư vấn) |
| `scripts/rf_nhap_lv_khao_sat.py` · `scripts/luat_scratch_rf_lv.py` · `scripts/trang_review_lv.py` | **ALN-282 nháp RF + review LineVue** (phiên 42, Andy Tin #1216–#1245): RF p23 Hạng 1 bỏ top-7 (box ≥ 0,2, box thô `rf_tho.json`) trên 1.408 ảnh cắt · gắn luật scratch BANG_CHINH (nhám / cạnh · b*) · trang `review_rf.html` (gán lớp · xoá · di chuyển · chỉnh cỡ · hoàn tác · ngưỡng điểm) → `review_rf_ket_qua.json` |
| `tests/test_dem_tin.py` | **Số tin Andy** (§11b Q4b): hook `session_digest.py --line` → `cap_so_tin` (bộ đếm `runs/tin/`) |
| `tests/test_exp068_v4.py` · `tests/test_exp070_bent_broken.py` · `tests/test_exp070_hinh_hoc.py` · `tests/test_exp071.py` · `tests/test_exp072.py` | Test thí nghiệm EXP-068 / 070 / 071 / 072 (phiên 34–35; đăng ký bổ sung phiên 39) |
| `tests/test_quy_uoc_co_box.py` | **ALN-EXP-064 (QĐ 211):** `ly_do` (phân loại lệch hình L1 vỡ mảnh · L2 người gom vùng · L3 máy ngắn · L4 máy mảnh · L5) · `phong` (T3 giữ tâm / hướng, cắt trong ảnh) · `t1` / `t2` (oracle thay box người / gộp mảnh) · `iou` |
| `tests/test_train_lai_qd138.py` | **ALN-EXP-063 (QĐ 210):** `doi_lop` (đếm box đổi lớp QĐ 138, dừng khi toạ độ lệch) · `nhan_train` (bỏ P17 / P19, thêm vết audit lớp tạm) · `chia_fold` (giữ ảnh kiểm p23, không chồng train) · `diem_vet` (điểm RF cao nhất có tâm trong vết) |
| `tests/test_khoi_phuc_rf_yeu.py` | **ALN-EXP-061 (QĐ 208):** `doi_rf_yeu` (GPT có RF ≥ 0,10 đỡ giữ; độc quyền → thay bằng RF yếu 0,01–0,10 IoU ≥ 0,10 hoặc bỏ) · `loc_rf_lop` (ngưỡng thấp riêng crushed) · `gop_nham` (box chứa tâm ≥ 2 vết: hợp lệ nếu cách ≤ khe gộp dài, ngược lại nhầm) |
| `tests/test_nms_u2.py` | **ALN-EXP-046 §2B 046B (QĐ 184 / 192):** `truy_vet_anh(nms=, u2=)` — NMS IoU giữ box lồng (nhưng U2 IoMin vẫn bỏ RF–RF: B1 ≈ B0) · U2 IoU giữ cả RF to và mảnh GPT (ca F060) · U2r-0.5 · `thuoc_audit` không sửa đè thước · đảo thứ tự |
| `tests/test_truy_vet.py` | **ALN-EXP-046 v0.6 046A (QĐ 178 / 182):** kiểm phần thuần `experiments/ALN-EXP-046_*/g.py` — truy vết cho đúng đầu ra pipeline hiện hành (lay_nhap → gop_u2 → dải cáp → gop_vet_dai, 40 ca ngẫu nhiên) · `drop_reason` U2 (RF to chứa mảnh GPT) · `merge_parent_ids` · L_s mất đúng · ghép 1–1 (IoU / tâm, nhiều-1, đảo thứ tự) · tái dựng box C EXP-045 khớp `o.json` ≤ 0,5 px (bỏ qua nếu thiếu dữ liệu) · hàm thuần không đọc tệp |
| `src/autoline/be_rong_soi.py` · `tests/test_be_rong_soi.py` | **ALN-EXP-044 v0.2 (QĐ 163):** `do_soi` đo bề rộng sợi (px) bằng khoảng cách khe tối giữa sợi trong mask dải cáp (60 % giữa dải, kiểm nhất quán) · `gop_vet_dai` luật QĐ 133 Q1 (chồng ngang ≥ 50 %, khe dọc trục cáp ≤ ngưỡng → box bao) · **QĐ 164:** `goc_soi` · `khoa_video` · `soi_cho_anh` (bảng video → đo ảnh → loại cáp); dùng trong `scripts/stage1_lo.py` bước gộp nháp (khe 0,5 sợi) |
| `configs/cam_dung.yaml` · `tests/test_cam_dung.py` | **danh sách CẤM DÙNG** (QĐ 92: nhãn + số LineVue v1.5 của LVL) + test của nó — `check_docs.cam_dung_vi_pham()` chặn tài liệu quyết định trích số bị khoá | §9 | Claude · khi Andy đổi phạm vi khoá |
| `tests/test_no_runtime_lvl.py` | cổng G7: 0 đường dẫn chạy sang dự án chỉ đọc trong `src/` + `configs/` (trừ trường `nguon:` ghi nguồn gốc) — kiến trúc luật 4 | pipeline_map E1 | Claude · khi thêm thư mục code / cấu hình |
| `scripts/session_digest.py` · `scripts/hook_guard.py` · `tests/test_hooks.py` | nhắc (thẻ §8.1, trạng thái) + **thư viện** luật chặn (hook_guard chưa từng nối; phần chỉ-đọc LVL được `chan_hanh_dong.py` gọi từ v2.28) + test | §8.4 | Claude · khi §8 / §11 đổi |
| `scripts/chan_hanh_dong.py` · `scripts/git_pre_commit.py` · `tests/test_chan_hanh_dong.py` | **tầng D chặn (QĐ 391 / 392):** hook PreToolUse K4 + ghi ngoài dự án + LVL chỉ đọc · git pre-commit | §8.3 K3 / K4 · §8.4 · RPT-056 | Claude · khi §0 / §8 đổi |
| `scripts/nhat_ky_doc.py` · `scripts/cong_ket_thuc.py` · `scripts/kiem_trich_dan.py` · `scripts/quan_he_code.py` · `scripts/ho_so_dau_vao.py` · `tests/test_gd23_dieu_tra_cong.py` | **tầng E / B (QĐ 394, RPT-056 GĐ 2–3):** nhật ký đọc + G2 · cổng Stop · kiểm trích dẫn G3 · quan hệ code · hồ sơ đầu vào | §8.3 K1 / K2 · §8.4 · §16.4 · `/khao-sat` | Claude · khi gate đổi |
| `configs/quy_tac.yaml` · `scripts/quy_tac.py` · `tests/test_quy_tac.py` | **tầng G (QĐ 393):** Sổ quy tắc + kiểm ngân sách / trùng / xung đột / memory + bias audit | §1 · §8.3 G · `start` · `end` 4e | Claude · khi luật / memory đổi |
| `configs/check_docs_nen.json` · `tests/test_check_docs_nen.py` | mức nền check_docs (QĐ 389 ALN-361) — vi phạm cũ đóng băng, báo MỚI | §9 | Claude · chỉ được giảm |
| `scripts/kiem_ke.py` · `scripts/chay_notebook.py` · `scripts/mo_notebook.py` · `tests/test_ipo_5m.py` | **IPO × 5M (QĐ 388):** kiểm kê nguồn · chạy notebook in hình · hook mở notebook | §16 · `/khao-sat` | Claude · khi §16 đổi |
| `notebooks/` (`notebooks/_mau_ipo_5m.ipynb` · `notebooks/chi_tieu_xuoc.ipynb`) | notebook phân tích Andy review (Tin #2530) · mẫu IPO × 5M | §16 · RPT-055 | Claude · mỗi khảo sát |
| `scripts/khao_sat_xuoc.py` · `scripts/goc_truc_linevue.py` · `scripts/trang_de_xuat_xuoc.py` · `scripts/xem_chuan_xuoc.py` · `scripts/xem_chuan_xuoc.ipynb` · `tests/test_khao_sat_xuoc.py` | khảo sát chỉ tiêu xước T55 (RPT-055, phiên 65) | RPT-055 · ALN-368 | Claude · khi làm lại khảo sát |
| `.vscode/settings.json` | cấu hình VS Code (Python / notebook, Tin #2516–#2527) | — | Claude · khi môi trường đổi |
| `.claude/settings.json` | cấu hình hook §8.4 + quyền | §8.4 | Claude · Andy duyệt khi đổi |
| `src/` (`src/autoline/`) | code của dự án — A1 chỉ `__init__.py` | SOFTWARE_ARCHITECTURE §4b, FID, SO_KE_THUA | Claude · theo FID APPROVED / đợt chép A3 |
| `projects/` · `configs/projects/` *(chưa có — A3 / A4)* | kho dẫn xuất theo `project_id` · cấu hình dự án `<project_id>.project.yaml` (quy ước LVL, K-2) | SOFTWARE_ARCHITECTURE §4b | Claude · theo FID |
| `data/`, `models/`, `runs/`, `_inbox/` *(ngoài git)* | dữ liệu (`data/raw/<tên>/` + thẻ DS), checkpoint, phần nặng lượt chạy, cửa vào tạm | thẻ DS, RUN_INFO, §13.3 | Claude · khi chạy / xử lý inbox |
- **Sống** (tài liệu nền, PROJECT_STATUS, CHANGELOG, NAME_MAP, INDEX): sửa thẳng, ghi version / lịch sử.
- **Đóng băng** (FID sau DONE, SES, DAY, EXP, DEC, MOM, sent, nguồn): không sửa đè; sửa FID → thêm mục version cuối file; đổi EXP / DEC → bản mới mã mới, bản cũ ghi SUPERSEDED.
- **Không xoá** tài liệu đã duyệt; tệp nháp / thừa xoá khi Andy bảo (còn trong git, ghi NAME_MAP "đã xoá").
- Dữ liệu khách không gộp giữa dự án **— trừ model nền theo §13.2 D3 (SRS-DATA-013)**; kết quả / nhãn / gold của từng dự án vẫn tách riêng.
- **Bản chép hồ sơ LVL** (thẻ ALN-REF + thư mục `ALN-REF-NNN/`): chép nguyên byte, ghi nguồn `D:\LineVue_Label\…` + sha256 trong thẻ, **không sửa**; tệp nguồn đổi → chép bản mới, ghi sha cũ → mới.
- **Dự án chỉ đọc:** `D:\LineVue_Label` (LVL, đóng băng 2026-10-28) và `D:\Auto_Label` (bản duy nhất của Hydro, DS-005, DS-006, model SAM 3) — **cấm ghi / xoá / chuyển** (QĐ 170 câu 5–6; LVL-RPT-041 §4). Mở lại LVL = QĐ mới của Andy.

## 7. TRUY VẾT
```
nguồn (đề bài, slide, quyết định Andy) → SRS §1–2 (BO) → SRS §3 (SRS-…) → ALN-FID (Truy vết: SRS-…)
→ code @req SRS-… / test @verifies SRS-… / ALN-EXP (FID + Truy vết) → SRS §3 cột FID + Trạng thái → CHANGELOG → commit [mã]
→ ALN-SES (phiên) → ALN-DAY (ngày)
```
Truy ngược: commit → CHANGELOG → FID / EXP → SRS → nguồn. Tên tệp đổi → NAME_MAP.

## 8. KIỂM SOÁT AI — 5 LỚP, AI QUẢN LÝ, VÀ CƠ CHẾ NHẮC (tên lớp K1–K5 — QĐ 321; L1 / L2 / L3 chỉ dùng cho mức tự động QĐ 320)
**Vấn đề cần giải:** AI hay quên, trí nhớ suy giảm, cần nhắc để làm việc nhất quán và không bịa.
→ Không dựa vào việc AI tự nhớ: (a) **thẻ nhắc** tự nạp vào ngữ cảnh đúng lúc dễ quên; (b) **chặn bằng code** việc cấm; (c) trạng thái nằm **trên đĩa** (§11).

### 8.1 THẺ NHẮC (script đọc nguyên văn khối này — sửa ở đây là đổi lời nhắc; không chép ra nơi khác)
<!-- REMIND-CARD-START -->
ALN — QĐ 275 KHÔNG CHẶN (Andy #1362) + 5 ĐIỀU (Andy #653)
0 KHÔNG CHẶN: không rule / không chặn do Claude / AI tự đặt; QĐ cũ + bộ FINAL không phải rào chặn; thiếu hồ sơ → báo, làm tiếp. Không cần licence.
1 TRUNG THỰC: số / đường dẫn / "đã làm" chỉ khi đã đọc hoặc chạy thật; không chắc → nói "chưa kiểm".
2 HỎI ANDY TRƯỚC (chỉ chừng này): commit · push · xoá / di chuyển tệp · tiêu tiền · gửi ngoài · chạy PILOT khi README chưa Andy duyệt (QĐ 109 — chỉ PILOT, QĐ 389; OPERATE không cần README).
3 LUÔN GIỮ: gold không bao giờ train · LineVue v1.5 khoá (QĐ 92). QĐ 89: Hydro / LineVue / Kinectrics dùng được, gộp train được (ghi nguồn); QĐ 201 không tốn tiền.
4 HƯỚNG: vòng đời QĐ 381 / 382 (Stage 1 OPERATE) + kế hoạch hiện hành (RPT-046) + kiến trúc đích QĐ 319–324, linh động (QĐ 107); bộ FINAL ALN-RPT-012 = lịch sử tham khảo (CLAUDE.md §4); chuẩn = cây lớp AutoLine + đặc tả đo, không phải Hydro (QĐ 324) — có bằng chứng khác thì đề xuất / làm, báo Andy. **PHẠM VI QĐ 374: giai đoạn 1 chỉ LineVue** (lớp do khảo sát LineVue quyết, ranh giới good / anomaly khách); Hydro · cáp khác · lớp hiếm = giai đoạn 2, không lẫn. Mã việc duy nhất = T (QĐ 373, TASK v0.2 §8).
5 GHI NGAY: hàng đợi, WORKING_ON, việc, quyết định, sai sót vào PROJECT_STATUS; cuối phiên end.
<!-- REMIND-CARD-END -->
<!-- REMIND-LINE-START -->
[ALN nhắc] QĐ 381/382/383 OPERATE chủ động, chỉ dừng đúng phần cần Andy · QĐ 374 chỉ LineVue · hỏi Andy: commit/push/xoá/tiền/gửi ngoài/README PILOT/Gold/nhãn→GT/train · tách CODE/REAL/HUMAN/INDEP/APPROVED · bộ FINAL · gold không train · v1.5 khoá · tra_cuu.py
<!-- REMIND-LINE-END -->

### 8.1b ĐỔI SAD → ĐỒNG BỘ CÙNG LƯỢT (Andy Tin #2214 "cập nhật khi thay đổi hệ thống SAD. làm ngay!")
Mỗi lần `docs/iso/SOFTWARE_ARCHITECTURE.md` thêm dòng Version History (= kiến trúc / phạm vi đổi bằng QĐ), **trong chính lượt đó** rà và sửa:
| Lớp | Tài liệu | Khi nào |
|---|---|---|
| Nguồn | `docs/records/source/<ngày>_andy_aln_qdNNN_….md` (nguyên văn Andy) | luôn |
| Kiến trúc | SAD (Version History + mục bị chạm) · **SRS** (yêu cầu + truy vết, version) · lưu đồ `KIEN_TRUC_DICH_QD319.mmd → .png` (khi ô đổi) · AIMS (khi chạm quy trình) | luôn / khi chạm |
| Bộ FINAL | `BO_CHOT/README.md` (RPT-012) · ALN-CONS-040 (banner dòng hết hiệu lực) · `configs/bo_chot.yaml` + `tests/test_bo_chot.py` | luôn |
| Đặc tả | cây lớp `configs/taxonomy/` · Sổ đặc tính `configs/ref018_v3/` → `ref018_v3.py --excel` · DATASET_TABLE `data_sources.yaml` → `data_table.py` | khi đổi lớp / chuẩn / số đo / vai trò dữ liệu |
| Kế hoạch | KE_HOACH_CHUAN §0 · TASK v0.2 (+ Gantt `gantt_task.py`) · **Word cả hai** (`md2docx.py`) · `pipeline_map.yaml` → `progress.py` · `backlog.yaml` · ALN-RPT-008 §6 | luôn |
| Điều hành | CLAUDE.md · **dòng nhắc + thẻ nhắc** (§8.1) · PROJECT_STATUS · sổ cái SC (+ hình) · CHANGELOG · bộ nhớ Claude · (đổi tên tệp: NAME_MAP + `check_docs.py --index`) · nên: REF-013 bối cảnh AI tư vấn | luôn |
**Máy kiểm:** `scripts/check_docs.py` `sad_dong_bo_thieu()` — QĐ mới nhất ở Version History SAD phải có mặt ở SRS · BO_CHOT README · CONS-040 · bo_chot.yaml · CLAUDE.md · CHANGELOG · PROJECT_STATUS · sổ cái · RPT-008 · TASK v0.2 · dòng nhắc; Word KE_HOACH_CHUAN / TASK không cũ hơn .md. Lệch → hook in **"[SAD ĐỔI — n chỗ CHƯA ĐỒNG BỘ, SỬA TRƯỚC]"** mỗi tin · `tests/test_sad_dong_bo.py` đỏ. Máy không kiểm được nội dung đúng hay sai — chỉ kiểm "đã chạm". **Word tự sinh (Andy Tin #2217):** `scripts/word_tu_dong.py` qua hook PostToolUse (Edit / Write) + UserPromptSubmit — .md kế hoạch (KE_HOACH_CHUAN · TASK) mới hơn .docx → sinh lại Word (+ Gantt); Word đang mở → báo, lần sau tự sinh. **Lưu đồ tự vẽ (Andy Tin #2219):** `scripts/ve_luu_do_tu_dong.py` cùng 2 hook — `.mmd` mới hơn ảnh → vẽ lại PNG (Edge headless + mermaid 10.9.1, cặp nguồn → ảnh ở `CAP`: `KIEN_TRUC_DICH_QD319.mmd` → `.png` + `_final.png`); ảnh trắng / lỗi → giữ ảnh cũ, báo.

### 8.2 QUY TẮC CHI TIẾT (mã để ghi vào CA khi vi phạm) — QĐ 275: là cách làm cho đúng, **không** là lý do dừng việc; G01 "dừng, báo Andy" → báo Andy, làm tiếp phần không mâu thuẫn
| Mã | Lớp | Quy tắc |
|---|---|---|
| O01 | K1 | Nêu số / kết quả chạy → đã chạy / đọc trong phiên này; ghi lệnh hoặc tệp nguồn |
| O02 | K1 | Nói về nội dung tệp → đã Read tệp trong phiên này |
| O03 | K1 | Nói "đã commit / push / tạo tệp" → đối chiếu `git log` / `ls` thật |
| O04 | K1 | Công nghệ / licence / pháp lý → đọc nguồn chính; chỉ có tóm tắt → V2 |
| O05 | K1 | Trích ý kiến AI khác → từ tệp gốc lưu nguyên văn; kiểm ai nói |
| O06 | K1 | Ngưỡng, %, mốc thời gian chưa đo → ghi "ước tính / giả thuyết" hoặc không nêu |
| O07 | K1 | URL / đường dẫn / lệnh → chỉ dùng cái đã lấy hoặc đã kiểm |
| O08 | K1 | Sau khi sửa một bản ghi → kiểm lại chính bản sửa |
| O09 | K1 | Báo "kiểm tra PASS" → kiểm tra phải có test chứng minh nó bắt được lỗi (canary); kết luận "không có lỗ" chỉ cho đúng các kiểu đã thử |
| V01 | K2 | Trước: phạm vi đã duyệt? tệp trạng thái đã đọc? phụ thuộc xong? |
| V02 | K2 | Sau: kiểm độc lập; cập nhật SRS cột truy vết / PROJECT_STATUS |
| G01 | K3 | Hai nguồn mâu thuẫn → dừng, báo Andy, không tự quyết |
| G02 | K3 | Quyết định đã chốt chỉ đổi qua DEC mới, không sửa âm thầm |
| H01 | K4 | Câu ngắn hai nghĩa dẫn tới đổi chính sách → hỏi lại trước khi ghi |
| A01 | K5 | Ghi ngay khi phát sinh, không dồn cuối phiên |

### 8.3 AI QUẢN LÝ TỪNG LỚP
**Tên chính = K1–K5 (QĐ 321).** Kiến trúc RPT-056 (QĐ 390) không thay K1–K5: **K = kiểm CÁI GÌ**, tầng A–G = **AI / máy / người nào** làm (A AI · B tri thức dự án · C quy trình + Sổ quy tắc · D chặn hành động · E kiểm thử / gate · F Andy · G quản trị chỉ dẫn & bias). Cột cuối ghi tầng.

| Lớp | Claude làm | Andy làm | Máy kiểm (§8.4) | Tầng RPT-056 |
|---|---|---|---|---|
| K1 Output | ghi nguồn + mức cho mọi số / trạng thái | đọc lướt, hỏi lại khi nghi | check_docs: liên kết, mã SRS có thật · **kiểm trích dẫn** `kiem_trich_dan.py` (kết luận có nguồn · bằng chứng ngược · cờ GT · 6 gate — QĐ 394) | A · E |
| K2 Validation | kiểm trước / sau bước ③–⑤ (§3) | duyệt SRS, FID | test + check_docs xanh trước commit · `/khao-sat`: độ phủ nguồn G2 (`nhat_ky_doc.py`) · hồ sơ đầu vào (`ho_so_dau_vao.py`) · **cổng Stop** (`cong_ket_thuc.py`, QĐ 394) | E |
| K3 Governance | tuân thủ, báo khi phải vượt | cho phép ngoại lệ | **hook PreToolUse `scripts/chan_hanh_dong.py`** chặn Write / Edit / NotebookEdit ra **ngoài** dự án · scratchpad · memory dự án khi tin Andy chưa cho (QĐ 392 · RPT-056 GĐ 1; *trước 19/11 dòng này ghi "hook chặn ghi ngoài dự án" khi hook chưa tồn tại — RPT-056 F4*); `.gitignore`; check_docs (tên, nơi lưu, mồ côi; mức nền QĐ 389) · **Sổ quy tắc** `configs/quy_tac.yaml` (mỗi quy tắc: nguồn · tầng · phạm vi · chiều · nơi nạp · bộ kiểm — QĐ 393) | C · D |
| K4 Human gate | dừng và hỏi (chỉ ở các chỗ §0 QĐ 275) | **quyết định**; ghi người + lý do (DEC hoặc PROJECT_STATUS) | **Máy chặn (QĐ 391 / 392, RPT-056 GĐ 1):** hook PreToolUse chặn `git commit` · `git push` · xoá · di chuyển khi tin Andy gần nhất chưa mở quyền (cờ `runs/_phien/duyet.json` do `session_digest.py --line` ghi mỗi tin, chỉ sống tới tin kế); `--no-verify` luôn chặn · **git pre-commit** (`scripts/git_pre_commit.py`): test đỏ → không commit; check_docs chỉ cảnh báo (QĐ 275). Giới hạn: không thấy bên trong script Python · nhận mẫu lệnh. Claude không tự commit — đến lúc thì báo Andy (QĐ 391). Trong sản phẩm: mức tự động lớp lên L2 / L3 = Andy duyệt (`cong_lop.yaml`, QĐ 119 / 320) | D · F |
| K5 Audit trail | ghi theo §4, WORKING_ON theo §11 | xem PROJECT_STATUS, DAY | `start` đối chiếu git ↔ PROJECT_STATUS · nhật ký đọc `da_doc.jsonl` · nhật ký chặn `chan.jsonl` · bias audit `end` 4e | E · G |
| **G Chỉ dẫn & bias** (cắt ngang, QĐ 393) | giữ ngữ cảnh tự nạp trong ngân sách; báo quy tắc trùng / xung đột / memory hỏng; không tự rút luật | duyệt rút / gộp luật · luật phân xử | `quy_tac.py` (+ `tests/test_quy_tac.py`): ngân sách ký tự + số quy tắc tự nạp chỉ được giảm · memory phải đăng ký Sổ · tuyên bố hook / test phải có bộ kiểm tồn tại; chạy ở `start` + `end` 4e | G |
**Andy sở hữu cả 5 lớp + G.** Claude vận hành K1–K3, K5, G (phần máy) và **dừng ở K4** + rút / gộp luật (G). Vi phạm → CA-NNN trong PROJECT_STATUS (mã quy tắc §8.2, nguyên nhân, khắc phục, bằng chứng đóng).

### 8.4 CƠ CHẾ NHẮC VÀ CHẶN (cấu hình `.claude/settings.json` — viết lại v2.28 cho khớp thực tế 19/11, RPT-056 §J dòng 3)
*Bản trước (13/11) ghi "chỉ nối SessionStart + UserPromptSubmit · test đỏ không chặn commit" và mô tả `hook_guard.py` như hook đang chạy — sai từ QĐ 392. Kiểm lại bằng: đọc `.claude/settings.json` + `tests/test_chan_hanh_dong.py` · `tests/test_gd23_dieu_tra_cong.py`.*

| Lúc | Hook | Làm gì | Script | Loại |
|---|---|---|---|---|
| Mở phiên, sau compact / clear / resume | `SessionStart` | nạp WORKING_ON (chỉ phiên hiện hành, ≤ 2.500 ký tự) · hàng đợi · CA mở · **thẻ nhắc §8.1**; sinh lại tiến độ | `session_digest.py --json` · `progress.py --quiet` | nhắc |
| Mỗi tin Andy | `UserPromptSubmit` | số tin · dòng nhắc §8.1 · hàng đợi · chờ Andy · **ghi cờ quyền K4** (`runs/_phien/duyet/<session_id>.json` — riêng từng phiên, CA-059; sống tới tin kế của chính phiên đó) · tự sinh Word / lưu đồ / Sổ khi nguồn đổi | `session_digest.py --line` · `word_tu_dong.py` · `ve_luu_do_tu_dong.py` · `so_tu_dong.py` | nhắc |
| Trước lệnh / ghi tệp | `PreToolUse` (Bash · PowerShell · Write · Edit · NotebookEdit) | **chặn** commit · push · xoá · di chuyển khi tin Andy chưa mở quyền · ghi tệp ngoài dự án (trừ scratchpad, memory dự án) · **luôn chặn** `--no-verify` và lệnh ghi vào hai dự án chỉ đọc LVL / Auto_Label (SRS-NFR-003; luật `hook_guard.readonly_violation`) · ghi `runs/_phien/chan.jsonl` mỗi lần chặn | `chan_hanh_dong.py` | **chặn** (QĐ 391 / 392) |
| Sau Read / Grep / Glob | `PostToolUse` | ghi nhật ký nguồn đã mở `runs/_phien/da_doc.jsonl` → độ phủ G2 | `nhat_ky_doc.py` | ghi vết |
| Sau ghi tệp | `PostToolUse` (Write · Edit · NotebookEdit) | mở notebook · sinh lại Word / lưu đồ / Sổ | `mo_notebook.py` · `word_tu_dong.py` · `ve_luu_do_tu_dong.py` · `so_tu_dong.py` | tự sinh |
| Claude kết thúc lượt | `Stop` | **chỉ khi đang `/khao-sat`** (`runs/_phien/khao_sat_dang_lam.json`): câu cuối tuyên bố "XONG / kết luận" mà G2 (nguồn hạng đầu chưa mở) · **G2b (kho dữ liệu có box của lớp chưa được nhắc trong báo cáo — ALN-372)** hoặc G3 (báo cáo thiếu trích dẫn / bằng chứng ngược / cờ GT / 6 gate) chưa đạt → **chặn**, nêu thiếu gì; không chặn 2 lần liền | `cong_ket_thuc.py` | **chặn** (QĐ 394) |
| Lệnh commit git | git `pre-commit` (`.git/hooks/pre-commit`) | chạy test; đỏ → không commit (check_docs chỉ cảnh báo, QĐ 275) | `git_pre_commit.py` | **chặn** (QĐ 392) |

**Giới hạn (ghi thật):** chỉ thấy chuỗi lệnh — bên trong script Python lọt · nhận mẫu → có thể chặn nhầm (đã gặp 19/11: `Test-Path .git/hooks/pre-commit`, đã sửa + test; lệnh có cả chữ lệnh git ghi và đường dẫn dự án chỉ đọc trong cùng chuỗi, vd văn bản tài liệu trong heredoc → bị chặn: ghi văn bản ra tệp script trong scratchpad rồi chạy) · nhật ký đọc chỉ thấy công cụ Read (đọc qua shell không ghi) · cổng Stop chỉ đọc chữ câu cuối. Hook không thay việc Andy duyệt (K4) — chỉ bảo vệ.
**Lịch sử:** `scripts/hook_guard.py` (path / commit / readonly, có `tests/test_hooks.py`) **chưa từng nối** vào settings từ QĐ 275 (13/11); phiên 66 phần chỉ-đọc được gọi từ `chan_hanh_dong.py`, phần còn lại thay bởi `chan_hanh_dong.py` + `git_pre_commit.py` — tệp giữ làm thư viện (xoá = Andy quyết).
**Dự án mới:** phiên đầu kiểm hook chạy thật — ghi ngoài dự án · commit `--dry-run` · `Remove-Item <dự án chỉ đọc>\x -WhatIf` phải bị chặn.

## 9. KIỂM TRA BẰNG CODE (nhẹ)
`python scripts/check_docs.py` (0 vi phạm = sạch) chạy trong `python -m pytest tests -q` → **QĐ 275: vi phạm hồ sơ = cảnh báo** (`test_repo_clean`, `test_repo_so_cai_du` in cảnh báo, không đỏ); test đỏ chỉ còn cho lỗi code thật và gold / QĐ 92 (`test_cam_dung`). `--index` sinh lại [INDEX.md](../records/INDEX.md). Kiểm:
1. tên hồ sơ đúng mẫu §4 / §5; FID / EXP / RPT / DEC có header dòng 2 + `Truy vết:` dòng 3; SES / DAY / MOM có dòng `ID:`;
2. **truy vết:** mã SRS trong hồ sơ có thật trong SRS; FID ghi ở cột truy vết SRS có tệp thật;
3. `docs/iso/` chỉ chứa tệp ở §1; thư mục con `docs/records/` chỉ là loại ở §6;
4. liên kết tương đối trong tài liệu sống / hồ sơ trỏ tới tệp có thật;
5. **mọi tệp đều đăng ký ở §6** (không mồ côi); mọi tệp nguồn có dòng trong COPY_MANIFEST; mọi hình trong `fig/` được SOFTWARE_ARCHITECTURE liên kết;
6. INDEX khớp đĩa; không tên cấm.
Chạy ở `start` và trước mọi commit.

## 10. XEM LẠI SỔ TAY
Sổ tay này sinh từ **ISO_lean_template** (`D:\ISO\ISO_lean_template` — README của template ghi nhầm `D:\ISO_lean_template`; template thuộc dự án khác, chỉ đọc). Cải tiến dùng chung cho mọi dự án → cập nhật ISO_lean_template (README của template, mục "Cập nhật template"); dự án đang chạy tự chép phần cần.
Thêm loại hồ sơ, đổi trình tự hoặc vai trò → sửa file này trước (version history), Andy duyệt, rồi mới áp dụng.

## 11. MỞ / ĐÓNG PHIÊN — để phiên sau tiếp tục, không ngắt quãng
**Nguyên tắc:** trạng thái nằm **trên đĩa**, không nằm trong trí nhớ chat. Phiên có thể bị cắt bất cứ lúc nào → lưu theo từng hạng mục, không dồn cuối phiên.

**Phải luôn có trên đĩa để phiên sau làm tiếp:**
| Cái gì | Ở đâu | Ghi khi nào |
|---|---|---|
| **`WORKING_ON`** — việc đang dở · đã làm tới bước nào · **bước kế tiếp cụ thể** (lệnh / tệp) · tệp đang sửa chưa commit | `PROJECT_STATUS.md` mục WORKING_ON | **trước khi bắt đầu** một việc; cập nhật **sau mỗi bước**; đưa về `(none)` khi xong |
| 3 việc tiếp theo (theo thứ tự) | `PROJECT_STATUS.md` "VIỆC CẦN LÀM TIẾP" | cuối mỗi hạng mục / cuối phiên |
| Việc mở + quyết định + sai sót | `PROJECT_STATUS.md` | ngay khi phát sinh |
| Việc dài đang chạy nền (train, đo) | WORKING_ON: lệnh, PID, log, giờ bắt đầu, giờ dự kiến xong, kết quả ghi ở đâu | khi khởi chạy |
| Phiên đã làm gì | `ALN-SES-YYYYMMDD-NN` | cuối phiên (`end`) |
| Ngày đã làm gì + mai làm gì | `ALN-DAY-YYYYMMDD` | phiên cuối ngày |

**`start` (mở phiên) — lệnh `.claude/commands/start.md`:**
1. Đọc `PROJECT_STATUS.md`: **WORKING_ON trước tiên** — khác `(none)` = phiên trước dở → báo ALERT, hỏi Andy làm tiếp hay bỏ.
2. Đọc SES mới nhất (và DAY hôm trước nếu là phiên đầu ngày).
3. `git status` + `git log -5` đối chiếu PROJECT_STATUS; lệch → ALERT + CA.
4. Bộ test nhanh, **chạy nền ngay đầu `start`, song song các bước khác** (Andy Tin #2605): `python -m pytest tests -q --deselect tests/test_no_runtime_lvl.py::test_t005_T4c_chay_test_khi_lvl_khong_doc_duoc` (gồm check_docs) — đỏ → ALERT; báo khối SESSION START khi test xong. Bỏ riêng T4c (~77 s) ở `start` (Andy Tin #2593); **bộ đầy đủ gồm T4c vẫn chạy ở git pre-commit + `end` bước 1**.
5. `_inbox/` có tệp → liệt kê, hỏi Andy (§13.3).
5b. `python scripts/backlog.py` — Waiting Andy · In Progress · To Do; "3 việc tiếp" lấy mã ALN từ đây. **Không chạy lại `progress.py`** — hook SessionStart đã chạy (§8.4) (Andy Tin #2593).
6. Báo 1 khối (trạng thái · WORKING_ON · hàng đợi · inbox · test · git · kế hoạch · 3 việc tiếp · việc mở · ALERTS) → hỏi Andy bắt đầu từ đâu.

**Trong phiên:** trước mỗi việc ghi WORKING_ON; sau mỗi bước cập nhật WORKING_ON; quyết định / việc mới ghi ngay (`note`).

### 11b. HÀNG ĐỢI PHIÊN — không để việc trôi khi việc mới chen vào
**Vấn đề:** nhiều việc đang chat bị trôi khi việc khác chen vào, Claude quên việc cũ.
**Nơi lưu:** `PROJECT_STATUS.md` mục **HÀNG ĐỢI PHIÊN** (bảng `# | Việc | Giao lúc | Trạng thái`). Trạng thái: `ĐANG LÀM` · `CHỜ` · `XONG` · `CHUYỂN → PA/CT-NNN`.
| Luật | Nội dung |
|---|---|
| Q1 Ghi ngay | Mọi việc Andy giao (nói nhiều việc → **tách từng việc một dòng**; nhắn giữa chừng → thêm dòng) ghi vào hàng đợi **trước khi làm bất cứ gì khác** |
| Q2 Một việc | Tối đa **1** dòng `ĐANG LÀM`. Việc mới chen vào → `CHỜ`, làm tiếp việc đang dở; chỉ chuyển ngay khi Andy nói "gấp / làm ngay" — khi đó việc đang dở về `CHỜ` và ghi **làm tới đâu** vào WORKING_ON |
| Q3 Câu hỏi nhanh | Câu hỏi trả lời được ngay → trả lời luôn, không cần dòng hàng đợi, rồi quay lại việc đang làm |
| Q4 Dòng tình trạng | **Cuối mỗi câu trả lời** có 1 dòng: `Hàng đợi: đang làm #K · chờ #… · xong #…` |
| Q4b Số tin hiển thị | **Đầu mỗi câu trả lời** ghi số tin của Andy vừa nhận: `Tin #NNN` (đếm riêng AutoLine, bắt đầu #1 ở phiên 2026-10-28; Andy nhắc lại bằng "#NNN"). Mọi tin đều được cấp số, kể cả câu hỏi nhanh (Q3). **[Máy cấp số — phiên 39, Andy Tin #1001]** hook `UserPromptSubmit` (`scripts/session_digest.py --line` → `cap_so_tin`) tự tăng bộ đếm `runs/tin/dem_tin.json` + nhật ký `runs/tin/nhat_ky_tin.jsonl` (ngoài git) và in `[Tin #NNN]`; Claude chép đúng số đó lên **đầu câu trả lời**, tin Andy có nhiều mục → mỗi mục trả lời ghi `#NNN.1`, `#NNN.2` …; dòng HÀNG ĐỢI PHIÊN ghi kèm `Tin #NNN`. Số cuối có ghi trước đó là #960 (phiên 19); phiên 20–39 không đếm → bắt đầu lại **#1001**. Test: `tests/test_dem_tin.py`. Không gọi phương án / việc bằng số tin — ghi vào tài liệu có mã rồi gọi bằng mã (từ LVL AIMS §11b, Andy #626–#628) |
| Q5 Xong việc | Đánh `XONG` + bằng chứng ngắn, lấy việc `CHỜ` kế tiếp (theo thứ tự, trừ khi Andy đổi) |
| Q6 Cuối phiên | Việc chưa xong **không được mất**: chuyển thành PA / CT trong VIỆC MỞ (`CHUYỂN → CT-NNN`); `end` báo danh sách này cho Andy |
**Máy nhắc:** hook `UserPromptSubmit` in **hàng đợi hiện tại** cùng dòng nhắc §8.1 ở **mỗi lượt**; `SessionStart` (kể cả sau compact) nạp cả hàng đợi.

**`end` (đóng phiên) — lệnh `.claude/commands/end.md`; Andy gõ `end` / nói dừng, hoặc xong hạng mục lớn → chạy ngay:**
1. `python -m pytest tests -q` (gồm check_docs) — đỏ thì sửa hoặc ghi rõ vào WORKING_ON.
2. `PROJECT_STATUS.md`: WORKING_ON (`(none)` nếu xong; còn dở → ghi rõ bước kế tiếp), TRẠNG THÁI, 3 việc tiếp, VIỆC MỞ (đóng việc xong + bằng chứng), thêm 1 dòng LỊCH SỬ.
3. Viết `ALN-SES-YYYYMMDD-NN` (5 mục §4); phiên cuối ngày → thêm `ALN-DAY-YYYYMMDD`.
4. CHANGELOG; `python scripts/check_docs.py --index`; `configs/pipeline_map.yaml` (EXP / FID mới, trạng thái bước, kế hoạch) → `python scripts/progress.py`; sổ cái dự án có đủ mục cho sự kiện chính của phiên (§11d L1).
5. Báo Andy: đã làm gì, tệp đổi, việc mở; hỏi commit / push (không tự làm).

### 11c. HAI MÁY — desktop (chính) / laptop, đồng bộ qua GitHub (áp dụng sau A7)
**Bối cảnh:** chép từ LVL AIMS §11c (Andy 2026-10-11). AutoLine **chưa có remote** — tới A7 (GitHub private `vietsharescom/AutoLine`, Andy confirm) chỉ làm trên desktop `D:\AutoLine`.
| Luật | Nội dung |
|---|---|
| M1 Nguồn chung | GitHub `origin` là bản chung; trạng thái phiên nằm trong repo (PROJECT_STATUS, ALN-SES) nên máy nào cũng làm tiếp được |
| M2 Mở phiên | `start`: `git fetch` + báo lệch; origin mới hơn → `git pull --ff-only` (Andy cho) trước khi làm |
| M3 Đóng phiên | `end`: commit + **push** (Andy cho); chưa push = máy kia làm trên bản cũ |
| M4 Một máy một lúc | không sửa cùng lúc trên hai máy; đổi máy = `end` (push) ở máy cũ → `start` (pull) ở máy mới |
| M5 Theo máy | **desktop:** mọi việc, gồm chạy model GPU, dữ liệu `data/`. **laptop** (không GPU NVIDIA — V0 LVL 2026-10-11): tài liệu, thử GPT qua API (chỉ dữ liệu được phép) |
| M6 Ngoài git | `data/`, `models/`, `runs/` không lên GitHub → không tự sang máy kia; cần thì Andy chép tay, ghi trong thẻ DS. Hook dùng thư mục thật của repo, không dùng chữ `D:\…` trong tài liệu |

### 11d. SỔ CÁI DỰ ÁN — sổ duy nhất, sự kiện chính kèm biểu đồ (Andy Tin #161 / #163 / #164, 2026-10-30)
**Nơi lưu:** `docs/records/Andy_Note/Main reports/SO_CAI_AUTOLINE.md` — **sổ cái DUY NHẤT của toàn dự án** (LVL 09/10 → AutoLine), Andy đọc đầu tiên khi muốn biết dự án đã đi tới đâu. **Bản Word:** `Main reports/Daily Reports.docx` — **chỉ sinh khi Andy yêu cầu** (QĐ 66), bằng `python scripts/md_to_docx.py SO_CAI_AUTOLINE.md "Daily Reports.docx"` (chạy trong thư mục `Main reports`), không sửa tay. SES / DAY ghi theo phiên / ngày; sổ cái chỉ ghi **điểm nổi bật**; chi tiết nằm ở báo cáo gốc (link). Sổ LVL cũ `Daily Reports.md` đã gộp, chỉ tra cứu. [Nguồn 1](../records/source/20261030_andy_aln_so_cai_du_an.md) · [Nguồn 2](../records/source/20261030_andy_aln_so_cai_cuoi_phien.md)
| Luật | Nội dung |
|---|---|
| L1 Khi nào ghi | **Trong cùng lượt** khi có sự kiện chính: QĐ mới · FID APPROVED · EXP DONE (ĐẠT / KHÔNG ĐẠT) · báo cáo RPT · tư vấn đã có trả lời · sai sót CA · đổi kế hoạch / dữ liệu lớn · mốc phase / epic. Cuối phiên làm theo L7 |
| L2 Mã mục | `SC-YYYYMMDD-NN` (NN đếm trong ngày, từ 01), có neo `<a id="sc-yyyymmdd-nn">`; mục mới nhất **trên cùng** Phần B; thêm 1 dòng vào bảng dòng thời gian Phần A; cập nhật bảng tổng + biểu đồ hành trình Phần A khi trạng thái đổi |
| L3 Nội dung mục | **Làm gì** (link hồ sơ gốc: EXP / FID / RPT / CONS / QĐ) · **Nổi bật** (số có mức V0–V3, quyết định, sai sót) · **Chờ Andy** (nếu có) · **Hình**. Viết ngắn, tiếng Việt |
| L4 Hình | **Mỗi mục có ít nhất 1 hình**, ưu tiên **biểu đồ số liệu** (dễ hình dung nhất), đặt ngay sau ý nó minh hoạ; chú thích `> **Hình — …** **Cách đọc:** …` (nhìn vào đâu, rút ra gì) + link báo cáo nguồn. Thư mục **`figs/<mã mục>_<TÊN_NGẮN>/`**; dòng đầu mục `Hình:` + link thư mục. Ưu tiên chép **nguyên byte** hình gốc (EXP / RPT `figs/`, không di chuyển bản gốc); không có hình gốc → **vẽ biểu đồ từ số liệu thật** của mục, script lưu ở `Main reports/scripts/`. Phần C liệt kê thư mục + gốc. Ảnh Hydro ghi nguồn (CC BY-NC-SA 4.0); ảnh khách LineVue chỉ nội bộ |
| L5 Không sửa mục cũ | Sai → đính chính ở mục mới (ghi mã mục bị sửa) |
| L6 Máy kiểm | `check_docs` báo vi phạm khi: thư mục `figs/SC-*` không được sổ cái nhắc tới · link hình / thư mục trong sổ cái hỏng · mục `SC-…` thiếu dòng `Hình:` hoặc **không có hình nhúng nào** |
| L7 Cuối phiên (`end` 4d) | Sổ đã phải đủ từ trong phiên (L1, QĐ 66 — **cập nhật liên tục, cùng lượt**); cuối phiên chỉ **rà lại**: `check_docs` 0 vi phạm (gồm `so_cai_thieu`), khối tự sinh Phần A mới (`progress.py`). Thiếu → tự ghi theo L1–L4, không chờ Andy. **Không sinh `Daily Reports.docx`** trừ khi Andy yêu cầu (QĐ 66) |

## 12. TƯ VẤN KIỂM CHÉO (AI khác / dev) — ít hồ sơ, kiểm chéo thật
**Hình thức:** mỗi lượt = **1 tệp chính** `docs/records/consultations/ALN-CONS-NNN_YYYYMMDD_CONSULTATION_REQUEST_TEN.md` (mẫu `CONS_TEMPLATE.md`) hoặc `…_CONSULTATION_REPORT_TEN.md` (mẫu `CONS_TONG_HOP_TEMPLATE.md`) — §5 + **1 thư mục nguyên văn**
`ALN-CONS-NNN/` (`gpt.md`, `grok.md`, `copilot.md`, `dev_<tên>.md` — dán y nguyên, không sửa).
| Luật | Nội dung |
|---|---|
| C1 Khi nào hỏi | Chỉ cho quyết định tốn kém / khó đảo ngược, hoặc thiết kế còn mơ hồ. Điều **đo được / đọc được** → Claude tự kiểm, không hỏi AI |
| C0 Hai loại (QĐ 20) | Dòng `Loại:` ở header. **PHIẾU YÊU CẦU** (gửi đi, mẫu `CONS_TEMPLATE.md`) — khi mình cần hỏi. **TỔNG HỢP TƯ VẤN** (nhận về, mẫu `CONS_TONG_HOP_TEMPLATE.md`) — khi có người tư vấn gửi ý kiến (theo phiếu hoặc Andy tự hỏi): lưu nguyên văn → **§2 phân tích từng báo cáo** → **§3 so sánh các báo cáo** (+ kiểm chứng C4) → **§4 phương án tốt nhất + kế hoạch thử nghiệm nếu cần** → §5 không nhận → §6 việc tiếp theo. Tổng hợp **không phải** phiếu. CONS-001…003 lập trước QĐ 20 giữ dạng cũ |
| C2 Phiếu yêu cầu (QĐ 20) | §1 của tệp CONS loại PHIẾU = **phiếu gửi đi, phải đủ hết**, tự đủ nghĩa (người được hỏi không đọc repo). Bắt buộc 6 mục con, đúng thứ tự: **1.1 Mục đích** (chúng tôi muốn gì) · **1.2 Hiện trạng** (đã có gì: dataset, đơn vị nhãn — `anomaly_id` / nhóm / box / ảnh — kèm định nghĩa, số liệu V0 kèm mã EXP, hình / biểu đồ công khai + "hình cho thấy gì") · **1.3 Vấn đề** (đang phân vân gì, cần tư vấn gì, ngoài phạm vi) · **1.4 Hướng chúng tôi đề xuất** (phương án A / B / C, đang nghiêng về gì vì sao, chỗ cần chi tiết hơn) · **1.5 Kế hoạch thử nghiệm đề xuất — nhờ tư vấn** (mục tiêu, phương án so, dữ liệu + mẫu / cỡ mẫu + đơn vị đếm + cách chia, tiêu chí ĐẠT chốt trước, test rò, chi phí; hoặc "không cần thử nghiệm, vì …") · **1.6 Câu hỏi + khuôn trả lời** (Q1…; mỗi Q: quan điểm · lý do · nguồn có link · độ tin cậy; câu bắt buộc "chỉ ra chỗ chúng tôi có thể sai"). Dòng **Ai soạn:** Claude, hoặc "Andy tự hỏi" + câu gốc chép nguyên. **Không** đưa dữ liệu khách không công khai ra ngoài (L3). Chỉ dán §1 cho người ngoài. Áp dụng từ CONS-005 (check_docs chặn; thiếu dòng `Loại:` cũng chặn) |
| C2b Sau tư vấn | Ý nhận cần **thử nghiệm** → README EXP (mục 1–2 lấy từ 1.3–1.5 đã đối chiếu) → Andy APPROVE → chạy. **Không cần thử nghiệm** → FID → Andy APPROVE → code. Tệp CONS ghi mã EXP / FID ở cột "Đưa vào" |
| C3 Nguyên văn | Andy dán trả lời vào chat + "lưu CONS-NNN <nguồn>" → Claude lưu nguyên văn vào thư mục `ALN-CONS-NNN/`, ghi tên nguồn đúng (O05) |
| C4 Kiểm chứng | Mỗi ý một dòng bảng đối chiếu; **cột kiểm chứng bắt buộc** (V0 đo lại / V1 đọc nguồn gốc / SAI / V3 chưa kiểm). **Hai AI cùng ý ≠ đúng.** Ý V3 không được đưa vào SRS / FID |
| C5 Đóng vòng | Ý nhận → vào SRS / FID / DEC **kèm mã CONS**; ý không nhận → mục 4 "vì sao"; việc mới → PA / CT. Status: DRAFT → DONE |
| C6 Không hỏi lại | Trước khi soạn lượt mới, đọc mục 4 các CONS cũ cùng chủ đề (tra INDEX) |
`check_docs` kiểm: tên đúng mẫu, header, dòng `Loại:` (từ CONS-005), đủ mục theo loại (phiếu 1.1–1.6 · tổng hợp §1–§6), tổng hợp đã DONE phải có thư mục nguyên văn không rỗng.

## 13. LƯU TRỮ THÍ NGHIỆM, DATASET, THAM KHẢO, CỬA VÀO
**Gom theo MÃ, không chia theo loại tệp** (kiểu MLflow / W&B / Hydra); mọi nơi khác chỉ trỏ bằng mã.

### 13.1 Thí nghiệm / đánh giá — một mã, một thư mục
```
experiments/ALN-EXP-001_YYYYMMDD_TEN/     TRONG GIT
  README.md        header + 1 Mục tiêu (Truy vết SRS) · 2 Kế hoạch + TIÊU CHÍ ĐẠT chốt trước · 3 Cách chạy · 4 Kết quả (hình chèn tại chỗ)
                   · 5 Kết luận ĐẠT / KHÔNG ĐẠT · 6 Đánh giá, bài học, vì sao không chọn phương án khác
  config.yaml      tham số (seed, model, dữ liệu, ngưỡng) — chốt cùng kế hoạch
  RUN_INFO.json    TỰ SINH bởi scripts/run_exp.py: commit code (+ có sửa chưa commit không), lệnh, trạng thái, mã thoát, giờ bắt đầu / kết thúc, Python, phiên bản gói, máy, GPU
                   (lượt đầu; các lượt sau ghi RUN_INFO_<run_id>.json, không ghi đè)
  results/         metrics.json, mẫu dự đoán nhỏ
  figs/            hình — README phải liên kết từng hình
  report_vX.Y.docx bản Word (nếu cần) — cùng thư mục, đúng version
runs/ALN-EXP-001/  NGOÀI GIT: checkpoint, dự đoán đầy đủ; mỗi lượt một thư mục run-<run_id>/ (RUN_INFO.json + stdout.log); lượt trước 2026-10-31 giữ stdout.log ngay dưới runs/<mã>/
```
| Luật | Nội dung |
|---|---|
| E0 | **[QĐ 339] Tra kết quả cũ TRƯỚC khi đề xuất EXP / tiêu tiền:** DATASET_TABLE sheet 9 (bộ nhãn) + **sheet 11 `ket_qua_cu`** (dự đoán máy đã có người chấm) + RPT / EXP DONE cùng câu hỏi. Dữ liệu cũ trả lời được (dù n / box khác thiết kế lý tưởng) → **dùng nó, không dựng tập mới, không chạy mới**. README EXP mới (≥ EXP-136) phải có mục **"Kết quả cũ đã tra"** ghi đã tra gì + vì sao chưa đủ — `check_docs.hai_bang_thieu` cảnh báo mỗi tin nếu thiếu. Bài học: EXP-134 dựng 53 ảnh nháp B, định gọi GPT ≈ 2 USD trong khi RPT-030 đã có 702 box tên GPT + Andy chấm (QĐ 338) |
| E1 | Một mã → một thư mục; không tách báo cáo / hình / Word / số liệu ra nơi khác. SRS, INDEX, RPT chỉ **trỏ bằng mã** |
| E2 | Kế hoạch và kết quả cùng README: Status `DRAFT` → `APPROVED` (Andy duyệt kế hoạch + tiêu chí) → chạy → `DONE` (có kết luận). Phép đo không cần FID riêng; FID chỉ cho tính năng / code |
| E3 | Chạy **bằng** `python scripts/run_exp.py ALN-EXP-NNN -- <lệnh>`: từ chối nếu README chưa APPROVED; mỗi lượt một thư mục `runs/<mã>/run-<run_id>/` tạo nguyên tử, tự ghi RUN_INFO.json (RUNNING → COMPLETED / FAILED; không xong = INCOMPLETE) + `stdout.log`; không cờ ghi đè, chạy lại = lượt mới `--parent-run-id`; `--official` từ chối khi lệch `requirements.lock` (FID-005 §3.3) |
| E4 | DONE = đóng băng **phần đo**: tiêu chí, `config.yaml`, số trong §4, kết luận §5. Chạy lại / đổi tiêu chí / đổi số → mã mới, README ghi "thay cho …"; bản cũ Status SUPERSEDED. **[QĐ 339] Phân tích lại tệp kết quả ĐÃ LƯU (không gọi model / API mới, không nhãn mới, 0 USD) không phải "chạy lại"** → ghi thành báo cáo RPT (hoặc mục bổ sung, số cũ giữ nguyên), không mở EXP mới, không cần README APPROVED. **Được bổ sung sau DONE (QĐ 86):** hình vẽ lại từ chính tệp kết quả của lượt chính thức (script trong `figs/`), §6 đánh giá / bài học, Word — tăng phiên bản phụ, lịch sử ghi "không chạy lại, không đổi số / kết luận". EXP DONE phải có hình trong `figs/` (hoặc "Không có hình: <lý do>") + "## 6. Đánh giá" — `check_docs` chặn (CA-021) |
| E5 | Số trong README ghi mức V0–V3; hình trong `figs/` đều được README liên kết |
| E6 | INDEX tự sinh **sổ kết quả**: mã · tên · Status · kết luận ĐẠT / KHÔNG ĐẠT · ngày |
| E11 | **Luật đo lường mang từ LVL — bắt buộc trong mọi README EXP** (ALN-REF-008 §11b(2) + §11c.7; nguồn Andy LVL #2288–#2291): (1) **không dò cấu hình trên test / holdout** — chọn trên validation, test có sổ lượt đọc, holdout một lần (BH-M7 / M8) · (2) ảnh mẫu / nhãn train **chỉ từ phần train** · (3) **ghép 1–1 theo IoU 0,5** (theo khung, theo lớp — FID-000 v0.4 §3.4) + chỉ số E10; IoU 0,75 và ghép tâm 1–1 là số chẩn đoán bắt buộc báo kèm; cách ghép khác chỉ là số phụ (BH-M2; QĐ 23) · (4) R@K **sau gộp trùng**, K khoá trước · (5) mọi thay đổi đo trên **cùng thước** với mốc · (6) khoá **đơn vị đếm + luật vết nhỏ + IoU (có lý do theo cỡ box)** trước khi chạy (BH-M1 / M3) · (7) **nguồn gốc thước** không do ứng viên sinh (BH-M4) · (8) kết luận 3 trạng thái ĐẠT / KHÔNG ĐẠT / INCONCLUSIVE + KTC (BH-M5) · (9) giao nhau train ↔ mọi tập kiểm theo **video + vết** = 0, kiểm bằng code trước khi chấm (BH-D3 / M9). Mẫu `EXP_TEMPLATE.md` có khối ô bắt buộc |
| E12 | **Gỡ ràng buộc an toàn** (ALN-REF-008 §11b(3)): cấu hình mới = phiên bản mới + EXP mới; không ghi đè kết quả cũ; code chỉ **thêm tham số có mặc định giữ hành vi cũ**, test cũ vẫn xanh. "Luật có hai mặt": luật bảo vệ tính đúng của số đo thì giữ; luật tự hạn chế khả năng model phải có bằng chứng mới giữ |
| E13 | **Kết quả kém → xem bảng "giá ràng buộc"** (ALN-REF-008 §11b(4)) **trước khi thêm luật mới**; ghi trong README §6 ràng buộc nào đã xét |
| E14 | **Trích số thí nghiệm** (LVL hoặc ALN) ghi **mã EXP + lượt (thử / chính thức) + dòng**; luôn lấy lượt chính thức / mới nhất; đọc hết §4 kết quả trước khi đánh V0 (BH-R8; CA-001 ALN, CA-075 LVL) |
| E10 | **Chỉ tiêu theo chuẩn, chọn theo loại đầu ra** (chép từ LVL AIMS §13.1, Andy #612): mọi EXP / RPT có số đo ghi **chỉ số chính chuẩn** ở bảng E10 dưới đây cho đúng loại đầu ra; chỉ số riêng (vd F1 @ IoU 0,3) chỉ là **số phụ**, ghi rõ "phụ". Không tính được chỉ số chuẩn → ghi vì sao (vd "VLM không có điểm tin cậy") |

> **[QĐ 161 — 2026-11-07] Ngoại lệ LineVue:** với box trên dữ liệu **LineVue**, ngưỡng IoU chính = **0,3** (P / R / F1 @ IoU 0,3; AP30 khi có điểm tin cậy) — **bắt buộc kèm** IoU 0,5 + ghép tâm. Hydro và dữ liệu khác giữ bảng dưới (IoU 0,5). Lý do: vết LineVue mảnh (rộng TV 25 px). [Nguồn](../records/source/20261107_andy_aln_qd161_iou_03_linevue.md)

**Bảng E10 — chỉ tiêu chuẩn theo loại đầu ra** (mức V2: chuẩn công khai COCO / PASCAL VOC / DOTA / MVTec AD; công cụ: `pycocotools`, `anomalib` — cài khi cần, chưa có trong requirements)
| Loại đầu ra (ví dụ model) | Chỉ số chính (chuẩn) | Bắt buộc kèm | Cách tính |
|---|---|---|---|
| **Box có điểm tin cậy** — detect (RF-DETR, YOLO, SAM 3 khi tìm bằng chữ) | **mAP@[.5:.95]** (chuẩn COCO) | **AP50** (chuẩn VOC) · AP75 · AP từng lớp · AR@100 · P / R / F1 tại ngưỡng vận hành (ngưỡng chọn trên dev, không chọn trên test) | `pycocotools` `COCOeval(iouType="bbox")` |
| **Box không có điểm** — VLM zero-shot (Qwen, GPT) | **P / R / F1 @ IoU 0,5** (ghép 1-1) | P / R / F1 @ IoU 0,3 (phụ) · số box / ảnh · tỉ lệ ảnh không có box · báo nhầm trên ảnh tốt. **Không dựng mAP bằng điểm tự đặt**; lấy được xác suất token → coi là điểm → dòng trên | ghép Hungarian 1-1 (module `score`, chép ở A3) |
| **Box xoay (OBB)** | **mAP@0.5** theo IoU đa giác (chuẩn DOTA) | P / R / F1 @ IoU 0,5 | IoU đa giác |
| **Mask instance có điểm** — segment + detect (SAM 3, RF-DETR seg) | **mask AP@[.5:.95]** (chuẩn COCO) | mask AP50 · AP75 · AR@100 | `COCOeval(iouType="segm")` |
| **Mask từ prompt cho trước** — SAM 3 nhận box / điểm gold | **mIoU** (IoU mask trung bình theo vật) | **Dice** trung bình · tỉ lệ vật IoU ≥ 0,5 / ≥ 0,75 · vật mảnh (cáp, vết nứt): clDice tuỳ chọn | IoU / Dice từng mask với gold |
| **Phân vùng ngữ nghĩa (pixel)** | **mIoU theo lớp** | Dice / F1 pixel từng lớp | ma trận nhầm lẫn pixel |
| **Điểm (point)** — VLM chỉ điểm | **P / R / F1 point-in-box** (ghép 1-1) | point-in-mask (khi có mask gold) · số điểm / ảnh. Không có chuẩn công khai → ghi "chuẩn nội bộ ALN" | điểm nằm trong box / mask gold |
| **Cấp ảnh, có điểm** — ảnh lỗi / tốt | **AUROC cấp ảnh** | AP (AUPR) · Recall @ FPR cố định (vd FPR 5 %) · P / R / F1 tại ngưỡng vận hành · ma trận TP / FN / FP / TN | `sklearn.metrics` |
| **Cấp ảnh, chỉ có / không** — VLM trả lời yes / no | **P / R / F1** (lớp dương = lỗi) | TPR · FPR · TPR − FPR (Youden J) · ma trận TP / FN / FP / TN | đếm |
| **Phát hiện bất thường** (anomalib) | **AUROC cấp ảnh** + **AUPRO** (FPR ≤ 0,3; chuẩn MVTec AD) | AUROC pixel · F1 cấp ảnh tại ngưỡng vận hành | `anomalib` metrics |

Luật chung bảng E10: (a) **KTC 95 % bootstrap theo nhóm** (vết / khung / lượt) cho chỉ số chính; (b) ghi **đơn vị đếm** (box / vật / vết / ảnh / pixel) và **lớp dương**; (c) báo **theo lớp** khi có lớp (QĐ 167 — theo lớp Hydro, không theo mức), kèm bản gộp; **[QĐ 324] chỉ số chính theo lớp của cây lớp AutoLine** (8 lớp lỗi; **OTHER** báo riêng, train = vùng âm — QĐ 280 / 286); số trên Hydro (nếu cần) theo 7 nhãn gốc. *Bản trước: "chỉ 7 lớp Hydro; không có `other`" (QĐ 164 → QĐ 2 → QĐ 18) — hết hiệu lực;* (d) báo cáo gửi James chỉ P / R / F1 + 1 câu kết (LVL #451), chỉ số chuẩn đầy đủ nằm ở README / Word của EXP; (e) EXP đã DONE không sửa (E4) — chấm lại theo E10 trên tệp dự đoán đã lưu = **báo cáo RPT phân tích lại, 0 USD** (QĐ 339); chỉ khi phải chạy model / API mới → mã EXP mới.

Báo cáo tổng hợp (RPT) cùng kiểu: thư mục `docs/records/reports/ALN-RPT-NNN_YYYYMMDD_TEN/` (README + figs + docx). Bản đã gửi → chép thêm vào `sent/` (§4).

### 13.2 Dataset
Dữ liệu (ảnh, nhãn) ở `data/raw/<tên_nguồn>/` — **không bao giờ vào git**. Mỗi bộ có **thẻ** `docs/records/datasets/ALN-DS-NNN_…md` (nguồn, licence, số ảnh / nhãn,
sha256 tệp nhãn, đường dẫn, dùng cho FID / EXP nào). Dữ liệu khách không gộp giữa dự án **— trừ model nền theo D3 (SRS-DATA-013)**; không công khai → không ra dịch vụ ngoài (ngoại lệ LineVue D4).
| Luật | Nội dung |
|---|---|
| D1 Nhập, không trỏ | Dữ liệu từ `D:\LineVue_Label` / `D:\Auto_Label` / Roboflow **nhập** (chép) vào `data/raw/<nguồn>/` từng nguồn **sau khi Andy duyệt quyền** (QĐ 170 câu 3; được chép > 1 GB cho việc này); đọc nguồn chỉ đọc, sha256 khớp manifest đóng băng LVL (LVL-RPT-041 §3) — lệch → dừng, báo Andy. "Nhập trước, xoá sau" (bài học LVL CA-074) |
| D2 Manifest có `usage` | Mỗi bộ có manifest sha256 từng tệp + trường **`usage`** (danh sách giá trị: `define_class` · `gold` · `train_candidate` · `eval_only` · `reference`) — quyền đọc ≠ quyền train. **Đây là tên chuẩn duy nhất:** lệnh train chỉ nhận bộ có `usage` chứa `train_candidate` và **không** chứa `gold` (SOFTWARE_ARCHITECTURE §3 luật 2); không dùng cách gọi khác (vd `usage.train`) |
| D3 Gộp train có điều kiện | **QĐ 4 (2026-10-29):** được gộp Hydro + LineVue + dataset ngoài để train model nền — lệch có chủ đích slide SL1 "Client data is never pooled" (SRS-DATA-013, thay DATA-009). README EXP train gộp ghi đủ điều kiện (a)–(f): nguồn Hydro-Québec · licence + `usage: train_candidate` từng bộ · DS-007 khi có dữ liệu (quyền QĐ 8) · LineVue **vẽ mới** theo Hydro (QĐ 10) · không gold · dataset ngoài đã chuẩn hoá. Model có Hydro giao được Kinectrics và khách khác (QĐ 161, QĐ 3, QĐ 8) |
| D4 Ngoại lệ LineVue | **QĐ 36 → QĐ 171:** dữ liệu LineVue được dùng train / dev / test, được gửi dịch vụ AI ngoài, được lên GitHub (quyền). Ảnh LineVue **ở `data/`, ngoài git** (#533) — chỉ commit thẻ DS + sha256; đưa ảnh vào git vẫn hỏi Andy trước |
| D5 Kho luôn mới | Mỗi khi **thêm hoặc đổi dữ liệu** của một dự án (kéo task CVAT, tệp nhãn, split, tập bàn giao dưới `projects/<project_id>/data/`) → **trong cùng lượt** sinh lại bảng dữ liệu của dự án đó + cập nhật thẻ DS; đếm vết theo lớp lỗi, không lấy số box (từ LVL #1951, CA-068). **Đã có (2026-10-29, Andy tin #39):** `scripts/data_table.py` — đọc `configs/data_sources.yaml` + `manifest_sha256.json`, so đĩa (thiếu / thừa / đổi cỡ; `--deep` sha256), sinh **`data/DATASET_TABLE.md`**; `--check` báo biến động / bảng cũ ở `start` 5c + `end` 4c (ALN-REF-008 BH-D7, N6). **Thêm 2026-10-30 (Andy Tin #159, chép cách LVL `LINEVUE_DATA_TABLE.xlsx`):** cùng lượt sinh **`data/DATASET_TABLE.xlsx`** = bảng Excel dataset duy nhất (9 sheet chia dữ liệu theo mục đích, chép ALN-RPT-003 v0.3) bằng `scripts/dataset_xlsx.py`; sheet 2 lấy số tệp / GB / trạng thái kho trực tiếp từ manifest; ô `0_Tong_quan!B3` = sha256 kho → `--check` báo **Excel cũ** khi lệch kho hoặc khi kết quả EXP-010 / script / `data_sources.yaml` mới hơn tệp. Bộ mới trong `data_sources.yaml` tự hiện ở sheet 2 với trạng thái "CHỜ ANDY"; khi đổi mục đích / vai trò (FID-001 / FID-002 chốt) → sửa dòng trong `dataset_xlsx.py` rồi chạy lại. Tệp đang mở trong Excel → lệnh báo lỗi, đóng tệp rồi chạy lại. Không đặt trong pytest vì dữ liệu ngoài git (máy không có dữ liệu → "không có trên máy", không lỗi). Đếm vết theo lớp vào bảng: thêm khi có nhãn AutoLine (FID a / b). **Thêm 2026-11-03 (CA-028, QĐ 114):** bộ nhãn (pilot / E2 / gold …) đăng ký `configs/data_sources.yaml` → `bo_nhan` (sha danh sách + nhãn, vai trò, `loai_khoi_train`); bảng có mục "Bộ nhãn" + "Kiểm rò theo cụm khung" (sheet `9_LineVue_bo_nhan`); `--check` báo biến động khi sha nhãn đổi · tệp `runs/*/cvat/*_khoa_*.json` chưa đăng ký · ảnh train / đo giờ cùng cụm khung với ảnh gold chưa loại. `run_exp.py` hiện ghi `git_commit` / `git_dirty` nhưng **ghi đè** `RUN_INFO.json` / `runs/<mã>/` và không chặn code bẩn → sửa ở A3 (BH-P4, N7) |
| **D6 Đọc qua registry** (CA-052, Andy Tin #1742 / #1743, 2026-11-15) | Chiều **đọc** của D5: mọi FID / EXP / script **lấy ảnh, nhãn, bộ nhãn, vai trò dữ liệu từ `configs/data_sources.yaml`** (`bo_nhan` + `nhan_sha256`; = nguồn của `data/DATASET_TABLE.xlsx`) và **kiểm sha trước khi dùng** — **không** dùng đường dẫn cứng / loader của EXP cũ (có thể trỏ bản nhãn cũ: EXP-134 lượt đầu đọc nhãn trước QĐ 138). Vai trò video theo V3.1 (`V3_KIEM_KE/manifest_linevue_v3.csv` + §7). README EXP ghi rõ id bộ nhãn trong registry; số box / lớp dựng được phải khớp sheet `9_LineVue_bo_nhan`, lệch → dừng, báo Andy. Kết quả dẫn xuất cũ (dự đoán RF, kết quả GPT) cũng tra trước khi chạy mới (QĐ 227 / 329) |
| **D7 Sổ đặc tính — một nguồn đặc tả** (QĐ 336, Andy Tin #1748 — BẮT BUỘC) | **ĐẶC TẢ = `docs/records/references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx`** (6 sheet A–E), **sinh từ `configs/ref018_v3/*.yaml`** bằng `python scripts/ref018_v3.py --excel` — không sửa tay Excel. **Đọc:** FID / EXP / prompt lấy định nghĩa lớp (sheet A), đặc tính theo **`feature_id`** + `trang_thai` + `quyen_dung` (sheet C) và họ công thức + script (sheet E); không tự đặt tên / công thức đặc tính ngoài sổ (đặc tính mới → thêm dòng YAML trước). **Ghi cùng lượt:** EXP đo đặc tính DONE / đổi định nghĩa / đổi trạng thái / dữ liệu nguồn bị tiếp xúc (vd `_14` MEASURED) → sửa YAML + sinh lại sổ. **Kiểm:** `ref018_v3.py --check` ở `start` 5c / `end` 4c (sổ cũ hơn YAML → ALERT). Cùng DATASET_TABLE (D5 / D6) = **hai bảng bắt buộc**, có ở CLAUDE.md + dòng nhắc §8.1 |

### 13.3 Tài liệu tham khảo + cửa vào duy nhất
- **Cửa vào:** Andy thả **mọi thứ** (ảnh, dataset, PDF, trang web, ảnh chụp màn hình, trả lời AI) vào `_inbox/` (ngoài git) — hoặc dán vào chat + `lưu tham khảo: <chủ đề>`.
- `start` thấy `_inbox/` có tệp → liệt kê, hỏi Andy; Andy gõ `xử lý inbox` bất cứ lúc nào. Claude phân loại rồi **làm trống** inbox:
| Loại | Về đâu | Hồ sơ |
|---|---|---|
| dataset | `data/raw/<tên>/` (ngoài git) | thẻ DS |
| tài liệu đọc thêm / học | `docs/records/references/ALN-REF-NNN/` (tệp gốc) | REF (nguồn, V1 / V2, thẻ chủ đề) |
| lời Claude giải thích đáng giữ | — | REF gắn **V3 "Claude giải thích, chưa kiểm"** |
| trả lời AI / dev cho một câu hỏi | `consultations/ALN-CONS-NNN/` | bảng đối chiếu CONS (§12) |
| hình cho thí nghiệm / báo cáo | `experiments/<mã>/figs/` hoặc `reports/<mã>/figs/` | README liên kết |
| ghi chú riêng Andy | `docs/records/Andy_Note/` | — |
- `end` thấy `_inbox/` còn tệp → báo Andy. Phân biệt: **references** = kiến thức dùng lâu · **consultations** = hỏi để quyết một việc · **Andy_Note** = ghi chú riêng.

### 13.4 Chép từ LVL + giữ checkpoint
*Mã KT1–KT4 (kế thừa) — trước v2.28 tên K1–K4, trùng tên 5 lớp kiểm soát AI §8 (RPT-056 §J dòng 17).*
| Luật | Nội dung |
|---|---|
| KT1 Chép chọn lọc theo đợt | Code LVL chép theo giai đoạn (A3: 3a → 3b), đổi namespace `lvl` → `autoline`, `project_id = autoline` (QĐ 170 câu 1, 2, 7). Mỗi tệp qua **danh sách kiểm 5 mục**: import đủ · grep `linevue` / `projects/linevue` / `LineVue_v1` / `mold` / `parents[2]` / `lvl` = 0 (trừ dòng ghi nguồn) · mặc định đúng · test xanh · 1 dòng [SO_KE_THUA.md](../records/SO_KE_THUA.md) (nguồn @ commit + sha256) |
| KT2 Không chép | `configs/projects/*.yaml` LVL làm cấu hình chạy · gold / split / nhãn v1.5 làm đáp án · script ghi cứng `projects/linevue` · QĐ / EXP / RPT cũ (chỉ trỏ link `LVL-…@lvl-v1.5-final`) |
| KT3 Kết quả kế thừa | Kết luận thí nghiệm LVL chỉ dùng khi có dòng SO_KE_THUA mục B (điều kiện + có đo lại không); không tính vào trạng thái bước `pipeline_map` khi chưa đo lại ở AutoLine |
| KT4 Checkpoint | Mỗi lượt train chỉ giữ **checkpoint cuối + checkpoint được chọn** (`runs/<mã>/`, ngoài git); ổ D trống < 50 GB → báo Andy trước khi chạy tiếp |

*AIMS_MANUAL v2.3 APPROVED | AutoLine | 2026-10-29 — từ ISO_lean_template + bổ sung chọn lọc LVL (A1)*

## 14. CHUẨN QUẢN LÝ DỰ ÁN — bộ mang sang dự án mới (Andy Tin #173, 2026-10-30)
**Mục đích:** mọi dự án dùng **cùng một chuẩn** để lập kế hoạch, theo dõi tiến độ và báo cáo cho chủ dự án. Dự án mới **chỉ cần copy bộ tệp ở §14.5**, thay mã dự án, là đủ chuẩn. Ba thứ chủ dự án xem: **trang tiến độ** (`pipeline.html`), **sổ cái** (bản Word `Daily Reports.docx`), **bảng dataset** (`data/DATASET_TABLE.xlsx`) — đều tự sinh, không sửa tay. [Nguồn](../records/source/20261030_andy_aln_chuan_quan_ly_du_an.md)

### 14.0 Quản lý theo lưu đồ pipeline (QĐ 54 — [ALN-REF-012](../records/references/ALN-REF-012_20261031_QUY_TRINH_PIPELINE_TEMPLATE.md))
Kế hoạch đi theo **lưu đồ nguồn** (AutoLine: 3 slide James), không theo đợt viết code. Căn cứ: ISO/IEC 5338 (vòng đời AI) · ISO/IEC/IEEE 29148 (ma trận truy vết) · CRISP-ML(Q).
| Luật | Nội dung |
|---|---|
| L1 Lưu đồ là gốc | Bước = ô trên lưu đồ. Bước thêm ngoài lưu đồ ghi nguồn (QĐ / SRS) ngay cạnh |
| L2 Đủ ô | Mỗi bước: FID · code · EXP · việc backlog · cổng sang bước kế |
| L3 Một FID một bước | FID mới khai bước ở dòng đầu (`Bước pipeline: N`). Không viết FID kiểu "đợt chép code" gom nhiều bước |
| L4 Code phải nối | Code viết khi bước cần và nối ngay vào chỗ chạy; chưa nối = `IMPLEMENTED_UNWIRED`, không tính xong |
| L5 EXP là cổng | README + tiêu chí chốt trước khi chạy; kết luận ĐẠT / KHÔNG ĐẠT / INCONCLUSIVE theo luật đã chốt |
| L6 Theo thứ tự | **(QĐ 89) Cổng bước = báo tiến độ, KHÔNG chặn làm việc** — được làm bước sau khi bước trước còn việc chờ; ghi ở `dang_lam`. ~~Xong bước mới sang bước kế~~ |
| L7 Một bảng máy sinh | Một nguồn thứ tự: `configs/pipeline_map.yaml` mục `quy_trinh` (+ `dang_lam`); backlog `thu_tu_chuan` phải trùng (test). `progress.py` sinh lưu đồ + bảng "Quy trình từng bước" đầu `pipeline.html` |
| Epic | 1 epic = 1 đoạn liền của lưu đồ (E0 nền ISO · E1 bước 0–1 · E2 bước 2 · E3 bước 3–4 · E4 bước 5 · E5 bước 6–8 · E6 bước 9 · E7 bước 10 · E8 bước 11) |
| Báo cáo | Mỗi lần báo việc: **bước mấy · ô James (J01…) · FID / EXP nào · còn thiếu · sẽ làm** |
| **L8 BẮT BUỘC bám `pipeline.html`** (Andy 2026-10-31, hàng đợi #268) | (a) **Trước** khi làm việc nào: việc đó phải nằm trong một bước của `quy_trinh` (có mã ALN); không có → hỏi Andy / thêm vào bước trước, không làm ngoài bảng. (b) **Sau** mỗi việc: cập nhật `dang_lam` (bước · mã · còn thiếu · sẽ làm) → `python scripts/progress.py` → `pipeline.html` khớp hồ sơ. (c) Cuối phiên / khi đổi bước: cập nhật **ALN-RPT-008** (quy trình + hiện trạng theo bước). (d) Ô James J01–J21 (`james_luu_do`) là đề bài gốc; mọi ô phải gắn ≥ 1 bước (máy kiểm); bước không có ô J ghi rõ THÊM + nguồn QĐ |
| **L9 Khép bước** (QĐ 100, Andy #814 "từng bước xong phải chốt lại báo cáo và kết quả cuối cùng. không đạt tìm hướng mới đề xuất. và tiếp tục qua bước sau") | Khi xong một bước, **cùng lượt**: (a) **chốt báo cáo** (RPT / EXP README → DONE, có bảng "kết quả cuối" + hình); (b) ghi **kết luận ĐẠT / KHÔNG ĐẠT / MỘT PHẦN**; (c) **không đạt / một phần → mục "hướng mới đề xuất"** (việc gì, giải quyết vấn đề gì, cần QĐ nào) → đưa vào `backlog.yaml` (chờ Andy); (d) cập nhật **lưu đồ FINAL** (`docs/records/BO_CHOT/luu_do_stage_0_1_2*.html` + png: ô bước → XONG + số cuối) · `dang_lam` / `pipeline.html` · bảng kết quả · sổ cái; (e) rồi mới báo **bước kế** |

### 14.1 Kế hoạch = backlog chuẩn (kiểu Jira / WBS)
| Luật | Nội dung |
|---|---|
| B1 Một nguồn | `configs/backlog.yaml` là **nguồn duy nhất** của kế hoạch. Không ghi kế hoạch / việc mở ở nơi khác; PROJECT_STATUS chỉ trỏ mã |
| B2 Một mã | Mỗi việc **một mã `<MÃ>-nnn`** (vd `ALN-025`), một dãy số. Epic = `<MÃ>-001…`; việc con đánh số theo **dải của epic** (epic 3 → `<MÃ>-03x`) để nhìn mã là biết epic. Không đổi mã khi đổi tên / đổi epic; mã đã bỏ không dùng lại |
| B3 Phân cấp | Mốc `P0…P4` (nhóm thời gian, không phải việc) → **Epic** → Story / Task / Decision → Sub-task (cha là Story) |
| B4 Loại | **Epic** · **Story** = đặc tả FID → code + test · **Task** = EXP, dữ liệu, hạ tầng · **Decision** = việc chủ dự án quyết (người = chủ dự án) |
| B5 Trạng thái | `Backlog` (làm sau, ghi điều kiện kích hoạt) · `To Do` · `In Progress` · `Waiting Andy` · `Blocked` · `Done` |
| B6 Trường | cha · tên · trạng thái · người · **blocked_by** (mã) · cho (điều kiện chữ) · **DoD** (tiêu chí xong) · tài liệu (FID / EXP / CONS / QĐ) · mã cũ · **kiem** · xac_nhan · ghi chú |
| B7 Máy tính | `scripts/backlog.py`: có `kiem` đạt → **Done** · To Do ↔ Blocked theo `blocked_by` · Epic Done khi mọi việc con Done. Done không kiểm được bằng code → bắt buộc `xac_nhan` |
| B8 Tài liệu ≠ việc | FID / EXP / CONS / RPT là **tài liệu gắn vào việc**. Truy vết một chiều: SRS → Epic → Story / Task → tài liệu → test. Mọi FID / EXP có tệp phải gắn vào ≥ 1 việc |
| B9 Nói bằng mã | Claude nói về việc **luôn kèm mã** (`ALN-026 …`). Việc mới Andy giao → dòng hàng đợi (§11b) **và** việc mới trong backlog nếu là việc kế hoạch |
| B10 Máy kiểm | `tests/test_backlog.py`: mã trùng / sai dạng · cha sai · blocked_by không có · vòng phụ thuộc · Done không bằng chứng · FID / EXP chưa gắn → đỏ, chặn commit |

### 14.2 Báo cáo main = sổ cái duy nhất + bản Word
| Luật | Nội dung |
|---|---|
| R1 Nơi | `docs/records/Andy_Note/Main reports/SO_CAI_<TÊN>.md` — **một sổ duy nhất** (check đỏ nếu > 1); mẫu `SO_CAI_TEMPLATE.md` cùng thư mục |
| R2 Cấu trúc | Phần A toàn dự án (bảng tổng + dòng thời gian + **biểu đồ hành trình**) · Phần B sự kiện `SC-YYYYMMDD-NN` (mới nhất trên cùng) · Phần C danh mục thư mục hình |
| R3 Nội dung mục | Làm gì (link hồ sơ + mã backlog) · Nổi bật (số có mức V0–V3) · Chờ Andy · **≥ 1 hình, ưu tiên biểu đồ**, chú thích "Cách đọc" + link báo cáo gốc; chi tiết để ở báo cáo gốc |
| R4 Hình | thư mục `figs/<mã mục>_<TÊN>/`; chép nguyên byte hình gốc, không có thì vẽ biểu đồ từ số thật (script ở `Main reports/scripts/`) |
| R5 Khi ghi | trong cùng lượt khi có sự kiện chính; **cuối phiên hỏi chủ dự án cần cập nhật gì, không có thì Claude tự ghi** (§11d L7) |
| R6 Bản Word | `Daily Reports.docx` sinh từ sổ (`Main reports/scripts/md_to_docx.py`) **chỉ khi chủ dự án yêu cầu** (QĐ 66), không sửa tay; trang tiến độ `pipeline.html` tự sinh cùng thư mục |
Luật chi tiết từng điểm: §11d L1–L7.

### 14.3 Bảng dataset
`data/DATASET_TABLE.md` + `.xlsx` tự sinh bằng `python scripts/data_table.py` từ `configs/data_sources.yaml` + manifest; `--check` ở `start` / `end` báo biến động hoặc bảng cũ — §13.2 D5.

### 14.4 Nhịp làm việc (chuẩn cho mọi dự án)
| Lúc | Làm gì | Lệnh / tệp |
|---|---|---|
| Mở phiên `start` | tiến độ (hook SessionStart) + **backlog** (Waiting Andy · In Progress · To Do sẵn sàng) + kho dữ liệu | `progress.py --quiet` (hook, không chạy lại) · `backlog.py` · `data_table.py --check` |
| Trong phiên | việc mới → hàng đợi + mã backlog; sự kiện chính → mục sổ cái; dữ liệu đổi → sinh lại bảng dataset | `backlog.yaml` · `SO_CAI_<TÊN>.md` · `data_table.py` |
| Đóng phiên `end` | 4b cập nhật backlog · 4c kho dữ liệu · **4d hỏi chủ dự án cần cập nhật gì vào sổ cái** → ghi + sinh lại Word | `.claude/commands/end.md` |

### 14.5 Bộ tệp copy sang dự án mới
| Tệp | Vai trò | Khi copy |
|---|---|---|
| `scripts/backlog.py` · `tests/test_backlog.py` | tính trạng thái + kiểm backlog | đổi tiền tố mã `ALN` trong `KEY_RE` |
| `configs/BACKLOG_TEMPLATE.yaml` | mẫu backlog | chép thành `configs/backlog.yaml`, thay `ALN` |
| `scripts/progress.py` · `tests/test_progress.py` · `configs/pipeline_map.yaml` | sinh `pipeline.html` (bảng backlog kiểu Jira đứng đầu) | đổi mã hồ sơ `ALN-` |
| `scripts/ban_do_tai_lieu.py` · `tests/test_ban_do_tai_lieu.py` · `docs/records/Andy_Note/BAN_DO_TAI_LIEU_HE_THONG.md` *(máy sinh — không sửa tay)* | bản đồ file nguồn + hệ thống 6 lớp cho Andy theo dõi; `progress.py` gọi mỗi lần chạy (kể cả hook SessionStart) → link luôn mới; tệp có phiên bản trong tên tự trỏ bản mới nhất (Andy Tin #1694–#1696) | sửa danh sách `LOP` trong script khi thêm / bớt tài liệu điều khiển |
| `scripts/data_table.py` · `scripts/dataset_xlsx.py` · `tests/test_data_table.py` | bảng dataset `.md` + Excel | sheet mục đích trong `dataset_xlsx.py` viết lại theo dự án |
| `scripts/check_docs.py` (phần `so_cai_issues`) · `tests/test_check_docs.py` | kiểm sổ cái | không đổi (tìm `SO_CAI_*.md`) |
| `docs/records/Andy_Note/Main reports/SO_CAI_TEMPLATE.md` · `Main reports/scripts/md_to_docx.py` · `Main reports/scripts/hanh_trinh_du_an.py` | sổ cái + bản Word + biểu đồ hành trình | chép mẫu thành `SO_CAI_<TÊN>.md`; sửa danh sách chặng trong `hanh_trinh_du_an.py` |
| `.claude/commands/start.md` · `end.md` (5b / 5c · 4b / 4c / 4d) | nhịp phiên | đổi tên dự án |
| AIMS §11d + §13.2 D5 + **§14** (mục này) | luật | chép nguyên |
**Cách nhanh nhất:** đưa bộ tệp này vào khuôn `D:\ISO\ISO_lean_template` (lệnh `sync_template.py new … --code <MÃ>` tự thay mã) — cần chủ dự án cho phép vì `D:\ISO` ngoài dự án (§14.6).

### 14.6 Đưa vào khuôn ISO chung (chưa làm — chờ chủ dự án)
Khuôn `D:\ISO\ISO_lean_template` hiện lấy **LVL** (đã đóng băng) làm dự án gốc (`@source` trong `TEMPLATE_FILES.txt`) và chưa có bộ §14.5. Việc cần: đổi `@source` sang dự án đang chạy, thêm các tệp §14.5 vào `TEMPLATE_FILES.txt` (mode `sync` cho code, `own` cho AIMS / lệnh phiên, `skel` cho `backlog.yaml` / sổ cái mẫu), chạy `sync_template.py pull` + test. Ghi ngoài `D:\AutoLine` → hỏi chủ dự án trước (L3 / L4).

## 15. VÒNG ĐỜI PHÁT TRIỂN — PILOT → BUILD → OPERATE → IMPROVE → RELEASE (QĐ 381, Andy Tin #2388, 2026-11-18)
**Quy tắc lâu dài, áp mọi phiên.** Mỗi **thành phần** (nháp, đo pixel, gọi lớp, luật "là lỗi", Stage 1, Stage 2, nghiệm thu) có một giai đoạn. **Trạng thái thật = `configs/lifecycle.yaml`** (một nguồn, máy kiểm `tests/test_lifecycle.py`); mục này chỉ định nghĩa + quy tắc — không chép bảng trạng thái ra nơi khác (PROJECT_STATUS chỉ tóm 1 dòng + trỏ YAML).

### 15.1 Năm giai đoạn
| Giai đoạn | Mục đích | Sản phẩm | Hồ sơ |
|---|---|---|---|
| **PILOT** | trả lời một câu hỏi chưa biết bằng số (cách làm mới) | README EXP (Andy duyệt — QĐ 109) → kết quả + báo cáo | EXP · RPT · sổ cái |
| **BUILD** | biến cách làm đã chọn thành công cụ chạy được | code đọc cấu hình (không số viết cứng) + test + công cụ người dùng (trang chấm khoá, câu hỏi in sẵn) | FID (nếu cần) · test · CHANGELOG |
| **OPERATE** | chạy thật theo lô, tạo nhãn / sản phẩm, **đo kèm** | nhãn có provenance + chỉ số vận hành mỗi lô | registry DATASET_TABLE · sổ cái mỗi lô |
| **IMPROVE** | chỉnh trong lúc vận hành từ chỉ số lô | bản YAML / luật mới có phiên bản → áp lô kế | QĐ ngắn · Sổ đặc tính · sổ cái |
| **RELEASE** | nghiệm thu + bàn giao | báo cáo nghiệm thu (Gold v2 video mới, 2 cổng QĐ 322) | QĐ · RPT nghiệm thu |
IMPROVE là **vòng lặp trong OPERATE**, không phải trạm dừng: thành phần ở IMPROVE vẫn chạy lô bằng bản hiện hành trong khi bản mới được đề xuất.

### 15.2 Điều kiện chuyển + ai quyết (máy đọc: `lifecycle.yaml` `cong`)
| Chuyển | Điều kiện | Ai quyết | Hình thức |
|---|---|---|---|
| PILOT → BUILD | báo cáo pilot có số V0 + hướng được chọn | **Andy** | QĐ |
| BUILD → OPERATE | code đọc cấu hình + test xanh + check_docs sạch + công cụ người dùng khoá + dữ liệu đăng ký registry | **Claude** | báo Andy + sổ cái |
| OPERATE → IMPROVE | chỉ số vận hành chạm mức cảnh báo (§15.4b) hoặc Andy nêu lỗi lặp | **Claude** | đề xuất có số |
| IMPROVE → OPERATE | thay đổi vào YAML có phiên bản + test xanh | **Claude** (QĐ 382) | áp + báo Andy + sổ cái — không chờ "ok" |
| OPERATE → RELEASE | Gold v2 video mới (T45) qua 2 cổng + chỉ số vận hành ổn định ≥ 3 lô | **Andy** | QĐ + RPT nghiệm thu |
| quay lại PILOT | cần cách làm mới mà vận hành **không đo được** VÀ sai thì tốn kém | **Andy** | README EXP (QĐ 109) |

### 15.3 Trạng thái thực tế (18/11 — chi tiết + bằng chứng ở `configs/lifecycle.yaml`)
Stage 0 nháp · đo pixel · gọi lớp · **Stage 1 = OPERATE** · luật "là lỗi" 3 vùng = IMPROVE · Stage 2 train + nghiệm thu = PILOT (chờ đủ nhãn / video mới T45). Chưa thành phần nào RELEASE.

### 15.4 OPERATE — quy trình một lô Stage 1 (không cần README EXP)
```
① CHỌN LÔ      ~20–30 ảnh chưa dùng (luật loại như chon_lo3: ảnh đã dùng · cùng cụm khung · Gold · cách ly) → runs/STAGE1/lo_<LO>/danh_sach.json + sha
② NHÁP + ĐO    nháp B + SAM 3 + đặc tính (dùng số đo đã có nếu cùng code / sha — QĐ 227) → luật 3 vùng đọc YAML
③ TRANG        python scripts/stage1_trang.py --lo <LO> --nguon <NGUỒN>  (màu 3 vùng · câu hỏi chấm in sẵn · khoá trong lượt)
④ NGƯỜI        Andy chấm → ⬇ verify_ket_qua.json vào runs/STAGE1/lo_<LO>/review/
⑤ GHI          registry `CA-LV-<lo>` (+ sha nhãn) → python scripts/data_table.py · 1 dòng sổ cái SC-… · chỉ số §15.4b
⑥ IMPROVE?     chỉ số chạm cảnh báo → đề xuất có số (§15.5); không → lô kế
```
QĐ 109 (README trước khi chạy) áp cho **PILOT**; lô OPERATE theo quy trình này. Lượt chấm không đổi nghĩa nút / trang giữa chừng — đổi → lượt mới (CA-055).

### 15.4b Đo lường chạy kèm mỗi lô (không phải thử nghiệm riêng)
Từ `verify_ket_qua.json` (log người) + `may.json` (máy) của lô — danh sách + mức cảnh báo ở `lifecycle.yaml` `do_luong_van_hanh`: **công giây / ảnh** · **box người phải xem / ảnh** · **máy tự quyết đúng** (🔴 giữ ✓ + ⚪ không đổi) · **lớp được chấp nhận** · **vết vẽ thêm / ảnh** (máy sót) · **box trùng** · **nhãn tích luỹ** (đủ ~200 ảnh → mở PILOT Stage 2). Các câu hỏi trước đây định làm thử nghiệm riêng (recall độc lập, chất lượng mask, công vẽ tay ↔ xác nhận) **đo trong vận hành** khi cần: vd thêm vài ảnh vẽ mù vào lô, hoặc trang một câu chấm mask — không mở EXP.

### 15.5 IMPROVE — chỉnh trong lúc chạy
Đề xuất = chỉ số lô + bảng trước / sau trên nhãn đã có + bản YAML đề xuất → Andy "ok" → QĐ ngắn → sửa YAML (`chuan_v02_khoa.yaml` …) + Sổ đặc tính tự sinh → lô kế dùng bản mới; ghi phiên bản YAML vào `may.json` của lô. **Không mở thử nghiệm riêng khi dữ liệu vận hành trả lời được** (CA-056 — thiên về kiểm chứng).

### 15.6 RELEASE
Chỉ khi: Gold v2 trên video mới (T45) đạt 2 cổng QĐ 322 (chất lượng + công người) · chỉ số vận hành ổn định ≥ 3 lô liên tiếp · RPT nghiệm thu · QĐ Andy. Trước đó mọi số là PILOT / vận hành, không gọi là nghiệm thu.

### 15.7 Quyền quyết định
| Ai | Được quyết |
|---|---|
| **Andy** | chuyển giai đoạn ghi "Andy" ở §15.2 · đổi dữ liệu chuẩn · xoá dữ liệu · đưa nhãn vào ground truth / Gold · mở lô "chặn train" cho train · mở PILOT (duyệt README) · RELEASE · commit / push / tiền / gửi ngoài (QĐ 275) |
| **Claude** (QĐ 382 — Technical Lead vận hành) | BUILD → OPERATE · **IMPROVE → OPERATE: chỉnh ngưỡng YAML có phiên bản, áp + báo Andy** · phân tích dữ liệu · sửa code / tối ưu thuật toán · chạy test · chạy + dựng lô vận hành (`scripts/stage1_chon_lo.py` → `stage1_trang.py` → `stage1_xu_ly_lo.py`) · tích luỹ nhãn đã xác nhận (`runs/STAGE1/nhan_tich_luy/`) · ghi hồ sơ · đề xuất commit. Vấn đề phân loại **A** tự sửa · **B** đo trong vận hành · **C** trình Andy ngắn, rõ lựa chọn · **D** dừng đúng phạm vi — không biến vấn đề thành EXP mới |

### 15.8 Chống "thiên về kiểm chứng" (CA-056)
Sau một pilot **mặc định = bước kế của lưu đồ** (BUILD / OPERATE). Muốn đề xuất "thử thêm cho chắc" → hỏi: lô vận hành kế tiếp có đo được điều đó không? Có → đo kèm (§15.4b). Không, và sai thì tốn kém → nói **một câu** đề xuất PILOT, chờ Andy; không dựng README trước khi Andy muốn.

## 16. PHÂN TÍCH YÊU CẦU THEO IPO × 5M (QĐ 388, Andy Tin #2536 / #2537, 2026-11-19)
**Vì sao:** phiên 65 Claude khảo sát xước nhảy thẳng vào tính — dùng ~8 / 200+ nguồn liên quan, đọc tệp không kiểm sha, sót tập vẽ mù GE20, lấy lớp máy gọi làm GT. Có nguyên tắc thì phải rà cho đủ.

### 16.1 Khi nào áp
Mọi yêu cầu **phân tích · khảo sát · đánh giá · chọn chỉ tiêu / ngưỡng · thử nghiệm · so model**. Không áp cho: sửa chữ, trả lời ngắn có sẵn số, cài đặt. Lệnh: `/khao-sat <chủ đề>` (`.claude/commands/khao_sat.md`). Kết quả là notebook theo mẫu `notebooks/_mau_ipo_5m.ipynb` (ô ma trận 15 ô bắt buộc — `tests/test_ipo_5m.py`).

### 16.2 Thứ tự — không nhảy bước
**A Input** (có gì) → **B Process** (chọn cách theo A) → **C Output** (kết quả + cách đo đạt / không đạt, viết TRƯỚC khi tính). Mỗi bước rà đủ 5M. Ô chưa biết → "chưa rõ + vì sao + ảnh hưởng", **không bỏ trống**. Xong A, B mới tính C. Mâu thuẫn giữa nguồn → ghi + áp §2 CLAUDE.md, không tự chọn im lặng.

### 16.3 Ma trận 15 ô — câu hỏi + nơi tra (AutoLine)
| | **Material** (dữ liệu, vật liệu) | **Method** (cách làm, thước đo) | **Machine** (model, công cụ) | **Money** (chi phí) | **Man** (người, năng lực) |
|---|---|---|---|---|---|
| **A Input** | Dữ liệu gì, bao nhiêu, gồm gì · vai trò (train / đánh giá / **Gold**) · đã thử nghiệm chưa, kết quả gì · sha khớp registry? — `configs/data_sources.yaml` · DATASET_TABLE · `gold_registry.yaml` · `runs/STAGE1/nhan_tich_luy/` | Đã có thí nghiệm / báo cáo / QĐ / quy định nào · kết quả · còn hiệu lực? — `scripts/tra_cuu.py` · `experiments/*/README.md` · `docs/records/reports/` · `docs/records/source/` · sổ cái | Số đo / model / checkpoint nào đã có, phiên bản, đo bằng công cụ gì — `models/` · `runs/*/` (sha) · `machine_spec.yaml` | Đã tốn bao nhiêu (USD GPT, giờ GPU) để có đầu vào — README EXP "Chi phí" · RUN_INFO | Ai tạo nhãn / dữ liệu (máy · Andy · chuyên gia · vẽ mù) · mức tin (máy đề xuất ≠ người xác nhận ≠ Gold, QĐ 383) — `nguon` / `nguon_qd` trong kho nhãn |
| **B Process** | Lấy mẫu / lọc trùng / tách theo video thế nào · tập nào KHÔNG được dùng (Gold, v1.5 khoá) — `configs/cam_dung.yaml` · QĐ 227 | Pipeline + stage đang chạy · đặt ở ô nào trên lưu đồ (trước / sau RF) · technical spec có chưa, trạng thái 7 bậc — `pipeline_map.yaml` `dang_lam` · `lifecycle.yaml` · `chuan_v02_khoa.yaml` · lưu đồ v1.6b | Model / thư viện chạy (RF-DETR p23, SAM 3, bộ gọi lớp, GPT bật / tắt) · CPU hay GPU (RTX 2060) · code ở đâu | Chi phí dự kiến (USD, giờ GPU) — **tiền → hỏi Andy** (K4) · QĐ 201 local | Ai chạy (Claude / Andy) · việc nào cần Andy (chấm, duyệt) · Andy mất bao lâu |
| **C Output** | Kết quả lưu ở đâu (`runs/` · `notebooks/` · RPT) · có kèm sha đầu vào | Thước đo + **mức đạt viết trước** · GT độc lập hay tự chứng · accuracy là gì (vd đúng trong vùng máy tự quyết + % đưa người, không dùng "% đúng chung") · mức trạng thái 6 bậc (§7 CLAUDE.md) | Trình bày: bảng điều khiển → phân bố (trung vị, σ) → ma trận nhầm → ▸ chi tiết | Chi phí thực tế đã tiêu | Ai duyệt / dùng kết quả · quyết định nào chờ Andy |

### 16.4 Máy ép (K2 / K3)
**Chuỗi công cụ khảo sát — một thứ tự duy nhất (v2.28, RPT-056 §J dòng 8):** ① `tra_cuu.py` (đã có kết quả chưa — CA-053) → ② `kiem_ke.py --lop … --json` (nguồn theo từ khoá, xếp hạng) → ③ `nhat_ky_doc.py --bat-dau <kiem_ke.json> --bao-cao <tệp>` (bật G2 + cổng Stop) → ④ `quan_he_code.py <lớp> <hàm / khoá>` (mắt xích không mang tên đối tượng) → ⑤ `ho_so_dau_vao.py --tap … --gt …` (sha + phân bố + cờ, **trước** mọi phép tính) → ⑥ tính trong notebook từ `_mau_ipo_5m.ipynb` → ⑦ `kiem_trich_dan.py <tệp>` (G3) → ⑧ `nhat_ky_doc.py --ket-thuc`. Ranh giới kiểm đầu vào: `ho_so_dau_vao.kiem_sha` = danh sách ảnh ↔ registry (mọi khảo sát dùng chung) · `khao_sat_xuoc.kiem_dau_vao` = thêm sha riêng của khảo sát xước (vet_full ↔ nhap, kho nhãn) · `src/autoline/cong_gt.kiem_dau_vao` = cổng GT khi chấm lô (khác việc, giữ riêng).
**Từ khoá (Andy Tin #2538):** chính = mọi tên của đối tượng trong hệ thống (`kiem_ke.tu_khoa_mo_rong`: `source_class_mapping` Hydro · LineVue · GPT + mã lớp + tên Việt `defect_spec`) · phụ = chỉ tiêu đo của lớp (`machine_spec`) + chủ đề request (`--phu`) → nguồn xếp hạng theo số từ khoá phụ khớp, đọc từ hạng đầu. `scripts/kiem_ke.py --lop <LỚP> --phu …` quét tự động phần A (Material · Method · Machine) + B (pipeline, stage, spec, Gold) → bảng trong notebook. `tests/test_ipo_5m.py`: notebook trong `notebooks/` (trừ tệp `_mau…`) thiếu ma trận 15 ô / ô kiểm đầu vào → test đỏ.

### 16.5 Báo cáo phân tích bằng notebook (Andy Tin #2530–#2535, phiên 65 — trước v2.29 chỉ nằm trong memory `phan-tich-bang-notebook`)
| Luật | Nội dung |
|---|---|
| N1 Khi nào | Tự làm khi: Andy hỏi cần **số để quyết** (chỉ tiêu, ngưỡng, so sánh, vì sao, kết quả lô) — trả lời ngắn trong chat + notebook; xong việc có số (chấm lô, train, đổi chuẩn). Không làm cho trả lời ngắn / sửa code / hồ sơ / cài đặt. Lệnh: "báo cáo <chủ đề>" · "chạy lại báo cáo <tên>" · "chi tiết <phần>" · "danh sách báo cáo" |
| N2 Nơi | Code vận hành ở `scripts/` / `src/` (Andy không xem) · báo cáo ở `notebooks/`, **một notebook / chủ đề**, cập nhật + chạy lại, không tạo bản mới |
| N3 Bố cục | Ô 1 tiêu đề · **ô 2 phiếu 6 phần** (Yêu cầu · Đầu vào + sha · Xử lý · Đánh giá · Đầu ra · Giới hạn — = IPO × 5M §16.3) · **bảng điều khiển** đầu tiên (1 hình, mỗi chỉ tiêu 1 dòng, đọc 10 giây là quyết) + 2–3 dòng kết luận · phân bố (histogram + trung vị · σ · n) · chi tiết trong `<details>▸ Chi tiết</details>` · ô Kết luận + Bằng chứng ngược + 6 gate (mẫu `notebooks/_mau_ipo_5m.ipynb`) |
| N3b Hình + thống kê + xác suất (Andy Tin #2612 "kết quả hiển thị phải bằng hình ảnh, biểu đồ, thống kê, phân tích dữ liệu bằng xác suất") | Mọi kết quả chính là **hình** (bảng số chỉ trong `▸ Chi tiết`), không in bảng chữ thay hình · mỗi chỉ số kèm **khoảng tin cậy 95 %** (bootstrap cho AUC / trung vị; Wilson cho tỉ lệ) + **n** · có ô **xác suất**: P(kết quả \| giá trị chỉ tiêu) theo nhóm phân vị kèm KTC — đường dốc = có thông tin, phẳng = không · n < 10 mỗi phía → ghi "ít mẫu", không tô màu đạt · **mọi hình vừa nhúng vừa lưu PNG** đánh số theo ô (`01_…png`, `02_…`) vào `runs/<việc>/hinh/` (Andy Tin #2615); hình dùng trong báo cáo RPT chép vào `figs/` của RPT (vì `runs/` không vào git). Mẫu: `notebooks/chi_tieu_xuoc.ipynb` |
| N4 Ô kiểm đầu vào | Ô `kiem-…` (sha registry, đúng phiên bản số đo) chạy **trước** mọi phép tính; lệch → dừng |
| N5 `id` cố định | Mọi ô có `id` có nghĩa (`tham-so`, `kiem-dau-vao`, …) — mã `cell-N` của Read / NotebookEdit là theo VỊ TRÍ, chèn ô xong trỏ nhầm (đã ghi đè nhầm ô tham số, Tin #2535); Read lại sau mỗi lần chèn |
| N6 Chạy sẵn + tự kiểm | Giao Andy notebook **đã chạy**: `python scripts/chay_notebook.py <nb> --hinh <scratchpad>` (kernel thật, lưu bảng / hình vào tệp, xuất PNG) → Claude xem từng hình kiểm bố cục trước khi báo |
| N7 Mở cho Andy | Hook PostToolUse `scripts/mo_notebook.py`: Claude ghi / sửa `.ipynb` → VS Code tự mở · kernel Python 3.11 (`.vscode/settings.json`) |
| N8 Màu / chữ | Màu theo dataviz (xanh `#2a78d6` / cam `#eb6834`; trạng thái xanh lá / vàng / xám **kèm chữ**); font matplotlib không có emoji → dùng chữ |
| N9 Chuẩn / ngưỡng có giao diện hình (Andy Tin #2611) | Khảo sát **đặt chuẩn / ngưỡng / luật vùng** → notebook phải có, như `scripts/xem_chuan_xuoc.ipynb`: ô **`tieu-chuan` "① TIÊU CHUẨN — SỬA Ở ĐÂY"** (tham số + hàm `vung(r)`; Andy sửa → Run All) · ô **quét ngưỡng** (đánh đổi an toàn ↔ giảm công theo mức đạt chốt trước) · ô **`xem-anh` "④ XEM ẢNH TỪNG VÙNG"** (ảnh cắt theo box, hàng = vùng máy, tiêu đề = số đo, **viền màu = nhãn người**). Mẫu: `notebooks/_mau_ipo_5m.ipynb` · ví dụ `notebooks/chi_tieu_xuoc.ipynb` |

