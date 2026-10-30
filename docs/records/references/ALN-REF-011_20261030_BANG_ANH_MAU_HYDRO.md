# ALN-REF-011 — Bảng ảnh mẫu 7 lớp Hydro + bài kiểm 20 box (FID-007 §3.5, §3.6)
ID: ALN-REF-011 | Version: v1.0 | Status: DONE | Date: 2026-10-30
Nguồn: nhãn chuyên gia + ảnh `data/raw/cableinspect_ad` (ALN-DS-002), CC BY-NC-SA 4.0, chỉ đọc. Sinh bằng [tao_bang_mau.py](ALN-REF-011/tao_bang_mau.py), seed `20261030`.
Dự án: AutoLine (project_id: autoline)

## 1. Tóm tắt (3–5 dòng điều cần nhớ)
- [bang_mau.html](ALN-REF-011/bang_mau.html): 51 ô, mỗi ô ảnh cắt + ảnh ngữ cảnh + box chuyên gia. **Chỉ cho người đọc khi vẽ** (QĐ 27 (4)); không dùng làm anchor VLM.
- [bai_kiem.html](ALN-REF-011/bai_kiem.html): 20 box giấu lớp + mức, không trùng 51 ô. Đáp án riêng ở `dap_an.json`.
- Chưa có vạch đánh dấu bề rộng 1 sợi trên lớp phủ: Claude thêm khi pilot cần.
- `permitted_use` mỗi ô: `human_reference`, `internal_documentation`. Danh sách đầy đủ: `mau_51.json`.
