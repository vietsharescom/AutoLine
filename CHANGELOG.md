# CHANGELOG — AutoLine (ALN)

## 2026-11-21 — phiên 71
- **Vai technical spec (QĐ 406) + gọi tên:** `defect_spec.yaml` v0.18 `vai_spec_qd406` → v0.22 · `hinh_gpt_rf_spec_10_mau.py` · `goi_ten_box_gpt_rf.py` (17 chỉ tiêu trên box GPT + RF 23 / 34) · `goi_ten_them_co.py` · `co_spec_theo_box.py` (không đạt).
- **Lớp / dạng hiếm:** `khao_sat_deposit2.py` (băng keo — Sổ F029–F032 machine_spec / feature_dictionary / decision_spec) · `khao_sat_deposit3.py` (sủi bọt) · `kiem_nham_lop_keo_bot.py` · `khao_sat_welded.py` (QĐ 407 / 408, luat_chat_v2) · `do_bent.py` (QĐ 409) · `deposit_v0.yaml` v0.2 (sửa cú pháp).
- **Chuẩn review (QĐ 410):** `bo_chuan_review.py` · RPT-059 APPROVED · `goi_ten_tang2.py` · `stage1_trang.py` (bộ chuẩn · WELDED · gợi ý tầng 2) · trang Y143 / OP02 / OP03 dựng lại.
- Báo cáo RPT-053 v1.6 · RPT-058 · RPT-059 · TASK v0.2 · TIEN_DO · `quan_he_code.tim` trần nút 60 → 100.

## 2026-11-21 — phiên 70
- **Technical spec chạy thử + ghi chuẩn (QĐ 402–405):** `configs/ref018_v3/defect_spec.yaml` v0.14 → v0.17 (vai xước · tắt box nổi / lõm cáp B / C · `LONG_SCRATCH.vet_sang_manh_lien` (A2) · `DEPOSIT.lam_cham_qd405` · `DEPOSIT.thu_tu_xuoc_qd404`) + Sổ V3 · ALN-RPT-053 v1.4 §5c.
- `scripts/ap_spec_xuoc.py` (vai · z theo video · cáp tắt) · `scripts/cvat_spec_xuoc.py` (`vung` nhận mask, tắt cáp) · mới: `hinh_spec_xuoc_10_mau.py` · `hinh_mai_mon_10_mau.py` · `hinh_xuoc_10_mau_andy.py` · test `test_ap_spec_xuoc` +2 · backlog ALN-390…392.

## 2026-11-20 — phiên 68
- **Ngưỡng theo nhóm lỗi vào technical spec (QĐ 396–400):** `configs/ref018_v3/defect_spec.yaml` v0.12 (muc_anh · ABRASION `nguong_chot_qd399` · LONG_SCRATCH `nguong_chot_qd400` · DEPOSIT · WELDED chảy tràn · co_nguoi_xem) · Sổ V3 · ALN-RPT-053 v1.3 §5b · ALN-RPT-055 v2.15 §11–§12.
- **Luật cấp ảnh:** `scripts/luat_anh.py` + `configs/luat_anh_xuoc_v0.yaml` v0.5 · CVAT `scripts/cvat_luat_anh.py` (tao / cap_nhat / kiem) · `scripts/gom_vung.py` + `configs/gom_vung_v0.yaml` · `cvat_t8._client` slug hoa / thường.
- **Khảo sát mẫu Andy:** `scripts/mau_andy.py` + `configs/mau_andy_v0.yaml` · `khao_sat_mau_andy.py` (dùng chung, + đặc tính deposit, CUNG_MASK, ảnh khác cỡ) · `so_sanh_nhom_mau.py` · `chan_doan_keo.py` · `khao_sat_mau_soi.py` · `khao_sat_cap_lon.py` · `vet_mai_bong.py` · `khao_sat_vung_day_dac.py` · `dinh_vi_vung_day_dac.py` · `khao_sat_suoc_doc*.py` · `khao_sat_abrasion_bien.py` · `do_mai_mon_bien.py` · `do_khe_box_xuoc.py` · `vung_chay.py` · YAML tạm chan_doan_keo / be_mat_cap / vung_day_dac / suoc_noi_gan / deposit.
- `quan_he_code.tim` trần nút 40 → 60 · test mới `test_luat_anh` · `test_chan_doan_keo` · `test_gom_vung` · backlog ALN-374…384.

## 2026-11-20 — phiên 67
- END phiên 67: `scripts/cvat_xuoc_v0.py` (review xước cả ảnh trên CVAT local, chưa chạy) · trang review: mọi box bấm, chuột phải đổi lớp, nút số box, box trùng · ALN-373 · SES-67 · SC-20261120-08.
- **`start` nhanh (Andy Tin #2593):** bước 4 bỏ riêng T4c `test_no_runtime_lvl` (~77 s; bộ đầy đủ vẫn ở git pre-commit + `end` bước 1) · bước 5b không chạy lại `progress.py` (hook SessionStart đã chạy) · AIMS v2.30 §11 + §14.4.
- **Báo cáo xước bằng hình + thống kê + xác suất (Andy Tin #2612 / #2613):** gộp v2 vào `notebooks/chi_tieu_xuoc.ipynb` theo kiểu bản phiên 65 — ① AUC + KTC 95 % · ② phân bố theo kho · ③ P(lỗi | chỉ tiêu) + KTC Wilson · ④ chuẩn sửa được + hình lọt / xem + ma trận nhầm · ⑤ quét ngưỡng · ⑥ ảnh · ⑦ Hydro · AIMS v2.35 §16.5 N3b · `dac_tinh` thêm 4 chỉ tiêu.
- **Notebook chuẩn có giao diện hình (Andy Tin #2611):** `chi_tieu_xuoc_v2` thêm ① TIÊU CHUẨN · ③b quét ngưỡng · ④ xem ảnh từng vùng · AIMS v2.34 §16.5 N9 · mẫu `_mau_ipo_5m` 2 ô khung · RPT-055 v2.1 sửa khuyến nghị.
- **P2–P4 quy trình khảo sát (Andy Tin #2609):** G2b độ phủ kho dữ liệu (`nhat_ky_doc.phu_kho` + cổng Stop) · `kiem_ke` đếm box bỏ + cột `chuan_cham` · registry `chuan_cham` 5 tập · 3 test · AIMS v2.33.
- **ALN-372 khảo sát xước v2 (Andy Tin #2608):** `khao_sat_xuoc.nhan_box_tat_ca` + `kiem_dau_vao_v2` (4 kho, 225 box) · `notebooks/chi_tieu_xuoc_v2.ipynb` · RPT-055 v2 §0b + §10 tuân thủ · sửa `loai_cap` / `ho_so_dau_vao` gọi cáp C sai · `tests/test_khao_sat_xuoc_v2.py` + 2 test hồi quy.
- **`start` test chạy nền (Andy Tin #2605):** bước 4 khởi chạy bộ test nhanh nền ngay đầu, song song bước 1–3 · 5–6 · AIMS v2.32.
- **Cờ duyệt K4 theo phiên (CA-059, Andy Tin #2602):** `chan_hanh_dong.py` `tep_co(session_id)` → `runs/_phien/duyet/<session_id>.json`; `session_digest.py --line` truyền `session_id` · 2 test hồi quy · AIMS v2.31 §8.4.

## 2026-11-20 — phiên 66
- **Quản trị AI (QĐ 393 / 394):** Sổ quy tắc `configs/quy_tac.yaml` + `quy_tac.py` (ngân sách, trùng, xung đột, memory, bias audit) · `nhat_ky_doc.py` · `quan_he_code.py` · `ho_so_dau_vao.py` · `kiem_trich_dan.py` · `cong_ket_thuc.py` (hook Stop) · digest 12.181 → 3.062 ký tự.
- **Hệ thống nhất quán (RPT-056 §J):** AIMS v2.28 (§0 máy chặn · §1 · §6 · §8.3 K1–K5 + tầng · §8.4 · KT1–KT4 · §16.4) · v2.29 §16.5 notebook · LVL chỉ đọc nối hook · check_docs gọi tầng G · `kiem_sha` chung · `start` 5d · `end` 4e.
- **Sửa bộ kiểm soát (CA-058):** hook chặn nhầm `.git/hooks/pre-commit` · thẻ IDE làm mất cờ commit · pre-commit gãy cp1252 · hàng đợi đếm việc XONG là CHỜ · CA 'MỞ' bị bỏ sót.
- **ISO_lean_template v1.1 (QĐ 395):** kiểm soát AI · vòng đời §15 · IPO × 5M §16 · notebook §16.5 · `requirements.txt` + jupyter.

## 2026-11-19 — phiên 65
- **Khảo sát xước (T55):** `khao_sat_xuoc.py` (+ `kiem_dau_vao` sha · `nhan_box`) · `goc_truc_linevue.py` · `trang_de_xuat_xuoc.py` · ALN-RPT-055 · CONS-078 · notebook `notebooks/chi_tieu_xuoc.ipynb` · `xem_chuan_xuoc.py/.ipynb`.
- **Quy trình IPO × 5M (QĐ 388):** AIMS §16 · `/khao-sat` · `kiem_ke.py` (từ khoá từ cây lớp, xếp hạng nguồn) · `notebooks/_mau_ipo_5m.ipynb` · `chay_notebook.py` · `tests/test_ipo_5m.py`.
- **Quản trị AI:** ALN-RPT-056 v0.3 APPROVED kiến trúc (QĐ 390) · ALN-361 (QĐ 389: 5 memory phạm vi PILOT · `check_docs` mức nền `configs/check_docs_nen.json`) · QĐ 391 commit Claude báo / Andy quyết · **QĐ 392 GĐ 1:** hook PreToolUse `chan_hanh_dong.py` + cờ duyệt mỗi tin · `git_pre_commit.py` + `.git/hooks/pre-commit` · `session_digest.queue()` sửa · AIMS v2.27 K3 / K4 · CLAUDE.md §3.
- **Công cụ:** `.vscode/settings.json` (Python 3.11, .ipynb dạng notebook) · hook `mo_notebook.py`.

## 2026-11-18 — phiên 64
- **Stage 1:** lô OP04 chấm → kho nhãn đầu tiên · trang Y143 / OP02 / OP03 dựng lại · trang chấm: nút "Xong" vẽ mù có phản hồi · 🟠 không tự tính lỗi · 🔵 thống nhất màu · tiêu đề / hướng dẫn theo lô (`trang_duyet_b10.py` · `stage1_trang.py`).
- **Good enough:** thước FID-000 chạy lần đầu · lô vẽ mù GE14 / GE20 · **QĐ 384** PASS hiệu chỉnh (R@0,3 0,46).
- **Stage 2:** **QĐ 385 / 386** train thử RF-DETR · `stage2_train.py` (`--thu-luong` · `chon_checkpoint` = last.ckpt · `_video_chan` · tên ô `MÃ__oN` · leak guard đúng thư mục) · registry OP04 / X141 / X113 vai trò train, GE20 / GE14 chặn train.
- **Spec:** `defect_spec.yaml` "là lỗi" theo QĐ 380 · **QĐ 387** đóng T51 · FID-024 / 025 as-built.
- **Báo cáo họp:** `BAO_CAO_HOP_20261118.md` / `_v2.docx` + hình `figs/meeting_20261118*` · `lop_linevue*` · `ket_hop_linevue_hydro*`.

## 2026-11-18 — phiên 63
- **CLAUDE.md tái cấu trúc — có hiệu lực (Andy Tin #2420: D2 · D3 · D5 · D1 · D4):** 10 phần · thứ bậc thẩm quyền (CLAUDE.md dưới QĐ + MASTER / AIMS / SAD / SRS) · bảng nguồn sự thật · khối "5 điều" giữ nguyên văn · 25.381 → 11.682 ký tự · `Andy_Note/CLAUDE.md` (CONS-039 cũ, tự nạp làm chỉ dẫn) → `consultations/ALN-CONS-039_20261102_CLAUDE_TRA_LOI.md` (git mv, NAME_MAP) · Bảng A nguồn duy nhất = `docs/operations/TIEN_DO_V1_V19.md` (GPT.md ghi bản lưu) · AIMS §1 + bản đồ tài liệu đồng bộ.
- **Kiểm toán hành vi Claude (GPT.md, Tin #2399 / #2405 / #2406):** CLAUDE.md khối 🚦 6 quy tắc (chủ động · chỉ chờ đúng quyết định · điều kiện ≠ quyền · bằng chứng trước trạng thái · tối giản test · 6 mức trạng thái) · hook `cho_line` (chỉ đọc) · dòng nhắc AIMS · 'SỬA TRƯỚC' bỏ chặn · backlog Waiting Andy 64 → 16 (`phan_loai`) · Bảng A V1–V19 + A2 + release checklist.
- **Stage 1 / 2 (Tin #2405–#2409):** `stage1_chon_lo.py` (± vẽ mù) · `kiem_trang_cham.py` · `stage2_train.py` (kiem · chuan_bi · train có chốt Andy + leak guard · du_doan · danh_gia) · `nguoi_da_xem` + vùng bỏ qua · R theo nguồn GT · đường cơ sở nháp B · kênh GT vẽ mù `danh_gia_mu` · lô OP03 / OP04 / OP04M · chỉ số theo lớp / cáp.
- **Đề xuất CLAUDE.md 10 phần (Tin #2410):** `docs/operations/` (MASTER_EXECUTION_DIRECTIVE nguyên văn · CLAUDE_DE_XUAT · diff · audit) — chưa áp, chờ Andy (ALN-360).
- **QĐ 382** (Andy Tin #2393 / #2394) reset vận hành: Claude = Technical Lead · PILOT DONE (Stage 0, 917 ảnh) · BUILD song song OPERATE · Claude chỉnh ngưỡng YAML (IMPROVE → OPERATE, áp + báo Andy) · phân loại vấn đề A / B / C / D — AIMS §15.2 / §15.7 · `configs/lifecycle.yaml` v1.1 (`du_an` · chỉ số máy đọc · `chinh_nguong_3_vung`) + test.
- **QĐ 383** (Andy Tin #2398): bỏ chạy lại Stage 0 · nhãn Y143 Andy xác nhận vào kho train có provenance (registry CA-LV-y143) · tách vai trò theo video `danh_gia` / `train_hieu_chinh` · `dieu_kien_train_rf` (chất lượng + phân bố lớp, không chỉ 200 ảnh).
- Code: **`scripts/stage1_xu_ly_lo.py`** (bước ⑤ tự động: nhận tệp chấm · chỉ số §15.4b + cảnh báo · nhãn xác nhận `runs/STAGE1/nhan_tich_luy/` · `coco_train.json` / `coco_danh_gia.json` · `THEO_DOI_LO.md` · `san_sang_train` · `--tong --ap` ngưỡng 3 vùng theo cáp) · `ap_chuan.nguong_ba_vung` / `vung_ba(cap=…)` · `stage1_trang.py` ghi cáp + bản ngưỡng vào `may.json` · **ALN-354** `ref018_tu_dien.py` giữ mục viết tay (`chuan_anh`) · test `test_stage1_xu_ly_lo.py` · `test_ref018_tu_dien_giu.py`.
## 2026-11-18 — phiên 62
- **Quản trị — QĐ 381 vòng đời PILOT → BUILD → OPERATE → IMPROVE → RELEASE** (Andy Tin #2388): AIMS_MANUAL v2.25 **§15** (định nghĩa · cổng chuyển + ai quyết · quy trình lô OPERATE không cần README EXP · đo kèm vận hành · IMPROVE · RELEASE · quyền · chống thiên về kiểm chứng) · SRS v3.12 **SRS-NFR-008** · SAD v1.6b **§4c** thành phần ↔ code · PROJECT_STATUS khối VÒNG ĐỜI · **`configs/lifecycle.yaml`** (trạng thái một nguồn) + **`tests/test_lifecycle.py`** · CLAUDE.md con trỏ. **Stage 1 = OPERATE.** Không đổi thuật toán / dữ liệu / pipeline.
- **EXP-141 DONE (PILOT)** → **ALN-RPT-054** v1.4 + Word: tìm vết 0,96 · tên lớp 75 % · cờ "là lỗi" một ngưỡng cạnh KHÔNG ĐẠT (Ngưỡng 1 ≥ 88 bắt 54 % · Ngưỡng 2 good / anomaly 15 %) · trang B10 `scripts/trang_duyet_b10.py` (gốc + mask + đặc tính · ✓ / ◐ / ✗ / ⧉ · vẽ thêm · sửa box kéo góc · thước 0,5 sợi) · hỏi lại 31 box (CA-055 đóng).
- **QĐ 379** cờ theo ngưỡng good / anomaly (YAML `buoc_2_la_loi_qd368` + công tắc `buoc_2_dang_dung`) · **QĐ 380** luật "là lỗi" 3 vùng (số TẠM độ sáng, YAML `buoc_2_ba_vung_tam`, `ap_chuan.vung_ba`) · cohort 917 ảnh chạy toàn luật (RPT-054 §10) · Stage 1 lô 1 `scripts/stage1_trang.py` (Y143, registry CA-LV-y143) · EXP-142 / 143 HOÃN · CA-056.
- Commit `6d52d38` (Tin #2389) · END (Tin #2390): SES-62 · DAY 18/11 · backlog ALN-356 (Stage 1 lô 1, chờ Andy chấm) · sổ cái SC-20261118-09 · test 1554.
## 2026-11-17 — phiên 61
- **ALN-CONS-077** phiếu tư vấn "đặc tính kỹ thuật có giúp máy + giảm công người không" (v0.3 + bản gửi + sơ đồ) · Grok + GPT trả lời · **báo cáo tổng hợp v0.3 APPROVED — QĐ 377** (thiết kế đơn giản §4b, D1–D6) · GPT cross-check README → **EXP-141 v0.3 APPROVED — QĐ 378**.
- **Bảng tổng đặc tả** Sổ V3 sheet **DT00b_BAN_DO** (`scripts/ban_do_dac_ta.py`: nguồn + code đọc · ngưỡng YAML ↔ số viết cứng · 73 feature_id) · **RPT-053 §0b mọi link máy sinh** · hook **`scripts/so_tu_dong.py`** tự sinh Sổ khi nguồn đổi · `ma_sheet.yaml` thêm `nguon` từng sheet · RPT-053 v1.1 (L1b tham số ẩn · L5 công thức Sổ ≠ chuỗi).
- **EXP-141 B0a:** Sổ thêm `<LOP>.d_canh` (họ `vet_tru_vanh@6780ac4`) · `chuan_v02_khoa.yaml` thêm `tham_so_an` + `bo_goi_lop` + số chặn ABRASION · khôi phục `chuan_anh` (bộ sinh `ref018_tu_dien.py` làm mất). **B0b ĐẠT:** `src/autoline/ap_chuan.py` đọc ngưỡng từ YAML, tái lập lô 2 27 / 5 / 23 / 63 lệch 0 box / lớp / vùng (`tuong_duong.py`, test 5). **B0c:** X141 20 ảnh / 10 video (7 anomaly / 13 good, Andy Tin #2310) · registry CA-LV-c140f + CA-LV-x141.
- RPT-038 §9b T61–T63 · sổ cái SC-20261117-20 / 21 / 22 · test 1542.

## 2026-11-17 — phiên 60 (tiếp)
- **ALN-RPT-053** Technical Specification tổng hợp (Andy Tin #2261 / #2262, không code): 5 việc · 5 phần + nguồn · bản đồ cũ / mới · lệch L1–L4 · 3 lớp LineVue · 16 thử nghiệm · quy tắc cập nhật · CLAUDE.md trỏ cửa vào.

## 2026-11-17 — phiên 60
- **END:** README **EXP-141 v0.1 DRAFT** (T52 Stage 0 lượt 3, chờ Andy duyệt) · RPT-051 (gom cụm, phụ) · RPT-052 (trùng RPT-049) · **RPT-049 §8** báo cáo chi tiết áp thử QĐ 372 · **CA-054** + `check_docs` RPT ≥ 051 phải có "Kết quả cũ đã tra" · backlog ALN-353 · SES-60 · SC-20261117-19.
- **QĐ 374 — THAY ĐỔI KIẾN TRÚC (phạm vi):** chọn **PA 2** — giai đoạn 1 chuẩn + model chỉ LineVue (lớp do khảo sát LineVue quyết — Tin #2208; theo good / anomaly khách); giai đoạn 2 = Hydro · cáp khác · lớp hiếm · > 8 lớp. Ghi SAD v1.6a (Version History + §1 "Phạm vi theo giai đoạn").
- **Đồng bộ QĐ 374 khi đổi SAD (Andy Tin #2214):** SRS v3.11 (BO-02 · ACC-05 · SRS-CS-009: nghiệm thu = Gold v2 video mới, `_14` chỉ thử) · BO_CHOT README v1.5 · CONS-040 v1.7 (banner: A3 / A4 / A7 / A9 / A12 / A13-(1) → giai đoạn 2) · `bo_chot.yaml` · ALN-RPT-008 v1.4 · dòng nhắc + thẻ nhắc (AIMS v2.24) · backlog ALN-350 → Backlog (giai đoạn 2; phần LineVue vào T09) · **AIMS §8.1b danh sách đồng bộ khi đổi SAD** + máy kiểm `check_docs.sad_dong_bo_thieu()` (hook mỗi tin) + `tests/test_sad_dong_bo.py`.
- **DT15 đủ bằng chứng (Andy Tin #2231 / #2232):** `scripts/bang_chung_nguong_lv.py` → `configs/ref018_v3/nguong_la_loi_bang_chung.yaml` (sinh máy, 0 USD) — bước 1 khác nền (4 chỉ tiêu tốt nhất / lớp) · bước 2 bộ gọi lớp (404 đặc trưng) · bước 3 là lỗi: AUC box lô 1 / 2 cho 17 chỉ tiêu + AUC ảnh theo thư mục khách + lý do chưa dùng (tensor · cỡ) · theo cáp A / B / C; Sổ DT15 hiện đủ.
- **Ngưỡng QĐ 372 vào Sổ đặc tính (Andy Tin #2229):** sheet **DT15_NGUONG_LA_LOI_LV** đọc thẳng `configs/chuan_v02_khoa.yaml` (`ref018_v3.py` + `ma_sheet.yaml`) · `annotation_spec.yaml` spec_v0_2_qd369 → "THAY bởi QĐ 372" · máy kiểm Sổ cũ tính cả `chuan_v02_khoa.yaml` · T52 thêm bước code `ap_chuan` đọc ngưỡng từ Sổ (chưa có code pipeline so ngưỡng).
- **QĐ 375** §8 APPROVED · **QĐ 376** lớp LineVue v1 = LONG_SCRATCH · ABRASION · DEPOSIT + OTHER (T50 ✅; ALN-RPT-051 gom cụm phụ, không đo lại) · **T51**: `defect_spec.yaml` v0.5 (`pham_vi_gd1` · `dinh_nghia_linevue`; "theo Hydro" → tham chiếu GĐ 2) + Sổ V3 sheet A thêm 2 cột (`ref018_v3.py`) · `stage1_nhap.yaml` ghi chú p23 khởi tạo Hydro.
- **Lưu đồ tự vẽ (Andy Tin #2219):** `scripts/ve_luu_do_tu_dong.py` + hook — `KIEN_TRUC_DICH_QD319.mmd` đổi → tự vẽ `KIEN_TRUC_DICH_QD319.png` + `_final.png` (thử: ảnh trùng byte với bản hiện có, 7 giây). Lưu đồ **v1.6b** (QĐ 373 / 374): ô ★ PHẠM VI GIAI ĐOẠN 1 = CHỈ LINEVUE · K0 "Hydro chỉ tham chiếu, giai đoạn 2" · cạnh gộp Hydro → giai đoạn 2 — `_final.png` vẽ lại 17/11.
- **Word tự động (Andy Tin #2217):** `scripts/word_tu_dong.py` + hook `.claude/settings.json` (PostToolUse Edit / Write · UserPromptSubmit) — KE_HOACH_CHUAN v1.6 / TASK v0.2 .md đổi → tự sinh lại .docx (+ Gantt).
- **QĐ 373:** một hệ mã việc = T (TASK v0.2 §6b0 viết bằng T, G1–G9 / V1–V19 chỉ tham chiếu) · Gantt máy sinh (`scripts/gantt_task.py` · `configs/gantt_task.yaml`).
- Mới: **FID-022 v0.1 DRAFT** (trang verify — ghi lại phần đã code) · nguồn QĐ 373 / 374 · bộ nhớ "hoãn ≠ chờ duyệt".
- Sửa: TASK v0.2 (§4 FID-000 / 002 APPROVED · T01 / T02 / T35 / T36 · `_14` 130 ảnh · T35 hoãn) · KE_HOACH_CHUAN v1.6 §4 (bảng V → T) · backlog ALN-351 → Backlog · pipeline_map (FID-022 bước 5 · se_lam) · CLAUDE.md (mã T) · RPT-038 T56–T58 · Word TASK v0.2.

## 2026-11-17 — phiên 58
- **QĐ 367–372**: EXP-140 v0.5 (ngưỡng theo lớp, đo từng vết 917 ảnh) · ngưỡng = đại đa số good · spec v0.2 tạm → **chuẩn LineVue v0.2 khoá tạm** (`configs/chuan_v02_khoa.yaml`) · G7 suy luận nháp B `_14` (chưa dùng) · mã tập vào code / bảng / lưu đồ.
- Mới: EXP-140 `goi_lop_full.py` · `ap_chuan_v02.py` · `ve_ap_chuan.py` · `vung_abrasion.py` · `hydro_kien_truc_moi.py` · `pipeline_2_nguon.py` · `chon_ranh_gioi.py` · EXP-113 `bat_dong_c.py` · `dung_goi_gold14.py` · `scripts/xuat_bo_nhan_stage0.py` · `scripts/trang_duyet_spec.py` · **ALN-RPT-049** · nguồn QĐ 367–372.
- Sửa: `do_vet_v4.py` (v0.5) · `annotation_spec.yaml` v0.8 · `data_sources.yaml` (CA-LV-x113 / m140, E3 validation) · `gold_registry.yaml` · `data_table.py` · `dataset_xlsx.py` · `v31_kiem_may.py` · `e1.py` + `stage1_lo.py` (ngoại lệ GOLD_TG) · `trang_duyet_nhanh.py` · `gan_ma_sheet_luu_do.py` · lưu đồ KIEN_TRUC_DICH_QD319 (v1.6 + mã tập) · TASK v0.2 G5 / G7 / T09 · RPT-038 T53–T55 · backlog ALN-346 / 349 Done, ALN-350 / 351 / 352.

## 2026-11-17 — phiên 57
- Mới: EXP-113 `phan_tich_v2.py` (Stage 0 lô 2: Đúng 27 %, 34,9 s / ảnh) · backlog ALN-349.

## 2026-11-16 — phiên 56
- **QĐ 360–366**: EXP-113 bỏ vẽ mù → bẫy → thu gọn → bỏ bẫy · EXP-140 duyệt v0.3 / v0.4 · Stage 0 lô 2 xếp hạng NGHI NẶNG.
- Mới: `scripts/trang_verify_de_xuat.py` · `scripts/trang_duyet_nhanh.py` · `scripts/nhan_verify_de_xuat.py` · `tests/test_trang_verify_de_xuat.py` · `tests/test_verify_1h.py` · `tests/test_cham_4h.py` · EXP-139 `trang_verify_1h.py` · `nhan_verify_1h.py` · `cham_4h.py` · `so_box_gt_mask.py` · `so_box_a_b.py` · EXP-113 `dung_goi_v1/v2.py` · `danh_co_v1.py` · `phan_tich_v1.py` · `so_good_anomaly.py` · **EXP-140** (README · `trang_chon_muc.py` · `do_vet.py` · `do_vet_v4.py`) · nguồn QĐ 360–366.
- Sửa: `src/autoline/bam_pixel.py` (`iou_dung_sai` · `box_3_cau`) · `tests/test_bam_pixel.py` · EXP-113 / EXP-139 README · TASK v0.2 §6b0 (+ Word) · RPT-046 §0 · RPT-038 T50–T53 · AIMS §6 · backlog ALN-342…348 · pipeline_map (EXP-140).

## 2026-11-16 — phiên 55
- **QĐ 353–359**: cross-check AI từng tài liệu gói GT → sửa → **QĐ 359 duyệt gói GT** (FID-002 v0.7 · FID-000 v1.0 · EXP-113 v1.1 · EXP-139 v0.3 · lưu đồ v1.7).
- Mới: `src/autoline/ma_tap.py` · `bam_pixel.py` · `huong_cap.py` · `cong_gt.py` + `tests/test_ma_tap.py` · `test_bam_pixel.py` · `test_huong_cap.py` · `test_cong_gt.py` · EXP-139 `chon_mau.py` · `chay_may.py` · CONS-076 REQUEST + REPORT + nguyên văn · nguồn QĐ 353–359 · SES-55.
- Sửa: `leak_guard.py` (luật mã tập) · `gold_registry.yaml` (`video_ma_tap` · `_09` ra khỏi gold_videos) · `data_sources.yaml` (TR-HY) · `dataset_xlsx.py` (mã từ registry) · `stage1_lo.py` · `ref018_v3.py` + `defect_spec.yaml` v0.4 · SAD · RPT-046 v1.6 + TASK v0.2 (+ Word) · RPT-038 §9b T48 / T49 · lưu đồ v1.7 `.mmd` · backlog (ALN-339 Done · ALN-340 · 341 · 342 · 343).

## 2026-11-16 — phiên 54
- QĐ 350 (bộ exp118 vào kho, ALN-DS-010) · **QĐ 351** (CONS-075 xây GT kiến trúc mới, duyệt hai mức) · **QĐ 352** (bộ mã tập TR / VA / CA / EF / TG / RP / LG) · gói GT DRAFT chờ duyệt.
- Sửa: FID-002 v0.7 DRAFT · FID-000 §3.16 v1.0 DRAFT · EXP-113 v1.1 DRAFT · EXP-135 / EXP-136 / EXP-137 Status · RPT-046 KE_HOACH_CHUAN v1.6 (md + docx) · TASK v0.2 · RPT-038 §9b T42–T47 · data_sources.yaml (ALN-DS-010, `ma_tap`) · gold_registry.yaml (`ma_tap`) · data_table.py (kiểm tệp + sha ảnh bộ nhãn, `ma_tap`) · dataset_xlsx.py (DS-010, chữ vai trò V3.1, mã tập) · pipeline_map · backlog.
- Mới: ALN-DS-010 `data/raw/linevue_anh_cat` (120 tệp) · CONS-075 REQUEST + REPORT + 5 tệp nguyên văn · EXP-139 README · lưu đồ `KIEN_TRUC_DICH_QD319_v17_DRAFT.mmd` · nguồn QĐ 350–352 · SES-54 · DAY-20261116.

## 2026-11-15 — phiên 51
- QĐ 327–337 · CA-052 · rà chéo V3 → V3.1 · FID-026 APPROVED (cổng VLM lõi + adapter OpenAI) · EXP-134 APPROVED (Bước 0 + lượt thử) · EXP-135 dừng · kiến trúc vận hành pilot (QĐ 334) · hai bảng bắt buộc DATASET_TABLE + Sổ đặc tính (QĐ 336 / 337).
- Sửa: CLAUDE.md (🎯 + 📊) · AIMS (§13.2 D6 / D7 · REMIND-LINE · §6) · SRS · SAD · RPT-046 v1.6 (md + docx) · TASK v0.2 (md + docx) · FID-026 · V3 README v1.2 · data_sources.yaml (bộ nhãn exp118_cong_lop) · machine_spec.yaml (ket_qua_exp) · dataset_xlsx.py / data_table.py / ref018_v3.py (--check) / check_docs.py (hai_bang_thieu) / session_digest.py · md_to_docx.py · start / end.
- Mới: CONS-074 REPORT · FID-023 · EXP-134 · EXP-135 · src/autoline/vlm_gateway.py · configs/vlm_gateway.yaml · configs/cong_lop.yaml · scripts/v31_kiem_may.py · scripts/xuat_bo_nhan_exp118.py · tests/test_vlm_gateway.py · tests/test_hai_bang.py · nguồn QĐ 327–337 · SES-51.

## 2026-11-15 — phiên 50
- QĐ 321–326 · rà chéo kiến trúc ↔ ISO (ALN-RPT-047) · lưu đồ kiến trúc v1.5 · chuẩn = cây lớp + đặc tả (QĐ 324) · TASK v0.2 = kế hoạch duy nhất (QĐ 326)
- Sửa: SRS v3.10 · SOFTWARE_ARCHITECTURE v1.6 · AIMS v2.23 · BO_CHOT README v1.4 · CONS-040 v1.6 · bo_chot.yaml · CLAUDE.md · REF-013 v2.5 · RPT-008 v1.3 · canonical_classes · FID-026 v0.3 · V1 README · EXP-121 README (dòng 2–3) · pipeline_map · backlog
- Mới: ALN-RPT-047 · RPT-046 KE_HOACH_CHUAN v1.6 + TASK v0.2 (+ docx) · EXP-123 README · CONS-073 / 074 (+ ALN-CONS-074/gpt_20261115.md) · scripts/ban_do_tai_lieu.py + tests/test_ban_do_tai_lieu.py · Andy_Note/BAN_DO_TAI_LIEU_HE_THONG.md · source QĐ 321–326 · SES-50

## 2026-11-15 — phiên 49
- QĐ 318–320 · kiến trúc đích AutoLine (lưu đồ v1.1 APPROVED) · RPT-046 §4a / §4a.1 · SOFTWARE_ARCHITECTURE §1 · T35–T37
- Mới: docs/features/ALN-FID-026 (cổng VLM, DRAFT) · docs/records/Andy_Note/KIEN_TRUC_DICH_QD319.{mmd,png} · KIEN_TRUC_MOI_20261114.html · source QĐ 318–320 · SES-49 · DAY-20261115

## 2026-11-14 — phiên 48
- QĐ 306–317 · CA-051 (đóng) · T33 / T34 · EXP-119 DONE (bỏ luật xoá) · EXP-120 DONE KHÔNG ĐẠT · `configs/stage1_nhap.yaml` = B (QĐ 311) · `scripts/stage1_lo.py` ngoai_top_k_iou + box_diem_thap · CONS-069 / 070 / 071 · ALN-RPT-046 §3.0 + §4b + KE_HOACH_CHI_TIET_TASK v0.1 · annotation_spec v0.5–v0.7
- Mới: experiments/ALN-EXP-119…122 · EXP-118 bang_nham_vong3.py · tests/test_exp120.py · docs/records/consultations/ALN-CONS-069…071

## 2026-11-14 — phiên 47
- QĐ 297–305 · CA-050 (đóng) · T30–T32 · V2 REF-018 V3 v1.2 (Phần D decision_spec · từ điển feature_dictionary 28 F · annotation_spec v0.4 · defect_spec bỏ luật khe 0,5 sợi) · EXP-072 v0.2 · EXP-114 / 115 / 116 / 117 / 118 DONE · cây gom 4 bước · cổng 2 bước · cổng lớp 0,68.
- Mới: scripts/ref018_tu_dien.py · configs/ref018_v3/{decision_spec,feature_dictionary}.yaml · experiments/ALN-EXP-114…118 · EXP-072 bang_40_o / nguong_gom / tam_cham_mo_rong / so_tam_mo_rong / phan_tich_andy / ve_phieu_cham · SES-47 · DAY-20261114.

## 2026-11-13 — phiên 46
- QĐ 278–296 · V1 cây lớp v1.1 (canonical_classes / source_class_mapping 1.1.0, canonical_taxonomy.py) · V2 REF-018 V3 chính thức (configs/ref018_v3, ref018_v3.py) · V3 kiểm kê + chia tập (kiem_ke_v3.py, V3_KIEM_KE) · kế hoạch chuẩn v1.5 · EXP-113 README v1.0 APPROVED · CONS-068 · CA-049.
- Mới: tests/test_canonical_taxonomy.py · tests/test_ref018_v3.py · scripts/cay_lop_sheet.py · scripts/ref018_v3.py · scripts/kiem_ke_v3.py · experiments/ALN-EXP-113.

## 2026-11-13 — phiên 45
- QĐ 275 (không chặn: AIMS v2.21 §0 · SRS §4 · ARCH §3 · CLAUDE.md · leak_guard.preflight WARN · test hồ sơ cảnh báo) · QĐ 276 · QĐ 277 (duyệt kế hoạch chuẩn ALN-RPT-046 v1.4) · T29
- Mới: ALN-RPT-046 (README v1.3 + KE_HOACH_CHUAN_v1.4 + Word + nguyên văn Grok / GPT) · ALN-CONS-067 (phiếu + REPORT v0.3 + 3 nguyên văn) · CONS-066 REPORT v0.9 · phiếu v0.6 · source QĐ 275–277 · sổ cái SC-20261113-24…26 · backlog ALN-299…303 · SES-45

## 2026-11-13 — phiên 44
- QĐ 268–274 · nháp Stage 1 = Hạng 1 (stage1_nhap.yaml hang1_b3_qd268, stage1_lo IoU) · EXP-102 DONE · EXP-104 / 108 / 106 / 109 DONE KHÔNG ĐẠT · CA-048 · ALN-CONS-066 phiếu v0.5 + báo cáo v0.6 · bộ FINAL RPT-012 v1.3 / CONS-040 v1.5 · lưu đồ EN · Word EXP-108
- Mới: experiments/ALN-EXP-102 · 104 · 106 · 108 · 109 · tests/test_stage1_hang1 · test_exp102_truy_vet · test_exp104 · test_exp106 · test_exp108 · test_exp109 · docs/records/consultations/ALN-CONS-066* · source QĐ 268–274 + gt_andy_ve_chua_chuan

## 2026-11-13 — phiên 43
- QĐ 265 (tiêu chí L1 EXP-097) · QĐ 266 (tiêu chí L1 EXP-099) · QĐ 267 (duyệt EXP-100) · EXP-100 DONE KHÔNG ĐẠT · EXP-101 v0.2 DRAFT · ALN-CONS-065 phiếu v0.8 + báo cáo tổng hợp v0.8 (GPT · Grok · Copilot) · ALN-RPT-044 v0.2 · ALN-RPT-045 v0.1 · REF-013 v2.3 · khôi phục Andy_Note/gpt_audit.md.
- Mới: experiments/ALN-EXP-100_20261113_MASK2FORMER_THU_MASK_30/ · experiments/ALN-EXP-101_20261113_GABOR_LOC_XUOC_THEO_HUONG/ · docs/records/consultations/ALN-CONS-065_* + ALN-CONS-065/ (nguyên văn copilot · grok · grok_gabor · gpt · gpt_gabor · 2 ảnh RAG nhóm Hydro · GUI_AI_MOI / GUI_AI_DA_TU_VAN) · reports ALN-RPT-044 / 045 · scripts/goi_tu_van.py · nguồn QĐ 265–267 · figs SC-20261113-06…09 · backlog ALN-286…291 · SES-43. Sửa: AIMS_MANUAL §6 (goi_tu_van) · COPY_MANIFEST · pipeline_map (EXP-100 / 101) · README EXP-097 / 099 v1.1 · RPT-038 T22 / T23. Commit `0def9b3` (đã push).

## 2026-11-13 — phiên 42
- QĐ 263 (duyệt EXP-097) · QĐ 264 (duyệt EXP-098 + EXP-099) · EXP-097 DONE KHÔNG ĐẠT · EXP-098 DONE KHÔNG ĐẠT · EXP-099 DONE MỘT PHẦN · ALN-282 RF nháp + trang review LineVue · sheet BANG_CHINH_EN.
- Mới: experiments/ALN-EXP-097…/hinh_mask.py · chu_ky.py · figs · ket_qua.json · RUN_INFO · experiments/ALN-EXP-098_20261112_LUAT_SCRATCH_THUOC_BOX/ · experiments/ALN-EXP-099_20261112_SAM3_MASK_TU_BOX/ · scripts/ rf_nhap_lv_khao_sat · luat_scratch_rf_lv · trang_review_lv · bang_chinh_en · nguồn QĐ 263 / 264 · figs SC-20261112-29 / 30, SC-20261113-01…05 · backlog ALN-283…285. Sửa: AIMS_MANUAL §6 (đăng ký 20 script phiên 41–42) · COPY_MANIFEST · pipeline_map (EXP-098 / 099) · REF-018 V2 xlsx (+ BANG_CHINH_EN). Andy1011/…/00_LINEVUE_CHUA_PHAN_NHOM (rf_nhap / rf_tho / rf_nhap_luat / review_rf.html, ngoài git).

## 2026-11-12 — phiên 41
- QĐ 261 (khảo sát deposit LineVue cũ không dùng, xoá Andy1011/Deposit) · QĐ 262 (file chính REF-018 V2 xlsx sheet BANG_CHINH, code đọc) · CA-046 · CA-047 · EXP-096 DONE KHÔNG ĐẠT (luật scratch 7 lớp Hydro; nhận dạng cáp 9 / 9) · EXP-097 DRAFT.
- Mới: scripts/ gom_lop_hydro · gom_khao_sat_8_lop · do_anh_dan · do_lop_day_du · goc_truc_vet · bang_khao_sat_lop · bao_cao_lop_hydro · thong_ke_chi_tieu · xac_suat_scratch · mask_scratch_lv · loc_anh_lv_khong_trung · cat_anh_lv_track · do_cung_thuoc_scratch · so_cung_thuoc_box · bang_chinh · src/autoline/tieu_chuan.py · tests/test_bang_chinh.py · docs/records/Andy_Note/KHAO_SAT_SCRATCH_HYDRO/ · SO_DO_ANH_ANDY_DAN.md · experiments/ALN-EXP-096…, ALN-EXP-097… · nguồn QĐ 261 / 262 + nhận xét scratch Hydro. Sửa: scripts/tieu_chuan_v2.py (giữ BANG_CHINH) · configs/tieu_chuan_ky_thuat.yaml (T2-K1, scratch tầng 1 / 2, deposit EXP-094 KHÔNG DÙNG). Andy1011/KHAO_SAT_DAC_TINH (ngoài git).

## 2026-11-12 — phiên 40
- QĐ 258 (6 dạng deposit LineVue) · QĐ 259 (đặc trưng tổng quát mọi lớp, khách mới ít ảnh) · QĐ 260 → EXP-095 DONE: 8 lớp Hydro + LineVue, 8 / 8 RIÊNG NGUỒN, 0 TỔNG QUÁT · bảng tiêu chuẩn v2 nhóm "6 Tổng quát (z)" + T2-Z1 (chờ Andy review) · deposit Hydro gom theo vết (Andy1011, ngoài git).
- Mới: experiments/ALN-EXP-095_20261112_BAN_DO_DAC_TRUNG_DEPOSIT_HYDRO/ · nguồn QĐ 258–260 · figs SC-20261111-11 / SC-20261112-19 / 20 / 21 · sổ cái SC-20261111-11, SC-20261112-19…21 · backlog ALN-274…277. Sửa: scripts/tieu_chuan_v2.py (nhóm 6, vai trò tổng quát, trạng thái REVIEW).

## 2026-11-12 — phiên 39
- QĐ 252–257 · CA-045 · EXP-094 bản đồ đặc trưng deposit LineVue (CVAT task 61, 431 điểm Andy; v0.2 KHÔNG ĐẠT · v0.4 MỘT PHẦN) · QĐ 256 deposit theo giai đoạn + 20 minh chứng · T2-G14 crushed mép · bảng tiêu chuẩn v2 theo lớp (11 sheet) · ALN-RPT-043 kế hoạch KH-1…6 · RPT-038 v1.5 §9b–9d · số tin Andy máy cấp (#1001…).
- Mới: experiments/ALN-EXP-094_20261112_BAN_DO_DAC_TRUNG_DEPOSIT_LV/ · docs/records/reports/ALN-RPT-043_20261112_KE_HOACH_TONG_THE_PHIEN39/ · scripts/tieu_chuan_v2.py · tests/test_tieu_chuan_v2.py · tests/test_dem_tin.py · nguồn QĐ 252–257 · figs SC-20261112-15_Q23 / 16 / 17 · sổ cái SC-20261112-15…18 · backlog ALN-268…273.

## 2026-11-12 — phiên 38
- ALN-RPT-042 v0.3 — ý chính meeting (EN): key points 1–3 · 4/11 ↔ hôm nay 2 biểu đồ · định nghĩa vẽ tay 1,83 · kết luận · đề xuất + Word.
- Mới: docs/records/reports/ALN-RPT-042_20261112_MEETING_Y_CHINH/ (README · make_figs.py · make_fig_dense.py · figs/ · Word) · sổ cái SC-20261112-14.

## 2026-11-12 — phiên 37
- QĐ 240–251 · EXP-082…093 (luật gộp · gỡ chặn hậu xử lý B3 · Claude nhìn / duyệt box LineVue + Hydro) · Hạng 1 = B3 chỉ RF tốt nhất · RPT-038 v1.2 §9 · RPT-039 v1.2 · RPT-040 v1.0 (EN) · RPT-041 v1.1 (EN) + Word.
- Mới: experiments/ALN-EXP-082…093 · docs/records/reports/ALN-RPT-039…041 · nguồn QĐ 240–251 · sổ cái SC-20261112-01…13.

## 2026-11-11 — phiên 36
- QĐ 238 (dừng luật pixel lọc box → README nghiệm thu B0) · QĐ 239 (áp bảng đặc tính vào B0) · CA-044 · EXP-079 v0.3 (T2-L1 trên L01 / E2) · EXP-080 v0.1 DRAFT nghiệm thu E3 · EXP-081 áp bảng đặc tính (gợi ý lớp · cờ · gom vùng) · ALN-RPT-038 tổng kết Việt + Anh · backlog ALN-252…256.
- Mới: `experiments/ALN-EXP-079…/kiem_box_v3.py` · `experiments/ALN-EXP-081…/ap_tieu_chuan.py` · nguồn QĐ 238 / 239 · sổ cái SC-20261111-06…10.

## 2026-11-11 — phiên 35
- QĐ 232–237 · CA-043 · EXP-070 v0.2 (bent v4) · EXP-073 v0.4 · EXP-075 v0.3 · EXP-077 bề mặt chuẩn Hydro · EXP-078 bảng lỗi B0 + báo cáo Word · EXP-079 v1 / v2 (T2-L1) · RPT-037 v0.8 + Word · bảng tiêu chuẩn 3 cột + T2-L1 (84 dòng) · backlog ALN-247…251

## 2026-11-10 — phiên 34
- QĐ 222–231: chuẩn = đo pixel vết; chương trình chuẩn hoá tiêu chuẩn EXP-067…076 (thẻ lớp the_lop/, bảng tiêu chuẩn); scratch có đặc tính chung Hydro + LineVue; spaced ↔ bent và bent ↔ broken tách bằng hình học; sửa gom khối (v2 → v3 lan viền); 4 box LineVue deposit → mốc; định nghĩa gốc Hydro Bảng S1. Không commit.

## 2026-11-10 — phiên 33
- QĐ 216–221: EXP-066 APPROVED (DONE CHƯA RÕ) · ngưỡng thấy rõ tỉ lệ tương phản 0,30 · crush LineVue giữ · deposit ↔ mốc / bụi vào tiêu chuẩn (T2-S16) · welded = kim loại chảy, overheat chưa chảy = deposit (nhóm Andy v2 / v3) · bước phát hiện + chuẩn hoá bóng (T1-15). CA-042.
- Mới: EXP-066 (ep.py, ve.py, RUN_INFO) · EXP-065 §8.12b–g + báo cáo v0.3 + Word v0.2 / v0.3 · ~20 script đo (pixel v3, tấm kiểm 223, mép cáp C2, kho_ve, deposit ↔ mốc / màu, welded ↔ deposit, nhóm khác, quét nâu đỏ, Andy1011, bóng) · nhom_andy_v2 / v3 · tiêu chuẩn 83 dòng · backlog ALN-234 / 235 · nguồn QĐ 216–221.

## 2026-11-09 — phiên 32
- QĐ 212–215: EXP-065 APPROVED + định nghĩa abrasion · gộp gouge vào scratch (số đo không chênh) · tên xuất `scratch` · abrasion định nghĩa bằng số đo, sáng loá = không lỗi, không lớp crush LineVue. CA-040 / CA-041.
- Mới: EXP-065 v0.4 (§8.0–8.13) + `BAO_CAO_THU_NGHIEM.md` + 17 script đo (pixel v0 / v1 / v2 trừ nền theo sợi, nhóm Andy, gouge ↔ scratch, scratch ↔ Hydro, thước riêng từng lớp, tấm kiểm, deposit S1 vs H-05, z crush ↔ abrasion, vị trí biên, Qwen + SAM 3 dải cáp) · `nhom_andy_v1_20261109.csv` · REF-018 v0.7 (§7 đo lường · §8 tổng hợp + kế hoạch) · YAML / Excel 79 dòng · backlog ALN-223…233 · nguồn QĐ 212–215.

## 2026-11-08 — phiên 29
- QĐ 175–193: REF-017 v0.2 · REF-016 v1.4 · EXP-046 v0.7 · EXP-047 v0.7 (v0.8 §2c DRAFT) · EXP-048 · máy hỗ trợ / người xác minh / không giao CVAT (QĐ 188 / 191 / 192) · CA-037 / 038 / 039.
- Mới: `experiments/ALN-EXP-046_…/g.py` (046A truy vết · 046B NMS × U2) · `experiments/ALN-EXP-047_…/ng.py` (đo v0.6 / v0.7, kiểm kê, trang, ổn định) · `experiments/ALN-EXP-048_…/` (lọc rác) · `scripts/cvat_197.py` · test `test_truy_vet` · `test_nms_u2` · `test_nguong_nhin` · `test_cvat_197` · `test_loc_rac` (1098 → 1198) · CONS-060…062. CVAT task 59 (máy điền sẵn, không bắt buộc). 0 USD.

## 2026-11-08 — phiên 28
- QĐ 166–174: REF-016 v1.0 → v1.1 APPROVED (v1.2 DRAFT) · EXP-045 v1.0 DONE (GT AUDIT REQUIRED) · phương án B′ luật gộp · ngưỡng theo mắt người + đo mức máy · Class Card v0 = cổng vẽ lại pilot · D13 = A vùng dày đặc nhiều loại.
- Mới: `experiments/ALN-EXP-045_…/f1.py` (cập nhật) + `make_bao_cao.py` + `BAO_CAO_THU_NGHIEM.md` + Word v1.0 · `tests/test_f1_audit.py` (17) · ALN-EXP-046 / 047 README v0.5 DRAFT · ALN-REF-017 Class Card v0 DRAFT · ALN-CONS-055…059 · CA-036.

## 2026-11-07 — phiên 27
- QĐ 161–165: LineVue IoU 0,3 · EXP-044 DONE (bề rộng sợi theo video, gộp vết dài 0,5 sợi) · kế hoạch tăng P / R 8 giai đoạn (ALN-RPT-032 v1.0).
- Mới: `src/autoline/be_rong_soi.py` + `tests/test_be_rong_soi.py` (23) · `scripts/stage1_lo.py` bước gộp · `configs/stage1_nhap.yaml` `gop_vet_dai` · ALN-CONS-050…054 · ALN-REF-013 v2.0 · ALN-REF-016 / ALN-EXP-043 / ALN-EXP-045 DRAFT · backlog ALN-201…208. 0 USD.

## 2026-11-07 — phiên 26
- ALN-200: trang đánh dấu nhanh `docs/records/reports/ALN-RPT-030_20261106_BANG_QUAN_SAT_TEN_GPT/danh_dau.py` → `danh_dau.html`; nhãn Andy 702 / 702 (`danh_dau_andy_v3_20261107.csv`), thêm lớp abrasion (mòn bề mặt) + khác (corrosion). 0 QĐ, 0 USD.

## 2026-11-06 — phiên 25
- QĐ 156 (nghiệm thu chỉ `_09`: trúng 17 / 23) · QĐ 157–160 (duyệt EXP-039 / 040 / 042 / 041 + **ALN-RPT-029 kế hoạch bộ train chuẩn v1**) · CA-035.
- Mới: `scripts/nghiem_thu_09.py` · báo cáo ALN-RPT-025 … 031 (script trong thư mục báo cáo) · ALN-EXP-039 … 042 DONE (`ten_hy.py` · `hinh_ten.py` · `bd.py` · `rf.py` · `loc.py`).
- Chi GPT ~1,79 USD (`_09` 0,084 + EXP-039 1,70). Backlog ALN-190 … 200.

## 2026-11-06 — phiên 24
- QĐ 154 (nghiệm thu E3 + Q4 + chấm điểm `_09`, không vẽ gold; QĐ 153 mục 3 gạch — CA-034) · QĐ 155 ALN-FID-002 v0.6 APPROVED.
- Mới: `src/autoline/split/linevue.py` · `scripts/cvat_09.py` · `tests/test_split_linevue.py` (14). Sửa: `src/autoline/leak_guard.py` (chặn train theo vai trò bộ nhãn) · `configs/gold_registry.yaml` (`chan_train_vai_tro`, nhãn E3 bản QĐ 138).
- Khoá (ngoài git): `projects/autoline/split/linevue/` chia theo video · 10 khung `_09` · điểm Andy (CVAT task 57).

## 2026-11-05 → 06 — phiên 23
- QĐ 141–153 · ALN-EXP-030 v1.0 DONE · ALN-EXP-036 DONE · ALN-FID-008 v1.0 DONE (`src/autoline/mask_obb.py`, 55 test, ALN-RPT-023) · ALN-EXP-038 v0.1 DRAFT · ALN-RPT-024 v0.1 DRAFT.
- QĐ 152: `configs/gold_registry.yaml` releases (old_old_defect_folder → train) · `scripts/xem_anh_cach_ly.py` · `scripts/cvat_e3.py` tập c39.
- QĐ 153 + CA-033: ALN-FID-002 v0.5 DRAFT (LineVue chia theo video) · `scripts/dataset_xlsx.py` (sheet 10_Bien_dong, fold khoá, bỏ cột cụm LineVue, sửa đếm bộ nhãn theo video).
- Lưu đồ FINAL EN + PNG: bước 7 / 8, Stage 1, mục "New data", tên + mã từng bộ dữ liệu; lưu đồ VI: ô kho chưa xem.

## 2026-11-04 → 05 — phiên 22
- ALN-EXP-029 v1.0 DONE (INCONCLUSIVE) + BAO_CAO_THU_NGHIEM + Word · mới `experiments/ALN-EXP-029_*/ta.py`, `tb.py`, `make_bao_cao.py`, `tests/test_exp029.py` · `gt.py` bước b–e · QĐ 140 · ALN-RPT-022 (+ `make_fig.py`) · ALN-CONS-048 / 049 · FID-008 v0.2 (mới) · backlog ALN-178–183.

## 2026-11-04 — phiên 19
- EXP-027 DONE v1.2 (CA-029) · QĐ 119 · CONS-043 / CONS-044 v1.1 APPROVED · bộ FINAL CONS-040 v1.3 / RPT-012 v1.1 / lưu đồ ô 5 · FID-009 v0.1 (mới) · FID-000 §3.15 · FID-014 §3.13 · EXP-029 v0.3 · EXP-030 v0.2 · EXP-032 v0.1 · EXP-028 v0.1 (hoãn) · nháp lưu đồ dữ liệu cho khách (ALN-165) · bảng Word luồng × code × dataset.

## 2026-11-03 phiên 17
- QĐ 98–104 · ALN-EXP-019 / 020 / 021 DONE · ALN-RPT-013 v1.4 · RPT-014 v1.1 · RPT-015 v1.2 · kế hoạch thử nghiệm sau LVL v0.2
- Mới: `scripts/chon_e2_e3.py`, `scripts/bam_gio.py`, `scripts/md2docx.py` (+ test) · AIMS §14.0 L9 (khép bước) · backlog ALN-144–152 · lưu đồ FINAL EN + bảng Sources & links
- Biên bản: docs/records/sessions/2026-11/ALN-SES-20261103-17.md

## 2026-11-03 phiên 16
- E1 = **ALN-EXP-019** v1.1 (README → CONS-041 / 042 → **QĐ 94** D6 4 trạng thái · **QĐ 95** · **QĐ 96** prompt v2.1 / v2.2 · **QĐ 97** khám phá v2.3) · chạy LV v2.2 (D6 ×1 INCONCLUSIVE) · Hydro 516 lượt · LV v2.3 · **ALN-RPT-013 v0.4** · CONS-040 v1.1 + bộ FINAL (dòng D6) · **CA-024** `scripts/cvat_t11.py` đọc `rotation` (khoá nhãn b3) · mới `src/autoline/dai_cap.py` (chép LVL), `src/autoline/tim_vung.py`, `tests/test_dai_cap.py`, `tests/test_tim_vung.py` · AIMS §6 đăng ký · backlog ALN-142, 143 · key API `D:\AutoLine\.env` (git-ignore)

## 2026-11-02 phiên 15
- ALN-CONS-039 phiếu (v0.3) → trả lời Claude / Copilot / GPT (2 vòng) → **ALN-CONS-040 v1.0 APPROVED** (sửa CONS-028, bỏ detector-first) · **QĐ 92** khoá nhãn LineVue v1.5 (`configs/cam_dung.yaml`) · **QĐ 93** bộ chốt `docs/records/BO_CHOT/` (RPT-012 v1.0 mục lục · lưu đồ Stage 0/1/2 VN + EN · bảng kết quả v1.2 + bản EN) · SRS v3.6 · SOFTWARE_ARCHITECTURE v1.3 · AIMS v2.19 · CLAUDE.md · `configs/bo_chot.yaml` + test · backlog ALN-139–141

## 2026-11-02 phiên 14
- Kiểm toán theo đề bài gốc (audit → audit_v2 → audit_v3) · EXP-018 bị bác · **QĐ 91** kế hoạch E1–E3 (backlog ALN-132…137, pipeline.html) · ALN-RPT-012 kim chỉ nam DRAFT · bảng kết quả 3 dự án v1.0 · gộp khoá `ghi_chu` trùng (ALN-036, ALN-051).

## 2026-11-02 phiên 12
- QĐ 85–90 · bước 2 XONG (FID-007 v2.0 DONE) · CONS-035→036 · CONS-037→038 · RPT-010 v1.0 · RPT-011 · EXP-018 v0.1 + s1_stage0.py (dataset v2) · gỡ ràng buộc (QĐ 89) · CLAUDE.md 2 ĐIỀU + 5 ĐIỀU.

## [Unreleased]
- 2026-11-02 (phiên 11): **N1 EXP-017 FAIL → M1 gọi tên chính** (QĐ 78–81) · REF-015 APPROVED (QĐ 82) · **T11 vẽ mù trên CVAT** (QĐ 83, `cvat_t11.py`, `t11_m1.py`) · **bộ lớp linh động** CONS-033 / 034, QĐ 84, SRS v3.5, FID-007 v1.7, `taxonomy.py` + N1–N12 · sổ cái Phần A theo pipeline (`progress.py` 1a–1d) · CA-020 · test 848 [A3]
- 2026-10-31 (phiên 7): **quản lý theo lưu đồ James** — `progress.py` sinh lưu đồ dự án + lưu đồ gốc J01–J21 + bảng quy trình từng bước (QĐ 54, 55; AIMS v2.15) · **bộ lớp FID-007** (`hydro7_manifest.yaml`, `classes.py`, 21 test) · `cvat_t8.py` · `ra_pilot.py` · `run_exp` ghi `taxonomy` · FID-014 v0.1 DRAFT · ALN-REF-012 · ALN-RPT-008 · CONS-023 / 024 / 025 [A3]
- 2026-10-31: **Code bảo vệ đợt 3a-2 FID-005** (`manifest`, `provenance` 2 tầng, `prep`, `run_exp` lượt nguyên tử không ghi đè) + T4 a–d · T3 83 đột biến · AIMS v2.13 (§6, §13.1 E3) · FID-005 §6 câu 20–25. Chưa nối điểm vào.
- 2026-10-30: **Code đo đợt 3a-1 FID-005** (`geometry`, `masks`, `score`, `stats`, `data`, `requirements.lock`; 341 test, 104 đột biến, T5 Hydro thật 9 / 9, 0 ảnh trùng pixel) · **FID-007 v1.1 APPROVED** (QĐ 52) · FID-001 v1.3 DRAFT (QĐ 51) · CONS-021, 022 · bài kiểm bộ lớp 2 lần + trang hướng dẫn REF-011 · sổ cái SC-20261030-07, -08 · CA-015 · `end` ALN-SES-20261030-06 [A3]
- 2026-10-30: **4 FID nền APPROVED sau kiểm chéo Copilot / Grok / GPT** — FID-000 v0.6 (QĐ 50: box xoay, không NMS trước ghép, UNKNOWN, Retention Coverage…) · FID-003 v1.2 (QĐ 41, 48) · FID-005 v1.3 (QĐ 44–47, 93 canary) · FID-006 v1.0 (QĐ 49) · QĐ 42 không sửa expected canary · QĐ 43 huỷ · CONS-018, 019, 020 · CA-013, 014 · `end` ALN-SES-20261030-05 [A1]
- 2026-10-30: **Khoá phép chia Hydro** (FID-001 DONE, `hydro.py`, sha `774c59f3…`) · **EXP-013** thước lộ 26,7 % · QĐ 32–39 · **FID-007 APPROVED** + bảng mẫu REF-011 · FID-003, 005, 006 DRAFT · CONS-015, 016, 017 · EXP-003 2B xong, 4B INVALID RUN · RPT-007 v2.3 · CA-009…012.
- 2026-10-30: **EXP-012 lượt 1 KHÔNG ĐẠT** (T9 FAIL; T1–T5a PASS; T7, T8 chưa xem tay): `split_sim.py` đủ phần A–G, phép chia ứng viên S1 + K1, chưa khoá · CA-008 · sửa `ke_hoach` F0, N2 · ALN-018 được phép, làm sau ALN-028 [A1]
- 2026-10-30: **Bộ chặn rò đợt A1 + A2** (`leak_guard.py`, FID-013, SRS-CS-011; 14 / 16 mục `IMPLEMENTED_UNWIRED`, 0 ENFORCED) · **RPT-007 danh mục 40 nguồn rò** · QĐ 26–31 · EXP-012 v1.0 APPROVED · R23 Baseline A nhiễm `ni_09` · CA-007 "cáp 2 mờ" sai đo · 10 tệp CONS đổi tên.
- 2026-10-30: **QĐ 25 bỏ holdout Hydro (giữ holdout khách)** + **QĐ 24 ưu tiên đường găng** · CONS-009 + 3 trả lời · **backlog chuẩn ALN-nnn** (`configs/backlog.yaml`, `scripts/backlog.py`, RPT-006) · **AIMS v2.6 → v2.10** (§13.2 D5 Excel dataset · §11d sổ cái · §6 backlog · §14 chuẩn quản lý dự án + mẫu copy) · sổ cái `SO_CAI_AUTOLINE.md` + `Daily Reports.docx` · SRS v3.2 · FID-000 v0.5 · **FID-007 v0.3 DRAFT** · ALN-REF-010 · CA-004 · `end` ALN-SES-20261030-01 [A1]
- 2026-10-29: **FID-000 v0.4 APPROVED — hợp đồng chỉ số** (QĐ 23; qua phiếu CONS-006 → tổng hợp CONS-007 / 008): một thước 4 tầng · 2 tầng đánh giá · cổng A nay / D sau · Raw-frame / Workflow Coverage · bootstrap theo cụm · phạm vi lớp · chỉ box · ngưỡng TẠM (CT-020) · AIMS v2.5 E11-3 · **FID-001 v0.1 DRAFT** chia gold Hydro · **ALN-RPT-005** · CONS-005…008 · QĐ 22 · EXP-010 v1.2 phụ lục kiểm rò · `end` phiên ALN-SES-20261029-02 [A1]
- 2026-10-29: **ALN-EXP-010 v1.2 DONE — ĐẠT** (Andy tin #118–#124): EDA theo nhóm vết Hydro S1–S8 (đủ mọi đề xuất GPT) + LineVue L1–L3 · 114 cụm chung khung → 5-fold theo cụm · cáp 2 mờ ~10–20× · trong lượt lặp / giữa lượt khác · F2 phủ 100 % (nhóm, lớp) với 35 % khung (ứng viên, chưa chốt) · phụ lục kiểm rò 9 / 9 PASS · báo cáo Word tiếng Anh v1.2 · **ALN-EXP-011** README APPROVED (chưa chạy) · **ALN-RPT-005** tổng hợp thí nghiệm + việc tiếp (tiếng Anh, 4 hình LineVue) · **ALN-CONS-004 v0.4 / 005** tổng hợp tư vấn · 2 loại CONS (phiếu / tổng hợp) · **QĐ 21** báo cáo + hình tiếng Anh [A1]
- 2026-10-29: **QĐ 20 phiếu yêu cầu tư vấn đủ 6 phần** (Andy tin #104–#107): AIMS v2.4 §12 C2 (1.1 bối cảnh · 1.2 số liệu · 1.3 tình huống · 1.4 đề xuất + phương án · 1.5 cách đánh giá / test / mẫu dataset · 1.6 câu hỏi + khuôn; dòng "Ai soạn") + C2b (có kết quả → EXP cần thử nghiệm / FID không cần) · §3 ③ · CONS_TEMPLATE mới · `check_docs` chặn từ CONS-005 + test [A1]
- 2026-10-29: **ALN-EXP-010 README v0.1 DRAFT** EDA theo nhóm vết Hydro S1–S7 + cụm / đoạn good LineVue (Andy tin #103) · **ALN-CONS-004** PILOT lần 2 + Grok + GPT · `pipeline_map` a_gold + thu_tu EXP-010 · bảng Excel khảo sát `EXP-000/bo_sung/` (Tin #92) · CA-003 chạy khảo sát trước README [A1]
- 2026-10-29: **ALN-FID-000 thước đo v0.1 DRAFT** (Andy tin #87): nguồn thước · đơn vị đếm (Hydro vết / cặp · LineVue cụm @ 30 tới khi có mã vết) · ghép Hungarian 1–1 @ IoU 0,5 + báo kèm ghép tâm · R@10 sau NMS · Good enough đề xuất recall vết ≥ 0,50 + precision ≥ 0,30 theo cận KTC · KTC bootstrap nhóm 2.000 · lớp < 30 vết không làm cổng · so sánh 3 trạng thái δ 0,03 · test canary cho `score` (FID-005) · 6 câu hỏi Andy · `pipeline_map` a_good + FID-000 [A1]
- 2026-10-29: **ALN-EXP-000 v1.0 DONE — ĐẠT** (Andy duyệt v0.2 tin #84): `eda0.py` + chạy `run_exp.py` (135 s, CPU) · T1 12 / 12 khớp · T2 ngưỡng **30 khung → 107 cụm** · Hydro 193 vết / 236 cặp, 4 / 7 lớp < 30 vết, 5 vết hai mặt · T4 ≤ 6 = 70,7 % (LVL 75 %) · T5 cỡ sợi INCONCLUSIVE (Hydro ~33 px, LineVue dải cáp không tin được → FID-003) · T6 Hydro chồng, LineVue V3 · `results/` + `figs/` + `group_keys.csv` · cổng E2 1 / 8 · CT-013 đóng [A1]
- 2026-10-29: **ALN-CONS-001** phản biện kế hoạch (linevue + GPT) — Andy tin #83: `Andy_Note/` là note tạm, sẽ xoá → chép nguyên byte 5 bản (git `0fd34f0` / `cefca98` + đĩa) vào `consultations/ALN-CONS-001/goc/` + bảng đối chiếu (A1–A6, B1–B4, C, GPT) · ALN-RPT-004 §0b trỏ CONS-001 [A1]
- 2026-10-29: **ALN-EXP-000 v0.2** theo rà soát LVL ALN-RPT-002 PL-E.9 (Andy tin #82): T2 luật đoạn ổn định (t → 2t < 10 %, ngưỡng + 45 / 120) · bỏ tham chiếu `eda_linevue.py` · + Q6 / T6 độ chồng khung · + T7 độ nét · T4 dHash ≤ 4 và ≤ 6 (đối chiếu 75 % LVL) · T1 + video chỉ anomaly / good + 107 cụm · che dải xanh Hydro · Q5 cụm từng video [A1]
- 2026-10-29: **ALN-EXP-000 EDA-0** README v0.1 DRAFT + `config.yaml` (CT-013, Andy tin #80 bước 4): Q1–Q5 · tiêu chí T1 đối chiếu số V0 · T2 cụm @ 5 / 15 / 30 / 60 khung · T3 Hydro theo vết · T4 gần trùng dHash · T5 cỡ sợi + dải cáp (≥ 80 % ảnh, khoảng LVL ± 15 %) · khối BH E11 · `pipeline_map` bước a_gold + EXP-000 [A1]
- 2026-10-29: **CT-015 kế hoạch tổng tự cập nhật** (Andy tin #80) — `pipeline_map.yaml` + `thu_tu` (FID / EXP theo thứ tự, từ RPT-004 §5 v0.2 + EXP-000) · `progress.py` sinh khối AUTO §0c trong **ALN-RPT-004 v0.3** (Phase → Epic → từng cổng · `ke_hoach` · `thu_tu` + hiện trạng), `--check` đỏ khi RPT-004 cũ, kiểm `thu_tu` (dạng mã · trùng · epic · mọi mã ở cổng phải có) · RPT-004 bỏ trạng thái viết tay · `end` 4b sinh lại RPT-001 + RPT-004 + `data_table.py` · test canary `test_rpt004_tu_cap_nhat` (34 test) · `end` phiên 29/10: ALN-SES-20261029-01 + ALN-DAY-20261029 [A1]
- 2026-10-29: **ALN-RPT-003 v0.2** — bảng §2 thêm ALN-DS-008 araz + ALN-DS-009 kinectrics_general_sector2 (sót ở phiên trước); §0 tổng 9 bộ · 32.617 tệp · 15,61 GB · `start` bước 8 thêm mục KHO DỮ LIỆU + PROJECT_STATUS dòng tóm kho [A2]
- 2026-10-29: **CVAT riêng AutoLine xong** (QĐ 13, PA-010 đóng): org `AUTOLINE` trên localhost:8080, biến `ALN_CVAT_*`, đăng nhập + org kiểm ĐẠT (V0); kế hoạch CV `xong` [A1]
- 2026-10-29: **Nhập thêm 3 nguồn** (CA-002 / PL-E.1, Y-13 / 14 / 15): ALN-DS-007 Wire Rope · ALN-DS-008 araz · ALN-DS-009 kinectrics_general_sector2 (eval_only) — sha256 đủ, thẻ DS, data_sources, sửa SRS / RPT-003 / RPT-004 · **CT-014** E12 = cách (d) (b + B1–B7 PL-E.8) [A2]
- 2026-10-29: PL-E.6 (ảnh từ video + EDA) — kiểm V0 độc lập trên `data/raw/linevue` · **+ EXP-000 EDA-0** cổng đầu E2 (`pipeline_map.yaml`, CT-013) · PROJECT_STATUS CA-002 (Wire Rope ghi sai "không có trên máy") [A1]
- 2026-10-29: **QĐ 19** (Andy tin #55) — James / khách không phải chuyên gia; Andy + Claude quyết kỹ thuật (gộp train, train trên Hydro / gold, trộn dữ liệu khách) · PA-004 đóng (không hỏi James) · SRS v3.1: CS-001 đầu vào khách (ít ảnh + mô tả + prompt), CS-006 Stage 0 lặp "thêm dữ liệu / hiệu chỉnh tới khi đạt", R-P02 · pipeline_map bỏ phụ thuộc James · nguồn `source/…qd19…md` [A1]
- 2026-10-29: **QĐ 18 bỏ lớp `other`** (Andy tin #38 / #52; V0 `categories` Hydro = 7 lớp) — SRS v3.0 (DATA-001 / 007, S1-005, bảng dataset) · AIMS v2.3 (E10 c) · kiến trúc v1.1 (luật 6, §5) · pipeline_map (a_class, F0, A4) · ALN-RPT-004 · nguồn `source/20261029_andy_aln_qd18_…md` [A1]
- 2026-10-29: **QĐ 17** Claude AutoLine = trưởng kỹ thuật (AIMS v2.2 §2) · **tối ưu kế hoạch v0.2** theo phản biện `Andy_Note/linevue.md` + `GPT.md` (Andy tin #49–#51; lý do từng đổi ở ALN-RPT-004 §0b — K7): `pipeline_map.yaml` + FID-000 thước đo · + EXP-009 lớp mới · + CV CVAT · N1 / N2 lên sớm song song A3 / A4 · lát mỏng EXP-004 · FID-004 / EXP-002 → P3 · A2 xong (nguồn ngoài tuỳ chọn) · cổng `tay` → `file:` / `has:` · + G7 · `progress.py`: kiểu `file:`, sửa C1 ngày trống, cột Liên quan HTML, ghi "APPROVED = bắt đầu, DONE = nghiệm thu" · test: `test_no_runtime_lvl.py` (G7 + canary), junction / `..` hook, C1, `file:` → 33 test · P0 QUA [A1]
- 2026-10-29: **Tiến độ chuẩn Phase → Epic → Cổng** (Andy tin #48) — `pipeline_map.yaml` + `phases` (P0–P4 bám slide) / `epics` (E0–E9) / `cong` (34 tiêu chí: plan / fid / exp / has / tay) · `progress.py` tự đánh giá cổng → bảng trong RPT-001 + `pipeline.html` + `--plan` · `--quiet` cho hook SessionStart (tự sinh lại mỗi lần mở phiên) · test `test_epic_gates` · AIMS v2.1 (§6, §8.4) · start 5b · nguồn `source/20261029_andy_aln_tien_do_phase_epic_cong.md` · ALN-RPT-004 §1b [A1]
- 2026-10-29: **ALN-RPT-004** kế hoạch toàn dự án theo epic (CT-010, Andy tin #20 / #47) — cold start / Stage 0 / 1 / 2 · 10 epic E0–E9 (việc · đầu ra · cổng · FID / EXP) · thứ tự + đường găng · 12 FID + 8 EXP đề xuất · việc Andy theo epic [A1]
- 2026-10-29: **PA-001 duyệt → QĐ 16** (Andy tin #43–#46 "duyệt pa001"): **SRS v2.0 · AIMS_MANUAL v2.0 · SOFTWARE_ARCHITECTURE v1.0 APPROVED** + nguồn `source/20261029_andy_aln_duyet_pa001.md` · kế hoạch: A1 `xong`, F0 `tiep` (progress sinh lại) · PROJECT_STATUS việc tiếp [A1]
- 2026-10-29: **SRS v1.4 ACC-04** "Đạt slide 1" = cổng theo ngưỡng ghi trước + đúng nhánh VÀ báo chất lượng nháp theo lớp (Andy tin #41–#42 "ok", PA-011) + nguồn `source/20261029_andy_aln_acc04_dat_slide1.md` [A1]
- 2026-10-29: **Bảng kho dữ liệu luôn mới** (Andy tin #39) — `scripts/data_table.py` (data_sources.yaml + manifest → so đĩa → `data/DATASET_TABLE.md`, `--check` / `--deep`) + `tests/test_data_table.py` (4 test, canary thiếu / thừa / đổi cỡ / sha / usage) · `start` 5c · `end` 4c · AIMS §6 + D5 (N6 đóng) · ALN-RPT-003 trỏ bảng [A2]
- 2026-10-29: **ALN-RPT-003** danh mục dataset + kế hoạch sử dụng (Andy tin #36–#38: chỉ thông tin AutoLine, chỉ chuẩn Hydro) — 9 nguồn, thuật ngữ, ma trận dùng × giai đoạn × FID, Hydro theo lớp, LineVue 18 nhóm video (V0), kho gộp v1–v4 [A2]
- 2026-10-29: **Y-04 kéo kế hoạch** (Andy tin #34 "Đồng ý kéo vào") — `configs/pipeline_map.yaml` `ke_hoach` = ALN-REF-008 (BG v1.3) §8 + đợt A3 theo PL-A; **đổi so với §8 (K7, lý do):** trạng thái thật 29/10 (A1 commit `0fd34f0` xong, A2 `dang` — 5 nguồn + model đã nhập) · A1 trỏ SRS v1.3 / AIMS v1.4 / kiến trúc v0.7 · F0 thêm QĐ 14 / 15 · A3 thêm 3c / 3d + 10 không chép · N2 thêm QĐ 13 / 15 · A5 OPN-04 đóng + Y-08 · N3 QĐ 12 · A6 k-fold + PA-004 → `progress.py` sinh lại ALN-RPT-001 + `pipeline.html` [A1]
- 2026-10-29: **PA-002 commit đầu `0fd34f0`** (Andy tin #34 "Commit ngay") — 127 tệp, không push [A1]
- 2026-10-29: Andy tin #29–#34 — **QĐ 13** CVAT riêng AutoLine (PA-010) · đóng OPN-04 (SAM 3 bản chép) · **QĐ 14** cỡ ảnh tạm sợi ≈ 75 px + EXP · **QĐ 15** chia gold Hydro = holdout trước + k-fold theo vết → **SRS v1.3** (CS-002 / S2-004 / CS-010 / DATA-006) · kiến trúc T1 · 2 nguồn `source/…qd13…`, `…qd14_qd15…` · LVL commit `de096d2` ghi vào COPY_MANIFEST / ALN-REF-008 / 009 [A1]
- 2026-10-29: **Andy "Cho sửa tất cả" (tin #18)** — nguồn `source/20261029_andy_aln_qd12_…md` + **QĐ 12** (nhãn LineVue v1.5 chỉ cho LineVue; dự phòng = người tự gán) · **SRS v1.2** (S1-003 QĐ 12 · CS-004 prompt · + S1-008 cả ảnh vs ô = EXP · R-P01 QĐ 8 · DATA-011 / 013 / bảng dataset "vẽ mới" + đã nhập · P1-004 / 005) · **AIMS v1.4** (E11–E14 đo lường / gỡ an toàn / giá ràng buộc / trích số ghi lượt · §6 data_sources + BAI_HOC_ALN · D3 · D5 N6 / N7 · §8.4) · **kiến trúc v0.7** (§1 QĐ 12 · luật 8 / 9 · §4b · §5 mặc định T2) · mẫu EXP (khối BH bắt buộc) / FID (bài học áp dụng) · `hook_guard` M6 `git tag / branch` liệt kê = đọc + canary (24 test) · **ALN-REF-009** (RPT-031 / 032, EXP-054 / 056, DEC-001) · SO_KE_THUA §B 4 dòng + §C · COPY_MANIFEST L6 · ALN-REF-003 ghi chú L3 · PROJECT_STATUS L1 / L2, PA-001, CT-001 đóng, CT-009 [A1]
- 2026-10-29: Sau trả lời LVL trong ALN-RPT-002 (QĐ 175; Andy tin #17) — kiểm V0 độc lập · `source/` + 2 nguồn (#2288–#2291 bài học · QĐ 175) + COPY_MANIFEST · **ALN-REF-008** = BG v1.3 (md + docx, nguyên byte) · **ALN-RPT-002 v0.3** (sửa §2.7 / §4 nói quá ô dải cáp — CA-001; §5 dữ liệu đã nhập; §7; §9b câu còn hỏi Andy) · SO_KE_THUA §A3 kế hoạch chép theo PL-A + REF-008 ở §C · PROJECT_STATUS QĐ 175, CA-001, TP-001 đóng [A1]
- 2026-10-29: **A2 nhập dữ liệu + model** (Andy tin #14 "đưa về nhớ kiểm tra đủ không để thiếu" · #15 "đồng ý làm riêng chủ động all") — robocopy (nguồn chỉ đọc, giữ nguyên) 8 nguồn: Hydro CableInspect-AD 4.806 tệp · LineVue 2.241 ảnh · DS-005 · DS-006 · OVERHEAT_CERT · SAM 3 · 2 checkpoint LVL-EXP-056 `last.ckpt`; kiểm sha256 từng tệp nguồn = đích (0 thiếu / thừa / lệch) + bằng chứng LVL → `manifest_sha256.json` (ngoài git) · thẻ **ALN-DS-002…006** · `configs/data_sources.yaml` mới [A2]
- 2026-10-29: **ALN-RPT-002 v0.2** (Andy tin #8) — căn cứ BG v1.1: + §4 luật ảnh hưởng code / chất lượng (§11b) + đối chiếu số V0 + N1–N5 · §7 phương án đưa §11b vào hệ thống · cột "Ai làm" · §9 Andy (Y-01…Y-12) / Claude LVL (D-01, H-01…H-08) / Claude ALN; PROJECT_STATUS hàng đợi #11–#12 [A1]
- 2026-10-29: **ALN-RPT-002** tự kiểm sẵn sàng sau bàn giao (phiên AutoLine đầu tiên sau QĐ 174, Andy tin #2–#4) — kiểm chỉ đọc BG v1.0 §2 bước 1–3 + toàn bộ tài liệu / dữ liệu / checkpoint / môi trường; lệch L1–L6 + M1–M10; yêu cầu Andy (§8.1) / phiên LVL (§8.2); PROJECT_STATUS hàng đợi #8–#10 [A1]
- 2026-10-29: **Phiên Claude LVL — rà soát G / H / I + BÀN GIAO** (Andy LVL #2281 "ok. làm theo kế hạoch và bàn giao cho autoline tự làm.") — G: SO_KE_THUA §B 9 kết quả LVL (điều kiện + đo lại?) + §D 4 bài học (CA-035 / 067 / 074 / QĐ 10), CT-002 chỉ phần H · H: quét câu cũ → sửa SRS DATA-005, QĐ 169, ALN-REF-001 / 005 · I: + PA-007 (CONS-051 Phần 3–6) · PA-008 (thu hẹp QĐ 165) · CT-008 (FID cần viết) · **QĐ 174 bàn giao** (QĐ 172 / 173 hết hiệu lực) + nguồn `source/20261029_andy_qd174_…md` · CLAUDE.md + WORKING_ON việc tiếp · LỊCH SỬ
- 2026-10-29: **Phiên Claude LVL sửa trực tiếp** (Andy LVL #2279 "ok" — rà soát mục F Model / pipeline): SRS v1.1 + S1-005 / 006 / 007, P1-005 tốc độ / VRAM, OPN-09 RT-DETR; nguồn `source/20261029_andy_muc_f_model_pipeline.md` (COPY_MANIFEST); PROJECT_STATUS PA-001 / PA-003
- 2026-10-29: **Phiên Claude LVL** (Andy LVL #2277 "ok") — **QĐ 11** luật lớp ít vết + nguồn `source/20261029_andy_qd11_luat_lop_it_vet.md` (COPY_MANIFEST) · SRS v1.0 + **SRS-CS-010**
- 2026-10-29: **Phiên Claude LVL** (Andy LVL #2275) — QĐ 10 xác nhận áp mọi nhãn LineVue trong kế hoạch (train + bộ kiểm) vẽ lại theo Hydro: nguồn QĐ 10 thêm câu Andy (sha256 mới ở 2 COPY_MANIFEST) · PROJECT_STATUS QĐ 10 · SRS DATA-004 trích dẫn · pipeline_map N3 ghi baseline A = nhãn chuẩn Andy, chỉ tham chiếu + ALN-RPT-001
- 2026-10-29: **Phiên Claude LVL sửa trực tiếp** (Andy LVL #2273–#2274, rà soát mục E Gold) — **QĐ 10 chỉ Hydro làm chuẩn**: gold chính = Hydro chia lại; bỏ hết nhãn LineVue v1.5; LineVue vẽ mới theo Hydro + nguồn `source/20261029_andy_qd10_…md` (COPY_MANIFEST) · SRS v1.0 (CS-002, DATA-004 / 012 ĐỔI, NFR-006, P1-006, S1-004, §1, 2 bảng) · SOFTWARE_ARCHITECTURE v0.6 T1 · pipeline_map N2 / N3 / a_gold + ALN-RPT-001 · PROJECT_STATUS QĐ 10 / 168 · ALN-REF-004 v1.4 · ALN-REF-002
- 2026-10-29: **Phiên Claude LVL** (Andy LVL #2271 "Tải S1 + toàn bộ chuẩn Hydro") — tải bài báo CableInspect-AD (arXiv 2409.20353, 81 MB, sha256 `43898a1e…9b45`, ngoài git `ALN-REF-007/goc/` + `.gitignore`) → **ALN-REF-007**: bảng S1 nguyên văn + quy trình gold + chia tập + trùng lặp (V1, trang ghi rõ) + 5 hệ quả (V3); SRS DATA-001 trỏ REF-007; CT-005 gộp hai mặt cáp + vùng đệm; + CT-007 dải xanh Hydro; ALN-REF-001 trỏ REF-007
- 2026-10-29: **Phiên Claude LVL sửa trực tiếp** (Andy LVL #2269–#2270, rà soát mục D Nhãn) — **QĐ 9** nhãn chỉ theo Hydro (bảng S1 light / important + bảng mẫu DEC-001; `bent strand`; không luật "quá nhẹ"; mold bỏ) + nguồn `source/20261029_andy_qd9_…md` (COPY_MANIFEST) · SRS v0.9 (DATA-001 / 002 / 012, OPN-06 đóng) · PROJECT_STATUS QĐ 166 / 2 / PA-003 · pipeline_map N2 + ALN-RPT-001 · ALN-REF-004 v1.3 · ALN-REF-001 mục căn cứ
- 2026-10-29: **Phiên Claude LVL** (Andy LVL #2267 "đưa về autoline `C:\Users\PC\Downloads\NewData`") — nhập **Andytest** (43 jpg, 1.395.554 B, 43 / 43 sha256 khớp) → `data/raw/andytest/` (ngoài git) + `manifest_sha256.json` + thẻ **ALN-DS-001** (`usage: reference`); SRS bảng dataset; PROJECT_STATUS CT-006. Nguồn giữ nguyên (chép, không chuyển)
- 2026-10-29: **Phiên Claude LVL sửa trực tiếp** (Andy LVL #2266 "duyệt hết bản quyền được phép" → "Tất cả, kể cả DS-007") — **QĐ 8** + nguồn `source/20261029_andy_qd8_duyet_ban_quyen_tat_ca.md` (COPY_MANIFEST) · SRS v0.8 (bảng quyền DATA-015, DATA-013 c, bảng dataset DS-007, §4, R-P01) · SOFTWARE_ARCHITECTURE v0.5 (luật 2, 5) · AIMS D3 (không đổi phiên bản — sửa 2 cụm theo QĐ) · PROJECT_STATUS QĐ 6 / 8
- 2026-10-29: **Phiên Claude LVL sửa trực tiếp** (Andy LVL #2265 "ok" — rà soát mục C Dataset + CT-003): SRS v0.7 — DATA-006 số đo cỡ sợi + 3 cỡ dây · DATA-007 bỏ chia Roboflow / quy ảnh gốc / Andy xem mẫu quy đổi · DATA-011 thứ tự kho v1–v4 + cần FID · **+ DATA-014** (ảnh good = người xác nhận) · **+ DATA-015 + bảng quyền theo tài sản** (CT-003) · bảng dataset: Hydro khung sạch, DS-004 bỏ `wear`, + Wire Rope (không có trên máy, V0); PROJECT_STATUS CT-003 / QĐ 165 / PA-001; pipeline_map A2 + ALN-RPT-001 sinh lại
- 2026-10-29: **Phiên Claude LVL sửa trực tiếp** (Andy LVL #2264 "ok") — từ GPT kiểm LVL-RPT-040 v0.8: SO_KE_THUA ghi **phạm vi đóng băng LVL** (dữ liệu + checkpoint manifest + code tag; tài liệu LVL vẫn đổi theo QĐ 172 / 173) + **mốc test LVL 625 passed + 2 skipped** (lý do skip); PROJECT_STATUS + CT-003 bảng quyền theo tài sản (mục C / A2) · CT-004 cột sổ kế thừa (A3) · CT-005 khoá nhóm (cáp, anomaly_id)
- 2026-10-29: **Phiên Claude LVL sửa trực tiếp** (Andy LVL #2261 "đồng ý claude. làm đi") — từ GPT kiểm PROJECT_STATUS: **QĐ 7** K-2 giữ quy ước LVL (đóng PA-006; nguồn `source/20261029_andy_qd7_k2_cau_hinh_kho_giu_nhu_lvl.md` + COPY_MANIFEST) · QĐ 2 trỏ bảng ánh xạ SRS-DATA-001 · QĐ 161 / 3 + SRS R-P01 tách mức bằng chứng licence · SRS v0.6 §1 định nghĩa Stage 0 · SOFTWARE_ARCHITECTURE v0.4 §4b · ALN-REF-004 v1.2 đường dẫn bản GPT RPT-037 → `Andy_Note/`
- 2026-10-29: **Phiên Claude LVL sửa trực tiếp** (Andy LVL #2256) — **QĐ 173**: Claude LVL là người sửa duy nhất `D:\AutoLine` tới khi hoàn thiện bàn giao → CLAUDE.md khối "⛔ ĐANG BÀN GIAO — PHIÊN AUTOLINE CHỈ ĐỌC" · PROJECT_STATUS WORKING_ON + sổ QĐ 173 · nguồn `source/20261029_andy_qd173_lvl_nguoi_sua_duy_nhat_autoline.md` (COPY_MANIFEST) · ALN-REF-004 v1.1 §4 "Điểm đã thay khi dùng" (9 điểm RPT-037 lỗi thời; rà soát H3 / H6)
- 2026-10-29: **Phiên Claude LVL sửa trực tiếp** (LVL QĐ 172, Andy LVL #2254 "đã sửa lại chưa?") — bộ test độc lập (QĐ 6, GPT kiểm chéo điểm 2): SRS v0.5 CS-002 gold chia validation / test / holdout bàn giao · **SRS-CS-009** holdout chạy một lần, khoá sha256, không dùng để chọn · ACC-05 · S2-004 giữ / bỏ trên test · bảng dataset LineVue; SOFTWARE_ARCHITECTURE T1 thêm holdout + sổ lượt đọc (giữ v0.3, sửa một dòng bảng)
- 2026-10-29: **Phiên Claude LVL sửa trực tiếp** (LVL QĐ 172, Andy LVL #2253) — từ GPT kiểm chéo SRS v0.4: **QĐ 6** (model train trên LineVue giao Kinectrics + khách khác; đồng ý bộ test độc lập → mục E) + nguồn `source/20261029_andy_qd36_giao_model_linevue_test_doc_lap.md` (COPY_MANIFEST) · SRS v0.5 §4 ràng buộc giao model
- 2026-10-29: **Phiên Claude LVL sửa trực tiếp** (LVL QĐ 172, Andy LVL #2249 "ok") — mục B "Quyết định đã chốt" của rà soát LVL #2244: đối chiếu sổ QĐ với sổ LVL + `source/` (sha256 9 tệp chung trùng byte, V0) → thêm QĐ 172 + nguồn `source/20261029_andy_qd172_lvl_sua_autoline.md` (COPY_MANIFEST); bổ sung ý bị rút gọn ở QĐ 161–171 (luật thắng 169, định nghĩa deposit 166, Wire Rope 165, DS-003 / 004 không trộn 163, 3 cỡ dây 162, "deposit = overheating" của 164 thay bởi 166, 171 gộp tạm dừng thay bởi QĐ 3 / 4); SRS dòng chú thích QĐ 161–172 / 1–5; COPY_MANIFEST dòng pipeline C ghi commit `e255d77`
- 2026-10-29: **Phiên Claude LVL sửa trực tiếp** (LVL QĐ 172, Andy LVL #2245) — mục A "Đề bài" của rà soát LVL #2244: SRS v0.4 (§1 ghi chú SL1 đổi có chủ đích + "Xuất phát điểm"; ACC-04 "đạt slide 1 = quy trình có cổng"). Nhật ký: `D:\LineVue_Label\docs\records\reports\LVL-RPT-041_20261028_BAN_GIAO_LVL_SANG_AUTOLINE\NHAT_KY_LVL_SUA_AUTOLINE_20261029.md`
- 2026-10-29: Theo DOC_TRUOC (#6 / #7) — ALN-REF-003 v1.1 (góp ý bản cuối + GOP_Y_AIMS + DOC_TRUOC); SRS (BO-04 IoU 0,5 theo E10, `usage` = `train_candidate`, S1-004); SOFTWARE_ARCHITECTURE luật 2 theo AIMS D2; AIMS v1.3 (6 điểm); PROJECT_STATUS CT-001 bằng chứng kiểm hook [A1]
- 2026-10-29: Lấy hồ sơ LVL theo danh sách chuyển (#5) — `source/20261029_andy_pipeline_autoline_c_co_dieu_kien.md`; ALN-REF-001…006 (30 tệp nguyên byte, sha256); QĐ 5 pipeline "C có điều kiện"; SRS v0.3; SOFTWARE_ARCHITECTURE v0.3; SO_KE_THUA mục C; pipeline_map N2 / N3; `hook_guard` tee / Out-File theo đích (+ canary); `.gitignore` `goc/` REF-001 [A1]
- 2026-10-29: Góp ý SRS từ phiên LVL (#4) — `source/20261029_andy_qd164_licence_gop_train.md` + COPY_MANIFEST; QĐ 2–4; SRS v0.2 (DATA-013 gộp train có điều kiện thay DATA-009, CS-008 ĐỔI, DATA-001 lớp = nhãn gốc chuyên gia Hydro, NFR-002, BO-04 IoU V3, đóng OPN-01…03); SOFTWARE_ARCHITECTURE v0.2; AIMS v1.2 (§8.1, §13.2 D3 / D4); CLAUDE.md; EXP_TEMPLATE; pipeline_map [A1]
- 2026-10-28: Tạo dự án từ ISO_lean_template (`python D:\ISO\ISO_lean_template\sync_template.py new D:\AutoLine --code ALN --name AutoLine`) [A1]
- 2026-10-28: `docs/records/source/` — 3 slide James 09/10 + 6 tệp lời Andy (QĐ 36, 161–171) chép nguyên byte từ LVL; lời Andy phiên ALN; COPY_MANIFEST sha256 đầy đủ [A1]
- 2026-10-28: SRS v0.1 viết mới từ `source/` (tầng CS / S1 / S2 / P1 / DATA / NFR; OPN-01…08); SOFTWARE_ARCHITECTURE v0.1; CLAUDE.md, README, PROJECT_STATUS (sổ QĐ: 161–171 giữ số gốc + QĐ 1) [A1]
- 2026-10-28: AIMS_MANUAL v1.1 — Q4b, §11c hai máy, E10, §13.2 D1–D5, §13.4 chép LVL + checkpoint, trường Dự án, LVL + Auto_Label chỉ đọc [A1]
- 2026-10-28: `scripts/hook_guard.py` — `check_readonly`: chặn lệnh shell ghi / xoá / chuyển vào `D:\LineVue_Label`, `D:\Auto_Label` (+ canary `test_guard_blocks_shell_writes_to_readonly_projects`) [A1]
- 2026-10-28: `scripts/progress.py` + `tests/test_progress.py` (chép LVL, đổi ALN) + `configs/pipeline_map.yaml` (viết mới) → ALN-RPT-001; `docs/records/SO_KE_THUA.md` (+ `check_docs` nhận tệp này); `pyproject.toml`, `src/autoline/__init__.py`, `requirements.txt` + pyyaml; 5 mẫu thêm dòng Dự án; `start` / `end` gọi progress [A1]
