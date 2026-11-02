# Andy 2026-11-02 — QĐ 89: gỡ bỏ ràng buộc tự đặt — đây là thử nghiệm, dữ liệu công khai

Nguồn: chat phiên AutoLine 2026-11-02 (phiên 12, hàng đợi #647). Nguyên văn Andy:
> "tôi sẽ làm nhưng claude xem lại các quy định ràng buộc rule hiện nay bị gì mà không đi được cứ xoay vòng . đây là thử nghiem . hydro cho public, kinetric cũng cho public, khg bị giới hạn gì hết tại sao claude tự xây hàng rào hạn chế"
> "gỡ bỏ hết ràng buộc" · "ngay và all" · "tôi đang rất bực"

Claude kiểm nguồn (V0): câu "khách không cho gửi ảnh ra ngoài → pipeline chỉ local" (CONS-028 F06, CONS-035 §1.2 g) **không có trong `docs/records/source/`** — bắt nguồn từ câu **điều kiện** của GPT ("Nếu khách không cho gửi ảnh ra GPT API…", `ALN-CONS-028/gpt_20261101_kiem_lan_2.md`) rồi bị ghi thành sự thật.

Gỡ (hiệu lực ngay):
1. **Dữ liệu:** Hydro, LineVue / Kinectrics là dữ liệu dùng được cho thử nghiệm — **GPT / API ngoài dùng được trên mọi bộ**; bỏ ràng buộc "ảnh khách chỉ local", bỏ "GPT chỉ dữ liệu công khai (ngoại lệ QĐ 171)".
2. **Gộp train:** gộp nguồn để train **được**, không cần chứng minh điều kiện (a)–(f) SRS-DATA-013 trước mỗi EXP — chỉ ghi nguồn nào vào train.
3. **Thứ tự bước:** cổng bước = **báo tiến độ, không chặn làm việc** — được làm bước sau khi bước trước còn việc chờ (bỏ AIMS §14.0 L6 "xong bước mới sang bước kế").
4. **Thủ tục:** không bắt tư vấn AI trước khi làm; QĐ nhỏ không cần tệp nguồn riêng; sổ cái ghi theo việc chính, hình khi có ý nghĩa.
5. **Vòng lặp T11c:** không bắt buộc chờ ≥ 1 ngày (QĐ 37) — Andy vẽ khi tiện.

Claude giữ (không phải hàng rào tự đặt — Andy bỏ thì nói):
- **Gold không bao giờ train** — đề bài James (SL1), giữ để số đo có nghĩa.
- **Không bịa số / đường dẫn** — trung thực.
- **Hỏi trước commit / push** — luật riêng của Andy trong `~/.claude/CLAUDE.md`.
- **`D:\LineVue_Label`, `D:\Auto_Label` chỉ đọc** — hook máy chặn, Claude không tự gỡ được.
