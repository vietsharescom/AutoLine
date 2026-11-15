# QĐ 319 — Duyệt kiến trúc đích AutoLine (lưu đồ v1.0) · GPT Discovery: cold start luôn chạy (Andy Tin #1648 / #1650, 2026-11-14, phiên 49)

Bối cảnh: Phiên 49, Tin #1638–#1649. Claude và GPT (docs/records/Andy_Note/GPT.md) phản biện qua lại các lưu đồ mermaid 4 → 5 → 6 → 7 / final. Bản final được sửa thêm 7 chỗ: 3 chỗ ở #1647.2, GPT Discovery ở #1648, 4 điểm Andy dán ở #1649. Kết quả là [KIEN_TRUC_MOI_20261114.html](../Andy_Note/KIEN_TRUC_MOI_20261114.html) v0.4, vẽ lại thành v1.0.

Nguyên văn Andy:
> *"đồng ý i: ở cold start thì luôn chạy. vậy duyệt lưu đồ cuối chưa"* (Tin #1648)
> *"duyệt và vẽ lại theo kiều này mermaid-diagram final.png"* (Tin #1650)

Quyết định (duyệt **kiến trúc đích**, không duyệt chạy):
1. **Chia tập theo video ngay đầu**, trước khi ai xem nháp: DEV · CALIBRATION · GOLD v1 (vẽ độc lập theo V4, không train) · TẬP ĐO CÔNG (video chưa ai xem hoặc người đo khác; Kinectrics, QĐ 119).
2. **Tìm candidate: mọi nguồn đều chạy** (RF-DETR 1 lớp giữ hết box · pixel candidate · GPT Discovery). Profile cáp / miền chỉ chỉnh mức tin / ngưỡng / cờ, **không tắt nguồn**. Candidate Store lưu id, nguồn, lineage; không xoá box vì điểm thấp.
3. **GPT Discovery: cold start luôn chạy. Stage 1 chỉ chạy khi OOD / audit**, cho tới khi thử nghiệm Discovery đo được recall tăng. GPT Discovery + GPT gọi lớp = cùng nguồn = 1 bằng chứng.
4. **Cổng VLM (QĐ 318):** GPT nay, Qwen sau. Mặc định cấu hình A (ảnh sạch). B (ảnh + overlay + Feature Card) chỉ thay A khi A/B chứng minh tốt hơn. A/B là thử nghiệm, không phải 2 phiếu.
5. **Đặc tính kỹ thuật:** đo trên box / `pixel_lech_nen`. Mặc định DESCRIPTIVE_ONLY. Chỉ đặc tính VALIDATED theo lớp × miền × cáp mới được phản đối kết luận VLM. Áp vào DEV / lô mới (chính) · CALIBRATION (chỉnh ngưỡng) · data train (kiểm nhãn, không tự xoá). Không dùng trên Gold khi vẽ.
6. **Decision Policy → PREFILL theo từng lớp** (L1 → L2 → L3, QĐ 119). Lớp chưa qua cổng thì REVIEW, tên GPT chỉ là gợi ý. Các trạng thái khác: CONFLICT_REVIEW · UNCERTAIN_REVIEW · NO_OPINION. Người L1 xác nhận / sửa / vẽ thêm, có log giây.
7. **SAM 3 tuỳ chọn, chạy sau L1**, dùng cho kiểm nhãn train. Không đo trên mask SAM thô.
8. **Good enough = 2 cổng riêng, phải đạt cả 2:** chất lượng (hệ thống đóng băng chạy trên Gold) và công người (trên tập đo công). FAIL → quay lại DEV, không sửa Gold v1. INCONCLUSIVE → tạo **Gold v2 mới** từ video độc lập, Gold v1 giữ nguyên.
9. **Stage 2 phê duyệt riêng** (ALN-322 + README, QĐ 109). Validation Stage 2 tách từ nhãn L1 theo video. Vòng retrain chỉ nhìn Validation. Gold chỉ dùng khi cấu hình đã đóng băng, theo kế hoạch đã duyệt, và ghi lại mỗi lần dùng.
10. **Chưa duyệt chạy:** các thử nghiệm Discovery · VLM A/B · giá trị vận hành · Stage 2 đều cần README riêng (ngân sách, tiêu chí) được Andy duyệt.

Thay đổi so với 3 slide James: VLM không còn là bộ tìm chính (RF + pixel tìm, GPT tìm phụ) · thêm tầng đặc tính · SAM 3 tuỳ chọn · gold độc lập + tập đo công · cổng có công người · 5 trạng thái thay YES / NO.
