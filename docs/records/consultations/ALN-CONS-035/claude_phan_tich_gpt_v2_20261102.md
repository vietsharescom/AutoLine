# Claude phân tích sâu GPT vòng 2 cho phiếu ALN-CONS-035 + đối chiếu kế hoạch detector-first (2026-11-02, phiên 12, Andy #641)

Nguyên văn: [gpt_20261102_v2.md](gpt_20261102_v2.md) (`711483820c78…`, = `Andy_Note/GPT.md`; 920 dòng = **2 bản trả lời gần trùng nối liền**, dòng 1–465 và 466–920 — phân tích theo bản 1, bản 2 chỉ khác chữ). Câu Andy nêu: *"Kế hoạch hiện dành nhiều công sức cải thiện GPT, trong khi nút thắt có thể là định nghĩa và xác nhận lớp."* (GPT v2 Q11 "chỗ AutoLine có thể đang sai"; kết luận dòng 465).

## 0. Bối cảnh Andy nêu (#641) — kiểm bằng hồ sơ
| Điều Andy nói | Hồ sơ | Mức |
|---|---|---|
| GPT / Qwen đã thử trên cable trước đây, không cao | SRS dòng 53: LVL **Qwen zero-shot F1 0,07–0,09 → FAIL** cổng Good enough · SRS-S1-005: gọi tên bằng ảnh mẫu DINOv2 top-1 **0,427** ≈ RF-DETR → dừng (LVL QĐ 157) | V2 (số LVL, chưa đo lại) |
| Vì vậy LVL kết hợp RF-DETR | SRS dòng 53–54: Stage 0 LVL = **RF-DETR đã train** (R@10 0,52 · P 0,59, thước cũ v1.5) | V2 |
| AutoLine đã làm khác | CONS-028 **F03**: model nền = **RF-DETR Small 7 lớp Hydro**, 5-fold theo cụm (FID-011 / EXP-004) · **F28**: đợt 0 = chuẩn hoá → train model nền ∥ N1 ...; "bỏ GPT nếu không cải thiện" · pipeline_map `se_lam`: sau bước 2 → ALN-036 → **FID-011 / EXP-004** | V0 |
| Claude tập trung GPT quá nhiều | Phiên 11–12: N1 (8 USD) · T11 GPT 2 lần · QĐ 85–87 + CONS-035 / 036 đều xoay quanh GPT M1. **Phiếu CONS-035 không nhắc model nền RF-DETR là nguồn chính**; Q10 còn gọi "detector có lớp" là "hướng thứ ba" → cả 3 AI trả lời như thể detector là ý mới | V0 — **lỗi đóng khung của Claude (CA-022)** |

## 1. GPT v2 — từng phần, đánh giá
| Phần | GPT v2 nói | Đánh giá | Áp |
|---|---|---|---|
| Nhận định | M1 > M2 có bằng chứng, nhưng 0,579 không đủ gọi là bộ phân lớp tin cậy; nhất quán 87 % ≠ đúng | **Đúng** (V0 EXP-017) | — |
| Q1 nguyên nhân | thứ tự kiểm: (1) định nghĩa lớp chưa phân biệt được bằng dấu hiệu quan sát · (2) hình thái / độ phân giải · (3) giới hạn VLM · (4) crop / prompt; "thứ tự ưu tiên kiểm, không phải nhân quả" | Đúng, khiêm tốn đúng mức | — |
| Q2 thứ tự | nhìn thấy / crop → luật → prompt A/B → anchor (vòng 1: luật → prompt → crop → anchor) — **đổi theo phiếu** · crop quá sát mất chiều dài vết / hướng sợi / khe · thử trên N1 đã xem = **chẩn đoán**, không chọn phiên bản thắng · prompt A/B chỉ thêm 1 câu, đo hành vi, không gọi là accuracy | Ý phương pháp **rất tốt**; ý thứ tự không độc lập | Nhận phần phương pháp |
| Q3 hiển thị | người chọn trước, lưu nhãn trước / sau GPT + lý do + thời gian; 3 lớp yếu không điền sẵn | Khớp QĐ 87 câu 4 | Đã áp (FID-007 v1.9) |
| Q4 `not_defect` | hard-negative benchmark thiết kế trước, đo cả lỗi thật bị từ chối | Đúng | Đã áp (FID-002 v0.4) |
| Q5 T11 | không gọi "đạt chuyên môn" | Khớp QĐ 87 | Đã áp (RPT-010 v0.2) |
| Q6 T11c | ghép 1–1; 9 chỉ số tách; **báo riêng crushed / long scratch**; ảnh cũ và mới không gộp | Đúng, chi tiết hơn vòng 1 | CONS-036 §4.4 câu 7 |
| Q7 | 5 trạng thái đủ; mẫu âm cấp vùng | Đúng | — |
| Q8 | manifest bắt buộc + validator kiểm SHA; thêm "Quyết định: prereg ID, PASS / FAIL / INCONCLUSIVE / NOT_RUN" | Đúng; RUN_INFO + `run_exp` đã có phần lớn | Đợt 2 |
| Q9 | core / domain pack / asset-task adapter / task profile (4 tầng) | Đúng; tách "adapter" khỏi "domain pack" rõ hơn B02 | Đợt 2 |
| Q10 | GPT không thể là giải pháp cuối; **detector local đề xuất vùng → VLM xác minh → người**; đo detection recall riêng | Đúng — **nhưng đây chính là kế hoạch F03 / F28**, GPT tưởng là ý mới vì phiếu không nói | Xem §2 |
| Q11 + "chỗ có thể sai" | chia **chẩn đoán / kiểm chứng / benchmark vận hành**; định nghĩa "chưa xem" theo nhóm vết; 4 trạng thái; **workflow benchmark**; tiêu chí "không triển khai"; **"tập trung nhiều vào cải thiện GPT, trong khi vấn đề lớn hơn có thể là quy trình định nghĩa và xác nhận lớp … thêm crop / prompt / anchor có thể chỉ làm hệ thống nhất quán hơn trong việc đưa ra một nhãn chưa chắc đúng"** | **Câu đáng giá nhất của cả vòng tư vấn** | §2 |
| Kết luận 8 điểm | giữ M1 gợi ý · không gọi đạt chuyên môn · T11c mô tả · không dùng N1 đã xem để xác nhận · đăng ký trước · hard-negative · manifest · chưa tuyên bố nhiều ngành | Đúng cả 8 | Phần lớn đã áp |
| Điểm yếu | 2 bản lặp trong 1 tệp · thứ tự đổi theo phiếu · nguồn ngoài (InternLM-XComposer2-4KHD, MLflow, DVC) Claude chưa kiểm — V3 · danh sách 9 thử nghiệm quá sức 1 người | | |

## 2. "Nút thắt là định nghĩa và xác nhận lớp" — đánh giá
**Đúng, và đi xa hơn khi đặt cạnh kế hoạch detector-first:**
1. **Định nghĩa bằng chữ là nút thắt cho GPT và cho người duyệt** — GPT cần câu chữ (REF-015: crushed / long scratch còn `UNRESOLVED`; M2 `unclear` 57 vết). Cải thiện prompt / crop / anchor không sửa được điều đó.
2. **Detector train có giám sát trên box chuyên gia Hydro không cần định nghĩa bằng chữ** — nó học thẳng ranh giới chuyên gia từ 3.864 box / 193 nhóm (V0, N2 test). Đây là lý do LVL chuyển sang RF-DETR và là lý do F03 chọn model nền 7 lớp. Câu hỏi đúng không phải "GPT gọi tên được bao nhiêu" mà là **"model nền 7 lớp tách crushed / bent / long scratch được bao nhiêu trên CV Hydro"** — chưa đo.
3. **Nơi định nghĩa vẫn bắt buộc:** (a) người duyệt LineVue sửa nhãn model — cần luật cặp đã kiểm (kiểm mù luật crushed vẫn đáng làm, rẻ) · (b) chuyển miền Hydro → LineVue (dây bản rộng) — detector có thể lệch, chỉ đo được bằng lô sửa đầu / gold LineVue.
4. **"Nếu GPT không được thì đi tiếp"** — F28 đã có luật: GPT là nguồn phụ, **bỏ nếu không cải thiện** trên lô sửa đầu. N1 đã đủ để dùng M1 làm gợi ý; **không cần thêm thí nghiệm cải thiện GPT trước khi có model nền**.

## 3. Phương án ngoài GPT / Qwen (để Andy cân — chưa đo, V3 trừ khi ghi)
| # | Phương án | Gọi tên lớp bằng | Có trong kế hoạch? | Ghi chú |
|---|---|---|---|---|
| 1 | **Detector đa lớp có giám sát** (RF-DETR Small 7 lớp; nhánh phụ RT-DETR — OPN-09) | đầu phân lớp của detector, học từ box Hydro | **Có — F03, FID-011 / EXP-004, đang chờ sau bước 3** | nguồn chính; đo theo lớp trên 5-fold |
| 2 | Detector "có lỗi" + **bộ phân lớp crop fine-tune** (CNN / ViT nhỏ, 7 lớp, train trên crop Hydro) | classifier có giám sát | Chưa | khác DINOv2 kNN của LVL (0,427, không fine-tune); local, rẻ; chỉ thử nếu đầu lớp detector yếu ở crushed / bent |
| 3 | **Phát hiện bất thường không giám sát** (CableInspect-AD là bộ dữ liệu anomaly detection) để đề xuất vùng trên LineVue không nhãn | không gọi tên — chỉ "bất thường" | Chưa | dùng làm nguồn vùng / sàng lọc, tên do model 1 / người |
| 4 | **Người gọi tên, model chỉ tìm vùng** | người | Có — SRS-S1-005 cho phép | phương án lùi chắc chắn nếu mọi nguồn gọi tên yếu |
| 5 | GPT M1 / VLM local | VLM | Có (M1 gợi ý, QĐ 81; Qwen chưa đo gọi tên) | nguồn phụ — giữ như hiện tại, không đầu tư thêm bây giờ |

## 4. Đề xuất (chờ Andy — QĐ mới)
1. **Tạm dừng nhánh cải thiện GPT** (crop / prompt / anchor của CONS-036 §4.4 câu 5): ghi NOT_RUN có lý do; M1 giữ vai trò gợi ý như QĐ 81 / 85 / 87.
2. **Đi tiếp theo kế hoạch gốc:** T11c 03/11 → FID-007 DONE (đóng bước 2) → ALN-036 báo cáo bước 3 → **FID-011 / EXP-004 model nền RF-DETR 7 lớp Hydro** — báo theo lớp, đặc biệt crushed / bent / long scratch; so với M1 trên cùng đơn vị (236 nhóm × lớp) làm số tham khảo.
3. **Giữ việc rẻ về định nghĩa:** kiểm mù luật crushed ↔ long scratch / broken (Andy ~1 giờ) — phục vụ người duyệt, không phục vụ GPT.
4. Phương án 2–3 §3 chỉ mở khi model nền yếu ở lớp cụ thể — ghi câu mở.
