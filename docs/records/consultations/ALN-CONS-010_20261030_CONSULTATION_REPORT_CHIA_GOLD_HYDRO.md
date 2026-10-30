# ALN-CONS-010 — Tổng hợp tư vấn: chia dữ liệu Hydro (trả lời phiếu CONS-009)
ID: ALN-CONS-010 | Version: v1.0 | Status: DONE | Date: 2026-10-30
Loại: TỔNG HỢP TƯ VẤN
Liên quan: phiếu [ALN-CONS-009](ALN-CONS-009_20261030_CONSULTATION_REQUEST_CHIA_GOLD_HYDRO.md) · ALN-FID-001 v0.1 DRAFT · ALN-FID-000 v0.5 · [ALN-REF-010](../references/ALN-REF-010_20261030_CHAT_NHAM_LVL_CHIA_GOLD_RO_DU_LIEU.md) · QĐ 22 / 25 · backlog ALN-026 → ALN-027 → ALN-025 → ALN-028
Nguồn tư vấn: Copilot · Grok · GPT (Andy gửi) — nguyên văn ở `ALN-CONS-009/` (không sửa)
Dự án: AutoLine (project_id: autoline)

<!-- Andy Tin #185 "OK. HIỀU VẬY LÀM TIẾP" + Tin 2026-10-30 "ALN-026 (viết CONS-010)". Số trong tệp này: V0 = đọc tệp / chạy trong phiên 2026-10-30;
     số của người tư vấn lấy lại từ phiếu CONS-009 (người tư vấn không đo lại). -->

## 1. Nguồn tư vấn
| Nguồn | Tệp nguyên văn (byte, sha256) | Trả lời cho câu hỏi nào | Ngày |
|---|---|---|---|
| Copilot | [copilot.md](ALN-CONS-009/copilot.md) — 7.026 B · `7f337b84d66e…` | phiếu **ALN-CONS-009** Q1–Q10 | 2026-10-30 |
| Grok | [grok.md](ALN-CONS-009/grok.md) — 9.321 B · `3032e5372609…` | phiếu **ALN-CONS-009** Q1–Q10 | 2026-10-30 |
| GPT | [gpt.md](ALN-CONS-009/gpt.md) — 25.223 B · `debe23218036…` | phiếu **ALN-CONS-009** Q1–Q10 + 1 điểm sửa tài liệu (ngưỡng 10 / 30) | 2026-10-30 |

sha256 đủ 64 ký tự kiểm lại trong phiên 2026-10-30 (V0): khớp WORKING_ON. Ba tệp chép nguyên byte từ git `452c48d` (`docs/records/Andy_Note/{COPILOT,GROK,GPT}.md`).

## 2. Phân tích từng báo cáo
### 2.1 Copilot
- **Ý chính:** chọn **B có sửa**: repeated grouped 5-fold trên cả 193 nhóm, cộng một tập Hydro "đông lạnh" **5–10 %** chỉ để kiểm tụt (regression).
- **Đề xuất cụ thể:**
  - đơn vị chia = cụm chung khung; phân tầng theo cặp (nhóm, lớp) + cáp, không theo lượt;
  - vùng đệm: chỉ giữ nếu Bước 2 chứng minh có lợi; đơn vị = ảnh đã trích, không dùng số khung gốc;
  - khung sạch: chia theo đoạn sạch liền nhau trong video;
  - hiệu chỉnh: train 4 / chấm 1, chọn ngưỡng trên dự đoán out-of-fold của các fold train;
  - khoá **5 seed**, báo trung bình + KTC 95 %;
  - thêm kiểm phân bố lớp / cáp; thêm "Bước 1.5": đo khoảng cách dọc cáp giữa các nhóm.
- **Điểm mạnh:** ngắn, đúng trọng tâm; chỉ ra đúng rủi ro meta-overfitting của B khi chạy nhiều thí nghiệm.
- **Điểm yếu / cần kiểm:**
  - **"OOF của các fold train" cần mô hình lồng bên trong** (mỗi fold train phải có dự đoán từ mô hình không học nó) → thực chất là nested CV, tốn GPU. Copilot không nói chi phí này (V1, suy từ định nghĩa).
  - 5 seed làm phép chia chính → mỗi lần so mô hình phải chạy 5 × 5 = 25 lần train. Không nêu chi phí.
  - Tập Hydro 5–10 % ≈ 10–19 nhóm → mỗi lớp hiếm còn 1–2 nhóm. Andy đã bỏ ở QĐ 25.

### 2.2 Grok
- **Ý chính:** chọn **B**; nếu bắt buộc giữ holdout thì C nhỏ (~10–12 %).
- **Đề xuất cụ thể:**
  - cách bảo vệ "dùng một lần": tệp chia commit + hash, chỉ đọc; mọi script nhận `--split_file` và kiểm hash; ghi số lần chạy;
  - cụm chung khung là tối thiểu, chưa đủ → cân bằng cáp (không để cáp 2 dồn vào vài fold);
  - **bỏ vùng đệm**, hoặc chỉ ±3–5 ảnh đã trích;
  - khung sạch: đoạn sạch liền nhau; **đo phân bố khoảng cách khung sạch → nhóm gần nhất** trước khi chốt;
  - hiệu chỉnh: "chạy 5-fold, lấy OOF của tất cả fold để chọn ngưỡng, rồi báo điểm trên từng fold";
  - khoá **1 split chính** + 2–3 seed phụ chỉ để đo độ ổn định, không dùng để chọn mô hình;
  - thêm 2 kiểm: phân bố cáp train / chấm; khoảng cách khung gần nhất giữa nhóm train và nhóm chấm cùng video.
- **Điểm mạnh:** cơ chế khoá bằng hash cụ thể, làm được ngay; tách rõ seed phụ (đo ổn định) với seed chính (so mô hình).
- **Điểm yếu / sai:**
  - **SAI ở Q5:** chọn ngưỡng trên OOF của **tất cả** fold rồi báo điểm trên chính các fold đó = chọn ngưỡng trên phần chấm → rò (đúng loại GPT gọi là L14). Không nhận.
  - "Bỏ vùng đệm" dựa vào "chi phí > lợi ích rõ ràng", nhưng **lợi ích chưa đo**. Số rò khung kề ở REF-010 không có trong phiếu (§3 dòng vùng đệm).
  - "Within-pass gần trùng đã xử lý bằng frame thinning": phiếu ghi thinning **không áp** cho bộ này (ngoài phạm vi) → lý do không đứng.

### 2.3 GPT
- **Ý chính:** chọn **B**; không nhận C làm trung gian mặc định; **chưa khoá FID-001 hôm nay**, chạy mô phỏng nhãn trước.
- **Đề xuất cụ thể:**
  - câu phải ghi vào FID-001: *cụm chung khung chặn rò cùng-ảnh, nhưng không chứng minh các cụm độc lập thống kê*; báo theo cáp;
  - không suy khoảng cách vật lý từ số khung;
  - vùng đệm: bỏ ±15 khung gốc; S0 (không đệm) so S1 (đệm theo **thứ hạng ảnh đã trích**); sửa tiêu chí Bước 2 (không thấy khác ≠ không cần);
  - khung sạch theo khối liền trong video; khối chứa nhóm của 2 vai → leak guard xử lý, không tự gán theo nhóm gần nhất;
  - hiệu chỉnh: outer 5-fold; **inner grouped split trong 4 fold train** để chọn ngưỡng / checkpoint; train lại trên cả 4 fold; tách 4 việc (chọn mô hình · hiệu chỉnh confidence · chọn ngưỡng · chấm cuối); cảnh báo gộp confidence giữa các fold;
  - phân tầng: cặp (nhóm, lớp) chính → số nhóm → cáp; kiểm lượt sau; best-of-N phải ghi N, hàm mục tiêu, trọng số, seed;
  - 1 split chính + repeated seed để đo độ nhạy; không đếm 5 × seed là quan sát độc lập; so cặp theo seed + nhóm;
  - **9 kiểm rò bổ sung L06–L14** (nguồn video · ảnh trùng hash · gần trùng khác vai · dòng nhãn · phạm vi fit tiền xử lý · dòng augmentation · toàn vẹn gán fold · nguồn khung sạch · **nhật ký truy cập khi chọn mô hình**);
  - 9 rủi ro lạc quan, thêm: khung không có box là "sạch" hay "không quan sát được";
  - Bước 2: các cấu hình chia ẩu phải gắn `diagnostic_only`, không vào so mô hình;
  - kế hoạch: EXP-001A mô phỏng chia · 001B độ nhạy vùng đệm · 001C độ bền split → khoá FID-001;
  - sửa tài liệu: ngưỡng **10** (R2, đánh giá phép chia) và **30** (FID-000, lớp được làm cổng) là hai ngưỡng khác chức năng.
- **Điểm mạnh:** đầy đủ nhất; phản biện thẳng phiếu ("giữ holdout vì owner quyết" không phải lý do thống kê); nguồn dẫn có thật (scikit-learn GroupKFold / StratifiedGroupKFold / nested CV — V2, chưa mở trang).
- **Điểm yếu / cần kiểm:**
  - Nested + train lại trên 4 fold → GPU ≈ ×2 mỗi fold. Không nêu chi phí.
  - L09–L11 (dòng nhãn, fit tiền xử lý, augmentation) là kiểm **code train**, không kiểm được ở bước chia nhãn → đặt ở FID train / FID-005, không ở EXP-012.
  - Mã kế hoạch "EXP-001A/B/C" đụng mã EXP-001 đã có ở ALN → dùng **EXP-012** (ALN-027).

## 3. So sánh các báo cáo
| Chủ đề | Copilot | Grok | GPT | Claude kiểm chứng (V0 / V1 / SAI / V3) | Kết luận |
|---|---|---|---|---|---|
| Q1 Holdout Hydro | B + tập kiểm tụt 5–10 % | B (C 10–12 % nếu bắt buộc) | B, không nhận C | V0 phiếu: holdout 20 % → 6 / 7 lớp còn 3–7 nhóm | **Đã chốt: QĐ 25** (Andy Tin #183) bỏ holdout Hydro, giữ holdout khách. QĐ 22 B2 và phần (1) QĐ 15 hết hiệu lực |
| Bảo vệ k-fold khỏi meta-overfitting | có nêu rủi ro | hash + `--split_file` + log lần chạy | log mọi lần chạy, tách chọn cấu hình / chấm, L14 | V1 | **Nhận**: khoá bằng sha256 (ALN-028) + mọi script kiểm hash + nhật ký truy cập fold chấm |
| Q2 Đơn vị chia | cụm đủ phần lớn | cụm tối thiểu, chưa đủ | cụm tối thiểu, không gọi là độc lập | V0: 114 cụm, 0 cụm bị tách trong 9 mô phỏng | **Nhận**: đơn vị = cụm chung khung; ghi câu giới hạn của GPT vào FID-001 |
| Khoảng cách dọc cáp giữa nhóm | đo nếu có (Bước 1.5) | đo nếu có metadata | không suy từ số khung | **Chưa kiểm** bộ CableInspect-AD có metadata vị trí hay không | **Nhận có điều kiện**: EXP-012 kiểm metadata; không có → ghi giới hạn, không suy từ số khung |
| Q3 Vùng đệm | giữ nếu Bước 2 chứng minh; đơn vị ảnh | bỏ (hoặc ±3–5 ảnh) | bỏ ±15 khung gốc; S0 so S1 theo thứ hạng ảnh | V0 phiếu: ±15 khung gốc = ±5 ảnh (16 video) / ±15 ảnh (2 video). **V0 REF-010** (chạy lại, trùng sha): chia theo cụm, 30 % chấm → **22,5 %** ảnh chấm có khung kề (≤ 3 số khung gốc, cùng video) ở train | **Nhận**: bỏ đơn vị "khung gốc", dùng **thứ hạng ảnh đã trích**. **Không nhận "bỏ hẳn"** khi lợi ích chưa đo. Vùng đệm là bộ lọc lúc train, **không đổi phép gán cụm → fold** → khoá split được trước, chính sách đệm khoá riêng sau Bước 2 |
| Q4 Khung sạch | đoạn sạch liền | đoạn sạch liền; đo khoảng cách trước | khối liền + leak guard | **Chưa đo** phân bố khung sạch theo video | **Nhận hướng**: EXP-012 đo khoảng cách rồi so K1 nhóm gần nhất · K2 đoạn liền (đoạn nằm giữa 2 vai → leak guard) · K3 kho âm riêng theo video |
| Q5 Tập hiệu chỉnh | train 4, ngưỡng từ OOF fold train | ngưỡng từ OOF **tất cả** fold | inner grouped split trong 4 fold train + train lại | Grok: **SAI** (chọn ngưỡng trên phần chấm). Copilot / GPT: đúng nhưng cần mô hình lồng (V1) | **Nhận GPT**, kèm chi phí. Đây là giao thức train, không phải phép chia → chốt ở FID train, không chặn ALN-028. Andy quyết mức chi phí (§4) |
| Q6 Phân tầng | cặp (nhóm, lớp) + cáp; không lượt | cặp + cáp; không lượt | cặp → nhóm → cáp; kiểm lượt sau; ghi N / trọng số / seed | 3 / 3 cùng ý. V0 phiếu: welded 15 / 17 nhóm đa lớp | **Nhận**: cặp (nhóm, lớp) chính, cáp phụ, lượt chỉ kiểm. EXP-012 so best-of-N với iterative stratification |
| Phân tầng theo **mức** (REF-010 a) | — | — | — | V0 REF-010: 53 / 193 nhóm ≥ 2 mức; mức đổi giữa lượt | **Đề xuất**: chỉ **báo phân bố** mức theo fold, không làm mục tiêu cân bằng (§4, Andy quyết) |
| Q7 Seed | **5 seed** làm chính | 1 chính + 2–3 phụ | 1 chính + seed phụ đo độ nhạy | 2 / 3 cùng ý; V1: so cặp cần cùng phép gán | **Nhận Grok / GPT**: 1 split chính khoá sha + seed phụ chỉ đo ổn định, không chọn mô hình |
| Q8 Kiểm rò | + phân bố lớp / cáp | + phân bố cáp, khoảng cách khung gần nhất | + L06–L14 | V1 | **Nhận**: L06–L08, L12, L13 + phân bố lớp / cáp / lượt / mức → EXP-012; L09–L11, L14 → FID train / FID-005 |
| Q9 Rủi ro lạc quan | nhóm láng giềng; lệch cáp | lớp hiếm; cáp 2; ngưỡng tập nhỏ | 9 rủi ro + "sạch" ≠ "không quan sát được" | V0 phiếu: 6 / 494 cặp (nhóm, video) có khoảng hở | **Nhận**: ghi vào FID-001 §rủi ro; khung trong khoảng hở không dùng làm khung sạch |
| Q10 Bước 2 (đo cỡ rò bằng mô hình) | giữ | giữ | giữ, gắn `diagnostic_only`, sửa tiêu chí | V1 | **Nhận GPT**: tiêu chí = KTC hiệu số cặp (cùng fold) + số box mất + theo lớp / cáp |
| Ngưỡng 10 vs 30 | — | — | hai ngưỡng khác chức năng | V1: R2 (phiếu) vs FID-000 | **Nhận**: ghi rõ trong FID-001 v0.2 |

Hai nguồn cùng ý ≠ đúng (C4). Ý V3 không đưa vào SRS / FID.

**Giới hạn của chính phiếu CONS-009 (Claude tự kiểm):** Q3 nêu chi phí vùng đệm (200–250 box / fold) nhưng **không nêu số rò khung kề 22,5 % của REF-010**. Người tư vấn chỉ thấy chi phí, không thấy lợi ích → Grok nghiêng "bỏ". Vì vậy không nhận "bỏ vùng đệm" khi chưa có số đo.

## 4. Phương án tốt nhất + kế hoạch thử nghiệm đề xuất
- **Phương án tốt nhất (B, đã chốt QĐ 25):**
  - cả 193 nhóm vào 5-fold theo cụm chung khung, mỗi nhóm chấm đúng 1 lần;
  - phân tầng cặp (nhóm, lớp) + cáp;
  - **1 split chính khoá sha256** + seed phụ chỉ đo độ ổn định;
  - không có số Hydro "không đụng" → cổng nghiệm thu + test độc lập cuối = gold LineVue (holdout khách).
  - Tách thành 3 thứ khoá riêng, để không cái nào chặn cái nào:
    1. **phép gán cụm → fold** (ALN-028);
    2. **chính sách vùng đệm** (đơn vị = thứ hạng ảnh đã trích; cỡ chốt sau Bước 2);
    3. **giao thức hiệu chỉnh** (FID train).
- **Cần thử nghiệm? Có → ALN-EXP-012** (ALN-027), mô phỏng chỉ bằng nhãn, CPU, phút:
  - **Mục tiêu:** chọn thuật toán phân tầng + quy tắc khung sạch, rồi khoá phép chia B.
  - **So:**
    - phân tầng: best-of-N tham lam (hiện có) vs iterative stratification;
    - khung sạch: K1 / K2 / K3;
    - vùng đệm: 0 / ±1 / ±3 / ±5 ảnh đã trích, chỉ **đo chi phí + % ảnh chấm có khung kề ở train**, không chọn cỡ.
  - **Seed:** 20 seed.
  - **Đếm theo:** nhóm và cặp (nhóm, lớp), không theo ảnh / box.
  - **Đo:**
    - cặp / nhóm theo lớp × fold;
    - phân bố cáp / lượt / mức theo fold;
    - độ lệch giữa các seed;
    - box và khung sạch mất do đệm;
    - khoảng cách khung sạch → nhóm gần nhất;
    - có metadata vị trí dọc cáp không.
  - **Kiểm rò:** L1–L5 của phiếu + L06 (nguồn video) · L07 (trùng hash) · L08 (gần trùng khác vai, mẫu) · L12 · L13.
  - **Tiêu chí ĐẠT** (đề xuất, Andy chốt trong README EXP-012 **trước khi chạy**):
    - 0 vi phạm rò;
    - mỗi lớp có ≥ 3 nhóm trong mỗi fold;
    - độ lệch giữa seed là **chỉ số kiểm soát**, không phải bằng chứng split tốt (theo GPT).
- **Andy cần quyết:**
  1. **Seed:** 1 split chính + 2–3 seed phụ (Claude đề xuất, theo Grok / GPT) — hay 5 seed làm chính (Copilot, train nhiều gấp 5)?
  2. **Hiệu chỉnh** (chốt ở FID train, không chặn EXP-012):
     - (i) bản nháp: train 3 / hiệu chỉnh 1 / chấm 1, rẻ nhất;
     - (ii) GPT: inner split trong 4 fold + train lại trên 4 fold, GPU ≈ ×2.
     - Claude đề xuất **(i) cho mọi thí nghiệm dò hướng, (ii) chỉ cho cấu hình cuối**.
  3. **REF-010 (a) mức:** chỉ báo phân bố mức (Claude đề xuất) hay đưa thành mục tiêu cân bằng?
  4. **Duyệt viết README EXP-012** theo khung trên (ALN-027).
- **Andy đã quyết (QĐ 26, Tin #191 "đồng ý claude", 2026-10-30)** — duyệt 4 đề xuất Claude Tin #190:
  - **Seed:** 1 split chính + 2–3 seed phụ (câu 1 trên);
  - **Checkpoint / ngưỡng:** (i) cho dò hướng, (ii) cho cấu hình cuối (câu 2 trên);
  - **Vùng đệm:** ~~thứ hạng ảnh đã trích~~ → **thời gian = số khung gốc / 30 fps** (sửa Tin #195 "ok", CA-005 — xem ghi chú dưới), cỡ chốt sau Bước 2, khoá gán cụm → fold trước;
  - **Quản trị:** sha256 + kiểm hash trong mọi script + nhật ký đọc fold chấm + `diagnostic_only` + danh mục rò ALN-046 trước khi khoá.
  - ~~**Còn chờ:** câu 3 (mức) · câu 4 (duyệt viết README EXP-012).~~ → **QĐ 26 (5) (6)**, Tin #203 "ok": mức chỉ **báo phân bố** theo fold; làm **ALN-046** (danh mục rò đầy đủ) trước README EXP-012.
- **Ghi chú sửa đơn vị vùng đệm (v0.3, CA-005):** bài báo Hydro (REF-007 tr. 4): video 30 fps, giữ 1 / 3 khung → 10 fps. Số khung gốc / 30 = thời gian quay → "±15 khung gốc" = ±0,5 s ở **cả 18 video** (cùng đoạn cáp nếu robot chạy cùng tốc độ). Chỗ "không nhất quán" ở phiếu Q3 chỉ là **số ảnh bị loại**, không phải đoạn cáp bị loại. Phiếu không nêu điều này → cả 3 tư vấn và §3 / §4 bản v0.1–v0.2 chọn "thứ hạng ảnh", vốn che thiếu ở `C01_A03` / `C01_B03` (giữ mọi khung, 30 fps — lệch bài báo, V0). Dòng "Q3 Vùng đệm" ở §3 đọc theo ghi chú này.

## 5. Không nhận — vì sao (để lần sau không hỏi lại)
- **Tập Hydro kiểm tụt 5–10 % (Copilot) / C 10–12 % (Grok):** QĐ 25 đã bỏ holdout Hydro; 10–19 nhóm cho mỗi lớp hiếm 1–2 nhóm, không đo được gì.
- **Chọn ngưỡng trên OOF của tất cả fold rồi báo điểm trên chính các fold đó (Grok Q5):** chọn trên phần chấm = rò.
- **5 seed làm phép chia chính (Copilot):** gấp 5 chi phí train mỗi lần so; so cặp phức tạp. Seed phụ chỉ để đo ổn định.
- **Bỏ hẳn vùng đệm ngay (Grok):** lợi ích chưa đo; REF-010 có 22,5 % ảnh chấm có khung kề ở train. Chờ Bước 2.
- **Suy khoảng cách vật lý từ số khung để kết luận độc lập:** không có cơ sở (GPT); chỉ dùng metadata thật nếu có.
- **Mã EXP-001A/B/C (GPT):** trùng mã đã có → gộp vào EXP-012.

## 6. Việc tiếp theo
- Andy trả lời 4 câu §4 → Claude viết **README ALN-EXP-012** v0.1 DRAFT (ALN-027) → Andy duyệt → chạy.
- Sau EXP-012: **FID-001 v0.2** (ALN-025). Nội dung cần ghi:
  - B theo QĐ 25;
  - câu giới hạn cụm (GPT);
  - ngưỡng 10 vs 30;
  - rủi ro Q9;
  - bảng nguồn rò L1–L8 + số H4 (REF-010 b);
  - đơn vị vùng đệm (REF-010 c);
  - L06–L14 phân vào bước chia / bước train.
  
  → Andy duyệt → khoá phép chia (ALN-028).
- REF-010 còn lại:
  - (d) ghi 2 khoảng hở lẻ C02_A01 / C02_A03 vào README EXP-000 / EXP-010;
  - (e) chú thích cột `cum_chung_khung` = "mã cụm" ở README EXP-010 (không sửa `results/` của thí nghiệm DONE);
  - (f) "chấm theo lớp, không theo mức": FID-000 v0.5 chưa ghi (V0, grep "mức" 2026-10-30) → đưa vào lần sửa FID-000 kế tiếp, cần Andy duyệt.
- Bước 2 (đo cỡ rò bằng mô hình, `diagnostic_only`): gắn vào lần train nhỏ đầu tiên đã có lịch GPU.

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.1 | 2026-10-30 | Tạo (ALN-026; Andy Tin #185 "OK. HIỀU VẬY LÀM TIẾP" + "ALN-026 (viết CONS-010)"): phân tích 3 trả lời phiếu CONS-009 (Copilot / Grok / GPT, nguyên byte `ALN-CONS-009/`), đối chiếu số V0 của phiếu + REF-010; Q1 đã chốt QĐ 25; 4 câu chờ Andy |
| v0.2 | 2026-10-30 | §4 ghi **QĐ 26** (Andy Tin #191 "đồng ý claude"): seed · checkpoint / ngưỡng · vùng đệm · quản trị. Còn chờ câu 3 (mức) + câu 4 (README EXP-012) |
| v0.3 | 2026-10-30 | Sửa đơn vị vùng đệm → **thời gian (khung gốc / 30 fps)** (Andy Tin #193 nhắc 30 → 10 fps; Tin #195 "ok"); CA-005 |
| v1.0 | 2026-10-30 | **DONE** — Andy quyết đủ 4 câu §4 (QĐ 25 · QĐ 26 (1)–(6), Tin #203 "ok"). Đổi tên tệp `_CONSULTATION_REPORT_` (AIMS v2.11) |
