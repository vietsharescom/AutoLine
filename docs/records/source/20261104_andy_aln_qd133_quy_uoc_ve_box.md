# Andy 2026-11-04 — QĐ 133: quy ước vẽ box LineVue Q1–Q4 (theo cách chuyên gia Hydro)

Nguồn: chat phiên AutoLine 2026-11-04 (phiên 21).
- Andy mô tả cách mình vẽ (nguyên văn): *"C3 (vẽ cắt vết dài thành đoạn). vấn đề box ngắn và dài, xem lại quy ước của chuyên gia hydrothế nào. andy thường cố gắng vẽ bounding vừa ôm defect. nằm nghiêng thì vẽ nghiên. cón nếu vết bị ngắt thì box ngắt theo. ai có lúc vẽ trúm hế thành big box, thay vì đúng là 2 hay 3 boxes, hoặc có khi boc xiên nằm dưới box vuông..."*
- Claude đo nhãn Hydro (ALN-EXP-034 v1.1 §4.4) và đề xuất Q1–Q4.
- Andy trả lời (nguyên văn): **"đồng ý đây sẽ ảnh hường nhiều lên precision"**.

**Nội dung QĐ 133** — quy ước vẽ box LineVue, áp từ lô nhãn mới (Stage 1 lô sau L01):
- **Q1:** long scratch / crushed kéo dài → **1 box cho 1 vùng vết liền mạch**; các đoạn cách nhau **≤ 1 bề rộng sợi** gộp chung 1 box (như Hydro); cách xa hơn → box riêng.
- **Q2:** **chỉ xoay box khi vết xiên rõ** so với sợi (box thẳng sẽ chứa > ~2 lần diện tích vết); không thì box thẳng.
- **Q3:** **không vẽ 2 box cho cùng 1 vết cùng lớp** (không lồng nhau, không box xiên dưới box vuông). Hai lớp trên cùng vết → 2 box, mỗi box 1 lớp.
- **Q4:** vết nhiều phần rời của lớp sợi (broken / welded) → mỗi phần 1 box.
- **Không vẽ lại** gold / thước cũ (E3, Q4, pilot, E2, L01); bộ nhãn mới ghi phiên bản quy ước. C2 (chấm vết dài theo độ phủ, EXP-034) giữ làm số chẩn đoán để so cũ – mới.

Nhận định của Andy "sẽ ảnh hưởng nhiều lên precision" = **giả thuyết**, chưa đo — kiểm bằng thí nghiệm riêng (đề xuất, cần README + Andy duyệt).
