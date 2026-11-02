# ALN-CONS-033 — Phiếu yêu cầu tư vấn: thiết kế bộ lớp linh động (mở rộng / thu hẹp lớp, nhiều lĩnh vực kiểm định) và ảnh hưởng tới AutoLine hiện tại
ID: ALN-CONS-033 | Version: v1.0 | Status: DONE | Date: 2026-11-02
Loại: PHIẾU YÊU CẦU
Liên quan: ALN-REF-013 (bối cảnh — dán trước nếu AI mới) · ALN-FID-007 v1.6 · SRS-DATA-001 · QĐ 18 · CONS-028 F30 · source `20261102_andy_aln_lop_linh_dong_luon_co_other.md`, `20261102_andy_aln_khong_doan_mo_ban_giao_kinetrics.md`
Nguồn được hỏi: tuỳ Andy (GPT · Grok · Copilot · Gemini) — nguyên văn trả lời lưu `ALN-CONS-033/` (không sửa)
Dự án: AutoLine (project_id: autoline)

<!-- Andy 2026-11-02 (hàng đợi #566): "đã hiểu ý tôi, viết tôi consultation request. cung cấp data linevue hydro sơ bộ các lớp hay là thông tin về công nghiệp kiểm định các ngành áp lực như kinetric và họ muốn như vậy thì thiết kế thế nào tối ưu và hiện nay autoline đang làm thì thay đổi có ảnh hưởng nhiều không?"
     Cách gửi: AI mới → dán ALN-REF-013 toàn bộ rồi dán §1 phiếu này. AI đã tư vấn trước → chỉ dán §1 (tự đủ).
     Lưu ý ALN-REF-013 v1.1 còn ghi "7 lớp, không other" là ràng buộc — phiếu này mở lại đúng ràng buộc đó (§1.3).
     Phiếu không khẳng định gì về công ty bên nhận ("kinetric" — Andy chưa nêu tên đầy đủ): chỉ hỏi về ngành kiểm định nói chung. -->

## 1. Phiếu yêu cầu tư vấn (dán nguyên phần này cho AI)
Ai soạn: Claude AutoLine (trưởng kỹ thuật dự án), theo yêu cầu của Andy (chủ dự án).

### 1.1 Mục đích — chúng tôi muốn gì
AutoLine là **pipeline tự gán nhãn lỗi trên ảnh kiểm định** (VLM / GPT đề xuất → người kiểm / sửa trên CVAT → train model nháp → lặp; gold không bao giờ train). Dự án đầu là dây cáp điện (dữ liệu chuẩn Hydro-Québec + dữ liệu khách LineVue). Thiết kế sẽ được **bàn giao** cho một đơn vị kiểm định công nghiệp (ngành điện / áp lực); chuyên gia bên nhận sẽ tự định nghĩa lớp cho sản phẩm của họ.
Hiện bộ lớp bị **khoá cứng đúng 7 lớp Hydro, không có `other`**. Chủ dự án yêu cầu đổi: **bộ lớp phải linh động nhất có thể** — thêm lớp, bớt lớp, đổi bộ lớp theo loại sản phẩm, thậm chí sang lĩnh vực khác (lò hơi, thiết bị áp lực: gỉ sét, ăn mòn…) — **mà không phải đập bỏ** những gì đã làm; **luôn có `other`** cho chỗ chưa rõ.
Nhờ bạn: (1) đánh giá hướng thiết kế ở §1.4, chỉ chỗ sai / thiếu / có cách tốt hơn; (2) cho thông tin thực tế về **cách ngành kiểm định (điện, áp lực, lò hơi) phân loại lỗi** để thiết kế không lệch thực tế; (3) đánh giá **ảnh hưởng của việc đổi** tới phần AutoLine đã làm (§1.5). Trả lời theo khuôn §1.7. Bạn không cần đồng ý.

### 1.2 Hiện trạng — bộ lớp và dữ liệu (V0 = đo trên tệp / code AutoLine)
**Hydro-Québec (CableInspect-AD)** — 7 lớp chuyên gia, mức theo bảng S1 của Hydro (Hydro chỉ công bố định nghĩa MỨC, không công bố định nghĩa LỚP):
| class_id | Lớp | Mức |
|---|---|---|
| 1 | broken strand | partial · complete · extracted |
| 2 | welded strand | superficial · partial · deep |
| 3 | bent strand | light · important |
| 4 | long scratch | light · important |
| 5 | crushed | light · important |
| 6 | spaced strand | light · important |
| 7 | deposit | light · important |

**LineVue (dữ liệu khách, dây cáp khác Hydro)** — 2.241 ảnh / 18 video (V0). Không có chuyên gia LineVue; nhãn thư mục chỉ có "anomaly / good".
- Phân bố lớp ước từ nhãn cũ dự án trước (V2): crushed ~39 % · long scratch ~30 % · spaced ~19 % · deposit ~6 % · broken / welded / bent ~2 %.
- **Pilot 25 ảnh (2026-11-02, chủ dự án vẽ mù, không chuyên — V0):** 82 box: long scratch 39 · crushed 33 · deposit 9 · welded 1 · **broken / bent / spaced 0** · 8 vùng "không chắc / không phải lỗi" · 5 ảnh không lỗi. Nhãn thư mục lệch người vẽ: 2 ảnh "anomaly" không thấy lỗi, 6 ảnh "good" có vết.
- **GPT chọn 1 trong 7 lớp trên đúng các box đó (3 lượt, đa số — V0):** trùng người vẽ 44 / 82 (54 %): long scratch 38 / 39 · deposit 5 / 9 · welded 1 / 1 · **crushed 0 / 33** (25 → long scratch). Trên 8 vùng người cho là "không phải lỗi / chưa rõ", GPT vẫn gán lớp lỗi cho 7.
- Quan sát của chủ dự án (chưa xác minh, không phải kết luận): LineVue có **nhiều loại dây** — video mới dây sợi bản rộng (~90 % ảnh), video cũ sợi tròn nhỏ giống Hydro, một video dây mảnh ít sợi; nhiều **chấm đen** (bụi / mốc?) — Hydro không gán nhãn chấm đen nên người vẽ không vẽ; ít vết cháy. Chủ dự án nêu "thực tế có khoảng 193 loại defect khác nhau, mỗi sản phẩm phân loại khác nhau" (con số chưa có nguồn).

### 1.3 Vấn đề — vì sao phải đổi
- Đề bài gốc (3 slide của James, người đặt bài) là pipeline cho **"từng lớp mới của từng dự án khách"** — tức linh động lớp là yêu cầu gốc. Nhưng thiết kế đã khoá **đúng 7 lớp Hydro, cấm `other`** (SRS-DATA-001, QĐ 18), và các vòng tư vấn trước được dặn **"đổi bộ lớp = ngoài phạm vi"**.
- Hệ quả thấy ngay: LineVue gần như chỉ có 3–4 lớp; chấm đen / mốc / đổi màu không có chỗ ghi; GPT bị ép chọn 1 trong 7 nên gán lỗi cả vùng không phải lỗi; sang ngành khác (lò hơi) thì 7 lớp dây cáp vô nghĩa.
- **Khó thật sự** (chủ dự án): chuyên gia vẽ box hiện **chỉ có cho Hydro**. Lĩnh vực / sản phẩm mới không có chuẩn trừ khi chuyên gia bên nhận cung cấp.
- **Ràng buộc giữ nguyên:** gold không bao giờ train · 1 người + GPU 6 GB + ngân sách GPT nhỏ · CVAT · khung 3 slide James · không đoán chi tiết lĩnh vực khi chưa có chuyên gia (bên nhận sẽ cung cấp).

### 1.4 Hướng chúng tôi đề xuất — 3 tầng (đối tượng cần kiểm, chưa quyết)
| Mã | Nội dung |
|---|---|
| L1 | **Tầng lĩnh vực (domain pack):** mỗi ngành một gói cấu hình — danh mục lớp, mức, luật vẽ, mô tả lớp cho VLM, ảnh mẫu. Gói đầu: `cable`. Sau: `boiler` / `pressure`… do chuyên gia bên nhận làm. |
| L2 | **Danh mục lớp** trong gói: mã lớp **cố định nghĩa, chỉ thêm, không xoá / không đổi nghĩa**; luôn có `other`. `cable` = 7 lớp Hydro (mã có tiền tố nguồn, vd `hydro.crushed`) + `other`; thêm sau vd chấm đen, mốc, đổi màu, bong tróc khi chuyên gia định nghĩa. |
| L3 | **Hồ sơ lớp** (profile) = tập con danh mục cho một sản phẩm / khách / loại dây, + `other`. Vd `hydro7` (7 + other) · `linevue_ban_rong` (long scratch, crushed, deposit, welded + other). CVAT, prompt VLM, model, thước chấm chỉ dùng lớp của hồ sơ; vết thuộc lớp ngoài hồ sơ → `other` (giữ mã gốc để tách lại sau). |
| L4 | **Đổi hồ sơ / phiên bản:** mỗi hồ sơ có version + sha; bỏ lớp = bảng chuyển "lớp cũ → other" để nhãn cũ không mất; thêm lớp = nhãn cũ đánh dấu "chưa xét lớp mới" (không coi là âm tính). Gộp dữ liệu giữa hồ sơ qua mã danh mục. |
| L5 | **`other` khi train:** chưa quyết — (a) không train, chỉ là thùng chứa · (b) train như một lớp · (c) dùng làm mẫu âm (vùng "không phải lỗi"). |
| L6 | **Ranh giới code:** *lõi chung* (bộ lớp 3 tầng, sinh prompt / nhãn CVAT từ cấu hình, chặn rò dữ liệu, nguồn gốc, ghi lần chạy, thống kê / KTC, vòng tự gán nhãn) dùng nguyên cho mọi ngành · *bộ chuyển theo lĩnh vực* (nạp dữ liệu, chia nhóm chống rò, tách nền ảnh, đơn vị lấy mẫu khi chấm) viết mới cho mỗi ngành, bộ Hydro giữ làm mẫu. |

### 1.5 Kế hoạch thử nghiệm + hiện trạng code (để đánh giá ảnh hưởng)
- **Thử sau khi đổi (dự kiến):** test máy cho thêm lớp / bớt lớp / đổi hồ sơ (nhãn CVAT + prompt sinh lại đúng, nhãn cũ chuyển `other` không mất, gold không lọt train) · chạy lại pilot 25 ảnh LineVue với hồ sơ `linevue_ban_rong` + `other`, so với 7 lớp: số box GPT gán sai lớp, số vùng "không phải lỗi" GPT gán lỗi. Không tốn thêm nhãn chuyên gia.
- **Hiện trạng code (V0, đã tra):**
- Bộ lớp đã ở **một tệp manifest** (`hydro7_manifest.yaml`); nhãn CVAT + prompt GPT **sinh tự động** từ đó. Chỗ cứng: `N_LOP = 7`; danh sách cấm `other`, `mold`, `corrosion`, `discolouration`…; manifest phải khớp sha khối `categories` gốc Hydro.
- Phần gắn Hydro / dây cáp: nạp dữ liệu (`data.py`, chia nhóm theo video), tách nền dây cáp (`normalize.py`), đơn vị lấy mẫu "đoạn video sạch" khi chấm (một phần `score.py`); luật vẽ dựa trên "sợi tham chiếu"; engine gọi tên theo 12 thuộc tính dây (đã xuống chế độ khám phá sau khi thua GPT chọn thẳng: 0,25 vs 0,58 trên 236 vết Hydro).
- Đã có: 821 test; nhãn đã vẽ (thử CVAT, pilot 25 ảnh) đều theo 7 lớp Hydro.
- Ước nội bộ (chưa làm, chưa đo): đổi lõi bộ lớp sang 3 tầng ~2–3 giờ, chủ yếu 2 module + ~10 tệp test; nhãn cũ không phải vẽ lại.

### 1.6 Câu hỏi
- **Q1.** Hướng 3 tầng L1–L4 có đúng / đủ cho yêu cầu "linh động nhất có thể" không? Có mẫu thiết kế nào tốt hơn (vd ontology phân cấp lớp cha–con, thuộc tính thay vì lớp, gắn nhãn đa nhãn…)? Nêu ưu / nhược với 1 người làm.
- **Q2.** L5 — `other` nên xử lý thế nào khi train và khi chấm (precision / recall có tính `other` không)? Và "vùng không phải lỗi" (chấm đen, phản xạ) nên là `other`, mẫu âm, hay lớp riêng?
- **Q3.** Ngành kiểm định thực tế (đường dây điện, thiết bị áp lực, lò hơi, đường ống) **phân loại lỗi thế nào**: có chuẩn / hệ phân loại công khai nào (tên chuẩn, tổ chức ban hành) để danh mục lớp bám theo không? Phân loại có phân cấp (loại lỗi → dạng → mức) không? **Chỉ nêu điều bạn chắc chắn, ghi nguồn; không chắc thì nói "không chắc".**
- **Q4.** Khi đổi hồ sơ lớp giữa chừng (thêm / bớt lớp), xử lý **nhãn cũ, model cũ, gold, số đo cũ** thế nào để không phải làm lại và số đo còn so sánh được?
- **Q5.** Với dữ kiện §1.2 (LineVue gần như chỉ 3–4 lớp; GPT nhầm crushed → long scratch 25 / 33; nhiều loại dây), có nên dùng **hồ sơ riêng theo loại dây** ngay bây giờ, hay giữ 7 lớp Hydro tới khi chuyên gia bên nhận vào?
- **Q6.** Ảnh hưởng tới phần đã làm (§1.5): phần nào giữ nguyên, phần nào phải sửa, có rủi ro gì (vd mất khả năng so với Hydro, rò gold, thước chấm đổi nghĩa)? Thứ tự làm hợp lý?
- **Q7.** Có điều gì **không nên làm bây giờ** vì thiết kế sẽ bàn giao và chuyên gia bên nhận làm tốt hơn?

### 1.7 Khuôn trả lời
1. **Kết luận 3 dòng:** hướng L1–L6 dùng được / cần sửa / nên đổi hẳn.
2. **Bảng theo mã:** | Mã (L1–L6) | Đồng ý / Sửa / Bỏ | Lý do (1–2 câu) | Đề xuất cụ thể |
3. **Trả lời Q1–Q7**, mỗi câu ≤ 8 dòng; câu Q3 kèm nguồn (tên chuẩn / tổ chức / tài liệu) hoặc ghi "không chắc".
4. **3 rủi ro lớn nhất** nếu làm theo hướng này, mỗi rủi ro 1 cách giảm.
5. **Bạn không chắc chỗ nào** — liệt kê.

## 2. Đã gửi cho ai · trả lời ở đâu
| Gửi cho | Ngày | Nguyên văn (không sửa) | Báo cáo tổng hợp |
|---|---|---|---|
| Claude (tự tư vấn) | 2026-11-02 | [claude_20261102_tu_van.md](ALN-CONS-033/claude_20261102_tu_van.md) | [ALN-CONS-034](ALN-CONS-034_20261102_CONSULTATION_REPORT_TONG_HOP_BO_LOP_LINH_DONG.md) v1.1 APPROVED (QĐ 84) |
| Copilot | 2026-11-02 | [copilot_20261102.md](ALN-CONS-033/copilot_20261102.md) | 〃 |
| GPT | 2026-11-02 | [gpt_20261102.md](ALN-CONS-033/gpt_20261102.md) · phân tích từng dòng [claude_phan_tich_gpt_20261102.md](ALN-CONS-033/claude_phan_tich_gpt_20261102.md) | 〃 |
| Grok | 2026-11-02 | [grok_20261102.md](ALN-CONS-033/grok_20261102.md) | 〃 |

## 3. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v1.0 DONE | 2026-11-02 | Đóng hồ sơ (Andy #628 "CONS-033 chưa xong?"): 4 nguồn đã trả lời + lưu nguyên văn; tổng hợp CONS-034 → QĐ 84 (#589). Nội dung phiếu §1 không đổi; thêm §2 theo mẫu CONS_TEMPLATE |
| v0.1 | 2026-11-02 | Soạn theo Andy #566; dữ kiện V0 từ pilot T11 vòng 1 + GPT M1 (`runs/ALN-044/`), manifest, tra code |
