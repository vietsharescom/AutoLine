Nếu nhìn tất cả kết quả hiện nay, vấn đề lớn nhất của AutoLine không còn là Recall, mà là:

Plain Text
Recall đã lên được:
0.56 (Hydro1)
0.72 (U2)
 
nhưng
 
Precision chỉ:
0.23–0.28

Nghĩa là:

Plain Text
100 box đề xuất
 
22–28 box đúng
 
72–78 box sai

Người gán nhãn sẽ phải xóa rất nhiều box.

Precision thấp đến từ đâu?

Từ các báo cáo của bạn, có 3 nguồn FP khác nhau.

1. GPT báo quá rộng

EXP-019 / EXP-027 cho thấy GPT:

bắt được vùng lỗi,
nhưng thêm nhiều vùng nghi ngờ không phải lỗi,
đặc biệt trên ảnh sạch.

Đây là nguồn FP số 1.

2. RF-DETR phát hiện nhiều box quanh cùng một lỗi

Từ các hình và mô tả:

Plain Text
1 defect
 
↓
 
3–5 box nhỏ
 

Điều này làm:

Plain Text
Recall tăng
 
Precision giảm
3. U2 (GPT + RF)

Đang bị:

Plain Text
Union

nên:

Plain Text
TP cộng chậm
 
FP cộng rất nhanh

Đó là lý do:

Plain Text
R tâm = 0.722
 
nhưng
 
P = 0.237
 
Giải pháp nào đáng thử nhất?
P0 — Đưa vào E3 ngay

Tôi không tối ưu model tiếp.

Tôi đo:

Plain Text
KEEP
DELETE
ADD
EDIT

trong E3.

Lý do:

Có thể Precision 0.25 nhưng:

Plain Text
DELETE chỉ 10%

thì vẫn dùng được.

P1 — Giảm Top K

Hiện:

Plain Text
Top10

Tôi sẽ thử:

Plain Text
Top5
Top7
Top10

offline.

Kỳ vọng:

Plain Text
Recall giảm rất ít
 
Precision tăng nhiều

Đây là thử nghiệm rẻ nhất.

P2 — NMS / IoMin mạnh hơn

Hiện:

Plain Text
IoMin = 0.5
 

Tôi sẽ thử:

Plain Text
0.6
0.7

để giảm:

Plain Text
1 lỗi → nhiều box
P3 — Image-level Gate

EXP-024 đã chứng minh:

Plain Text
RF gate

xóa được box GPT trên ảnh sạch.

Nhưng cách hiện tại hơi thô.

Tôi sẽ dùng:

Plain Text
RF score thấp
+
GPT chỉ có 1–2 box yếu

mới chặn ảnh.

Không chặn cứng mọi box GPT.

P4 — Chuyển từ Union sang Cascade

Hiện:

Plain Text
GPT ∪ RF

(Union)

gây nhiều FP.

Tôi sẽ thử:

Plain Text
RF phát hiện
 
↓
 
GPT xác minh
 

hoặc:

Plain Text
GPT phát hiện
 
↓
 
RF xác minh

Chỉ giữ box được hai nguồn đồng ý.

Precision thường tăng mạnh, Recall giảm.

P5 — Class-aware Proposal

Hiện:

Plain Text
Hydro1

là model 1 lớp.

Tôi sẽ giữ:

Plain Text
Hydro1

để detect.

Sau đó:

Plain Text
Hydro7

chỉ hỗ trợ:

Plain Text
xếp hạng class

Không để Hydro7 tham gia detect.

Điều này thường tốt cho Precision.

Có nên làm EXP mới không?

Tôi sẽ ưu tiên:

Plain Text
1. E3
2. TopK experiment
3. IoMin experiment

trước:

Plain Text
L-d
H-b
Các thử nghiệm lớn
Điều tôi nghĩ các anh đang bỏ sót

Hiện mọi người đang nói:

Plain Text
P thấp

nhưng chưa biết:

Plain Text
P thấp đó có thật sự làm tăng giờ người không.

Có những hệ thống:

Plain Text
P = 0.20

vẫn giúp rất nhiều nếu:

Plain Text
Recall đủ cao

và:

Plain Text
DELETE rất nhanh.
Khuyến nghị cuối

Nếu mục tiêu là:

Plain Text
đưa AutoLine sang Stage 1 nhanh nhất

thì tôi sẽ:

✅ Chấp nhận kết quả J05 = YES.

✅ Đi E3 ngay.

✅ Chưa tối ưu detector lớn.

✅ Chỉ chạy thêm một thử nghiệm nhỏ:

Plain Text
Top5 / Top7 / Top10

để xem có thể nâng Precision mà không làm mất Recall hay không.

Hiện tại, E3 quan trọng hơn mọi tối ưu model tiếp theo, vì E3 mới trả lời được câu hỏi duy nhất mà Kinectrics quan tâm:

"Nguồn nháp này có làm người gán nhãn nhanh hơn không?"