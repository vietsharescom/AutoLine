Tôi đã đọc và đối chiếu lại toàn bộ bản GUI_AI_KIEM_LAN_2_CONS028_NGUYEN_VAN.md – ALN-CONS-028 v0.2, gồm bối cảnh, K1–K22, các vòng tư vấn, bảng F01–F32, mục “Không nhận” và yêu cầu kiểm lần cuối.

Tôi đánh giá bản v0.3 đã tiến bộ đáng kể so với bản trước. Tuy nhiên, tôi chưa thể xác nhận “SẴN SÀNG THỰC HIỆN”. Có những điểm không chỉ là câu chữ: chúng ảnh hưởng trực tiếp đến khả năng đo recall, chứng minh tiết kiệm giờ người và xác định người duyệt có giữ được chuẩn Hydro hay không.

Dưới đây là kết quả theo đúng thứ tự Q6 → Q1–Q5 trong phiếu.
Q6. BẢNG CHỐT CUỐI CÙNG F01–F32
Đây là bản câu chốt tôi đề nghị dùng làm cơ sở sửa CONS-028. Những dòng không có vấn đề P0 được giữ hoặc chỉ chỉnh rõ nghĩa. Những dòng P0 được sửa trước khi Claude viết FID.
Mã	Nội dung sẽ thực hiện – câu chốt	Thay đổi so với PHẦN B	Mức nếu đổi
F01	Giữ khung lưu đồ James 12 bước; điều chỉnh nội dung từng ô. Ô “VLM finds items” sử dụng model nền Hydro và/hoặc VLM theo nguồn đã được kiểm tra qua cổng.	Giữ nguyên	—
F02	Mọi EXP phải trả lời một trong bốn câu hỏi: Q-A model nền Hydro có phát hiện được vùng nghi lỗi trên LineVue không; Q-B workflow nháp có giảm giờ người không; Q-C người duyệt có áp dụng nhất quán các quy tắc vận hành dựa trên chuẩn Hydro không; Q-D G5 có gọi tên nhất quán và đúng hơn GPT chọn thẳng không. Không tuyên bố Q-C chứng minh sự phù hợp với chuyên gia Hydro, vì dự án không có chuyên gia hoặc gold LineVue độc lập.	Sửa cách diễn đạt Q-C	P0
F03	RF-DETR Small 7 lớp Hydro, không thiết kế hai đầu ra riêng. “Có lỗi” được suy ra khi có box thuộc một trong bảy lớp. Đánh giá 5-fold theo cụm trên Hydro đã chuẩn hóa. Sau khi khóa quy trình đánh giá, xác định rõ checkpoint dùng để chạy LineVue: model huấn luyện trên toàn bộ Hydro hợp lệ hoặc phương án ensemble được đăng ký trước. Ghi rõ ZERO_SHOT_PRETRAINED nghĩa là không có nhãn LineVue dùng để train. Kiểm peak VRAM bằng cấu hình chạy thật.	Sửa: phân biệt model đánh giá 5-fold và checkpoint chạy khách	P0
F04	Duy trì model nền chung và model thích nghi từng khách; mỗi checkpoint phải truy xuất được dữ liệu, nhãn, split, preprocessing, code và cấu hình train.	Giữ nguyên	—
F05	GPT tìm vùng với prompt trung tính; crop dải cáp ×2 là mốc có căn cứ từ K2, không mặc định tối ưu. Đăng ký trước một so sánh chính; nguyên khung, ×1, ×3, card lớp, cửa sổ chồng lấn, tô nền và open-vocabulary là các nhánh đối chứng/khám phá. WBF IoU 0,5 và luật nối box mảnh phải được kiểm tra như giả thuyết; nếu GPT không có confidence phù hợp, quy định rõ trọng số WBF. Không tự biến ngưỡng góc 15° và khoảng hở 1,5 bề rộng sợi thành luật đã được xác nhận.	Sửa: phân biệt so sánh chính và nhánh khám phá; làm rõ WBF	P1
F06	Không dùng Qwen để tìm defect. Qwen chỉ được dùng tìm dải cáp và kết hợp SAM 3 nếu EXP-015 đạt. Xác minh vùng bằng Qwen là tùy chọn riêng. Nếu khách không cho gửi ảnh ra GPT API, pipeline phải chạy được bằng model nền và các thành phần local đã được kiểm chứng.	Sửa nhẹ: ghi rõ nhánh không dùng GPT	P1
F07	GPT trả thuộc tính theo JSON Schema với yes/no/unclear và bằng chứng. T1–T10 cùng T11a/T11b phải được định nghĩa rõ là 12 trường đầu ra nếu hai trường T11 được tách riêng. Các luật phân lớp chỉ là giả thuyết đến khi N1 đo; K21 không phải luật chuyên gia. Bent ↔ spaced luôn uncertain trong phiên bản hiện tại. Class card phải phân biệt nội dung lấy từ S1, nội dung đo và suy luận; không gọi định nghĩa do dự án tự viết là định nghĩa chính thức của Hydro.	Sửa: khóa số trường và nguồn gốc từng luật	P0
F08	Quyết định có đưa tên bảy lớp vào lượt 2 bằng N1; so M1b và M2 trên cùng crop, fold, anchor và điều kiện.	Giữ nguyên	—
F09	Quyết định từ điển phủ quyết hay phải trùng bằng N1. Chỉ áp dụng từ điển với những từ đã xác minh; từ mơ hồ không tự động biến thành nhãn cứng.	Giữ nguyên	—
F10	Máy đo cỡ từ mask/OBB và bề rộng sợi đo tại chỗ; lưu nguồn đo, sai số và cờ chất lượng. Mask kém thì không dùng kích thước suy ra. Trước khi có mask, GPT chỉ so thô T9/T10 và phải ghi size_source: vlm_coarse.	Giữ nguyên	—
F11	Confidence GPT không được dùng làm luật quyết định hoặc thay thế đánh giá thực nghiệm.	Giữ nguyên	—
F12	Lượt 2 gửi ảnh gốc thu nhỏ có khung cùng crop; khung không che vùng cần nhìn. Lưu kích thước ảnh và phép biến đổi tọa độ.	Giữ nguyên	—
F13	So sánh 0 và 3 anchor/lớp; 3 anchor phải đến từ 3 nhóm vết độc lập thuộc phần train của fold. Không lấy từ fold đang chấm hoặc hai video LineVue cách ly. Ghi mã nhóm và lý do chọn từng anchor.	Giữ nguyên	—
F14	Chạy lượt 2 ba lần. Vì F07 tách T11 thành T11a/T11b, phải thống nhất số trường dùng để tính bất đồng: 12 trường, hoặc quy định rõ trường nào không tham gia phép tính. Nếu dùng ngưỡng ≥3 trường bất đồng giữa bất kỳ hai lượt thì ghi rõ cách xử lý unclear, cách đếm bất đồng và đăng ký trước N1. Không mặc định đa số là đúng.	Sửa: F07 có 12 trường, F14 hiện ghi 11	P0
F15	SAM 3 từ box là mốc mask. Đo mIoU và thời gian sửa mask; so box nguồn GPT, model và chuyên gia trên Hydro. Chỉ thử train segmentation nếu có mask Hydro hợp lệ, đã kiểm chất lượng và tách khỏi phần chấm.	Giữ nguyên	—
F16	Tách A (vị trí), B (lớp), G (geometry), C (toàn chuỗi). Box dùng phép ghép 1–1, IoU 0,5 theo FID-000. Mask phải có metric mask riêng; OBB phải có metric geometry riêng, không mặc định box IoU là thước đo cho cả ba. FP trên confirmed_clean phải gọi là báo động giả theo tập sạch vận hành do người duyệt xác nhận, không phải FP ground truth độc lập. Khóa phiên bản FID-000 tương ứng trước khi chấm.	Sửa: FID-000 v0.6/v0.7 và metric box/mask/OBB chưa thống nhất	P0
F17	Tách bốn loại bất định: model, người duyệt, chưa có luật chuyên gia và ngoài phạm vi. Mỗi loại có mã lý do và nguồn tạo; nhãn chưa phân xử không vào train.	Giữ nguyên	—
F18	K17 = 11/20 là kết quả bài kiểm lớp trên Hydro, chỉ báo cáo cạnh kết quả Hydro. Không suy ra độ đúng của nhãn LineVue. Độ khớp người duyệt với chuyên gia trên LineVue ghi “chưa đo”.	Giữ nguyên	—
F19	Giữ hai video cách ly _09 và _14; ghi rõ người duyệt từng xem/vẽ chúng ở dự án trước nên không gọi phần chấm của người này là độc lập hoàn toàn. Quy tắc chọn cụm phải xử lý rõ cả cụm ≤30, 31–90 và >90 khung trước khi trích ảnh.	Sửa: bổ sung khoảng cụm 31–90 chưa có quy tắc	P1
F20	Không có chuyên gia và không vẽ gold. Khi nói đến lớp trọng yếu, báo số nhóm vết độc lập và số video. Điều kiện ≥30 vết và ≥2 video chỉ áp dụng cho nhãn đã được người duyệt kiểm theo quy trình vận hành; không gọi đó là bằng chứng chuyên gia. Nếu lớp không đủ số lượng thì không làm cổng riêng cho lớp đó.	Sửa: giới hạn ý nghĩa của “lớp trọng yếu”	P1
F21	N-1 ghi nhận các vị trí nghi lỗi trước khi xem đề xuất; gọi là tập điểm đánh dấu trước đề xuất, không gọi là gold. N-2 kiểm đề xuất từ model Hydro và GPT, ẩn nguồn; ghi giữ/xóa/sửa/đổi lớp/uncertain và điểm mới human_added. N-3 chỉ báo độ phủ của đề xuất so với điểm đã đánh dấu, tỷ lệ thêm mới và bất đồng vận hành. Không gọi kết quả này là recall thật của model hoặc độ đúng lớp, vì không có ground truth độc lập. Ghi rõ người duyệt đã từng xem video.	Sửa: đổi tên và giới hạn kết luận của N-1/N-3	P0
F22	_09 dùng một lần cho nghiệm thu vận hành; _14 dùng một lần sau khi khóa model, prompt, threshold và pipeline. Cả hai là tập cách ly khỏi train/anchor/prompt. Gọi _14 là holdout vận hành đã niêm phong, không gọi là gold độc lập.	Sửa nhẹ: làm rõ ý nghĩa holdout	P1
F23	ngoai_pham_vi không có lớp và không train. confirmed_clean nghĩa là người duyệt xác nhận sạch theo quy trình, không phải sạch tuyệt đối. So sánh với phân bố Hydro chỉ là cảnh báo. Tên nhãn báo khách phải thể hiện đây là nhãn vận hành do người không chuyên kiểm đề xuất model.	Giữ nguyên	—
F24	Không có chuyên gia, không thuê chuyên gia. Không tuyên bố LineVue đã được chuyên gia xác nhận hoặc là gold chuyên gia.	Giữ nguyên	—
F25	Đo thời gian trên hai tập ảnh khác nhau, cân bằng theo video/cụm và độ khó, có phân công ngẫu nhiên và đảo thứ tự. Tuy nhiên, baseline vẽ tay từ đầu đang mâu thuẫn QĐ 57 “không vẽ lại”. Chỉ được thực hiện baseline này nếu Andy phê duyệt ngoại lệ riêng, giới hạn rõ là benchmark và không đưa nhãn vào train. Nếu không có ngoại lệ, chỉ đo thời gian kiểm/sửa nháp và không tuyên bố đã chứng minh tiết kiệm 20% so với vẽ tay.	Sửa: cần quyết định rõ có ngoại lệ cho baseline hay không	P0
F26	Khóa công thức thời gian và tiêu chí thắng trước khi chạy. Chỉ tuyên bố tiết kiệm ≥20% nếu có baseline vẽ tay hợp lệ và cận trên KTC của chênh lệch thời gian nằm dưới −20%. Nếu không có baseline được phép, chỉ báo phút/ảnh và các thao tác sửa; không kết luận tiết kiệm ≥20%. human_added và độ phủ so điểm đánh dấu trước đề xuất là chỉ số vận hành, không thay thế recall thật. Kết quả pilot 10–20 ảnh không được coi là bằng chứng chắc chắn.	Sửa: phụ thuộc quyết định F25 và giới hạn N-1	P0
F27	H6 chỉ dùng nháp để người kiểm/sửa; nhãn chưa duyệt không vào train; log mọi thay đổi lớp và lý do. Không tự nhận nháp trong giai đoạn này. Không đặt cổng recall theo lớp trên LineVue khi không có nhãn độc lập theo lớp. Chỉ báo chỉ số theo lớp khi dữ liệu vận hành đủ điều kiện; không gọi chúng là recall ground truth.	Sửa: bỏ tuyên bố cổng recall theo lớp không thể đo	P0
F28	Giữ thứ tự đợt 0–3, nhưng phải bổ sung việc chạy GPT trên _09 nếu F21 yêu cầu GPT là nguồn đề xuất thứ hai; N2 GPT trên Hydro không tự tạo ra đề xuất GPT trên LineVue. Chỉ train lại sau khi điều kiện F32 đạt. Không chạy đồng thời hai nhánh chưa có quyết định.	Sửa: đồng bộ F21, F32 và lịch chạy GPT LineVue	P0
F29	N1 dùng box chuyên gia Hydro, fold khóa. So sánh chính đăng ký trước M2 với M1; các nhánh khác là khám phá. Báo top-1 macro trên toàn mẫu, tính uncertain là sai trong chỉ số này; đồng thời báo độ đúng trên phần không uncertain, độ phủ, confusion matrix, nhất quán ba lượt và độ đúng từng thuộc tính. Anchor chỉ lấy từ train fold. Ghi số crop, lần gọi, model/version, token và chi phí thực tế.	Sửa nhẹ: nhấn mạnh khóa thiết kế và không chọn kết quả tốt nhất trong nhiều nhánh	P1
F30	Khách khác miền như lò hơi/thiết bị nằm ngoài FID hiện tại. Chỉ giữ định hướng tái sử dụng hạ tầng; thay bộ lớp là dự án/quyết định riêng.	Giữ nguyên	—
F31	Chọn ảnh chủ động cho Stage 1 theo mức không chắc và độ đa dạng video; tránh khung gần trùng. Không lấy ảnh từ _09, _14 hoặc tập đã niêm phong để đưa vào train. Ghi vào FID-009.	Sửa nhẹ: thêm điều kiện bảo vệ holdout	P1
F32	Đếm số nhãn theo nhóm vết độc lập/lớp, không theo số ảnh. Các mức 0, 1–5, 10–30 và ≥30 là dải định hướng ban đầu; quyết định train/fine-tune phải dựa vào EXP-004, số video, chất lượng nhãn và đường học. Không tự động train chỉ vì đạt một ngưỡng số lượng.	Sửa nhẹ: nhấn mạnh ngưỡng không phải luật tự động	P1

CHƯA — còn P0
Các P0 phải giải quyết trước khi thực hiện: F02, F03, F07, F14, F16, F21, F25, F26, F27, F28.

Tôi không thêm F33 vì các vấn đề có thể được xử lý ngay trong các dòng hiện có.

Q1. Kiểm 16 dòng VÒNG B
Mã	Kết luận	Lý do + bằng chứng	Mức
F03	SỬA	5-fold là quy trình đánh giá; cần chỉ rõ checkpoint cuối dùng cho LineVue. K14 chưa có kết quả Hydro→LineVue.	P0
F05	SỬA	K2 chứng minh ×2 là mốc có căn cứ, không phải tối ưu. K5 cho thấy chia vùng tăng recall nhưng FP tăng ×4. Phải đăng ký so sánh chính và tránh biến các ngưỡng nối box thành luật đã được xác nhận.	P1
F07	SỬA	K18 xác nhận Hydro không công bố định nghĩa lớp đầy đủ; K21 là đo ngược. T11a/T11b làm số trường tăng từ 11 lên 12 nếu đếm riêng.	P0
F13	ĐỒNG Ý	Ba anchor từ ba nhóm vết độc lập tốt hơn ba ảnh liên tiếp của cùng vết. Không dùng fold đang chấm là đúng. K10 không ủng hộ kNN làm bộ gọi tên chính.	P1
F14	SỬA	F07 tách T11 thành hai trường, nhưng F14 vẫn tính 11 thuộc tính. Đây là lỗi schema và logic đếm.	P0
F19	SỬA	K22 xác nhận người duyệt từng xem/vẽ hai video. Không thể gọi điểm đánh dấu là độc lập hoàn toàn. Quy tắc lấy cụm còn bỏ ngỏ khoảng 31–90 khung.	P1
F20	SỬA	K20 cho biết số video và nhóm vết là yếu tố quan trọng. Điều kiện ≥30 và ≥2 video chỉ cho phép gọi lớp là đủ điều kiện vận hành, không chứng minh chuẩn chuyên gia.	P1
F21	SỬA	N-1 không phải gold; chỉ là vị trí người duyệt đánh dấu trước khi thấy đề xuất. Không có căn cứ gọi tỷ lệ khớp với nó là recall thật. K22 còn có lịch sử người duyệt đã xem ảnh.	P0
F22	SỬA	Khóa một lần đọc _09 và _14 là đúng. Nhưng _14 phải được gọi là holdout vận hành, không phải gold độc lập.	P1
F25	SỬA	Baseline vẽ tay từ đầu xung đột trực tiếp với QĐ 57 không vẽ lại. Cần quyết định ngoại lệ hoặc bỏ tuyên bố tiết kiệm so với vẽ tay.	P0
F26	SỬA	Chưa thể xác nhận luật thắng nếu baseline vẽ tay bị cấm và N-1 không phải ground truth. Công thức CONS-026 §4.17.3 cũng cần được đưa nguyên văn vào EXP-006 để kiểm.	P0
F27	SỬA	Cổng theo từng lớp cần recall/độ đúng theo lớp, nhưng F21 không tạo nhãn chuẩn độc lập theo lớp. Không thể dùng N-1 để chứng minh điều đó.	P0
F28	SỬA	F21 cần GPT và model Hydro cùng đề xuất trên LineVue; F28 mới ghi N2 GPT trên Hydro. Đồng thời train lại phải phụ thuộc F32.	P0
F29	SỬA	M2 vs M1 là so sánh chính hợp lý. Phải khóa trước điều kiện chạy và báo cả kết quả tính uncertain là sai lẫn độ phủ; không chọn nhánh tốt nhất sau nhiều thử nghiệm.	P1
F31	SỬA	Chọn ảnh không chắc và đa dạng video là hợp lý, nhưng phải loại holdout khỏi active learning.	P1
F32	SỬA	Đếm theo nhóm vết độc lập là đúng. Các ngưỡng phải được coi là dải giả thuyết đến khi EXP-004 xác nhận.	P1

Q2. Trong 16 dòng CHỐT, có lỗi P0 không?
Có hai dòng cần sửa P0:
- F02: Q-C hiện hỏi người không chuyên có làm trôi chuẩn chuyên gia Hydro không. Nhưng QĐ 57 không có chuyên gia và không tạo gold LineVue. Dự án không thể chứng minh người duyệt giữ đúng chuẩn chuyên gia chỉ bằng cách so với chính các đề xuất model.
- F16: Đang gom box, mask và OBB vào G nhưng chưa khóa metric riêng cho từng loại. Đồng thời PHẦN H đang dự kiến mở FID-000 v0.7 để sửa score_mask, trong khi F16 nói luật ghép đã khóa ở v0.6. Hai trạng thái này phải thống nhất trước khi code.
Các dòng CHỐT còn lại không có lỗi P0 đủ căn cứ để yêu cầu mở lại trong lần kiểm này.
Q3. F21 + F26 có lỗ hổng P0 nào không?
Có. Đây là vấn đề quan trọng nhất của bản v0.3.

N-1 đánh dấu vị trí trước khi người duyệt thấy đề xuất. Cách này giúp giảm ảnh hưởng trực tiếp từ đề xuất model, nhưng không tạo ra ground truth:
1. Người duyệt đã từng xem hai video theo K22.
2. N-1 không có box chuẩn, không có lớp.
3. N-2 mới kiểm đề xuất từ model và GPT.
4. N-3 so đề xuất với điểm đánh dấu của một người, không so với toàn bộ defect đã được xác nhận độc lập.
Vì vậy, N-3 có thể đo độ phủ của đề xuất so với điểm người duyệt đã đánh dấu, nhưng không thể gọi là recall thật. Nó cũng không thể chứng minh độ đúng của lớp.
Cách sửa mà không cần vẽ gold hoặc thuê chuyên gia
- Giữ N-1, nhưng đổi tên thành pre-proposal reviewer marks.
- N-2 giữ nguyên việc ẩn nguồn đề xuất và ghi đầy đủ thao tác sửa.
- N-3 báo: tỷ lệ đề xuất trùng điểm đã đánh dấu, số human_added, số box giữ/xóa/sửa và thời gian xử lý.
- Thêm một tập ảnh lặp nhỏ, chọn ngẫu nhiên, để đo độ nhất quán của chính người duyệt khi áp dụng lại quy tắc sau một khoảng thời gian. Chỉ gọi đây là intra-rater consistency, không phải độ chính xác chuyên gia.
- Không dùng các chỉ số trên để tuyên bố recall tuyệt đối hoặc expert agreement.
Hệ quả đối với F26: nếu không có baseline vẽ tay hợp lệ và không có recall độc lập, không thể đồng thời tuyên bố “tiết kiệm ít nhất 20% giờ người và không giảm recall”. Phải tách hai tuyên bố này, hoặc có quyết định ngoại lệ cho benchmark vẽ tay.
Q4. Các mâu thuẫn trong bảng và với mục “Không nhận”
Tôi thấy 8 điểm cần xử lý:
1. F07 ↔ F14: T11 đã tách thành T11a/T11b nhưng F14 vẫn tính 11 thuộc tính. Phải thống nhất schema.
2. F02 ↔ F21/F24: Q-C hỏi về giữ chuẩn chuyên gia trong khi không có chuyên gia, không có gold LineVue.
3. F21 ↔ cách diễn giải recall: N-1 không phải gold nhưng N-3 lại được dùng như mẫu số để tính recall.
4. F25 ↔ QĐ 57: F25 yêu cầu baseline vẽ tay; QĐ 57 nói không vẽ lại.
5. F26 ↔ F25/F21: F26 cần baseline và recall để xác nhận thắng, nhưng cả hai nguồn so sánh đều bị giới hạn như trên.
6. F27 ↔ F20/F21: F27 yêu cầu cổng theo lớp trọng yếu, nhưng F21 không tạo ground truth theo lớp để đo recall LineVue.
7. F28 ↔ F21: F21 yêu cầu GPT + model Hydro đề xuất trên _09; F28 chỉ nói N2 GPT tìm vùng trên Hydro. Cần ghi rõ lần chạy GPT trên LineVue.
8. F28 ↔ F32: F28 nói sau lô sửa đầu sẽ train lại, trong khi F32 yêu cầu đủ số nhóm vết độc lập và chất lượng nhãn mới train.
Ngoài ra, F16 còn có xung đột phiên bản FID-000 v0.6/v0.7 như đã nêu ở Q2.

Với mục §5 “Không nhận”: tôi đồng ý không dùng nhãn LineVue v1.5, không yêu cầu chuyên gia, không biến K17 thành trần model và không đặt recall giảm 0,05 trên lô sửa. Tuy nhiên, không được thay “recall trên gold” bằng “recall so điểm người duyệt đánh dấu” rồi vẫn gọi đó là recall ground truth. Như vậy là đưa lại cùng vấn đề dưới một tên khác.
Q5. Báo cáo còn bỏ sót ý quan trọng nào không?
Có ba điểm nên bổ sung hoặc ghi rõ hơn:

1. Đường chạy khi khách không cho phép gửi ảnh ra GPT API — P1

Bối cảnh nói khách mới có thể không cho gửi dữ liệu ra ngoài. K9 cho thấy Qwen tự tìm vùng rất yếu. F06 mới nói Qwen tìm dải cáp, chưa mô tả rõ pipeline local-only khi GPT bị cấm.

Cần ghi rõ:
- Model nền local là nguồn box chính.
- Qwen chỉ tham gia bước đã qua EXP-015.
- Nếu không có nguồn nháp local đạt cổng, không được âm thầm chuyển ảnh khách lên GPT.
2. Tách đánh giá phát hiện, gọi tên và toàn chuỗi — P1

Đây là ý quan trọng từ ba vòng tư vấn. K11 cho thấy cả chuỗi chỉ đạt 8% đúng chỗ + đúng tên, trong đó 77% vết mất ở bước tìm vùng. F29 xử lý gọi tên, F05 xử lý tìm vùng, nhưng báo cáo tổng kết cần giữ rõ ba kết quả riêng:
- Tìm đúng vùng.
- Gọi đúng lớp trên vùng đúng.
- Toàn chuỗi và giờ sửa.
Không để điểm gọi tên cao che lấp việc model bỏ sót phần lớn vết.

3. Trigger retrain Stage 2 — P1

F32 nói số vết độc lập cần có để train; F28 nói sẽ train lại sau lô sửa đầu. Nhưng vẫn cần chỉ rõ điều kiện kích hoạt retrain theo số nhãn mới, độ đa dạng video và bằng chứng đường học EXP-004. Không nên tự động retrain chỉ vì vừa hoàn thành một lô.

Quyết định verify cuối
CHƯA SẴN SÀNG THỰC HIỆN
Tôi muốn nhấn mạnh ba vấn đề cần Andy quyết định hoặc sửa dứt điểm trước khi Claude viết FID:
1. QĐ 57 và F25: có cho phép một benchmark vẽ tay riêng hay không? Nếu không, phải bỏ tuyên bố đã chứng minh tiết kiệm ≥20% so với vẽ tay.
2. F21 và F26: chấp nhận đây chỉ là đánh giá vận hành dựa trên người duyệt, không phải gold/recall ground truth.
3. F02 và F27: không được tuyên bố người duyệt giữ chuẩn chuyên gia hoặc model đạt recall theo lớp trên LineVue khi không có dữ liệu tham chiếu độc lập để chứng minh.
Đánh giá độ tin cậy: cao đối với các mâu thuẫn logic F07/F14, F25/QĐ 57, F21/F26 và F28/F32; trung bình đối với việc lựa chọn metric cuối cho mask/OBB và cấu hình checkpoint triển khai vì cần đối chiếu FID-000 cùng cấu hình code thực tế.

Tôi khuyến nghị sửa đúng các điểm trên trong CONS-028 v0.3 rồi mới chuyển trạng thái APPROVED. Không nên viết FID trước khi ba vấn đề quyết định về phép đo và phạm vi được giải quyết. GUI_AI_KIEM_LAN_2_CONS028_NGUYEN_VAN.md