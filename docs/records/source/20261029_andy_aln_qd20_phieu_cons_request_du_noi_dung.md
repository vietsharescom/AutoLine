# Andy 2026-10-29 — phiên AutoLine: phiếu yêu cầu tư vấn (CONS request) phải đủ hết; có kết quả → EXP hoặc FID (→ QĐ 20)

Nguồn: chat phiên AutoLine 2026-10-29 (viết tại dự án, không chép), lời Andy nguyên văn.

## Lời Andy
- Tin #104: "claude đang hiểu thế nào về consutation request và read me?"
- Tin #105: "tại sao phải cần 2 file cons và read me. rồi khi code lại thêm fid phức tạp quá không? readme là theo tiêu chuẩn các công ty thế giớ đang làm là gì? nếu read me và constation request gộp chung có được khg"
- Tin #106: "khi gửi consultation thì nội dung trong đó bắt buộc là gì? có quy định chưa"
- Tin #107: "vậy thì trong cons request có nêu 1. context 2. số liệu kết quả hiện tại hoạc nếu có 3. tình huống càn làm gì cần hỏi mong muốn dì.4 theo bản thân người hỏi dề xuất gì phương án thế nào cho họ tư vấn. thậm chì phương pháp đánh giá test mẩu dataset...gộp chung hết trong phiéu cons request . và khi có kết quả thì viết thử nghiệm exp. có những tư vấn không cần thừ nghiệm thì viết fid. tóm lại cons request phải đủ hết"

- Tin #108: "dán cho ai khác thì gồm gì?"
- Tin #109: "nghĩa là tư vân xong nếu cần sẽ làm thử nghiệm hay trong tư vấ request yêu cầu tư vấn cụ thể thí nghiệm là gì"
- Tin #110: "sửa lại như tôi nêu ở trên 1.muốn gì mục đích gì 2. kết quả đã có hiện nay llà gì anomally id hay gropup hay hình ảnh hay biểu đeo62 hay dataset đã có gì...phải cho họ biết context . tôi đagn có dataset này anomaly này, ...tôi muốn split data nhưng chưa chắc. cần tư vần . hướng tôi đề nghie thế này tôi cần ai chi tiế hơ thế này. tôi cần kế hoạc thử nghiêm này...chuyên gia tư vấn kế hoạc thử nghiệ,,,,,,"

- Tin #112: "tôi nhắc lại, khi ai tư vấn gửi thì đọc phân tích và lưu vào vbáo cáo sau đó so sánh các báo cáo đề xuất phương án tốt nhất. thì đó là combind các báo cáo chứ khg phải là request"
- Tin #113: "thực tập nè, hiện nay gpt pilot và grok đã gửi ý kiến khảo sát split họ nói gì. hảy phân tích và làm báo cáo tổng hợp trong đó đề xuất kế hoạc thử nghiệm gì không"

## Cách hiểu của Claude (không phải lời Andy)
- **Hai loại CONS (Tin #112):** PHIẾU YÊU CẦU (gửi đi) ≠ TỔNG HỢP TƯ VẤN (nhận về: lưu nguyên văn → phân tích từng báo cáo → so sánh → đề xuất phương án tốt nhất + kế hoạch thử nghiệm nếu cần). CONS-004 viết lại v0.2 theo mẫu tổng hợp (Tin #113).
- Phiếu yêu cầu tư vấn (§1 của tệp ALN-CONS) **bắt buộc đủ, đúng thứ tự (Tin #110)**: (1.1) mục đích — muốn gì · (1.2) hiện trạng — đã có gì (dataset, `anomaly_id` / nhóm / ảnh / biểu đồ, số liệu) · (1.3) vấn đề — đang phân vân gì, cần tư vấn gì · (1.4) hướng chúng tôi đề xuất + chỗ cần chi tiết hơn · (1.5) kế hoạch thử nghiệm đề xuất, nhờ chuyên gia tư vấn kế hoạch · (1.6) câu hỏi Q1… + khuôn trả lời.
- Dán cho người khác: chỉ §1 (Tin #108).
- Phiếu phải tự đủ nghĩa: người được hỏi (AI ngoài, dev) không đọc được repo.
- Có kết quả tư vấn → cần thử nghiệm thì viết **README EXP** (kế hoạch + tiêu chí lấy từ phiếu đã đối chiếu) → Andy duyệt → chạy; không cần thử nghiệm thì viết **FID** → Andy duyệt → code.
- Thay cách hiểu "gộp phản biện vào EXP / FID" (đề xuất Claude Tin #105): Andy chọn **phiếu CONS là gói đầy đủ đi trước**, EXP / FID đi sau.
- Áp dụng từ ALN-CONS-005 trở đi; CONS-001…004 giữ nguyên làm lịch sử (lập trước QĐ này).
