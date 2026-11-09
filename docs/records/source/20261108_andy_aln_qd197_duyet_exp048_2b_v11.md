# Andy 2026-11-08 — QĐ 197: duyệt EXP-048 §2b v1.1 (vòng 2 lọc rác theo nội dung ảnh DINOv2)

Nguồn: chat phiên AutoLine 30 (giờ Andy UTC−5, 08/11), hàng đợi phiên 30 #6. Andy gõ nguyên văn: **"Duyệt §2b v1.1"** — câu GPT gợi ý ở `GPT.md` dòng 83–87, sau khi Claude đánh giá tóm tắt §2b của GPT khớp nguyên văn README.

Câu phê duyệt GPT soạn (GPT.md dòng 85, Andy xác nhận bằng "Duyệt §2b v1.1"):
> Andy duyệt EXP-048 §2b v1.1: cho phép triển khai code và chạy thí nghiệm vòng 2 DINOv2 theo đúng thiết kế, cách chia video, nhãn học, các nhánh so sánh và tiêu chí đánh giá đã khóa. Không cho phép sửa nhãn gốc, thay đổi cấu hình production hoặc tự động triển khai bộ lọc. ALN-199 chỉ được thực hiện sau khi EXP-048 vòng 2 hoàn tất, theo QĐ194.

**Nội dung QĐ 197:** [EXP-048 §2b v1.1](../../../experiments/ALN-EXP-048_20261108_LOC_RAC/README.md) APPROVED (= RPT-033 Q6) → test đỏ (6)–(9) → code → chạy N0 / N1 / N2 → báo cáo + crop vết bị lọc. Không sửa nhãn gốc, `stage1_nhap.yaml`, U2 / NMS, cấu hình vận hành. ALN-199 sau.
