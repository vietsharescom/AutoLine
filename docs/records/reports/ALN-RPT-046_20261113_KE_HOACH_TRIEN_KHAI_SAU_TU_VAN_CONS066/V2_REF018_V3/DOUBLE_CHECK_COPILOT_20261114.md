# V2 REF-018 V3 — đối chiếu với tư vấn Copilot (14/11/2026)
Yêu cầu: Andy Tin #1471 ("double check lại với Copilot báo cáo tôi"). Nguồn Copilot: [COPILOT.md](../../../Andy_Note/COPILOT.md).
Đã kiểm trên tệp thật (V0): [defect_spec.yaml](../../../../../configs/ref018_v3/defect_spec.yaml) · [annotation_spec.yaml](../../../../../configs/ref018_v3/annotation_spec.yaml) · [machine_spec.yaml](../../../../../configs/ref018_v3/machine_spec.yaml) · [ref018_v3.py](../../../../../src/autoline/ref018_v3.py) · Excel V3 (3 sheet).

Ký hiệu: ✅ đã có · ⚠️ có một phần · ❌ chưa có · ⛔ không theo (trái QĐ).

## 1. Số thật hiện nay
| | README V2 ghi | Tệp thật |
|---|---|---|
| Dòng Machine Spec | 61 | **70** (61 từ V2 + 9 dòng mức QĐ 288 / 290) |
| MEASURED | 10 | **19** (10 scratch + 9 mức) |
| CANDIDATE | 51 | 51 |
| Cao hơn MEASURED | 0 | 0 |
| `cong_thuc_version` trống | 61 | 61 (9 dòng mức đã có) |
| `transfer_status` | — | 70 / 70 CHUA_KIEM |
| `so_video` / `so_cap` | trống | trống |

→ README §1 / §2 cũ (chưa cập nhật sau QĐ 288 / 290). Không sai số đo, chỉ lệch tóm tắt.

## 2. Đối chiếu từng ý Copilot
| # | Copilot đề nghị | Hiện trạng V3 | |
|---|---|---|---|
| 1 | 3 phần nối bằng cùng `class_id` + `feature_id` | `node` (cây lớp v1.1) chung cho A / B / C | ✅ class · ⚠️ feature_id chỉ ở C, đặt theo lớp (`LONG_SCRATCH.coh`), không có mã đặc tính chung |
| 2a | Mỗi lớp có định nghĩa dương + âm | 9 / 9 lớp có `dau_hieu_duong` + `dinh_nghia_am` | ✅ |
| 2b | Ảnh mẫu âm | Có ở 4 / 9 lớp (scratch 1 · welded 4 · deposit 3 · abrasion 5); crushed / bent / broken / spaced = 0 | ⚠️ |
| 2c | Thuộc tính vật lý tách cột (bản chất · hình thái · quan hệ sợi · biến dạng · mất vật liệu) | Chỉ có `dinh_nghia` dạng chữ | ⚠️ |
| 2d | GOUGE / NICK là lớp ứng viên | Gouge = LONG_SCRATCH (QĐ 213 / 214; phiên 46 đã sửa lỗi Claude tạo GOUGE_NICK) | ⛔ không theo |
| 3a | 4 loại đối tượng: defect_instance · tight_box · review_roi · **dense_region** | Có 3, **thiếu dense_region** | ❌ |
| 3b | Quan hệ `defect_id · fragment_id · parent_region_id · annotation_version` | Chỉ có chữ "fragment_ids, không tự gộp" | ❌ |
| 3c | Không lấy luật 0,5 sợi của máy làm luật cho người | `defect_spec` LONG_SCRATCH ghi "đứt quãng khe ≤ 0,5 sợi = 1 box" trong dấu hiệu dương | ⚠️ **đúng chỗ Copilot cảnh báo** → chuyển sang V4 kiểm |
| 3d | Luật vẽ từng lớp | `luat_ve: null` cả 8 lớp — để V4 | ⚠️ đúng kế hoạch |
| 4.1 | Feature Dictionary: mã chung (F001…), công thức, đơn vị | Không có từ điển chung; 61 / 70 dòng thiếu `cong_thuc_version` | ❌ |
| 4.1b | Coherence đo riêng trên scratch / mốc / deposit / abrasion / vân sợi | Có dòng coh cho từng lớp, **không có nhóm "vân sợi bình thường"** | ⚠️ |
| 4.2 | Hồ sơ theo **từng cáp** (P10 / P50 / P90) | Chỉ tách Hydro / LineVue; `so_cap` trống; p10 / p90 nằm trong chữ | ❌ |
| 4.3 | Decision Spec KEEP / REVIEW / REJECT / UNCERTAIN / CONFLICT_REVIEW; logic ở Python | Chỉ có `quyen_dung` tối đa; không code quyết định | ❌ (đúng: chưa nên có code quyết định khi 0 dòng VALIDATED) |
| 5a | `feature_role` (detect / classify / severity / exclusion) | `vai_tro` chỉ có ở 9 / 70 (= muc_do) | ⚠️ |
| 5b | `decision_eligibility` | `quyen_dung` — tối đa "chỉ gắn cờ", không dòng nào được loại box | ✅ |
| 5c | `uncertainty` | Không có trường; chỉ dải p10–p90 trong chữ, không KTC | ❌ |
| 5d | `source_domain` | `theo_nguon.hydro / linevue` | ✅ |
| 5e | `negative_examples` theo đặc tính | Ảnh âm theo lớp (A), không theo đặc tính | ⚠️ |
| 6a | Thang trạng thái; MEASURED ≠ được loại box | Thang 8 bậc CONS-066 (CANDIDATE → FINAL); MEASURED = chỉ gắn cờ | ✅ (tên bậc khác Copilot, ý giống) |
| 6b | Có bậc "Andy / chuyên gia duyệt" + FINAL có **phạm vi** (nguồn / cáp) | Có cảnh báo "trên MEASURED chưa ghi duyệt"; **không có trường phạm vi** | ⚠️ |
| 7 | 10 sheet (CLASS_SPEC … VALIDATION_LOG); mỗi dòng ID + version; giữ V2 | 3 sheet; V2 đóng băng + cột `v2` từng dòng | ⚠️ sheet · ✅ giữ lịch sử |
| 8 | Thứ tự: schema → chuyển V2 → từ điển (scratch trước) → hồ sơ cáp → quyết định → test | Đã xong bước 1 (một phần) + 2 (không nâng bậc: 0 dòng > MEASURED) | ⚠️ bước 3–5 chưa làm |
| 8.6 | Test: thiếu ngưỡng · thiếu vùng đo · sai đơn vị · sai version · đặc tính không được reject | Có: thiếu trường · vùng đo · version · quyền vượt bậc. Chưa: sai đơn vị | ⚠️ |
| 9 | 3 sai lầm: số đo = ngưỡng · gộp Hydro + LineVue · model tự đặt chuẩn | Không gộp nguồn ✅ · số đo không thành quyền loại ✅ · scratch MEASURED khác vùng đo (Hydro mask ↔ LineVue box) — đã ghi, chưa so chung | ✅ |
| 10 | Ưu tiên LONG_SCRATCH + DEPOSIT trước | Scratch 13 dòng (10 MEASURED) · deposit 12 dòng (1 MEASURED) | đồng ý |

## 3. Kết luận
- **Khớp Copilot:** khung 3 phần · định nghĩa dương / âm · không nâng bậc · không gộp Hydro / LineVue · MEASURED không được loại box · giữ V2.
- **Thiếu so với Copilot (quan trọng):** (1) từ điển đặc tính chung + `cong_thuc_version` · (2) hồ sơ theo cáp (cần danh sách cáp từ V3) · (3) `dense_region` + quan hệ defect / fragment / region · (4) trường `uncertainty`, `pham_vi`, `vai_tro` đủ 70 dòng · (5) Decision Spec (chỉ đặc tả, chưa code).
- **Sửa:** dòng "khe ≤ 0,5 sợi = 1 box" trong Defect Spec scratch → chuyển sang V4 làm giả thuyết kiểm · README V2 §1 / §2 cập nhật 70 / 19.
- **Không theo:** GOUGE / NICK (QĐ 213 / 214).

## 4. Đề xuất bổ sung V2 ban đầu (Tin #1471) — đã sửa theo phản biện §5, xem kế hoạch §6
1. Feature Dictionary: sheet + YAML mã chung `F0xx` (tên · công thức · đơn vị · script + commit), ánh xạ 70 dòng → F-ID. Scratch + deposit trước.
2. Thêm trường cho 70 dòng: `vai_tro` (detect / classify / severity / exclusion) · `bat_dinh` (p10–p90 tách cột + n) · `pham_vi` (nguồn / cáp) · `duyet_boi`.
3. Annotation Spec: thêm `dense_region` + lược đồ `defect_id · fragment_id · parent_region_id · annotation_version` (khung, luật cụ thể vẫn V4).
4. Decision Spec khung: bảng "đặc tính nào được dùng để gắn cờ / xếp hạng / gợi lớp / loại" — hiện tất cả = không được loại.
5. Hồ sơ cáp: sau khi V3 cho danh sách cáp → tách p10 / p50 / p90 theo cáp (đo lại = V5 / V7, không làm ở V2).

## 5. Trao đổi phản biện Andy ↔ Claude (14/11, Tin #1472–#1478)
Ghi cùng lượt vào nhật ký tranh luận [RPT-038 §9b T30](../../ALN-RPT-038_20261111_TONG_KET_PHIEN36_VA_KE_HOACH/README.md).

| Tin | Andy hỏi / phản biện (nguyên văn) | Claude trả lời (tóm) | Bằng chứng | Kết luận |
|---|---|---|---|---|
| #1472 | *"1. TỪ ĐIỀN LÀM GÌ"* | Một phép đo = một công thức + đơn vị + script + phiên bản; lớp trỏ vào, so được giữa lớp / nguồn; đổi công thức biết dòng nào phải đo lại | `LONG_SCRATCH.coh` đơn vị **z** ↔ `CRUSHED / DEPOSIT / ABRASION / WELDED.coh` đơn vị **lần**; `nham` ↔ `z_nham` | Cùng tên khác công thức → hiện không so được coh scratch ↔ crushed |
| #1473 | *"TÊN NÀY CÓ GIÚP GÌ CHO GOI TÊN LỚP SAU NÀY"* | **Gián tiếp — không tự tăng độ đúng.** Cần để so cùng thước giữa lớp; gọi lớp chính = RF-DETR / DINOv2-kNN, đặc tính chỉ gắn cờ / xếp hạng / giải thích | EXP-096 luật scratch 7 lớp P 0,58–0,71 · EXP-097 scratch P 0,61, nền gán lỗi 29 % — thất bại do đặc tính chồng lấn, không do tên | Từ điển = việc sắp xếp nhỏ; tăng độ đúng nằm ở V5 / V7 |
| #1474 | *"2. THÊM 4 TRƯỜNG LÀM GÌ"* | `vai_tro` (tìm / gọi lớp / mức / loại trừ) · `bat_dinh` (p10 / p50 / p90 + n) · `pham_vi` (nguồn / cáp) · `duyet_boi` | `LONG_SCRATCH.goc_truc`: ≥ 10° chỉ đúng Hydro mask (AUC 0,97, n 140), LineVue chưa tin cậy · EXP-095 8 / 8 đặc tính riêng nguồn | Cần nhất `pham_vi` + `bat_dinh` (chặn 2 lỗi đã gặp); `duyet_boi` gộp vào trạng thái → **3 trường** |
| #1475 | *"quy chuẩn vẽ loại vùng nhiều vết li ti LÀ GÌ"* | 1 box bao vùng nhiều vết nhỏ sát nhau thay 20 box từng vết; không quy ước → chấm "1 trúng + 19 sai" | QĐ 225 điểm 7 · EXP-072 · RPT-042 (P 0,27, hình vùng xước dày) · annotation_spec V3 thiếu loại này | Thêm `DENSE_REGION` vào V2 (khớp EXP-113 §2.2 / §2.3) |
| #1476 | *"ĐÂY LÀ CHUẨN RẤT QUAN TRỌNG, HƯỚNG GIẢI PHÁP LÀM GÌ"* | 4 bước: khung V2 → thử quy ước ở V4 (10 ô vùng dày, 2 người) → ngưỡng mật độ EXP-072 → thước chấm hiểu vùng. Quy ước đem thử: 1 box vùng + vết rõ vẽ riêng (giả thuyết) | EXP-113 K6 vùng dày = trọng tâm (10 / 30 ROI) · V11 EXP-B | Kế hoạch §6 |
| #1477 | *"VÙNG LI TI ĐÓ CÓ THỂ CHỨA NHIỀU LOẠI DEFECT KHÁC NHAU CÓ PHẢI TÁCH DEFECT KHÔNG?"* | **Tách khi phân biệt được** (mỗi lớp 1 box, cờ `chong_lan`); trộn không tách được → vùng + cờ `mixed`; chưa chắc lớp → 1 box nghi "chưa rõ lớp", không vẽ 2 nhãn | Hydro 441 / 3.290 có ≥ 2 lớp cùng chỗ, chuyên gia vẽ box riêng · EXP-113 §2.6–2.7 | Lệch: V2 scratch còn "khe ≤ 0,5 sợi = 1 box" trái EXP-113 §2.6 → sửa |
| #1478 | *"CHUẨN THÌ PHẢI CÓ SỐ ĐO VÀ NGƯỠNG. ĐÃ CÓ CHƯA VÀ NGUYÊN TẮC THUẬT TOÁN NÀO"* | **Chưa có.** "≥ 3 vết" chưa đo; EXP-072 mọi AUC ≈ 0,5 (mật độ 0,55 [0,44–0,67]) vì nhãn tên GPT sai; luật lớp chưa đạt. Có sẵn duy nhất ngưỡng nghiệm thu quy chuẩn EXP-113 K1 (≥ 0,80 · ≥ 85 % · kappa ≥ 0,70) | EXP-072 §4 · EXP-113 §2.3 / K1 | **Andy đúng** — vùng li ti chưa phải chuẩn; nguyên tắc thuật toán đề xuất ở §6 P6 |

**Rút ra:** V2 hiện là **sổ sắp xếp số đã có**, chưa phải chuẩn có số đo + ngưỡng đã kiểm. Đề xuất ban đầu §4 thiên về sắp xếp hồ sơ; phần Andy cần (ngưỡng vùng li ti, tách lớp trong vùng) phải đến từ đo + thử nghiệm.

## 6. Kế hoạch làm (đề xuất, chờ Andy "làm")
Thứ tự theo phụ thuộc. Đơn vị đo theo **sợi**, không pixel (so được Hydro ↔ LineVue).

| # | Việc | Ai · loại | Đầu vào | Đầu ra / ngưỡng đạt | Phụ thuộc |
|---|---|---|---|---|---|
| **P1** | **✅ XONG 14/11 (Tin #1494)** — Sửa lệch V2: bỏ "khe ≤ 0,5 sợi = 1 box" khỏi defect_spec scratch (→ giả thuyết V4) · README V2 cập nhật 70 dòng / 19 MEASURED · annotation_spec thêm `DENSE_REGION` + cờ `mixed` + `defect_id · fragment_id · parent_region_id · annotation_version` (khớp EXP-113 §2.2–2.7) · thêm 3 trường `pham_vi · bat_dinh · vai_tro` cho 70 dòng | Claude · máy, không thử nghiệm | 3 YAML V3 · EXP-113 | YAML + Excel sinh lại · test xanh | — |
| **P2** | **✅ XONG 14/11 (Tin #1494)**: 28 khái niệm F · 8 khái niệm nhiều họ · version 62 / 70 — Từ điển đặc tính: gom 70 dòng → ~15–20 mã `F0xx` (tên · công thức · đơn vị · script + commit) · đánh dấu cùng tên khác công thức (coh · nham) · scratch + deposit trước | Claude · máy, không đo lại | machine_spec · script đo cũ | sheet `FEATURE_DICTIONARY` + `cong_thuc_version` | P1 |
| **P3** | **✅ Andy chấm 14/11 (Tin #1498)** — Chấm 40 ô vùng / rời | **Andy** ~5 phút | [phiếu Excel](../../../../../experiments/ALN-EXP-072_20261110_VUNG_SCRATCH_DAY_DAC/figs/andy_cham_vung_roi_ANDY.xlsx) | nhãn V / R thật | — |
| **P4** | **✅ 14/11: KHÔNG có ngưỡng** — thước vết tối không thấy vùng li ti (vết sáng); V 5 / 40 ([EXP-072 §5](../../../../../experiments/ALN-EXP-072_20261110_VUNG_SCRATCH_DAY_DAC/README.md)) → P6 cần đặc trưng vết sáng + gom cụm — Chạy lại EXP-072 với nhãn Andy (README đã APPROVED, QĐ 230) | Claude · thử nghiệm đã duyệt | P3 + số đo EXP-069 | AUC vùng ↔ rời + KTC; **đạt: AUC ≥ 0,75 và KTC không chứa 0,5** → ngưỡng mật độ / khoảng cách (Youden). Không đạt → P6 thêm đặc trưng cụm | P3 |
| **P5** | V4 EXP-113 Bước 0 → pilot: 10 ô vùng dày, 2 người vẽ theo thẻ 5 ca; quy ước thử "1 box vùng + vết rõ riêng" | Claude + người vẽ · thử nghiệm đã duyệt (QĐ 296) | thẻ mẫu · trang HTML | đạt K1: đồng ý có lỗi ≥ 0,80 · khớp số vết ≥ 85 % · kappa lớp ≥ 0,70 (lớp ≥ 10 vết ghép); báo riêng vùng dày | sau rà V3 |
| **P6** | Thuật toán vùng li ti (V11 EXP-B) — **README mới, chờ Andy duyệt (QĐ 109)**: (a) tách mảnh vết bằng pixel lệch nền → **gom cụm DBSCAN** (`eps` sợi, `minPts` thử 3); số đo: mảnh / sợi² · khoảng cách gần nhất **dọc trục sợi** · tản hướng · (b) **phân lớp từng mảnh** (DINOv2-kNN chính, vector đặc tính theo cáp phụ) → ≥ 2 nhóm lớp mỗi nhóm tin ≥ τ ⇒ tách box theo lớp, không ⇒ vùng `mixed` · (c) **thước chấm theo vùng**: box máy tâm trong vùng người ⇒ ghép vào vùng; vùng "bắt được" khi phủ ≥ X | Claude viết README · Andy duyệt | P2 (thang chung) · P4 (eps / mật độ) · P5 (quy ước) | `eps`, `minPts`, τ, X chọn trên tập kiểm **chia theo video**; đạt khi giảm xoá / ảnh vùng dày mà R vùng không giảm | P2 · P4 · P5 |
| **P7** | Decision Spec khung: đặc tính nào được gắn cờ / xếp hạng / gợi lớp / loại — **✅ KHUNG XONG 14/11 (QĐ 297, Andy Tin #1481)**: 70 dòng · 17 gắn cờ · 0 loại box ([README V2 §4b](README.md)); cập nhật quyền khi P4–P6 có số | Claude · máy | machine_spec (nay) · P4–P6 (sau) | bảng quyền dùng có số; hiện tất cả = **không được loại box** | — |
| **P8** | Hồ sơ theo cáp (p10 / p50 / p90 từng cáp) | Claude · đo lại ở V5 / V7 | danh sách cáp từ V3 | `pham_vi` theo cáp | V3 rà xong |

**Làm ngay được (không chờ):** P1 → P2. **Cần Andy:** P3 (5 phút) mở khoá P4. **Cần duyệt README:** P6.

## 7. Kết quả rà xong V2 (14/11, Andy Tin #1494)
P1 + P2 + P7 xong; coh / L_tb sửa (QĐ 298). Chi tiết số + bảng còn thiếu: [README V2 v1.2 §2 / §4](README.md). Còn lại không làm ở V2 vì cần đo lại (V5 / V7), danh sách cáp (V3), Andy chấm 40 ô (EXP-072) hoặc README mới (V11). Phát hiện mới khi rà: định nghĩa scratch "chạy DỌC hướng sợi" mâu thuẫn số đo (100 % vết Hydro lệch > 10°) → Andy quyết.
