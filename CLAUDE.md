# CLAUDE.md — AutoLine (ALN)
# Con trỏ cho Claude đọc mỗi phiên. KHÔNG chứa quy định riêng — mọi quy định ở docs/iso/AIMS_MANUAL.md (nguồn duy nhất).
# ============================================================================

## ✅ BÀN GIAO XONG (QĐ 174, 2026-10-29) — phiên AutoLine tự làm
QĐ 173 dưới **hết hiệu lực** từ QĐ 174 (Andy: "ok. làm theo kế hạoch và bàn giao cho autoline tự làm."): phiên Claude ở `D:\AutoLine` **được sửa / làm như bình thường**; việc tiếp ở PROJECT_STATUS WORKING_ON. [Nguồn](docs/records/source/20261029_andy_qd174_ban_giao_autoline_tu_lam.md)
~~Tới khi Andy tuyên bố **bàn giao hoàn thiện**, **chỉ phiên Claude ở `D:\LineVue_Label` được sửa tệp trong `D:\AutoLine`** (Andy: "tôi yêu cầu claude linevue là người sửa duy nhất cho đến khi hoàn thiện bàn giao cho autoline"). Phiên Claude mở ở `D:\AutoLine`: **chỉ đọc** — không sửa, không tạo, không commit; việc Andy giao → trả lời Andy rằng việc sửa do phiên LVL làm. ~~ Nhật ký các lần phiên LVL sửa: `D:\LineVue_Label\docs\records\reports\LVL-RPT-041_20261028_BAN_GIAO_LVL_SANG_AUTOLINE\NHAT_KY_LVL_SUA_AUTOLINE_20261029.md`. [Nguồn QĐ 173](docs/records/source/20261029_andy_qd173_lvl_nguoi_sua_duy_nhat_autoline.md)

## DỰ ÁN
Owner: Andy Phan (Viet) | Maple Leaf Group, Canada | tiếng Việt mặc định (tài liệu gửi khách: tiếng Anh).
AutoLine = **pipeline tự gán nhãn lỗi dây cáp điện cao thế** theo đề bài 3 slide James (cold start → Stage 1 → Stage 2, gold không bao giờ train). Dự án đầu `project_id: autoline` = dữ liệu khách LineVue, **chuẩn nhãn = chuyên gia Hydro-Québec** (7 lớp, không có `other` — QĐ 18). Làm mới thay LineVue_Label (LVL, đóng băng 2026-10-28) — chép code chọn lọc theo giai đoạn (QĐ 170). Chi tiết: docs/iso/SRS.md.
**MỌI YÊU CẦU / THIẾT KẾ CHỈ DỰA VÀO `docs/records/source/`** (3 slide James + lời Andy nguyên văn); LVL và `D:\Auto_Label` không phải nguồn yêu cầu.

## ĐỌC GÌ
```
docs/records/consultations/ALN-CONS-028_20261101_CONSULTATION_REPORT_TONG_HOP_TU_VAN_ANDY_DUYET.md   **FINAL (QĐ 59) — TỆP PHẢI DỰA THEO ĐỂ LÀM VIỆC: bảng F01–F32 §4, thứ tự F28; đổi dòng nào → QĐ mới**
PROJECT_STATUS.md                 ĐẦU MỖI PHIÊN — WORKING_ON, hàng đợi, việc tiếp, việc mở, quyết định
docs/records/Andy_Note/Main reports/pipeline.html   KẾ HOẠCH BẮT BUỘC BÁM (AIMS §14.0 L8): lưu đồ James J01–J21 → 12 bước → FID / EXP; ô ĐANG LÀM
docs/records/consultations/ALN-CONS-028_20261101_CONSULTATION_REPORT_TONG_HOP_TU_VAN_ANDY_DUYET.md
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

## 5 ĐIỀU KHÔNG BAO GIỜ QUÊN (tóm tắt AIMS_MANUAL §8 — bản đầy đủ ở đó)
1. Không claim khi chưa có bằng chứng (V0–V3); không bịa đường dẫn, lệnh, số.
2. Không làm khi việc chưa có trong SRS / FID chưa APPROVED; mỗi yêu cầu truy về một tệp trong `docs/records/source/`.
3. Chỉ ghi trong `D:\AutoLine`; **`D:\LineVue_Label` + `D:\Auto_Label` CHỈ ĐỌC** (hook chặn); không secrets; dữ liệu khách ngoài git; **gộp dữ liệu để train chỉ khi đủ điều kiện SRS-DATA-013** (QĐ 4 — quyền đọc ≠ quyền train; gold không bao giờ train); lớp = 7 nhãn gốc chuyên gia Hydro, không có lớp `other` (QĐ 18, thay QĐ 2); GPT chỉ dữ liệu công khai (ngoại lệ LineVue QĐ 171).
4. Hỏi Andy trước: commit · push · xoá / di chuyển tệp · gửi ngoài · tải > 1 GB · tiêu tiền · licence · đổi quyết định.
5. Ghi ngay (hàng đợi, WORKING_ON, việc, quyết định, sai sót) vào PROJECT_STATUS; cuối phiên `end`.
6. **SỔ CÁI `docs/records/Andy_Note/Main reports/SO_CAI_AUTOLINE.md` BẮT BUỘC CẬP NHẬT LIÊN TỤC, CÙNG LƯỢT** (QĐ 66, Andy #414 / #416, CA-018; AIMS §11d L1): có thay đổi / biến động — QĐ mới · FID APPROVED / DONE · EXP DONE · tư vấn có trả lời · CA · đổi kế hoạch / dữ liệu → **trong chính lượt đó** ghi mục `SC-YYYYMMDD-NN` (+ hình) + chạy `python scripts/progress.py` (khối việc ALN tự sinh Phần A) + dòng việc phát sinh ở ALN-RPT-008 §6.0. **Không chờ cuối phiên, không chờ Andy.** **`Daily Reports.docx` CHỈ sinh khi Andy yêu cầu** (QĐ 66).
   **Máy chặn:** `scripts/check_docs.py` → `so_cai_thieu()` (QĐ ≥ 53 · CA ≥ 016 · FID APPROVED / DONE bản hiện hành chưa có trong sổ = vi phạm → test đỏ, hook chặn commit) · `scripts/session_digest.py --line` in **"[Sổ cái THIẾU …]"** ở mỗi tin nhắn khi còn lỗ — thấy dòng này thì ghi sổ trước khi làm việc khác. Test: `tests/test_so_cai_du.py`.

`start` / `note` / `end` → `.claude/commands/`.

## BẪY MÔI TRƯỜNG
Git Bash nuốt `\` trong path Windows và heredoc → PowerShell hoặc script file · `PYTHONIOENCODING=utf-8` khi in tiếng Việt (không dùng `python -I` khi cần biến này) · không có LibreOffice / pandoc: Word COM + python-docx · commit message nhiều dòng: PowerShell 5.1 `Out-File -Encoding utf8` ghi **BOM** → dính vào đầu message (`git commit -F`); ghi bằng tool Write vào scratchpad, hoặc `[IO.File]::WriteAllText(p, t, (New-Object Text.UTF8Encoding $false))`; `git commit -F -` + here-string không chạy.
