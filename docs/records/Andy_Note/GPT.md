Tôi sẽ chuẩn hóa thành bảng tham chiếu 7 lớp cho AutoLine, tập trung vào dấu hiệu nhận dạng, cách phân biệt các cặp dễ nhầm và hướng xử lý khi không đủ bằng chứng.

Có một giới hạn quan trọng cần giữ rõ: FID-007 hiện xác định taxonomy 7 lớp và một số tiêu chí severity, nhưng chưa có định nghĩa nhận dạng hình ảnh đầy đủ, được Hydro xác nhận, cho cả 7 lớp. Vì vậy, bảng dưới đây cần phân biệt định nghĩa theo nguồn hiện có với mô tả quan sát tạm thời; không nên coi hình minh họa là ảnh chuẩn Hydro hay dùng chúng làm ground truth.
1. Sơ đồ minh họa 7 class







bgbau-medien.de


Tôi cũng đã tạo một sơ đồ nét đơn giản để minh họa riêng 7 dạng hình học. Đây là sơ đồ khái niệm, không phải ảnh mẫu từ Hydro:



2. Bảng định nghĩa 7 lớp
Trong bảng này:
- S1: nội dung severity theo nguồn Hydro.
- ĐO: dấu hiệu/quan hệ được đề xuất từ phép đo trên các box Hydro.
- SUY: giả thuyết vận hành, chưa được chuyên gia Hydro xác nhận.
Class ID	Tên lớp	Định nghĩa và dấu hiệu nhận dạng	Không nên nhầm với
1	broken strand	Một sợi bị biến dạng nhưng vẫn nối; bị cắt hoàn toàn nhưng vẫn nằm tại chỗ; hoặc bị cắt và một phần sợi lộ ra ngoài cáp. S1	crushed: ép biến dạng nhưng không nhất thiết có sợi bị cắt
2	welded strand	Các sợi bị dính/hợp nhất. S1 chia thành superficial: từng sợi vẫn nhận diện được; partial: các sợi đã dính; deep: một sợi bị ngắt hoàn toàn do vùng hợp nhất. S1	deposit: vật liệu bám trên bề mặt nhưng sợi bên dưới còn nguyên
3	bent strand	Sợi bị biến dạng, cong hoặc lệch khỏi đường xoắn bình thường. S1: light nhỏ hơn một bề rộng sợi; important lớn hơn một bề rộng sợi. S1	spaced strand: khe hở giữa hai sợi
4	long scratch	Vết xước/rãnh trên sợi, có dạng đường mảnh chạy dọc theo hướng sợi. S1: chiều rộng vết xước nhỏ hơn hoặc lớn hơn 1/3 bề rộng sợi. S1	deposit: vật liệu phủ trên bề mặt; crushed: biến dạng cấu trúc
5	crushed	Phần cáp/sợi bị ép, dẹt hoặc biến dạng do lực nén. S1: phần bị ép nhỏ hơn hoặc lớn hơn một bề rộng sợi. S1	broken strand: có dấu hiệu đứt sợi
6	spaced strand	Hai sợi liền kề bị tách ra, tạo khoảng hở bất thường. S1: light chưa nhìn thấy lớp sợi tiếp theo; important nhìn thấy lớp sợi tiếp theo. S1	bent strand: sợi lệch đường đi nhưng chưa chắc có khe hở
7	deposit	Có vật liệu lạ tích tụ/bám trên bề mặt sợi. S1: phần deposit nhỏ hơn hoặc lớn hơn một bề rộng sợi. S1	welded strand: các sợi bị hợp nhất, không chỉ có vật liệu phủ lên

Các mô tả S1 trên được giữ theo nội dung Hydro; các quy tắc phân biệt bổ sung trong dự án không được tự động coi là định nghĩa Hydro chính thức. Pasted markdown(3).md
 Pasted markdown(3).md

3. Bảng phân biệt các cặp dễ nhầm
A. spaced strand ↔ bent strand









Bent strand

Dấu hiệu chính: đường đi của một sợi bị cong/lệch.










Spaced strand

Dấu hiệu chính: khe hở bất thường giữa các sợi.


Câu hỏi	Bent	Spaced
Một sợi rời đường xoắn bình thường?	Có thể là dấu hiệu chính	Không bắt buộc
Có khe hở giữa hai sợi?	Có thể xuất hiện kèm	Dấu hiệu chính
Có thể cùng tồn tại?	Có	Có

Quy tắc AutoLine: nếu T4 (sợi lệch đường đi) và T1 (có khe hở) cùng là yes, không tự chọn một lớp. Để uncertain cho đến khi có luật phân biệt được kiểm chứng. Tài liệu FID-014 hiện quy định cặp này luôn uncertain vì chưa có luật chuyên gia. Pasted markdown(3).md

B. deposit ↔ melted / welded strand









Deposit

Vật liệu nằm trên bề mặt; hình dạng sợi bên dưới còn nhận diện được.










Welded / fused

Các sợi dính vào nhau, mất đường biên riêng ở vùng hợp nhất.


Dấu hiệu	deposit	welded strand
Vật liệu nằm trên bề mặt	Có	Không phải dấu hiệu định danh chính
Sợi bên dưới còn nguyên	Có thể quan sát được	Có thể mất đường biên do hợp nhất
Các sợi dính vào nhau	Không phải điều kiện	Dấu hiệu chính

Điểm cần sửa trong cách gọi: melted không phải class thứ tám trong taxonomy Hydro. Tài liệu AutoLine có thuộc tính T6 hỏi liệu các sợi có dính/hợp nhất hoặc có kim loại chảy/beaded metal hay không. T6 là thuộc tính để kiểm tra, không phải tên class. deposit được kiểm tra bằng T5 = có vật liệu phủ trên bề mặt và T6 = không có dấu hiệu hợp nhất. Đây là quy tắc vận hành/giả thuyết của AutoLine, không phải định nghĩa lớp Hydro đã được xác nhận. Pasted markdown(3).md

C. crushed ↔ broken strand









Crushed

Cấu trúc bị ép dẹt hoặc biến dạng.










Broken strand

Có dấu hiệu đứt hoặc mất tính liên tục của sợi.


Dấu hiệu	crushed	broken strand
Bề mặt bị dẹt/lõm	Dấu hiệu chính	Không đủ để kết luận
Có sợi bị cắt	Không bắt buộc	Dấu hiệu chính
Phạm vi ảnh hưởng	Thường liên quan nhiều sợi	Có thể chỉ một sợi

Tài liệu đo đề xuất T10 để phân biệt: one nghiêng về broken, several nghiêng về crushed; unclear thì uncertain. Đây là luật dựa trên số đo box (ĐO), không phải quy tắc nhận dạng Hydro đã xác nhận. Pasted markdown(3).md

D. long scratch ↔ deposit
Dấu hiệu	long scratch	deposit
Hình thái	Đường/rãnh mảnh kéo dài	Mảng vật liệu tích tụ
Hướng	Thường theo hướng sợi	Không nhất thiết theo hướng sợi
Sợi bên dưới	Có vết xước/rãnh	Có thể còn nguyên
T thuộc tính	T8 = yes	T5 = yes, T6 = no

E. crushed ↔ long scratch
Dấu hiệu	crushed	long scratch
Biến dạng	Có dẹt/lõm	Không phải dấu hiệu chính
Hình dạng	Vùng biến dạng	Đường xước/rãnh dài
Phân biệt thử nghiệm	T9 = short	T9 = long

T9 là so sánh chiều dài theo bề rộng sợi, hiện chỉ là quy tắc vận hành đề xuất; không dùng làm tiêu chí độc lập nếu hình ảnh không đủ rõ. Pasted markdown(3).md

4. Bảng severity theo Hydro S1
Class	Light	Important
broken strand	Không dùng cùng quy tắc ngưỡng kích thước	Phân theo partial / complete / extracted
welded strand	Phân theo superficial / partial / deep	Phân theo mức hợp nhất
bent strand	Biến dạng nhỏ hơn 1 bề rộng sợi	Lớn hơn 1 bề rộng sợi
long scratch	Rộng nhỏ hơn 1/3 bề rộng sợi	Lớn hơn 1/3 bề rộng sợi
crushed	Phần bị ép nhỏ hơn 1 bề rộng sợi	Lớn hơn 1 bề rộng sợi
spaced strand	Chưa thấy lớp sợi tiếp theo	Thấy lớp sợi tiếp theo
deposit	Deposit nhỏ hơn 1 bề rộng sợi	Lớn hơn 1 bề rộng sợi

Lưu ý: severity không phải class; model AutoLine không được tự suy ra severity chỉ từ tên class. Pasted markdown(3).md

5. Quy tắc sử dụng trong AutoLine
Tôi đề xuất dùng bảng này làm bản tham chiếu vận hành v0.1, chưa phải chuẩn Hydro đã phê duyệt.
Trạng thái	Cách sử dụng
HYDRO_SOURCE	Nội dung severity nguyên văn từ Hydro S1
HYDRO_DATA	Số đo từ box chuyên gia Hydro
AUTOLINE_OPERATIONAL	Quy tắc Andy đề xuất và đã qua bài kiểm tra mù
SUY	Giả thuyết của dự án, chưa kiểm chứng
UNRESOLVED	Chưa có đủ căn cứ để phân biệt
uncertain	Đầu ra khi ảnh không đủ bằng chứng hoặc nhiều dấu hiệu xung đột

Ba nguyên tắc quan trọng:
1. Không biến melted thành class mới; giữ đúng 7 class ID.
2. Không ép phân loại bent ↔ spaced khi cùng xuất hiện hai dấu hiệu.
3. Không dùng ảnh minh họa tổng hợp ở trên làm anchor, training data hoặc bằng chứng rằng luật đã được Hydro xác nhận.
Kết luận: Bảng này đủ để Andy và người annotation bắt đầu trao đổi cùng một ngôn ngữ, nhưng chưa đủ điều kiện để tuyên bố đã hoàn thiện Class Definition Standard cho AI. Bước tiếp theo nên là đưa các cặp chưa rõ vào RPT-009, chọn ảnh ca khó từ các nhóm vết Hydro và kiểm chứng luật trên nhóm độc lập trước khi khóa FID-014.