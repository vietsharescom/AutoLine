# QĐ 286 — OTHER khi train = vùng âm, model học bỏ qua (Andy Tin #1412, 2026-11-13, phiên 46)

Bối cảnh: Andy hỏi (Tin #1411) số lượng OTHER có ảnh hưởng model khi train không, tách ra chỉ cảnh báo có hay hơn. Claude so 3 cách — A gộp thành 1 lớp train · **B vùng âm (không box, model học bỏ qua)** · C tách ngoài model chỉ cảnh báo — với số EXP-050 (22 vùng rác làm âm: box / ảnh 4,9 → 4,2 · precision 0,13 → 0,17 · R giữ, KTC chứa 0) và EXP-045 (bụi / mốc 42,9 % box rác).

Nguyên văn Andy:
> *"b, học cách bò qua"* (Tin #1412)

Quyết định:
1. **Mọi mục dưới OTHER** (bụi / mốc · chấm đen · loá · bóng · đổi màu · khe bụi · vân thường · phụ kiện · ngoài cáp · oxy hoá / sủi bọt · corrosion) = **vùng âm khi train**: không box, không phải lớp; model **học bỏ qua**.
2. Không gộp OTHER thành một lớp train (cách A).
Giữ: cờ D8 (QĐ 277) vẫn ghi nhận bóng / loá / đổi màu — là thông tin, không vào train như lớp.
Máy: `train_other: vung_am` + node OTHER `train: vung_am` trong `configs/taxonomy/canonical_classes_v0.1.yaml`; test `test_other_la_vung_am_qd286`.
Chưa làm: cách lấy ô vùng âm (đã có mẫu EXP-050) — khi tới việc train (V10 / V17), README riêng.
