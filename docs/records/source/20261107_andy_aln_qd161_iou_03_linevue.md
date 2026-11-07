# Andy 2026-11-07 — QĐ 161: LineVue số chính = IoU 0,3 · Hydro số chính = IoU 0,5

Nguồn: chat phiên AutoLine 27 (giờ Andy UTC−5, 07/11), hàng đợi phiên 27 #14–#17.

Lời Andy (nguyên văn, theo thứ tự):
- *"thường iou 0.3?"*
- *"hydro 0.5 có thể. nhưng linevue 0.5 là khó do mảnh nhỏ và tập trung vào long scratch"*
- *"thậm chí khoảng ách của 2 vết theo quy ước là 1 sợi thì tách box. nhưng chưa làm được"*
- *"nếu đề 0.5 thì không bao giờ được"*
- Claude đề xuất đúng nội dung dưới + hỏi "Andy trả lời duyệt thì Claude ghi QĐ" → Andy: **"ok"**.

Căn cứ Claude đưa (V0 tính trên số đã có):
- Long scratch LineVue rộng trung vị **25 px** (nhãn Andy v3, 260 box): lệch ngang 10 px (≈ nửa sợi) → IoU 0,43 (trượt 0,5, đạt 0,3); vết Hydro rộng ~108 px cùng lệch 10 px → IoU ≈ 0,83.
- Cùng người vẽ: Q4 cạnh dài trung vị ~292 px vs E3 ~145 px → khớp người–người ở 0,5 khó (chưa đo trực tiếp).
- Chuẩn công khai: IoU 0,5 (VOC / AP50); IoU 0,3 là thước nới hay dùng cho vật mảnh / nhỏ (V3).

**Nội dung QĐ 161:**
1. **LineVue: ngưỡng IoU chính = 0,3** — P / R / F1 @ IoU 0,3 là số chính (AP30 khi có điểm tin cậy); **báo kèm** IoU 0,5 + ghép tâm.
2. **Hydro: ngưỡng IoU chính = 0,5** (như cũ) — báo kèm IoU 0,3.
3. Thay phần "IoU 0,5 là thước chính" của **QĐ 94** (X2 / D6) và AIMS §13.1 E10 **cho dữ liệu LineVue**. Số cũ giữ nguyên (không chấm lại để thay); báo cáo mới ghi rõ thước theo bộ.
4. Không đổi: luật ghép 1–1 · ghép tâm vẫn là thước chẩn đoán · không chọn ngưỡng / cấu hình trên thước (E11).
5. Ngoài QĐ này (chưa duyệt, chờ "làm"): đo bề rộng sợi theo video + code luật gộp / tách QĐ 133 Q1 (khe ≤ 1 sợi → gộp).
