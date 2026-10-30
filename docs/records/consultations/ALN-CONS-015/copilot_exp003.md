Tổng quan

Đây là một benchmark tốc độ + VRAM, không phải benchmark chất lượng. Tôi đánh giá kế hoạch hiện tại khoảng 8.5/10. Hướng A là đúng làm trước, nhưng có 3 chỗ cần chỉnh để tránh đo xong mà vẫn không trả lời được câu hỏi triển khai.

Q1. Đo VRAM bằng gì?
Quan điểm

Đo cả 3:

Plain Text
torch.cuda.max_memory_allocated()
torch.cuda.max_memory_reserved()
nvidia-smi

Nhưng quyết định "chạy được" nên dựa vào:

Plain Text
max_memory_reserved
Lý do
allocated
Plain Text
allocated

là bộ nhớ tensor thực sự đang dùng.

reserved
Plain Text
reserved

là bộ nhớ PyTorch đã giữ lại.

OOM thường liên quan tới:

Plain Text
reserved

chứ không phải allocated.

nvidia-smi

Dùng để:

Plain Text
kiểm tra chéo

và ghi vào báo cáo.

Báo cáo

Tôi sẽ ghi:

Plain Text
VRAM_allocated_peak
VRAM_reserved_peak
GPU_total_used (nvidia-smi)
 
Độ tin cậy

Cao.

Q2. Thời gian phụ thuộc gì?
Quan điểm

Thứ tự ảnh hưởng thường là:

Plain Text
1. Image tokens (kích thước ảnh)
2. max_new_tokens
3. Model size
4. Attention implementation
Lý do

Với Qwen-VL:

Plain Text
1024
↓
1536

số visual tokens tăng rất mạnh.

Thường ảnh hưởng lớn hơn việc tăng:

Plain Text
20 → 60 output tokens
Đề xuất

Giữ cố định:

Plain Text
max_new_tokens = 64

hoặc:

Plain Text
max_new_tokens = 128

cho toàn EXP.

Thêm:

Plain Text
tokens/sec

vào log.

Độ tin cậy

Cao.

Q3. Prompt nên thế nào?
Quan điểm

Dùng prompt gần với use-case thật.

Không dùng:

Plain Text
Describe image.

Không dùng:

Plain Text
What do you see?
Đề xuất

Kiểu:

Plain Text
Inspect the cable image and describe any visible defects.
 

hoặc prompt mà EXP-004 sau này sẽ dùng.

Vì sao

Bạn đang benchmark:

Plain Text
deployment runtime

không phải benchmark model thuần.

Prompt càng giống thực tế:

Plain Text
time estimate

càng có giá trị.

Độ tin cậy

Cao.

Q4. 40 ảnh có đủ không?
Quan điểm

Đủ cho:

Plain Text
p50

Không đủ khỏe cho:

Plain Text
p95
Đề xuất

Giữ:

Plain Text
40 ảnh

nhưng:

Plain Text
lặp lại 2 lần

mỗi điều kiện.

Ví dụ:

Plain Text
2B-1024
run1
run2

Sau đó lấy:

Plain Text
median của 2 lượt
Không cần
Plain Text
đo nhiệt độ
underclock GPU

ở giai đoạn này.

Độ tin cậy

Vừa-cao.

Q5. Với 4.5 GB trống, 4B có khả thi?
Quan điểm
2B
Plain Text
Khả thi cao.
4B
Plain Text
Khả thi thấp ở FP16 đầy đủ.

Đặc biệt:

Plain Text
1536

rất dễ OOM.

Sai lầm dễ mắc

Hiện kế hoạch giả định:

Plain Text
4B @1024
4B @1536

Tôi nghĩ nên thêm:

Plain Text
4B @768

để biết:

Plain Text
4B thật sự không chạy

hay chỉ:

Plain Text
4B ảnh quá lớn.
Tôi KHÔNG thêm quantization ngay

A trước.

Nếu:

Plain Text
4B OOM

mới mở:

Plain Text
B (4-bit)
Độ tin cậy

Vừa.

Q6. Có nên đo tiled inference (phương án C)?
Quan điểm

Không.

Chưa phải lúc.

Vì sao

EXP này chỉ trả lời:

Plain Text
Model có chạy được không?

Tile sẽ thêm:

Plain Text
preprocessing
stitching
proposal fusion

và làm benchmark phức tạp.

Thứ tự đúng
Plain Text
A
↓
nếu cần
B
↓
sau này mới
C
Độ tin cậy

Cao.

Q7. 1024 và 1536 có hợp lý không?
Quan điểm

Có.

Nhưng nên thêm:

Plain Text
768

cho 4B.

Lý do

Bạn đang trả lời:

Plain Text
RTX2060 6GB có chạy được không?

Nếu:

Plain Text
4B@1024 OOM
4B@1536 OOM

thì không biết:

Plain Text
4B thật sự vô vọng

hay:

Plain Text
ảnh quá lớn.

Thêm:

Plain Text
768

sẽ giải quyết ngay câu hỏi đó.

Độ tin cậy

Cao.

Q8. Kế hoạch còn thiếu gì?
Thiếu 1

Thêm:

Plain Text
Cold load time

riêng.

Ví dụ:

Plain Text
Load model = 41 s
 
Inference p50 = 8 s

Hai số rất khác nhau.

Thiếu 2

Ghi:

Plain Text
effective images/sec

để ước lượng toàn bộ dataset.

Ví dụ:

Plain Text
0.12 images/sec

dễ dùng hơn:

Plain Text
8.3 s/image
Thiếu 3

Log:

Plain Text
CUDA OOM traceback

nếu xảy ra.

Sau này rất hữu ích.

Phần tôi nghĩ nhóm có thể đang sai
Sai số 1

Ước lượng:

Plain Text
<1 giờ GPU

có thể lạc quan.

Nếu 4B thật sự giống số:

Plain Text
51 s/image

cũ thì:

Plain Text
40 ảnh
≈ 34 phút
 
× 4 điều kiện
≈ hơn 2 giờ
Sai số 2

Giả định:

Plain Text
1536

là kích thước lớn nhất cần thử.

Tôi nghĩ:

Plain Text
768

quan trọng hơn 1536 trong việc trả lời:

Plain Text
4B có khả thi không?
Kết luận cuối

Tôi sẽ điều chỉnh kế hoạch thành:

Plain Text
2B:
1024
1536
 
4B:
768
1024
1536
 
Metrics:
load time
p50 latency
p95 latency
allocated peak
reserved peak
nvidia-smi peak
tokens/sec

Và chỉ sau khi chứng minh:

Plain Text
4B OOM

mới mở nhánh:

Plain Text
4-bit quantization

Tôi vẫn chọn Phương án A trước, nhưng thêm 4B @ 768 để tránh kết luận sai rằng "4B không chạy được" trong khi thực tế chỉ là kích thước ảnh quá lớn.