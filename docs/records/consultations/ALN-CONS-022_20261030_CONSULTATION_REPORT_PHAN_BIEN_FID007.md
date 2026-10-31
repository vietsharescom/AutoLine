# ALN-CONS-022 — Tổng hợp tư vấn: GPT kiểm FID-007 v1.0 (bộ lớp) trước khi Andy vẽ gold
ID: ALN-CONS-022 | Version: v1.0 | Status: DONE | Date: 2026-10-30
Loại: TỔNG HỢP TƯ VẤN
Liên quan: ALN-FID-007 v1.0 APPROVED · FID-000 v0.6 · FID-001 v1.2 / v1.3 · FID-002 (chưa viết) · ALN-REF-011 · QĐ 26 (5), 37, 38
Nguồn tư vấn: GPT — nguyên văn ở `ALN-CONS-022/` (không sửa)
Dự án: AutoLine (project_id: autoline)

## 1. Nguồn tư vấn
| Nguồn | Tệp nguyên văn (byte, sha256) | Trả lời cho câu hỏi nào (phiếu ALN-CONS-… / Andy tự hỏi: "…") | Ngày |
|---|---|---|---|
| GPT | [gpt_fid007_v10.md](ALN-CONS-022/gpt_fid007_v10.md), `60355e3b…` | không có phiếu; Andy phiên 6 "NEXT LÀ FID 007" → "TƯ VẤN CỦA GPT …\Andy_Note\GPT.md" | 2026-10-30 |

## 2. Phân tích từng báo cáo
GPT đọc FID-007 v1.0, **không** có ảnh REF-009 / REF-011 và nguyên văn S1 (GPT dòng 296 tự nói). Verdict: "GIỮ TAXONOMY, HOÀN THIỆN ANNOTATION POLICY TRƯỚC GOLD". Claude đối chiếu FID-007 + tệp thật:

| Dòng | GPT nói | Claude kiểm chứng (V0) | Kết luận |
|---|---|---|---|
| 13–34 | Giữ 7 lớp, 16 cặp lớp × mức; không `other`, không mức thành lớp; 3.864 box ≠ 3.864 lỗi | Khớp FID-007 §3.1, A3 | Giữ |
| 37–50 | **P0.1** hai nguồn sự thật: `hydro7_manifest.yaml` và `autoline.project.yaml` cùng định nghĩa lớp / mức | **Đúng:** §3.4 gọi manifest là "manifest khoá" **và** project.yaml mục `classes` là "nguồn duy nhất". Cả hai tệp **chưa tồn tại** (ALN-043 chưa làm) → sửa văn bản trước code, không tốn | Manifest = nguồn chuẩn; project.yaml chỉ trỏ `taxonomy_id` + `taxonomy_version` + `manifest_sha256` |
| 51–75 | **P0.2** ranh giới broken / welded; bảng tình huống cho pilot | Đúng: D2 mới là cảnh báo. Bảng tình huống **không phải định nghĩa** — thuộc pilot ALN-044 | Thêm bảng tình huống vào §3.7, kết luận từng ô do pilot |
| 76–91 | **P0.3** B3 là luật tạm; IoU không phải luật phân loại; pilot đếm ca B3 | B3 đã ghi "luật tạm" + "IoU không chứng minh" | Thêm: pilot đếm riêng số ca B3; chưa gặp → "chưa xác nhận" |
| 92–112 | **P0.4** C4 cần quy trình thao tác; pilot đo 2 lần độc lập | Đúng, C4 chưa có bước, chưa lưu vị trí đo | Thêm 6 bước C4 + lưu vị trí đo khi so ngưỡng; pilot đo lặp |
| 113–122 | **P0.5** 3 lý do mức không trộn; box bất định không có mức mặc định | C5 đã có 3 lý do; "không mặc định" có ở §3.3 cho box chắc, chưa nói cho box bất định | Thêm câu |
| 123–143 | **P0.6** D1 mục (5) để mở "FID-000 / FID-002 quyết" | **Đúng:** FID-000 v0.6 **không có** luật vùng bất định (Q3 chỉ nói khung UNKNOWN Hydro) | **Câu mở thật**, chặn ALN-031 (gold LineVue), **không** chặn code Hydro 3a-1. Ghi điều kiện: FID-002 + bổ sung FID-000 trước khi vẽ gold |
| 145–160 | **P0.7** validator (T5: chặn box thiếu `muc`) mâu thuẫn D1 (box bất định không lớp, không mức) | **Đúng, mâu thuẫn trong văn bản** | Schema 3 loại: box chắc · vùng bất định (có `uncertainty_reason`, không lớp / mức) · chưa hoàn tất (validator chặn) |
| 161–174 | **P0.8** 2 phiên bản ở 3 cấp: project / task · export · manifest dữ liệu | T12a có project / task + export; **thiếu** cấp manifest dữ liệu sau khi đọc export | Thêm cấp 3 vào T12a |
| 177–194 | **P1.1** bảng mẫu đa dạng theo nhóm, không theo box | **V0 `mau_51.json`:** 48 ADEQUATE (3 nhóm khác nhau) + **3 INSUFFICIENT = bent / important, cả 3 ô cùng nhóm `C2:075_00`**; đếm trên nhãn: bent / important chỉ **1 nhóm** trong toàn Hydro (các cặp lớp × mức khác 6–74 nhóm). Code chọn mẫu đã ưu tiên khác nhóm. Câu FID §3.5 "bent / important đủ 3 ví dụ nhưng ít đa dạng" **sai**: chỉ 1 nhóm | Sửa câu §3.5 |
| 195–204 | **P1.2** người ≠ anchor model; quyền dùng không tự chuyển | V0: 51 / 51 ô `permitted_use` = `human_reference` + `internal_documentation`, không ô nào `model_anchor` | Đúng sẵn; thêm "mỗi anchor có manifest sử dụng riêng" |
| 205–216 | **P1.3** quyền dùng theo 5 mục đích; chưa xác nhận = không được phép | Khớp §3.5 "dùng cho model / giao ra ngoài cần kiểm riêng" | Ghi rõ mặc định = không được phép |
| 217–232 | **P1.4** T10 báo theo lớp, nhầm lớp, nhầm mức, không đủ tin, đáng lẽ bất định | T10 chưa làm (`bai_kiem.html` chờ Andy) | Thêm cột báo cáo; vẫn không điểm tổng |
| 233–249 | **P1.5** pilot ghi 4 loại thay đổi + nguyên nhân | §3.7 đã "so lớp, mức, số box, hình học; ghi nguyên nhân" | Đúng sẵn |
| 250–264 | **P1.6** B4 vs Recall (nhóm, lớp) | FID-000 v0.6 A7 đã có | Đúng sẵn |
| 265–278 | **P1.7** canary từng tầng `muc` | Canary 10–12 có; thiếu "không gán mức mặc định", "bất định không thành box chắc khi chuyển" | Thêm 2 canary |
| 279–285 | **P1.8** `muc` không vào mục tiêu chia | **V0 `hydro.py`:** S1 / repair chỉ dùng lớp + cáp, **không** dùng `muc`. Nhưng FID-007 §3.1 ghi "giữ `muc` … để báo cáo và **phân tầng khi chia**" — trái FID-001 §3.3 + QĐ 26 (5) "mức chỉ báo cáo" | Sửa câu §3.1: chỉ báo cáo |
| 297–310 | Thứ tự 10 bước, ALN-031 sau cùng | Backlog V0: ALN-031 chặn bởi ALN-030 + ALN-044; ALN-043, ALN-044 chặn bởi ALN-041. **Thiếu:** ALN-031 không chặn bởi ALN-043, dù FID-007 T12a (phiên bản + hash trên CVAT) là "P0, trước ALN-031" | Thêm ALN-043 vào `blocked_by` của ALN-031 |

## 3. So sánh các báo cáo
Một nguồn (GPT). 3 điểm GPT bắt đúng là **mâu thuẫn trong chính văn bản FID-007** (P0.1 hai nguồn, P0.7 validator ↔ D1, P1.8 `muc` khi chia); 1 câu FID sai so dữ liệu do Claude kiểm thêm (bent / important 1 nhóm). P0.6 là câu mở thật giữa FID-007 ↔ FID-000 ↔ FID-002.

## 4. Phương án tốt nhất + kế hoạch thử nghiệm đề xuất
**FID-007 v1.1 DRAFT** — giữ 7 lớp, 16 mức, B / C / D đã duyệt; chỉ làm rõ + sửa mâu thuẫn:
1. §3.4: manifest là nguồn chuẩn duy nhất; project.yaml chỉ trỏ (P0.1).
2. §3.3 + T5: schema 3 loại annotation; validator không chặn vùng bất định hợp lệ (P0.7).
3. §3.1: `muc` chỉ báo cáo, không vào chia (P1.8).
4. §3.5: bent / important chỉ 1 nhóm → INSUFFICIENT (V0).
5. C4 6 bước + lưu vị trí đo; C5 box bất định không mức mặc định (P0.4, P0.5).
6. §3.7 pilot: bảng tình huống broken / welded / spaced, đếm ca B3, đo C4 lặp (P0.2–P0.4).
7. T10 thêm cột báo cáo (P1.4); T12a thêm cấp manifest dữ liệu (P0.8); 2 canary mới (P1.7).
8. **Câu mở (chặn ALN-031, không chặn ALN-040):** vùng bất định tác động ghép / FP / FN / mẫu số thế nào — FID-002 định schema, FID-000 bổ sung luật (P0.6).

## 5. Không nhận — vì sao (để lần sau không hỏi lại)
- Không có điểm nào bác bỏ. P1.5, P1.6, P1.2 (phần ranh giới người / model) đã có sẵn trong FID-007 / FID-000 — chỉ ghi "đúng sẵn".
- Thứ tự ưu tiên trong bảng tình huống broken / welded: GPT tự nói không được suy từ tên lớp; Claude không đặt.

## 6. Việc tiếp theo
Andy duyệt viết FID-007 v1.1 → Andy duyệt v1.1 → ALN-043 code `classes.py` theo manifest chuẩn → T8 / T12a → ALN-044 pilot → ALN-031.

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.1 | 2026-10-30 | Tạo (phiên 6, Andy "TƯ VẤN CỦA GPT …\Andy_Note\GPT.md") |
| v1.0 | 2026-10-30 | DONE: FID-007 v1.1 APPROVED (QĐ 52, Andy "duyệt FID-007 v1.1") |
