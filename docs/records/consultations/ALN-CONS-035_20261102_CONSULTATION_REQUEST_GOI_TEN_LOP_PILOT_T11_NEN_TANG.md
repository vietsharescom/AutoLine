# ALN-CONS-035 — Phiếu yêu cầu tư vấn: GPT gọi tên lớp (Hydro + LineVue) · biên bản pilot T11 · nền tảng gán nhãn nhiều ngành
ID: ALN-CONS-035 | Version: v1.0 | Status: DONE | Date: 2026-11-02
Loại: PHIẾU YÊU CẦU
Liên quan: ALN-EXP-017 (N1, DONE FAIL) · ALN-RPT-010 v0.1 (biên bản T11) · ALN-FID-007 §3.7 T11 · ALN-FID-014 v1.4 · ALN-REF-015 · ALN-CONS-034 B01–B18 (QĐ 84) · CONS-028 F06 · ALN-044 · ALN-050
Nguồn được hỏi: tuỳ Andy (GPT · Grok · Copilot · Gemini) — nguyên văn trả lời lưu `ALN-CONS-035/` (không sửa)
Dự án: AutoLine (project_id: autoline)

<!-- Andy 2026-11-02 phiên 12: #616 "RPT-010 gửi tư vấn thế nào" · #617 "chủ đề khá khó khi dùng gpt gán 7 lớp hydro, thử nghiệm hôm qua sao rồi" · #618 câu hỏi nền tảng nhiều ngành / not_defect / gpt hay qwen / metric thuộc profile nào · #619 "viết bổ sung vào yêu cầu tư vấn đủ thông tin".
     Cách gửi: dán NGUYÊN §1 (tự đủ — KHÔNG cần ALN-REF-013; REF-013 v1.1 còn ghi "7 lớp cố định", cũ theo CA-020). Không đính ảnh khách: phiếu chỉ có số và chữ.
     Số trong phiếu: V0 = đọc lại từ tệp kết quả 2026-11-02 (runs/ALN-044/…, experiments/ALN-EXP-017_…/ket_qua.json). -->

## 1. Phiếu yêu cầu tư vấn (dán nguyên phần này cho AI)
Ai soạn: Claude AutoLine (trưởng kỹ thuật dự án), theo yêu cầu của Andy (chủ dự án).

### 1.1 Mục đích — chúng tôi muốn gì
AutoLine là **pipeline tự gán nhãn lỗi trên ảnh kiểm định**: model / VLM đề xuất box + tên lớp → người kiểm / sửa trên CVAT → train model nháp → lặp. Bộ chấm điểm (gold) do người vẽ và **không bao giờ dùng để train**. Dự án đầu là dây cáp điện; thiết kế sẽ **bàn giao** cho một đơn vị kiểm định công nghiệp (điện, thiết bị áp lực), chuyên gia bên nhận sẽ tự định nghĩa lớp cho sản phẩm của họ.
Phiếu này nhờ bạn góp ý 3 việc liên quan nhau:
1. **GPT gọi tên lớp lỗi** — đã đo trên dữ liệu có đáp án chuyên gia; một số lớp rất yếu. Làm sao cải thiện, hay nên đổi cách dùng GPT?
2. **Biên bản pilot T11** trên dữ liệu khách — kết luận có đủ căn cứ không; thiết kế vòng lặp (vẽ lại) ngày mai có lỗ hổng gì.
3. **Nền tảng gán nhãn nhiều ngành** — kiến trúc bộ lớp linh động đã chốt; nhờ chỉ chỗ sai / thiếu trước khi đi tiếp.
Bạn không cần đồng ý với chúng tôi. Trả lời theo khuôn §1.6.

### 1.2 Hiện trạng — đã có gì
**(a) Hai bộ dữ liệu**
- **Hydro-Québec CableInspect-AD** (công khai): ảnh dây cáp cao thế; box lỗi do **chuyên gia Hydro** vẽ, 7 lớp + mức. Hydro **chỉ công bố định nghĩa MỨC**, không công bố định nghĩa LỚP bằng chữ (chỉ tên lớp, ảnh mẫu, câu "loại và mức gán theo hình dạng khớp mô tả chuyên gia" — mô tả đó không công bố).
- **LineVue** (dữ liệu khách, 2.241 ảnh / 18 video): dây khác Hydro, **không có chuyên gia**, nhãn thư mục chỉ "anomaly / good". Chủ dự án quan sát (chưa xác minh): ≥ 3 dạng dây — đa số dây ít sợi **bản rộng**, vài video sợi tròn nhỏ giống Hydro, một video dây mảnh ít sợi; nhiều **chấm đen** (bụi / mốc?); đa số vết xước và ép nhẹ, không thấy sợi đứt / cong.

**(b) 7 lớp Hydro + định nghĩa làm việc của chúng tôi** (nhãn nguồn: `HYDRO` = Hydro công bố · `KIEM` = luật đã qua bài kiểm mù nội bộ · `CHUA_KIEM` = câu diễn giải chưa kiểm)
| Lớp | Mức (Hydro) | Định nghĩa làm việc | Nguồn |
|---|---|---|---|
| broken strand | partial · complete · extracted | sợi bị cắt / đứt, kể cả đoạn lòi ra ngoài cáp | `KIEM` (17 / 20) |
| welded strand | superficial · partial · deep | kim loại chảy do nhiệt làm biến đổi sợi | `KIEM` với spaced; với deposit `CHUA_KIEM` |
| bent strand | light · important | sợi cong / gập ngay tại khe (khe hình thang) | `KIEM` (16 / 18) |
| long scratch | light (< 1/3 bề rộng sợi) · important | vết xước / rãnh mảnh, dài, theo hướng sợi | `CHUA_KIEM` |
| crushed | light (< 1 bề rộng sợi) · important | sợi / cáp bị ép bẹp, biến dạng do nén | `CHUA_KIEM` |
| spaced strand | light · important (thấy lớp sợi dưới) | khe hở bất thường, hai sợi vẫn song song | `KIEM` |
| deposit | light · important | vật bám phủ lên bề mặt, sợi dưới còn nguyên | `CHUA_KIEM` với welded |
**Lưu ý:** cặp crushed ↔ long scratch và crushed ↔ broken **chưa có luật phân biệt đã kiểm**.

**(c) Cách GPT gọi tên ("M1")** — model `gpt-6.1-sol`; mỗi box gửi **2 ảnh**: ảnh gốc thu nhỏ có khung vẽ ngoài vùng hỏi + ảnh cắt vùng có lề ngữ cảnh; prompt có 7 tên lớp + định nghĩa ngắn (≤ 3 dòng / lớp, tiếng Anh); GPT trả 1 lớp hoặc `uncertain` + câu bằng chứng ≤ 80 ký tự; chạy 3 lượt, lấy đa số. Không có ảnh ví dụ (anchor) trong prompt.
Cách thứ hai đã thử ("M2"): GPT trả lời 12 câu thuộc tính yes / no / unclear (vd "sợi có đứt không") → bộ luật suy ra lớp.

**(d) Kết quả 1 — N1 trên Hydro, có đáp án chuyên gia** (236 vết, 114 cụm, 2026-11-01; đăng ký tiêu chí trước)
| | M1 (GPT chọn thẳng) | M2 (thuộc tính + luật) |
|---|---|---|
| top-1 đúng, trung bình 7 lớp (`uncertain` = sai) | **0,579** | 0,252 |
| tỉ lệ gọi được tên | 98,7 % | 50,8 % |
| đúng trên phần gọi được tên | 0,661 | 0,675 |
Δ (M2 − M1) = −0,327, KTC 95 % [−0,394; −0,260] (bootstrap theo cụm) → **FAIL**, chúng tôi chọn **M1 làm cách gọi tên chính**, bỏ M2 khỏi phân lớp chính. Mốc đoán bừa (luôn "spaced") = 0,143. M1 nhất quán 3 / 3 lượt ở 87 % vết. Chi phí ≈ 8 USD.
**M1 theo lớp (đúng / n) và nhầm sang đâu:**
| Lớp chuyên gia | đúng / n | Nhầm chính |
|---|---|---|
| spaced strand | 68 / 81 | broken 4 · long scratch 4 · bent 2 |
| long scratch | 22 / 24 | — |
| welded strand | 11 / 17 | deposit 2 · broken 2 · crushed 2 |
| deposit | 23 / 39 | crushed 5 · long scratch 5 · broken 3 |
| broken strand | 18 / 31 | **bent 7** · crushed 2 |
| **crushed** | **10 / 29** | **long scratch 8** · broken 5 · deposit 3 |
| **bent strand** | **2 / 15** | **spaced 6** · broken 4 |

**Đọc ngược — khi GPT gọi X, chuyên gia cũng là X bao nhiêu:** spaced 68 / 76 (0,89) · deposit 23 / 30 (0,77) · welded 11 / 15 (0,73) · long scratch 22 / 41 (0,54) · broken 18 / 36 (0,50) · crushed 10 / 22 (0,45) · **bent 2 / 13 (0,15)** (7 / 13 thật ra là broken). Chúng tôi đã quyết dùng bảng này làm **số khởi đầu cho giao diện người duyệt**: nhãn đúng < 0,70 hoặc n < 15 → hiện danh sách lớp ứng viên (lớp chiếm ≥ 10 % cột), không chọn sẵn; ngưỡng là tạm.
**Vì sao M2 không gọi được tên (116 / 236):** thiếu thông tin 57 · 3 lượt lệch ≥ 3 / 12 câu 26 · không dấu hiệu lỗi nào 16 (13 trong đó là long scratch) · hai lớp cùng thoả mà chưa có luật cặp 13 · ngoài 7 lớp 4. "Thiếu thông tin" = GPT trả `unclear` (nhất quán cả 3 lượt) ở câu quyết định lớp: **sợi chảy dính 25 · sợi ép bẹp 21 · thấy lớp sợi dưới 20 · khe giữa sợi 19 · vật bám phủ 18** vết.
**Một tín hiệu (phát hiện sau khi xem kết quả, chưa kiểm):** với crushed, M2 đúng 17 / 29 > M1 10 / 29, và M2 chỉ 1 lần gọi crushed → long scratch (M1: 8). Không còn vết Hydro chưa dùng để kiểm lại.

**(e) Kết quả 2 — pilot T11 trên LineVue** (25 ảnh chọn có chủ đích từ video không dùng làm gold; chủ dự án — **không phải chuyên gia** — vẽ **mù** trên CVAT, không xem đề xuất máy; khoá bằng sha256)
- Vòng 1: **82 box** — long scratch 39 · crushed 33 · deposit 9 · welded 1 · **broken / bent / spaced 0**; mức: 72 light · 9 important · 1 deep. **8 vùng "bất định"**: 7 "không phải lỗi" (vết đen) + 1 "lỗi ngoài 7 lớp". 5 ảnh không lỗi. Cờ "vướng luật" (không chọn được lớp / mức / sợi tham chiếu / hai lớp chồng / ranh giới / ảnh mờ): **0 / 25**. Quy ước thêm khi vẽ: chấm đen không vẽ (Hydro không gán nhãn chấm đen).
- Vết nhỏ: cạnh ngắn box trung vị **27,8 px** (Hydro 56–130 px).
- Nhãn thư mục khách lệch người vẽ **9 / 25** (7 ảnh "good" có vết, 2 ảnh "anomaly" không thấy lỗi) → không dùng thư mục làm nhãn.
- GPT M1 trên đúng các box đó, 2 lần:
| | Lần 1 (ép chọn 7 lớp) | Lần 2 (được trả `uncertain` / `out_of_scope` / `not_defect`) |
|---|---|---|
| trùng người vẽ (82 box) | 44 (53,7 %) | 42 (51,2 %) |
| long scratch | 38 / 39 | 38 / 39 |
| **crushed** | **0 / 33** (25 → long scratch) | **0 / 33** (28 → long scratch, 2 → not_defect) |
| deposit | 5 / 9 | 3 / 9 |
| 8 vùng bất định bị gán lớp lỗi | 7 / 8 | 4 / 8 (4 → not_defect) |
| box lỗi bị gọi `not_defect` | — | 3 |
Chi phí 2 lần ≈ 2,2 USD. Đây là **kiểm vận hành prompt**, không phải đo độ chính xác (người vẽ không phải chuyên gia).
- **Biên bản T11 — tiêu chí và kết luận tạm của chúng tôi:**
| Tiêu chí (đặt trước) | Kết luận tạm |
|---|---|
| T11a người vẽ hoàn thành mà không phải tự phát minh luật | ĐẠT (0 cờ vướng; 1 quy ước phạm vi chấm đen) |
| T11b mọi câu hỏi mức chặn đã giải quyết hoặc chuyển có chủ đích | ĐẠT (chấm đen · vết đen làm mẫu âm → bước train · IoU vết nhỏ → bước chấm · loại dây → hỏi chuyên gia bên nhận) |
| T11c vòng lặp: sau ≥ 1 ngày, vẽ lại ~10 ảnh đã xáo, không xem kết quả cũ; so lớp · mức · số box · hình học; ghi nguyên nhân; **không đặt ngưỡng** (đo nhất quán nội tại 1 người) | CHƯA LÀM — từ 2026-11-03, 10 ảnh đã chọn |
| T11d tình huống đã gặp có kết luận; chưa gặp ghi "chưa xác nhận" | ĐẠT (6 / 12 tình huống "chưa xác nhận": hai lớp cùng vùng · không có sợi tham chiếu · mức sát ranh giới · ảnh mờ · các ca sợi đứt / hàn) |
**Giới hạn đã biết của vòng 2:** người vẽ **đã thấy số tổng** "GPT gọi crushed thành long scratch" trước khi vẽ lại → có thể bị neo đúng ở cặp này.

**(f) Kiến trúc bộ lớp linh động đã chốt (QĐ 84, sau 4 nguồn tư vấn)**
- **Gói ngành (domain pack)** = một thư mục cấu hình: danh mục lớp, mức, luật vẽ, mô tả cho VLM, ảnh mẫu, nguồn chuẩn. Gói đầu: `cable`.
- **Danh mục lớp:** `class_id` bất biến, không tái dùng; trạng thái active / deprecated / merged / split / superseded.
- **Hồ sơ (profile):** danh sách lớp bật + ánh xạ gộp / đổi tên + phiên bản + sha. Lớp có trong danh mục mà không bật → `out_of_scope`. CVAT, prompt VLM, model, thước chấm **chỉ đọc hồ sơ**. Hồ sơ đầu: `hydro7` (7 lớp Hydro, không đổi).
- **5 trạng thái ngoài lớp, dùng chung mọi ngành, không có `class_id`, không phải lớp thứ 8 của detector:**
| Trạng thái | Nghĩa | Khi train | Khi chấm |
|---|---|---|---|
| `not_defect` | đã xác nhận không lỗi (bóng, phản xạ, chấm đen…) | mẫu âm | dự đoán lỗi trúng vùng này = FP |
| `other_defect` | lỗi thật chưa có lớp (+ `subtype` tự do) | bỏ qua | đếm + % theo lô |
| `uncertain` | không chắc | bỏ qua | báo độ phủ |
| `out_of_scope` | lớp không bật trong hồ sơ | bỏ qua | đếm |
| `not_assessed` | ảnh cũ chưa xét cho lớp mới thêm | bỏ qua, **không bao giờ làm mẫu âm** | — |
- Nhãn lưu theo `class_id` danh mục, bất biến; nhãn theo hồ sơ luôn **tính lại** (chiếu), không ghi đè. Model / số đo gắn phiên bản danh mục + sha hồ sơ + phiên bản thước; chạy với hồ sơ không tương thích → từ chối (đã có test). **Chưa làm:** gắn sha hồ sơ vào mọi kết quả chấm (dự kiến khi tới bước chấm).
- Thước đo phân tầng: *lõi* (công thức ghép, P / R / F1, KTC, FP trên `not_defect`) chung · *gói* (đơn vị lấy mẫu chống rò, box hay mask, ngưỡng IoU — hiện IoU 0,5 là cấu hình ban đầu) · *hồ sơ* (lớp chấm).
- **Hiện trạng code:** đợt 1 xong (danh mục, hồ sơ, chiếu nhãn, sinh CVAT / prompt theo hồ sơ, 12 test nghiệm thu). Tên / cấu trúc Hydro **vẫn viết cứng** ở bộ đọc dữ liệu, chia fold, chuẩn hoá ảnh, một phần chấm điểm → đợt 2.
- **Đã quyết không làm bây giờ:** tự định nghĩa lớp mới (chấm đen, mốc, gỉ…) · taxonomy lò hơi / thiết bị áp lực · ontology engine / graph DB · coi "thêm lớp vào YAML" là "hỗ trợ ngành mới" (mỗi ngành còn cần bộ đọc dữ liệu, luật vẽ, gold riêng).

**(g) Ràng buộc chọn model**
- Khách **không cho gửi ảnh ra ngoài** → pipeline giao khách phải chạy **local**; GPT chỉ dùng trên dữ liệu công khai, ngoại lệ được phép cho dữ liệu LineVue trong giai đoạn phát triển.
- VLM local (Qwen) hiện **chỉ** được dự kiến để tìm dải cáp (khi thí nghiệm riêng đạt), không dùng tìm vết. **Qwen gọi tên lớp chưa từng được đo.** GPU local: 1 card, VRAM hạn chế (model 4B từng crash khi nạp; 2B chạy được sát trần).

### 1.3 Vấn đề — đang phân vân gì
- **Gọi tên:** GPT gần như không nhận ra crushed (Hydro 10 / 29, LineVue 0 / 33 — đa số thành long scratch) và bent (2 / 15). Chúng tôi chưa biết đây là (i) giới hạn VLM với vết nhỏ, (ii) do **định nghĩa lớp của chính chúng tôi chưa kiểm**, (iii) do cách cắt ảnh / prompt, hay (iv) do dây LineVue khác hình thái.
- **Vùng không lỗi:** 8 vùng là quá ít để kết luận GPT có biết từ chối không; cho phép `not_defect` thì GPT bớt gán lỗi bừa nhưng lại bỏ sót 3 lỗi thật.
- **Biên bản T11:** một người vẽ, không chuyên; muốn biết kết luận "ĐẠT" có quá dễ dãi không, và vòng lặp ngày mai có đo được gì có nghĩa.
- **Nền tảng:** mục tiêu đi Hydro7 → LineVue → lò hơi → bình áp lực **mà không sửa lõi**. Lo ngại lớn: sau vài hồ sơ / phiên bản, **không ai còn biết số đo nào thuộc hồ sơ nào**.
- **Model tương lai:** GPT (giỏi hơn, không giao khách được) hay VLM local (giao được, chưa đo).
- **Ngoài phạm vi (không cần góp ý):** đổi 7 lớp Hydro hay mức S1 · nội dung taxonomy lò hơi / áp lực · thương mại / pháp lý.

### 1.4 Hướng chúng tôi đề xuất
| # | Vấn đề | Đề xuất của chúng tôi | Nhược / chỗ chưa chắc |
|---|---|---|---|
| A | crushed / bent yếu | Giữ M1 là **gợi ý**, người chốt; với crushed / bent / deposit hiển thị "độ tin thấp" cho người duyệt; **chưa** dùng M1 làm nhãn nháp tự động cho 3 lớp này | không cải thiện GPT, chỉ khoanh rủi ro |
| B | cải thiện M1 | Thứ tự đã chốt: (1) **crop sát hơn / phân giải cao hơn** (cỡ crop theo bề rộng sợi) — vì GPT trả `unclear` nhất quán ở các chi tiết nhỏ · (2) viết + kiểm mù luật crushed ↔ long scratch, crushed ↔ broken (như đã làm cho bent ↔ spaced) rồi đưa vào prompt · (3) thêm ảnh anchor 2–3 / lớp từ fold train (chưa chạy, đã đăng ký) | (1) crop sát mất ngữ cảnh; (3) tốn ~1.400 lượt gọi, anchor có thể rò nếu lấy sai fold |
| C | đo `not_defect` | Không đo thêm trên 8 vùng; đo ở bước chấm: FP trên vùng `not_defect` của gold, khi gold có đủ vùng này | chậm có số |
| D | T11c | Vẽ lại 10 ảnh xáo trên CVAT, so theo cặp box (IoU ≥ 0,5 tham khảo + ghép tâm), báo: % box giữ lớp, % giữ mức, số box thêm / bớt, nguyên nhân từng thay đổi; ghi rõ thiên lệch neo crushed | 10 ảnh, 1 người → chỉ mô tả |
| E | số đo ↔ hồ sơ | Mọi tệp kết quả chấm bắt buộc ghi: phiên bản danh mục + sha hồ sơ + phiên bản thước + sha gold + sha model; bộ kiểm tài liệu chặn số đo thiếu các trường này; so 2 phiên bản chỉ trên lớp ánh xạ tương đương | thêm việc giấy tờ; chưa biết công cụ nào hợp nhất |
| F | GPT hay local | Chạy lại đúng N1 (236 vết Hydro, cùng prompt, cùng crop) với VLM local → so với M1 0,579; quyết theo số. GPT giữ làm công cụ phát triển / pilot | VRAM hạn chế, model local nhỏ có thể kém xa |
| G | nhiều ngành | Lõi = schema danh mục / hồ sơ / 5 trạng thái + chiếu nhãn + validator + sinh CVAT / prompt + thước lõi; gói = bộ đọc dữ liệu (adapter) + luật vẽ + mô tả VLM + gold + tham số thước. Đợt 2 tách Hydro khỏi bộ đọc dữ liệu / chia fold / chấm | chưa có ngành thứ hai thật để thử ranh giới |

### 1.5 Kế hoạch thử nghiệm đề xuất — nhờ góp ý
| Thử nghiệm | Câu hỏi cần số | So gì | Dữ liệu / cỡ mẫu | Tiêu chí (chốt trước) | Chi phí |
|---|---|---|---|---|---|
| T11c (ngày mai) | người vẽ có tự nhất quán không | vòng 1 ↔ vòng 2 | 10 ảnh LineVue xáo, ~30 box | không ngưỡng; chỉ mô tả + nguyên nhân | ~1 giờ người |
| Bài kiểm mù luật crushed ↔ long scratch / broken | luật viết ra có tách được trên box chuyên gia Hydro không | luật vs nhãn chuyên gia | vết Hydro người duyệt **chưa xem** (còn 17 crushed + 7 broken; long scratch chưa đếm) — ít, phải báo KTC | đăng ký trước, giống bài kiểm bent ↔ spaced (16 / 18) | ~1 giờ người, 0 USD |
| N1-local (đề xuất, chưa quyết) | VLM local gọi tên được bao nhiêu | VLM local vs GPT M1 | 236 vết Hydro N1, bootstrap theo cụm | đăng ký Δ và mức tối thiểu trước khi chạy | GPU local, 0 USD |

### 1.6 Câu hỏi + khuôn trả lời
- **Q1.** crushed → long scratch (Hydro 8 / 29, LineVue 25–28 / 33) và bent → spaced / broken: nguyên nhân (i)–(iv) ở §1.3 nào khả dĩ nhất? GPT trả `unclear` nhất quán cho "chảy dính / ép bẹp / lớp dưới / khe / vật bám" (§1.2 d) — đó là dấu hiệu ảnh gửi không đủ chi tiết (crop, độ phân giải), hay giới hạn của VLM? Cách kiểm rẻ nhất để phân biệt?
- **Q2.** Thứ tự cải thiện M1 ở §1.4 B có hợp lý không? Tín hiệu crushed (M2 17 / 29 vs M1 10 / 29) có đáng thử bằng cách thêm 1 câu thuộc tính "ép bẹp / biến dạng" vào prompt M1 không — và kiểm thế nào cho không hậu nghiệm, khi không còn dữ liệu Hydro chưa dùng? Có kỹ thuật nào khác hiệu quả hơn cho VLM gọi tên **vết nhỏ trên kết cấu lặp** (sợi cáp)? Anchor ảnh có rủi ro gì?
- **Q3.** Với 7 lớp mà 3 lớp yếu, nên dùng M1 thế nào trong quy trình người duyệt để **giảm việc mà không neo người**? Luật hiển thị theo độ tin của nhãn GPT gọi (§1.2 d: < 0,70 → danh sách ứng viên) có hợp lý không; ngưỡng nên đặt thế nào, và bảng đo trên Hydro dùng cho LineVue được tới đâu?
- **Q4.** Đo khả năng VLM **từ chối vùng không lỗi** (`not_defect`) cần thiết kế thế nào (cỡ mẫu, chọn vùng, chỉ số), khi chỉ có 8 vùng hiện tại?
- **Q5.** Kết luận T11a / T11b / T11d "ĐẠT" ở §1.2(e) có đủ căn cứ không? 0 cờ vướng có thể là do người vẽ không chuyên **không nhận ra** chỗ khó — kiểm thế nào?
- **Q6.** Thiết kế T11c (§1.4 D): 10 ảnh đủ chưa? So bằng chỉ số gì? Xử lý thiên lệch neo (người vẽ đã biết GPT nhầm crushed) ra sao — có nên đổi ảnh vòng 2?
- **Q7.** 5 trạng thái ngoài lớp (§1.2 f) có đủ / thừa không? Có nên tách thêm (vd `unknown` khác `uncertain`) hay gộp bớt? `not_defect` làm mẫu âm có rủi ro gì?
- **Q8.** Để "không ai còn biết số đo nào thuộc hồ sơ nào" không xảy ra: bộ trường tối thiểu ở §1.4 E đủ chưa? Có công cụ / mẫu thực hành chuẩn nên dùng (registry thí nghiệm, model card…) phù hợp nhóm nhỏ?
- **Q9.** Ranh giới lõi / gói ở §1.4 G có đúng không? Để thêm một ngành thật (vd lò hơi) **không sửa lõi**, tối thiểu gói phải có gì, và lõi nên có điểm mở rộng (interface) nào ngay bây giờ?
- **Q10.** GPT hay VLM local cho gọi tên về lâu dài, dưới ràng buộc "ảnh khách không ra ngoài"? Kế hoạch N1-local (§1.5) có thiếu gì? Có hướng thứ ba (vd detector có lớp, VLM chỉ xác minh) đáng cân nhắc hơn?
- **Q11.** Kế hoạch §1.5 còn thiếu / sai gì? Bạn sẽ làm khác thế nào?

**Trả lời theo khuôn, mỗi Q:** Quan điểm · Lý do · Nguồn (link, trang) · Độ tin cậy (cao / vừa / thấp). **Bắt buộc:** chỉ ra chỗ chúng tôi có thể đang sai. Không chắc thì nói không chắc; không bịa nguồn.

## 2. Đã gửi cho ai · trả lời ở đâu
| Gửi cho | Ngày | Báo cáo tổng hợp trả lời (ALN-CONS-…, mẫu CONS_TONG_HOP_TEMPLATE.md) |
|---|---|---|
| Copilot | 2026-11-02 | nguyên văn [copilot_20261102.md](ALN-CONS-035/copilot_20261102.md) (sha256 `29399564c66f…`, chép byte từ `Andy_Note/COPILOT.md`, commit `492ee41`; Andy #631 xác nhận thuộc CONS-035) · phân tích từng ý [claude_phan_tich_copilot_20261102.md](ALN-CONS-035/claude_phan_tich_copilot_20261102.md) · tổng hợp: chờ đủ nguồn → ALN-CONS-036 |
| Grok | 2026-11-02 | nguyên văn [grok_20261102.md](ALN-CONS-035/grok_20261102.md) (chép byte từ `Andy_Note/GROK.md` lúc 11:34; trả lời Q1–Q11 — Andy gọi "cons 33", nội dung khớp CONS-035) · tổng hợp: [ALN-CONS-036](ALN-CONS-036_20261102_CONSULTATION_REPORT_TONG_HOP_GOI_TEN_PILOT_T11.md) |
| GPT | 2026-11-02 | nguyên văn [gpt_20261102.md](ALN-CONS-035/gpt_20261102.md) (sha256 `ed7337b746a3…`, chép byte từ `Andy_Note/GPT.md` lúc 11:34; GPT tự đặt tiêu đề "Rà soát CONS-033", nội dung trả lời Q1–Q11 CONS-035) · tổng hợp: [ALN-CONS-036](ALN-CONS-036_20261102_CONSULTATION_REPORT_TONG_HOP_GOI_TEN_PILOT_T11.md) v0.2 (đủ 3 nguồn) |
| Grok — vòng 2 | 2026-11-02 | nguyên văn [grok_20261102_v2.md](ALN-CONS-035/grok_20261102_v2.md) (sha256 `84b24f8adfd9…`, trả lời phiếu bản v0.2–v0.3) · tổng hợp: CONS-036 v1.1 §2.4 |
| GPT — vòng 2 | 2026-11-02 | nguyên văn [gpt_20261102_v2.md](ALN-CONS-035/gpt_20261102_v2.md) (sha256 `711483820c78…`, phiếu bản v0.2–v0.3; tệp có 2 bản trả lời liền nhau) · tổng hợp: CONS-036 v1.1 §2.4 |

## 3. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v1.0 DONE | 2026-11-02 | Đóng phiếu (QĐ 88, Andy #642): 5 bài trả lời (Copilot · Grok · GPT + vòng 2 Grok · GPT) lưu byte `ALN-CONS-035/` · tổng hợp FINAL [ALN-CONS-036](ALN-CONS-036_20261102_CONSULTATION_REPORT_TONG_HOP_GOI_TEN_PILOT_T11.md) v2.0. Bài học CA-022: phiếu bỏ sót kế hoạch detector-first (§1.2 g) |
| v0.3 | 2026-11-02 | QĐ 86 (Andy #626): §1.4 B đổi thứ tự — crop sát / phân giải cao trước luật / anchor |
| v0.2 | 2026-11-02 | QĐ 85 (Andy #625 "ok duyệt"): §1.2 d thêm độ tin theo nhãn GPT gọi + lý do M2 không gọi tên + tín hiệu crushed · Q1–Q3 hỏi thêm |
| v0.1 | 2026-11-02 | Soạn phiếu (Andy #616–#619): N1 Hydro theo lớp + ma trận nhầm M1 · pilot T11 (RPT-010 v0.1) + GPT M1 2 lần · kiến trúc QĐ 84 + 5 trạng thái · ràng buộc local · 11 câu hỏi |
