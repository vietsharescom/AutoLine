# Andy 2026-11-08 — QĐ 194: EXP-048 vòng 2 lọc theo nội dung ảnh (DINOv2) trước; ALN-199 train lại RF-DETR ngay sau, đánh giá tách riêng

Nguồn: chat phiên AutoLine 30 (giờ Andy UTC−5, 08/11), hàng đợi phiên 30 #1. Andy: "đọc phân tích báo cáo D:\AutoLine\docs\records\Andy_Note\GPT.md" → Claude phân tích + đề xuất "ghi QĐ 194 = cả 2 đoạn, theo thứ tự (1) EXP-048 §2b vòng 2 → Andy duyệt → chạy; (2) README ALN-199 theo 6 chỉ thị, train trên thước pilot hiện có, đánh giá riêng detector-only rồi pipeline" → Andy: **"đồng ý"**.

Tệp `GPT.md` lúc đọc: 111 dòng (Andy soạn cùng GPT), sha256 `048c2d6a6995c770a8e4fabc211efcad4812a51c1b04f5df28b7c9d85717e72e`. Dòng 1–58 = QĐ 193 (đã ghi). QĐ 194 = dòng 59–85 + 86–111.

## Trích nguyên văn — dòng 59–85 (ALN-199)
> Andy nên chạy ALN-199 sau khi hoàn thành ALN-209 vòng đánh giá đầu tiên, nhưng không cần chờ ALN-209 được duyệt production.
> Thứ tự: Bây giờ — hoàn tất ALN-209 trên B3 không gộp (lưu baseline và kết quả lọc) · Tiếp theo — chạy ALN-199: train lại RF-DETR (pilot + L01 + Hydro) · Sau train — đánh giá detector mới (so checkpoint hiện tại trên cùng tập đánh giá) · Sau đó — chạy ALN-209 trên output detector mới (đánh giá lại false removal và thao tác human) · Cuối cùng — so sánh và quyết định cấu hình (không đưa vào production nếu chưa qua tiêu chí an toàn).
> Phải giữ hai mốc đánh giá riêng: Detector-only (RF-DETR mới có cải thiện khả năng bắt defect không?) · Pipeline (RF-DETR mới + bộ lọc ALN-209 có giảm thao tác mà vẫn giữ defect không?).
> Chỉ thị của Andy — Cho phép triển khai ALN-199: 1. Giữ checkpoint RF-DETR hiện tại làm baseline. 2. Train bằng pilot + L01 + Hydro theo cấu hình đã được duyệt. 3. Không đưa E3, Q4 hoặc _09 vào train. 4. Chia dữ liệu LineVue theo video, tránh leakage. 5. Lưu checkpoint, seed, config và log. 6. Không tự thay đổi U2, NMS hoặc ngưỡng lọc trong lần train này.
> Kết luận: Không cần đợi ALN-209 xong toàn bộ. Hãy chạy ALN-199 ngay sau khi ALN-209 đã lưu được baseline B3 không gộp và kết quả vòng lọc đầu tiên. Hai nhánh đánh giá độc lập rồi mới kết hợp.

## Trích nguyên văn — dòng 86–111 (EXP-048 vòng 1 → vòng 2)
> Kết quả EXP-048 vòng 1 cho thấy lọc rác theo hình dạng và điểm số có tác dụng, nhưng chưa đủ để thay B0. […]
> 2. Quyết định của Andy: Tôi đồng ý với kết luận chưa đổi cấu hình. Lý do là mục tiêu không chỉ tăng số vết máy bắt được. Cấu hình mới phải giúp người kiểm tra làm ít thao tác hơn mà vẫn bắt được nhiều vết hơn. Kết quả hiện tại chưa đạt đồng thời hai điều kiện đó.
> 3. Bước tiếp theo: Tôi đồng ý chuyển sang thử lọc theo nội dung ảnh bằng DINOv2, dùng nhãn rác Andy đã gán. Nhưng cần giữ thiết kế đánh giá chặt: 1. Giữ nguyên B3 không gộp làm đầu vào cố định. 2. So sánh ba nhánh: không lọc, lọc hình dạng/điểm số hiện tại, lọc nội dung DINOv2. 3. Đánh giá riêng khả năng loại rác và khả năng giữ vết thật. 4. Đo lại thao tác người/ảnh, Recall @ 0.3, center recall và bổ sung Precision/Recall @ IoU 0.5. 5. Kiểm tra các vết thật bị lọc mất theo từng loại defect, không chỉ báo cáo tỷ lệ trung bình.
> Một điểm cần khóa trước khi triển khai: nhãn rác Andy gán phải được chia theo video trước khi huấn luyện và đánh giá DINOv2. Không để ảnh cùng video xuất hiện ở cả hai phía, nếu không kết quả lọc có thể lạc quan giả tạo.
> Tóm lại: cho phép nghiên cứu và thử DINOv2 trên nhánh EXP-048; chưa thay B0, chưa đưa bộ lọc mới vào production.

## Nội dung QĐ 194
1. **EXP-048 vòng 2** (ALN-209): lọc theo nội dung ảnh (DINOv2 crop box) trên B3 không gộp cố định; 3 nhánh (không lọc · hình học + điểm vòng 1 · DINOv2); 5 điều kiện ở trên + **chia theo video** giữa học và đánh giá. Claude viết README §2b DRAFT → **Andy duyệt §2b (QĐ 109)** → chạy → báo cáo. Chưa thay B0, chưa production.
2. **ALN-199** chạy **sau** vòng 2 lưu kết quả (không chạy chung): Claude viết README theo 6 chỉ thị (checkpoint hiện tại = đường cơ sở · pilot + L01 + Hydro · không E3 / Q4 / `_09` · chia theo video · lưu checkpoint / seed / config / log · không đổi U2 / NMS / ngưỡng lọc) → Andy duyệt → train trên **thước pilot hiện có** (không chờ vẽ lại CVAT — QĐ 192) → đánh giá **detector-only** rồi **pipeline** (detector mới + bộ lọc ALN-209), tách riêng.

## Ghi chú Claude lúc ghi (V1 — đã chạy kiểm)
Kiểm video (script tạm, `G6.nap_tap`): pilot 15 video · Q4 13 video · **cả 13 video Q4 đều có trong pilot**. → EXP-048 vòng 1 "học pilot, đánh giá Q4" **không độc lập theo video** (không học trên ảnh Q4, nhưng cùng video). Vòng 2 phải dùng giữ-lại-1-video gộp pilot + Q4 (học trên pilot các video khác, chấm Q4 của video bị giữ). Giới hạn này ghi vào EXP-048 §6.
