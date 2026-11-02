# ALN-CONS-033 — Trả lời tư vấn của Claude (vai trò tư vấn độc lập)
Người trả lời: Claude (Opus 5.5), viết riêng cho Andy theo yêu cầu #567 | Ngày: 2026-11-02
Đã đọc: ALN-REF-013 v1.1 + phiếu ALN-CONS-033 §1 | Mức chắc chắn: V0 = đã kiểm trên tệp / code · V1 = suy từ số đo · V2 = số dự án trước · V3 = ý kiến / ước lượng

<!-- Andy 2026-11-02 (hàng đợi #567): "claude vai trò tư vấn viết riêng cho tôi báo cáo tư vấn theo docs/records/references/ALN-REF-013_20261101_BOI_CANH_DU_AN_CHO_AI_TU_VAN.md và lưu vào thư mục".
     Lưu ý thiên lệch: Claude cũng là người soạn phiếu + hướng L1–L6 → đây KHÔNG phải ý kiến độc lập như AI ngoài; dùng để đối chiếu, không thay các AI khác. -->

## 1. Kết luận 3 dòng
1. **Dùng được, cần sửa 1 điểm cốt lõi:** hồ sơ lớp (L3) không nên chỉ là "tập con" mà là **bảng ánh xạ nhiều-về-một** từ danh mục sang nhãn của hồ sơ — vừa cho bớt lớp, gộp lớp, đổi tên, vừa không mất nhãn gốc.
2. **`other` phải tách làm 3 thứ khác nhau** (lỗi ngoài hồ sơ · chưa chắc · chắc chắn không phải lỗi). Gộp chung là đúng cái bẫy đã làm LVL thất bại (REF-013 §1: nhãn có `mold`, `other` vẽ không theo chuẩn).
3. **Ảnh hưởng tới AutoLine nhỏ** (lõi bộ lớp + sinh prompt / nhãn CVAT; ~2–3 giờ, V3); **không đập bỏ gì**. Phần khó thật không ở code mà ở **chuẩn chuyên gia cho lớp mới** — việc của bên nhận.

## 2. Bảng theo mã
| Mã | Ý kiến | Lý do | Đề xuất cụ thể |
|---|---|---|---|
| L1 lĩnh vực | Đồng ý, làm nhẹ | Ngành khác (lò hơi) khác hẳn ảnh, nền, lớp; gói riêng tránh lẫn | Gói = **một thư mục cấu hình** (`domains/cable/…`), không cần cơ chế nạp động hay giao diện quản lý |
| L2 danh mục | Đồng ý + thêm **cha – con** | Ngành kiểm định thường phân loại phân cấp (xem Q3); cha–con cho phép gộp thô / tách mịn mà không đổi mã | Mỗi lớp: `ma` (bất biến) · `cha` (tuỳ chọn) · `muc` · `nguon` (Hydro S1, chuyên gia X, …) · `trang_thai` (chuẩn / đề xuất) |
| L3 hồ sơ | **Sửa** | "Tập con" không gộp được lớp (vd crushed + long scratch → "hư bề mặt" khi không phân biệt được) | Hồ sơ = bảng `ma_danh_muc → nhan_ho_so` (nhiều về một); mã không có trong bảng → `other`. Tập con chỉ là trường hợp riêng |
| L4 phiên bản | Đồng ý, nhấn mạnh **nhãn gốc bất biến** | Ánh xạ chỉ đúng khi nhãn lưu theo mã danh mục, không theo nhãn hồ sơ | Lưu nhãn = mã danh mục + phiên bản danh mục; nhãn hồ sơ **luôn tính lại** từ bảng ánh xạ, không lưu cứng |
| L5 `other` | **Sửa** — tách 3 | Ba nghĩa khác nhau cho train và chấm (Q2) | `other` (lỗi thật, ngoài hồ sơ) · `uncertain` (đã có, D1b) · `not_defect` (chấm đen / bóng / phản xạ — đã có mã `khong_phai_loi`) |
| L6 ranh giới code | Đồng ý | Khớp hiện trạng (§1.5 phiếu, V0) | Ghi ranh giới vào SOFTWARE_ARCHITECTURE; **chưa** viết bộ chuyển ngành mới |

## 3. Trả lời Q1–Q7
**Q1 — mẫu thiết kế.** 3 tầng là đủ nếu L3 thành bảng ánh xạ và L2 có cha–con. So 3 lựa chọn khác (V3):
- *Ontology đầy đủ (OWL / đồ thị tri thức):* quá nặng cho 1 người, không đem lại gì thêm lúc này.
- *Thuộc tính thay lớp (lớp = tổ hợp thuộc tính):* dự án đã thử (engine G5) và **thua GPT chọn thẳng 0,25 vs 0,58** (V0, EXP-017) → không làm trục chính.
- *Đa nhãn (một box nhiều lớp):* hữu ích khi lỗi chồng (vd broken + welded) nhưng làm thước chấm phức tạp; để chuyên gia bên nhận quyết.
→ **Khuyên:** danh mục cha–con + hồ sơ ánh xạ + mức là thuộc tính (đã có). Đây cũng là cách ngành hàn làm (nhóm lỗi → lỗi cụ thể → mức chấp nhận, Q3).

**Q2 — `other` khi train / chấm.**
| Nhãn | Nghĩa | Train detector | Chấm |
|---|---|---|---|
| `other` | lỗi thật, lớp không có trong hồ sơ | **vùng bỏ qua** (không dương, không âm) — mặc định; khi đủ mẫu + chuyên gia định nghĩa → tách thành lớp mới | không vào P / R theo lớp; báo **số lượng + % `other`** riêng; dự đoán trùng vùng `other` không tính FP |
| `uncertain` | người không chắc | vùng bỏ qua (D1b hiện có) | như trên |
| `not_defect` | chắc chắn không phải lỗi (chấm đen, bóng…) | **mẫu âm** được (nền) — đúng ý Andy #553 "không nên đưa vào nhưng có thể cho model học" | dự đoán trúng vùng này **tính FP** — đây chính là chỉ số "GPT / model gán lỗi bừa" (7 / 8 ở pilot, V0) |
Cần một **chỉ số canh `other`**: % box `other` theo lô; vượt ngưỡng (vd 15 %, V3) → báo người phụ trách xem có lớp mới đang hình thành hay người vẽ đang "đổ rác" vào `other`.

**Q3 — ngành kiểm định phân loại lỗi thế nào.** Chỉ nêu điều tôi chắc ở mức tên chuẩn / cấu trúc; **không chép số liệu chi tiết từ trí nhớ** — cần chuyên gia hoặc bản chuẩn gốc để kiểm:
- **Hàn (thiết bị áp lực, lò hơi, đường ống):** ISO 6520-1 phân loại khuyết tật hàn theo **nhóm đánh số** (nứt · rỗ / lỗ khí · lẫn tạp chất rắn · không ngấu / không thấu · sai hình dạng · khác), mỗi nhóm có mã con. ISO 5817 đặt **mức chất lượng B / C / D** cho từng khuyết tật. → Đúng mô hình *lớp cha – lớp con – mức*.
- **Ăn mòn / gỉ / lớp phủ:** ISO 8501-1 (cấp gỉ bề mặt thép A–D, theo ảnh mẫu) · bộ ISO 4628 (đánh giá xuống cấp lớp sơn: phồng rộp, gỉ, nứt, bong tróc — mỗi loại có thang cấp). → Lỗi bề mặt thường được **chấm cấp theo ảnh mẫu chuẩn**, giống "mức" Hydro.
- **Thiết bị lọc hoá dầu / áp lực:** API 571 liệt kê **cơ chế hư hỏng** (damage mechanisms) — phân theo *nguyên nhân*, không theo *hình ảnh*; API 579-1 / ASME FFS-1 đánh giá còn dùng được (fitness-for-service). ASME BPVC (Section VIII bình áp lực, Section V kiểm tra không phá huỷ) là khung pháp lý ở Bắc Mỹ.
- **Dây dẫn điện trên không:** có chuẩn kết cấu dây (vd IEC 61089 dây sợi tròn; dây sợi định hình / hình thang có chuẩn riêng) nhưng **tôi không chắc có chuẩn công khai phân loại lỗi dây theo ảnh** — bộ Hydro (CableInspect-AD) là nguồn công khai duy nhất dự án đang có. **Không chắc** → hỏi chuyên gia bên nhận.
- **Hệ quả thiết kế (V3):** (a) phân loại ngành thường **phân cấp** → cần `cha`; (b) có ngành phân theo **nguyên nhân** (API 571), ảnh không nhìn ra nguyên nhân → danh mục ảnh nên theo **hình dạng nhìn thấy**, nguyên nhân là thuộc tính do chuyên gia gán sau; (c) **mức** gần như ngành nào cũng có → giữ "mức là thuộc tính theo lớp".
- Kho AutoLine đã có bộ ảnh tên `kinectrics` (REF-013 §4, "chỉ để đánh giá") — có thể dùng làm ảnh minh hoạ khi hỏi chuyên gia bên nhận; tôi không suy thêm gì về đơn vị đó.

**Q4 — đổi hồ sơ giữa chừng.**
- **Nhãn cũ:** không sửa; lưu theo mã danh mục → tính lại nhãn hồ sơ mới bằng ánh xạ. **Bỏ lớp** = ánh xạ sang `other` (hoặc lên lớp cha). **Thêm lớp** = ảnh đã gán trước đó **chưa được xét lớp mới** → với lớp mới, các ảnh đó là *nhãn thiếu*, **không được coi là âm tính**; cần cờ `da_xet_lop: [..]` theo ảnh và train bỏ qua lớp mới trên ảnh chưa xét.
- **Model cũ:** giữ, gắn phiên bản hồ sơ; không so trực tiếp với model hồ sơ khác.
- **Gold:** ánh xạ theo cùng bảng; gold Hydro vẫn chấm được hồ sơ con (vd 4 lớp) vì chỉ cần ánh xạ.
- **Số đo cũ:** so được trên **giao các lớp** của 2 hồ sơ; mọi báo cáo ghi phiên bản hồ sơ. Không gộp số khác hồ sơ.

**Q5 — LineVue: hồ sơ theo loại dây ngay bây giờ?** **Chưa.** 25 ảnh, 1 người không chuyên, quan sát loại dây chưa xác minh (V0 + V3). Làm bây giờ: **cơ chế** + hồ sơ `hydro7` (7 + `other` + `not_defect`). Một **hồ sơ thử** gộp `crushed + long scratch → hư bề mặt` đáng chạy như **thí nghiệm rẻ** (không tốn nhãn mới, chỉ ánh xạ lại pilot + GPT): nếu GPT / người đồng ý tăng mạnh thì đó là bằng chứng cho chuyên gia, không phải quyết định lớp.

**Q6 — ảnh hưởng tới phần đã làm (V0 tra code + V3).**
| Phần | Ảnh hưởng | Rủi ro |
|---|---|---|
| `classes.py` + manifest | sửa: bỏ `N_LOP = 7`, bỏ cấm `other`, thêm danh mục / ánh xạ; sha Hydro thành thuộc tính của hồ sơ `hydro7` | thấp — có test |
| `declare.py` (prompt GPT, nhãn CVAT) | sửa: lấy lớp từ hồ sơ + thêm `other` / `not_defect` vào lựa chọn GPT | GPT có lựa chọn "thoát" → có thể lạm dụng; đo lại trên pilot (đã có 82 box + 8 vùng) |
| Nhãn đã vẽ (T8, pilot T11) | không đổi — là hồ sơ `hydro7` | không |
| Gold Hydro, chia fold, chặn rò | không đổi | không |
| Thước chấm (`score.py`) | thêm: vùng bỏ qua `other` / `uncertain`, FP trên `not_defect` | trung bình — đổi nghĩa FP; ghi phiên bản thước |
| Engine G5 / từ điển 12 thuộc tính | gắn chặt 7 lớp dây cáp; **đóng băng** (đã là nhánh khám phá) | không |
| Tài liệu | QĐ thay SRS-DATA-001, sửa QĐ 18; FID-007 → v1.7; REF-013 → v1.2 | thấp |
**Thứ tự:** (1) QĐ + CA → (2) `classes.py` danh mục / ánh xạ / 3 nhãn đặc biệt + test → (3) `declare.py` + CVAT sinh lại → (4) chạy lại GPT M1 trên pilot với `other` / `not_defect` (≤ 1 USD, V3) → (5) đóng T11 → (6) ghi ranh giới lõi / bộ chuyển.

**Q7 — không nên làm bây giờ.**
- Không tự định nghĩa lớp mới (chấm đen, mốc, gỉ, bong tróc) — chưa có chuẩn chuyên gia; chỉ để **chỗ trống** cho chúng.
- Không viết bộ chuyển cho lò hơi / thiết bị áp lực; không gom dữ liệu ngành khác.
- Không làm giao diện quản lý danh mục; YAML + validator là đủ.
- Không đuổi con số "193 loại lỗi": REF-013 §4 ghi Hydro có **193 nhóm vết** (vết vật lý qua nhiều khung, V0) — có thể đây là nguồn con số; nếu là danh mục lỗi thật của bên nhận thì nó thuộc về chuyên gia của họ.

## 4. Ba rủi ro lớn nhất
1. **`other` thành thùng rác** (như LVL) → nhãn mất chuẩn. *Giảm:* tách 3 nhãn (Q2) + chỉ số % `other` theo lô + luật "chỉ chuyên gia mới tách `other` thành lớp".
2. **Nhãn thiếu khi thêm lớp bị coi là âm tính** → model học sai "không có lớp mới" trên ảnh cũ. *Giảm:* cờ `da_xet_lop` theo ảnh + train bỏ qua (Q4).
3. **Số đo không so được giữa các phiên bản** → báo cáo bàn giao gây hiểu nhầm. *Giảm:* mọi số ghi phiên bản danh mục + hồ sơ + thước; chỉ so trên giao lớp.

## 5. Chỗ tôi không chắc
- Có chuẩn công khai nào phân loại **lỗi dây dẫn trên không theo ảnh** ngoài bộ Hydro hay không.
- Nội dung chi tiết từng mã trong ISO 6520-1, ngưỡng ISO 5817, danh sách API 571 — tôi chỉ chắc cấu trúc, không chép chi tiết.
- Con số "193 loại defect" của Andy lấy từ đâu.
- Ngưỡng 15 % `other` và ước 2–3 giờ, ≤ 1 USD là ước lượng (V3).
- Tôi soạn cả phiếu lẫn hướng L1–L6 → ý kiến này có thiên lệch xác nhận; nên đối chiếu với ít nhất 1–2 AI ngoài.
