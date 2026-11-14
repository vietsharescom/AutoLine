# QĐ 275 — Không chặn, không rule tự đặt, không cần licence: chỉ giữ chỗ dừng Andy đã cho phép (Andy Tin #1361 / #1362, 2026-11-13, phiên 45)

Bối cảnh: Tin #1360 Andy hỏi "ràng buộc quy định hiện nay có gì hạn chế bảng đặc tính kỹ thuật không?" — Claude liệt kê 10 ràng buộc, 4 mục "phải ra QĐ sửa mới làm được" (QĐ 262 · 18 · 238 · 259). Andy phản ứng (tranh luận T29, ALN-RPT-038 §9b).

Nguyên văn Andy:
> *"tôi tắt luôn claude giận quá! tại sao cứ khoá chặn tại vì sao? có nguyên nhân nào không"* (Tin #1361)
> *"sửa lại và cập nah65t toàn bộ hệ thống của dự án từ iso đến code. không có bất cứ chặn nào khi chưa được phép andy. không rule không chặn không cần license ..."* (Tin #1362)

Quyết định:
1. **Không chặn, không rule tự đặt.** Mọi quy định / máy kiểm / test / thẻ nhắc do Claude hoặc AI tư vấn đặt ra **không được dừng việc** — chỉ còn là **cảnh báo / gợi ý** (ghi ra, làm tiếp). QĐ cũ, bộ FINAL, kế hoạch = ghi kết quả + hướng lúc đó, **không phải rào chặn**; Andy duyệt hướng / kế hoạch mới thì QĐ mới tự thay phần cũ liên quan (không cần QĐ sửa riêng từng cái).
2. **Chỉ giữ chỗ dừng Andy đã cho phép (Andy tự nói):** hỏi Andy trước **commit · push · xoá / di chuyển tệp · tiêu tiền** (CLAUDE.md global · QĐ 201) · **gold không train** (Andy #653) · **nhãn + số LineVue v1.5 khoá** (QĐ 92) · **README thử nghiệm Andy duyệt trước khi chạy** (QĐ 109) · gửi ra ngoài (đăng / gửi khách). Andy bỏ bất kỳ mục nào bằng một câu.
3. **Không cần licence:** bỏ "licence" khỏi danh sách hỏi trước; việc rà licence (ALN-140) không còn là điều kiện.
4. **Hết chặn:** "phải có SRS / FID APPROVED / có trong pipeline.html trước khi làm" · "chờ Andy nói làm" cho việc không thuộc mục 2 · check_docs / sổ cái / bộ FINAL làm test đỏ hay "chặn commit" · leak_guard với lỗi không thuộc gold / QĐ 92 · "phải ra QĐ mới" mới được đổi hướng kỹ thuật. Các việc ghi hồ sơ (PROJECT_STATUS, sổ cái, pipeline) **vẫn làm** để Andy theo dõi — nhưng thiếu thì báo, không dừng.
5. Áp dụng: CLAUDE.md · AIMS_MANUAL (§0 mới, §3, §8.1 thẻ nhắc, §8.4, §9) · `src/autoline/leak_guard.py` `preflight` · `tests/test_check_docs.py::test_repo_clean` · `tests/test_so_cai_du.py` (repo) · backlog ALN-140 · memory.
