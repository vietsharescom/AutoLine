# Andy 2026-11-03 — QĐ 96: duyệt README E1 v1.1 + prompt GPT tìm vùng v2.1 (sửa sau CA-024, chuẩn vết theo Hydro)

Nguồn: chat phiên AutoLine 2026-11-03 (phiên 16, hàng đợi #761–#772). Lời Andy nguyên văn:

> **#772:** "duyệt prompt v2.1 · duyệt v1.1"

Các lời dẫn tới (nguyên văn):
> **#761:** "ok đúng task 49" · **#762–#765:** "khung vàng hơi lớn" · "nến theo mask xanh" · "thu nhỏ lại sát mask" · "vì sao vàng càng sat xanh càng tốt chứ" · "vậy thì làm sát mask"
> **#768–#769:** "à, claude đang lo có nhiều image khác lòi broken strand ra ngoài. nếu box nhỏ lại sẽ mất defect" · "chính xác vậy claude làm ok"
> **#770:** "box tôi vẽ sát defect và tách ra theo đúng vùng defect. và lần này tôi chỉ vẽ những defect lớn. nhưng vết mốc hay xước nhỏ thì không."
> **#771:** "lý do: trước đây khi làm linevue only thì tôi tự xây tiêu chuần và vẽ luôn discloration shadow small mold...và rất rất nhiều box. nhưng khi xem hydro chuyên gia vẽ trên hydro dataset thì không có những defect nhỏ xíu vậy. và tôi đã vẽ linevue theo kiểu của hydro. hơn nữa, trên dataset hydro không thấy nhửng xước nhỏ hay có mold hay có discloration hay shadow. như nhận xét, cáp điện hydro có thể là cao thế trên cao thì không có những chấm nhỏ mold và không bị xước như cáp trung thế linevue trên support giá đỡ."
> **#771b:** "đúng là phải sửa prompt rất quan trọng. vì hai loại dây có đường kính và bản cũng khác nhau. ví dụ bản rộng chứ không phải sợ cáp, nên không có broken strand , trong khi đó hydro có rất nhiều. ngoài ra trong dataset của linevue có 3 - 5 loại dây cáp khác nhau đường kính sợi, đường kính otàon cáp bề mặt sợi."
> **#771c:** "có discloration (4) shadow mold xước nhò (3) và rất nhiều, thậm chí là những lổ crush cực nhỏ hình 2. hay bị màu đen không phải lỗi 1"

Cách hiểu của Claude (không phải lời Andy):
- **ALN-EXP-019 README v1.1 APPROVED.** Thay v1.0 (QĐ 95) ở: thước LV = khoá **b3** (CA-024, có góc xoay) · `bbox` = AABB bao box xoay · khung dải LV = mask SAM 3 gốc + lề 16 · Hydro lề 32 · `defect_id` 10 / 10 riêng trên b3 · khung sạch Hydro 32 (luật chỉ cho 32; Andy #764 chọn (a)) · số lượt 582 · chẩn đoán FP theo cỡ / phủ / gộp (không vào D6).
- **Prompt v2.1 thay prompt v1 (F05, QĐ 59 "mọi vết kể cả nhẹ")**: chuẩn vết theo chuyên gia Hydro — chỉ hư hại vật lý rõ / đáng kể + vật lạ bám lớn; loại trừ tường minh lỗ / lõm cực nhỏ, hàng chấm, xước nhỏ, vạch đen, mốc, bẩn, đổi màu, bóng, phản chiếu, khe sợi; nêu cáp sợi tròn hoặc sợi dẹt. Khoá sha `a040fb3500d25c3e05a02e3ed778a9c8768b7d4d45965a6568dc6a74981414e2` **trước khi gọi GPT lượt nào**. Prompt v1 chưa từng gửi GPT.
- Rủi ro ghi trước: loại trừ dài có thể làm GPT bỏ sót vết thật nhỏ (Hydro có mức light) → đọc R Hydro kèm cỡ vết.
- **Bổ sung #773–#775 (nguyên văn):** "bổ sung rất nhiều lỗi khi gpt detect bị dính nền đất concrete và khung support" · "hay là rừng là bên dưới" · "duyệt v2.2" → prompt **v2.2** = v2.1 thay dòng 3 bằng liệt kê nền đất, bê tông, cỏ, rừng bên dưới, khung đỡ / thanh / con lăn vắt ngang, giá kẹp, bu-lông, dây khác + "Every box must lie on the conductor"; sha `3ae87cae9fc554a0bb57832770d28ac1d7b9fdd69907520402d47ff731102576`. v2.1 giữ ở `prompt_v21.txt`. Chưa gọi GPT.
- Gate 1 tiếp tục mở; trần chi phí không đổi (E1 7 USD, E1 + E3 10 USD).
