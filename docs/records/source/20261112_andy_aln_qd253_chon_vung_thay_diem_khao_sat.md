# QĐ 253 — Ý "chọn box theo VÙNG thay vì theo ĐIỂM RF" → cần khảo sát (ALN-270)
Ngày: 2026-11-12 (giờ Andy UTC−5; máy ghi 11/11) | Nguồn: tin nhắn Andy, phiên Claude Code 39 — Tin #1017

## Lời Andy nguyên văn
Bối cảnh (Tin #1013–#1016): trên Q04 (F100) box RF khớp vết IoU 0,69 / 0,70 nhưng điểm 0,13–0,17, xếp hạng 16 / 25 → luật "giữ 7 box điểm cao nhất" bỏ; 7 box giữ lại nằm ở vạch mờ sợi trái. Q23: 115 box thô → 1 box. Claude: gốc vấn đề là chọn theo điểm RF; đề xuất gom vùng + đo pixel (ALN-270).

Andy (Tin #1017): *"ý hay chọn vùng thay vì điểm cần khảo sát. lưu lại"*

## Nội dung
1. Ghi nhận hướng **chọn box theo vùng (gom box thô → vùng → đo pixel theo bảng đặc tính) thay cho chọn theo điểm RF** là hướng cần **khảo sát** — ALN-270.
2. Chưa phải duyệt thử nghiệm: Claude viết README khảo sát DRAFT → Andy duyệt (QĐ 109) → chạy.
3. Không đổi `configs/stage1_nhap.yaml`.

## Bằng chứng tại thời điểm ghi
EXP-092 f (RF thô R 0,96–0,98) · EXP-062 (RF xếp hạng kém) · EXP-032 (nguồn top-7) · hình [Q23 / Q04](../Andy_Note/Main%20reports/figs/SC-20261112-15_Q23/) (minh hoạ 2 ảnh, không kết luận).
