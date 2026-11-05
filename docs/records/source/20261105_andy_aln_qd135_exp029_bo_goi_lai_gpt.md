# Andy 2026-11-05 — QĐ 135: EXP-029 không gọi lại GPT M1 — dùng kết quả đã có (T11 pilot + EXP-017 Hydro)

Nguồn: chat phiên AutoLine 2026-11-05 (phiên 21).
- Andy hỏi (nguyên văn): *"tại sao không dùng dataset trước mà cứ chạy lại gpt? experiments/ALN-EXP-029_20261104_GOI_TEN_LOP_GOLD_E3/README.md"*
- Claude kiểm (V0): lượt GPT tìm vùng đã lưu trên E3 / Q4 chỉ có toạ độ box, **không có lớp**; nhưng **GPT M1 đã chạy trên pilot LineVue 82 box × 3 lượt** (T11, `runs/ALN-044/m1/ket_qua.json`, 1,07 USD): đúng 44 / 82 · **crushed 0 / 33** (25 → long scratch) · long scratch 38 / 39 nhưng GPT nói "long scratch" 65 lần → precision ~0,58 → không lớp nào đạt L2 (cận dưới ≥ 0,60). Đề xuất bỏ K1 trên E3 + Q4 (tiết kiệm ~1,45 USD).
- Andy trả lời (nguyên văn): **"ok"**.

**Nội dung QĐ 135:**
1. EXP-029: **K1 (GPT M1) không gọi lại** trên E3 / Q4 — dùng T11 pilot (LineVue) + EXP-017 (Hydro, 236 vết) làm bằng chứng; ghi "M1 không đạt L2 trên LineVue".
2. EXP-029 chỉ chạy kỹ thuật **0 USD**: K2 DINOv2-kNN · K3 RF-DETR 4 lớp · R7k — chấm trên E3 + Q4. Chi GPT của EXP-029 = **0 USD** (thay trần 1,6 USD ở QĐ 134).
3. GPT cho gọi tên chỉ thử lại nếu là **kỹ thuật khác** (vd few-shot có ảnh mẫu) — đề xuất riêng, Andy duyệt sau.
4. Claude sửa README lên **v0.5** rồi trình Andy duyệt chính README đó (QĐ 109).
