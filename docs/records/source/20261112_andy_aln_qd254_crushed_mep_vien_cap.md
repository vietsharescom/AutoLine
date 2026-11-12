# QĐ 254 — Thêm dòng tiêu chuẩn T2-G14 "crushed mép: viền cáp lõm vào", áp TRƯỚC luật bỏ bóng mép T2-S15
Ngày: 2026-11-12 (giờ Andy UTC−5; máy ghi 11/11) | Nguồn: tin nhắn Andy, phiên Claude Code 39 — Tin #1049 / #1050

## Bối cảnh
Tin #1049: Claude đo V1-8 (box crushed Andy vẽ ở mép trái ảnh 420andy.jpg, CVAT task 60): 0,26 × 1,70 sợi, dài / rộng 6,6, trùm mép cáp; bề mặt không lõm tối (0,92 vs nền 2,85), coh 1,37 → bảng hiện hành: T2-S15 BỎ như bóng mép, T2-02 / G12 / G13 không ra crushed (lệch nhãn Andy). Đo viền cáp: lõm 8 px tại y 840, 3–4 px tại y 890–900. Claude đề xuất: *thêm dòng "crushed mép: viền cáp lõm ≥ X px trên đoạn ≥ Y sợi", đặt trước luật T2-S15 để không bị xoá nhầm; X, Y đặt sau khi có thêm ca (ALN-225, README + Andy duyệt).*

## Lời Andy nguyên văn
> *"Y sợi", đặt trưđồng ý"* (Tin #1050 — trích lại đoạn đề xuất + "đồng ý")

## Nội dung QĐ 254 (chỉ đúng điều được duyệt)
1. Thêm dòng **T2-G14** vào `configs/tieu_chuan_ky_thuat.yaml`: crushed mép = viền cáp lõm ≥ X px trên đoạn ≥ Y sợi → cờ "crushed mép"; **áp trước T2-S15** (vùng T2-G14 không bị bỏ như bóng mép). Trạng thái **TẠM**, X / Y **CHƯA CÓ**.
2. X, Y chọn ở **ALN-225** (README đo viền, Andy duyệt trước khi chạy — QĐ 109). Ca mẫu đầu: V1-8 / V1-9 ảnh 420andy.
3. Không đổi `configs/stage1_nhap.yaml` / vận hành.
