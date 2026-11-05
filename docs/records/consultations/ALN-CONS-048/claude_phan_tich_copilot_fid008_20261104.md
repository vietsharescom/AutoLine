# Claude phân tích Copilot đánh giá ALN-FID-008 v0.1
Người viết: Claude AutoLine (Opus 5.5) | Ngày: 2026-11-04 (giờ Andy UTC−5) | Yêu cầu Andy: *"pilot đánh giá thật về fid 08. phân tích báo cáo tôi trước approve"*
Đọc: [copilot_fid008_20261104.md](copilot_fid008_20261104.md) (nguyên văn) · [ALN-FID-008](../../../features/ALN-FID-008_20261104_MASK_OBB.md) v0.1 · [ALN-RPT-022](../../reports/ALN-RPT-022_20261104_MASK_OBB_KE_HOACH_CUOI/README.md) §1
Mức: **V0** đo trên tệp · **V1** suy từ số đo (heuristic) · **V3** ý kiến. ⚠️ Claude viết FID-008 → dễ bênh mình.

## 0. Kết luận
Copilot duyệt có điều kiện, yêu cầu sửa 3 điểm. **Số đo trên pilot ủng hộ S1 và S2** — S2 còn đúng hơn Copilot nói, theo hướng khác. S3 nhận nhưng chuyển thành **số đo của EXP-030**, không phải unit test. → Đã sửa thành **FID-008 v0.2 DRAFT**.

## 1. Kiểm từng điểm bằng số (đo trong phiên)
| # | Copilot | Số đo (pilot b3 + L01, không gold / Q4) | Đánh giá | Sửa ở v0.2 |
|---|---|---|---|---|
| **S1** | Luật "mask < 2 % diện tích box → bỏ" có thể loại vết mảnh nhất (vết chiếm 1–3 % box) | Tỉ lệ bề rộng vết / bề ngang box (32 vết long scratch thẳng, FWHM): **min 0,020** · p10 0,049 · p25 0,089 · trung vị 0,125 (V1). Đó là khi vết chạy **hết** chiều dài box; vết ngắn hơn box thì diện tích còn nhỏ hơn | **Đúng.** 2 % nằm đúng ở mép dưới của dữ liệu thật → một luật diện tích đứng riêng sẽ loại nhầm vết mảnh / ngắn | Bỏ luật diện tích đứng riêng. Fallback chỉ khi **(a)** mask < 10 px, **hoặc (b)** diện tích < 2 % box **và** chiều dài skeleton < 30 % cạnh dài box |
| **S2** | Luật "trục lệch > 15° → không chắc" — vết có thể hơi xiên thật; dùng góc + độ thuôn + "overlap gain" | Góc tối đa một vết **nằm trong box** có thể lệch trục box = atan(ngắn / dài): long scratch trung vị **8,3°** (p75 11,4°, 5 / 60 box > 15°) · crushed trung vị **15,4°** (26 / 52 > 15°) · deposit 22,1° (V0) | **Đúng nhưng vì lý do khác.** Một ngưỡng cố định 15° vừa **quá lỏng** với long scratch (box thuôn, mask lệch > ~8° đã là bất thường), vừa **quá chặt** với crushed / deposit (box gần vuông, lệch 15–20° vẫn nằm trong box). "Overlap gain" Copilot nêu **không tính được lúc chạy** (cần đáp án) → thay bằng tỉ lệ OBB nằm trong box | Ngưỡng góc **theo hình box**: lệch > atan(ngắn / dài) + 5°, **chỉ xét khi** mask đủ thuôn (dài / rộng ≥ 3); mask không thuôn → không xét góc. Thêm: < 70 % diện tích OBB nằm trong box nháp mở rộng 20 % → không chắc |
| **S3** | Thêm T8: P1 và P2 trên cùng box phải cho OBB trùng ≥ X | — (cần SAM 3 thật) | **Nhận**, nhưng T8 cần GPU + SAM → không phải unit test; X chưa có căn cứ | T8 = **số đo của EXP-030 bước 1**: IoU đa giác OBB(P1) ↔ OBB(P2) trên pilot, báo phân bố; box có IoU thấp **ưu tiên vào mẫu kiểm lỗi mask**. Không đặt X làm cổng |
| g | g = 1 là giả định mạnh; ghi g = 0,5 / 1 / 1,5 trong metadata | Bề rộng sợi LineVue chưa đo (ALN-149) | **Nhận một phần.** Chạy 3 giá trị rồi chọn trên Q4 = chọn sau khi xem | g **chọn trên pilot** (OOF, như cỡ crop); 0,5 / 1,5 chỉ báo **độ nhạy**, không chọn lại |
| Ngưỡng D − B | D − B < 0,05 → "SAM không đáng" | RPT-022: +0,10 = mức triển vọng (QĐ 140) | **Nhận** làm cách đọc 3 vùng (mô tả, không cổng) | ≥ 0,10 có triển vọng · 0,05–0,10 chưa rõ · < 0,05 SAM không đáng cho OBB → Stage 1 dùng nhánh B |
| Khen | D vs B · OBB robust · 3 trạng thái · test trước; co bề ngang "sáng tạo nhất, thích hơn SAM" | — | Đồng ý hướng; khen ≠ bằng chứng — co bề ngang mới có V1 trên 32 vết | — |
| Điểm số | Mục tiêu 9,5 / 10 · kiến trúc 9 / 10 · test-first 10 / 10 | — | Chủ quan, không dùng | — |

## 2. Copilot chưa nêu (Claude bổ sung vào v0.2)
1. **Co bề ngang có thể bám nhầm khe sợi / bóng** — mặt cắt độ sáng lấy đỉnh lệch nền lớn nhất; khe giữa sợi cũng là vạch tối dọc trục. Giảm: chỉ co khi đỉnh nằm trong **phần giữa 80 %** bề ngang box (khe sợi thường ở mép box người vẽ) **và** cao hơn đỉnh thứ hai ≥ 1,5 lần; không thì không co. Kiểm ở mẫu kiểm lỗi (nhãn `wrong_object`).
2. **Percentile 2 / 98 trên mask quá ít pixel** (vết 2,5 px × 30 px ≈ 75 px) dễ dao động → mask < 50 px dùng min / max thay percentile (vẫn bỏ mảnh xa trục trước).
3. **T3 phá thử**: test chấm đen xa trục phải **đỏ** với cách cũ `minAreaRect` — giữ (đã có ở v0.1 §5).

## 3. Andy cần quyết
Duyệt **FID-008 v0.2** (đã sửa S1 · S2 · S3 · g · 3 vùng đọc + 2 bổ sung) để code — **khuyến nghị duyệt**.
