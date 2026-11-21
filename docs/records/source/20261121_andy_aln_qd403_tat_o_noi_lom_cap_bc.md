# QĐ 403 — Tắt box NỔI / LÕM cấp ô trên cáp B / C, giữ cờ cả ảnh (Andy, phiên 70, 2026-11-21)

Nguyên văn Andy (Tin #2752), sau khi xem hình 10 mẫu bất kỳ qua spec xước (Tin #2751, `runs/STAGE1/ap_spec_xuoc/hinh_10_mau.jpg`) và đề xuất 1 của Claude ("tạm tắt cờ nổi / lõm cấp ô trên cáp B / C cho tới khi có nền good cùng video; giữ cờ cấp cả ảnh"):
> *"đạt yêu cầu. đưa vào chuẩn"*

## Quyết định (phạm vi: đúng đề xuất 1, không gồm đề xuất 2 — mẫu 10 nghi nhãn khách vẫn chờ Andy)
`defect_spec.yaml` v0.15 LONG_SCRATCH `nguong_chot_qd400.noi_lom_lam_cham.o_tat_tren_cap: [B, C]` — máy KHÔNG vẽ box nổi / lõm cấp ô (≥ 2,0 / sợi²) trên cáp B / C; cờ cả ảnh (≥ 2,0) giữ nguyên trên mọi cáp. Code: `ap_spec_xuoc.nguong()` đọc · `cvat_spec_xuoc.vung()` áp.
Căn cứ: 10 mẫu seed 2751 — good báo nhầm 5 / 5 → 1 / 5, anomaly bắt 3 / 5 không đổi (box ô rơi vào rãnh sợi tối cáp B old_video). TẠM tới khi có nền good cùng video cho cáp B / C.
