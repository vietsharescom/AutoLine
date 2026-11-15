# QĐ 322 — M1: Gold là cổng chấm, không là điều kiện bắt đầu · giữ chỗ video Gold ngay lúc nhận ảnh · lưu đồ kiến trúc v1.2 (Andy Tin #1679, 2026-11-15, phiên 50)

Bối cảnh: rà chéo ALN-RPT-047 §3 M1. QĐ 57 (01/11) nói khách mới không vẽ bộ kiểm riêng, cổng good enough chấm trên lô sửa đầu. QĐ 319 / lưu đồ v1.1 lại đặt GOLD v1 ở ô 07 ngay lúc chia data. Andy hỏi GPT (`docs/records/Andy_Note/GPT.md`, sha256 `d52f84f7c2683d03981efc14a8929e7cd0834514d0a03514ccb624e84f5c5c64`). Claude phân tích ở RPT-047 §3a: nhận hướng GPT, sửa 2 chỗ (QĐ 57 không giữ nguyên · phải giữ chỗ video Gold ngay ô 03).

Nguyên văn Andy:
> *"DUYỆT VÀ VẼ LẠI BẢN VẼ KIẾN TRÚC MỚI"* (Tin #1679 — trả lời câu "Andy duyệt hiệu chỉnh M1 này không? … ghi QĐ 322, vẽ lại lưu đồ v1.2 và sửa SRS-CS-002")

Quyết định (đúng 6 điểm RPT-047 §3a):
1. **Hai nhánh tách rõ:** (a) **bắt đầu vận hành** có người xác nhận: **không cần Gold** · (b) **tuyên bố good enough / lên Stage 1**: cần **Gold độc lập** (QĐ 316 mục 2).
2. **Ô 01** bỏ chữ "lô" → "Ảnh mới · khách / loại cáp mới" (lô Stage 1 vào ô 39).
3. **Ô 03** → nhóm theo video · gán vai trò · **giữ chỗ video Gold trước khi ai xem nháp**. Không đủ video độc lập → ghi "Gold: chưa có", không ép đủ 4 tập.
4. **Ô 07** → GOLD v1 trên video đã giữ chỗ · **vẽ khi cần chấm cổng** · vẽ độc lập theo V4 · không train · không là điều kiện bắt đầu.
5. **Ô 35** thêm kết quả **NOT EVALUABLE** (ô 35a): chưa có Gold hợp lệ → không tự PASS, tiếp tục vận hành có người xác nhận, không lên Stage 1.
6. **QĐ 57:** giữ tinh thần "khách mới không phải vẽ để bắt đầu". **Thay** mục 1 (cổng = lô sửa đầu) bằng 2 cổng QĐ 319. **Thay** mục 2 (~10 ảnh chấm điểm mù) bằng Gold V4; với LineVue = `new_inspection_14` (QĐ 295). Nhãn người sửa từ nháp máy = dữ liệu phát triển, **không phải Gold** (ô 26).

Lưu đồ: [KIEN_TRUC_DICH_QD319.png](../Andy_Note/KIEN_TRUC_DICH_QD319.png) **v1.2** (giữ tên tệp; bản v1.1 trong git `b15a19d`). Áp vào: SRS-CS-002 · SOFTWARE_ARCHITECTURE §1 · ALN-RPT-047 §3a.
Không gồm M2–M5 (chờ Andy quyết riêng).

**Bổ sung v1.2a (Andy Tin #1681 "ĐỒNG Ý SỬA CẬP NHẬT", trả lời đề xuất Tin #1680):** ô 07 tách làm hai cho khỏi hiểu là vẽ Gold từ đầu — **ô 07 = "Video giữ chỗ cho Gold · chưa vẽ"** (khối 0) · **ô 28a = "[J1-2] Vẽ GOLD v1"** trong khối Good enough, sau ô 28 đóng băng; đường 07 → 28a → 29. Không đổi nội dung QĐ.
