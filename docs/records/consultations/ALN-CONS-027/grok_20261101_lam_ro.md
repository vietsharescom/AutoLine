Q1. Bảng kiểm F01–F30





























































































































































































































MãKết luậnNếu SỬA: nội dung thay (viết hẳn câu mới)Lý do + bằng chứng (mã K trong 1.2, hoặc nguồn ngoài có tên / năm)MứcF01ĐỒNG ÝGiữ khung James hợp lý; chỉ đổi nội dung ô khi model nền qua cổng là đúng hướng.P1F02ĐỒNG Ý4 câu Q-A đến Q-D đúng trọng tâm, phục vụ mục tiêu giảm giờ người.P0F03SỬAModel nền = RF-DETR Small, train 5-fold trên Hydro đã chuẩn hoá ảnh… 2 đầu ra (defect + 7 lớp). Báo kết quả trên LineVue dưới tên ZERO_SHOT_PRETRAINED. Chỉ thành nguồn nháp khi qua cổng F27. GPT là nguồn phụ, hợp nguồn với model nền; mỗi box ghi proposal_source. Bắt buộc đo Hydro→LineVue trước khi gọi là nguồn nháp tiềm năng (K14).K12 (RF-DETR Hydro F1 0,64–0,66, long scratch 0,18, bent 0,00); K14 (chưa có số Hydro→LineVue). Không đo domain shift thì không biết model nền có dùng được.P0F04ĐỒNG ÝLưu checkpoint + nguồn + phiên bản nhãn + phép chia là chuẩn mực.P1F05SỬAGPT lượt 1 (tìm vùng): cắt dải cáp + ×2 mặc định; prompt trung tính — quét cáp từ đầu tới cuối, liệt kê mọi vết kể cả nhẹ/nhỏ, không giới hạn số, không bỏ ứng viên vì chưa rõ loại, không có tên lớp, giữ câu “chỉ xét cáp, bỏ nền/kẹp/bu lông”; JSON bbox, visual_description, visibility. Thí nghiệm N2 so: nguyên khung · ×1 · ×2 · ×3 · cửa sổ chồng lấn có hợp box (thay chia đoạn K5) · prompt cũ vs mới · tô nền chỉ là nhánh đối chứng. Thêm nhánh: cắt dải cáp + cửa sổ chồng lấn 30–50 %.K2 (×2 tốt hơn nguyên khung), K3 (số box thấp, 1/3 ảnh 0 box), K5 (chia đoạn tăng R nhưng FP×4). Cửa sổ chồng lấn có hợp box hợp lý hơn chia đoạn cứng.P0F06ĐỒNG ÝK9 rõ: Qwen tự tìm vùng rất yếu (F1 0,01–0,19). Chỉ dùng tìm dải cáp + xác minh là đúng.P0F07SỬAGPT lượt 2 trên crop từng vùng trả thuộc tính nhìn thấy… 11 thuộc tính T1–T11… Luật cố định (từ bảng K21) suy ra lớp… Kết quả là suggested_class — người chọn lớp cuối trong CVAT. Từ điển… Thêm: luật phải có bản ghi rõ “chưa có luật chuyên gia cho cặp bent ↔ spaced” (K21) và xử lý mặc định uncertain.K21 ghi rõ “cặp bent ↔ spaced không có luật phân xử của chuyên gia”. Nếu không ghi rõ, luật sẽ giả tạo sự chắc chắn. K18: chuyên gia Hydro cũng cần nhiều vòng mới thống nhất.P0F08(c)Đo cả (a) và (b) trong N1 rồi chọn theo số.Không có số nào cho thấy GPT chọn thẳng 7 lớp tốt hơn hay kém hơn thuộc tính + luật (K6–K8). Đo cả hai trong N1 là cách duy nhất tránh đoán.P0F09(c)Đo cả (a) và (b) trong N1 (so độ phủ % không uncertain và độ đúng).K8: chỉ 28/51 từ có trong bảng. Từ điển còn mỏng → (a) hoặc (b) thuần đều có rủi ro. Đo cả hai.P0F10ĐỒNG ÝKích thước đo từ mask/OBB đúng hướng hơn hỏi GPT. K21 là số đo thực nghiệm, chưa phải luật chuyên gia → N1 kiểm là cần.P1F11ĐỒNG ÝConfidence tự khai của GPT thường không tin cậy trong thực tế detection.P1F12ĐỒNG ÝGiữ ngữ cảnh bằng ảnh gốc thu nhỏ + crop là hợp lý.P2F13ĐỒNG ÝK10: kNN ảnh mẫu trên LineVue kém hơn baseline “3 lớp đông nhất”. Không dùng kNN là đúng. Ảnh mẫu chỉ hỗ trợ lượt 2 GPT.P0F14SỬAỔn định tên: chạy lượt 2 3 lần + gộp qua khung kề cùng vết; đa số ≥ 2/3 thì nhận, không thì uncertain. Thêm: nếu 3 lần trả thuộc tính khác nhau nhiều → ghi uncertain ngay, không ép đa số.K20 (70,7 % cặp khung liền kề gần trùng) hỗ trợ gộp khung kề. Nhưng thuộc tính có thể nhiễu → không nên ép đa số khi bất đồng lớn.P1F15ĐỒNG ÝK15: mask từ box chuyên gia chỉ mIoU 0,483. Ưu tiên tìm vùng hơn mask là đúng.P1F16ĐỒNG ÝTách A/B/G/C rõ ràng, IoU 0,5 + bootstrap theo nhóm vết + ngưỡng ~30 vết là chuẩn.P0F17ĐỒNG Ý4 loại bất định ghi riêng là cần thiết, đặc biệt với K18 và cặp bent↔spaced.P0F18ĐỒNG ÝK17 (11/20) là giới hạn thực tế của gold LineVue ở mức lớp. Phải báo cạnh mọi số.P0F19ĐỒNG ÝCách chọn khung giữa cụm + giới hạn 2 khung/cụm lớn là thực tế với 1 người.P1F20ĐỒNG ÝĐếm trước khi khoá + định nghĩa lớp trọng yếu ≥~30 vết độc lập là đúng.P0F21SỬAGold LineVue — trước khi vẽ: người vẽ làm pilot luật vẽ + 9 câu hay nhầm + bài kiểm box Hydro mới. Vẽ mù… Thêm bắt buộc: sau khi vẽ xong bản đầu, chọn ngẫu nhiên 50–80 vết gửi 1 chuyên gia ngoài (hoặc ít nhất 1 người có kinh nghiệm cáp) rà lại trước khi khoá sha256.K17 (chỉ 11/20 khớp) + K18 (chuyên gia cũng khó thống nhất). Gold do người không chuyên vẽ mù có rủi ro cao về chất lượng chuẩn. F24 để sau là quá muộn.P0F22ĐỒNG ÝTách _09 = gold cổng, _14 = holdout bàn giao là đúng.P0F23ĐỒNG ÝCờ ngoai_pham_vi + kiểm hình box so Hydro là hợp lý.P1F24SỬAThuê chuyên gia cáp rà subset 100–150 vết gold: làm ngay sau khi có bản gold đầu (trước khoá sha256), không để sau.Liên quan trực tiếp F21 + K17. Chất lượng gold là cổng của mọi cổng sau.P0F25ĐỒNG ÝĐo giờ trên ảnh train, chéo 2 phiên ≥1 tuần, đếm thao tác bằng code là thiết kế tốt.P0F26ĐỒNG ÝLuật thắng −20 % giờ + recall giảm ≤0,05 lớp trọng yếu + INCONCLUSIVE là rõ ràng.P0F27SỬAH6 có cổng… Bật “sửa nháp” khi qua 3 cổng… Thêm: cổng A (tìm vùng) phải đạt trên cả lớp trọng yếu của LineVue, không chỉ macro; và phải có số Hydro→LineVue (K14) trước khi bật.Không có số domain shift (K14) thì không biết model nền có tìm được vết trên LineVue.P0F28SỬAThứ tự: Đợt 0 (ngay) gold LineVue (F19–F23 + F21 sửa + F24 sớm) + mốc giờ vẽ tay. Đợt 1 N1 gọi tên trên Hydro. Đợt 2 N2 GPT tìm vùng trên Hydro. Đợt 3 model nền Hydro 5-fold + đo ngay Hydro→LineVue trên gold cổng (Q-A). Đợt 4 đường học thêm vết LineVue + giờ người. Sau SAM 3 ảnh mẫu, open-vocab, N1 trên LineVue. Luật dừng N1 giữ nguyên.Gold LineVue là đường găng (mọi kết luận LineVue chờ thước này). Đo Hydro→LineVue phải sớm vì K14 trống.P0F29ĐỒNG ÝThiết kế N1 đầy đủ, tiêu chí ghi trước, ngân sách ~2–3 USD hợp lý.P0F30ĐỒNG ÝCách làm cho khách khác miền đúng hướng.P2Q2. Số trong bảng F mâu thuẫn với 1.2
F03 / F27 vs K14: Gọi model nền Hydro là nguồn nháp tiềm năng trên LineVue trong khi chưa có bất kỳ số Hydro→LineVue nào.
F07 / luật vs K21: Bảng K21 ghi rõ “cặp bent ↔ spaced không có luật phân xử của chuyên gia”, nhưng F07 trình bày luật như đã đủ.
F13 vs K10: Đúng hướng (không dùng kNN), không mâu thuẫn.
F21 vs K17: Không mâu thuẫn số, nhưng bỏ qua mức độ rủi ro của K17 (chỉ 11/20).
Q3. Hai dòng F mâu thuẫn nhau
F21 (“để sau” chuyên gia rà) mâu thuẫn với F24 và với mục tiêu “người không chuyên duyệt có làm trôi chuẩn chuyên gia không” (Q-C trong F02). Nếu gold do người không chuyên vẽ mà không rà sớm thì Q-C không trả lời được.
F03 (model nền thành nguồn nháp khi qua cổng) vs F28 (đo Hydro→LineVue chỉ ở đợt 3): Cổng cần số domain shift sớm hơn.
Q4. Thiếu gì quan trọng (tối đa 5)
Đo Hydro→LineVue ngay (thêm vào F03 hoặc F28 đợt 3 sớm) — K14 trống hoàn toàn.
Rà chuyên gia subset gold sớm (sửa F21 + F24) — K17 + K18.
Xử lý tường minh cặp bent ↔ spaced trong luật F07 (ghi uncertain mặc định).
Ngưỡng cụ thể cho “đủ để kết luận” lớp trọng yếu trên LineVue (F20 mới chỉ nói ≥~30).
Cách hợp box khi cửa sổ chồng lấn (F05) — cần mô tả thuật toán NMS / weighted merge trước khi code.
Q5. Thứ tự F28
Không tối ưu cho 1 người + GPU 6 GB + ngân sách GPT nhỏ.

Thứ tự đề xuất:
Đợt 0: Gold LineVue (F19–F23 + sửa F21 + F24 sớm) + mốc giờ vẽ tay.
Đợt 1: N1 (F29) trên Hydro.
Đợt 2: N2 tìm vùng GPT (F05) trên Hydro.
Đợt 3: Train RF-DETR Hydro 5-fold → đo ngay ZERO_SHOT_PRETRAINED trên gold LineVue (Q-A).
Đợt 4: Đường học thêm vết LineVue + thí nghiệm giờ người (F25).
Sau: SAM 3, open-vocab, N1 trên LineVue.
Lý do: Gold là đường găng tuyệt đối; domain shift (K14) phải biết sớm trước khi đầu tư nhiều vào model nền.Q6. Rủi ro lớn nhất
Gold LineVue do người không chuyên vẽ mù (F21) mà không rà chuyên gia sớm — vì K17 chỉ khớp 11/20 và K18 cho thấy ngay cả chuyên gia Hydro cũng khó thống nhất luật lớp.
----------
1. Q5 / F28

Chỉ khác F24 (đưa rà chuyên gia lên đợt 0 trước khi khoá sha256). Các điểm còn lại của thứ tự tôi đề xuất trùng với F28 đã sửa nhẹ (đo Hydro→LineVue ngay trong đợt 3).2. F03 / F27

Khi chưa có gold LineVue, đo trước trên tập tạm: lấy 50–80 ảnh LineVue đã có nhãn cũ v1.5 (chỉ dùng để tham chiếu domain shift, không dùng làm gold hay train). Báo F1/R theo lớp (đặc biệt long scratch + crushed) dưới tên ZERO_SHOT_PRETRAINED_REF. Chỉ mang tính cảnh báo sớm, không thay cổng F27.3. F21 / F24

Chọn 80–100 vết. Lý do: đủ để ước lượng tỷ lệ sai lớp có KTC thô, vẫn nằm trong khả năng thuê 1–2 ngày chuyên gia ngoài.

Nếu không thuê được: phương án thay thế do 1 người = chủ dự án tự làm lại bài kiểm 40 box Hydro giấu lớp (mở rộng K17) + vẽ lại 30 vết LineVue sau ≥ 5 ngày, tính kappa; nếu kappa < 0,6 thì tạm khoá gold với cờ “độ tin cậy thấp – chưa rà chuyên gia”.4. F14

“Thuộc tính khác nhau nhiều” = số thuộc tính T1–T11 lệch (yes/no/unclear khác nhau) ≥ 3 giữa bất kỳ 2 trong 3 lượt → ghi uncertain ngay, không lấy đa số.5. Q4 mục 5 (cửa sổ chồng lấn – F05)

Dùng WBF (Weighted Boxes Fusion) với IoU ngưỡng 0,45–0,55.

Với box mảnh dài bị cắt biên: sau WBF, chạy thêm bước nối các box cùng hướng (góc OBB lệch < 15°) và khoảng cách đầu-đuôi < 1,5× bề rộng sợi → hợp thành 1 box dài; nếu không nối được thì giữ nguyên và gắn cờ edge_cut.