# Andy 2026-10-29 — phạm vi QĐ 36: model train trên dữ liệu LineVue được giao Kinectrics + khách khác · đồng ý thêm bộ test độc lập (→ AutoLine QĐ 6)

Nguồn: chat phiên LVL 2026-10-29 (hàng đợi LVL #2252–#2253), lời Andy nguyên văn (giữ lỗi gõ). Bối cảnh: GPT kiểm chéo SRS AutoLine v0.4 (`docs/records/Andy_Note/GPT.md`) nêu (1) QĐ 36 / 171 cho làm đến đâu, (2) gold = validation + test nhưng dùng chọn model → thiếu bộ test độc lập cuối.

## Claude hỏi (#2252)
"QĐ 36 có cho phép **giao model train trên dữ liệu LineVue** cho Kinectrics / khách khác không? Cụm 'đây đang thử nghiệm' có giới hạn gì không?" — kèm đề xuất: "thêm vào SRS một bộ test giữ riêng, chỉ chạy một lần khi bàn giao (kiểu `handover50_v2` LVL) — gộp vào mục E".

## Lời Andy (#2253)
- "có đồng ý. và link nào D:\AutoLine đính vào đây"
- Claude hỏi lại cách hiểu (3 lựa chọn) → Andy chọn: **"Giao Kinectrics + khách khác"** — nội dung lựa chọn: "Model train trên dữ liệu LineVue được giao cho Kinectrics và cả khách khác; 'đang thử nghiệm' không giới hạn. Và đồng ý thêm bộ test độc lập vào SRS."

## Cách hiểu của Claude (không phải lời Andy)
- Phần **dữ liệu LineVue** không còn chặn việc giao model. Model có dữ liệu **Hydro** vẫn theo giấy phép Hydro (QĐ 161 / AutoLine QĐ 3): giao Kinectrics được; giao khách khác vẫn hỏi Andy (giấy phép riêng do Kinectrics lưu, CC BY-NC-SA trên bản công khai).
- Bộ test độc lập: sửa SRS ở mục E (Gold / thước đo) của danh sách rà soát A–I.
