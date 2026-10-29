# ALN-REF-007 — Chuẩn gán nhãn Hydro-Québec: bảng S1 nguyên văn + quy trình gold chuyên gia (bài báo CableInspect-AD, NeurIPS 2024)
ID: ALN-REF-007 | Version: v1.0 | Status: DONE | Date: 2026-10-29
Nguồn: Arodi và cộng sự, *CableInspect-AD: An Expert-Annotated Anomaly Detection Dataset*, NeurIPS 2024 Datasets & Benchmarks — arXiv 2409.20353, tải `https://arxiv.org/pdf/2409.20353` ngày 2026-10-29 (35 trang); tệp gốc `ALN-REF-007/goc/CableInspect-AD_arXiv_2409.20353.pdf` (ngoài git), sha256 `43898a1eeb8967ea4d4c0dba52dd6615272bee27570f55f07ae9019729999b45`, 81.366.956 B. Chữ trích bằng `pypdf` 6.14.2 (giữ nguyên câu chữ, bỏ ngắt dòng) | Độ tin cậy: **V1** (bài gốc của nhóm tác giả Hydro-Québec / IREQ + Mila) | Thẻ: chuẩn nhãn, Hydro, gold, S1, mức, chia theo vết
Dự án: AutoLine (project_id: autoline)

## 1. Tóm tắt (điều cần nhớ)
- **Bảng S1 = luật gán nhãn AutoLine** (QĐ 9): 7 lớp × mức, đo theo **bề rộng một sợi** (trang 16, nguyên văn §3.1). Tên lớp + mức trùng nhãn `cable_*.json` (V0).
- **Mức đổi theo góc nhìn** — "Depending on the point of view, a defect can be associated with different grades" (tr. 4) → khớp QĐ 167 (train theo lớp, không tách mức): nay có nguồn V1, không chỉ đo V0.
- **Vết rất nhẹ có thể bị sót** (light deposit / scratch), chuyên gia coi không quan trọng; **mọi vết vừa và nặng được vẽ đủ** (tr. 15, 31). Nhãn có nhiễu: box thiếu chính xác, có thể sai lớp / mức (tr. 30).
- **Quy trình gold:** ≥ 4 chuyên gia IREQ soạn hướng dẫn chung → **5 vòng rà + góp ý tới đồng thuận**; không đo độ đồng thuận bằng số (tr. 4, 15, 31). Ảnh có ≥ 1 box = anomalous (tr. 4, 31).
- **Chia dữ liệu:** k-fold theo **mã vết**, mỗi **mặt cáp (A / B) xét riêng**, có **vùng đệm** trước / sau đoạn train để không chồng đoạn cáp (tr. 15–16, 30). Mỗi mặt quay **3 video** → trùng lặp; giữ 1 / 3 khung (10 fps); **dải xanh** che băng đánh dấu vết (tr. 16, 30–31).

## 2. Dùng cho
QĐ 9 · SRS-DATA-001 / 002 (luật gán) · SRS-DATA-003 (theo lớp) · SRS-DATA-005 (thu gọn khung: 3 video / mặt, khung kề chồng) · SRS-DATA-014 (≥ 1 box = anomalous) · SRS-CS-002 / 009 + CT-005 (chia theo vết) · N2 (chấm lại LineVue) · bảng mẫu (LVL-DEC-001 — đo V0 bổ sung cho chữ).

## 3. Nội dung (nguyên văn; tệp gốc trong ALN-REF-007/goc/)
### 3.1 Table S1: Anomaly types and grades annotation guidelines (tr. 16)
| Anomaly Type | Grade | Description |
|---|---|---|
| Welded strand | Superficial | Each strand is identifiable. |
| | Partial | Strands are fused together. |
| | Deep | A strand is completely disconnected by the fusion. |
| Broken strand | Partial | The strand is modified but still connected. |
| | Complete | The strand is completely cut but still in place. |
| | Extracted | The strand is cut; part of it is seen outside of the cable. |
| Spaced strand | Light | Slightly spaced, the next layer of strands cannot be seen. |
| | Important | Next layer of strands can be seen. |
| Bent strand | Light | Distortion smaller than the width of a strand. |
| | Important | Distortion bigger than the width of a strand. |
| Crushed | Light | Crushed part is smaller than the width of a strand. |
| | Important | Crushed part is bigger than the width of a strand. |
| Long scratch | Light | Scratch width smaller than 1/3 of a strand width. |
| | Important | Scratch width bigger than 1/3 of a strand width. |
| Deposit | Light | Deposit is smaller than the width of a strand. |
| | Important | Deposit is bigger than the width of a strand. |

### 3.2 Gán nhãn + quy trình gold (nguyên văn)
- (tr. 4) *"Annotations include image-level labels and bounding boxes, assigned based on expert assessment of the anomaly's appearance in the image. Additionally, per-pixel labels for the first recorded video on each cable are obtained using SAM [22] prompted with the bounding boxes and then manually corrected. Depending on the point of view, a defect can be associated with different grades. An image containing at least one bounding box is considered anomalous."*
- (tr. 4) *"The dataset was annotated by at least four experts who first developed and agreed on guidelines to establish a clear annotation framework. The process was repeated five times until an agreement was achieved."*
- (tr. 4) *"The dataset contains 4,798 annotated images (2,639 anomalous and 2,159 nominal). Among the anomalous images, there are 193 unique anomalies, comprising 110 manually created and 83 pre-existing real-world anomalies. The total number of anomalies annotated is 6,023."*
- (tr. 15, mục C) *"Table S1 presents the anomalies annotation guidelines and Figure S1 presents the image acquisition process. The dataset underwent five iterative rounds of review and feedback, allowing the experts to reach a consensus. This process ensured that the final version was both reliable and reflective of real-world conditions. While very light anomalies, such as light deposits and scratches, might have been missed, the experts agreed these are not critical, as they would not require immediate repair in a real-world scenario and might even go undetected by experts. All mild and severe cases were thoroughly annotated. We did not quantify the annotation process' performance, as it was conducted in a consensus-driven, iterative manner until an agreement was reached."*
- (tr. 31) *"The anomaly type and grade are assigned based on the appearance of the anomaly in the image, which matches the description defined by the experts. … Authors and other experts from IREQ - Institut de recherche d'Hydro-Québec were involved in the labeling process. More specifically, the dataset was annotated by at least four IREQ experts …"* · *"Two versions of the labels are released: (1) the bounding boxes with expert annotations. (2) pixel-level annotations. The annotations are available in COCO format."* · *"We used the Computer Vision Annotation Tool (CVAT) and Python scripts."*
- (tr. 30) *"the dataset can contain errors and noise in the annotations, particularly for light and smaller anomalies, which can be challenging for experts to detect and annotate. The labels can be noisy, as bounding boxes lack precision, and there may be mislabeling in anomaly type/grade."*
- (tr. 15, mục B) *"Data License Confirmation: The dataset developed is licensed under Attribution NonCommercial ShareAlike 4.0 International License (CC BY-NC-SA 4.0)."*

### 3.3 Dữ liệu, trùng lặp, chia tập (nguyên văn)
- (tr. 4) *"For each cable side, three videos are recorded at a frame rate of 30 frames per second … The videos are then processed to keep one frame out of three for anomaly annotations, reducing the frame rate to 10 frames per second."*
- (tr. 30) *"Instances are labeled as follows: {cable number}_{cable side and video number}_frame_{frame number} (e.g., C02_B01_frame_000376)."* · *"The dataset contains redundancies as each cable side has been recorded three times, resulting in multiple instances covering the same part of the cable with slight variations. Also, the slow frame rate causes consecutive frames to overlap."*
- (tr. 15–16, mục D) *"The power line cable dataset is split into train and test sets using a k-fold sampling strategy based on defect identifiers. We consider each cable side independently, as anomalies with the same identifier do not often occur on both sides of the cable. Moreover, when an anomaly appears on both sides, its visual characteristics differ depending on the point of view."* · *"To remove any overlap between cable sections in training and test sets, we use buffers before and after the training section (see Figure S2)."*
- (tr. 16, Figure S1) *"a green band is added at the bottom of the image to cover the tape used for marking the location of the different anomalies … This measure aims to prevent the model from exploiting this information."* · *"The defect labeled as 005_00 has multiple anomaly types: the left side of the defect is a light-spaced strand, while the right side is a partially welded strand."*

### 3.4 Hệ quả cho AutoLine (Claude, V3 — đề xuất, chưa phải quyết định)
1. **CT-005 khoá nhóm:** bài chia theo mã vết **từng mặt cáp riêng**; nhưng một mã có thể xuất hiện ở **cả hai mặt** → AutoLine nên khoá nhóm **(cáp, mã vết) gộp cả hai mặt** (chặt hơn bài) để vết không rò giữa train và bộ kiểm; thêm **vùng đệm theo số khung** quanh đoạn train như bài.
2. **Thu gọn khung (DATA-005):** 3 video / mặt cáp phủ cùng đoạn → gom theo (cáp, mặt, vị trí dọc) trước khi đếm "khung độc lập".
3. **Dải xanh che băng:** ảnh Hydro có dải xanh cố định ở đáy → khi chuẩn hoá S1–S5 / gộp với LineVue, **cắt hoặc che** vùng này để model không học "dải xanh = Hydro".
4. **Một vết nhiều lớp** (vd 005_00: spaced + welded) → chấm theo **box**, không giả định một mã vết = một lớp.
5. **Mask Hydro chỉ có cho video đầu mỗi cáp** (SAM + sửa tay) → chấm mask trên Hydro chỉ dùng phần đó.

## 4. Lịch sử
| Version | Ngày | Thay đổi |
|---|---|---|
| v1.0 | 2026-10-29 | Tạo — phiên Claude LVL (QĐ 172 / 173), Andy LVL #2271 "có tất cả gold chuẩn ...từ hydro" → "Tải S1 + toàn bộ chuẩn Hydro" |
