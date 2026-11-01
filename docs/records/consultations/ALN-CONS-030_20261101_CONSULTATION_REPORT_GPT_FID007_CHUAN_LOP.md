# ALN-CONS-030 — GPT kiểm FID-007 v1.3 + giải pháp "chuẩn lớp có bằng chứng" → hướng đồng thuận GPT – Claude (QĐ 62, 63)
ID: ALN-CONS-030 | Version: v1.0 | Status: APPROVED | Date: 2026-11-01
Loại: TỔNG HỢP TƯ VẤN
Liên quan: [ALN-FID-007](../../features/ALN-FID-007_20261030_BO_LOP_HYDRO.md) v1.3 DRAFT · [ALN-FID-014](../../features/ALN-FID-014_20261031_KHAI_BAO_LOP.md) v1.1 · ALN-CONS-028 F07, F13, F17 · QĐ 57, 62, 63 · hướng dẫn [ALN-REF-014](../references/ALN-REF-014_20261101_HUONG_DAN_CHUAN_LOP_CO_BANG_CHUNG.md)
Nguồn tư vấn: GPT (2 phần trong 1 tệp) — nguyên văn `ALN-CONS-030/gpt_20261101_fid007_v13.md` (27.715 B, sha `96aa429e…`): dòng 1–119 kiểm FID-007 v1.3 · dòng 120–337 giải pháp (Andy #396 "gpt tư vấn giải pháp tốt nhất là gì")
Dự án: AutoLine (project_id: autoline)

## 1. Nguồn tư vấn
GPT, 1 tệp 2 phần (Andy dán vào `Andy_Note/GPT.md`, #394 và #397). Claude AutoLine phân tích (không độc lập). Không có Copilot / Grok ở lượt này.

## 2. Phân tích từng báo cáo
**Phần 1 — kiểm FID-007 v1.3 (dòng 1–119). Kết luận GPT: CHƯA SẴN SÀNG APPROVE v1.3.** Giữ: 7 lớp, ID, 16 cặp mức S1, manifest, luật vẽ A–D, nguyên tắc anchor. P0:
- **P0.1** có taxonomy nhưng chưa có định nghĩa nhận diện 7 lớp cho model; FID-007 phải ghi rõ phụ thuộc FID-014 (FID-007 = taxonomy / ID / mức; FID-014 = định nghĩa nhận diện, thuộc tính, luật, bất định).
- **P0.2** cần ma trận 21 cặp lớp, mỗi cặp 1 trong 4 trạng thái; chỉ cặp có căn cứ mới vào luật tự động.
- **P0.3** `unclear` không được thành `khong_dau_hieu` (thiếu thông tin ≠ không có dấu hiệu).
- **P0.4** `ngoai_7_lop` và `khong_phai_loi` phải giữ khác nhau trong FID-002 / FID-000, không nhập thành negative / clean.
- P1: giữ đề xuất máy khi người chốt (không ghi đè lịch sử) · B3 tạm · C4–C5 đo ngưỡng · bent important 1 vết · T11 không tuyên bố đúng chuyên gia.

**Phần 2 — giải pháp (dòng 120–337).** Gốc rễ: thiếu **chuẩn diễn giải lớp**, không phải thiếu prompt. Tách 3 loại tri thức (định nghĩa chuẩn · quy tắc vận hành · giả thuyết máy) · 6 tầng (taxonomy → định nghĩa lớp → reference set + bài kiểm người → J01 → N1 → LineVue) · card có nhãn nguồn từng dòng (`HYDRO_SOURCE` / `EXPERT_ADJUDICATED` / `AUTOLINE_OPERATIONAL` / `UNRESOLVED`) · không dùng model định nghĩa lớp, anchor thay định nghĩa, nhãn người không chuyên chứng minh chuẩn chuyên gia · bước tiếp: **gap analysis 7 lớp × 21 cặp × mức S1**.

## 3. So sánh — đối chiếu với hồ sơ + đề xuất Claude (#395, #397)
| Ý GPT | Claude | Kết quả |
|---|---|---|
| Gốc rễ = thiếu chuẩn diễn giải lớp; chữ AI viết không thành chuẩn | trùng (#395: "định nghĩa bằng ví dụ chuyên gia + phép đo + bài kiểm") | **ĐỒNG THUẬN** |
| Tách 3 loại tri thức + nhãn nguồn từng dòng | trùng; Claude thêm `HYDRO_DATA` (đo trên 3.864 box chuyên gia) — GPT chưa nhắc box chuyên gia làm bằng chứng | **ĐỒNG THUẬN + bổ sung** (QĐ 63) |
| Gap analysis 7 × 21 × S1 là bước tiếp | trùng ma trận 21 cặp của Claude | **ĐỒNG THUẬN** |
| P0.1 phụ thuộc FID-007 ↔ FID-014 | đúng, rẻ | NHẬN |
| P0.2 ma trận 21 cặp | đúng; lấp bằng `HYDRO_DATA` + Andy | NHẬN |
| P0.3 `unclear` ≠ không dấu hiệu | đúng — engine FID-014 bước 4 đang gộp | NHẬN (sửa FID-007 v1.3 + FID-014) |
| P0.4 giữ khác biệt 2 mã ngoài phạm vi khi train / chấm | đúng | NHẬN |
| P1 giữ đề xuất máy khi người chốt | đúng — D1b v1.3 đang bỏ mất | NHẬN |
| Ca khó + gold tham chiếu do **chuyên gia cáp** | trái QĐ 57; Andy quyết **không tìm chuyên gia** | **QĐ 62** — Andy phân xử vận hành, nhãn `AUTOLINE_OPERATIONAL`, chỉ giữ luật qua bài kiểm mù |
| Anchor 0 / 1 / 3 / 5 | F13 (QĐ 59) chốt 0 vs 3; GPT nhắc lần 2 | KHÔNG NHẬN (§5) |
| Không làm 6 FID riêng; FID-007 = taxonomy, FID-014 = J01 | trùng | ĐỒNG THUẬN |

## 4. Phương án tốt nhất — hướng đồng thuận GPT – Claude (Andy #401 "đồng ý", #402 "đi theo hướng gpt và claude đồng thuận")
1. **Nguồn thẩm quyền:** S1 + 3.864 box chuyên gia Hydro. Không chuyên gia cáp (QĐ 62).
2. **5 nhãn nguồn** cho mọi dòng card / luật: `HYDRO_SOURCE` · `HYDRO_DATA` · `AUTOLINE_OPERATIONAL` · `HYPOTHESIS` · `UNRESOLVED` (QĐ 63).
3. **Quy trình 5 bước** (chi tiết + giờ Andy: ALN-REF-014 §3): (1) gap analysis 7 × 21 × S1 · (2) đo `HYDRO_DATA` · (3) trang ca khó → Andy viết luật 1 câu hoặc "không tách được → uncertain" · (4) bài kiểm mù, ngưỡng chốt trước · (5) luật đạt → card; không đạt → `UNRESOLVED`.
4. **Sửa tài liệu:** FID-007 v1.3 — P0.1 (phụ thuộc FID-014), P0.3, P0.4, P1 provenance đề xuất máy; duyệt với nghĩa **hợp đồng taxonomy**, không phải "chuẩn nhận diện lớp đã xong". FID-014 → v1.2: nhãn nguồn 5 loại trong YAML; engine bước 4 tách "thiếu thông tin" khỏi `khong_dau_hieu`; dòng `UNRESOLVED` không dùng làm luật.
5. **Thứ tự:** (a) bước 1–5 → (b) FID-007 v1.3 → (c) code ALN-056 (phần khung không chờ (a)) → (d) README N1.

## 5. Không nhận
- **Chuyên gia cáp phân xử / gold tham chiếu chuyên gia:** QĐ 62 (Andy không tìm chuyên gia). Thay bằng Andy phân xử vận hành + bài kiểm mù trên nhãn chuyên gia Hydro; LineVue chỉ có bộ kiểm vận hành.
- **Anchor 1 / 5 mỗi lớp:** F13 (QĐ 59) chốt 0 vs 3; đổi cần QĐ mới; xét sau N1.

## 6. Việc tiếp theo
1. Claude: bước 1 + 2 (gap analysis + đo `HYDRO_DATA`) — không cần giờ Andy.
2. Claude: trang ca khó + bài kiểm mù (khuôn REF-011) → Andy làm (~1–1,5 giờ).
3. Claude: FID-007 v1.3 sửa P0 + FID-014 v1.2 → Andy duyệt.
4. Claude: code ALN-056 phần khung song song.
5. README N1 (ALN-119) dùng bài kiểm mù làm tập đo GPT.

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v1.0 | 2026-11-01 | Lưu nguyên văn GPT (#394, #397) + đối chiếu + hướng đồng thuận; APPROVED theo Andy #401 "đồng ý. ghi vào báo cáo và hướng dẫn" + #402 "vậy đi theo hướng gpt và claude đồng thuận" (QĐ 62, 63) |
