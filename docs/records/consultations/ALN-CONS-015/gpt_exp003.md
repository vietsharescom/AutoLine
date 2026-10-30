ALN-CONS-015 — Đánh giá chuyên sâu kế hoạch benchmark Qwen3-VL trên RTX 2060 6 GB
Có thể triển khai
 Cần sửa thiết kế trước khi chạy chính thức

Kết luận điều hành
Tôi đồng ý chọn phương án A làm benchmark vòng đầu, nhưng không đồng ý giữ nguyên toàn bộ kế hoạch 1.5. Có một số điểm có thể làm kết quả sai lệch đáng kể:
1. 4,5 GB VRAM trống không đồng nghĩa Qwen3-VL-4B chắc chắn OOM. Nhưng cũng không nên mặc định 4B sẽ nạp được chỉ vì trọng số model có vẻ vừa. Cần đo toàn bộ peak memory trong lúc prefill và generate, không chỉ lúc load.
2. max_memory_allocated không đại diện toàn bộ VRAM mà tiến trình chiếm; max_memory_reserved cũng không phải tổng VRAM của GPU. Phải ghi cả số đo PyTorch và số đo ở cấp thiết bị.
3. 40 ảnh không đủ để đưa ra p95 ổn định, nhất là khi chia thành hai domain và có thể có các ảnh khác nhau về độ phức tạp. Có thể dùng 40 ảnh để sàng lọc, nhưng không nên diễn giải p95 như một ước lượng chắc chắn.
4. Cố định max_new_tokens là cần thiết để kiểm soát phép đo, nhưng không cố định được số token thực tế được sinh ra. Một model trả lời ngắn và một model trả lời dài có thể có latency rất khác.
5. Prompt trung tính không nêu lớp lỗi có thể không đại diện cho tác vụ thật. Tuy nhiên, nếu dùng prompt tác vụ thật mà đầu ra không được ràng buộc, thời gian lại bị nhiễu bởi độ dài câu trả lời.
6. 1024 và 1536 là hai mức thử hợp lý, nhưng chưa đủ để kết luận về khả năng phát hiện vết nhỏ. Benchmark này không đo accuracy, do đó không thể gọi mức ảnh nhanh nhất là mức ảnh phù hợp cho chất lượng gán nhãn.
7. Chưa cần triển khai cắt ô hoặc quantization ngay. Nhưng nên chuẩn bị một nhánh cứu hộ có điều kiện nếu cả 4 điều kiện A không cho kết quả sử dụng được.
Tôi đề xuất chia thành hai tầng:
- Tầng 1 — baseline sạch: 2B/4B × 1024/1536, chạy FP16 hoặc BF16 theo khả năng phần cứng và model, cùng quy trình đo.
- Tầng 2 — chẩn đoán có điều kiện: chỉ khi 4B OOM hoặc không đủ tốc độ mới thử giảm pixel, attention backend khác, rồi mới quantization. Chưa đưa tiled inference vào vòng benchmark này.
Một điểm cần nói rõ: số liệu trong phiếu là bối cảnh do bạn cung cấp. Phần dưới là tư vấn thiết kế và kiến thức kỹ thuật; tôi chưa có log thực tế từ RTX 2060 của bạn để khẳng định cấu hình nào sẽ chạy.

Q1. Đo VRAM đỉnh bằng max_memory_allocated, max_memory_reserved hay nvidia-smi?
Quan điểm

Không chọn một chỉ số duy nhất. Ghi cả ba, nhưng dùng VRAM khả dụng ở cấp GPU và peak process/device memory để quyết định có chạy được trong điều kiện máy thật hay không.
Chỉ số	Đo cái gì	Dùng vào việc gì
torch.cuda.max_memory_allocated()	Tensor memory PyTorch đang cấp phát cao nhất	Theo dõi peak tensor allocation
torch.cuda.max_memory_reserved()	Bộ nhớ PyTorch caching allocator giữ lại cao nhất	Chẩn đoán allocator/cache và mức bộ nhớ PyTorch giữ
nvidia-smi	Bộ nhớ đang được driver ghi nhận cho GPU/process	Xác định tổng VRAM đã dùng và phần còn lại trên máy thật

Lý do

max_memory_allocated không bao gồm mọi phần bộ nhớ có thể được cấp phát ngoài PyTorch allocator, ví dụ một số allocation của CUDA context, thư viện hoặc backend. max_memory_reserved bao gồm vùng allocator giữ, nhưng không phải tổng VRAM GPU bị chiếm bởi tiến trình.

nvidia-smi phản ánh góc nhìn driver/device, nhưng nếu chỉ lấy mẫu theo chu kỳ thì có thể bỏ lỡ peak rất ngắn. Do đó, nếu chỉ ghi một ảnh chụp nvidia-smi trước và sau mỗi ảnh thì có nguy cơ đánh giá thấp peak.

Cần phân biệt hai câu hỏi:
- Model có thể chạy trong môi trường sạch không?
- Model có thể chạy trên máy hiện tại, với 1.557 MiB đang bị tiến trình khác chiếm không?
Đây là hai điều kiện khác nhau. Với mục tiêu AutoLine chạy local trên máy thật, điều kiện thứ hai mới là kết quả chính.

Tôi đề xuất ghi các trường sau mỗi điều kiện:
- VRAM tổng.
- VRAM đang dùng trước khi load model.
- VRAM trống trước khi load model.
- PyTorch allocated/reserved sau khi load.
- Peak allocated/reserved trong inference.
- Peak VRAM process/device quan sát được.
- VRAM còn trống thấp nhất trong suốt điều kiện.
- Có OOM hay không; OOM ở giai đoạn load, prefill hay generate.
Đặc biệt, reset peak stats trước mỗi lần đo:
torch.cuda.reset_peak_memory_stats()# Chạy inference sau khi resettorch.cuda.synchronize()peak_allocated = torch.cuda.max_memory_allocated()peak_reserved = torch.cuda.max_memory_reserved()



Đồng bộ CUDA trước khi lấy thời gian và peak memory là bắt buộc; nhiều thao tác CUDA là asynchronous.

Số nào dùng để quyết định “chạy được”?
- Không OOM trong toàn bộ batch thử.
- Peak device/process memory không vượt giới hạn thực tế.
- Còn một khoảng headroom đủ để hệ thống không thất bại khi Windows, CUDA context hoặc ứng dụng khác tăng VRAM.
- Không có tình trạng model chạy được một ảnh nhưng thất bại ở ảnh có độ phân giải/visual token lớn hơn.
Tôi không đặt một ngưỡng headroom cứng khi chưa biết dao động VRAM nền của máy. Nhưng không nên chấp nhận điều kiện chỉ còn vài chục MiB trống làm baseline triển khai.

Chỗ có thể đang sai: 4,5 GB trống không phải dung lượng chắc chắn dành riêng cho model. Nếu tiến trình khác biến động, một benchmark chạy được hôm nay có thể OOM ngày mai.

Nguồn: PyTorch CUDA memory management — Understanding CUDA Memory Usage; CUDA semantics and memory management.

Độ tin cậy: Cao về cách phân biệt các chỉ số; vừa về mức headroom cần thiết vì phải đo biến động thực tế của máy.

Q2. Thời gian phụ thuộc gì? Nên cố định max_new_tokens ở đâu, hay báo thêm giây/token?
Quan điểm

Phải đo và báo ít nhất ba đại lượng:
1. End-to-end latency / ảnh: từ lúc bắt đầu xử lý ảnh đến khi có kết quả sinh xong.
2. Số output tokens thực tế.
3. Generation throughput: output tokens/giây.
Không dùng riêng giây/ảnh để so sánh model nếu độ dài output khác nhau.

Lý do

Latency của VLM gồm nhiều thành phần:
\[
T_{\text{total}} =
T_{\text{preprocess}}+
T_{\text{vision}}+
T_{\text{prefill}}+
T_{\text{decode}}+
T_{\text{postprocess}}
\]

Các thành phần quan trọng:
- Kích thước ảnh và số visual tokens sau processor.
- Kiến trúc vision encoder và language model.
- Prompt length.
- Output length thực tế.
- Attention backend.
- Dtype, quantization.
- CPU preprocessing và tốc độ truyền dữ liệu CPU–GPU.
- GPU clock, nhiệt độ, power limit và các tiến trình khác.
max_new_tokens là giới hạn trên, không phải số token chắc chắn được sinh. Nếu câu trả lời kết thúc sớm bằng EOS, thời gian sẽ ngắn hơn.

Thiết kế đề xuất
- Chọn một max_new_tokens đủ để câu trả lời hoàn tất nhưng không quá lớn. Có thể bắt đầu bằng 128 cho phép đo sơ bộ; nếu prompt tác vụ thật cần nhiều vùng lỗi và tọa độ, hãy thử 256 trong dry run để xác định có bị cắt output hay không.
- Ghi cả max_new_tokens và số token thực tế.
- Ghi prompt_tokens và output_tokens nếu tokenizer/processor cung cấp.
- Báo seconds/image, output_tokens/second, seconds/output_token (chỉ như chỉ số phụ, không thay thế latency).
Không nên tính seconds/token bằng cách lấy tổng latency chia output tokens rồi gọi đó là decode speed, vì nó còn chứa thời gian preprocessing, vision encoder và prefill. Nếu cần đo decode throughput chính xác, phải đo riêng giai đoạn generate hoặc dùng profiler.

Chỗ có thể đang sai: Một prompt cố định chưa chắc tạo workload cố định. Nếu ảnh khác nhau, số visual tokens có thể khác nhau. Nếu model trả lời khác độ dài, latency cũng khác. Do đó phải lưu output length, dù không lưu nội dung câu trả lời.

Độ tin cậy: Cao.

Q3. Prompt nên là câu hỏi ngắn hay giống hệt yêu cầu tìm vùng lỗi chạy thật?
Quan điểm

Dùng prompt tác vụ thật nhưng đầu ra có schema ngắn, giới hạn rõ ràng. Không dùng prompt chung chung kiểu “Describe this image” nếu mục tiêu là ước lượng thời gian cho pipeline AutoLine.

Lý do

Prompt ngắn có thể khiến model chỉ mô tả ảnh, không thực hiện hành vi mà AutoLine sẽ yêu cầu. Ngược lại, prompt tác vụ thật nhưng để tự do có thể sinh đoạn văn dài, khiến phép đo phản ánh độ dài câu trả lời nhiều hơn năng lực xử lý ảnh.

Nên dùng một prompt trung tính về taxonomy, ví dụ yêu cầu:
- Chỉ liệt kê các vùng nghi ngờ có lỗi nhìn thấy được.
- Mỗi vùng có tọa độ hộp chuẩn hóa.
- Không suy đoán tên lớp.
- Không giải thích dài.
- Trả về JSON theo schema cố định.
- Nếu không thấy vùng nghi ngờ, trả danh sách rỗng.
Như vậy, không đưa tên 7 lớp Hydro vào prompt và vẫn giữ được dạng output gần với yêu cầu tìm vùng cho SAM 3.

Ví dụ schema:
{
  "regions": [
    {
      "bbox": [0.12, 0.24, 0.31, 0.48],
      "reason": "visible irregularity"
    }
  ]
}


Trong benchmark này, không cần lưu nội dung JSON theo yêu cầu của bạn. Chỉ lưu số token, thời gian, trạng thái parse thành công/thất bại và trạng thái kết thúc do EOS hay do đạt giới hạn token. Nếu không lưu nội dung, vẫn có thể tính được các thống kê latency cần thiết.

Tuy nhiên, lưu ý: nếu không lưu câu trả lời thì không thể kiểm tra lại đầy đủ lý do model sinh nhiều token hoặc JSON có bị cắt hay không. Nên ghi một hash hoặc các metadata không chứa nội dung, nếu chính sách dữ liệu cho phép.

Chỗ có thể đang sai: “Prompt không nêu tên lớp lỗi” là tốt để tránh bias taxonomy, nhưng không có nghĩa prompt đó trung tính về workload. Cần thống nhất prompt và schema trước khi chạy.

Độ tin cậy: Cao về nguyên tắc thiết kế; vừa về schema cụ thể vì output contract cuối cùng của AutoLine chưa được chốt.

Q4. 40 ảnh, bỏ 3 ảnh đầu có đủ cho p95 không? Có cần lặp lại, đo nhiệt độ hoặc giảm xung GPU không?
Quan điểm
- 40 ảnh đủ cho benchmark sàng lọc, nhưng chưa đủ để xem p95 là con số ổn định.
- Bỏ 3 ảnh đầu là hợp lý để giảm ảnh hưởng khởi tạo và warm-up, nhưng phải áp dụng riêng cho từng điều kiện.
- Không cần chủ động giảm xung GPU. Cần đo và ghi nhận nhiệt độ, clock, power, utilization để biết điều kiện chạy có ổn định không.
Lý do

Nếu 40 ảnh gồm 20 Hydro và 20 LineVue, bỏ 3 ảnh đầu thì mỗi điều kiện chỉ còn 37 mẫu. p95 của 37 mẫu gần như bị quyết định bởi 1–2 quan sát chậm nhất. Nó rất nhạy với một ảnh bất thường, tác vụ nền hoặc GPU bị giảm xung.

Tôi đề xuất hai giai đoạn:
Giai đoạn	Số ảnh mỗi điều kiện	Mục đích
Sàng lọc	40 (20 Hydro + 20 LineVue)	Phát hiện OOM, đo latency sơ bộ, chọn ứng viên
Xác nhận	100 trở lên	Ước lượng p50/p95 đáng tin cậy hơn cho ứng viên được chọn

Không cần lặp lại cùng một ảnh nhiều lần để thay thế ảnh đa dạng. Có thể chạy một lần qua 40 ảnh, sau đó chạy lại một phần để kiểm tra độ ổn định. Khi xác nhận, nên dùng tối thiểu 100 ảnh khác nhau nếu có thể, hoặc ghi rõ p95 chỉ là ước lượng sơ bộ nếu không đủ dữ liệu.

Thứ tự chạy

Không chạy tuần tự tất cả ảnh Hydro rồi mới đến LineVue trong mọi điều kiện. Nên:
- Dùng cùng một tập 40 ảnh cho cả bốn điều kiện.
- Cố định thứ tự ảnh trong một lượt.
- Thay đổi thứ tự điều kiện giữa các lượt hoặc luân phiên điều kiện để giảm bias do nhiệt độ/thời gian.
- Ghi lại nhiệt độ GPU, GPU clock, power draw, utilization và VRAM trước/sau mỗi batch.
Không cần khóa xung hoặc ép GPU chạy ở một mức cố định. Làm vậy có thể tạo ra một điều kiện không giống môi trường sử dụng thật. Nếu GPU bị thermal throttling, hãy ghi nhận và đánh dấu batch đó; chỉ chạy lại khi có lý do rõ ràng, không âm thầm loại các quan sát chậm.

Một lỗi lớn trong dự toán hiện tại

Bạn ghi chi phí dưới 1 giờ GPU, nhưng benchmark có 4 điều kiện × 40 ảnh = 160 lượt inference. Nếu số cũ 51 giây/lượt đúng với một điều kiện tương tự, riêng 160 lượt sẽ mất:
\[
160 \times 51 = 8.160\ \text{giây} \approx 2,27\ \text{giờ}
\]

Đây chỉ là phép tính minh họa từ số cũ chưa xác minh, không phải dự báo thời gian thực tế. Nhưng nó cho thấy mốc dưới một giờ chưa có cơ sở.

Nếu chỉ có tối đa một giờ, hãy chạy một vòng sàng lọc ngắn hơn, ví dụ 10 ảnh/domain/điều kiện, sau đó dành thời gian còn lại để xác nhận ứng viên. Đừng cam kết 40 ảnh × 4 điều kiện dưới một giờ trước khi có tốc độ thực tế.

Chỗ có thể đang sai: 40 ảnh không phải 40 mẫu đồng nhất. Ảnh Hydro nền xanh, cáp ngang và LineVue hiện trường có thể tạo workload thị giác khác nhau. Phải báo kết quả riêng theo domain, không chỉ một p50/p95 gộp.

Nguồn: PyTorch CUDA asynchronous execution và synchronization. Tài liệu giải thích GPU thực thi bất đồng bộ, nên phép đo thời gian phải đồng bộ trước khi đọc kết quả. 
PyTorch main documentation+1


Độ tin cậy: Cao về giới hạn thống kê và nguyên tắc đo; vừa về số ảnh xác nhận đề xuất vì còn phụ thuộc chi phí inference thực tế.

Q5. Với 4,5 GB trống, 4B có khả thi không? Nên thử dtype, attn_implementation, giới hạn số điểm ảnh hay lượng tử hóa?
Quan điểm

Tôi không khuyến nghị thử Qwen3-VL-4B FP16 với kỳ vọng nó nằm trọn trong 4,5 GB VRAM. 4B FP16 rất có khả năng không vừa ngay từ trọng số. 2B FP16 cũng có thể sát giới hạn, trước khi tính vision activations, KV cache và CUDA overhead.

Nhưng cần phân biệt:
- Model không thể load hoàn toàn trên GPU.
- Model load được nhưng OOM khi xử lý ảnh.
- Model chạy được bằng CPU offload nhưng quá chậm.
- Model chạy được bằng quantization.
Đó là bốn kết quả khác nhau. Đừng gộp tất cả thành “4B chạy được”.

Ước tính sơ bộ dung lượng trọng số

Với phép tính lý thuyết đơn giản, chưa tính overhead:
Model	Số tham số xấp xỉ	FP16/BF16 chỉ riêng trọng số
2B	2 tỷ	khoảng 4 GB
4B	4 tỷ	khoảng 8 GB

Qwen3-VL-4B có thể có số tham số thực tế cao hơn tên gọi 4B; vì vậy phải lấy num_parameters từ model đã tải, không dựa vào tên model. Với 4B, khoảng 8 GB trọng số đã vượt mức VRAM trống 4,5 GB. Với 2B, khoảng 4 GB trọng số chưa tính phần phát sinh khi inference, nên cũng không có nhiều headroom.

Đây là ước tính dung lượng thô theo 2 byte/parameter, không phải kết quả đo model cụ thể.

Thứ tự thử tôi đề xuất
1. Kiểm tra dtype và cấu hình model trước. Ghi rõ model được load bằng FP16 hay BF16; không để “dtype mặc định” vì mặc định có thể thay đổi theo phiên bản thư viện và cách gọi.
2. Giới hạn số pixel ở processor. Đây là điều rất quan trọng với Qwen3-VL. Dynamic resolution có thể làm số visual tokens tăng mạnh. Đặt max_pixels rõ ràng và ghi lại kích thước ảnh sau processor.
3. Thử attention backend tương thích. So sánh sdpa với backend mặc định trước. Không giả định FlashAttention 2 sẽ chạy tốt trên Windows/RTX 2060; cần xác nhận đúng binary, CUDA, kiến trúc GPU và phiên bản Transformers.
4. Nếu 4B vẫn không vừa, mới thử 4-bit hoặc 8-bit quantization như một benchmark riêng, có ghi rõ thay đổi cấu hình.
5. CPU offload chỉ nên là phương án chẩn đoán cuối, không coi đó là baseline GPU local nếu mục tiêu là tốc độ.
Về quantization

Không cần đưa B vào vòng đầu vì sẽ thêm một biến độc lập. Nhưng nếu 4B FP16 OOM ngay ở bước load thì không cần chạy hết 40 ảnh để chứng minh điều đó. Chuyển sang nhánh thử quantization sau khi ghi rõ OOM xảy ra ở đâu.

Lưu ý: quantization làm thay đổi điều kiện tính toán và có thể ảnh hưởng chất lượng output. Vì benchmark hiện tại không đo accuracy, chỉ được kết luận về khả năng chạy/tốc độ/VRAM, không kết luận 4-bit tương đương FP16 về chất lượng.

Chỗ có thể đang sai: “A có OOM mới tính B” là hợp lý nếu mục tiêu là tối giản benchmark, nhưng nếu 4B OOM ở bước load thì A không thể cung cấp latency để so. Khi đó phải có một nhánh cứu hộ được định nghĩa trước, nếu không benchmark sẽ kết thúc với câu trả lời “không chạy được” mà chưa biết phương án local nào có thể dùng.

Nguồn:
- Hugging Face — Qwen3-VL image-text-to-text: ví dụ sử dụng AutoProcessor, min_pixels và max_pixels để kiểm soát độ phân giải đầu vào. 
  Hugging Face
- Hugging Face — bitsandbytes quantization: mô tả 4-bit/8-bit và hỗ trợ NVIDIA/Windows trong tài liệu hiện hành. Tuy nhiên, điều đó không chứng minh tổ hợp cụ thể Transformers 5.14 + PyTorch 2.13 + CUDA + RTX 2060 của bạn tương thích. 
  Hugging Face
- PyTorch — CUDA memory management. 
  PyTorch 2.14 documentation
Độ tin cậy: Cao về ước tính thô và thứ tự thử; vừa về khả năng tương thích thực tế vì chưa có log nạp model trên máy.
Q6. Có nên đo thêm cắt ô (phương án C) ngay bây giờ không?
Quan điểm

Không đưa tiled inference vào benchmark vòng đầu. Tôi đồng ý giữ C ngoài phạm vi ALN-CONS-015.

Lý do

Cắt ảnh thành ô làm thay đổi nhiều yếu tố cùng lúc:
- Số lần gọi VLM trên mỗi ảnh gốc.
- Kích thước và nội dung mỗi ảnh đầu vào.
- Số vùng cáp/chi tiết mà model phải xử lý.
- Tổng số output tokens.
- Chi phí ghép kết quả giữa các ô.
- Khả năng một lỗi nằm ở ranh giới giữa hai ô.
- Tổng thời gian xử lý ảnh gốc, không chỉ latency một ô.
Nếu thử tiled inference ngay, bạn sẽ không còn trả lời câu hỏi đơn giản “2B và 4B chạy thế nào ở hai kích thước ảnh?” mà chuyển sang một benchmark pipeline khác.

Điều chỉnh nhỏ: Dù không đo cắt ô, phải đo theo đơn vị ảnh gốc và ghi rõ processor có resize hay crop nội bộ không. Không được mặc định rằng một ảnh PNG đầu vào luôn tương đương một lượt xử lý thị giác cố định.

Khi đến thí nghiệm tiled, chỉ cần định nghĩa metric theo ảnh gốc:
\[
T_{\text{image}} =
\sum_{k=1}^{N_{\text{tiles}}} T_{\text{VLM},k}
+ T_{\text{merge}}
\]

Nếu xử lý tuần tự thì tổng latency gần bằng tổng thời gian các ô; nếu xử lý song song thì peak VRAM và thời gian thực tế sẽ phụ thuộc concurrency.

Chỗ có thể đang sai: Cắt ô không chỉ là “giảm ảnh để tiết kiệm VRAM”. Nó có thể làm tăng tổng thời gian vì số lượt gọi tăng. Không thể suy ra tốc độ pipeline từ tốc độ một tile.

Nguồn: Không có nguồn bên ngoài nào cần thiết để quyết định phạm vi thí nghiệm này; đây là phân rã workload của pipeline.

Độ tin cậy: Cao.

Q7. Cỡ 1024 và 1536 có hợp lý với vết nhỏ trên ảnh 1920 × 1080 không?
Quan điểm

Hai mức này hợp lý để đo chi phí theo độ phân giải, nhưng chưa đủ cơ sở để nói chúng phù hợp cho vết nhỏ.

Tôi đề nghị giữ 1024 và 1536 trong vòng đầu, nhưng định nghĩa chính xác bằng max_pixels hoặc kích thước thực tế sau processor, không chỉ ghi “longest edge”.

Lý do

Với resize giữ tỷ lệ của ảnh 1920 × 1080:
Cạnh dài mục tiêu	Kích thước ảnh xấp xỉ	Số pixel
1024	1024 × 576	589.824
1536	1536 × 864	1.327.104
Gốc	1920 × 1080	2.073.600

Như vậy 1536 có số pixel khoảng 2,25 lần 1024. Nhưng không thể suy ra latency hoặc VRAM sẽ tăng đúng 2,25 lần, vì vision encoder, patching, token merging và attention có cách tính khác nhau.

Đối với Qwen3-VL, processor có thể điều chỉnh kích thước ảnh theo ràng buộc nội bộ. Vì vậy phải ghi:
- Kích thước ảnh đầu vào.
- Kích thước sau processor.
- pixel_values/shape tensor thực tế nếu có thể.
- Số visual tokens nếu implementation cung cấp.
- min_pixels, max_pixels và các tham số resize/crop.
Không chỉ ghi “1024” trong kết quả.

Điểm đặc biệt với AutoLine

Vết nhỏ trên cáp có thể chỉ chiếm một vùng rất nhỏ của ảnh. Resize từ 1920 xuống 1024 có thể làm mất chi tiết, nhưng resize xuống 1536 cũng chưa chắc giữ được chi tiết đủ để model định vị vùng lỗi.

Vì benchmark này không đo accuracy, kết luận đúng chỉ là:
- 1024 tốn bao nhiêu thời gian/VRAM.
- 1536 tốn bao nhiêu thời gian/VRAM.
- Model có chạy ổn định ở hai cấu hình không.
Không kết luận “1536 tốt hơn cho lỗi nhỏ” hay “1024 đủ dùng cho Hydro/LineVue” trong ALN-CONS-015.

Chỗ có thể đang sai: Cạnh dài là thông số dễ hiểu với con người nhưng chưa chắc là thông số thực sự điều khiển visual tokens của Qwen3-VL. Nếu chỉ truyền ảnh đã resize mà không kiểm tra processor, có thể hai điều kiện được ghi 1024/1536 nhưng thực tế không đúng như vậy.

Nguồn: Hugging Face — Image-text-to-text, ví dụ kiểm soát min_pixels và max_pixels của processor. 
Hugging Face


Độ tin cậy: Cao về cách định nghĩa điều kiện; vừa về tác động lên khả năng nhìn thấy vết nhỏ vì chưa đo chất lượng.

Q8. Kế hoạch 1.5 còn thiếu/sai gì? Tôi sẽ làm khác thế nào?
Quan điểm

Tôi giữ cấu trúc 4 điều kiện A, nhưng sửa kế hoạch thành benchmark hai pha, có quy trình kiểm soát và có tiêu chí kết luận rõ hơn.
Những điểm cần sửa trước khi chạy
Hạng mục hiện tại	Vấn đề	Điều chỉnh
“dtype mặc định”	Không tái lập, có thể khác giữa các phiên bản	Chốt rõ FP16/BF16 và ghi dtype thực tế
“1024/1536”	Không đảm bảo processor dùng đúng kích thước đó	Ghi max_pixels, kích thước sau processor, visual-token count nếu có
Một prompt cố định	Chưa chắc đại diện tác vụ thật	Chốt prompt gần tác vụ thật, output JSON ngắn
max_new_tokens cố định	Không đồng nghĩa output length cố định	Ghi output tokens và finish reason
Bỏ 3 ảnh đầu	Chưa nói rõ theo từng điều kiện	Warm-up 3 ảnh riêng từng điều kiện
40 ảnh	p95 còn nhiễu	Dùng để sàng lọc, không coi p95 là ổn định
VRAM PyTorch	Không thấy toàn bộ device memory	Ghi PyTorch peak và GPU/process memory
Một batch Hydro rồi LineVue	Có thể dính biến động nhiệt/clock	Dùng cùng tập ảnh, kiểm soát thứ tự chạy
Dưới 1 giờ GPU	Chưa có căn cứ	Chỉ cam kết sau dry run
4B OOM	Chưa định nghĩa cách xử lý theo giai đoạn	Phân loại OOM ở load, prefill, decode

Kế hoạch tôi đề xuất
ALN-CONS-015 — Quy trình benchmark đề xuất
1. Pha 0 — Kiểm tra môi trường
   - Ghi GPU model, VRAM, driver, CUDA, PyTorch, Transformers, Accelerate, processor/model revision.
   - Ghi tiến trình đang chiếm VRAM và dung lượng trống.
   - Chốt dtype, attention backend, processor config.
   - Kiểm tra model cache và không tải lại từ mạng giữa benchmark.
2. Pha 1 — Dry run
   - Thử 2B ở 1024 với 3 ảnh.
   - Xác nhận prompt, processor, output cap, đo thời gian và peak memory.
   - Nếu lỗi, sửa harness trước khi chạy benchmark chính thức.
   - Sau đó thử từng model/độ phân giải để xác định OOM xảy ra ở đâu.
3. Pha 2 — Screening A
   - 2B/4B × 1024/1536.
   - Cùng 40 ảnh, 20 Hydro + 20 LineVue, không có gold.
   - Ba warm-up riêng cho từng điều kiện.
   - Chạy 40 ảnh đo chính thức cho mỗi điều kiện còn chạy được.
   - Lưu metadata, không lưu câu trả lời.
4. Pha 3 — Xác nhận ứng viên
   - Chọn một hoặc hai cấu hình khả thi.
   - Mở rộng lên 100 ảnh trở lên nếu tài nguyên cho phép.
   - Báo p50/p95 theo từng domain.
   - Kiểm tra độ ổn định giữa các lượt và headroom VRAM.
5. Pha 4 — Nhánh cứu hộ, chỉ khi cần
   - Nếu 4B FP16 OOM: thử giảm max_pixels/attention backend.
   - Nếu vẫn OOM: thử quantization 8-bit/4-bit thành điều kiện mới.
   - Không gộp số liệu quantized với baseline FP16.
   - Tiled inference để thí nghiệm riêng.

Metric và dữ liệu phải ghi
Nhóm	Trường bắt buộc
Định danh	run_id, model ID/revision, condition ID, seed, image ID ẩn danh
Môi trường	GPU, driver, CUDA, PyTorch, Transformers, dtype, attention backend
Ảnh	domain, width/height gốc, width/height sau processor, max_pixels
Sinh	max_new_tokens, input tokens, output tokens, finish reason
Thời gian	load time, preprocessing time, inference time, end-to-end time
VRAM	free-before, allocated peak, reserved peak, process/device peak, free-min
Trạng thái	success/OOM/error, OOM stage, output parse status
Ổn định	GPU temperature, clock, power, utilization

Không lưu câu trả lời model: đồng ý. Nhưng hãy ghi số token, finish reason và parse status. Không ghi prompt/output vào log nếu chính sách dữ liệu yêu cầu không lưu nội dung; prompt có thể là một chuỗi cấu hình cố định được lưu riêng trong mã nguồn, không cần log lại nội dung mỗi ảnh.
Tiêu chí kết luận nên bổ sung
Tôi sẽ không dùng “điều kiện chạy đủ 40 ảnh” làm tiêu chí duy nhất. Thêm bốn trạng thái:
- RUNNABLE: hoàn tất đủ 40 ảnh mà không OOM.
- RUNNABLE_WITH_RISK: hoàn tất nhưng VRAM headroom quá thấp hoặc dao động bất thường.
- OOM: phân biệt OOM ở load / prefill / decode.
- INVALID RUN: lỗi do harness, cấu hình, processor, dữ liệu hoặc môi trường; không được tính là OOM của model.
Điểm này quan trọng: nếu lỗi do Transformers/attention backend không tương thích thì không thể kết luận model không chạy được trên RTX 2060.
Cách chọn model sau benchmark
Không chọn chỉ theo “nhanh nhất”. Tôi đề nghị quyết định theo thứ tự:
1. Điều kiện nào chạy ổn định trên máy thật?
2. Điều kiện nào còn đủ VRAM headroom?
3. Trong các điều kiện khả thi, điều kiện nào có latency thấp hơn?
4. Nếu chênh lệch tốc độ nhỏ, ưu tiên cấu hình ít rủi ro vận hành hơn.
Vì đây là benchmark tốc độ/VRAM, chưa có phép đo accuracy, nên kết luận chỉ được là ứng viên cho thí nghiệm chất lượng kế tiếp, không phải model được chọn cuối cùng cho AutoLine.

Độ tin cậy: Cao về thiết kế benchmark; vừa về lựa chọn ngưỡng và số ảnh xác nhận vì phải căn theo thời gian inference thực tế.


Đánh giá cuối cùng: có nên duyệt ALN-CONS-015 không?
Duyệt có điều kiện
Tôi đề nghị duyệt hướng A, nhưng sửa kế hoạch trước khi đóng phiếu. Không cần đưa B và C vào cùng benchmark đầu tiên.
1. Những điểm tôi giữ nguyên
- So sánh 2B và 4B.
- Hai mức độ phân giải 1024 và 1536.
- Dùng Hydro và LineVue, mỗi domain 20 ảnh trong screening.
- Không dùng gold, không lưu câu trả lời model.
- Không đo accuracy.
- Không đưa tiled inference vào vòng đầu.
- Có thể ghi nhận OOM như một kết quả hợp lệ, miễn là phân loại đúng nguyên nhân.
2. Những điểm tôi xem là bắt buộc phải sửa
Mức	Nội dung cần sửa
P0	Thay dtype mặc định bằng dtype cụ thể
P0	Chốt và ghi cấu hình processor, đặc biệt max_pixels
P0	Đồng bộ CUDA khi đo thời gian
P0	Ghi output token count và finish reason
P0	Đo cả PyTorch memory lẫn VRAM ở cấp thiết bị
P0	Phân loại OOM theo giai đoạn load/prefill/decode
P0	Xác định rõ 40 ảnh là screening, không phải p95 cuối cùng
P0	Sửa dự toán dưới 1 giờ GPU sau dry run
P1	Ghi nhiệt độ, clock, power và utilization
P1	Có lượt xác nhận lớn hơn cho cấu hình được chọn
P1	Có nhánh cứu hộ quantization nếu 4B không nạp được
P1	Tách kết quả Hydro và LineVue

3. Điều tôi lo nhất trong kế hoạch hiện tại
Có ba rủi ro lớn hơn việc chọn sai model:

Rủi ro thứ nhất — đo sai workload. Nếu processor tự điều chỉnh ảnh mà báo cáo chỉ ghi “1024”, bạn có thể đang so sánh hai điều kiện không đúng như tên gọi.

Rủi ro thứ hai — kết luận sai về khả năng chạy. Nếu 4B OOM do attention backend hoặc do VRAM nền bị tiến trình khác chiếm, kết luận “4B không chạy được trên RTX 2060” là quá mạnh.

Rủi ro thứ ba — dùng p95 quá tự tin. Với 37 mẫu sau warm-up, p95 chỉ nên là chỉ số mô tả sơ bộ. Không nên dùng nó làm cam kết thời gian chạy toàn bộ dữ liệu.
4. Một phép tính cần có trong báo cáo
Khi có latency trung vị theo domain, ước lượng thời gian chạy toàn bộ dữ liệu theo công thức:
\[
T_{\text{total}} =
N_H \times T_H +
N_L \times T_L
\]

Trong đó:
- \(N_H\): số ảnh Hydro dự kiến chạy.
- \(N_L\): số ảnh LineVue dự kiến chạy.
- \(T_H,T_L\): latency trung vị tương ứng.
Nếu xử lý theo batch hoặc có preprocessing riêng, phải cộng thêm thời gian đó. Không lấy trung bình đơn giản giữa Hydro và LineVue rồi nhân tổng số ảnh nếu tỷ trọng hai domain khác nhau.

Với dữ liệu Hydro hiện có 4.798 ảnh, có thể đưa ra một ước tính riêng cho Hydro. Với LineVue, cần số lượng ảnh thực tế được phép xử lý trong phạm vi AutoLine; không đưa ảnh gold cách ly vào phép tính.
5. Nguồn tham khảo và giới hạn của tư vấn
Chủ đề	Nguồn
PyTorch CUDA memory allocator	PyTorch CUDA semantics
Peak tensor allocation	max_memory_allocated
Đồng bộ CUDA khi đo thời gian	torch.cuda.synchronize
Qwen3-VL processor và giới hạn pixel	Hugging Face image-text-to-text
Quantization 4-bit/8-bit	Hugging Face bitsandbytes

Các tài liệu trên hỗ trợ phương pháp đo và cấu hình. Chúng không cung cấp benchmark đáng tin cậy cho đúng tổ hợp RTX 2060 6 GB + Windows 11 + PyTorch 2.13 + Transformers 5.14 + hai checkpoint đang có trong cache. Vì vậy, tôi không khẳng định trước 2B hay 4B sẽ chạy được.

Quyết định tư vấn
Phương án được khuyến nghị: A — baseline có kiểm soát
- Giữ 4 điều kiện 2B/4B × 1024/1536.
- Screening 40 ảnh mỗi điều kiện.
- Đo VRAM bằng nhiều nguồn, không chỉ một API.
- Chốt processor và output contract.
- Chỉ mở quantization khi baseline cho thấy cần thiết.
- Chưa đo tiled inference.
- Không dùng kết quả tốc độ để suy luận accuracy.

Một quyết định tôi muốn bạn chốt trước khi chạy: Với 4B, bạn muốn benchmark chỉ đánh giá nạp toàn bộ model và inference trên GPU, hay chấp nhận CPU offload nếu model không vừa VRAM?

Tôi nghiêng mạnh về lựa chọn thứ nhất cho ALN-CONS-015. Nếu chấp nhận offload, kết quả sẽ trả lời một câu hỏi khác: “Có thể chạy được bằng hệ thống lai CPU/GPU