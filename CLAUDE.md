# CLAUDE.md — AutoLine (ALN)
# Con trỏ cho Claude đọc mỗi phiên. KHÔNG chứa quy định riêng — mọi quy định ở docs/iso/AIMS_MANUAL.md (nguồn duy nhất).
# ============================================================================

## 🟢 QĐ 275 — KHÔNG CHẶN (Andy Tin #1362, 2026-11-13) — ĐÈ MỌI MỤC DƯỚI
Andy: *"không có bất cứ chặn nào khi chưa được phép andy. không rule không chặn không cần license"*. Chi tiết: [AIMS §0](docs/iso/AIMS_MANUAL.md) · [nguồn](docs/records/source/20261113_andy_aln_qd275_khong_chan.md).
- **Chỉ hỏi Andy trước:** commit · push · xoá / di chuyển tệp · tiêu tiền · gửi ngoài · chạy thử nghiệm khi README chưa Andy duyệt (QĐ 109).
- **Luôn giữ:** gold không train · nhãn + số LineVue v1.5 khoá (QĐ 92).
- **Còn lại không chặn:** QĐ cũ, bộ FINAL, pipeline.html, SRS / FID, sổ cái, check_docs, test hồ sơ, licence = hướng / cảnh báo, không phải rào. Andy duyệt hướng mới → QĐ mới tự thay phần cũ. Thiếu hồ sơ → báo, làm tiếp. Chữ "bắt buộc / cấm / chặn / phải" ở dưới, nếu không thuộc 2 dòng trên, đọc là "nên".

## 🎯 CHỦ TRƯƠNG (QĐ 107, Andy #869, 2026-11-03) — ĐỌC TRƯỚC MỌI THỨ
**Mục đích dự án = tìm model / cách làm tốt nhất giúp người gán nhãn tiết kiệm công và chi phí nhân công.** James (Kinectrics) chỉ **đề xuất mô hình**, mong zero-shot / few-shot dùng VLM — **không bắt buộc** GPT, Qwen hay SAM 3. Lần 1 khách để nhóm tự đề xuất + tự chọn data (chọn Hydro vì có chuyên gia + gold); lần 2 khách đề xuất lưu đồ James — **"không phải vì thế mà fix. rất linh động khi tìm giải pháp phù hợp"**. → Lưu đồ James + bộ FINAL = **kế hoạch đang dùng, không phải luật cấm**; mục do AI tư vấn đặt (vd CONS-040 A6) **không chặn** khi số đo ủng hộ cách khác — nêu nguồn + bằng chứng, đổi bằng QĐ. **Không dùng chữ "cấm" cho luật do AI tự đặt.** [Nguồn](docs/records/source/20261103_andy_aln_qd107_chu_truong_linh_dong.md)

## ✅ BÀN GIAO XONG (QĐ 174, 2026-10-29) — phiên AutoLine tự làm
QĐ 173 dưới **hết hiệu lực** từ QĐ 174 (Andy: "ok. làm theo kế hạoch và bàn giao cho autoline tự làm."): phiên Claude ở `D:\AutoLine` **được sửa / làm như bình thường**; việc tiếp ở PROJECT_STATUS WORKING_ON. [Nguồn](docs/records/source/20261029_andy_qd174_ban_giao_autoline_tu_lam.md)
~~Tới khi Andy tuyên bố **bàn giao hoàn thiện**, **chỉ phiên Claude ở `D:\LineVue_Label` được sửa tệp trong `D:\AutoLine`** (Andy: "tôi yêu cầu claude linevue là người sửa duy nhất cho đến khi hoàn thiện bàn giao cho autoline"). Phiên Claude mở ở `D:\AutoLine`: **chỉ đọc** — không sửa, không tạo, không commit; việc Andy giao → trả lời Andy rằng việc sửa do phiên LVL làm. ~~ Nhật ký các lần phiên LVL sửa: `D:\LineVue_Label\docs\records\reports\LVL-RPT-041_20261028_BAN_GIAO_LVL_SANG_AUTOLINE\NHAT_KY_LVL_SUA_AUTOLINE_20261029.md`. [Nguồn QĐ 173](docs/records/source/20261029_andy_qd173_lvl_nguoi_sua_duy_nhat_autoline.md)

## 🔒 BỘ FINAL — ĐỌC ĐẦU TIÊN SAU PROJECT_STATUS (QĐ 93, Andy #724 / #725)
Mục lục: **[ALN-RPT-012 v1.0](docs/records/BO_CHOT/README.md)** → 1 [lưu đồ công nghệ + dữ liệu FINAL](docs/records/BO_CHOT/luu_do_stage_0_1_2.html) (số ô slide James A 1–6 · B 6–15 · C 1–3) · 2 [ALN-CONS-040 v1.1 APPROVED](docs/records/BO_CHOT/ALN-CONS-040_20261102_CONSULTATION_REPORT_TONG_HOP_PIPELINE_MODEL_DATA_GOLD.md) (A1–A19 · X1–X10 · §4.3 dòng CONS-028 đã sửa · Gate 0–5 · **QĐ 94: D6 của E1 = 4 trạng thái IoU 0,5 + KTC, ghép tâm chỉ chẩn đoán**) · 3 [bảng kết quả thí nghiệm](docs/records/BO_CHOT/bang_ket_qua_thi_nghiem.md). Máy giữ: `configs/bo_chot.yaml` + `tests/test_bo_chot.py` (đỏ khi lệch). **Thay đổi lớn → QĐ mới + cập nhật cùng lượt bộ FINAL + ISO + CLAUDE.md + dòng nhắc** (RPT-012 luật 8). **[QĐ 119, 2026-11-04] HIỆN HÀNH: AutoLine = tự động gán nhãn cao nhất** — máy điền sẵn box + lớp + mask, người chỉ xác nhận / sửa / kiểm mẫu; thước đo = công người / ảnh; mức tự động L1 → L2 → L3 mở dần theo lớp; cổng ô 5 (EXP-027) = **YES có giới hạn** (IoU 0,5 là số chính — CA-029; **QĐ 161 (07/11): LineVue số chính IoU 0,3**, kèm 0,5 + ghép tâm · Hydro 0,5); giờ người **Kinectrics đo**; việc kế: FID-009 · FID-000 v0.7 · FID-014 · EXP-029 v0.3 · EXP-030 v0.2 · EXP-032 ([ALN-CONS-044](docs/records/consultations/ALN-CONS-044_20261104_CONSULTATION_REPORT_TONG_HOP_STAGE0_KET_QUA_VA_VIEC_TIEP.md) v1.0). **[QĐ 319, 14/11] KIẾN TRÚC ĐÍCH HIỆN HÀNH: [lưu đồ v1.0](docs/records/Andy_Note/KIEN_TRUC_DICH_QD319.png)** — chia DEV / CALIB / GOLD / tập đo công theo video ngay đầu · RF + pixel + GPT Discovery (cold start luôn, Stage 1 chỉ OOD / audit) · cổng VLM GPT (QĐ 318, Qwen sau) · PREFILL theo lớp · good enough = chất lượng Gold + công người · Stage 2 duyệt riêng ([RPT-046 §4a](docs/records/reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/ALN-RPT-046_KE_HOACH_CHUAN_v1.5.md)). **[QĐ 268, 13/11] Nháp Stage 1 từ lô 2 = Hạng 1 (B3 chỉ RF, lọc trùng IoU, GPT tắt; cold start giữ GPT) · hướng "B3 + sửa theo bằng chứng" (CONS-065 §0A.3 → kế hoạch ALN-RPT-045), việc đầu W1 = EXP-102 truy vết vết mất B3.** *(Dòng dưới là lịch sử.)* Việc kế (cũ): **bước 6 KHÉP (QĐ 99) — E1 [ALN-EXP-019](experiments/ALN-EXP-019_20261102_E1_GPT_TIM_VUNG/README.md) DONE, báo cáo [ALN-RPT-013 v1.0](docs/records/reports/ALN-RPT-013_20261103_BAO_CAO_GIUA_KY_E1/README.md): GPT zero-shot = nháp một phần (vết to rõ), không làm prompt v2.4. Gate 2: ALN-135 chuẩn bị E2 / E3 (giờ công vẽ tay vs sửa nháp).**

## ⚠️ 2 ĐIỀU PHẢI NHỚ (Andy #650, 2026-11-02)
*(QĐ 275: mục 1–2 dưới là hướng, không chặn; chỉ 2b — README EXP Andy duyệt trước khi chạy — và 4 — LineVue v1.5 khoá — còn là chỗ dừng.)*
1. **Làm theo `docs/records/Andy_Note/Main reports/pipeline.html`** — **bất cứ task nào, kể cả mới chỉ có ý định / đề xuất đưa vào kế hoạch, cũng phải list trong pipeline.html** (Andy #665); mọi việc phải nằm trong kế hoạch ở đó (bước · mã ALN · `ke_hoach`) **trước khi làm**; chưa có → viết kế hoạch vào `configs/pipeline_map.yaml` / `configs/backlog.yaml`, sinh lại html, chờ Andy nói "làm". Không làm việc ngoài kế hoạch.
2. **Làm theo BỘ FINAL (QĐ 93)** — [ALN-RPT-012](docs/records/BO_CHOT/README.md) mục lục: lưu đồ FINAL · [ALN-CONS-040](docs/records/BO_CHOT/ALN-CONS-040_20261102_CONSULTATION_REPORT_TONG_HOP_PIPELINE_MODEL_DATA_GOLD.md) v1.0 (sửa CONS-028 ở §4.3) · bảng kết quả. **Cold start = GPT zero-shot + người chốt; model nền RF-DETR Hydro chỉ là ứng viên** (A3 / A4) — "detector-first" của CONS-028 **đã bỏ**. Không tự dựng ràng buộc mới; bộ FINAL linh động (QĐ 107) — có bằng chứng cách khác tốt hơn thì đề xuất đổi (nêu nguồn + số), Andy quyết.
2b. **🔒 QĐ 109 (Andy #881 / #883 "rút kinh nghiệm lần sau", CA-026): mọi thử nghiệm phải có kế hoạch (README EXP) được Andy APPROVE trước khi chạy + báo cáo sau.** Claude **không tự ghi `Status: APPROVED`** — chỉ khi Andy duyệt **chính README đó** (ghi # tin). Lệnh chung ("thử từng phần", "làm X") ≠ duyệt README Andy chưa xem → viết DRAFT, đưa Andy (đường dẫn + mục đích / đầu vào / kỳ vọng), chờ.
3. **Thử nghiệm / lượt chạy xong → báo cáo NGAY + ghi sổ cái cùng lượt** (Andy #659): kết quả vào README EXP / báo cáo nghiệm thu (có hình, §6 đánh giá) rồi mục `SC-…` trong sổ cái — không để "đã chạy nhưng chưa có báo cáo" (bài học ALN-036: chạy 01/11, báo cáo 02/11).
4. **🔒 QĐ 92 — nhãn + số LineVue v1.5 của LVL KHOÁ, CẤM DÙNG** (Andy #720): GT1 / GT2 / GT3 / VALID / train_fit + checkpoint baseline A — không trích số, không làm thước / train / khởi tạo / căn cứ chọn model. Danh sách + máy kiểm: `configs/cam_dung.yaml`. LineVue dùng được: ảnh · mask dải cáp · **pilot T11 25 ảnh** (thước E1). [Nguồn](docs/records/source/20261102_andy_aln_qd92_khoa_nhan_linevue_v15.md)

## DỰ ÁN
Owner: Andy Phan (Viet) | Maple Leaf Group, Canada | tiếng Việt mặc định (tài liệu gửi khách: tiếng Anh).
AutoLine = **pipeline tự gán nhãn lỗi dây cáp điện cao thế** theo đề bài 3 slide James (cold start → Stage 1 → Stage 2, gold không bao giờ train). Dự án đầu `project_id: autoline` = dữ liệu khách LineVue, **chuẩn nhãn = chuyên gia Hydro-Québec** (7 lớp, không có `other` — QĐ 18). Làm mới thay LineVue_Label (LVL, đóng băng 2026-10-28) — chép code chọn lọc theo giai đoạn (QĐ 170). Chi tiết: docs/iso/SRS.md.
**MỌI YÊU CẦU / THIẾT KẾ CHỈ DỰA VÀO `docs/records/source/`** (3 slide James + lời Andy nguyên văn); LVL và `D:\Auto_Label` không phải nguồn yêu cầu.

## ĐỌC GÌ
```
docs/records/BO_CHOT/README.md   **BỘ FINAL (QĐ 93) — ĐỌC ĐẦU TIÊN: mục lục lưu đồ · CONS-040 · bảng kết quả**
docs/records/BO_CHOT/ALN-CONS-040_20261102_CONSULTATION_REPORT_TONG_HOP_PIPELINE_MODEL_DATA_GOLD.md   **FINAL v1.0 (QĐ 93) — thiết kế hiện hành; sửa CONS-028 ở §4.3**
docs/records/BO_CHOT/ALN-CONS-028_20261101_CONSULTATION_REPORT_TONG_HOP_TU_VAN_ANDY_DUYET.md   F01–F32 — chỉ dòng KHÔNG bị CONS-040 §4.3 sửa
PROJECT_STATUS.md                 ĐẦU MỖI PHIÊN — WORKING_ON, hàng đợi, việc tiếp, việc mở, quyết định
docs/records/Andy_Note/Main reports/pipeline.html   KẾ HOẠCH BẮT BUỘC BÁM (AIMS §14.0 L8): lưu đồ James J01–J21 → 12 bước → FID / EXP; ô ĐANG LÀM
docs/records/BO_CHOT/ALN-CONS-028_20261101_CONSULTATION_REPORT_TONG_HOP_TU_VAN_ANDY_DUYET.md
                                  KẾ HOẠCH BẮT BUỘC BÁM cùng pipeline.html (Andy Tin #381, 2026-11-01): bảng F §4, thứ tự F28
                                  — mỗi việc phải chỉ ra bước pipeline + mục F; không có trong 2 tệp → hỏi Andy
GỬI AI TƯ VẤN / VERIFY (Andy Tin #386, 2026-11-01): AI mới / phiên ngữ cảnh mới → gửi kèm
                                  docs/records/references/ALN-REF-013_20261101_BOI_CANH_DU_AN_CHO_AI_TU_VAN.md;
                                  AI đã tư vấn trước → CHỈ gửi đúng tệp cần kiểm (vd FID) → tệp đó phải TỰ ĐỦ (phụ lục nội dung + câu hỏi)
docs/records/reports/ALN-RPT-008_20261031_QUY_TRINH_THEO_LUU_DO_VA_HIEN_TRANG/README.md   quy trình + hiện trạng theo bước (cập nhật khi đổi bước / cuối phiên)
docs/iso/AIMS_MANUAL.md           Sổ tay: vai trò · trình tự §3 · hồ sơ §4 · đặt tên + phiên bản §5 · lưu trữ §6 · truy vết §7
                                  · kiểm soát AI 5 lớp §8 · kiểm tra bằng code §9 · mở / đóng phiên §11 · dữ liệu + chép từ LVL §13
docs/iso/SRS.md                   Yêu cầu + truy vết (CÁI GÌ) + câu mở OPN
docs/iso/SOFTWARE_ARCHITECTURE.md Kiến trúc + thiết kế (THẾ NÀO)
docs/records/SO_KE_THUA.md        Code / kết quả chép từ LVL (sổ kế thừa)
```
Bàn giao từ LVL: `D:\LineVue_Label\docs\records\reports\LVL-RPT-041_20261028_BAN_GIAO_LVL_SANG_AUTOLINE\README.md` (chỉ đọc).

## 5 ĐIỀU KHÔNG BAO GIỜ QUÊN (Andy #653 "giữ phần này lại" — nguyên văn Andy)
1. Không claim khi chưa có bằng chứng (V0–V3); không bịa đường dẫn, lệnh, số.
2. ~~Không làm khi việc chưa có trong SRS / FID chưa APPROVED~~ (QĐ 275: không chặn — ghi SRS / FID để theo dõi, thiếu thì báo); mỗi yêu cầu nên truy về một tệp trong `docs/records/source/`.
3. **gold không bao giờ train**. **QĐ 89 (2026-11-02): đây là thử nghiệm — Hydro, LineVue / Kinectrics dùng được; GPT / API ngoài dùng được trên mọi bộ; gộp train được (ghi nguồn); bộ lớp linh động (QĐ 84).**
4. Hỏi Andy trước: commit · push · xoá / di chuyển tệp · gửi ngoài · tiêu tiền. ~~tải > 1 GB · licence · đổi quyết định~~ (QĐ 275: không cần licence; đổi hướng kỹ thuật có bằng chứng → làm + báo Andy).
5. Ghi ngay (hàng đợi, WORKING_ON, việc, quyết định, sai sót) vào PROJECT_STATUS; cuối phiên `end`.
6. **SỔ CÁI `docs/records/Andy_Note/Main reports/SO_CAI_AUTOLINE.md`** — ghi khi có việc chính (QĐ 89: không chặn làm việc / commit; phần dưới là cách ghi cũ, tham khảo) (QĐ 66, Andy #414 / #416, CA-018; AIMS §11d L1): có thay đổi / biến động — QĐ mới · FID APPROVED / DONE · EXP DONE · tư vấn có trả lời · CA · đổi kế hoạch / dữ liệu → **trong chính lượt đó** ghi mục `SC-YYYYMMDD-NN` (+ hình) + chạy `python scripts/progress.py` (khối việc ALN tự sinh Phần A) + dòng việc phát sinh ở ALN-RPT-008 §6.0. **Không chờ cuối phiên, không chờ Andy.** **`Daily Reports.docx` CHỈ sinh khi Andy yêu cầu** (QĐ 66).
   **Máy nhắc (QĐ 275: chỉ cảnh báo, không đỏ, không chặn commit):** `scripts/check_docs.py` → `so_cai_thieu()` (QĐ ≥ 53 · CA ≥ 016 · FID APPROVED / DONE bản hiện hành chưa có trong sổ = vi phạm → test đỏ, hook chặn commit) · `scripts/session_digest.py --line` in **"[Sổ cái THIẾU …]"** ở mỗi tin nhắn khi còn lỗ — thấy dòng này thì ghi sổ trước khi làm việc khác. Test: `tests/test_so_cai_du.py`.

`start` / `note` / `end` → `.claude/commands/`.

## BẪY MÔI TRƯỜNG
Git Bash nuốt `\` trong path Windows và heredoc → PowerShell hoặc script file · `PYTHONIOENCODING=utf-8` khi in tiếng Việt (không dùng `python -I` khi cần biến này) · không có LibreOffice / pandoc: Word COM + python-docx · commit message nhiều dòng: PowerShell 5.1 `Out-File -Encoding utf8` ghi **BOM** → dính vào đầu message (`git commit -F`); ghi bằng tool Write vào scratchpad, hoặc `[IO.File]::WriteAllText(p, t, (New-Object Text.UTF8Encoding $false))`; `git commit -F -` + here-string không chạy.
