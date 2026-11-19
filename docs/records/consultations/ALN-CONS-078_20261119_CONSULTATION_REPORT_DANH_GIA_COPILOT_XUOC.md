# ALN-CONS-078 — Thẩm định tư vấn Copilot: báo cáo chỉ tiêu xước #2508 (Hydro ↔ LineVue)
ID: ALN-CONS-078 | Version: v1.0 | Status: APPROVED (Andy Tin #2510 "đồng ý, phải có báo cáo và kế hoạch") | Date: 2026-11-19
Loại: TỔNG HỢP TƯ VẤN
Liên quan: [ALN-RPT-055](../reports/ALN-RPT-055_20261119_PHAN_TICH_CHI_TIEU_XUOC_HYDRO_LINEVUE/README.md) · TASK v0.2 **T55**
Nguồn tư vấn: Copilot — nguyên văn `ALN-CONS-078/copilot_20261119.md` (bản chép từ `docs/records/Andy_Note/COPILOT.md`, không sửa) · Grok / GPT: không hỏi
Yêu cầu: Andy Tin #2509 ("phân tích đánh giá báo cáo tôi đề xuất COPILOT.md")
Ký hiệu kiểm: **V0** Claude đã kiểm trên tệp / số dự án · **SAI** kiểm thấy sai · **V3** ý kiến, chưa có số.

## 1. Đúng (V0)
| Ý Copilot | Kiểm | Dùng |
|---|---|---|
| Nhám ↔ cạnh có thể trùng | Spearman **0,99** (6.852 vết LineVue) | Sổ: coi là 1 chỉ tiêu |
| Trung vị 0 → cần tỉ lệ 0, p95 / p99, lệch | `sang` 56 % = 0 · p95 11,8 · p99 20,3 · lệch 3,3 | báo cáo phân bố thêm cột; giải thích vì sao luật 3 vùng `sang` tự cho qua xước dài |
| Tách nhận dạng xước ↔ xước là lỗi | khớp #2508 | RPT-055 §0 |
| Không mặc định góc Hydro 0,97 chuyển sang LineVue | **đúng** — đo B1: LineVue AUC 0,50–0,57 (xước gần song song sợi) | RPT-055 §5 |

## 2. Sai / thiếu
| Ý Copilot | Thực tế |
|---|---|
| Đề xuất mới "Tensor Orientation Difference" | **SAI (đã có):** `d_lech_huong` / `v_lech_huong` (Hydro 0,80; LineVue lỗi ↔ chấp nhận 0,50; trùng nhau Spearman 0,89) |
| Tensor coh "chưa so nền" | **SAI:** `d_coh` có (57 % vết > nền) |
| Giai đoạn 5 đa biến (LR / RF / GB) | **đã làm, KHÔNG ĐẠT:** EXP-108 · EXP-118 (macro-F1 0,57–0,68) · EXP-138 (0,69) |
| Phân tích theo thời gian "rất cao" | LineVue là **khung rời**: khoảng cách khung cùng video trung vị 9, p90 186; ~50 % cặp ≤ 10 khung + cần đăng ký ảnh → làm được một phần, chi phí cao → sau |
| "Không đổi ngưỡng" | lệch QĐ 382 (Claude chỉnh ngưỡng YAML có phiên bản rồi báo Andy) |
| Chuỗi 7 giai đoạn trước khi nâng cấp | lệch QĐ 382 · Andy Tin #2386 · CA-056 (vòng kiểm chứng) |
| (thiếu) | "xước là lỗi" không giải bằng thêm chỉ tiêu: **không có nhãn đúng** (good / anomaly không tách xước; Andy không phải chuyên gia) → việc **đặt chuẩn** (Hydro bề rộng 1/3 + trần good, RPT-055 §7) |

## 3. Quyết định (Andy Tin #2510 "đồng ý")
1. Giữ đề xuất chuẩn bề rộng (RPT-055 §7) → Andy kiểm trang (T55 B3).
2. Làm góc trục vết (B1) ✅ — không chuyển từ Hydro; chỉ còn cờ "nghi khe sợi" cáp B / C.
3. Sổ: nhám ≡ cạnh · `sang` 56 % = 0 (B2) ✅.
4. **Không mở** giai đoạn 2–6 của Copilot (thời gian · Gabor · đa biến · kiểm chứng) cho tới khi Andy yêu cầu riêng.

## Lịch sử
| Version | Ngày | Thay đổi |
|---|---|---|
| v1.0 | 2026-11-19 | Phiên 65 — thẩm định Copilot (Tin #2509), Andy đồng ý (Tin #2510) |
