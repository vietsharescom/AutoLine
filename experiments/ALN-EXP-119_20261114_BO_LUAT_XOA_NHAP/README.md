# ALN-EXP-119 — Bỏ luật xoá trong nháp Hạng 1: gate cả ảnh · top-7 · gộp vết dài · v1.0 DONE

Thuộc: Bước 8 (Stage 1 nháp) · W5 sau EXP-102 / 104 / 109 · **QĐ 310** (Andy Tin #1571 *"Tôi yêu cầu bỏ hết restristion"* · Tin #1574 *"làm thử ngay báo cáo"* — ngoại lệ QĐ 109 như QĐ 250: chạy trước, báo cáo ngay; README do Andy yêu cầu chạy thẳng, không tự ghi APPROVED).
Chạy: `python experiments/ALN-EXP-119_20261114_BO_LUAT_XOA_NHAP/tv119.py` · CPU · 0 USD · không GPT · không train · không E3 · dự đoán RF đã lưu (pilot OOF 2 seed, Q4 3 seed) · chấm EXP-082 (IoU 0,3 chính, QĐ 161).

## 1. Mục đích
Andy yêu cầu bỏ hết luật xoá. `configs/stage1_nhap.yaml` vẫn còn **gate cả ảnh 0,3 · top-7 · gộp vết dài** (QĐ 250 chỉ thử, QĐ 268 chỉ đổi IoMin → IoU + tắt GPT). Đo: bỏ từng luật / cả ba thì R và công người đổi bao nhiêu.

## 2. Cấu hình
| Mã | gate | top_k | gộp dài | Ý nghĩa |
|---|---|---|---|---|
| H1 | 0,3 | 7 | bật | Hạng 1 hiện hành (khớp EXP-092: pilot R 0,421 · thao tác 3,39 ✅) |
| D | 0,3 | 7 | tắt | tách tác dụng gộp dài |
| A | không | 7 | bật | bỏ gate |
| **B** | không | 7 | tắt | **QĐ 310 tầng hiện trước** (7 box điểm cao) |
| C | không | không | tắt | mọi box sau NMS + dải cáp — C − B = box cờ "điểm thấp" (người mở "xem thêm") |

## 3. Kết quả
**Pilot (23 ảnh, 76 vết)**
| Cấu hình | R @0,3 | P @0,3 | F1 @0,3 | R @0,5 | box / ảnh | xoá / ảnh | vẽ thêm / ảnh | thao tác / ảnh | ảnh trắng |
|---|---|---|---|---|---|---|---|---|---|
| H1 hiện hành (gate · top-7 · gộp) | 0.42 | 0.44 | 0.43 | 0.28 | 3.3 | 1.48 | 1.61 | **3.39** | 7 |
| D tắt gộp dài | 0.49 | 0.35 | 0.41 | 0.32 | 4.8 | 2.72 | 1.30 | **4.39** | 7 |
| A bỏ gate | 0.43 | 0.35 | 0.38 | 0.29 | 4.3 | 2.33 | 1.48 | **4.20** | 0 |
| B bỏ gate + tắt gộp (top-7 hiện trước) | 0.53 | 0.26 | 0.35 | 0.34 | 6.8 | 4.48 | 1.11 | **6.04** | 0 |
| C mọi box (gồm cờ điểm thấp) | 0.95 | 0.03 | 0.07 | 0.72 | 96.9 | 90.33 | 0.02 | **90.48** | 0 |

**Q4 (30 ảnh, 55 vết — chẩn đoán)**
| Cấu hình | R @0,3 | P @0,3 | F1 @0,3 | R @0,5 | box / ảnh | xoá / ảnh | vẽ thêm / ảnh | thao tác / ảnh | ảnh trắng |
|---|---|---|---|---|---|---|---|---|---|
| H1 hiện hành (gate · top-7 · gộp) | 0.38 | 0.27 | 0.31 | 0.20 | 2.6 | 1.44 | 0.73 | **2.59** | 14 |
| D tắt gộp dài | 0.43 | 0.22 | 0.29 | 0.25 | 3.7 | 2.41 | 0.58 | **3.46** | 14 |
| A bỏ gate | 0.47 | 0.21 | 0.29 | 0.25 | 4.1 | 2.67 | 0.50 | **3.64** | 0 |
| B bỏ gate + tắt gộp (top-7 hiện trước) | 0.52 | 0.15 | 0.23 | 0.28 | 6.8 | 4.97 | 0.32 | **5.86** | 0 |
| C mọi box (gồm cờ điểm thấp) | 0.97 | 0.02 | 0.03 | 0.59 | 108.7 | 102.68 | 0.00 | **102.73** | 0 |

![R ↔ thao tác](figs/r_thao_tac.png)
*Cách đọc: trái / giữa — mỗi chấm 1 cấu hình (trục ngang = thao tác người / ảnh, trục dọc = R @IoU 0,3); lên trên = thêm vết, sang phải = thêm công. Phải — số ảnh có lỗi bị gate bỏ trắng.*

## 4. Đánh giá
1. **Bỏ gate (A):** hết bỏ trắng ảnh (pilot 7 → 0 · Q4 14 → 0); R +0,01 pilot · **+0,09 Q4**; thao tác +0,8 / +1,1.
2. **Tắt gộp dài (D):** R **+0,07 / +0,05**; thao tác +1,0 / +0,9 — gộp dài đang làm mất vết (khớp EXP-109).
3. **Bỏ cả hai (B, QĐ 310):** **R 0,42 → 0,53 (pilot) · 0,38 → 0,52 (Q4)**; vẽ thêm giảm 1,61 → 1,11 / 0,73 → 0,32; nhưng xoá tăng 1,48 → 4,48 / 1,44 → 4,97 → thao tác 3,39 → **6,04** / 2,59 → **5,86**. Có trọng số vẽ = 2 xoá: 5,0 → 7,2 / 3,3 → 6,2.
4. **Mọi box (C):** 95 % / 97 % vết có box trong kho RF — **model thấy gần hết**; nhưng ~97–109 box / ảnh, P 0,02–0,03 → mở hết "xem thêm" không dùng được; cờ điểm thấp chỉ có ích khi **xếp hạng box tốt hơn** (EXP-106 / 108 chưa đạt).
5. Theo tiêu chí EXP-104 (R +0,05 với thao tác ≤ +0,1 = ĐẠT; ≤ +0,8 = MỘT PHẦN): B tăng R +0,11 / +0,14 nhưng thao tác +2,7 / +3,3 → **KHÔNG ĐẠT về công**; **ĐẠT về không mất vết** (mục tiêu Andy Tin #1571).
6. Ghi nhớ: EXP-045 — ≈ 22 % box người xoá là vết thật chưa vẽ trong đáp án → công xoá thật thấp hơn (fp78: B 5,06 / 4,76).

**Kết luận:** bỏ luật xoá lấy lại **+11–14 điểm R** (thêm ~1 vết / 7 vết), đổi lấy **~3 lần xoá box rác / ảnh**. Không có luật nào "miễn phí": muốn giữ R mà bớt xoá thì phải **xếp hạng box tốt hơn** (đưa box đúng điểm thấp lên trên rác).

## 5. Việc tiếp (Andy quyết)
- Đổi `stage1_nhap.yaml` sang **B** (gate không · top-7 hiện trước · gộp dài tắt) + lưu mọi box còn lại làm cờ "điểm thấp" (C − B) — hay giữ H1.
- Bước kế để bớt xoá: xếp hạng box (W9) trên V4 pilot.

## 6. Bổ sung sau tư vấn GPT (CONS-069, Andy Tin #1580)
**6.1 Công thức thao tác** (GPT §3.1 hỏi vì sao xoá + vẽ thêm ≠ thao tác): thao tác / ảnh = **kéo + xoá + vẽ thêm** (EXP-082 `cham`; kéo = box trúng tâm vết nhưng IoU < 0,3 → người kéo chỉnh). Bảng §3 thiếu cột kéo: H1 kéo 0,30 / 0,41 · B 0,46 / 0,57 → khớp (pilot H1 1,48 + 0,30 + 1,61 = 3,39). Không lỗi công thức.
**6.2 Đường recall@k** (bỏ gate, tắt gộp dài; [tv119b.py](tv119b.py) · `ket_qua_recall_k.json`; k 7 khớp B):

Pilot (76 vết)
| k | R @0,3 | P | box / ảnh | xoá / ảnh | kéo / ảnh | vẽ thêm / ảnh | thao tác / ảnh |
|---|---|---|---|---|---|---|---|
| 7 | 0.53 | 0.26 | 6.8 | 4.5 | 0.46 | 1.11 | 6.0 |
| 10 | 0.63 | 0.22 | 9.7 | 7.0 | 0.43 | 0.78 | 8.2 |
| 15 | 0.74 | 0.18 | 14.3 | 10.9 | 0.37 | 0.48 | 11.8 |
| 20 | 0.78 | 0.14 | 18.8 | 15.2 | 0.37 | 0.37 | 15.9 |
| 30 | 0.83 | 0.10 | 27.6 | 23.6 | 0.30 | 0.26 | 24.2 |
| 50 | 0.89 | 0.07 | 44.5 | 39.8 | 0.22 | 0.13 | 40.1 |
| khong | 0.95 | 0.03 | 96.9 | 90.3 | 0.13 | 0.02 | 90.5 |

Q4 (55 vết, chẩn đoán)
| k | R @0,3 | P | box / ảnh | xoá / ảnh | kéo / ảnh | vẽ thêm / ảnh | thao tác / ảnh |
|---|---|---|---|---|---|---|---|
| 7 | 0.52 | 0.15 | 6.8 | 5.0 | 0.57 | 0.32 | 5.9 |
| 10 | 0.60 | 0.12 | 9.7 | 7.6 | 0.56 | 0.18 | 8.4 |
| 15 | 0.68 | 0.09 | 14.4 | 12.1 | 0.50 | 0.08 | 12.6 |
| 20 | 0.77 | 0.08 | 19.2 | 16.6 | 0.36 | 0.07 | 17.1 |
| 30 | 0.85 | 0.06 | 28.6 | 25.7 | 0.28 | 0.00 | 26.0 |
| 50 | 0.91 | 0.04 | 47.1 | 43.5 | 0.17 | 0.00 | 43.6 |
| khong | 0.97 | 0.02 | 108.7 | 102.7 | 0.06 | 0.00 | 102.7 |

![recall@k](figs/recall_k.png)
*Cách đọc: trái — mỗi chấm 1 mức k (số box hiện), ngang = box người xoá + kéo / ảnh, dọc = R; vuông = H1 hiện hành; đường chấm = trần khi hiện mọi box. Phải — vết phải vẽ thêm / ảnh giảm khi k tăng.*

**Đọc:** vết đúng thường đứng **sau** box rác: lên 0,74 / 0,68 phải hiện 15 box (xoá ~11 / ảnh); lên 0,83 / 0,85 phải hiện 30 box (xoá ~24). Mỗi +0,1 R tốn thêm ~3–5 box xoá / ảnh → nghẽn là **xếp hạng**, đúng nhận định GPT.

## 7. Phân bố hạng box đúng (Grok P1, Andy Tin #1588) — [tv119c.py](tv119c.py) · `ket_qua_hang.json`
Cấu hình B, xếp theo điểm RF; hạng = vị trí box đúng tốt nhất (IoU ≥ 0,3) trong danh sách sau NMS + dải cáp; mỗi dòng = vết × seed.
| Nhóm | n | 1–7 (hiện ngay) | 8–15 | 16–30 | 31–50 | > 50 | không có box | hạng p50 · p75 |
|---|---|---|---|---|---|---|---|---|
| pilot · tất cả | 152 | 53% | 22% | 8% | 7% | 5% | 5% | 7 · 14 |
| pilot · 1–2 vết / ảnh | 22 | 50% | 32% | 9% | 0% | 4% | 4% | 5 · 13 |
| pilot · 3–5 | 58 | 53% | 21% | 7% | 7% | 7% | 5% | 7 · 14 |
| pilot · ≥ 6 | 72 | 53% | 21% | 8% | 10% | 4% | 4% | 7 · 14 |
| q4 · tất cả | 165 | 52% | 18% | 16% | 5% | 6% | 3% | 7 · 16 |
| q4 · 1–2 vết / ảnh | 54 | 41% | 20% | 18% | 4% | 13% | 4% | 12 · 26 |
| q4 · 3–5 | 72 | 53% | 15% | 18% | 7% | 3% | 4% | 6 · 16 |
| q4 · ≥ 6 | 39 | 67% | 20% | 8% | 3% | 3% | 0% | 5 · 8 |

![hạng vết đúng](figs/hang_vet_dung.png)
*Cách đọc: mỗi cột = tỉ lệ vết có box đúng tốt nhất nằm ở nhóm hạng đó; "1–7" = người thấy ngay; "8–15" = ngay sau ngưỡng cắt; "không có box" = RF không đề xuất box nào IoU ≥ 0,3.*

**Đọc:** ~½ vết ở hạng 1–7 · **18–22 % ở hạng 8–15 — sát ngưỡng cắt** (phần xếp hạng lại có thể kéo lên) · 13–17 % hạng 16–50 · 5–6 % > 50 · **3–5 % không có box** (chỉ train lại detector mới cứu). Trần EXP-120 nếu kéo được toàn bộ nhóm 8–15 lên: R@7 ≈ 0,70–0,75. Mật độ: pilot không khác; Q4 ảnh 1–2 vết xếp kém hơn (p50 12).

## Lịch sử
| Version | Ngày | Thay đổi |
|---|---|---|
| v1.2 | 2026-11-14 | §7 phân bố hạng box đúng (Grok P1) |
| v1.1 | 2026-11-14 | §6 sau tư vấn GPT (CONS-069): cột kéo giải thích thao tác · đường recall@k (k 7 → không giới hạn) |
| v1.0 DONE | 2026-11-14 | Andy Tin #1574 "làm thử ngay báo cáo" — chạy + báo cáo cùng lượt |
