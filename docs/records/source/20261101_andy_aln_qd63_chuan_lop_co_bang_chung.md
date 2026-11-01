# Andy 2026-11-01 — QĐ 63: chuẩn lớp có bằng chứng — Andy phân xử vận hành, Claude đo + dựng + chấm

Nguồn: chat phiên AutoLine 2026-11-01 (phiên 9, hàng đợi #399–#401), lời Andy nguyên văn:
- #399: **"vậy andy sẽ làm"**
- #400: **"claude giúp thế nào"**
- #401: **"đồng ý. ghi vào báo cáo và hướng dẫn"**

Ngay trước #401, Claude trình 5 bước (Claude: bảng phân tích khoảng trống 7 lớp × 21 cặp × mức S1 · đo trên 3.864 box chuyên gia Hydro (`HYDRO_DATA`) · trang ca khó · bài kiểm mù có ngưỡng chốt trước · ghi card; Andy: xem ô "cần Andy" · viết luật 1 câu hoặc chọn "không tách được → uncertain" · làm bài kiểm mù · duyệt; ~1–1,5 giờ của Andy) và hỏi duyệt cách này kèm nhãn `HYDRO_DATA`.

Cách hiểu của Claude (không phải lời Andy):
1. Không có chuyên gia (QĐ 62) → **Andy là người phân xử vận hành** cho ca khó + cách đo mức trên ảnh. Quyết định của Andy mang nhãn nguồn **`AUTOLINE_OPERATIONAL`**, không phải chuyên gia.
2. **5 nhãn nguồn** cho mọi dòng card / luật: `HYDRO_SOURCE` (S1 + tên / mức Hydro) · **`HYDRO_DATA`** (mẫu đo được trên box chuyên gia Hydro — **mới, duyệt**) · `AUTOLINE_OPERATIONAL` (Andy đặt, đã qua bài kiểm mù) · `HYPOTHESIS` (giả thuyết máy, N1 đo — vd luật thuộc tính G5) · `UNRESOLVED` (chưa có căn cứ — engine trả `uncertain`, không dùng làm luật). Không có `EXPERT_ADJUDICATED` (QĐ 62).
3. **Luật chỉ được dùng khi qua bài kiểm mù** trên crop chuyên gia Hydro chưa xuất hiện ở trang ca khó, ngưỡng chốt trước; không qua → `UNRESOLVED`.
4. **Thứ tự (a)–(d):** (a) phân tích khoảng trống + đo `HYDRO_DATA` + ca khó + bài kiểm → (b) FID-007 v1.3 sửa P0.3 / P0.4, chỉ duyệt phần hợp đồng taxonomy → (c) code ALN-056 (phần khung không chờ (a)) → (d) README N1.
5. Ghi vào báo cáo **ALN-CONS-030** + hướng dẫn **ALN-REF-014**.
6. **(Andy #403–#404 "QĐ 63. vì sao khác. nghĩa là andy thay chuyên gia verify nhờ claude" → Claude giải thích → "ok 63")** Andy **quyết luật** thay chuyên gia; **người kiểm luật = nhãn chuyên gia Hydro** (bài kiểm mù so với 3.864 box chuyên gia); **Claude chỉ đo, dựng bài, chấm tự động — không quyết luật, không phán đúng / sai**. Luật qua kiểm trên Hydro chưa chắc đúng trên LineVue.
