# ALN-CONS-015 — Phiếu yêu cầu tư vấn: kế hoạch benchmark tốc độ + VRAM Qwen3-VL trên GPU 6 GB
ID: ALN-CONS-015 | Version: v0.1 | Status: DRAFT | Date: 2026-10-30
Loại: PHIẾU YÊU CẦU
Liên quan: ALN-EXP-003 v0.1 DRAFT · SRS-P1-005 · ALN-050 · QĐ 29, 36
Nguồn được hỏi: GPT · Grok · Copilot (Andy gửi) — nguyên văn ở `ALN-CONS-015/` (không sửa)
Dự án: AutoLine (project_id: autoline)

<!-- Andy Tin #431: "viết cons request experiments/ALN-EXP-003_20261030_BENCHMARK_QWEN/README.md".
     Chỉ dán §1. §1 không có ảnh, không có số riêng của khách; LineVue chỉ mô tả mức chung (L3).
     Số trong §1: GPU + thư viện V0 trong phiên 2026-10-30; 51 s là số LVL chưa đọc lại, ghi rõ trong phiếu. -->

## 1. Phiếu yêu cầu tư vấn (dán nguyên phần này cho AI / dev)
Ai soạn: Claude AutoLine, theo yêu cầu của Andy: "viết cons request experiments/ALN-EXP-003_20261030_BENCHMARK_QWEN/README.md"

### 1.1 Mục đích — chúng tôi muốn gì
Chúng tôi xây **AutoLine**, pipeline tự gán nhãn lỗi trên ảnh dây cáp điện cao thế: mô hình ngôn ngữ thị giác (VLM) tìm vùng lỗi, SAM 3 vẽ mask, người sửa lại. Mô hình VLM chạy local là baseline chính.

Bước này chỉ cần trả lời: **trên máy thật, Qwen3-VL bản 2B và 4B có chạy được không, mỗi ảnh mất bao lâu, chiếm bao nhiêu VRAM?** Kết quả dùng để chọn model + cỡ ảnh cho thí nghiệm kế tiếp, và ước thời gian chạy toàn bộ dữ liệu.

Thí nghiệm này **không** đo độ chính xác.

### 1.2 Hiện trạng — đã có gì
**Máy:** NVIDIA RTX 2060, **6.144 MiB VRAM**. Lúc kiểm đang có 1.557 MiB bị tiến trình khác chiếm, nên trống khoảng 4,5 GB. PyTorch 2.13 có CUDA, transformers 5.14. Windows 11.

**Model:** `Qwen3-VL-2B-Instruct` và `Qwen3-VL-4B-Instruct` nằm sẵn trong cache Hugging Face. Chưa kiểm nạp được hay không.

**Dữ liệu:**
- Hydro (CableInspect-AD, công khai, CC BY-NC-SA): 4.798 khung PNG 1920 × 1080, phông xanh, cáp ngang.
- LineVue (dữ liệu khách, chỉ mô tả): ảnh hiện trường, cáp dọc, nền thay đổi.
- Có các video gold bị cách ly, không dùng ở bước này.

**Số cũ:** một dự án trước của chúng tôi ghi Qwen 4B khoảng 51 giây / lượt. Số này chưa được đọc lại, không rõ điều kiện, chỉ để tham khảo.

**Thuật ngữ:** "OOM" = hết bộ nhớ GPU. "Gold" = bộ nhãn chuẩn chỉ để chấm, không được đụng.

### 1.3 Vấn đề — đang phân vân gì, cần tư vấn gì
- **Điều chưa chắc:** 4,5 GB có đủ cho 4B không · đo VRAM bằng bộ đếm nào cho đúng · thời gian phụ thuộc số token sinh ra, nên một prompt cố định có đại diện không · 40 ảnh có đủ không · có nên đo thêm các cách giảm VRAM không.
- **Cần tư vấn:** thiết kế phép đo có đúng và đủ để ra quyết định không.
- **Ngoài phạm vi:** độ chính xác của model · thay model khác ngoài Qwen · mua GPU · chia dữ liệu · cách che nền ảnh.

### 1.4 Hướng chúng tôi đề xuất + chỗ cần chi tiết hơn
| Phương án | Mô tả | Ưu | Nhược |
|---|---|---|---|
| A | 2B, 4B × cạnh dài 1024, 1536; dtype mặc định; chạy từng ảnh | Đơn giản, dưới 1 giờ | Có thể OOM ở 4B; chưa biết cách giảm VRAM |
| B | A + lượng tử hoá 4-bit / 8-bit | Có thể cứu 4B | Thêm thư viện; đổi model nên độ chính xác sau này phải đo lại |
| C | A + cắt ảnh thành ô | Giống cách chạy thật hơn | Số ảnh tăng; chưa chốt cách cắt |

Đang nghiêng về: **A**, vì câu hỏi chỉ là chạy được không và nhanh bao nhiêu; có OOM mới tính tiếp.
Cần người tư vấn làm rõ: nên thêm B hoặc C ngay không, và thông số nào dễ làm số đo sai nhất.

### 1.5 Kế hoạch thử nghiệm đề xuất — nhờ tư vấn kế hoạch này
- **Mục tiêu:** giây / ảnh và VRAM đỉnh của từng điều kiện.
- **Phương án so:** 2B, 4B × 1024, 1536 = 4 điều kiện.
- **Dữ liệu:** 20 ảnh Hydro + 20 ảnh LineVue chọn bằng seed, loại video gold. Câu trả lời model **không lưu**.
- **Cách chạy:** một prompt trung tính cố định, không nêu tên lớp lỗi; `max_new_tokens` cố định; bỏ 3 ảnh đầu khỏi thống kê.
- **Đo:** thời gian nạp model · giây / ảnh trung vị + p95 · `torch.cuda.max_memory_allocated` + `max_memory_reserved` · OOM.
- **Tiêu chí (chốt trước khi chạy):** B1 có ít nhất 1 điều kiện chạy đủ 40 ảnh; OOM ở điều kiện khác được ghi nhận, không phải lỗi · B2 mỗi điều kiện chạy đủ có p50, p95, VRAM. Không có ngưỡng tốc độ.
- **Việc tiếp theo kết quả:** chạy được → chọn điều kiện nhanh nhất đủ cỡ ảnh · 4B OOM mọi cỡ → dùng 2B · cả hai OOM → giải phóng VRAM, chạy lại, rồi tính phương án khác.
- **Kiểm tra:** thử khô 3 ảnh với 2B; ghi kết quả sau mỗi điều kiện.
- **Chi phí:** dưới 1 giờ GPU (ước, chưa đo).

### 1.6 Câu hỏi + khuôn trả lời
- Q1: Đo VRAM đỉnh bằng `max_memory_allocated`, `max_memory_reserved` hay `nvidia-smi`? Số nào dùng để quyết định "chạy được"?
- Q2: Thời gian chủ yếu phụ thuộc gì (cỡ ảnh, token ra, cách nạp)? Nên cố định `max_new_tokens` ở đâu, hay báo thêm giây / token?
- Q3: Prompt nên là câu hỏi ngắn hay giống hệt yêu cầu tìm vùng lỗi chạy thật, để số thời gian dùng được?
- Q4: 40 ảnh, bỏ 3 ảnh đầu có đủ cho p95 không? Có cần lặp lại, đo nhiệt độ hoặc giảm xung GPU không?
- Q5: Với 4,5 GB trống, 4B có khả thi không? Nên thử trước dtype, `attn_implementation`, giới hạn số điểm ảnh, hay lượng tử hoá?
- Q6: Có nên đo thêm cắt ô (phương án C) ngay bây giờ không?
- Q7: Cỡ 1024 và 1536 có hợp lý với vết nhỏ trên ảnh 1920 × 1080 không?
- Q8: Kế hoạch 1.5 còn thiếu / sai gì? Bạn sẽ làm khác thế nào?

**Trả lời theo khuôn, mỗi Q:** Quan điểm · Lý do · Nguồn (link, trang) · Độ tin cậy (cao / vừa / thấp). **Bắt buộc:** chỉ ra chỗ chúng tôi có thể đang sai. Không chắc thì nói không chắc; không bịa nguồn.

## 2. Đã gửi cho ai · trả lời ở đâu
| Gửi cho | Ngày | Báo cáo tổng hợp trả lời (ALN-CONS-…, mẫu CONS_TONG_HOP_TEMPLATE.md) |
|---|---|---|
| Copilot, Grok, GPT | 2026-10-30 | [ALN-CONS-016](ALN-CONS-016_20261030_CONSULTATION_REPORT_BENCHMARK_QWEN.md) v0.2 |

## 3. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.1 | 2026-10-30 | Soạn phiếu (Andy Tin #431) |
