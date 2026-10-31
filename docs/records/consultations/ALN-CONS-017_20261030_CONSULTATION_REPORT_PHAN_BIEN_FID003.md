# ALN-CONS-017 — Tổng hợp tư vấn: Copilot + Grok + GPT phản biện FID-003 v0.1
ID: ALN-CONS-017 | Version: v1.0 | Status: DONE | Date: 2026-10-30
Loại: TỔNG HỢP TƯ VẤN
Liên quan: ALN-FID-003 v0.1 DRAFT · QĐ 32, 33, 36 · EXP-013 · FID-006 v0.2
Nguồn tư vấn: Copilot · Grok · GPT — nguyên văn ở `ALN-CONS-017/` (không sửa)
Dự án: AutoLine (project_id: autoline)

## 1. Nguồn tư vấn
| Nguồn | Tệp nguyên văn (byte, sha256) | Trả lời cho câu hỏi nào (phiếu ALN-CONS-… / Andy tự hỏi: "…") | Ngày |
|---|---|---|---|
| Copilot | [copilot_fid003.md](ALN-CONS-017/copilot_fid003.md), 4.792 byte, `c655b39d…` | không có phiếu; Andy gửi FID-003 v0.1, yêu cầu Claude "đánh giá từng dòng" (Tin #443) | 2026-10-30 |
| Grok | [grok_fid003.md](ALN-CONS-017/grok_fid003.md), 6.519 byte, `4f4395bf…` | không có phiếu; Andy Tin #445 "GHI NOTE LẠI VÀ TIẾP VỚI GROK" | 2026-10-30 |
| GPT | [gpt_fid003.md](ALN-CONS-017/gpt_fid003.md), 32.110 byte, `3f6c5d7c…`; tiêu đề ghi nhầm CONS-015 | không có phiếu; Andy Tin #449 "GHI NOTE LẠI RỒI ĐÁNH GIÁ GPT" | 2026-10-30 |

## 2. Phân tích từng báo cáo
### 2.1 Copilot, theo dòng tệp nguyên văn
| Dòng | Copilot nói | Claude kiểm chứng | Kết luận |
|---|---|---|---|
| 1 | Góc nhìn CV công nghiệp | Tự xưng, không có nguồn nào cả bài | Bỏ qua |
| 5 | Đồng ý mục tiêu, chưa khoá | Đúng: FID đang DRAFT, chưa rà theo CA-011 | **Nhận** |
| 9–15 | R14, R15, R19 là shortcut thật | R14 V0 (26,7 %); R15, R19 trong RPT-007 là để sau | Nhận, R19 chưa có số |
| 19 | Nhảy quá nhanh sang che toàn nền, chưa có bằng chứng detector | **Đúng nhất bài.** QĐ 33 ghi là ứng viên, nhưng §2 FID đặt tô toàn nền vào đợt 1 như đã chốt | **Nhận** |
| 22–48 | Tách đợt 1, 2; làm artifact trước | Hợp lý, đúng thứ tự thí nghiệm | Nhận |
| 50–66 | Không đụng raw | Andy đã yêu cầu (Tin #361) | Nhận |
| 68–86 | Lineage là LG-2 cho ảnh | Đúng hướng, nhưng §3.3 FID chưa có `parent_image_id`, `kind: derived`: chưa khớp FID-006 H1 | Nhận, **Claude phải sửa** |
| 89–128 | Train cable-only có thể tụt khi gặp ảnh thật / mask lỗi | Rủi ro thật, FID §6 mục 6 có nhắc. "cropped" đọc lệch: FID giữ khung, không cắt | Nhận rủi ro |
| 130–145 | EXP nhỏ RAW vs Masked vs Bottom-strip, chỉ cần RF-DETR | **Nhận thiết kế.** §3.2 thiếu nhánh Bottom-strip. "rất nhỏ" là **lạc quan**: cần code train + cổng (FID-006), baseline A nhiễm nên không dùng, chưa có gold LineVue | Nhận, ghi chi phí |
| 147–175 | SAM 3 yếu nhất ở LineVue | LVL kiểm 19 / 20 mask đúng (20 ảnh, V0 đọc RPT-015). "EXP-013 đã chứng minh" đúng cho sợi chìa, nhưng đó là đường thẳng, không phải SAM 3 | Nhận một phần |
| 179–185 | Lưu `mask_confidence`, `mask_area` | Rẻ, hữu ích | Nhận |
| 187–197 | Mask bất thường → **skip normalization** | **SAI.** Ảnh gốc lọt vào cùng tập còn thước, và chính việc khác xử lý thành dấu mới, trái nguyên tắc QĐ 32. Đúng: đánh dấu `mask_failed`, **loại khỏi train + đếm riêng** như `allow_degraded` của `prep` | **Không nhận** |
| 199–231 | T1 pixel trắng là metric xấu, đổi sang sample audit | Đúng, **nặng hơn Copilot nói:** sau khi tô, ngoài mask luôn một màu nên T1 **luôn PASS**, vô nghĩa. Rủi ro thật là thước **nằm trong mask** | **Nhận**, đổi T1 |
| 233–260 | T2 quá khắt khe, 180 ảnh nhỏ, ghi provisional | Đọc lệch: 180 ảnh là thử trước, T2 đo trên toàn bộ box. "provisional" hợp lý cho ngưỡng Claude đề xuất | Nhận nhãn tạm |
| 261–279 | Đổi mục tiêu thành Artifact suppression | Mô tả đúng hơn | **Nhận** |
| 281–292 | T6 Mask success rate 99 / 95 % | Nhận chỉ số; số là ví dụ, chưa định nghĩa "thành công" | Nhận, định nghĩa |
| 294–302 | T7 đo riêng broken strand | Đã có trong T2 | Không cần thêm |
| 304–311 | Bảng phán quyết | Khớp phân tích trên; màu nền đã là EXP ở §3.2 | Nhận |
| 314–328 | Không khoá v1.0, EXP trước, thêm xử lý mask hỏng | Đồng ý | **Nhận** |
| 330 | Quyết định học hình thái lỗi hay học artifact | Khung nhìn đúng, không phải bằng chứng | Ghi nhận |

### 2.2 Grok, theo dòng tệp nguyên văn
| Dòng | Grok nói | Claude kiểm chứng | Kết luận |
|---|---|---|---|
| 2–5 | Tách đợt, giữ toạ độ, có dự phòng, T1–T4 rõ | T1 không rõ mà **vô nghĩa** (xem Copilot 199–231) | Nhận trừ T1 |
| 7, 13 | SAM 3 chậm, có thể OOM trên 6 GB, Qwen box chưa chứng minh | **Quá lời:** LVL đo SAM 3 1,14 GB, 882 / 882 ảnh có mask, 19 / 20 đúng trên mẫu 20 ảnh (V0 đọc RPT-015, EXP-021). Chạy tách khỏi Qwen là được | Không nhận mức "Cao" |
| 8, 21, 73 | Chọn màu bằng EXP; mặc định xám 128 hoặc đen | Nhận EXP. Xám 128 sát độ sáng cáp (141–165, EXP-013 lượt 1, chưa dùng chính thức) | Đề nghị mặc định **đen**, V3 |
| 10 | Chưa có kế hoạch mask kém, "cable 2 mờ" | Đúng ý đầu. **"Cable 2 mờ" là SAI** (CA-007) | Nhận ý đầu |
| 12 | Hydro ưu tiên màu + morphology | Khớp thử 180 ảnh | Nhận |
| 15–17 | Đợt 1 bắt buộc Hydro, LineVue best-effort | **Hay:** thước chỉ thấy ở Hydro (EXP-013). Nhưng "chưa che hoàn toàn" không được trộn vào cùng một tập: ảnh LineVue chưa che không vào train chung | **Nhận có điều kiện** |
| 22 | Xanh dương / tím: model học "màu nền = không lỗi" | **SAI logic:** màu cố định trên mọi ảnh nên không đi cùng nhãn | Không nhận |
| 25 | Dẫn xuất mang `source_image_id` | FID-006 dùng `parent_image_id`; khai `source_video` không được tin | Sửa theo FID-006 |
| 30, 71 | broken strand cho thấp hơn, nhưng lại duyệt T2 | Tự mâu thuẫn. Giữ ý chung: báo riêng, không nới mask để đạt số | Nhận phần chung |
| 34 | T5 "không kém" chưa định nghĩa | **Đúng, lỗi của Claude.** Dùng δ + `compare` FID-000 | **Nhận** |
| 69 | Ánh xanh: morphology chặt hơn | **SAI kỹ thuật:** morphology đổi mask, không đổi màu trên cáp | Không nhận |
| 70 | Đồng ý tô ngoài mask thay dải đáy | Trái QĐ 33 (ứng viên), chưa có bằng chứng detector | Không nhận |
| 82 | Ghi `normalize_version`, `mask_method` | Cần cho lineage | **Nhận** |
| 83 | Test: sợi chìa giữ, thước biến mất | Nhận, thêm "thước không nằm trong mask" | Nhận |

### 2.3 GPT, theo dòng tệp nguyên văn
| Dòng | GPT nói | Claude kiểm chứng | Kết luận |
|---|---|---|---|
| 6–10 | Tách segmentation · normalization · chính sách đầu vào | Đúng, FID đang gộp | **Nhận** |
| 75–84, 202–210 | 3 mask + `UNCERTAIN_BOUNDARY`, không dilation trơn | Thử 180 ảnh mất đầu sợi chìa, khớp. Dilation 12 px còn để lại viền xanh, khớp | **Nhận**; review tay từng ca không làm nổi trên 4.798 ảnh → vùng không chắc **mặc định giữ**, audit mẫu |
| 100 | "Ngoài mask" khác "nền" | Câu đúng trọng tâm nhất | **Nhận** |
| 145–147 | Model học đường viền mask | **Mới, cả 2 nguồn kia không thấy.** Sợi chìa làm mask nhô ra | **Nhận**, đo FP gần biên |
| 158, 333 | Không chọn màu trên gold, xác nhận trên dữ liệu chưa chọn | Đúng. Với Hydro: chọn trên fold chọn, không trên fold chấm | **Nhận** |
| 160–194 | **Vòng phụ thuộc Qwen → SAM 3 → chuẩn hoá → Qwen** | **Lỗi thiết kế thật, Claude bỏ sót.** LineVue cần Qwen nhìn ảnh gốc | **Nhận**: bootstrap là ngoại lệ có ghi, không thành pseudo-label |
| 224–233 | T3: residual ngoài mask + bảo toàn pixel trong mask | Đúng, và tránh xoá màu thật trên cáp | **Nhận** |
| 238–251 | T1 tách tự động + audit; thước chạm cáp | Khớp Copilot; "thước nằm trong mask" cùng ý Claude | **Nhận**; thước đo được chỉ ở Hydro |
| 254–298 | T2: tâm box không chứng minh giữ lỗi, thêm diện tích + xem tận mắt | **Đúng, lỗi lớn nhất của T2.** Tâm trong mask nhưng đầu sợi bị tô thì T2 vẫn đạt. 180 ảnh có 12 / 149 box phủ < 50 % | **Nhận**, bỏ ngưỡng 99,5 / 98 làm cổng chính |
| 292–293 | Chưa rõ 180 ảnh là gì | Có số: Hydro, 342 box, 149 `broken strand`, chỉ số tâm box; FID chưa ghi | Sửa FID |
| 313 | Hash toàn raw | `data_table --deep` đã so sha | Nhận, dùng `--deep` |
| 335 | Báo riêng domain, dev LineVue | **Thiếu thực tế:** LineVue chưa có nhãn dev hợp lệ (nhãn v1.5 bị cấm, QĐ 10). EXP màu đợt đầu chỉ Hydro | Nhận nguyên tắc, ghi giới hạn |
| 340–364 | Tiêu đề lẫn S1–S5, tách crop | Đúng | **Nhận**: đổi tên, Đợt 2 ra FID khác |
| 378–394 | Lineage 13 trường, lưu cả mask | Đúng, thêm `parent_image_id` + `kind: derived` theo FID-006 | **Nhận** |
| 401 | Người chuẩn hoá không xem điểm gold | Không khả thi: một người + Claude. Thay bằng sổ đọc gold (LG-5) | Không nhận |
| 456–471 | 3.4 chỉ để thử, không train, không đánh giá chính thức | **Nhận.** "Không đưa gold vào" không áp được nguyên văn: toàn bộ Hydro là gold k-fold; áp cho video gold LineVue | Nhận có sửa |
| 509 | Thà còn ít nền hơn mất đầu sợi | Khớp mục tiêu không mất lỗi | **Nhận làm nguyên tắc** |

### Lỗi Claude các nguồn chưa thấy
- **§3.4 tự mâu thuẫn:** "không train trên ảnh gốc chưa che" trong khi EXP so sánh cần nhánh RAW. Sửa: RAW chỉ là nhánh đối chứng trong EXP, model đó không được dùng.
- **T1 "xem mẫu 60 ảnh" đụng QĐ 36** (bỏ xem tay 60 ảnh khảo sát). Đây là kiểm phương pháp, cần ghi rõ.

## 3. So sánh các báo cáo
| Chủ đề | Copilot | Grok | GPT | Claude kiểm chứng (V0 / V1 / SAI / V3) | Kết luận |
|---|---|---|---|---|---|
| Khoá FID-003 | chưa | chưa, sửa trước | chưa, 7 P0 | Đúng | Sửa v0.2 |
| Tô toàn nền | chưa có bằng chứng | đồng ý ngay | đồng ý có điều kiện | QĐ 33 ghi ứng viên | **Copilot** |
| Mask hỏng | bỏ qua chuẩn hoá (SAI) | chưa nói cách | REVIEW / FAIL, không vào train | Bỏ qua làm lọt thước | **Loại + đếm riêng** |
| LineVue đợt 1 | lo SAM 3 | best-effort | giữ, có cổng mask | Thước chỉ thấy ở Hydro | **Grok**, không trộn ảnh chưa che |
| SAM 3 | yếu nhất | Cao | cần benchmark, chạy tuần tự | V0 LVL: 1,14 GB, 19 / 20 mẫu | Rủi ro vừa, đo lại |
| T1 | đổi sang audit | cho là rõ | tự động + audit + thước chạm cáp | Sau tô luôn PASS | **Copilot**, sửa sâu hơn |
| T2 | tạm thời | giữ, báo riêng | **chưa duyệt, thêm diện tích + xem tay** | Ngưỡng Claude đề xuất | Tạm, không nới mask |
| T5 | không nói | định nghĩa rõ | định nghĩa rõ, cấm gold | Mơ hồ thật | **Grok** |
| Màu nền | cần EXP | cần EXP | cần EXP, đo biên mask | Đồng thuận | EXP, nhánh thêm Bottom-strip (Copilot) |

Hai nguồn cùng ý ≠ đúng (C4). Ý V3 không đưa vào SRS / FID.

## 4. Phương án tốt nhất + kế hoạch thử nghiệm đề xuất
**Cập nhật theo GPT:** thêm bootstrap có ghi · 3 mask + vùng không chắc mặc định giữ · T2 đổi thành tâm + diện tích + xem tay danh sách box bị cắt, **bỏ cổng 99,5 / 98** · T3 residual + bảo toàn cáp · đo FP gần biên mask · lineage đủ trường · đổi tên FID, S1–S5 ra FID khác · dự phòng tô đáy chỉ để thử. **Thứ tự Andy: bài trên bỏ "nhãn ngưỡng tạm" của T2.**

**FID-003 v0.2:** đổi mục tiêu thành **loại artifact** · đợt 1 chặn train chỉ gồm **thao tác tối thiểu đã biết cần** (bỏ thước + dải), tô toàn nền là **ứng viên** · EXP 3 nhánh RAW / Bottom-strip / Masked, Hydro, cùng fold, cùng detector, xem riêng `broken strand` · mask hỏng → `mask_failed`, loại khỏi train · T1 đổi thành "không có thước trong mask" · thêm T6 · nhãn ngưỡng tạm · lineage khớp FID-006 · **đợt 1 bắt buộc cho Hydro; LineVue làm ở đợt sau, ảnh chưa che không vào train chung** · T5 dùng δ + `compare` FID-000 · ghi `normalize_version`, `mask_method` · test sợi chìa, thước · mặc định dự phòng màu đen (V3).

**Hệ quả:** nhánh so cần code train (đợt 3d) + cổng FID-006. Trước đó, che thước tối thiểu theo 3.4 đủ cho zero-shot.

**Andy cần quyết:** cho sửa FID-003 lên v0.2 như trên.

## 5. Không nhận — vì sao (để lần sau không hỏi lại)
- GPT: người chuẩn hoá không xem điểm gold (không khả thi, dùng sổ đọc) · review tay mọi vùng không chắc.
- `skip normalization` khi mask hỏng: làm lọt thước, tạo dấu khác biệt.
- T7 riêng: đã có trong T2.
- Grok: xanh dương / tím rủi ro nhãn · morphology xử lý ánh xanh · "cable 2 mờ" · SAM 3 rủi ro cao trên 6 GB.
- T2 "trên 180 ảnh": 180 ảnh là thử trước, không phải mẫu đo T2.

## 6. Việc tiếp theo
Sửa FID-003 v0.2 sau khi đọc `sam3_run`, `prep`, code mask LVL theo CA-011. **Xong:** FID-003 v0.2 viết theo §4, Andy duyệt → v1.0 APPROVED (QĐ 41).

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.1 | 2026-10-30 | Tạo (Andy Tin #443) |
| v0.2 | 2026-10-30 | Thêm Grok, bảng so sánh, gộp đề xuất (Andy Tin #445) |
| v0.3 | 2026-10-30 | Thêm GPT: vòng phụ thuộc bootstrap, T2 sửa mạnh, học biên mask (Andy Tin #449) |
| v1.0 | 2026-10-30 | DONE: FID-003 v1.0 APPROVED theo phương án §4 (QĐ 41, Andy Tin #469) |
