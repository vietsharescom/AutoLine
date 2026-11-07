# ALN-CONS-052 — Tổng hợp tư vấn: EXP-043 DINOv2 trên nhãn người — tách 3 nguyên nhân (lớp không có ranh giới · người áp chưa ổn · đặc trưng chưa đủ)
ID: ALN-CONS-052 | Version: v0.2 | Status: DRAFT | Date: 2026-11-07
Loại: TỔNG HỢP TƯ VẤN
Liên quan: phiếu [ALN-CONS-050](ALN-CONS-050_20261107_CONSULTATION_REQUEST_EXP043_DINOV2_NHAN_ANDY.md) v0.2 · [ALN-CONS-051](ALN-CONS-051_20261107_CONSULTATION_REPORT_DANH_GIA_GPT_CHUAN_LOI_CHUNG.md) · [ALN-EXP-043](../../../experiments/ALN-EXP-043_20261107_DINOV2_TREN_NHAN_ANDY/README.md) v0.1 DRAFT · [ALN-EXP-029](../../../experiments/ALN-EXP-029_20261104_GOI_TEN_LOP_GOLD_E3/README.md) · ALN-200 · ALN-195
Nguồn tư vấn: Copilot · GPT — nguyên văn ở `ALN-CONS-050/` (không sửa): `copilot_cons050_20261107.md` (sha256 đầu `D7D8AF84DBFA`, trả lời phiếu bản Q1–Q17) · `gpt_cons050_20261107.md` (sha256 đầu `63BC76EC2862`, trả lời phiếu v0.2 — **bị cắt khi dán**: từ giữa Q10 nhảy sang mục 3, **mất Q11–Q21**)

<!-- Andy phiên 27 (07/11): "…COPILOT.md đánh giá tư vấn sát hơn chi tiết" → v0.1;
     "đánh giá chi tiết và phân tích EXP-043 có giá trị và chi phí chạy thấp, nhưng giá trị thực sự không nằm ở việc chứng minh DINOv2 phân loại tốt.
      Nó nằm ở việc giúp dự án phân biệt ba nguyên nhân thường bị trộn lẫn: lớp không có ranh giới quan sát được; người gán chưa áp dụng ranh giới ổn định;
      hoặc đặc trưng ảnh hiện tại chưa đủ mạnh.. …\GPT.md" → v0.2. -->

## 0. Kết luận một đoạn
Cả hai AI đồng ý **làm EXP-043, nhưng sửa protocol**. Giá trị của EXP-043 không phải chứng minh DINOv2 phân loại tốt. Giá trị là **tách 3 nguyên nhân** đang bị trộn: (1) lớp **không có ranh giới quan sát được**; (2) **người gán chưa áp ranh giới ổn định**; (3) **đặc trưng ảnh** hiện tại chưa đủ mạnh. Câu này do GPT viết, Andy nhắc lại.

Muốn tách được 3 nguyên nhân thì EXP-043 phải có thêm **đo lặp người** (gán lại mù), vì DINOv2 + số đo hình học chỉ đo được nguyên nhân (3). Bảng logic ở §4.1. Kết quả EXP-043 là **tư liệu cho Class Card và cho Andy quyết**, không tự động gộp lớp, không làm cổng chặn train RF-DETR.

## 1. Nguồn tư vấn
| Nguồn | Trả lời | Ngày | Tệp |
|---|---|---|---|
| Copilot | Q1 · Q3 · Q4 · Q6 · Q8 · Q10 · Q13 · Q15 · Q16 + thiết kế + 3 rủi ro. Không trả lời Q2 · Q5 · Q7 · Q12 · Q14 · Q17 (phiếu bản chưa có Q18–Q21) | 2026-11-07 | `ALN-CONS-050/copilot_cons050_20261107.md` |
| GPT | Q1–Q10 (Q10 bị cắt giữa chừng) + protocol §3 + thứ tự §4 + 3 rủi ro + bảng sửa v0.1 + 9 quyết định. **Mất Q11–Q21** do dán thiếu (Q11 / Q18 / Q19 / Q21 có câu trả lời gián tiếp trong §3–4) | 2026-11-07 | `ALN-CONS-050/gpt_cons050_20261107.md` |

## 2. Phân tích từng báo cáo
### 2.1 Kiểm số (V0 — Claude đối chiếu tệp, phiên 27)
| Nguồn nói | Kiểm | Kết luận |
|---|---|---|
| Copilot: "DINO Hydro ≈ 0,69 · LineVue ≈ 0,31–0,51" | EXP-029 §4: A2 linear probe Hydro 0,687; LineVue A1 kNN E3 0,305 / Q4 0,507 (A2 0,270 / 0,444) | đúng số, **trộn 2 engine**; kết luận "khó ở nhãn / miền" vẫn đứng |
| Cả hai: "LineVue 9 video" | 9 video `new_inspection_*` **+ 28 box (12 ảnh) nguồn `old_old_*`**: `old_old_defect_folder` 21 · `old_old_video_1` 5 · `old_old_video_3` 2 | **phiếu ghi thiếu** → sửa EXP-043 v0.2: nhóm chia = 9 + `old_old_video_1` + `old_old_video_3` + `old_old_defect_folder` (1 nhóm) |
| GPT: Hydro để-một-cáp-ra 3 fold | mọi lớp Hydro có ở cả 3 cáp (V0), **trừ abrasion** (2 box, chỉ C01). crushed lệch: C01 26 / 39 → để C01 ra còn 13 box học | khả thi; báo theo từng cáp |
| (Claude) video `_29` | chứa **39 / 59 gouge-nick (66 %)**, 113 / 260 long scratch | không AI nào thấy → báo theo từng video |
| (Claude) ảnh Gold LVL v1 | **131 / 404 box (32 ảnh)** thuộc 50 ảnh Gold LineVue v1 LVL (`configs/loai_gold_lvl_v1_50_anh.json` — chỉ để loại khỏi E2 / E3) | dùng **nhãn Andy mới**, không dùng nhãn LVL → không vi phạm QĐ 92; ghi giới hạn; không làm thước |

### 2.2 Copilot (17 ý — chi tiết ở v0.1, tóm)
- **Nhận:** C1 mục đích = kiểm chuẩn lớp · C4 lớp ≈ bộ là rủi ro lớn nhất · C5 nhánh A LineVue / B Hydro / C 3 lớp chung · C11 để-một-video-ra · C15 **lặp người 100 box ngày 1 / ngày 7** · top-2.
- **Nhận có sửa:** C6 bỏ SVM · C8 xoay crop (→ §3: GPT phản đối, chọn GPT) · C9 chuẩn hoá cỡ sợi (→ §3: chọn GPT "đo, báo, không biến đổi crop chính") · C10 S + B · C12 / C13 ngưỡng gộp cứng (→ §3: chọn bảng kết luận có điều kiện của GPT).
- **Không nhận:** C7 "probe ≫ kNN mới có tín hiệu" — sai phương pháp; tín hiệu đo so đối chứng hình học F0 + đường cơ sở.
- **Thiếu:** Q16 a–e (spaced) · cách đo cỡ sợi.

### 2.3 GPT (từng ý)
| # | Ý GPT | Claude | Lý do / bằng chứng |
|---|---|---|---|
| G1 | Giá trị EXP-043 = **tách 3 nguyên nhân** (ranh giới · người · đặc trưng); EXP-043 **không tự chứng minh** lớp là loại lỗi vật lý riêng | **Nhận — làm mục tiêu** | đúng chỗ EXP-029 / 042 bị kẹt: không biết sai do nhãn hay do đặc trưng. **Bổ sung (Claude):** DINO + hình học chỉ đo nguyên nhân 3; nguyên nhân 1 vs 2 cần **đo lặp người trước và sau Class Card** (§4.1) |
| G2 | 4 câu hỏi: có tín hiệu? ổn định khi đổi video / cáp / bộ? sai do đặc trưng / thiếu dữ liệu / nhãn? có giá trị giảm thao tác? | Nhận | |
| G3 | **668 box không phải 668 mẫu độc lập** — khung gần nhau cùng vết | Nhận | đơn vị độc lập = video / cáp; báo n box kèm n video |
| G4 | Box GPT không phải crop chuẩn — chỉ lấy patch trong box chưa đủ nếu box chứa nhiều nền | Nhận | giới hạn đã ghi; thêm **số patch hợp lệ / box** + cờ box ít patch |
| G5 | kNN không đo trực tiếp giảm công; top-2 tốt chưa chắc giảm thao tác | Nhận | đo thời gian người ở bước sau (Stage 1), không ở EXP-043 |
| G6 | **Bỏ K1–K6 pass / fail** → bảng **kết luận có điều kiện** (kết luận được phép / không được phép) | **Nhận** | vẫn là "ghi trước" (QĐ 109) — chỉ đổi dạng: ghi trước **luật đọc**, không ghi ngưỡng cảm tính. Bảng GPT §3.6 dùng nguyên + thêm cột lặp người (§4.1) |
| G7 | Cos tâm lớp · UMAP · ngưỡng gộp cứng · 1 kNN toàn bộ → chỉ minh hoạ, không kết luận | Nhận | |
| G8 | Q1: frozen DINOv2 + kNN chính · linear probe phụ · **hình học = đường cơ sở bắt buộc** · prototype phụ · không fine-tune | Nhận | = EXP-029 (A1 / A2 / A3 / K5) → so được với EXP-029 |
| G9 | Q2: gán lại mù + hình học trả lời một phần, không thay được DINO; **chạy gán lại mù song song, không đợi** | Nhận | |
| G10 | Q3: crop chữ nhật giữ tỉ lệ, lề 8 px, pad xám; ảnh vào **518** (37 × 37 patch); **2 crop khoá trước: C0 độ phân giải gốc / ngữ cảnh · C1 sát vết** | **Nhận** (thay 224 / 252) | GPT tự cảnh báo: gouge-nick 19 × 48 phóng lên 518 không thêm chi tiết → so C0 (không phóng quá) với C1 là đúng câu hỏi. Chi phí 518² ≈ 1.369 patch / crop × 668 — GPU vài phút |
| G11 | **Không xoay theo trục vết ở lượt đầu** (đổi hướng sợi / kết cấu) — nếu thử thì nhánh riêng | **Nhận** (bỏ C8 của Copilot) | **Bổ sung (Claude, cả hai AI bỏ sót):** cáp LineVue **dọc**, Hydro **ngang** → hướng cáp là dấu hiệu bộ. Ở nhánh **C (chuyển miền)** xoay **cả crop Hydro 90°** cho cùng hướng cáp — xoay theo bộ, không theo vết |
| G12 | Q4: **đo** cỡ sợi + báo tỉ lệ vết / sợi; **không** biến đổi crop chính theo cỡ sợi; không lấy bề rộng dải ÷ số sợi | **Nhận** (thay C9 Copilot) | đo `strand_width_px` "trên sợi lành gần vết" chưa có công cụ. **Đề xuất rẻ (Claude):** đo tay **1 khung / video hoặc / cáp** (~13 nhóm × 1 phút) → thang theo nhóm; ghi V2 |
| G13 | Q5: mask dải cáp vẫn cần — tách **kiểm vị trí** và **che nền**; không loại box trước khi xem; Hydro phải kiểm tay mẫu | Nhận | = v0.1 + làm rõ |
| G14 | Q6: **DINOv2-S chính · B phụ**; chưa DINOv3 / CLIP / SigLIP; không chọn backbone theo kết quả trên tập đo | Nhận | |
| G15 | Q7: **mean patch hợp lệ** chính · CLS / GeM phụ · patch theo trục để sau; chọn patch theo **tỉ lệ diện tích giao** (không theo tâm patch); báo số patch hợp lệ / box | **Nhận** — ý kỹ thuật mới đáng giá | quy tắc ghi trước: patch giữ nếu ≥ 50 % diện tích nằm trong box ∩ dải cáp; box < 3 patch hợp lệ → cờ |
| G16 | Q8: **LineVue để-một-video-ra · Hydro để-một-cáp-ra**; chuẩn hoá / chọn tham số trong fold train; 3 cáp → không dựng KTC bootstrap, báo từng fold | **Nhận** — sửa lỗi v0.1 | v0.1 dùng "lượt quay" cho Hydro: các lượt quay **cùng cáp chụp cùng vết vật lý** → rò. GPT đúng |
| G17 | Q9: macro-F1 + cân bằng top-1 (mô tả) · **top-2 (vận hành)** · P / R từng lớp · ma trận · **độ phủ / bỏ gợi ý** | Nhận | |
| G18 | kNN **bỏ phiếu cân bằng lớp** + ghi **khoảng cách / chênh lệch 2 lớp đầu**; đường **độ phủ – độ đúng** (chỉ gợi ý khi chênh đủ lớn) — không chọn điểm vận hành ở đây | **Nhận** | đúng câu hỏi Stage 1 "máy gợi ý khi nào" |
| G19 | Thứ tự: **(1) đo lặp 60–100 box, cách ≥ 2 ngày, trước EXP-043, chưa xem kNN** → (2) khoá crop / mask → (3) chạy → (4) xem ảnh biên / sai → (5) Class Card v1 → (6) duyệt nhãn + hình học → (7) RF-DETR H / L / H+L | **Nhận có sửa** | §4.2: chạy EXP-043 **ngay**, nhưng **Andy không xem** kết quả kNN tới khi gán lại xong; 100 box chọn **trước khi chạy** bằng hạt ngẫu nhiên. Khoảng cách 7 ngày (Copilot) thay ≥ 2 (GPT) vì Andy vừa xem dồn 702 ảnh |
| G20 | 9 quyết định cho Andy (mục tiêu · gán lại mù · chia video / cáp · S + mean chính · tách bộ · bỏ K1–K6 · không gộp vì kNN · **không dùng 404 box làm nhãn train chuẩn trước khi duyệt hình học + chuẩn lớp** · EXP-043 không phải cổng train) | **Nhận cả 9** | quyết định 8 trả lời Q21 phần LineVue |
| G21 | Cảnh báo: đừng biến EXP-043 thành cuộc thi nhiều nhánh rồi chọn cái cao nhất | **Nhận** | GPT tự đề xuất F0–F4 × C0 / C1 → phải **khoá 1 nhánh chính** trước (§4.2) |

## 3. So sánh
| Nội dung | v0.1 | Copilot | GPT | Chọn |
|---|---|---|---|---|
| Mục tiêu | DINO tách lớp? | kiểm chuẩn lớp | **tách 3 nguyên nhân** | **GPT** (bao Copilot) |
| Đo lặp người | câu hỏi W6 | 100 box, 7 ngày | 60–100, ≥ 2 ngày, **trước** | **100 box · 7 ngày · chọn trước, chạy song song, Andy không xem kNN** |
| Chia | bỏ láng giềng cùng video / lượt quay | để-một-video-ra | để-một-video-ra · **để-một-cáp-ra** | **GPT** + báo từng video (bẫy `_29`) |
| Crop | sát, 224 | xoay trục, 256 | **C0 gốc + C1 sát, 518, không xoay** | **GPT** + xoay Hydro 90° chỉ ở nhánh chuyển miền |
| Cỡ sợi | không | chuẩn hoá crop | **đo + báo, không biến đổi** | **GPT** + đo tay 1 khung / nhóm |
| Backbone | S | B > S > SigLIP | S chính, B phụ | **GPT** |
| Gộp patch | mean trong box | — | mean patch hợp lệ (diện tích) · CLS / GeM phụ | **GPT** |
| Engine | kNN | kNN + probe + SVM | kNN + probe + prototype + hình học | **GPT** (= EXP-029) |
| Đọc kết quả | K1–K6 ngưỡng | ngưỡng gộp cứng | **bảng kết luận có điều kiện** | **GPT** + cột lặp người (§4.1) |
| Chỉ số | cân bằng | cân bằng + top-2 | macro-F1 · cân bằng · top-2 · P / R · ma trận · độ phủ | **GPT** |
| Spaced (Q16) | — | đồng ý hướng, không chi tiết | **mất do dán thiếu** | hỏi lại |

## 4. Phương án tốt nhất (đề xuất EXP-043 v0.2 — chưa sửa README; Andy quyết)
### 4.1 Logic tách 3 nguyên nhân (luật đọc ghi trước)
| Người gán lại ổn định với lớp X? | Ảnh (DINO) / hình học tách X? | Đọc | Việc tiếp |
|---|---|---|---|
| **Ổn** | **Tách** (hơn F0 / đường cơ sở, ổn định giữa video) | X **quan sát được** và máy học được | giữ X; dùng kNN **gợi ý top-2** ở Stage 1 (thử thời gian người sau) |
| **Ổn** | **Không tách** | **đặc trưng chưa đủ** (nguyên nhân 3) — hoặc box / crop chưa chuẩn | giữ X; thử C0 / C1, B, hoặc để RF-DETR học (Stage 2) — **không gộp** |
| **Không ổn** | bất kỳ | ranh giới **chưa rõ** hoặc **người áp chưa ổn** (1 hoặc 2) | viết Class Card X (định nghĩa + ảnh dương / âm) → **gán lại mù lần 2 theo Class Card** |
| Không ổn **cả sau Class Card** | bất kỳ | **không có ranh giới quan sát được** (nguyên nhân 1) | Andy quyết: gộp lên family / "chưa đủ điều kiện" |
Không có ô nào tự gộp lớp: mọi quyết định giữ / gộp là **QĐ Andy** dựa trên bảng này + ảnh + nghiệp vụ.

### 4.2 Thiết kế
1. **Đo lặp người.** 100 box LineVue + Hydro, chọn **trước khi chạy** EXP-043 bằng hạt ngẫu nhiên ghi trước, phân tầng theo lớp + cỡ, mỗi lớp ≥ 8 box nếu đủ. Andy gán lại mù trên trang `danh_dau` (ẩn nhãn cũ, xáo thứ tự) **từ 14/11** (7 ngày sau v3). Báo % trùng + κ theo lớp + ma trận cặp. Phần này **0 USD**, Andy mất ~15–20 phút.
2. **Dữ liệu và chia:**
   - manifest bất biến cho từng box: box_id · ảnh · nhóm video / cáp · bộ · lớp · box · phiên bản crop / mask / backbone;
   - LineVue để-một-nhóm-ra (9 video + `old_old_video_1` + `old_old_video_3` + `old_old_defect_folder`);
   - Hydro để-một-cáp-ra (3 fold).
3. **Dải cáp:** kiểm vị trí (ghi cờ) tách riêng với che nền. Hydro phải xem tay mẫu mask trước.
4. **Crop:** C0 (độ phân giải gốc + ngữ cảnh) và C1 (sát vết), giữ tỉ lệ, pad xám, ảnh vào 518, không xoay. Ở nhánh chuyển miền, xoay crop Hydro 90°. Xem ảnh trước gồm: 6 crop / lớp / bộ, toàn bộ box cờ dải cáp, toàn bộ box ít patch.
5. **Đặc trưng:**
   - **nhánh chính khoá trước = F1:** DINOv2-S/14 · C1 · mean patch hợp lệ (≥ 50 % diện tích trong box ∩ dải cáp);
   - phụ, chỉ mô tả: F2 (C0) · F3 (CLS) · F4 (DINOv2-B);
   - **F0 hình học bắt buộc:** rộng · dài · tỉ lệ · diện tích · tỉ lệ / cỡ sợi đo tay theo nhóm.
6. **Engine:**
   - kNN cos k = 5, bỏ phiếu cân bằng lớp, ghi chênh lệch giữa 2 lớp đầu;
   - linear probe (tham số cố định, chuẩn hoá trong fold);
   - prototype.
   - Đường cơ sở: lớp đông nhất + đoán theo tỉ lệ lớp.
7. **Ba phép đánh giá:**
   - trong miền (LineVue 5 lớp · Hydro 7 lớp);
   - chuyển miền (3 lớp chung, học bộ này → đoán bộ kia);
   - theo lớp.
8. **Chỉ số:**
   - macro-F1 · cân bằng top-1 · **top-2** · P / R từng lớp · ma trận cặp;
   - kết quả **từng video / cáp bị để ra**, kèm số mẫu học còn lại;
   - đường độ phủ – độ đúng theo chênh lệch.
9. **Luật đọc = §4.1** + bảng "kết luận được phép / không được phép" của GPT (§3.6 tệp GPT). **Bỏ K1–K6 làm ngưỡng.**
10. **Đầu ra cho B1:** ảnh điển hình / biên / bị đoán sai từng lớp (ảnh âm cho Class Card) · khoảng số đo · ma trận cặp. **Không đổi nhãn theo kNN.** Sửa chuẩn lớp thì làm phiên bản mới và đo lại trên dữ liệu khác.
11. **Giới hạn ghi trong README:** 404 box là box GPT chưa vẽ lại (không dùng làm nhãn train chuẩn trước B2) · 131 box ảnh Gold LVL v1 · 28 box nguồn `old_old_*` · video `_29` chi phối.
12. **Chi phí:** 0 USD. GPU ~15–30 phút (dải cáp 255 ảnh + 4 nhánh đặc trưng). Andy ~15–20 phút gán lại + đo tay cỡ sợi ~15 phút.

## 5. Không nhận
| Ý | Nguồn | Lý do |
|---|---|---|
| "probe ≫ kNN mới có tín hiệu" | Copilot C7 | sai phương pháp |
| linear SVM | Copilot C6 | trùng linear probe |
| xoay crop theo trục vết ở nhánh chính | Copilot C8 | GPT: đổi hướng sợi / kết cấu; giữ làm nhánh riêng nếu cần |
| chuẩn hoá crop theo cỡ sợi ở nhánh chính | Copilot C9 | GPT: có thể xoá dấu hiệu vật lý; đo + báo thay vì biến đổi |
| ngưỡng gộp cứng (0,60 / 0,50 · 40 / 70 %) | Copilot C12 / C13 | kNN không tách ≠ hai lớp là một; dùng §4.1 + QĐ Andy |
| đo lặp **trước rồi mới chạy** EXP-043 (chặn) | GPT G19 | không cần chặn máy chạy; chỉ cần Andy **không xem** kết quả kNN trước khi gán lại + chọn mẫu trước |

## 6. Việc tiếp theo
1. **Andy dán lại phần GPT bị mất (Q11–Q21)** — nhất là Q16 (spaced) · Q20 (ảnh âm) · Q21 (RF-DETR 3 nhánh) → v0.3 báo cáo này.
2. Andy quyết §4 (QĐ: thiết kế EXP-043 v0.2 + đo lặp 100 box ngày 14/11) → Claude sửa **README EXP-043 v0.2** + chọn 100 box (hạt ghi trước, khoá sha) → Andy duyệt README (QĐ 109) → chạy (Andy không xem kết quả kNN) → 14/11 Andy gán lại → mở kết quả + đọc theo §4.1 → báo cáo + sổ cái.
3. Kết quả → B1 Class Card (ALN-195) theo CONS-051 P2 / P3.

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.1 DRAFT | 2026-11-07 | Andy: "…COPILOT.md đánh giá tư vấn sát hơn chi tiết" — Copilot trả lời CONS-050: kiểm số · 17 ý (nhận 7 · có sửa 8 · thiếu 1 · không nhận 1) · bẫy `_29` · 28 box `old_old_*` · 131 box ảnh Gold LVL v1 · phương án 10 điểm |
| v0.2 DRAFT | 2026-11-07 | Andy: "đánh giá chi tiết … phân biệt ba nguyên nhân … GPT.md" — thêm GPT (trả lời v0.2, mất Q11–Q21 khi dán): 21 ý (nhận 20 · nhận có sửa 1 — G19: không chặn máy chạy, chỉ Andy không xem kNN) · **§4.1 logic tách 3 nguyên nhân** (lặp người × đặc trưng) · GPT sửa lỗi v0.1 Hydro chia theo lượt quay → **để-một-cáp-ra** · crop C0 / C1 518, không xoay · đo cỡ sợi không biến đổi · patch theo diện tích · bỏ K1–K6 → luật đọc có điều kiện · Claude thêm: xoay Hydro 90° ở nhánh chuyển miền · đo cỡ sợi tay theo nhóm · chạy song song nhưng Andy không xem kNN · Copilot: chọn GPT ở 5 điểm mâu thuẫn |
