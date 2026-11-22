# ALN-RPT-059 — BỘ CHUẨN REVIEW LINEVUE v1 — theo ranh giới GOOD / ANOMALY của khách (James)
ID: ALN-RPT-059 | Version: v1.0 | Status: **APPROVED — Andy Tin #2858 "ok"** (duyệt §5 mục 1–4) | Date: 2026-11-21 | Phiên 71
Yêu cầu: Andy Tin #2857 — *"human review thì phải dựa vào chuẩn … lần này bám theo chuẩn của james là good và anomaly … tôi cần có bộ chuẩn này để đi tiếp"* → **QĐ 410**.
Dùng cho: người review sau Stage 0 (cổng Good enough) và chấm lô Stage 1 (Y143 · OP02 · OP03 · lô sau). Phạm vi: **chỉ LineVue** (QĐ 374).
**Kết quả cũ đã tra:** `configs/mau_andy_v0.yaml` (7 nhóm GOOD Andy chỉ, Tin #2669–#2687) · thư mục `anomaly/*` · ngưỡng [ALN-RPT-053](../ALN-RPT-053_20261117_TONG_HOP_TECHNICAL_SPECIFICATION/README.md) §5b–§5e · tổng kết [ALN-RPT-058](../ALN-RPT-058_20261121_TONG_KET_THU_NGHIEM_TECHNICAL_SPEC/README.md) · QĐ 372 (chuẩn vẽ v0.2) · QĐ 396 (đạt / không đạt) · QĐ 406–409.
Hình: `figs/*.jpg` máy sinh — `python scripts/bo_chuan_review.py` (bỏ inspection_14 + ảnh vẽ mù, CA-061 / 062; hạt giống 2857).

---

## 0. Nguyên tắc (đọc trước khi review)
1. **Chuẩn = khách.** Ảnh khách xếp **GOOD** = khách chấp nhận → **không vẽ lỗi**, dù trông có dấu (xước mảnh, mài biên, chấm / mốc …). Ảnh khách xếp **ANOMALY** = không đạt → **vẽ box + lớp** chỗ làm ảnh không đạt.
2. **Không theo Hydro** (QĐ 410). Hydro chỉ là tham chiếu giai đoạn 2.
3. **Hỏi một câu cho mỗi box máy đề xuất:** *"Dấu này giống hàng GOOD hay hàng ANOMALY của lớp này (hình §2)?"* — GOOD → bỏ / chấp nhận · ANOMALY → giữ (sửa lớp nếu sai) · không rõ → "người xem lại" (không ép).
4. **Máy chỉ điền sẵn** (luật 3 vùng QĐ 380 · gọi tên 2 tầng · cờ spec QĐ 406) — người quyết; số đo §3 là **gợi ý**, không thay mắt người.
5. **Thư mục khách có lẫn** (Andy Tin #2857): gặp ảnh nằm sai thư mục → chấm theo mắt + ghi cờ `thu_muc_lan` (không sửa / dời ảnh khách).
6. Ảnh mức: một ảnh **KHÔNG ĐẠT** khi có ≥ 1 dấu thuộc hàng ANOMALY (luật cấp ảnh QĐ 396 ở §3 là gợi ý số).

## 1. Bộ chuẩn — GOOD ↔ ANOMALY theo lớp (thư mục khách)
| Lớp | **GOOD — khách chấp nhận, KHÔNG vẽ** (thư mục · số ảnh) | **ANOMALY — không đạt, VẼ box + lớp** (thư mục · số ảnh) | Ranh giới bằng mắt |
|---|---|---|---|
| **LONG_SCRATCH** (xước) | xước **dọc trục** mảnh (Suoc doc · 24) · xước **nổi / lõm nhỏ** lấm chấm (Suoc noi gan · 34) · xước **li ti dày đặc** đều (Vung day dac · 22) · xước rời ngắn | xước **nặng — búi vạch sáng rối, cắt ngang sợi** (Srcatch · 10) · xước dài / gom lại theo một đường | mảnh · đều · theo sợi = GOOD ↔ **rối · lan · cắt ngang · dài** = ANOMALY |
| **ABRASION** (mài mòn) | mài mòn **hai biên** cáp (do hướng sáng / ma sát nhẹ, vân còn) (Abrassion · 82) | mài mòn **lan vào giữa** cáp, phá vân, lốm đốm (Abrassion 17 · Abrasion 3 34) | ở biên, vân còn = GOOD ↔ **lan giữa · mất vân · thành mảng** = ANOMALY |
| **DEPOSIT** | **cáp nhỏ biến màu / rỗ** đều (Little cable · 73) · **cáp lớn chấm / mốc** ở biên–khe (Big cable · 127) | deposit **khối tối bám / phủ** (Deposit · 247) · **băng keo** đen · chảy đỏ · vết keo sau bóc (Deposit 2 · 19) · **sủi bọt** kim loại (Deposit 3 · 4) | đổi màu đều / chấm rời trong khe = GOOD ↔ **khối bám · che vân · băng / keo · bọt** = ANOMALY |
| **WELDED_STRAND** | crush **nhỏ** (Crush · 4 — khách GOOD) | **kim loại chảy tràn** — lớp trắng xám đông, nứt ngoằn ngoèo, lấp rãnh (Welded · 4, QĐ 407 / 408) | — |
| OTHER | bụi · mốc · loá · bóng · phụ kiện · ngoài cáp | lớp chưa mở (BENT · SPACED · BROKEN · CRUSH lớn — giai đoạn 2) → "khác → người xem" | — |
Số ảnh = số tệp thư mục, **trước** khi bỏ `_14` / vẽ mù (Abrasion 3: 9 · Deposit: 10 · Srcatch: 1 · Deposit 3: 3 · Bent: 3 là `_14`).

## 2. Hình đối chiếu (hàng trên GOOD · hàng dưới ANOMALY)
| Lớp | Hình |
|---|---|
| Xước | ![xước](figs/1_XUOC.jpg) |
| Mài mòn | ![mài mòn](figs/2_MAI_MON.jpg) |
| Deposit | ![deposit](figs/3_DEPOSIT.jpg) |
| Welded / crush nhỏ | ![welded](figs/4_WELDED.jpg) |
Danh sách ảnh trong hình: `figs/mau.json`. Muốn xem thêm ảnh mẫu → mở đúng thư mục ở §1.

## 3. Số đo hỗ trợ (máy điền sẵn — gợi ý, không thay mắt)
| Lớp | GOOD (máy KHÔNG kết lỗi) | ANOMALY (máy gợi ý / kết) | Nguồn |
|---|---|---|---|
| Xước | rời < 3 sợi · li ti 3,85 / sợi² → `day_dac` (ghi nhận) · nổi / lõm chấm tối ≥ 2,0 → cờ | gom lại ≥ 7,8 sợi → **không đạt** · ô vạch sáng ≥ 16 % (coh < 0,93) → người xem (7 / 10 · good 0 / 82) · A2 vệt sáng mảnh liền → gợi ý xước dài | QĐ 396 / 398 / 400 / 402 / 404 |
| Mài mòn | biên: L\* p90 ≥ đoạn sạch + 5 → nhẹ · vùng vân còn coh ≥ 0,94 → nhẹ | k_v theo video ≥ 6 → không đạt · 4–6 người xem · lốm đốm ≥ 4 đốm → không đạt | QĐ 396 / 399 / 401 |
| Deposit | biến màu nâu ≥ 0,10 hàng · rỗ ≥ 9 / sợi² → cờ người xem | k ≥ 4 → nghi (49 / 65 · good 12 / 280) · tổng ≥ 3 sợi² → không đạt · NL lấm chấm ≥ 2,0 · băng đen ≥ 50 % / chảy đỏ ≥ 20 % (đai) → gọi dạng | QĐ 396 / 405 · F029–F032 |
| Welded | — | nứt ngắn ≥ 10 % + L\* ≥ 60 + chói ≥ 5 % + trắng xám b\* p90 < 15 → "nghi welded" (3 / 4 · deposit 0 / 196) | QĐ 408 · Tin #2849 |
Mọi số **TẠM / MEASURED** (mẫu nhỏ, 1 người, chưa tập độc lập) — xem RPT-058 §8.

## 4. Quy trình review (dùng bộ chuẩn này)
1. Mở trang lô (máy đã tô box 3 vùng + tên gợi ý + cờ).
2. Mỗi box: so với hàng GOOD / ANOMALY của lớp đó (§2) → **giữ** (đúng lớp / sửa lớp) · **bỏ** (giống GOOD) · **người xem lại** (không chắc).
3. Vẽ thêm dấu ANOMALY máy sót.
4. Kết ảnh: **ĐẠT** (chỉ dấu GOOD) · **KHÔNG ĐẠT** (có dấu ANOMALY) · cờ `thu_muc_lan` nếu ảnh nằm sai thư mục khách.
5. Máy đo: chỉ số lô (bắt vết · báo nhầm · công / ảnh — `lifecycle.yaml` do_luong_van_hanh) = **số good enough trong vận hành**.

## 5. Điều Andy cần duyệt (để chuẩn thành v1.0 chính thức)
| # | Điểm | Đề xuất Claude |
|---|---|---|
| 1 | Bảng §1 GOOD ↔ ANOMALY từng lớp đúng ý khách chưa | duyệt / sửa từng dòng |
| 2 | Crush nhỏ = GOOD; welded chảy tràn = ANOMALY | giữ (Tin #2687 · QĐ 407) |
| 3 | Ảnh lẫn thư mục: chấm theo mắt + cờ, không dời ảnh | giữ |
| 4 | Trang lô Y143 / OP02 / OP03 dựng lại theo bộ chuẩn này (thêm hình §2 + câu hỏi §0.3 + WELDED / băng keo) trước khi chấm | làm ngay sau khi Andy duyệt (ALN-393) |

## Lịch sử
| Version | Ngày | Thay đổi |
|---|---|---|
| v1.0 | 2026-11-21 | **APPROVED** Andy Tin #2858 "ok" (§5 mục 1–4: bảng GOOD / ANOMALY · crush nhỏ GOOD / welded ANOMALY · ảnh lẫn → cờ · dựng lại trang lô) |
| v1.0 DRAFT | 2026-11-21 | Phiên 71, Andy Tin #2857 → QĐ 410: bộ chuẩn review theo thư mục GOOD / ANOMALY khách (4 lớp + OTHER) · 4 hình đối chiếu máy sinh · số đo hỗ trợ · quy trình review · điểm chờ duyệt |
