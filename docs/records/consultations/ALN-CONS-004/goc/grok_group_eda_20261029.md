Phương án khảo sát thêm (Group-level EDA) trước khi splitBạn hiểu đúng và sâu hơn so với báo cáo EXP-000. Tôi đồng ý hoàn toàn với cách diễn đạt mới:
























Khái niệm cũ (dễ gây hiểu nhầm)Khái niệm đúng193 defects193 independent anomaly groups (damage sites)15 frame = 15 defectMột anomaly group thường xuất hiện trên ~10–20 frame236 classes236 (group × class) pairs → có multi-labelSplit theo frame/passSplit theo anomaly group (toàn bộ A01+A02+A03 của cùng group phải đi cùng)Mục tiêu khảo sát tiếp theoTrả lời 5 câu hỏi then chốt trước khi làm FID-001 (split) và EXP-001 (frame thinning):
Anomaly group thường đơn giản hay đa nhãn?
Một damage site điển hình cần bao nhiêu annotation (box)?
Trong cùng 1 pass, cần giữ bao nhiêu frame đại diện?
Sự khác biệt giữa within-pass vs cross-pass lớn đến mức nào?
Số lượng independent groups theo từng lớp mới là sức mạnh thật của dataset.
Đề xuất chạy ngay: S1 → S5 (Group-level Statistics)S1. Group Complexity (đơn nhãn vs đa nhãn)textThống kê:
- Số group có 1 class
- Số group có 2 class
- Số group có ≥3 class
- Phân bố số class/group theo từng lớp chính→ Trả lời: “Một anomaly group thường đơn giản hay phức tạp?”S2. Boxes per Anomaly Grouptextmin / median / P75 / P90 / max của số box trên mỗi group
+ Phân bố theo lớp→ Trả lời: “Một damage site điển hình cần bao nhiêu annotation?”S3. Frames per Pass per GroupVí dụ mẫu:textC3:083_00
  A01: 8 frames
  A02: 8 frames
  A03: 6 framesThống kê toàn bộ:
Số frame trung vị / pass / group
% group xuất hiện ở 1 / 2 / 3 pass
Phân bố số frame trong từng pass
→ Trả lời: “Có nên giữ 1 frame/pass hay 2 frame/pass?”
S4. Within-pass vs Cross-pass Similarity (quan trọng nhất cho EXP-001)Đo trên mẫu đại diện (seed cố định):
Within-pass: frame t ↔ frame t+3 (cùng pass)
Cross-pass: frame của A01 ↔ frame của A03 (cùng group)
Metric đề xuất:
dHash / perceptual hash
Phase correlation (dịch chuyển + độ cao đỉnh)
(Nếu có mask) IoU của vùng anomaly
→ Trả lời rõ: “Bỏ bao nhiêu frame trong pass mà vẫn giữ được đa dạng góc nhìn?”S5. Independent Groups per Class (bảng sức mạnh thật)Thay vì đếm frame/box, đếm:




















































LớpSố anomaly group độc lậpSố group đa nhãnGhi chúspaced strand??deposit??broken strand??crushed??long scratch??welded strand??bent strand??→ Đây mới là số mẫu độc lập thật sự để đánh giá “lớp nào chưa đủ kết luận”.Thứ tự thực hiện đề xuất








































Ưu tiênCông việcMục đích chínhOutput chính1S5 + S1 (group × class)Biết sức mạnh thật từng lớpBảng independent groups2S3 (frames/pass/group)Quyết định chiến lược thinningPhân bố frame/pass3S2 (boxes/group)Hiểu độ phức tạp annotationHistogram boxes/group4S4 (similarity within vs cross)Chốt số frame giữ lại/passĐề xuất thinning rule5Tổng hợp → đề xuất split ruleFID-001Quy tắc split chính thứcQuy tắc split tạm thời (để định hướng)
Đơn vị split: anomaly group (C*:xxx)
Toàn bộ frame thuộc cùng group (dù A01/A02/A03) phải cùng fold
Trong mỗi pass của group: chỉ giữ 1–2 frame đại diện (sẽ chốt sau S3+S4)
Clean frames (sach) xử lý riêng (có thể sample theo video/pass)
Bạn muốn tôi viết script chạy luôn S1 + S5 trước (nhanh nhất, chỉ cần group_keys.csv + file nhãn gốc của Hydro), hay muốn thiết kế đầy đủ cả 5 khảo sát rồi mới chạy một lượt?