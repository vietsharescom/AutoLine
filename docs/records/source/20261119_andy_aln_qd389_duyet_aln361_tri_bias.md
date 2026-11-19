# QĐ 389 — Duyệt ALN-361: điều trị bias tầng chỉ dẫn (Andy Tin #2546, 2026-11-19, phiên 65)

Bối cảnh: Tin #2408 (phiên 63) Claude kiểm hệ thống chỉ dẫn → bias "thiên về kiểm chứng" (CA-056) đến từ tầng chỉ dẫn (5 memory viết cho PILOT, cảnh báo cũ của check_docs nhấn chìm cảnh báo mới, máy nhắc) → đề xuất ALN-361, chờ Andy. Phiên 65 (Tin #2542–#2545) Andy hỏi bias hôm qua, các biện pháp đã có → Claude báo ALN-361 vẫn chờ.

Nguyên văn Andy:
> *"ALN-361 duyệt"* (Tin #2546)

## Quyết định (đúng phạm vi ALN-361, không hơn — CA-034)
1. 5 memory hướng "kiểm chứng trước" chỉ áp **PILOT / thử nghiệm mới**; OPERATE / IMPROVE / phân tích lại / lô vận hành không áp: `readme-exp-chi-approved-khi-andy-duyet` · `trao-doi-khong-phai-quyet-dinh` (phần đề xuất EXP) · `khep-buoc-qd100` · `cap-nhat-rpt046-truoc-khi-lam` · `autoline-final-set-qd93` (thành lịch sử).
2. `check_docs` đóng băng vi phạm cũ làm **mức nền** (`configs/check_docs_nen.json`, 5.984 mục — chỉ vi phạm không dính tệp đổi / tạo từ commit `8dddcfd`); chỉ trả lỗi khi có vi phạm MỚI.
3. Hook sinh tài liệu chỉ chạy khi nguồn đổi — **đo thật: đã đạt sẵn** (word / lưu đồ / Sổ so thời gian sửa, mỗi hook 0,05–0,13 s) → không sửa code.

Không thuộc QĐ này: RPT-056 (kiến trúc quản trị — chờ duyệt riêng) · bỏ cho phép sẵn `git commit*`.
