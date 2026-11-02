# Phân tích từng dòng câu trả lời GPT cho ALN-CONS-033 (bộ lớp linh động)
Người viết: Claude | Ngày: 2026-11-02 | Theo Andy #571: "gpt phân tích rất sắc. phân tích từng dòng cho tôi"
Bản gốc: [gpt_20261102.md](gpt_20261102.md) (22.367 B, sha `f787030e`) | Tổng hợp: [ALN-CONS-034](../ALN-CONS-034_20261102_CONSULTATION_REPORT_TONG_HOP_BO_LOP_LINH_DONG.md)
Mức chắc chắn: V0 = đã kiểm trên tệp / code AutoLine · V2 = số dự án trước · V3 = ý kiến / chưa kiểm

Mỗi mục: **GPT nói** (tóm, giữ chữ chính) → **Nghĩa đơn giản** → **Đánh giá** (đúng / sai / bằng chứng) → **Áp vào AutoLine** (nhận / sửa / không nhận, mã bảng chốt B…).

---

## 1. Kết luận 3 dòng + nhận định pilot

**1.1 "Giữ hướng L1–L6, sửa kiến trúc trước khi triển khai; chưa cần đập bỏ lõi."**
- Nghĩa: hướng đúng, nhưng phải sửa bản thiết kế trên giấy trước khi code.
- Đánh giá: đúng, khớp 3 nguồn còn lại. Điểm "sửa trước khi code" khớp quy trình AutoLine (QĐ + FID trước code, AIMS §8).
- Áp: **nhận** (B01, B12).

**1.2 "Tách danh mục lớp chuẩn khỏi hồ sơ lớp được bật cho từng sản phẩm; tách `other` khỏi nhãn âm tính background / no defect."**
- Nghĩa: (a) "kho lớp" và "lớp đang dùng" là hai thứ; (b) "không biết là gì" khác hẳn "chắc chắn không có lỗi".
- Đánh giá: đúng và là điểm cốt lõi. Pilot V0 cho thấy vì sao: 8 vùng Andy cho là không lỗi / chưa rõ, GPT vẫn gán lỗi 7 — nếu không có nhãn "chắc chắn không lỗi" thì không đo được lỗi này.
- Áp: **nhận** (B04, B05, B07).

**1.3 "Taxonomy có phân cấp + profile theo nhiệm vụ + thuộc tính quan sát + trạng thái chưa đánh giá, thay vì chỉ thêm một lớp other."** *(Andy trích)*
- Nghĩa: thay vì vá "7 lớp + other", dựng 4 mảnh: (1) cây lớp có cha–con, (2) hồ sơ chọn lớp theo việc cụ thể, (3) thuộc tính mô tả cái nhìn thấy (hình dạng, vị trí…) tách khỏi tên lớp, (4) dấu "ảnh này chưa được xét lớp X".
- Đánh giá: **sắc ở chỗ chỉ ra "other" là triệu chứng, không phải giải pháp**. Andy muốn "luôn có other"; GPT không bác mà đặt `other` vào đúng chỗ: một *trạng thái* trong hệ, không phải lớp. Mảnh (4) "chưa đánh giá" là thứ dễ bị quên nhất và gây hại âm thầm nhất (model học "ảnh cũ không có lớp mới"). Mảnh (3) thuộc tính — xem 3.3, cần thận trọng.
- Áp: (1) **nhận một phần** — `cha` tuỳ chọn (B03); (2) **nhận** (B04); (3) **nhận dạng tuỳ chọn, không bắt buộc** (đề xuất B15 §9); (4) **nhận** (B09).

**1.4 "Pilot cho thấy ép GPT chọn một trong 7 lớp gây lỗi có hệ thống (crushed → long scratch, gán lỗi cho vùng chưa rõ / không lỗi). Nhưng pilot do một người không chuyên, không nhãn chuyên gia → chứng minh rủi ro của thiết kế ép chọn, chưa chứng minh taxonomy Hydro sai hay taxonomy LineVue đúng."**
- Nghĩa: pilot cho biết *cách hỏi GPT* có vấn đề; không cho biết *bộ lớp nào đúng*.
- Đánh giá: **rất chuẩn về phương pháp**. Đây là câu nên đưa nguyên ý vào biên bản T11 và tài liệu bàn giao. 44 / 82 là *độ đồng ý giữa 2 bên đều chưa phải chuẩn*, không phải "GPT đúng 54 %".
- Áp: **nhận** — biên bản T11 ghi đúng giới hạn này; B11 (cho GPT quyền không chọn) là thử trực tiếp "rủi ro ép chọn".

---

## 2. Bảng L1–L6

**L1 — "Domain không nhất thiết là một ngành duy nhất; dây cáp, đường dây, cáp thép khác nhau; thiết bị áp lực nhiều loại tài sản. → Pack chứa thuật ngữ, taxonomy gốc, đơn vị hình học, quy tắc kiểm tra, nguồn tiêu chuẩn; nhiều pack trong một ngành."**
- Nghĩa: chia theo **loại tài sản** (asset), không chia theo ngành to.
- Đánh giá: đúng — ngay trong LineVue đã có ≥ 3 dạng dây (quan sát Andy, V2-mắt). "Đơn vị hình học" là điểm sắc: Hydro đo theo "bề rộng 1 sợi" (K21) — đơn vị này vô nghĩa với lò hơi.
- Áp: **nhận** (B02). Gói `cable` hiện là gói duy nhất; không tạo thêm.

**L2 — "Mã bất biến, không tái dùng ID; cho `deprecated, merged, split, superseded` qua mapping có phiên bản. `other` là trạng thái phân loại, không phải lớp vật lý."**
- Nghĩa: lớp không bao giờ bị xoá hay đổi nghĩa, chỉ được "nghỉ hưu", "gộp", "tách", "thay thế" có ghi lại.
- Đánh giá: đúng và đầy đủ hơn Copilot (chỉ `deprecated`) và Grok (cho đổi nghĩa — sai). 4 trạng thái vòng đời đủ cho mọi thay đổi chuyên gia có thể muốn.
- Áp: **nhận** (B03).

**L3 — "Lớp ngoài profile không mặc nhiên là `other`: có thể là lớp chưa bật, chưa đánh giá, hoặc chưa có trong taxonomy. Profile ghi lớp bật, lớp loại khỏi phạm vi, lớp chưa hỗ trợ, phiên bản, chính sách unknown / out_of_scope."**
- Nghĩa: "không có trong hồ sơ" có 3 lý do khác nhau, phải ghi rõ lý do nào.
- Đánh giá: **sắc** — đây chính là lỗi Grok mắc (bỏ lớp → other). Bản Claude ban đầu cũng gộp ("ngoài hồ sơ → other") — GPT sửa đúng.
- Áp: **nhận** (B04, B05).

**L4 — "Chuyển lớp cũ thành `other` làm mất thông tin nếu ghi đè. Lưu annotation bất biến; tạo lớp nhìn (projection) theo profile bằng mapping có nguồn gốc."**
- Nghĩa: dữ liệu gốc không sửa; "nhãn theo hồ sơ" là một *cách nhìn* tính ra mỗi lần.
- Đánh giá: đúng, 3 / 4 nguồn cùng ý. Thuật ngữ "projection" rõ hơn "bảng chuyển".
- Áp: **nhận** (B08).

**L5 — "Bỏ cách coi `other` là lựa chọn duy nhất: nó trộn lỗi ngoài taxonomy, vùng không lỗi, ảnh không rõ, vùng chưa đánh giá. Tách background / no defect, unknown / uncertain, out_of_scope, unclassified_defect; chỉ train trạng thái có ý nghĩa và nhãn đủ tin."**
- Đánh giá: đúng; trùng Claude / Copilot, đủ hơn (4 + not_assessed).
- Áp: **nhận** (B05, B06).

**L6 — "Tách lõi / adapter đúng, nhưng chia nhóm chống rò, đơn vị lấy mẫu, hình học không chỉ là adapter kỹ thuật — còn là cấu hình / phương pháp đánh giá theo nhiệm vụ. Core: provenance, versioning, annotation schema, workflow, split registry, metric engine; adapter: parser, geometry, sampling, evaluator."**
- Nghĩa: *cơ chế* chia nhóm / chấm nằm ở lõi; *cách chia cụ thể* (theo video, theo cụm vết…) là cấu hình của từng gói.
- Đánh giá: **sắc**. Ở AutoLine, chống rò gold theo "video / cụm vết" (V0, FID-005) là *phương pháp*, không chỉ code nạp dữ liệu; khi sang lò hơi (ảnh tĩnh từng thiết bị) đơn vị nhóm có thể là "thiết bị / lần kiểm tra". Nếu để trong adapter thì mỗi gói tự làm lại phần chống rò — dễ hở.
- Áp: **nhận** — ghi vào SOFTWARE_ARCHITECTURE khi làm ranh giới (B12 đợt 1, phần tài liệu).

---

## 3. Q1 — mô hình 4 thành phần, thuộc tính, đa nhãn

**3.1 "4 thành phần: Taxonomy (phân cấp, ID bất biến, vd `surface_damage → scratch → long_scratch`) · Domain / asset pack · Task profile · Annotation schema (lớp, thuộc tính, severity, trạng thái chắc chắn, quan hệ, geometry)."**
- Nghĩa: thêm "annotation schema" — khuôn của *một nhãn* — thành tầng riêng.
- Đánh giá: đúng về khái niệm; AutoLine **đã có** khuôn nhãn (`classes.validate_annotation`: lớp, mức, bbox, 4 loại bất định D1b — V0). Chỉ cần nói rõ đó là tầng riêng, không phải xây mới. Phần "quan hệ giữa các lỗi" là sớm.
- Áp: **nhận như mô tả kiến trúc**, không thêm việc code ngoài trường `trang_thai` / `da_xet_lop`.

**3.2 "Không ép mọi lỗi vào cây cha–con nếu chúng thuộc các chiều khác nhau: corrosion là cơ chế, pitting là hình thái, severe là mức độ."**
- Nghĩa: "vì sao hỏng", "trông thế nào", "nặng cỡ nào" là 3 câu hỏi khác nhau — đừng nhét chung vào một cây tên lớp.
- Đánh giá: **điểm sắc nhất của cả bài**. Áp vào Hydro: 7 lớp phần lớn là **hình thái** (crushed, long scratch, bent, spaced), riêng "welded" ngầm chứa **cơ chế** (nóng chảy). Mức (light / important) đã tách đúng làm thuộc tính (V0). Hệ quả: lớp ảnh nên = *hình thái nhìn thấy*; cơ chế để chuyên gia gán.
- Áp: **nhận** → đề xuất B16 (§9).

**3.3 "Nên dùng thuộc tính độc lập với class: surface_material, shape, location, continuity, deformation, visible_corrosion, confidence / observability. Nhưng thuộc tính chỉ là bằng chứng quan sát, không tự động trở thành class."** *(Andy trích)*
- Nghĩa: ngoài tên lớp, mỗi vết có thể ghi thêm vài ô mô tả: vật liệu bề mặt, hình dạng, vị trí, liền / đứt quãng, có biến dạng không, có thấy gỉ không, nhìn rõ không.
- Đánh giá — **có giá trị nhưng phải đặt đúng chỗ**:
  - *Lợi:* khi chuyên gia bên nhận muốn **tách một lớp** (vd crushed → crushed_light_dent / crushed_flattened) thì thuộc tính đã ghi giúp tách lại nhãn cũ không phải vẽ lại; tìm kiếm chéo ngành ("mọi vết có biến dạng") được.
  - *Rủi ro đã có bằng chứng:* AutoLine đã thử **gọi tên bằng thuộc tính** (engine G5, 12 thuộc tính) → **thua GPT chọn thẳng 0,25 vs 0,58** trên 236 vết Hydro (V0, EXP-017). GPT tự chặn đúng rủi ro này bằng câu "thuộc tính không tự trở thành class".
  - *Chi phí:* 1 người vẽ; mỗi thuộc tính thêm = thêm thời gian / box. Pilot đo được ~ giây / ảnh (V0, CVAT) — chưa đo khi có thuộc tính.
  - *Danh sách cụ thể:* trộn chung (`visible_corrosion` chỉ có nghĩa với kim loại; `continuity` hợp dây cáp). Danh sách thuộc tính phải **thuộc gói tài sản**, không phổ quát — chính GPT nói vậy ở Q6 ("12 thuộc tính dây cáp giữ ở Cable pack").
  - `confidence / observability` — AutoLine **đã có** (`uncertain` + mã lý do D1b, V0).
- Áp: **nhận ở dạng tuỳ chọn**: khuôn nhãn cho phép gói khai báo danh sách thuộc tính; gói `cable` hiện để trống (hoặc chỉ `muc` + bất định đã có). Không bắt người vẽ điền; không dùng thuộc tính để gọi tên → đề xuất B15 (§9).

**3.4 "Đa nhãn: cho nhiều vết chồng nhau trong ảnh; chỉ cho nhiều lớp trên cùng một vết khi chuyên gia quy định. Severity là trường riêng."**
- Đánh giá: đúng, và AutoLine đã làm vậy (box chồng được, mức là thuộc tính — V0). Luật B2 FID-007 ("2 box nếu vùng tách được") khớp.
- Áp: **giữ hiện trạng**, không việc mới.

**3.5 "Một người không cần ontology engine; YAML / JSON có schema, ID, cha–con tuỳ chọn, mapping, validator là đủ cho V0."**
- Áp: **nhận** (B14 không làm ontology engine).

---

## 4. Q2 — `other` khi train / chấm

**4.1 Bảng 4 trạng thái** (background / no_defect · uncertain · out_of_scope · other_defect) **+ "other luôn có trong giao diện, nhưng là kết quả định tuyến / abstention, không phải nhãn lỗi đồng nhất."**
- Nghĩa: nút "other" trên giao diện vẫn có (đúng ý Andy), nhưng bấm vào thì phải chọn *vì sao* — để hệ biết xử lý thế nào.
- Đánh giá: **dung hoà đúng** giữa nguyên tắc Andy (#558 "bao giờ cũng có other") và yêu cầu kỹ thuật (không trộn nghĩa).
- Áp: **nhận** (B05).

**4.2 Metric:** P / R chỉ trên lớp có nhãn chuẩn · background tính FP · uncertain báo coverage + selective accuracy · out_of_scope / other_defect báo tỉ lệ định tuyến · "Chấm other như một class làm metric mất ý nghĩa."
- Đánh giá: đúng. "Selective accuracy" (độ đúng trên phần dám trả lời) là thước đúng cho GPT khi được phép không chọn (B11).
- Áp: **nhận** (B07) + thêm "selective accuracy" vào phép đo B11.

---

## 5. Q3 — ngành kiểm định

**5.1 "Không có một taxonomy hình ảnh duy nhất dùng chung cho điện, đường ống, nồi hơi, thiết bị áp lực. Tài liệu ngành tổ chức theo tài sản, cơ chế hư hỏng, hình thái, phương pháp kiểm tra, tiêu chí chấp nhận / sửa."** *(Andy trích)*
- Nghĩa: không có "bộ lớp chung" để chép; mỗi loại tài sản một kiểu; và tài liệu ngành viết cho *quyết định sửa chữa*, không viết cho *gán nhãn ảnh*.
- Đánh giá: đúng, 4 / 4 nguồn cùng ý (Claude, Copilot, Grok đều nói không có taxonomy chung). Đây là **lý do thiết kế phải linh động** — đồng thời là lý do **không thể tự làm bộ lớp cho ngành khác**: phải có chuyên gia dịch "tiêu chí sửa chữa" thành "lớp nhìn thấy trên ảnh".
- Áp: **nhận** — câu này nên vào tài liệu bàn giao.

**5.2 Bảng nguồn:** CIGRE TB 708 (sửa dây dẫn, 2017) · CIGRE ELECTRA 2023 (nick, scratch, dent, smashed vs gouged / broken; discoloration sau vận chuyển biển có thể không ảnh hưởng) · PG&E job aid (broken / damaged, burnt, corroded, loose, frayed, bird-caging) · API 570 / RP 574 · API RP 571 · NBIC Part 2 · ASM / EPRI ống nồi hơi · ISO 6520-1.
- Đánh giá: phong phú nhất trong 4 nguồn; **Claude chưa kiểm** (V3; ký hiệu "eCIGRE+1", "API+2" là dấu trích dẫn web bị dính khi dán). Hai liên hệ **đáng chú ý với dữ liệu AutoLine** (giả thuyết, chưa kiểm):
  - CIGRE tách nhóm *hư hỏng bề mặt* (nick, scratch, dent, smashed) khỏi *gouged / broken*. Dự án trước (V2, K8) GPT tự đặt tên **"gouge" cho 17 vết crushed + 10 vết long scratch**; pilot hôm nay (V0) GPT gọi **25 / 33 crushed thành long scratch**. → Có thể crushed ↔ long scratch là **ranh giới khó cả với ngành**, gợi ý một lớp cha "hư hỏng bề mặt" (đúng ví dụ `surface_damage → scratch` của GPT). Chỉ là câu hỏi cho chuyên gia.
  - "Discoloration không nhất thiết là lỗi" — khớp quyết định cũ không vẽ đổi màu (QĐ 18) và ý `not_defect` cho chấm đen.
  - PG&E "bird-caging" (sợi bung ra như lồng chim) — có thể gần "spaced strand" Hydro (V3).
- Áp: **chuyển thành danh sách hỏi chuyên gia bên nhận**; không chép thành lớp (B14).

**5.3 "Thiết kế taxonomy theo các chiều kết hợp: asset / component → damage mechanism → morphology / indication → severity / extent → disposition. Không sao chép danh sách API / CIGRE / NBIC thành class ảnh khi chưa xác định mục tiêu ảnh và quy tắc annotation."**
- Nghĩa: 5 câu hỏi cho mỗi vết: *ở bộ phận nào · vì sao hỏng · trông thế nào · nặng cỡ nào · xử lý gì*. Ảnh chỉ trả lời chắc được câu 3 (và phần nào câu 4).
- Đánh giá: **khung rất tốt cho bàn giao**. Với AutoLine: lớp = *trông thế nào*; mức = *nặng cỡ nào*; còn *vì sao* và *xử lý gì* để trường tuỳ chọn cho chuyên gia — không bắt model đoán.
- Áp: **nhận** → B16 (§9).

---

## 6. Q4 — đổi profile giữa chừng

Bảng 7 dòng (nhãn cũ · model cũ · gold · số đo cũ · thêm class → `not_assessed_for_new_class` · bỏ class → `out_of_scope`, không xoá lịch sử · gộp / tách → mapping có phiên bản; một-nhiều không suy được → adjudicate / unresolved) + ví dụ "`hydro.crushed` không biến mất khi profile LineVue không bật" + 4 luật so metric (theo từng profile; chỉ phần lớp ánh xạ tương đương; split không tái dùng F1 cũ; **"không gọi profile mới là cải thiện chỉ vì nó có ít class hơn"**).
- Đánh giá: đầy đủ nhất trong 4 nguồn. Câu cuối **sắc**: bớt lớp (vd gộp crushed + long scratch) gần như chắc chắn làm F1 tăng — đó không phải tiến bộ của model.
- Áp: **nhận toàn bộ** (B08, B09, B10). Câu "không gọi là cải thiện" đã vào B10.

---

## 7. Q5 — profile theo loại dây

**"Đồng ý cần tách profile theo loại dây, nhưng dữ liệu chưa đủ để định nghĩa chính thức. 4 lý do: 25 ảnh 1 người chưa adjudicate · crushed → long scratch có thể do định nghĩa / hình thái / prompt / khả năng nhận diện · không thấy broken / bent / spaced ≠ không tồn tại · nhiều loại dây gộp một profile → phân phối khác nhau."** *(Andy trích)* + đề xuất `hydro7` + 3 profile `*_exploratory` (bản rộng / sợi tròn / dây mảnh) + "không xoá 7 lớp Hydro khỏi danh mục LineVue chỉ dựa trên 25 ảnh".
- Đánh giá: 4 lý do đều đúng và đều có trong dữ kiện. Lý do 2 liệt kê đủ 4 nguyên nhân có thể — đúng tinh thần "không đoán mò" của Andy (#556).
- Điểm **không nhận nguyên văn**: tạo **3** profile thăm dò theo loại dây là đi vào chi tiết Andy đã dặn tránh (#556) và dựa trên phân loại video chưa kiểm. → chỉ **1** `linevue_exploratory` khi cần thử prompt / giao diện (B13).

---

## 8. Q6, Q7, rủi ro, chỗ không chắc, kiến trúc đề xuất

**Q6 bảng 12 thành phần** — khớp tra code của Claude (V0: `N_LOP = 7`, danh sách cấm, `data.py` / `normalize.py` / `score.py` gắn Hydro). Hai ý mới **nhận**: (a) "12 thuộc tính dây cáp giữ ở Cable pack, không thành bộ thuộc tính phổ quát" (đóng băng G5 ở gói `cable`); (b) "**kiểm tra model cũ không chạy nhầm với profile mới**" → validator so sha hồ sơ trong manifest model (B10).
**"2–3 giờ quá lạc quan nếu bao gồm toàn bộ"** — **đúng**; ước của Claude chỉ đúng cho đợt 1 → đã chia 2 đợt (B12).
**Thứ tự 6 bước** (schema → validator + migration + test bất biến → CVAT / prompt → thử exploratory → kiểm model cũ → mới sửa detector / evaluator) — **nhận**, khớp B12.

**Q7 7 điều không làm** — đều đúng; hai câu **nên vào tài liệu bàn giao nguyên ý**: "Không coi 25 ảnh LineVue là gold hoặc bằng chứng phân phối" · "**Không tuyên bố AutoLine đã hỗ trợ ngành mới chỉ vì có thể thêm class vào YAML** — còn phải có domain adapter, quy tắc annotation, bộ đánh giá" (đề xuất B17, §9).

**Rủi ro 3** "tạo class theo dữ liệu nhỏ, không chuyên gia → overfit một loại dây / nhãn người không chuyên" — đúng; đúng việc T11 đang làm (25 ảnh) → B13 exploratory.

**Chỗ không chắc** — trung thực, gồm cả "44 / 82 không dùng để đánh giá độ chính xác GPT hay người vẽ" (đúng, xem 1.4).

**Kiến trúc đề xuất + 5 quyết định khuyên duyệt** (duyệt nguyên tắc linh động giữ Hydro · thêm trạng thái ngoài lớp, không train `other` một lớp · cho profile LineVue exploratory · chưa duyệt taxonomy lò hơi · **"yêu cầu Claude lập bảng migration và test tương thích trước khi đổi code"**) + câu chốt **"biến 7 lớp Hydro thành một taxonomy / profile có phiên bản trong hệ thống linh động hơn, chứ không vứt bỏ chuẩn dữ liệu đã xây dựng"** *(Andy trích)*.
- Đánh giá: 5 quyết định khớp B01–B14 gần như từng dòng. Câu chốt là cách nói đúng nhất cho QĐ sắp ghi: **không phải "bỏ 7 lớp Hydro" mà "đặt 7 lớp Hydro vào khung linh động"**.
- Áp: **nhận** — câu chốt dùng làm câu chính của QĐ; "bảng migration + test tương thích trước khi đổi code" thành bước đầu đợt 1.

---

## 9. Điểm yếu của GPT (để cân bằng)
1. **Nguồn chưa kiểm:** nhiều nguồn web, Claude không mở được; năm / số hiệu có thể sai. Dùng làm danh sách hỏi, không làm căn cứ.
2. **Hơi nặng cho 1 người:** 4 thành phần + 5 chiều + thuộc tính + quan hệ — nếu làm hết ngay sẽ trái chính khuyến nghị "YAML + validator là đủ" của GPT. Phải chọn phần tối thiểu (B12 đợt 1).
3. **3 profile thăm dò theo loại dây** — đi vào chi tiết Andy dặn tránh.
4. **Thuộc tính độc lập:** không nhắc AutoLine đã thử gọi tên bằng thuộc tính và thua (G5 0,25 vs 0,58, V0) — dù GPT có chặn "thuộc tính không tự thành class".

## 10. Đề xuất bổ sung vào bảng chốt CONS-034 (chờ Andy)
| Mã | Nội dung | Từ GPT |
|---|---|---|
| B15 | **Thuộc tính quan sát = tuỳ chọn theo gói.** Khuôn nhãn cho phép gói khai báo danh sách thuộc tính (vd hình dạng, liền / đứt, biến dạng); gói `cable` hiện không bắt điền; **không dùng thuộc tính để gọi tên lớp** (bằng chứng G5 thua, V0). | 1.3, 3.3 |
| B16 | **Lớp ảnh = hình thái nhìn thấy.** Mức = nặng cỡ nào (đã có). *Bộ phận · cơ chế hư hỏng · xử lý / sửa chữa* là trường tuỳ chọn do chuyên gia gán, model không đoán. | 3.2, 5.3 |
| B17 | **Tài liệu bàn giao ghi rõ giới hạn:** không có taxonomy ảnh chung giữa các ngành · 25 ảnh pilot không phải gold / phân phối · thêm lớp vào YAML ≠ hỗ trợ ngành mới (cần adapter, luật vẽ, bộ đánh giá) · bớt lớp làm F1 tăng không phải tiến bộ. | 5.1, Q7, Q4 |
| (B12) | Bước đầu đợt 1 = **bảng migration + test tương thích** trước khi đổi code; thêm kiểm "model không chạy với hồ sơ không tương thích". | Q6, khuyến nghị cuối |
| (B11) | Đo thêm **selective accuracy** khi GPT được phép không chọn. | 4.2 |
