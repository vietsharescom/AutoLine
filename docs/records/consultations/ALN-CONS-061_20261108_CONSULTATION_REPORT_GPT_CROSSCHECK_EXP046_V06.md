# ALN-CONS-061 — Tổng hợp tư vấn: GPT cross-check EXP-046 v0.6 với QĐ 176 (Q1–Q3 vùng dày đặc)
ID: ALN-CONS-061 | Version: v0.1 | Status: DRAFT | Date: 2026-11-08
Loại: TỔNG HỢP TƯ VẤN
Liên quan: [ALN-EXP-046](../../../experiments/ALN-EXP-046_20261108_GOP_U2_VA_GOP_XIEN/README.md) v0.6 APPROVED (QĐ 178) · [ALN-REF-016](../references/ALN-REF-016_20261107_PROTOCOL_VE_BOX_LINEVUE_V1.md) v1.3 APPROVED (QĐ 177) · QĐ 176 · [ALN-CONS-060](ALN-CONS-060_20261108_CONSULTATION_REPORT_GPT_NGUONG_VUNG_DAY_DAC_V8B.md) · backlog ALN-197 · ALN-210 · ALN-212
Nguồn tư vấn: GPT (Andy tự gửi README EXP-046 v0.6) — nguyên văn ở `ALN-CONS-061/` (không sửa)
Dự án: AutoLine (project_id: autoline)

## 1. Nguồn tư vấn
| Nguồn | Tệp nguyên văn (byte, sha256) | Trả lời cho câu hỏi nào | Ngày |
|---|---|---|---|
| GPT | [gpt_crosscheck_exp046_v06_20261108.md](ALN-CONS-061/gpt_crosscheck_exp046_v06_20261108.md) — dòng **417–498** (dòng 1–414 = CONS-060 lượt B + trả lời Andy Q1–Q3, đã lưu ở `ALN-CONS-060/`) · 35 645 byte · `130c26d96f1766f0c954e02d156118e486cce88e20e3adbb12c3786ae230fc4e` | Andy gửi nguyên README EXP-046 v0.6 để cross-check. GPT **không** trả lời bộ câu Q1–Q5 Claude soạn (về §2B / §2C, cổng, test) — GPT đối chiếu **QĐ 176 Q1–Q3** với README 046 | 2026-11-08 |

**Giới hạn GPT tự nêu (dòng 491):** chỉ có README 046, **không** có toàn văn REF-016 v1.3 → GPT tưởng v1.3 còn DRAFT và chưa ghi Q1–Q3. Thực tế v1.3 đã APPROVED (QĐ 177) — Claude đối chiếu từng đề nghị với v1.3 ở §2.

## 2. Phân tích từng báo cáo
### 2.1 GPT (dòng 417–498)
Ký hiệu: **ĐÃ CÓ** (v1.3 đã ghi, dẫn dòng) · **MỚI** (chưa có, nên thêm) · **V1** đúng theo hồ sơ · **SAI** (do GPT không có v1.3).

| # | Dòng | Ý GPT | Claude kiểm với REF-016 v1.3 / EXP-046 v0.6 | Xử lý |
|---|---|---|---|---|
| 1 | 419 | Q1–Q3 giữ được; **không cần sửa kế hoạch 046A** | V1 | EXP-046 v0.6 giữ nguyên |
| 2 | 426 | Q1: `bat_dinh` chỉ bao phần chưa rõ, không bao lại vùng đã có box lớp | **ĐÃ CÓ** — V8b (6) "1 box `bat_dinh` riêng **chỉ phần chưa rõ**" | — |
| 3 | 427 | Region khác lớp chồng được khi đan xen | **ĐÃ CÓ** — V8b (3) + (6) | — |
| 4 | 428 | Không suy ra "vùng nhiều loại thì mỗi loại 1 box" — **phải có bằng chứng của lớp đó trong vùng** | **MỚI** (một phần) — V8 (a) "lỗi trước" nói theo dấu, chưa nói theo **lớp của box vùng** | thêm V8b (9) |
| 5 | 429 | **Ranh giới từng region khi đan xen** chưa định nghĩa → 2 người vẽ khác nhau | **MỚI** — V9 "ôm sát phần vết" có, nhưng chưa nói ôm sát **dấu của lớp đó** | thêm V8b (10) |
| 6 | 435–436 | 046C §2C X2 không gộp box trong `region_box` — nhất quán | V1 — §2C dòng X2 | — |
| 7 | 438–441 | V3: không loại instance vì nằm trong region · 2 cấp khác nhau · có `parent_region_id` khi thuộc region · không thuộc → trống | **ĐÃ CÓ** — V3 ngoại lệ [v1.3] + V8b (7) | — |
| 8 | 442 | **Không tự động tạo instance box cho mọi dấu nhỏ** trong region | **MỚI** — chưa ghi | thêm V8b (9) |
| 9 | 443 | **`parent_region_id` = ID ổn định của region annotation**, không phải ID tạm sau hậu xử lý (sửa / sinh lại box → đứt quan hệ) | **MỚI** — điểm kỹ thuật đúng; schema chưa nói ID là gì | thêm V8b (11) |
| 10 | 447–450 | Q3: tách K (gom) · ngưỡng lỗi người · tách instance — không nhập | **ĐÃ CÓ** — V8 (a)(b)(c) v1.3 | — |
| 11 | 452 | R ≥ −0,02 ở §2B là tiêu chí **thử U2r**, không phải ngưỡng K, không chứng minh giảm R 0,02 chấp nhận được cho ALN-210 | V1 — đúng; §2B ghi "chọn tay" nhưng không nói phạm vi | ghi rõ ở EXP-046 §2B (chú thích, không đổi tiêu chí) |
| 12 | 455–461 | ALN-210 đo tối thiểu: thao tác / ảnh · recall defect đã xác nhận · region box / ảnh · instance mất / gom sai · gộp nhầm 2 defect khác nhau; không chốt K trước phân bố | **MỘT PHẦN** — DoD ALN-210 (sửa phiên 29) có thao tác / recall / K đo; **thiếu** region box / ảnh · instance mất / gom sai · gộp nhầm | thêm vào DoD ALN-210 |
| 13 | 466 | "Region nhiều lớp — chưa thấy định nghĩa trong README 046" | V1 — đúng, định nghĩa ở REF-016 (V8b), không thuộc 046 | — |
| 14 | 469, 471 | Q1–Q3 **không** là lý do chạy 046B / C sớm; giữ cổng §1 | V1 | — |
| 15 | 476 | Điểm A: **không dùng containment / IoMin để tự loại instance** trong region | ĐÃ CÓ phần nhãn (V3 "không xoá instance chỉ vì bị region chứa"); **MỚI** phần máy: §3.4 IoMin 0,7 là luật **chấm** — chưa ghi "không dùng để xoá box nhãn / box máy" | thêm câu ở §3.4 |
| 16 | 480 | Điểm B: K không biến texture / bụi / mốc thành defect region | **ĐÃ CÓ** — V8 (a) "mật độ cao không chứng minh là lỗi" | — |
| 17 | 489, 494–497 | Chưa code dense-region tới khi REF-016 v1.3 ghi đủ + Andy duyệt; thứ tự: cập nhật v1.3 → duyệt → ALN-197 → code dense-region | **SAI một phần** (không có v1.3): v1.3 đã APPROVED (QĐ 177). Ý đúng còn lại: code dense-region (ALN-210) đi sau, sau khi các điểm MỚI #4 / #5 / #8 / #9 / #15 được duyệt | REF-016 v1.4 DRAFT |
| 18 | 498 | Không lý do trì hoãn ALN-197 | V1 | — |

## 3. So sánh các báo cáo
Một nguồn. So với Claude: trùng hướng; GPT thêm 5 điểm MỚI (#4 #5 #8 #9 #15) — đều là làm rõ, không đổi quyết định QĐ 176 / 177. Không mâu thuẫn với EXP-046 v0.6.

## 4. Phương án tốt nhất + kế hoạch thử nghiệm đề xuất
- **EXP-046 v0.6:** giữ APPROVED, **không đổi kế hoạch**; thêm 1 chú thích §2B: "R ≥ −0,02 chỉ là cổng thử U2r, không dùng làm ngưỡng K / ALN-210" (#11).
- **REF-016 v1.4 DRAFT** (làm rõ, Andy duyệt): V8b (9) box vùng của một lớp chỉ vẽ khi trong vùng có dấu của lớp đó qua tiêu chí lỗi; không tự tạo instance cho mọi dấu nhỏ trong region · (10) ranh giới: mỗi `region_box` ôm sát **dấu của lớp đó** (V9), không ôm dấu lớp khác · (11) `parent_region_id` = ID ổn định của region trong nhãn (CVAT / tệp nhãn), không phải ID box sau hậu xử lý · §3.4: IoMin / containment chỉ để **chấm**, không để xoá box.
- **ALN-210 DoD:** thêm region box / ảnh · instance mất / gom sai · gộp nhầm 2 defect khác nhau (#12).
- Không cần thử nghiệm mới.

## 5. Không nhận — vì sao
- **"REF-016 v1.3 còn DRAFT, phải cập nhật Q1–Q3 rồi duyệt"** (#17): đã APPROVED QĐ 177; GPT không có tệp v1.3.
- Không có gì khác bị từ chối.

## 6. Việc tiếp theo
- Andy duyệt REF-016 v1.4 DRAFT (4 câu làm rõ).
- ALN-212 code 046A — không chờ việc này. ALN-197 không chờ.
- Lần gửi sau: kèm toàn văn REF-016 bản hiện hành khi hỏi về vùng dày đặc; dán bộ câu hỏi ở đầu nếu muốn GPT trả lời theo câu.

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.1 | 2026-11-08 | Tạo (phiên 29, Andy "duyệt từ dòng 417 GPT.md"): nguyên văn + 18 mục đối chiếu với REF-016 v1.3 · 5 điểm MỚI → REF-016 v1.4 DRAFT · ALN-210 DoD bổ sung |
