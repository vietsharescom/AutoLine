Q1.

Quan điểm: Nguyên nhân khả dĩ nhất là kết hợp (ii) định nghĩa chưa kiểm + (iii) crop/độ phân giải chưa đủ chi tiết. Dấu hiệu GPT trả unclear nhất quán ở “chảy dính / ép bẹp / lớp dưới / khe / vật bám” nghiêng mạnh về (iii) hơn là giới hạn thuần túy của VLM.

Lý do: Trên Hydro (có chuyên gia) crushed và bent đã yếu (10/29 và 2/15). M2 không gọi được tên chủ yếu vì unclear ở đúng các câu quyết định hình dạng nhỏ. Vết LineVue trung vị 27,8 px càng làm vấn đề crop rõ hơn.

Cách kiểm rẻ nhất: Giữ nguyên box, chỉ đổi cách cắt (crop sát hơn theo bề rộng sợi + phóng lớn hơn) rồi chạy lại M1 trên cùng 29 crushed + 15 bent Hydro. Nếu số đúng tăng rõ → (iii) đúng. Song song viết luật phân biệt crushed ↔ long scratch.

Nguồn: Bảng nhầm lớp N1 + lý do M2 fail (§1.2 d).

Độ tin cậy: Cao.

Chỗ có thể sai: Bạn đang xếp crop lên đầu (đúng), nhưng vẫn chưa kiểm định nghĩa lớp — hai việc phải làm song song, không tuần tự.
Q2.

Quan điểm: Thứ tự mới (crop → luật → anchor) hợp lý hơn bản trước. Tín hiệu M2 đúng 17/29 crushed đáng chú ý nhưng không nên đưa 1 câu thuộc tính vào M1 theo cách hậu nghiệm.

Lý do: Không còn dữ liệu Hydro chưa dùng để kiểm độc lập. Nếu thêm câu “ép bẹp” vào M1 rồi đo lại trên cùng 29 vết → số đẹp giả. Cách sạch: viết luật đầy đủ (không chỉ 1 câu), kiểm mù trên bài kiểm người (như bent↔spaced), rồi mới đưa vào prompt.

Kỹ thuật khác cho vết nhỏ trên kết cấu lặp: Crop đa tỷ lệ (1×, 1,5×, 2× bề rộng sợi) gửi cùng lúc; hoặc gửi ảnh gốc thu nhỏ + crop lớn + crop cực sát. Anchor rủi ro rò fold và GPT “nhớ ảnh” thay vì học hình dạng.

Nguồn: Tín hiệu M2 crushed + nguyên tắc chống hậu nghiệm.

Độ tin cậy: Cao.

Chỗ có thể sai: Bạn muốn “thêm 1 câu thuộc tính” vì thấy số đẹp — đó chính là hậu nghiệm.
Q3.

Quan điểm: Dùng bảng precision ngược (khi GPT gọi X thì chuyên gia cũng X) để quyết định hiển thị là hợp lý tạm thời. Ngưỡng < 0,70 hoặc n < 15 → hiện danh sách ứng viên (không chọn sẵn) là chấp nhận được.

Lý do: Precision ngược của crushed 0,45 và bent 0,15 cho thấy khi GPT nói “crushed/bent” thì rất dễ sai. Trên LineVue chỉ dùng được như cảnh báo, không phải số tuyệt đối (hình thái dây khác).

Cách dùng để giảm việc mà không neo: GPT đề xuất 1 lớp + danh sách 2–3 ứng viên (nếu precision < 0,70); người phải chọn hoặc uncertain; không bao giờ tự điền crushed/bent/deposit.

Nguồn: Bảng precision ngược §1.2 d.

Độ tin cậy: Vừa (bảng Hydro → LineVue suy yếu).

Chỗ có thể sai: Ngưỡng 0,70 là tạm; nên đăng ký lại sau khi có luật + crop mới.
Q4.

Quan điểm: Cần thiết kế riêng, không chờ gold đầy đủ.

Lý do: 8 vùng quá ít và thiên lệch. Cách làm: trên Hydro lấy ngẫu nhiên vùng nền sạch + vùng biên lỗi đã có box chuyên gia; tạo ~60–80 vùng not_defect giả định; đo tỷ lệ GPT gọi not_defect đúng và tỷ lệ gọi lớp lỗi (FP). Chỉ số chính: false positive rate trên vùng sạch.

Nguồn: Thực hành đo FP vùng sạch trong anomaly detection.

Độ tin cậy: Vừa.

Chỗ có thể sai: Bạn trì hoãn vì “chậm có số” — nhưng không đo thì không biết GPT có biết từ chối hay chỉ đoán bừa.
Q5.

Quan điểm: Kết luận “ĐẠT” hơi dễ dãi. 0 cờ vướng có thể do người không chuyên không nhận ra chỗ khó.

Lý do: Phân bố LineVue gần như không có broken/bent/spaced — đúng với quan sát nhưng không kiểm được chỗ khó của 7 lớp.

Cách kiểm: Sau T11c, lấy 12–15 box Hydro đã có đáp án chuyên gia (người chưa xem) để người vẽ gán lớp/mức mù; so khớp với chuyên gia. Nếu khớp thấp → “ĐẠT” chỉ đúng cho LineVue hiện tại.

Nguồn: K17 cũ (11/20) + phân bố pilot.

Độ tin cậy: Cao.

Chỗ có thể sai: “0 cờ vướng” đang được dùng như bằng chứng luật đủ, trong khi người vẽ có thể đơn giản tránh chỗ khó.
Q6.

Quan điểm: 10 ảnh đủ để mô tả, không đủ kết luận.

Lý do: Chỉ đo nhất quán nội tại 1 người. Chỉ số: % box giữ lớp (IoU ≥ 0,5), % giữ mức, số box thêm/bớt, khoảng cách tâm, nguyên nhân.

Xử lý thiên lệch neo: Đổi ít nhất 5/10 ảnh vòng 2 sang ảnh mới chưa từng xem bất kỳ số GPT nào về crushed; hoặc vẽ lại trước khi người xem số. Ghi rõ trong biên bản “đã biết GPT nhầm crushed”.

Nguồn: Thực hành test-retest.

Độ tin cậy: Cao.

Chỗ có thể sai: Thiên lệch đã xảy ra; khó loại bỏ hoàn toàn dù đổi ảnh.
Q7.

Quan điểm: 5 trạng thái đủ, không thừa. Không cần tách unknown.

Lý do: not_defect / other_defect / uncertain / out_of_scope / not_assessed cover rõ. not_assessed đặc biệt quan trọng để không biến ảnh cũ thành mẫu âm giả.

Rủi ro not_defect làm mẫu âm: Người gán nhầm vùng lỗi nhẹ → model học sai. Giảm bằng chỉ dùng vùng đã xác nhận bởi ≥ 2 người hoặc chỉ trên gold.

Nguồn: Thiết kế trạng thái trong phiếu.

Độ tin cậy: Cao.

Chỗ có thể sai: Không có.
Q8.

Quan điểm: Bộ trường §1.4 E đủ tối thiểu. Nên thêm registry đơn giản.

Lý do: Phiên bản danh mục + sha hồ sơ + phiên bản thước + sha gold + sha model là đủ truy vết. Với nhóm nhỏ: 1 file YAML/JSON registry thí nghiệm (hoặc bảng đơn giản) ghi mọi lần chạy + link artifact là đủ. Model card kiểu Hugging Face quá nặng.

Nguồn: Thực hành experiment tracking nhóm nhỏ.

Độ tin cậy: Vừa.

Chỗ có thể sai: “Bộ kiểm tài liệu chặn” chỉ có tác dụng nếu chạy tự động trong pipeline.
Q9.

Quan điểm: Ranh giới lõi / gói đúng.

Lý do: Lõi giữ schema + chiếu + validator + sinh CVAT/prompt + thước lõi là sạch.

Gói tối thiểu để thêm ngành không sửa lõi: adapter đọc dữ liệu, luật vẽ (hoặc “không có”), mô tả VLM, gold (hoặc cách tạo), tham số thước.

Điểm mở rộng nên có ngay: interface DomainAdapter (load, split, normalize) + hook get_drawing_rules() + hook get_vlm_descriptions().

Nguồn: Thiết kế L6.

Độ tin cậy: Cao.

Chỗ có thể sai: Chưa có ngành thứ hai thật → ranh giới chưa được kiểm.
Q10.

Quan điểm: Về lâu dài phải dùng VLM local hoặc detector có lớp (vì ảnh khách không ra ngoài). GPT chỉ là công cụ phát triển.

Lý do: Ràng buộc giao khách.

N1-local thiếu: Đăng ký trước Δ và mức tối thiểu (vd top-1 ≥ 0,45 hoặc Δ > −0,15); đo riêng theo lớp (crushed/bent); đo VRAM + thời gian thực tế.

Hướng thứ ba đáng cân nhắc hơn: Detector (RF-DETR hoặc tương đương) đề xuất box + lớp → VLM local chỉ xác minh / từ chối / gắn uncertain. Detector học hình dạng nhỏ tốt hơn VLM pure.

Nguồn: Ràng buộc khách + kết quả M1 yếu.

Độ tin cậy: Cao.

Chỗ có thể sai: Kỳ vọng VLM local 2B/4B gần GPT là thấp với vết nhỏ.
Q11.

Quan điểm: Kế hoạch §1.5 thiếu 2 việc quan trọng và thứ tự hơi ngược.

Lý do:

Thiếu đo crop mới trên crushed/bent Hydro trước khi viết luật (rẻ, trực tiếp kiểm giả thuyết crop).
Thiếu thiết kế đo not_defect có chủ đích (không chờ gold).
Tôi sẽ làm: (1) crop mới + đo lại M1 trên crushed/bent Hydro, (2) viết + kiểm luật crushed, (3) T11c với ≥ 5 ảnh mới để giảm neo, (4) N1-local chỉ sau khi có crop + luật mới.
Nguồn: Phân tích nguyên nhân Q1 + chống hậu nghiệm.
Độ tin cậy: Cao.
Chỗ có thể sai: Bạn đang ưu tiên N1-local và T11c trước khi sửa gốc (crop + định nghĩa) — thứ tự ngược.