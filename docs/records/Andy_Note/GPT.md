Tôi sẽ triển khai bằng Python, theo đúng ALN-FID-013 v1.2 (QĐ 115), với nguyên tắc fail-closed: vi phạm hoặc thiếu bằng chứng đều từ chối chạy.

Tôi đã đọc FID-013. Phạm vi code cần có không chỉ là một hàm kiểm tra đơn lẻ, mà gồm bộ chặn, bằng chứng, nối vào pipeline và test canary.
1. Các tệp cần triển khai
Tệp	Chức năng
src/autoline/leak_guard.py	Bộ máy kiểm tra trung tâm, LeakGuardError, preflight(), các hàm LG-1…LG-7
configs/gold_registry.yaml	Registry ảnh/video gold, SHA và cụm ảnh bị khóa
configs/guard_points.yaml	Khai báo mọi điểm vào bắt buộc qua guard
tests/test_leak_guard.py	Canary riêng cho từng luật R16–R40
tests/test_guard_wiring.py	Kiểm tra guard được gọi trước train, VLM, score, import…
scripts/check_docs.py	Chặn tài liệu Stage 0 thiếu giới hạn gold E3
scripts/e3_khung_gan.py	Báo cáo khoảng cách khung giữa E3 và tập train

2. Những điều kiện tôi sẽ code cứng
- Không có --skip-guard hoặc --force trong luồng chính thức.
- Không tìm thấy manifest, SHA, provenance hoặc lineage cần thiết → INCONCLUSIVE và dừng.
- Không có guard_report.json PASS khớp SHA đầu vào → từ chối official_compare.
- Model có provenance CONTAMINATED hoặc UNKNOWN_PROVENANCE → từ chối chấm gold.
- Ảnh gold, crop, resize, augment hoặc ảnh thuộc cụm bị khóa lọt vào train → từ chối.
- Mọi lời gọi .train() phải đi sau check_train_dir().
- Mọi lời gọi VLM có anchor phải qua LG-6.
- Canary phải kiểm tra đúng mã lỗi, không chỉ kiểm tra rằng chương trình có phát sinh exception.
- Chỉ ghi ENFORCED khi đủ 6 điều kiện trong §3.10; có code nhưng chưa nối dây chỉ được ghi IMPLEMENTED_UNWIRED.
Đặc biệt, tôi sẽ giữ nguyên quyết định QĐ 114: khóa toàn bộ cụm khung chứa ảnh E3, không chỉ khóa riêng 20 ảnh E3. Đồng thời kiểm tra cả 4 script train LineVue đã nêu trong FID-013.
3. Cần source code thật để nối dây chính xác
Hiện các tệp tôi đọc được là tài liệu FID/README và báo cáo; chưa có thư mục src/autoline/, configs/, tests/ và các script train thật. Nếu tự viết lại theo một schema manifest giả định, code có thể chạy nhưng không thực thi đúng FID-013.

Bạn tải lên ZIP source AutoLine hiện tại (gồm src/, configs/, tests/, scripts/, experiments/ và các file cấu hình liên quan). Tôi sẽ sửa trực tiếp theo cấu trúc hiện có, bổ sung test, chạy test và báo rõ từng LG là IMPLEMENTED_UNWIRED hay ENFORCED — không tuyên bố đã chặn rò chỉ vì code đã được viết.