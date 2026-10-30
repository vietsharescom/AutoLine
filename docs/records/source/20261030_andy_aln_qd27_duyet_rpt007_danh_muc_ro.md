# Andy 2026-10-30 — QĐ 27: duyệt ALN-RPT-007 v0.2 (danh mục nguồn rò) + giữ cách khoá vùng đệm QĐ 26 (3)

Nguồn: chat phiên ALN 2026-10-30, lời Andy nguyên văn (giữ lỗi gõ):
- Tin #213: "cập nhật tất cả báo cáo tư vấn đồng thuận cuối cùng vào báo cáo."
- **Tin #215 (quyết định): "đồng ý duyệt trên"** — trả lời 3 câu Claude hỏi ở Tin #214 (ALN-RPT-007 v0.2 §5).

Câu Claude hỏi (Tin #214, lời Claude — không phải lời Andy):
1. "Duyệt v0.2 là 'danh mục rủi ro chính thức, chưa phải bản phát hành phép chia'?"
2. "Cỡ vùng đệm R05: (a) Giữ QĐ 26 (3): khi khoá phép chia chỉ ghi cách đo và cỡ tạm, cỡ cuối chốt sau Bước 2. Tôi đề xuất phương án này … (b) Theo GPT: chốt cỡ trước khi khoá …"
3. "R40: 51 ảnh mẫu FID-007 dùng cho ai? (a) Chỉ cho người vẽ gold. (b) Cả cho prompt / class card của VLM …" — **Claude không đề xuất phương án cho câu này** → "đồng ý" không chọn được (a) hay (b); Claude hỏi lại (L4).

Cách hiểu của Claude:
1. **ALN-RPT-007 v0.2 → v1.0 APPROVED** là **danh mục rủi ro chính thức**, **chưa phải bản phát hành phép chia**; không có kết luận `LEAK_FREE = TRUE`.
2. **R05: phương án (a)** — giữ QĐ 26 (3). Đặc tả khoá phép chia (ALN-028) ghi phương pháp vùng đệm (thời gian) + cỡ tạm; cỡ cuối chốt sau Bước 2; phép gán cụm → fold không đổi.
3. ~~**R40: chưa quyết** — hỏi lại Andy.~~ → (4) dưới.

**Bổ sung (4) R40 — Tin #217 → #221:**
- Tin #217: "vì sao cần luật khi nào ảnh mẫu được đưa vào prompt / class card"
- Tin #219: "nghĩa là khi có rule này thì phải dành dat mẫu test cho vấn đề này promt anchor"
- Claude Tin #220 (lời Claude): "Không, không cần dành riêng một tập dữ liệu mẫu cho prompt anchor … Tóm lại luật R40: 1. Chấm trên Hydro: anchor lấy theo fold, chỉ từ phía train. 2. Chấm trên gold LineVue: anchor không được lấy từ video gold. 3. Mỗi anchor ghi dòng dõi về tận video gốc. 4. Không dành riêng tập dữ liệu nào. Andy đồng ý luật R40 như trên không?"
- **Tin #221 (quyết định): "đồng ý cladue"**
4. **R40:** 51 ảnh mẫu FID-007 hiện **chỉ cho người** vẽ gold. Khi đưa vào prompt / class card VLM: theo 4 luật trên. Ghi vào FID-007 v0.4 §3.5.
