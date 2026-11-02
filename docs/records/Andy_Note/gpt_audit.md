# AUTOLINE — LỆNH TỔNG KIỂM TOÁN DỰ ÁN, KIẾN TRÚC VÀ TOÀN BỘ THÍ NGHIỆM

**Mã yêu cầu:** ALN-AUDIT-001  
**Loại:** Comprehensive Project, Architecture & Experiment Audit  
**Đối tượng thực hiện:** Claude  
**Người yêu cầu:** Project Owner  
**Trạng thái:** Yêu cầu kiểm toán — chưa cho phép thay đổi kiến trúc hoặc chạy thí nghiệm mới  
**Phạm vi:** Toàn bộ AutoLine từ khi bắt đầu dự án đến thời điểm thực hiện kiểm toán

---

# 1. MỆNH LỆNH VÀ MỤC ĐÍCH

Tôi yêu cầu Claude thực hiện một cuộc **tổng kiểm toán toàn diện AutoLine từ đầu đến hiện tại**.

Đây không phải yêu cầu review riêng EXP-018, không phải yêu cầu tiếp tục sửa code, và cũng không phải yêu cầu bảo vệ những quyết định kiến trúc đã được đưa ra trước đây.

Tôi nhận thấy quá trình phát triển AutoLine gần đây có dấu hiệu lệch khỏi đề bài ban đầu. Các thí nghiệm, mô hình, dữ liệu, quyết định và tài liệu được phát triển qua nhiều vòng, nhưng chưa có một lần đánh giá tổng thể để xác nhận:

1. Chúng ta có còn giải đúng bài toán ban đầu không?
2. Các thí nghiệm đã thực sự kiểm tra đúng giả thuyết nghiên cứu chưa?
3. Kết quả nào đáng tin cậy, kết quả nào bị ảnh hưởng bởi dữ liệu, nhãn, phương pháp đo hoặc thiết kế thí nghiệm?
4. Kiến trúc hiện tại có còn phù hợp với yêu cầu ban đầu của James không?
5. Có quyết định nào sai, thiếu, mâu thuẫn hoặc đã lỗi thời cần sửa?
6. Những gì cần giữ, loại bỏ, thiết kế lại hoặc thử nghiệm lại?
7. Trước khi chạy thí nghiệm tiếp theo, cần hiệu chỉnh toàn bộ hướng nghiên cứu như thế nào?

**Claude phải thực hiện kiểm toán độc lập, không được mặc định kiến trúc, roadmap, experiment hoặc quyết định gần đây là đúng chỉ vì chúng đã được phê duyệt trước đó.**

Mục tiêu cuối cùng là đưa AutoLine trở lại đúng bài toán, có bằng chứng kỹ thuật rõ ràng và một kế hoạch nghiên cứu có thứ tự hợp lý.

---

# 2. PHẢI QUAY LẠI ĐỀ BÀI GỐC

Đây là phần quan trọng nhất. Claude phải đọc tài liệu gốc và xác minh, không chỉ dựa vào mô tả trong yêu cầu này.

## 2.1. Bài toán sản phẩm

AutoLine được xây dựng để tạo một hệ thống AI hỗ trợ con người gán nhãn ảnh lỗi cáp điện cao thế.

Mục tiêu không đơn thuần là tạo một model phát hiện lỗi có recall cao.

Mục tiêu là:

- AI tự động đề xuất vị trí lỗi.
- AI hỗ trợ nhận diện lớp lỗi.
- AI hỗ trợ tạo geometry, mask hoặc OBB khi phù hợp.
- Con người kiểm tra, sửa, xác nhận và hoàn thiện nhãn.
- Giảm thời gian và thao tác gán nhãn so với làm thủ công.
- Các nhãn đã được con người xác nhận có thể dùng để huấn luyện model.
- Model được cải thiện qua các vòng gán nhãn tiếp theo.
- Gold data độc lập được giữ nguyên để đánh giá, không đưa vào training.

Phải đánh giá đồng thời hai khía cạnh:

**Khía cạnh nghiên cứu:** VLM zero-shot có thể thực hiện cold-start annotation đến mức nào?

**Khía cạnh sản phẩm:** Toàn bộ quy trình AI-assisted annotation có giảm công sức con người mà vẫn giữ chất lượng nhãn hay không?

Không được đánh đồng hai câu hỏi này.

## 2.2. Yêu cầu kiến trúc ban đầu theo James

Claude phải truy xuất tài liệu James, đặc biệt các slide, sơ đồ, yêu cầu J01–J21 và các tài liệu liên quan.

Theo định hướng đã trao đổi, kiến trúc ban đầu có các thành phần:

**Cold start:**

VLM + prompt/anchor  
→ tìm vùng lỗi và đề xuất lớp  
→ SAM hỗ trợ tạo mask/geometry  
→ con người kiểm tra, sửa và xác nhận  
→ đánh giá chất lượng và điều kiện sử dụng.

**Labeling loop:**

AI tạo annotation draft  
→ người duyệt trong CVAT  
→ nhãn được xác nhận  
→ huấn luyện model  
→ model tạo đề xuất cho batch tiếp theo  
→ con người tiếp tục kiểm duyệt  
→ chỉ giữ model mới khi kết quả được kiểm chứng.

Claude phải xác minh lại từng thành phần với tài liệu nguồn. Nếu cách mô tả trên khác tài liệu gốc, hãy chỉ ra sự khác biệt và dùng tài liệu có thẩm quyền cao hơn.

## 2.3. Yêu cầu zero-shot

Đây là yêu cầu không được bỏ qua.

Lịch sử dự án:

- RF-DETR đã từng được train trên Hydro và đạt recall khoảng 80%, nhưng đó là supervised learning, không phải zero-shot.
- GPT và Qwen từng được thử trên LineVue, kết quả recall khoảng 0,4% theo báo cáo trước đây.
- Kết hợp thêm RF-DETR cho kết quả khoảng 0,55%.
- Nhưng nhãn LineVue tự vẽ có nhiều lỗi, đặc biệt các nhãn `mold` và `elongated`, nên không thể xem kết quả đó là bằng chứng đáng tin cậy về năng lực zero-shot.
- Theo yêu cầu của James, dự án quay lại Hydro làm dataset chính và sử dụng gold labels của chuyên gia.
- Mục tiêu là thử nghiệm VLM zero-shot với prompt và anchor.

**Zero-shot là yêu cầu nghiên cứu cốt lõi cần được kiểm chứng, không phải một lựa chọn có thể tự ý bỏ qua khi chuyển sang detector-first.**

GPT và Qwen chỉ là các ứng viên. Claude có thể đề xuất VLM khác nếu có lý do kỹ thuật, nhưng phải giữ nguyên giao thức so sánh và yêu cầu zero-shot.

Cần phân biệt rõ:

- Zero-shot không fine-tune, không train trên dữ liệu đánh giá.
- Prompt-only.
- Prompt có class definitions.
- Prompt có visual anchors.
- Anchor-assisted hoặc in-context few-shot nếu dùng ảnh ví dụ có nhãn.

Không được gọi tất cả các nhánh trên là zero-shot thuần túy nếu cách sử dụng anchor thực chất là in-context few-shot.

---

# 3. KIỂM KÊ TOÀN BỘ DỰ ÁN TỪ ĐẦU ĐẾN HIỆN TẠI

Không được chỉ kiểm tra các tài liệu mới nhất.

Claude phải truy xuất toàn bộ tài liệu và bằng chứng trong workspace/repository mà Claude có quyền truy cập.

## 3.1. Tài liệu yêu cầu và quyết định

Kiểm tra:

- Tài liệu yêu cầu ban đầu của James.
- Các slide, flowchart, architecture diagram.
- J01–J21 và các quyết định QD.
- CONS-028 và các bản sửa đổi.
- CONS-033, CONS-036, CONS-037, CONS-038 và các tài liệu liên quan nếu tồn tại.
- SRS, FID, REF, EXP, RPT.
- Backlog và các quyết định phê duyệt.
- Các tài liệu thay thế, hủy bỏ hoặc supersede phiên bản cũ.

Lập bảng:

| ID | Phiên bản | Mục tiêu | Quyết định chính | Trạng thái | Tài liệu thay thế | Vấn đề phát hiện |
|---|---|---|---|---|---|---|

Phải xác định rõ:

- Đã phê duyệt chính thức.
- Đang draft.
- Chỉ là đề xuất.
- Đã bị thay thế.
- Mâu thuẫn giữa tài liệu.
- Quyết định chưa có bằng chứng thực hiện.
- Quyết định đã được thực hiện nhưng chưa cập nhật trạng thái.

Không được tự suy diễn một quyết định đã được phê duyệt chỉ vì một tài liệu khác ghi rằng nó đã được phê duyệt.

## 3.2. Kiểm kê toàn bộ thí nghiệm

Tạo danh mục tất cả EXP từ đầu dự án đến hiện tại.

Không được chỉ liệt kê các EXP mới hoặc các EXP được nhắc trong CONS-028.

Bao gồm tất cả thí nghiệm về:

- GPT/VLM.
- Qwen và local VLM.
- Zero-shot region finding.
- Class identification.
- Prompt engineering.
- Class definitions.
- Visual anchors.
- Attributes và rule-based classification.
- RF-DETR.
- DINOv2.
- SAM/SAM 3.
- Mask generation.
- OBB và geometry.
- Crop, strip, tiling, zoom.
- Image preprocessing.
- Cable mask.
- Domain adaptation.
- Hydro → LineVue transfer.
- Human annotation.
- CVAT.
- Active learning.
- Training loop.
- Benchmark thời gian và chất lượng.

Với từng experiment, phải ghi:

| Trường | Nội dung cần kiểm tra |
|---|---|
| Experiment ID/version | Mã và phiên bản |
| Hypothesis | Giả thuyết được kiểm tra |
| Objective | Mục tiêu thực tế |
| Dataset | Dataset và phiên bản |
| Reference labels | Nhãn nào, ai tạo |
| Model | Model/version/checkpoint |
| Training status | Zero-shot, few-shot, supervised hay fine-tuned |
| Prompt | Nội dung và phiên bản |
| Anchors | Nguồn, số lượng, cách chọn |
| Split | Cách chia train/valid/test |
| Leakage | Có nguy cơ rò rỉ hay không |
| Metrics | Công thức và đơn vị |
| Results | Kết quả thực tế |
| Limitations | Giới hạn |
| Conclusion | Kết luận có được dữ liệu hỗ trợ không |
| Decision | Quyết định được đưa ra sau experiment |
| Reproducibility | Có thể chạy lại và tái tạo kết quả không |

Phải phân biệt kết quả đo được với nhận định của người thực hiện.

## 3.3. Không được bỏ qua thí nghiệm thất bại

Đây là yêu cầu bắt buộc.

Không được chỉ chọn những experiment có kết quả tốt để đưa vào báo cáo.

Các thí nghiệm thất bại, kết quả thấp, bị dừng, bị thay đổi phương pháp hoặc không đủ dữ liệu phải được giữ lại.

Đặc biệt kiểm tra:

- GPT/Qwen tìm vùng trên LineVue.
- GPT/Qwen phân lớp.
- RF-DETR Hydro supervised.
- DINOv2.
- M1/M2 và G5.
- Crop/zoom/strip.
- SAM 3.
- Cable mask và normalization.
- Các thử nghiệm với nhãn LineVue cũ.
- Các thử nghiệm có nguy cơ dùng sai taxonomy hoặc nhãn không đáng tin.

Với mỗi thí nghiệm, phải trả lời:

1. Thất bại vì model không đủ năng lực?
2. Hay do dữ liệu không phù hợp?
3. Hay do nhãn tham chiếu sai?
4. Hay do prompt chưa đúng?
5. Hay do cách crop/preprocessing?
6. Hay do metric hoặc matching?
7. Hay do thiết kế thí nghiệm?
8. Hay do giả thuyết ban đầu không đúng?

Không được kết luận model thất bại nếu chưa phân tích nguyên nhân.

Ngược lại, không được cứu một thí nghiệm thất bại bằng cách giải thích tùy ý khi không có bằng chứng.

---

# 4. ĐÁNH GIÁ LẠI TOÀN BỘ KIẾN TRÚC

Claude phải dựng lại kiến trúc AutoLine thực tế hiện nay từ code, tài liệu và luồng dữ liệu.

Sau đó đối chiếu với kiến trúc ban đầu.

## 4.1. VLM — Cold-start engine

Kiểm tra:

- VLM có thực sự tìm được vị trí lỗi không?
- Khả năng tìm vùng có được tách khỏi khả năng phân lớp không?
- GPT/Qwen đã được thử trên Hydro expert gold chưa?
- Prompt có định nghĩa rõ Hydro7 không?
- Visual anchor có cải thiện kết quả thực tế không?
- Anchor có được lấy đúng từ fold train không?
- Có leakage từ gold hoặc test vào prompt/anchor không?
- Có thể dùng VLM khác không?
- VLM có trả về uncertainty/abstention khi không đủ bằng chứng không?
- Model có trả về box và tọa độ đúng trong ảnh gốc không?

Phải đánh giá ba tầng:

A. Region finding.

B. Class identification trên vùng đã biết.

C. End-to-end region finding + classification.

Không gộp ba kết quả thành một con số.

## 4.2. Prompt và visual anchor

Phải rà soát:

- Class cards.
- Definitions.
- Positive/negative features.
- Confusable classes.
- Visual examples.
- Prompt templates.
- Prompt versions.
- Anchor selection.
- Anchor count.
- Anchor diversity.
- Anchor provenance.

Đặc biệt kiểm tra giả thuyết:

**Prompt + anchor có thực sự giúp VLM nhận diện Hydro7 tốt hơn không?**

Không được mặc định anchor hữu ích chỉ vì thiết kế ban đầu có anchor.

Phải đề xuất thí nghiệm so sánh trên cùng một tập dữ liệu:

- Prompt cơ bản.
- Prompt có định nghĩa 7 lớp.
- Prompt + anchor.
- Prompt + anchor + quy tắc phân biệt lớp, nếu có căn cứ.

Phải tách zero-shot thuần túy khỏi anchor-assisted in-context few-shot.

## 4.3. SAM 3 và geometry

Đánh giá:

- SAM được dùng ở bước nào?
- SAM có cần VLM cung cấp box/point trước không?
- Mask có chính xác hơn box hay không?
- SAM có thực sự giảm thời gian chỉnh geometry?
- Có cải thiện OBB hoặc polygon không?
- SAM thất bại ở defect nhỏ, mảnh hoặc sát strand như thế nào?
- Có nên chạy SAM trên mọi proposal hay chỉ những proposal đủ điều kiện?
- Chi phí và latency có phù hợp với GPU thực tế không?

Không được coi mIoU cao là bằng chứng rằng SAM giúp giảm công sức gán nhãn.

Cần đánh giá giá trị SAM trong workflow, không chỉ giá trị segmentation độc lập.

## 4.4. Human review và CVAT

Kiểm tra toàn bộ quy trình:

- AI tạo draft.
- Người duyệt nhìn thấy gì?
- Người duyệt có bị ảnh hưởng bởi đề xuất AI không?
- Có thể thêm defect bị model bỏ sót không?
- Có thể sửa box, mask, OBB và class không?
- Có uncertainty không?
- Có provenance cho từng thao tác không?
- Có lưu ai tạo, ai sửa, ai xác nhận không?
- Có ngăn nhãn chưa review đi vào training không?

Phải kiểm tra thực tế code, schema, CVAT export/import, validator và các round-trip.

Không được kết luận CVAT workflow hoàn chỉnh chỉ vì đã có schema hoặc tài liệu thiết kế.

## 4.5. RF-DETR và supervised training

RF-DETR phải được đánh giá đúng vai trò.

Kiểm tra:

- Vì sao model này được chọn?
- Kết quả Hydro supervised 80% recall được đo trên split nào?
- Có leakage hoặc ảnh gần trùng giữa train/valid không?
- Kết quả theo từng lớp ra sao?
- Có lớp nào không học được?
- Có phù hợp làm model giai đoạn sau khi đã có nhãn được xác nhận không?
- Có nên giữ làm baseline supervised không?

Không được dùng RF-DETR supervised thay thế yêu cầu zero-shot.

Nếu RF-DETR có vai trò trong labeling loop, phải mô tả chính xác thời điểm model được huấn luyện và nguồn nhãn được phép dùng.

## 4.6. Labeling loop

Phải kiểm tra vòng lặp đã được xây dựng đến đâu:

1. VLM/SAM tạo draft.
2. Human review.
3. Nhãn được xác nhận.
4. Dataset/version được cập nhật.
5. Model được train.
6. Model mới được đánh giá trên gold.
7. Chỉ khi đạt tiêu chí mới được sử dụng.

Nếu chưa có bước nào hoạt động thực tế, phải ghi rõ NOT_IMPLEMENTED hoặc NOT_VERIFIED.

Không được mô tả một quy trình trong tài liệu như thể nó đã hoạt động trong phần mềm.

---

# 5. AUDIT DỮ LIỆU, TAXONOMY VÀ GOLD

## 5.1. Hydro

Kiểm tra:

- 4.798 frame.
- 3.864 expert boxes.
- 193 defect groups.
- 5-fold grouped split.
- Buffer giữa các frame gần nhau.
- 7 lớp Hydro.
- Severity.
- Expert gold.
- Anchor provenance.
- Các trường hợp co-occurrence.
- Những nhóm lỗi ít mẫu.

Xác minh số liệu từ manifest và code, không chỉ lấy từ báo cáo.

## 5.2. Hydro7

Bảy lớp phải được giữ đúng taxonomy:

- `broken strand`
- `welded strand`
- `bent strand`
- `long scratch`
- `crushed`
- `spaced strand`
- `deposit`

Không tự ý thêm `other` vào Hydro7.

Phải kiểm tra class definitions có đủ rõ để một VLM hoặc người gán nhãn mới phân biệt được hay chưa.

Đặc biệt:

- bent strand ↔ spaced strand.
- crushed ↔ broken strand.
- deposit ↔ welded strand.
- long scratch ↔ crushed.

Nếu chưa có tiêu chí phân biệt được chuyên gia xác nhận, phải ghi UNRESOLVED hoặc UNCERTAIN. Không tự tạo luật rồi trình bày như tiêu chuẩn Hydro.

## 5.3. LineVue

Phân biệt:

- Nhãn cũ LineVue.
- Các box Andy tự vẽ.
- Pilot T11.
- Các ảnh khách hàng.
- Gold holdout `_09`, `_14`.
- Dữ liệu chưa gán nhãn.

Không được trộn các nhóm này thành một ground truth.

Đặc biệt kiểm tra ảnh hưởng của `mold` và `elongated` trong các thử nghiệm trước.

Không được coi 25 ảnh pilot là expert gold.

## 5.4. Gold isolation

Xác minh bằng code, manifest và log:

- Gold không train.
- Gold không làm anchor.
- Gold không điều chỉnh prompt.
- Gold không chọn threshold.
- Gold không chọn checkpoint.
- Gold không được xem trước rồi điều chỉnh phương pháp.
- Fold test không bị dùng để tạo class cards hoặc quy tắc.

Nếu phát hiện vi phạm, ghi rõ phạm vi ảnh hưởng đến kết quả.

---

# 6. KIỂM TOÁN PHƯƠNG PHÁP ĐÁNH GIÁ

Không được chỉ xem F1 hoặc recall.

Phải tách:

**A. Detection**

- Recall.
- Precision.
- AP50.
- AP50:95 nếu phù hợp.
- IoU.
- Small-defect recall.
- False proposals per image.
- Defect-group level evaluation.

**B. Classification**

- Per-class precision/recall/F1.
- Macro-F1.
- Confusion matrix.
- Class support.
- Coverage.
- Selective accuracy.
- Uncertain rate.

**C. Geometry**

- Box IoU.
- Mask IoU/Dice.
- OBB IoU.
- Angle error.
- Human correction rate.

**D. Workflow**

- Minutes per image.
- Minutes per defect.
- Box kept/deleted/added.
- Class changed.
- Geometry corrected.
- Uncertain.
- API cost.
- Model latency.
- Reviewer workload.

**E. Statistical validity**

- Independent defect groups.
- Video-level split.
- Cluster bootstrap confidence interval.
- Class support.
- Repeated runs.
- Paired comparison.
- Practical effect threshold.

Phải xác định những con số cũ có thể so sánh được với nhau và những con số không thể so sánh.

Ví dụ: recall của RF-DETR Hydro supervised không thể so sánh trực tiếp với zero-shot GPT trên LineVue nếu khác dataset, nhãn tham chiếu, split và cách matching.

---

# 7. KIỂM TRA CÁC QUYẾT ĐỊNH CÓ THỂ ĐÃ LÀM LỆCH HƯỚNG

Claude phải chủ động tìm và phản biện ít nhất các vấn đề sau:

1. Vì sao zero-shot là mục tiêu ban đầu nhưng roadmap gần đây lại đưa RF-DETR supervised lên trước?
2. Có phải dự án đã nhầm kết quả detector supervised với bằng chứng cold-start?
3. Có phải kết quả LineVue dùng nhãn không đáng tin đã làm thay đổi hướng nghiên cứu?
4. Có phải prompt/anchor chưa được thử nghiệm đầy đủ nhưng đã chuyển sang kiến trúc khác?
5. Có phải G5/M2 được phát triển quá sâu khi chưa chứng minh giả thuyết?
6. Có phải SAM được đánh giá theo segmentation score nhưng chưa chứng minh giá trị annotation workflow?
7. Có phải các phép đo workflow chưa đủ để chứng minh giảm giờ công?
8. Có phải taxonomy và class cards chưa đủ cơ sở chuyên gia?
9. Có phải các experiment được thiết kế riêng lẻ nhưng không có một chuỗi bằng chứng dẫn tới quyết định kiến trúc?
10. Có phải tài liệu đã ghi trạng thái APPROVED khi bằng chứng hoặc quyết định gốc chưa hỗ trợ?
11. Có phải code thực tế khác với sơ đồ kiến trúc hoặc tài liệu?
12. Có phải EXP-018 đang giải một bài toán phụ nhưng được trình bày như bước tiến chính của AutoLine?

Không được trả lời chung chung. Mỗi vấn đề phải có bằng chứng, file, section, dòng hoặc code reference.

Claude phải nêu cả những điểm mà người yêu cầu có thể đang hiểu sai. Đây là kiểm toán độc lập, không phải nhiệm vụ đồng ý với chủ dự án.

---

# 8. ĐÁNH GIÁ EXP-018 TRONG BỐI CẢNH TOÀN DỰ ÁN

EXP-018 chỉ là một thử nghiệm Stage 0.

Không được dùng EXP-018 để tự ý đổi mục tiêu nghiên cứu.

Claude phải trả lời:

1. EXP-018 có đúng vị trí trong roadmap không?
2. RF-DETR Hydro supervised có phải bước cần thiết trước zero-shot không?
3. Nếu không, lý do nào khiến nó được xếp trước?
4. Kết quả EXP-018 có giá trị gì cho kiến trúc AutoLine?
5. Nó có kiểm tra được cold-start VLM không?
6. Nó có kiểm tra prompt/anchor không?
7. Nó có kiểm tra SAM không?
8. Nó có kiểm tra workflow không?
9. Nó có nên tiếp tục, hoãn, thu hẹp hoặc chuyển thành baseline phụ?
10. Có cần sửa CONS-028, QĐ 88, F28 hoặc các tài liệu liên quan không?

Phải phân biệt:

- EXP-018 là một experiment kỹ thuật hợp lệ.
- EXP-018 là experiment cần thiết.
- EXP-018 là experiment đại diện cho đề bài AutoLine.

Ba nhận định này không đồng nghĩa.

**Không chạy B3, không sửa dataset, không sửa code và không thay đổi kiến trúc trong quá trình kiểm toán này.**

---

# 9. ĐỀ XUẤT KIẾN TRÚC ĐÚNG HƯỚNG

Sau khi audit bằng chứng, Claude phải đề xuất lại kiến trúc AutoLine.

Không được chỉ vẽ lại kiến trúc hiện tại.

Phải so sánh ít nhất ba phương án:

## Phương án A — Giữ kiến trúc ban đầu

VLM zero-shot + prompt/anchor → SAM → Human/CVAT → verified labels → supervised model → labeling loop.

## Phương án B — Hybrid

VLM zero-shot làm cold-start, SAM hỗ trợ geometry, RF-DETR hoặc model khác làm proposal engine ở các vòng sau khi đã có đủ verified labels.

## Phương án C — Kiến trúc thay thế

Nếu có kiến trúc tốt hơn, Claude có thể đề xuất, nhưng phải giải thích:

- Vì sao tốt hơn?
- Bằng chứng nào hỗ trợ?
- Yêu cầu nào của James vẫn được đáp ứng?
- Yêu cầu nào phải thay đổi?
- Chi phí thay đổi code/data/experiment?
- Những rủi ro mới là gì?

Không được tự chọn phương án chỉ vì model hiện tại chạy nhanh hoặc có recall cao.

Phải có sơ đồ:

1. Cold-start workflow.
2. Human review workflow.
3. Labeling loop.
4. Data flow.
5. Model lifecycle.
6. Gold isolation.
7. Experiment/evaluation flow.

Mỗi thành phần phải có trạng thái:

- IMPLEMENTED_AND_VERIFIED.
- IMPLEMENTED_NOT_VERIFIED.
- PARTIALLY_IMPLEMENTED.
- NOT_IMPLEMENTED.
- PROPOSED.

---

# 10. XÂY DỰNG ROADMAP THÍ NGHIỆM MỚI

Sau khi đánh giá kiến trúc, đề xuất lại thứ tự experiment.

Roadmap phải có dependency rõ ràng.

Cần xem xét các nhóm sau:

**Giai đoạn 0 — Project integrity**

- Khóa lại đề bài và yêu cầu.
- Kiểm tra dữ liệu/gold/taxonomy.
- Khóa protocol và metric.
- Xác định các thí nghiệm cũ còn hợp lệ.

**Giai đoạn 1 — Zero-shot Hydro benchmark**

- VLM region finding.
- VLM class identification.
- End-to-end.
- Prompt ablation.
- Anchor ablation.
- So sánh GPT, Qwen và VLM khác.
- Đánh giá theo fold/group.
- Không fine-tune trên fold đánh giá.

**Giai đoạn 2 — SAM và geometry**

- SAM với box/point do VLM đề xuất.
- So sánh box, mask, OBB.
- Human correction.
- Thời gian chỉnh sửa.
- Kiểm tra lợi ích thực tế.

**Giai đoạn 3 — Cold-start workflow**

- Chạy toàn bộ chuỗi VLM → SAM → Human/CVAT.
- Đánh giá chất lượng và thời gian.
- So sánh với manual annotation.
- Xác định điều kiện Good enough.

**Giai đoạn 4 — Supervised model**

- RF-DETR hoặc model khác.
- Train bằng verified labels.
- Gold không train.
- So sánh với baseline.
- Chỉ giữ model mới nếu có cải thiện được xác nhận.

**Giai đoạn 5 — Labeling loop**

- Model tạo draft.
- Human review.
- Dataset versioning.
- Retrain.
- Gold evaluation.
- Model promotion/rejection.

**Giai đoạn 6 — LineVue/customer adaptation**

- Chỉ sau khi Hydro benchmark và cold-start được đánh giá.
- Phân biệt zero-shot transfer với target-domain adaptation.
- Dùng nhãn LineVue đáng tin cậy.
- Gold LineVue độc lập.
- Đánh giá theo video và defect group.

Claude được phép đề xuất thay đổi thứ tự nếu có bằng chứng, nhưng phải giải thích rõ.

Mỗi experiment trong roadmap mới phải có:

- Hypothesis.
- Objective.
- Dataset.
- Reference labels.
- Model.
- Prompt/anchor.
- Split.
- Metrics.
- PASS/FAIL/INCONCLUSIVE.
- Dependency.
- Decision enabled.
- Estimated effort.
- Risks.

Không tự đặt threshold tùy ý. Nếu chưa có cơ sở, phải ghi cần đăng ký trước thí nghiệm.

---

# 11. CÁC ĐẦU RA BẮT BUỘC

Claude phải trả về một bộ báo cáo có cấu trúc.

## Deliverable 1 — Executive Audit Report

Tóm tắt:

- AutoLine ban đầu muốn giải quyết điều gì?
- Hiện tại dự án đang giải quyết điều gì?
- Có lệch hướng không?
- Mức độ nghiêm trọng.
- Những vấn đề cần dừng ngay.
- Kiến trúc đề xuất.

## Deliverable 2 — Complete Experiment Register

Danh mục toàn bộ experiment từ đầu đến hiện tại.

Có kết quả, nguồn, trạng thái và mức độ tin cậy.

## Deliverable 3 — Experiment Evidence Audit

Đánh giá từng kết quả:

- VALID.
- VALID_WITH_LIMITATIONS.
- REFERENCE_ONLY.
- CONTAMINATED.
- INVALID.
- INCONCLUSIVE.
- NOT_VERIFIED.

Phải giải thích lý do.

Không được xóa kết quả thất bại.

## Deliverable 4 — Requirements & Decision Traceability

James J01–J21 → QĐ → CONS/SRS/FID → EXP → kết quả → quyết định.

Phát hiện yêu cầu bị bỏ sót, mâu thuẫn, sai trạng thái hoặc không có bằng chứng.

## Deliverable 5 — Architecture Gap Analysis

So sánh:

- Original intended architecture.
- Current documented architecture.
- Actual implemented architecture.
- Recommended architecture.

Phải chỉ ra chính xác thành phần nào bị thay đổi, bị bỏ, thiếu hoặc đặt sai vai trò.

## Deliverable 6 — Revised Architecture

Sơ đồ và mô tả kỹ thuật hoàn chỉnh.

Phải phân biệt cold-start và labeling loop.

## Deliverable 7 — Revised Experiment Roadmap

Danh sách thí nghiệm mới theo dependency, mục tiêu và quyết định mà mỗi thí nghiệm cho phép đưa ra.

## Deliverable 8 — Correction Backlog

Danh sách việc cần sửa:

| ID | Vấn đề | Mức độ | Bằng chứng | Hành động | Phụ thuộc | Ưu tiên |
|---|---|---|---|---|---|---|

Phân loại P0/P1/P2.

## Deliverable 9 — Owner Decision Register

Các vấn đề cần Project Owner quyết định.

Claude không được tự ý quyết định thay đổi mục tiêu nghiên cứu, taxonomy Hydro7, tiêu chuẩn chuyên gia hoặc các quyết định đã được chủ dự án phê duyệt.

## Deliverable 10 — Audit Coverage & Missing Evidence

Ghi rõ:

- Những thư mục/tài liệu/code đã kiểm tra.
- Những nguồn không truy cập được.
- Experiment thiếu log hoặc thiếu config.
- Kết quả không tái lập được.
- Các kết luận chỉ dựa trên lời kể hoặc tài liệu, chưa được xác minh từ dữ liệu/code.

Không được tuyên bố đã kiểm toán toàn bộ nếu còn những phần chưa truy cập.

---

# 12. QUY TẮC THỰC HIỆN — BẮT BUỘC

1. Không chạy experiment mới.
2. Không chạy B3 của EXP-018.
3. Không thay đổi code.
4. Không sửa hoặc ghi đè tài liệu gốc.
5. Không thay đổi taxonomy.
6. Không tạo thêm class.
7. Không tự động chuyển RF-DETR thành kiến trúc chính.
8. Không loại bỏ zero-shot khỏi mục tiêu.
9. Không coi GPT/Qwen là model bắt buộc.
10. Không coi các kết quả trên LineVue có nhãn lỗi là ground truth.
11. Không dùng gold để điều chỉnh prompt, anchor, threshold hoặc checkpoint.
12. Không tự ý sửa các quyết định chính thức.
13. Không chỉ liệt kê tài liệu; phải đối chiếu tài liệu với code, log và dữ liệu.
14. Không che giấu kết quả thất bại hoặc mâu thuẫn.
15. Không tự đặt tiêu chí PASS sau khi đã xem kết quả.
16. Không tuyên bố một tính năng đã hoạt động chỉ vì tài liệu thiết kế nói rằng nó tồn tại.
17. Không dùng nhận định của chính Claude làm bằng chứng thay cho nguồn.
18. Mọi kết luận quan trọng phải có đường dẫn file, section, dòng, experiment ID hoặc log reference.

Nếu không đủ dữ liệu để kết luận, ghi rõ `UNKNOWN`, `NOT_VERIFIED` hoặc `INSUFFICIENT_EVIDENCE`.

Phải phân biệt:

- FACT: có bằng chứng trực tiếp.
- INFERENCE: suy luận từ các bằng chứng.
- HYPOTHESIS: giả thuyết cần kiểm tra.
- RECOMMENDATION: đề xuất.
- OWNER_DECISION_REQUIRED: cần chủ dự án quyết định.

---

# 13. CÂU HỎI CUỐI CÙNG CLAUDE PHẢI TRẢ LỜI

Sau toàn bộ kiểm toán, Claude phải trả lời trực tiếp:

1. AutoLine hiện tại có còn đúng đề bài ban đầu không?
2. Có những quyết định nào đã làm dự án lệch hướng?
3. Zero-shot đã được kiểm tra đủ chưa? Nếu chưa, thiếu chính xác những gì?
4. Prompt và anchor đã được kiểm chứng bằng thí nghiệm có kiểm soát chưa?
5. VLM nào thực sự có bằng chứng tốt nhất trên Hydro expert gold?
6. SAM 3 có đáng giữ trong cold-start pipeline không?
7. RF-DETR nên giữ ở vị trí nào?
8. G5/M2 nên giữ, thu hẹp hay loại bỏ?
9. Những kết quả nào trong lịch sử cần đánh giá lại hoặc không còn được dùng để đưa ra quyết định?
10. EXP-018 có nên tiếp tục như hiện tại không?
11. Cần sửa những tài liệu, code và experiment nào?
12. Kiến trúc AutoLine cuối cùng nên là gì?
13. Thứ tự thí nghiệm tiếp theo phải như thế nào?
14. Những điều kiện nào phải đạt trước khi chuyển từ cold-start sang labeling loop?
15. AutoLine hiện đang ở mức độ hoàn thành thực tế nào, không phải mức độ hoàn thành trên tài liệu?

---

# 14. TIÊU CHUẨN HOÀN THÀNH

Báo cáo chỉ được xem là hoàn thành khi:

- Có inventory các tài liệu và experiment đã kiểm tra.
- Có evidence register.
- Có đánh giá kết quả thành công và thất bại.
- Có đối chiếu yêu cầu James với kiến trúc hiện tại.
- Có đối chiếu tài liệu với code và log.
- Có chỉ ra sai lệch và mâu thuẫn.
- Có kiến trúc đề xuất với lý do và bằng chứng.
- Có roadmap mới theo dependency.
- Có correction backlog.
- Có danh sách quyết định cần Project Owner phê duyệt.

**Không chấp nhận một báo cáo chỉ tóm tắt dự án hoặc đưa ra một kiến trúc mới mà không chứng minh vì sao kiến trúc hiện tại sai hoặc thiếu.**

---

# 15. THÔNG ĐIỆP CUỐI CÙNG

Claude cần hiểu rằng mục tiêu của cuộc kiểm toán này không phải bảo vệ những gì đã làm, cũng không phải tìm cách tiếp tục nhanh nhất.

Chúng ta đã đầu tư rất nhiều thời gian vào dữ liệu, taxonomy, VLM, GPT, Qwen, RF-DETR, DINOv2, SAM, prompt, anchor, crop, mask, CVAT, workflow và rất nhiều experiment.

Nhưng số lượng experiment không đồng nghĩa với tiến bộ nếu các experiment không trả lời đúng câu hỏi nghiên cứu.

Tôi muốn biết sự thật:

- Cái gì đã làm đúng?
- Cái gì đã làm sai?
- Cái gì chưa đủ bằng chứng?
- Cái gì cần làm lại?
- Cái gì nên bỏ?
- Cái gì cần giữ?
- Và quan trọng nhất: **làm thế nào để đưa AutoLine trở lại đúng mục tiêu ban đầu và xây dựng một hệ thống có thể thực sự hoạt động?**

Hãy thực hiện cuộc kiểm toán với tư duy phản biện độc lập, kỹ lưỡng và có trách nhiệm kỹ thuật.

**Ưu tiên tính đúng đắn của bài toán và bằng chứng khoa học hơn tốc độ phát triển hoặc việc bảo vệ kiến trúc hiện tại.**

Sau khi hoàn tất, hãy bàn giao đầy đủ các deliverables để Project Owner và GPT thực hiện vòng đánh giá độc lập tiếp theo.

**Chưa được triển khai các thay đổi. Chỉ kiểm toán, phân tích và đề xuất.**

---------------------
# AUTOLINE — LỆNH LÀM RÕ, SỬA BÁO CÁO VÀ CHỜ GPT DUYỆT
**Mã:** ALN-CLARIFY-001  
**Trạng thái:** Yêu cầu làm rõ và hoàn thiện báo cáo — CHƯA ĐƯỢC PHÉP TRIỂN KHAI  
**Người đánh giá độc lập:** GPT  
**Người thực hiện:** Claude  
**Phạm vi:** Toàn bộ dự án AutoLine từ yêu cầu ban đầu đến hiện tại

---

## I. MỤC ĐÍCH VÀ NGUYÊN TẮC BẮT BUỘC

Báo cáo kiểm toán trước của Claude đã chỉ ra một số vấn đề đúng, đặc biệt là AutoLine chưa có pipeline end-to-end hoàn chỉnh.

Tuy nhiên, GPT đánh giá báo cáo đó chưa đủ điều kiện để duyệt roadmap vì có nguy cơ bỏ sót hoặc diễn giải sai mục tiêu zero-shot ban đầu.

Claude phải thực hiện yêu cầu này với mục tiêu:

1. Làm rõ lại chính xác đề bài và mục tiêu ban đầu của AutoLine.
2. Đối chiếu toàn bộ lịch sử thí nghiệm, kiến trúc, quyết định và kết quả.
3. Sửa các kết luận chưa đủ bằng chứng hoặc có mâu thuẫn.
4. Đề xuất kiến trúc và roadmap đúng mục tiêu, không tự chọn trước VLM-first hay detector-first.
5. Trình bày đủ bằng chứng để GPT có thể kiểm tra độc lập.
6. Chờ GPT duyệt trước khi thực hiện bất kỳ bước triển khai tiếp theo nào.

**Claude không có quyền tự tuyên bố báo cáo đã được GPT duyệt. Chỉ GPT mới thực hiện việc đánh giá độc lập và thông báo đạt hay chưa đạt.**

## II. KHÓA PHẠM VI — TUYỆT ĐỐI CHƯA ĐƯỢC TRIỂN KHAI

Trong giai đoạn này:

- Không chạy EXP-018 B3 hoặc bất kỳ thí nghiệm mới nào.
- Không chạy lại các thí nghiệm cũ.
- Không sửa code, model, dataset, prompt, taxonomy hoặc kiến trúc đang tồn tại.
- Không tạo thêm nhánh phát triển ngoài phạm vi làm rõ.
- Không thay đổi trạng thái gold, holdout, `_09`, `_14`.
- Không tự tạo hoặc tuyên bố có expert gold mới.
- Không tự chọn ngưỡng Good enough.
- Không chuyển các đề xuất thành quyết định đã được chủ dự án phê duyệt.

Chỉ được đọc, kiểm tra, đối chiếu, phân tích và sửa báo cáo tư vấn.

Nếu phát hiện lỗi trong code hoặc dữ liệu, hãy ghi nhận chính xác file, dòng, ID, tác động và cách sửa đề xuất. Không tự sửa.

## III. LÀM RÕ LẠI MỤC TIÊU GỐC

Claude phải tìm và trích dẫn tài liệu gốc của James, các slide kiến trúc, yêu cầu khách hàng và các quyết định liên quan.

Không được dùng báo cáo kiểm toán gần nhất làm nguồn duy nhất để xác định mục tiêu.

Phải trả lời riêng từng câu hỏi:

### 3.1. Mục tiêu nghiên cứu

- Zero-shot có phải yêu cầu nghiên cứu cốt lõi không?
- Vì sao phải sử dụng Hydro có expert gold?
- Prompt và visual anchors đóng vai trò gì?
- GPT và Qwen là lựa chọn bắt buộc hay chỉ là các ứng viên?
- Có thể dùng VLM khác không?
- Zero-shot phải được đánh giá ở những khâu nào?
- Kết quả RF-DETR đã train có thể thay thế kết luận zero-shot không?

### 3.2. Mục tiêu sản phẩm

- AutoLine phải giải quyết vấn đề gì cho LineVue?
- Vai trò của VLM, detector, SAM 3 và người duyệt?
- Vai trò của CVAT?
- Khi nào nhãn được phép đưa vào train?
- Khi nào được retrain?
- Điều kiện giữ hoặc loại model mới?
- Mục tiêu tiết kiệm thời gian của người gán nhãn được đánh giá thế nào?

### 3.3. Phân biệt hai mục tiêu

Claude phải xác định rõ:

**A. Hydro zero-shot research:** kiểm chứng khả năng tìm và nhận diện lỗi bằng VLM zero-shot trên Hydro expert gold.

**B. LineVue product validation:** kiểm chứng quy trình hỗ trợ gán nhãn và tiết kiệm thời gian trên dữ liệu LineVue.

Hai mục tiêu có liên quan nhưng không được dùng kết quả của mục tiêu này thay thế kết quả của mục tiêu kia.

Nếu tài liệu gốc có nội dung khác với cách phân chia trên, hãy trích dẫn và chỉ rõ khác biệt để GPT đánh giá. Không tự sửa nội dung nguồn gốc.

## IV. KIỂM TRA LẠI TOÀN BỘ BẰNG CHỨNG

Claude phải lập bảng truy vết tối thiểu với các cột:

| ID | Tài liệu/thí nghiệm | Mục tiêu | Dataset | Phương pháp | Kết quả thực tế | Giới hạn | Kết luận được phép |
|---|---|---|---|---|---|---|---|

Phải kiểm tra:

1. Các thí nghiệm GPT, Qwen và VLM khác.
2. Các thử nghiệm zero-shot, prompt, class definition và visual anchors.
3. Các thí nghiệm region finding.
4. Các thí nghiệm classification trên vùng đã biết.
5. Các thí nghiệm kết hợp tìm vùng và phân loại.
6. RF-DETR Hydro supervised.
7. RF-DETR trên LineVue.
8. EXP-015, EXP-016, EXP-017, EXP-018 và các thí nghiệm liên quan.
9. SAM/SAM 3 và geometry.
10. Các thử nghiệm crop, strip, zoom, tiling và merge.
11. Các kết quả thất bại, không kết luận được và các lần thử không hợp lệ.

Không được chỉ chọn kết quả tốt.

Mỗi kết luận phải có nguồn, mã thí nghiệm hoặc file chứng minh. Nếu không tìm thấy bằng chứng, ghi rõ `CHƯA CÓ BẰNG CHỨNG`.

## V. BẮT BUỘC SỬA NĂM VẤN ĐỀ P0

### P0-1. Khôi phục Hydro zero-shot

Không được xếp Hydro expert gold thành dữ liệu phụ nếu tài liệu gốc yêu cầu dùng nó để kiểm chứng zero-shot.

Phải thiết kế lại nhánh nghiên cứu:

- Hydro expert gold.
- Grouped split theo defect group.
- Prompt-only.
- Prompt + class definition.
- Prompt + visual anchors.
- Các VLM ứng viên.
- Region finding.
- Classification trên vùng đã biết.
- End-to-end.

Phải phân biệt pure zero-shot với anchor-assisted/in-context few-shot nếu anchors là các ảnh có nhãn.

Gold/test không được sử dụng để tạo anchors, chỉnh prompt, chọn checkpoint, threshold hoặc lựa chọn model.

### P0-2. Bảo vệ `_09` và `_14`

Đối chiếu CONS-028 và lịch sử tiếp xúc dữ liệu.

Không tự chuyển `_09` hoặc `_14` thành tập phát triển, tập train hoặc gold mới.

Phải ghi rõ:

- Tập nào đã mở.
- Ai đã xem.
- Đã dùng vào việc gì.
- Còn độc lập ở mức nào.
- Có thể dùng cho đánh giá nào.
- Cần dữ liệu mới nào để có đánh giá độc lập.

Nếu không đủ thông tin, ghi `CHƯA XÁC ĐỊNH`, không suy đoán.

### P0-3. Phân biệt ba loại nhãn

Phải phân biệt:

1. Expert gold.
2. Operational labels do người vận hành tạo.
3. Labels dùng cho time benchmark.

Andy không phải chuyên gia phân loại lỗi cáp. Không được gọi nhãn của Andy là expert gold nếu không có quy trình chuyên gia xác nhận.

### P0-4. Loại bỏ ngưỡng Good enough chưa có căn cứ

Không mặc định recall ≥ 0,5 và precision ≥ 0,5 là đạt.

Phải đề xuất phương pháp xây dựng ngưỡng dựa trên:

- Rủi ro bỏ sót theo lớp.
- Số defect group độc lập.
- Độ khó và kích thước vết.
- Precision, recall và false positives.
- Chất lượng hình học.
- Tác động đến thời gian người duyệt.
- Mục tiêu kinh doanh.

Đánh dấu tất cả ngưỡng chưa được chủ dự án duyệt là `PROPOSED`, không phải `APPROVED`.

### P0-5. Tách đánh giá từng khâu

Không gộp mọi kết quả thành một con số recall.

Phải có:

- A: Region finding.
- B: Classification trên vùng đã biết.
- G: Geometry/mask/OBB.
- C: End-to-end từ ảnh đến kết quả cuối.

Giải thích rõ lỗi đến từ khâu nào và khâu nào chưa có số liệu.

## VI. KIỂM TRA LẠI KIẾN TRÚC

Claude phải trình bày và so sánh ít nhất ba phương án:

**A. VLM-first:** VLM tìm vùng và phân loại; SAM 3 xử lý mask/geometry; người duyệt.

**B. Hybrid:** nhiều nguồn đề xuất vùng, bao gồm VLM và detector; SAM 3 xử lý geometry; người duyệt và vòng học.

**C. Detector-first:** detector supervised là nguồn chính; VLM hỗ trợ phân loại/kiểm tra; người duyệt.

Với từng phương án phải nêu:

- Mức phù hợp với yêu cầu James.
- Có đáp ứng zero-shot không.
- Bằng chứng hiện có.
- Những giả định chưa được kiểm chứng.
- Rủi ro.
- Chi phí và khả năng triển khai.
- Điều kiện để lựa chọn.

Không được chọn phương án chỉ vì một model có metric tốt trên một dataset.

SAM 3 phải được mô tả đúng vai trò: segmentation/geometry, không tự động được xem là bộ phát hiện và phân loại hoàn chỉnh.

## VII. KIỂM TRA LẠI ROADMAP

Roadmap mới phải có hai nhánh:

**Nhánh A — Hydro zero-shot research.**

**Nhánh B — LineVue product validation.**

Phải chỉ rõ:

- Thứ tự ưu tiên.
- Phụ thuộc giữa các công việc.
- Điều kiện bắt đầu.
- Điều kiện kết thúc.
- Metric.
- Dữ liệu cần có.
- Quy tắc không sử dụng gold.
- Tiêu chí PASS/FAIL/INCONCLUSIVE.
- Quyết định nào cần chủ dự án phê duyệt.

Không tự mở thêm thí nghiệm nếu chưa chỉ ra câu hỏi khoa học mà thí nghiệm đó trả lời.

Không chạy EXP-018 B3 trong giai đoạn làm rõ này.

## VIII. CÁC ĐẦU RA BẮT BUỘC

Claude phải nộp một bộ báo cáo duy nhất gồm:

1. **Revised Executive Audit:** kết luận chính xác về tình trạng dự án.
2. **Original Requirement Traceability:** yêu cầu James và tài liệu gốc, có nguồn.
3. **Complete Experiment Register:** toàn bộ thí nghiệm, kể cả thất bại và không kết luận.
4. **Evidence & Validity Audit:** đánh giá tính hợp lệ của từng kết quả.
5. **Zero-shot Research Plan:** kế hoạch Hydro zero-shot.
6. **LineVue Product Validation Plan:** kế hoạch kiểm chứng sản phẩm.
7. **Architecture Comparison:** ba kiến trúc A/B/C.
8. **Recommended Architecture:** kiến trúc khuyến nghị, kèm điều kiện và giả định.
9. **Revised Roadmap:** thứ tự công việc và các cổng quyết định.
10. **Correction Backlog:** lỗi, mức độ ưu tiên, file/ID liên quan và đề xuất sửa.
11. **Owner Decision Register:** các quyết định cần chủ dự án xác nhận.
12. **Audit Coverage & Unknowns:** phần đã kiểm tra, chưa kiểm tra và thiếu bằng chứng.

Mỗi phát hiện phải có một trong các nhãn:

- `FACT`: sự kiện có nguồn.
- `INFERENCE`: suy luận từ bằng chứng.
- `HYPOTHESIS`: giả thuyết cần thử.
- `RECOMMENDATION`: đề xuất.
- `OWNER DECISION`: quyết định cần chủ dự án duyệt.
- `UNKNOWN`: chưa đủ thông tin.

## IX. TIÊU CHÍ ĐỂ GPT CÓ THỂ DUYỆT

Báo cáo chỉ được gửi GPT để xem xét khi:

1. Đã truy vết được yêu cầu ban đầu từ tài liệu gốc.
2. Không bỏ sót nhánh Hydro zero-shot.
3. Phân biệt rõ nghiên cứu zero-shot và sản phẩm LineVue.
4. Không vi phạm hoặc tùy tiện thay đổi trạng thái holdout.
5. Phân biệt đúng expert gold và operational labels.
6. Các kết quả thí nghiệm có nguồn, điều kiện và giới hạn.
7. Các kết luận không vượt quá bằng chứng.
8. Các phương án kiến trúc được so sánh công bằng.
9. Roadmap có thứ tự và tiêu chí quyết định rõ ràng.
10. Các điểm chưa biết và quyết định cần chủ dự án được liệt kê.
11. Không có hành động triển khai ngoài phạm vi.
12. Không tự tuyên bố GPT đã phê duyệt.

## X. QUY TRÌNH PHÊ DUYỆT NHIỀU VÒNG

Sau khi nộp báo cáo:

**Vòng 1:** GPT đọc và đánh giá độc lập, trả về các điểm đạt, chưa đạt và yêu cầu bổ sung.

**Vòng 2:** Claude trả lời từng yêu cầu, dẫn chứng nguồn và sửa đúng các mục liên quan.

**Vòng 3:** GPT kiểm tra lại các sửa đổi và các mâu thuẫn còn tồn tại.

Nếu còn điểm P0 chưa đạt, tiếp tục vòng sửa. Không chuyển sang triển khai.

Nếu chỉ còn điểm P1/P2, GPT sẽ quyết định có thể duyệt có điều kiện hay cần bổ sung thêm.

**Chỉ khi GPT thông báo rõ `ĐẠT — ĐƯỢC PHÉP CHUYỂN SANG BƯỚC TIẾP THEO`, Claude mới được tiếp tục theo phạm vi được duyệt.**

Việc GPT duyệt báo cáo không đồng nghĩa tự động phê duyệt mọi thí nghiệm, thay đổi dữ liệu hoặc quyết định kinh doanh. Những nội dung đó vẫn cần chủ dự án phê duyệt riêng.

## XI. YÊU CẦU PHẢN HỒI CUỐI CÙNG

Claude hãy trả lời theo cấu trúc:

1. Đã kiểm tra những tài liệu nào?
2. Những tài liệu nào không tìm thấy hoặc chưa truy cập được?
3. Những kết luận nào trong báo cáo cũ phải rút lại?
4. Những điểm nào đã sửa?
5. Những điểm nào chưa thể kết luận?
6. Bộ báo cáo mới nằm ở đâu, phiên bản nào?
7. Có hành động nào đã thực hiện ngoài phạm vi không? Nếu không, xác nhận rõ.
8. Danh sách các quyết định còn cần chủ dự án xác nhận.

**Không viết một báo cáo ngắn chỉ tóm tắt lại báo cáo cũ. Phải thực hiện đối chiếu và sửa từng điểm P0, có bằng chứng kiểm tra được.**

**KẾT THÚC LỆNH ALN-CLARIFY-001.**

**TRẠNG THÁI HIỆN TẠI: CHỜ CLAUDE LÀM RÕ — CHỜ GPT ĐÁNH GIÁ — CHƯA ĐƯỢC TRIỂN KHAI.**

----------------
# AUTOLINE — KHÔI PHỤC BÁO CÁO ĐÁNH GIÁ VÀ CHỐT HƯỚNG ĐI

**Mã:** ALN-REVIEW-RECOVERY-001  
**Mục tiêu:** Khôi phục đánh giá đã có, cập nhật bằng chứng từ các thử nghiệm Claude đã thực hiện, và đưa ra quyết định bước tiếp theo.  
**Không yêu cầu làm lại các thử nghiệm đã hoàn thành.**

## 1. Yêu cầu bắt buộc

Hãy tìm lại và sử dụng báo cáo:

`audit.md` — BÁO CÁO KIỂM TOÁN DỰ ÁN AUTOLINE, v0.2 DRAFT ngày 02/11/2026.

Đây là báo cáo đánh giá nền. Không bỏ qua, không viết lại từ đầu và không thay thế bằng một báo cáo tổng quan mới.

Đồng thời, rà soát toàn bộ báo cáo EXP, kết quả chạy model, log, metrics, artifacts và các tài liệu đánh giá được tạo sau thời điểm `audit.md`.

## 2. Không được làm

- Không chạy lại EXP đã hoàn thành chỉ để tạo báo cáo mới.
- Không tự đề xuất thêm một loạt EXP mới.
- Không tiếp tục mở vòng tư vấn, quyết định hoặc tài liệu quản trị không cần thiết.
- Không yêu cầu Andy cung cấp lại kết quả đã có trong repository.
- Không tự kết luận PASS khi chưa có bằng chứng.
- Không dùng EXP-018 để đại diện cho kết quả chuyển giao Hydro → LineVue nếu kế hoạch hoặc phép chạy không hợp lệ.
- Không bỏ qua kết quả FAIL hoặc kết quả không thuận lợi.

## 3. Công việc cần thực hiện

### A. Khôi phục đánh giá cũ

Trích xuất các kết luận chính trong `audit.md`:
- Các phần đã hoàn thành.
- Các thử nghiệm đã PASS, FAIL, INCONCLUSIVE hoặc chưa chạy tại thời điểm báo cáo.
- Các giả định kiến trúc chưa có bằng chứng.
- Các vấn đề P0/P1.
- Roadmap cũ và các quyết định Andy cần đưa ra.

### B. Cập nhật bằng chứng mới

Với từng EXP đã thực hiện sau báo cáo cũ, ghi:
- EXP ID và phiên bản.
- Câu hỏi thử nghiệm.
- Dataset và split.
- Model, prompt, cấu hình.
- Kết quả đo thực tế.
- Đánh giá hợp lệ của phép thử.
- Kết luận nào được phép rút ra.
- Kết luận nào không được phép rút ra.
- File/log/artifact để kiểm tra lại.

Không chỉ liệt kê tên EXP. Phải sử dụng kết quả thực tế.

### C. Đánh giá lại các vấn đề quyết định hướng đi

1. Define class và taxonomy Hydro đã đủ ổn định đến mức nào?
2. GPT, Qwen và RF-DETR: các thử nghiệm hiện có thực sự chứng minh điều gì?
3. Zero-shot Hydro: đã kiểm tra được region finding, classification và end-to-end đến đâu?
4. Hydro → LineVue: đã có phép thử chuyển giao hợp lệ chưa? Nếu chưa, chính xác còn thiếu bằng chứng gì?
5. SAM3, geometry và pipeline: phần nào đã chạy thật, phần nào mới có code hoặc kế hoạch?
6. EXP-018: vấn đề cụ thể là gì, phần nào có thể giữ lại, phần nào phải sửa hoặc bỏ?
7. Có đủ cơ sở để chọn model hoặc kiến trúc chưa?

Phải phân biệt rõ kết quả nghiên cứu Hydro với kết quả sản phẩm LineVue. Không lấy kết quả trên một dataset để tuyên bố thành công trên dataset còn lại.

### D. Đưa ra quyết định bước tiếp theo

Không được chỉ kết thúc bằng danh sách vấn đề chưa giải quyết.

Hãy đưa ra một đề xuất cụ thể:
- Việc nào đã đủ điều kiện đóng lại, không cần làm lại.
- Việc nào cần sửa hồ sơ hoặc code nhưng không cần thử nghiệm mới.
- Việc nào thực sự cần thêm bằng chứng.
- Nếu cần thử nghiệm mới, chỉ nêu câu hỏi chưa được trả lời, lý do bắt buộc và kết quả sẽ quyết định điều gì.
- Đề xuất thứ tự thực hiện và điều kiện dừng.

Ưu tiên tận dụng kết quả đã có, không mở rộng phạm vi nếu không cần thiết.

## 4. Đầu ra

Chỉ cần một báo cáo cập nhật duy nhất:

**AUTOLINE — CONSOLIDATED EXPERIMENT REVIEW & NEXT-STEP DECISION**

Báo cáo phải có:
1. Executive conclusion.
2. Baseline audit cũ và những thay đổi kể từ đó.
3. Bảng tổng hợp toàn bộ EXP và trạng thái hiện tại.
4. Bằng chứng theo từng câu hỏi kỹ thuật.
5. Đánh giá model selection: GPT / Qwen / RF-DETR / Hybrid.
6. Đánh giá Hydro → LineVue transferability.
7. Các phần đã hoàn thành và có thể đóng lại.
8. Các vấn đề còn mở, phân loại P0/P1/P2.
9. Đề xuất bước tiếp theo, phạm vi và điều kiện dừng.
10. Danh sách nguồn bằng chứng có thể kiểm tra.

## 5. Quy tắc kết thúc

Sau khi hoàn thành, chỉ gửi báo cáo và danh sách file nguồn liên quan cho GPT đánh giá độc lập.

**Không tự chuyển sang thực hiện bước tiếp theo. Không chạy EXP mới. Không yêu cầu Andy phê duyệt lại những việc đã được duyệt.**

GPT sẽ đánh giá báo cáo cập nhật và quyết định có đủ điều kiện đi tiếp hay không. Nếu chưa đạt, GPT sẽ chỉ rõ điểm thiếu và yêu cầu sửa đúng điểm đó, không yêu cầu Claude làm lại toàn bộ.

============
# AUTOLINE — NEXT EXECUTION DIRECTIVE
## ALN-NEXT-EXECUTION-001

### 1. Mục tiêu

Chuyển từ giai đoạn audit/tư vấn sang giai đoạn tạo bằng chứng thực nghiệm để quyết định AutoLine có nên sử dụng AI draft trong quy trình gán nhãn LineVue hay không.

Dùng báo cáo `AUTOLINE — CONSOLIDATED EXPERIMENT REVIEW & NEXT-STEP DECISION v1.0` làm baseline. Không viết lại audit tổng quát, không lặp lại các EXP đã đóng, không đề xuất thêm một danh sách thí nghiệm rộng.

Mục tiêu trước mắt là hoàn thành ba bằng chứng E1, E2, E3 theo CONS-028 F05/F25/F26/F28, với dữ liệu, cấu hình, tiêu chí và kết quả có thể kiểm tra.

### 2. Quy tắc bắt buộc

1. Không tự nhận Andy đã phê duyệt các đề xuất còn ghi `PROPOSED`.
2. Không tự giải quyết mâu thuẫn QĐ 5 với QĐ 59/88. Phải trích văn bản gốc, nêu rõ phần mâu thuẫn và chờ Andy quyết định.
3. Không dùng `_09` hoặc `_14` để train, tạo anchor, chỉnh prompt hoặc điều chỉnh ngưỡng.
4. Không gọi nhãn Andy là expert gold.
5. Không dùng nhãn LineVue v1.5 làm bằng chứng chất lượng model.
6. Gold Hydro không được tham gia train hoặc chỉnh prompt/anchor/ngưỡng.
7. Không gộp kết quả Hydro và LineVue thành một chỉ số.
8. Phân biệt rõ A (tìm vùng), B (gọi tên trên vùng đã biết), G (hình học), C (toàn chuỗi).
9. Không tuyên bố model đã đạt chất lượng sản phẩm chỉ từ F1 hoặc thời gian.
10. Mọi kết luận phải có nhãn FACT / INFERENCE / UNKNOWN và trỏ tới file, dòng, run ID hoặc hash kiểm chứng.

### 3. Việc đầu tiên: chuẩn bị thực thi, chưa chạy EXP ngay

Trước khi chạy, hãy lập một execution checklist ngắn, xác nhận:

- Dataset và danh sách ảnh/nhóm được phép dùng cho E1.
- Danh sách ảnh E2 và E3; bảo đảm hai tập tách biệt theo CONS-028 F25.
- Nhãn tham chiếu tương ứng và giới hạn của chúng.
- Model, phiên bản, prompt, crop, tham số, matching rule và metric.
- Cách ghi thời gian người dùng, thời gian chờ model/API và chi phí.
- Cách tính KTC và bootstrap theo nhóm/video.
- Các tiêu chí dừng đã được Andy phê duyệt và các tiêu chí còn `PROPOSED`.
- Cách lưu kết quả thô, manifest, config, hash và log lỗi.

Nếu thiếu điều kiện quan trọng, chỉ báo chính xác điều gì thiếu; không tự điền giả định.

### 4. E1 — GPT region finding

Đo GPT crop ×1 và ×2 trên:

A. 25 ảnh LineVue pilot đã khóa, dùng nhãn Andy làm operational reference, không gọi là expert gold.

B. Hydro trên các nhóm phù hợp với thiết kế đánh giá đã khóa. Tách rõ nhóm đã xem và chưa xem khi xây dựng card/luật. Không dùng nhóm gold để điều chỉnh prompt hoặc ngưỡng sau khi xem kết quả.

Báo cáo tối thiểu:

- Precision, recall, F1 theo từng dataset.
- Số ảnh, số nhóm độc lập, số vết tham chiếu.
- TP, FP, FN và số ảnh không có box.
- Kết quả theo lớp và kích thước nếu đủ mẫu.
- Số box/ảnh, box ngoài cáp, thời gian, API cost.
- Prompt, model ID, crop, config hash, run ID và kết quả thô.

Không kết luận E1 chứng minh toàn bộ zero-shot hoặc end-to-end.

### 5. E2 — Manual drawing benchmark

Thực hiện trên tập ảnh riêng theo CONS-028 F25, khoảng 10 ảnh nếu điều kiện mẫu cho phép.

Ghi:

- Thời gian bắt đầu/kết thúc và tổng phút/ảnh.
- Thời gian vẽ box, chỉnh sửa, phân lớp và xử lý bất định.
- Số box và số thao tác.
- Người thực hiện, độ khó và nguồn video/nhóm.
- Các sự cố hoặc gián đoạn.

Đây là operational time benchmark, không phải đánh giá expert accuracy.

### 6. Pipeline v0 tối thiểu

Chỉ triển khai các thành phần cần để kiểm tra E3:

- Nhận nguồn nháp.
- Đẩy nháp vào CVAT.
- Người dùng sửa, xóa, thêm box và đổi lớp.
- Lấy kết quả sau sửa.
- Ghi thời gian, API wait, số box giữ/xóa/sửa/thêm và chi phí.

Chưa cần triển khai retrain, auto-accept, active learning hoặc pipeline production hoàn chỉnh.

### 7. E3 — Assisted editing benchmark

Dùng nguồn nháp tốt nhất được E1 xác định. Thực hiện trên tập ảnh riêng với E2 theo CONS-028 F25.

Ghi:

- Tổng thời gian người dùng, gồm chờ model/API.
- Số box giữ, xóa, sửa, đổi lớp.
- Số vết người phải thêm (`human_added`).
- Số box sai/ngoài cáp.
- Số trường hợp uncertain.
- Số thao tác sửa.
- API cost và thời gian model.
- Chất lượng vận hành so với nhãn tham chiếu và giới hạn của nhãn.

Không chỉ báo cáo thời gian trung bình. Phải báo phân bố, số mẫu và khoảng tin cậy.

### 8. Cổng F26

Dùng công thức:

R = (T_assisted - T_manual) / T_manual

Báo rõ định nghĩa thời gian, đơn vị phân tích, phương pháp bootstrap và KTC.

- PASS về thời gian nếu cận trên KTC của R < -0,20.
- FAIL về thời gian nếu cận dưới KTC của R >= 0.
- Trường hợp khác: INCONCLUSIVE.

Ngoài thời gian, phải báo riêng `human_added/image`, `uncertain/image`, box sai và các chỉ số vận hành đã đăng ký. Không tự đặt ngưỡng mới. Các ngưỡng chưa được Andy phê duyệt phải tiếp tục ghi PROPOSED.

Không diễn giải PASS về thời gian thành “không giảm recall” nếu chưa có phép đo độc lập chứng minh điều đó.

### 9. Xử lý EXP-018 và hồ sơ

Chuẩn bị đề xuất sửa hồ sơ:

- EXP-018: REJECTED cho mục tiêu Hydro→LineVue; giữ dataset v2 và code dựng dataset làm tài liệu tham khảo.
- Ghi sổ tiếp xúc `_09`/`_14`.
- Ghi rõ EXP-003 4B là INVALID RUN do crash, không phải kết quả OOM hay benchmark chất lượng.
- Đánh dấu audit cũ SUPERSEDED khi được phép.
- Không sửa tài liệu gốc hoặc trạng thái phê duyệt nếu chưa có quyền.

### 10. Đầu ra phải nộp

Chỉ cần các đầu ra sau:

1. Một execution checklist E1–E3, ngắn, có ID dữ liệu, config, tiêu chí và các điều kiện chưa được duyệt.
2. Một bảng decision log: quyết định nào đã có, quyết định nào cần Andy, quyết định nào cần số liệu.
3. Một bảng kết quả E1, E2, E3 sau khi chạy, kèm file nguồn và run ID.
4. Một kết luận cuối: GPT draft được bật tạm thời, không bật, hay chưa đủ bằng chứng.
5. Danh sách chính xác các việc tiếp theo, không quá 5 mục.

Không viết lại audit tổng quát. Không đề xuất EXP mới ngoài E1–E3 trừ khi phát hiện lỗi làm phép đo không hợp lệ; nếu có, phải nêu lỗi, ảnh hưởng và xin quyết định trước khi mở EXP thay thế.

**Trạng thái:** Chỉ chuẩn bị checklist trước. Chưa chạy EXP và chưa tự chuyển sang bước tiếp theo nếu chưa có phê duyệt cần thiết của Andy.
=================

Tôi đã đọc toàn bộ kế hoạch AUTOLINE — KẾ HOẠCH THỰC THI E1–E3 v0.1.

Kết luận của tôi: ĐỒNG Ý DUYỆT CÓ ĐIỀU KIỆN để chuyển sang bước chuẩn bị thực thi. Kế hoạch có cấu trúc tốt, bám đúng mục tiêu và phân biệt được dữ liệu đã có với đề xuất chưa được duyệt.

Tuy nhiên, tôi chưa duyệt chạy E1–E3 ngay. Có một số điểm cần khóa trước để tránh tạo ra kết quả không đủ tin cậy.
1. Những phần tôi đồng ý giữ nguyên
Hạng mục	Ý kiến
Mục tiêu chỉ trả lời có bật GPT vẽ nháp hay không	Đồng ý
E1 đo GPT tìm vùng, tách LineVue và Hydro	Đồng ý
E2 đo thời gian vẽ tay	Đồng ý
E3 đo thời gian sửa nháp GPT trên tập khác E2	Đồng ý
Không dùng nhãn E2 để train	Đồng ý
Không dùng _09, _14, nhãn LineVue v1.5	Đồng ý
Không retrain, auto-accept hoặc active learning trong giai đoạn này	Đồng ý
F26 dùng mức tiết kiệm thời gian 20% và KTC 95%	Đồng ý

Điểm tốt nhất của kế hoạch là tách được ba loại bằng chứng: năng lực tìm vùng của GPT, thời gian con người vẽ tay và thời gian con người sửa nháp.
2. Sáu điểm cần chỉnh hoặc xác nhận trước khi chạy
1. D4 — Dải cáp của 12 ảnh còn thiếu

Tôi chọn phương án (b): chạy lại quy trình Qwen + SAM 3 trên 12 ảnh còn thiếu, với điều kiện dùng cùng phiên bản và cấu hình đã tạo ra 13 bản đồ hiện có, sau đó kiểm tra chất lượng dải cáp.

Không chọn (a) vì 12 ảnh do Andy vẽ dải, 13 ảnh do mô hình tạo dải sẽ khiến đầu vào E1 không đồng nhất. Không chọn (c) vì chỉ đánh giá 13/25 ảnh sẽ làm mất tính đầy đủ của pilot.

2. E1 — Xử lý 8 vùng bat_dinh

Không nên chỉ ghi chung là “vùng bỏ qua”. README phải định nghĩa rõ:
- Box GPT nằm trong vùng bat_dinh được xử lý thế nào?
- Một box GPT vừa giao với vùng bất định vừa giao với box đã xác nhận được ghép ra sao?
- Vùng bất định có bị tính FP hoặc FN không?
Tôi đề nghị quy định vùng bất định là vùng ignore: không dùng để tính TP/FN và không tính FP đối với đề xuất nằm trong vùng đó, theo một quy tắc hình học được khóa trước. Nếu một đề xuất giao với cả vùng xác nhận và vùng ignore, quy tắc ghép phải xác định rõ thứ tự ưu tiên.

Nếu không, P/R/F1 có thể bị ảnh hưởng bởi cách xử lý bất định chứ không phải năng lực GPT.

3. E1-Hydro — Phải phân biệt nhóm đã xem và chưa xem ở cấp khung

Claude cần hoàn thành việc ánh xạ 226 khung về các nhóm defect, không chỉ dùng số liệu 141 đơn vị/126 nhóm và 95 đơn vị/67 nhóm.

Một khung có nhiều box thuộc các nhóm khác nhau không được tự động gọi là “chưa xem” chỉ vì một trong các nhóm chưa xem. Cần quy tắc xác định trạng thái ở cấp khung và báo cáo riêng các trường hợp hỗn hợp.

Ngoài ra, Hydro không có holdout độc lập theo QĐ 25. Vì vậy, kết quả Hydro là bằng chứng chẩn đoán theo nhóm đã xem/chưa xem, không được tuyên bố là đánh giá tổng quát hóa độc lập.

4. E2/E3 — Cỡ mẫu và cách tính F26

Tôi đồng ý với đề xuất E3 khoảng 20 ảnh và tối thiểu 8 video, nhưng phải ghi rõ đây là quy mô thử nghiệm thực dụng, không bảo đảm KTC đủ hẹp.

Claude cần tính R theo từng lần bootstrap bằng cách lấy mẫu lại các cụm video độc lập trong hai nhóm E2 và E3, rồi tính:
\[
R=\frac{T_{\text{assisted}}-T_{\text{manual}}}{T_{\text{manual}}}
\]

Không được bootstrap từng ảnh riêng lẻ như thể các ảnh cùng video độc lập.

Cần báo cáo cả trung vị, phân bố thời gian và số video thực tế. Nếu KTC quá rộng, kết luận phải là INCONCLUSIVE, không được tự hạ tiêu chuẩn.

5. E3 — Nháp phải có cả box và lớp gợi ý

Tôi chọn D8: có hiển thị lớp gợi ý GPT M1.

Lý do: mục tiêu là đánh giá một bản nháp thực tế để người gán nhãn sửa, không chỉ đánh giá việc sửa hình học box. Phải ghi riêng:
- Giữ nguyên box và lớp.
- Sửa hình học box.
- Xóa box.
- Đổi lớp.
- Thêm box mới.
- Đánh dấu bất định.
Như vậy, kết quả E3 mới cho biết GPT giúp hay làm tăng công việc của Andy.

6. D12 — Không để việc sửa hồ sơ hành chính chặn thử nghiệm

Tôi đồng ý Claude chuẩn hóa các trạng thái EXP-018, EXP-003, _09/_14, audit cũ và backlog. Nhưng phải tách việc sửa hồ sơ khỏi việc chạy thí nghiệm. Không được thay đổi lịch sử, xóa kết quả cũ hoặc đổi trạng thái EXP mà không có căn cứ.
3. Các quyết định tôi đề nghị Andy ghi nhận
Đây là ý kiến kỹ thuật của GPT, không phải phê duyệt chính thức thay Andy.
Mã	Đề xuất chốt
D1	Chọn phương án (i) cho phạm vi E1–E3: E3 chỉ đánh giá GPT draft; RF-DETR chưa đưa vào E3 khi chưa có bằng chứng LineVue hợp lệ.
D2	E1 tìm vùng là một phép đo riêng, không phải cải thiện GPT M1 gọi tên lớp. Tuy nhiên vẫn cần Andy xác nhận phạm vi QĐ 88 trước khi chạy.
D3	Claude viết README và prompt cụ thể, Andy duyệt trước khi chạy.
D4	Chọn (b), tạo dải cáp cho 12 ảnh còn thiếu bằng cùng pipeline Qwen + SAM 3.
D5	Trần 10 USD cho E1 và E3 là hợp lý để lập ngân sách; Claude phải tính cả token đầu vào, đầu ra, lỗi gọi lại và chi phí thực tế trước khi xác nhận.
D6	Chấp nhận ngưỡng dừng đề xuất R < 0,2 và P < 0,5 như một cổng dừng pilot, không phải tiêu chuẩn chất lượng sản phẩm.
D7	Chọn (a), viết script bấm giờ từng ảnh, ghi JSON.
D8	Chọn có lớp gợi ý GPT M1 trong nháp E3.
D9	Sau E2 mới đăng ký ngưỡng human_added và uncertain, trước khi mở E3.
D10	Chọn E3 khoảng 20 ảnh, tối thiểu 8 video; loại 50 ảnh Gold LVL khỏi tập E2/E3.
D12	Cho phép chuẩn hóa hồ sơ, nhưng giữ nguyên lịch sử và provenance.

Riêng D1: lựa chọn này chỉ giới hạn thí nghiệm trả lời câu hỏi có bật GPT draft hay không. Nó không có nghĩa là loại RF-DETR khỏi kiến trúc AutoLine. Định hướng phối hợp GPT, Qwen và RF-DETR vẫn là hướng nghiên cứu kiến trúc tổng thể, nhưng không nên đưa cả ba vào E3 nếu mục tiêu là cô lập hiệu quả của GPT.
4. Trình tự thực hiện sau khi Andy xác nhận
1. Claude cập nhật checklist và viết README E1, prompt, cấu hình, quy tắc bat_dinh, danh sách ảnh và SHA.
2. Claude tính lại trạng thái đã xem/chưa xem của Hydro ở cấp khung, hoàn thiện dải cáp 25 ảnh LineVue, chọn và khóa hai tập E2/E3.
3. Andy duyệt README và danh sách ảnh. Chưa chạy EXP trước bước này.
4. Claude chạy E1; Andy thực hiện E2 song song.
5. Nếu không chạm ngưỡng dừng E1, chốt D9, khóa pipeline v0 rồi thực hiện E3.
6. Tính F26, đưa ra kết luận bật tạm, không bật hoặc chưa đủ bằng chứng.

5. Quyết định cuối cùng
Đồng ý có điều kiện
Tôi duyệt về mặt kỹ thuật kế hoạch E1–E3 v0.1 để Claude chuyển sang chuẩn bị README, cấu hình và danh sách dữ liệu. Chưa duyệt chạy thí nghiệm.

Tôi muốn Claude chỉ làm đúng bước tiếp theo: cập nhật kế hoạch thành v0.2, ghi rõ các chỉnh sửa ở trên, liệt kê các quyết định còn chờ Andy và trình README E1 để duyệt. Không cần viết thêm một báo cáo audit tổng quát, không chạy lại EXP cũ và không tự coi ý kiến GPT là quyết định chính thức của Andy.