Cross-check ALN-FID-000 v1.0 — Phần §3.16 (M1–M11)Câu 1. Mâu thuẫn nội bộ với §3.0–§3.15Đồng ý có điểm cần làm rõ (P1).Các mục M1–M11 nhìn chung tương thích với v0.9, nhưng có 2 chỗ dễ gây nhầm:
M3/M5 (NOT EVALUABLE vs INCONCLUSIVE) chưa được đối chiếu rõ với cách dùng “INCONCLUSIVE” ở các chỉ số lớp trong §3.7–§3.9 cũ.
M10 (cổng good enough = cổng 1 + cổng 2) thay đổi hoàn toàn tinh thần “có thể chấm từng phần” của v0.9. Cần ghi rõ là thay thế chứ không phải bổ sung.
Đề xuất: Thêm một dòng ở đầu §3.16: “Các mục M1–M11 thay thế hoặc làm rõ các quy tắc tương ứng trong §3.0–§3.15 khi có xung đột, đặc biệt là điều kiện được phép tuyên bố kết quả.”Câu 2. M3 + M5: NOT EVALUABLE vs INCONCLUSIVESửa (P0).Ranh giới hiện tại chưa đủ sắc để code trang_thai_cong() chạy ổn định.Đề xuất định nghĩa lại cho rõ:
NOT EVALUABLE: Thiếu điều kiện tiên quyết về dữ liệu (không có TG đạt tổ hợp độc lập, hoặc không có EF sạch, hoặc lớp không tồn tại trong nguồn).
INCONCLUSIVE: Đã có đủ tập để chấm, nhưng số mẫu theo lớp/cụm quá nhỏ hoặc phương sai quá lớn để đưa ra kết luận có ý nghĩa thống kê.
Ca rơi vào cả hai: Lớp hiếm trên TG-LV-v1 (vừa không đạt tổ hợp độc lập → NOT EVALUABLE, vừa n nhỏ → INCONCLUSIVE). Trong trường hợp này ưu tiên trả NOT EVALUABLE.Câu 3. M4 — Máy đề xuất trước GoldSửa (P0).Điều kiện “nguồn đóng băng + khác bản đang chấm + hash” là cần nhưng chưa đủ.Thiếu các điều kiện quan trọng:
Model đề xuất không được train trên bất kỳ ảnh nào của video đang làm Gold (kể cả cùng họ kiến trúc).
Không được dùng chung bộ trọng số đã fine-tune trên TR-LV hoặc TR-HY gần với domain của Gold.
Nên có cờ proposal_model_family và proposal_train_data_hash trong manifest.
Nếu chỉ khóa “khác bản”, vẫn có thể bị thiên vị nặng từ mô hình cùng họ đã học rất kỹ đặc trưng của LineVue.Câu 4. M6 — R_nguoi_themĐồng ý có điều chỉnh nhẹ (P1).Ngưỡng tạm (chênh > 0,20 hoặc < 10 box người thêm) là chấp nhận được ở giai đoạn này.Cách đo tốt hơn (khi có đủ dữ liệu):
Báo cáo riêng recall trên phần người tự thêm và phần máy đề xuất.
Nếu tỉ lệ vết do người thêm < 15–20% tổng vết Gold → gắn cờ “lạc quan cao” và hạ kết quả xuống tham khảo.
Câu 5. M7 — Chỉ số maskSửa (P0) đối với SCRATCH.mask_coverage trước, chất lượng sau là đúng thứ tự ưu tiên.Tuy nhiên với vết SCRATCH mảnh 1–3 px:
IoU hoặc coverage thông thường rất dễ thất bại / không ổn định.
Đề xuất bổ sung chỉ số: tỉ lệ dài đường tâm được phủ (centerline coverage) + khoảng cách trung bình từ đường tâm mask đến đường tâm người vẽ (hoặc ngược lại).
Chỉ số này thực tế hơn rất nhiều cho vết dài mảnh.Câu 6. M11 — 30 vết độc lập theo lớpSửa (P0).Ngưỡng 30 vết độc lập là quá cao với LineVue hiện tại (nhiều lớp chỉ có 1–9 vết).Đề xuất 3 mức:
n ≥ 30 (theo cụm): đủ để xét PASS / FAIL chính thức.
10 ≤ n < 30: được chấm ở mức “thăm dò” (EXPLORATORY), không được dùng để tuyên bố đạt.
n < 10: INCONCLUSIVE hoặc NOT EVALUABLE theo lớp.
Câu 7. M10 + M2 — Cổng good enoughPhản đối một phần (P0).Thiết kế “cả hai cổng TG + EF phải YES” là đúng về nguyên tắc dài hạn, nhưng với thực tế hiện tại sẽ khiến dự án không bao giờ có kết luận chính thức cho đến khi có video mới.Lối đi hợp lệ đề xuất:
Cho phép trạng thái trung gian: “Operational Progress” hoặc “Pilot Good-Enough” khi chỉ có TG-LV-v1 + EF-LV-p09.
Trạng thái này được dùng để ra quyết định nội bộ, điều chỉnh hệ thống, nhưng không được dùng để bàn giao khách hoặc tuyên bố đạt yêu cầu.
Chỉ khi có TG sạch + EF sạch mới được nâng lên “Official Good-Enough”.
Nếu không có lối đi này, toàn bộ nỗ lực hiện tại sẽ bị treo.Câu 8. Canary C41–C49Thiếu một số ca quan trọng (P1).Nên bổ sung:
Ca TG có model_unseen = True nhưng proposal model cùng họ và cùng dữ liệu pretrain gần với TR.
Ca lớp có đúng 9–12 vết (ranh giới giữa thăm dò và đủ mẫu).
Ca người thêm < 8 box nhưng chênh recall rất lớn.
Ca SCRATCH mảnh chỉ có centerline coverage cao trong khi IoU rất thấp.
Bảng tổng hợp




































MứcNội dung phải xử lýP0Làm rõ NOT EVALUABLE vs INCONCLUSIVE (Câu 2)P0Siết điều kiện chống thiên vị ở M4 (Câu 3)P0Bổ sung chỉ số centerline cho SCRATCH (Câu 5)P0Hạ ngưỡng mẫu theo lớp + thêm mức “thăm dò” (Câu 6)P0Tạo trạng thái trung gian khi chưa có TG/EF sạch (Câu 7)P1Làm rõ quan hệ với §3.0–§3.15P1Điều chỉnh ngưỡng R_nguoi_them và bổ sung canaryKết luận:

§3.16 đi đúng hướng kiến trúc mới nhưng còn khá cứng nhắc trước thực tế dữ liệu hiện tại. Cần chỉnh các điểm P0 trước khi duyệt, đặc biệt là lối thoát cho giai đoạn chưa có Test Gold sạch. Nếu giữ nguyên như hiện tại, FID-000 sẽ trở thành rào cản thay vì thước đo.