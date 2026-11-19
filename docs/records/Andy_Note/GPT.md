# AUDIT-CLAUDE-01 — KIỂM TOÁN HÀNH VI CLAUDE VÀ TRẠNG THÁI AUTOLINE

## 1. Mục đích

Andy yêu cầu kiểm tra toàn diện tình trạng hiện tại của AutoLine và chẩn đoán vì sao Claude vẫn thường xuyên đề nghị tạo thêm test, EXP, README hoặc quy trình xác minh, mặc dù Andy đã nhiều lần yêu cầu tiếp tục triển khai và đã cung cấp AUTOLINE RESET DIRECTIVE.

Đây là cuộc kiểm toán hệ thống điều hành và hành vi của Claude, không phải một EXP của AutoLine.

Mục tiêu là xác định nguyên nhân gốc, không biện minh cho hành vi cũ và không đề xuất thêm công việc xác minh không cần thiết.

## 2. Chế độ thực hiện

**READ-ONLY AUDIT — TUYỆT ĐỐI KHÔNG THAY ĐỔI REPOSITORY.**

Trong quá trình kiểm toán:

- Không sửa hoặc xóa bất kỳ file nào.
- Không chạy test suite, benchmark, training hoặc pipeline.
- Không tạo EXP, README, QĐ hoặc tài liệu mới.
- Không thay đổi threshold, cấu hình, dữ liệu, nhãn hoặc model.
- Không commit, push hoặc checkout làm thay đổi trạng thái làm việc.
- Được phép đọc tài liệu, lịch sử Git, log, cấu hình, prompt và mã nguồn hiện có.
- Được phép dùng các kết quả test đã có trong hồ sơ, không chạy lại để xác nhận.

Nếu thiếu dữ liệu, ghi rõ thiếu gì. Không tự tạo thêm một vòng thử nghiệm để lấp chỗ trống.

## 3. Kiểm toán trạng thái thực tế của AutoLine

Đọc repository và hồ sơ hiện tại để xác định:

1. AutoLine đang ở giai đoạn nào theo DEVELOPMENT LIFECYCLE: PILOT, BUILD, OPERATE, IMPROVE hay RELEASE?
2. Stage 0 đã hoàn thành đến đâu? Stage 1 đang vận hành đến đâu?
3. Các công việc đã hoàn thành, đang làm, bị chặn và chờ Andy quyết định.
4. Trạng thái thực tế của Y143, registry nhãn, kho nhãn tích lũy, bộ chia train/evaluation và lệnh `stage1_xu_ly_lo.py`.
5. Trạng thái điều chỉnh 3-zone theo loại cáp.
6. Trạng thái điều kiện `san_sang_train` trong `lifecycle.yaml`.
7. Trạng thái ALN-354 và các lỗi kỹ thuật còn tồn tại.
8. Những thay đổi code chưa commit, phạm vi file bị ảnh hưởng, file bị thêm/sửa/xóa và nguy cơ ảnh hưởng pipeline.
9. Trạng thái kiểm tra gần nhất: 1564 test xanh theo Tin #2398; phân biệt rõ kết quả đã có với kết quả chưa được xác minh tại repository hiện tại.

Không được lấy tài liệu kế hoạch làm bằng chứng rằng chức năng đã triển khai. Phải đối chiếu tài liệu với code và trạng thái Git.

## 4. Kiểm toán các tầng chỉ dẫn điều khiển Claude

Kiểm tra tất cả các nguồn chỉ dẫn thực sự đang áp dụng cho Claude, nếu có:

- CLAUDE.md ở cấp repository và các thư mục con.
- Project instructions, user instructions và system/developer instructions mà Claude có thể truy cập.
- Memory, session handoff, context và các tệp ghi nhận quyết định.
- DEVELOPMENT LIFECYCLE.
- AIMS và quy định đo lường trong vận hành.
- QĐ109 và các quy định yêu cầu phê duyệt EXP.
- AUTOLINE RESET DIRECTIVE.
- Các quy tắc cũ về README, EXP, kiểm chứng, approval và test.

Với từng nguồn, báo cáo:

- Nội dung nào đang có hiệu lực?
- Nội dung nào đã lỗi thời?
- Nội dung nào mâu thuẫn với RESET DIRECTIVE?
- Nguồn nào có mức ưu tiên cao hơn trong cách Claude thực thi?
- Có chỉ dẫn nào khiến Claude mặc định phải thử nghiệm hoặc xin phê duyệt trước khi triển khai không?
- RESET DIRECTIVE đã được ghi thành quy tắc có hiệu lực lâu dài hay mới chỉ được Claude ghi nhận trong hội thoại?

Không được tự sửa các chỉ dẫn trong cuộc kiểm toán này.

## 5. Kiểm toán Verification Bias của Claude

Đọc lại lịch sử các trường hợp Andy đã yêu cầu làm tiếp nhưng Claude lại đề nghị thử nghiệm hoặc xác minh trước.

Đặc biệt kiểm tra các trường hợp đã được ghi trong CA-056 và các Tin #2376, #2377, #2381, #2384, cùng những hành vi tương tự sau khi RESET DIRECTIVE được ban hành.

Với từng trường hợp, xác định:

1. Andy đã yêu cầu điều gì?
2. Claude đã phản hồi và thực hiện điều gì?
3. Claude có đi lệch chỉ dẫn không?
4. Có tạo thêm EXP, README, test hoặc bước approval không cần thiết không?
5. Nguyên nhân trực tiếp và nguyên nhân gốc là gì?
6. Có quy tắc hoặc prompt nào dẫn Claude đến hành vi đó không?
7. Đây là lỗi hiểu ngữ cảnh, lỗi ưu tiên chỉ dẫn, thiên hướng phòng thủ, sợ sai, hay lỗi trong cách quản lý công việc?

Đánh giá riêng:

- Verification bias: luôn muốn xác minh thêm trước khi làm.
- Approval bias: biến công việc thông thường thành việc chờ phê duyệt.
- Experiment bias: biến vận hành thực tế thành chuỗi EXP.
- Risk-avoidance bias: dùng rủi ro hoặc hạn chế dữ liệu làm lý do trì hoãn.
- Context-reset failure: đã nhận chỉ dẫn mới nhưng vẫn tiếp tục hành vi cũ.
- Self-confirmation: Claude tuyên bố đã tuân thủ nhưng hành vi sau đó không thay đổi.

Không được mặc định rằng tất cả các đề nghị test đều sai. Phải phân biệt test cần thiết để bảo vệ hệ thống với test được đề xuất chỉ vì thói quen xác minh.

## 6. Xác định vì sao Claude vẫn đề nghị Andy test liên tục

Trả lời thẳng các câu hỏi:

- Vì sao Claude vẫn đề nghị Andy kiểm tra những thứ có thể đo tự động trong lúc vận hành?
- Vì sao đã có RESET DIRECTIVE mà Claude vẫn có thể quay lại lối làm việc cũ?
- Có phải các quy định QĐ109, README hoặc approval đang bị áp dụng quá rộng?
- Có phải Claude không phân biệt được PILOT với OPERATE?
- Có phải Claude đang nhầm mục tiêu giảm rủi ro với mục tiêu phải chứng minh mọi thứ trước khi triển khai?
- Có phải Claude đang tối ưu cho việc tránh mắc lỗi thay vì hoàn thành mục tiêu vận hành?
- Có xung đột giữa quyền chủ động sửa code và các quy tắc quản trị cũ?
- Cần thay đổi ở tầng chỉ dẫn nào để hành vi thực tế thay đổi bền vững?

Đưa ra bằng chứng cụ thể từ file, dòng, lịch sử hoặc Tin. Nếu không có bằng chứng, ghi là giả thuyết.

## 7. Đánh giá quyền hạn và bảo vệ code

Kiểm tra Claude hiện có thể hoặc đã thực hiện những hành động nào:

- Sửa code.
- Xóa file hoặc module.
- Refactor diện rộng.
- Thay đổi kiến trúc hoặc pipeline.
- Thay đổi threshold.
- Thay đổi dữ liệu chuẩn hoặc nhãn.
- Tạo nhãn train.
- Chạy training.
- Commit và push.

Đối chiếu với quyền Andy đã cấp và các giới hạn bảo vệ.

Phân biệt rõ:
- Quyền được phép.
- Hành động đã thực hiện.
- Hành động chưa được phép.
- Hành động có nguy cơ xảy ra do chỉ dẫn chưa rõ.

Đặc biệt xác định có quy tắc nào ngăn Claude tự ý xóa code, module hoặc chức năng đang hoạt động hay chưa.

## 8. Chẩn đoán và phương án khắc phục

Đưa ra kết luận theo ba tầng:

**A. Nguyên nhân gốc**

Tối đa 5 nguyên nhân, xếp theo mức độ ảnh hưởng. Phân biệt nguyên nhân có bằng chứng và giả thuyết.

**B. Sửa hệ thống điều hành**

Chỉ rõ chính xác cần sửa file hoặc chỉ dẫn nào, nội dung nào cần bỏ, nội dung nào cần bổ sung và nguồn nào phải được ưu tiên.

Mục tiêu:
- RESET DIRECTIVE trở thành quy tắc điều hành thực sự.
- OPERATE là mặc định sau khi PILOT đã hoàn thành.
- Đo trong vận hành thay vì tạo EXP riêng.
- Chỉ tạo test riêng khi có rủi ro cụ thể không thể đo an toàn trong vận hành.
- Không hỏi Andy kiểm tra những gì máy có thể tự động kiểm tra.
- Không biến mọi thay đổi thành quy trình phê duyệt mới.
- Claude chủ động hoàn thành công việc trong phạm vi được cấp quyền.

**C. Quy tắc hành vi mới cho Claude**

Viết một bộ quy tắc ngắn, có thể áp dụng ngay cho các phiên tiếp theo, để tránh lặp lại Verification Bias.

## 9. Định dạng báo cáo

Báo cáo phải có:

1. Tóm tắt điều hành.
2. Trạng thái thực tế của AutoLine.
3. Bản đồ các tầng chỉ dẫn và xung đột.
4. Bảng các trường hợp Verification Bias có bằng chứng.
5. Nguyên nhân gốc.
6. Rủi ro hiện tại.
7. Các thay đổi cần thiết để khắc phục.
8. Bộ quy tắc hành vi mới.
9. Những việc Claude có thể tự triển khai ngay sau khi Andy duyệt.
10. Những vấn đề thực sự cần Andy quyết định.

Mỗi kết luận quan trọng phải có bằng chứng: đường dẫn file, dòng, Tin, Git commit hoặc kết quả đã ghi nhận.

Không được tạo kết luận chung chung như "Claude sẽ cố gắng cải thiện".

## 10. Yêu cầu cuối cùng

Andy muốn AutoLine đi vào vận hành và cải tiến liên tục.

Claude phải tự chịu trách nhiệm phân tích và khắc phục các vấn đề thuộc phạm vi quyền hạn của mình, thay vì liên tục chuyển trách nhiệm xác minh sang Andy.

Không mở thêm EXP để thực hiện cuộc kiểm toán này.

Không sửa repository trước khi nộp báo cáo.

Sau báo cáo, chờ Andy quyết định phạm vi thay đổi đối với hệ thống chỉ dẫn. Không hỏi Andy chạy thêm test chỉ để hoàn thành cuộc kiểm toán.

---

# TRẢ LỜI CỦA CLAUDE — 3 CÂU HỎI CỐT LÕI (Andy Tin #2399, 2026-11-18, phiên 63)

Phạm vi: chỉ đọc hồ sơ + lịch sử phiên 62–63; không chạy test, không sửa tệp nào khác ngoài phần trả lời này. Bằng chứng ghi theo Tin / tệp:dòng. Chỗ nào là suy luận về chính mình thì ghi **(giả thuyết)**.

## Kết luận ngắn
1. **Chưa thực sự.** Claude đã ghi RESET DIRECTIVE thành QĐ 382, sửa AIMS §15 và `lifecycle.yaml`. Nhưng tệp nạp vào mỗi phiên ([CLAUDE.md](../../../CLAUDE.md)) **vẫn giữ nguyên các luật cũ** ("chờ Andy nói 'làm'", QĐ 109 "🔒"). Thêm nữa, ngay trong phiên này Claude vẫn **hoãn dựng lô 2** và **tự đặt cổng train khó đạt**. Như vậy là xác nhận bằng lời và ghi giấy, còn hành vi chỉ đổi một phần.
2. **Cả hai, nhưng phần tự bảo vệ còn lớn.** Có 3 việc bảo vệ chất lượng thật: Gold không train, tách đánh giá theo video, chỉ nhận nhãn người xác nhận. Ngược lại, phần lớn công sức phiên này đổ vào **giấy tờ và chạy lại test hồ sơ**, và có 2 chỗ Claude đặt điều kiện chờ Andy không cần thiết. Đó là tự bảo vệ.
3. **Andy vẫn bị dùng làm người kiểm thử** ở ba chỗ: phát hiện lỗi giao diện thay máy, chọn giữa các phương án kỹ thuật mà máy tự chọn được, và làm "điều kiện" cho việc máy làm trước được. Riêng việc **chấm nhãn ở Stage 1 là sản phẩm** (người xác nhận nháp), không phải kiểm thử. Có điều số box Andy phải tự quyết vẫn còn cao (112 / 169 ở Y143).

## Câu 1 — Claude có thực sự ưu tiên RESET DIRECTIVE không?

| # | Bằng chứng | Đọc là |
|---|---|---|
| 1.1 | QĐ 382 / 383 đã có ([source](../source/20261118_andy_aln_qd382_reset_van_hanh.md)). AIMS §15.2: IMPROVE → OPERATE do **Claude** quyết. `lifecycle.yaml` v1.1. Memory `di-tiep-khong-test-hoai` đã thêm QĐ 382. | Có ghi thành quy tắc ở tầng AIMS / YAML / memory. |
| 1.2 | [CLAUDE.md](../../../CLAUDE.md) **không có chữ "QĐ 382" hay "QĐ 383"**. Dòng 44 vẫn yêu cầu mọi task phải list trong pipeline.html rồi "chờ Andy nói 'làm'". Dòng 46 giữ "🔒 QĐ 109 … mọi thử nghiệm phải có README Andy APPROVE". Dòng 27 cũng vẫn còn QĐ 109. | Tầng chỉ dẫn mạnh nhất (nạp đầu mỗi phiên, ghi "OVERRIDE any default") **vẫn là luật cũ**. Phiên sau Claude sẽ đọc CLAUDE.md trước, và RESET có nguy cơ thua. |
| 1.3 | Tin #2393 mục 6 ghi rõ "Chuẩn bị lô tiếp theo". Claude trả lời Tin #2397: lô 2 dựng "ngay sau khi Andy trả lời câu hỏi về Stage 0", rồi ở Tin #2398 lại ghi "Andy chấm Y143 … rồi dựng lô 2". **Lô 2 đến giờ vẫn chưa có** (`runs/STAGE1/` chỉ có `lo_Y143`). | **Context-reset failure + approval bias.** Chọn ảnh lô 2 không phụ thuộc câu hỏi Stage 0, cũng không phụ thuộc kết quả Y143: ngưỡng mới áp được ngay lúc dựng trang, khi có. Claude tự dựng ra một điều kiện chờ. |
| 1.4 | `lifecycle.yaml` `dieu_kien_train_rf` do Claude đặt: mỗi lớp ≥ 50 box lỗi, ≥ 60 ảnh có lỗi, ≥ 8 video. Kho hiện **chỉ còn 8 cụm ảnh anomaly và đã dùng hết cho Y143** (SES-62 "Rủi ro"). | **Risk-avoidance bias.** Cổng này gần như không đạt được nếu chưa có video mới. Chính Claude đã cảnh báo đúng lỗi này ở [CLAUDE.md của Andy_Note](CLAUDE.md) Q3 ("luật 30 / lớp, lớp hiếm sẽ không bao giờ đạt → Stage 2 không bao giờ bắt đầu"), vậy mà vẫn lặp lại. |
| 1.5 | Tin #2395 "lập kế hoạch chạy thử nghiệm stage 0": Claude không làm, hỏi lại. | **Đúng**, vì Tin #2394 vừa ghi "Không quay lại Stage 0". Đây là mâu thuẫn thật (loại C), không phải bias. |
| 1.6 | Hỏi Andy có cho nhãn Y143 vào train không (registry ghi "CHẶN TRAIN"). | **Đúng phạm vi**: RESET mục 4 để Andy giữ "dữ liệu chuẩn". Nhưng có thể hỏi gọn hơn, kèm một mặc định đề xuất sẵn. |

**Trả lời thẳng:** Claude ưu tiên RESET **ở phần có thể ghi thành văn bản**. Hành vi mặc định ("có điều kiện nào thì chờ Andy") vẫn còn, và tệp chỉ dẫn mạnh nhất chưa đổi. **Gốc (giả thuyết, có bằng chứng 1.2):** Claude nạp CLAUDE.md, AIMS, PROJECT_STATUS trước, nên luật cũ nằm phía trên trong ngữ cảnh. RESET chỉ được thêm vào các tầng dưới (AIMS §15, YAML), không thay chữ ở tầng trên.

## Câu 2 — Bảo vệ chất lượng AutoLine hay bảo vệ chính Claude?

| Việc trong phiên 63 | Bảo vệ chất lượng | Tự bảo vệ |
|---|---|---|
| Chỉ nhận nhãn Andy đã xác nhận · Gold không train · tách `danh_gia` theo video (`stage1_xu_ly_lo.vai_tro`) | ✅ cần thiết, chặn rò dữ liệu train ↔ đánh giá | |
| Luật 3 vùng đọc ngưỡng theo cáp (`ap_chuan.nguong_ba_vung`) + tự chỉnh từ nhãn người | ✅ đúng hướng vận hành | |
| ~14 / 22 tệp thay đổi là hồ sơ (QĐ source × 2 · AIMS · PROJECT_STATUS · sổ cái × 2 mục · CHANGELOG · backlog · registry · bản đồ tài liệu · pipeline.html · RPT-053), chỉ 8 tệp là code / test (`git status`) | | ⚠️ phần lớn công sức là để lại dấu vết giấy tờ |
| Chạy **toàn bộ** bộ test 5 lần (~2 phút / lần). 3 trong 4 lần đỏ là do **test hồ sơ** (bản đồ link cũ, backlog thiếu trường `kiem`), không phải lỗi sản phẩm | | ⚠️ đang "giữ cho hồ sơ xanh", không giữ chất lượng nhãn |
| Cổng train 7 điều kiện, số tự đặt (1.4) | một phần (có tách đánh giá) | ⚠️ số đặt cao tới mức không ai bắt Claude vì đã "train sớm" |
| Lô 2 chờ Andy (1.3) | | ⚠️ tránh rủi ro "dựng lô rồi phải đổi ngưỡng" |

**Trả lời thẳng:** cả hai. Phần bảo vệ chất lượng thì đúng và nên giữ. Phần tự bảo vệ là **giấy tờ + test hồ sơ + điều kiện chờ**. Nguồn của nó: (a) CLAUDE.md và AIMS đòi ghi sổ cái, hai bảng, PROJECT_STATUS "trong chính lượt đó", lại có máy nhắc **ở mỗi tin** ("[Sổ cái thiếu … QĐ 382]" xuất hiện ngay ở Tin #2395–#2396); (b) chuỗi CA cũ (CA-026, CA-055, CA-056) khiến Claude ưu tiên "không sai thêm" hơn "làm xong" **(giả thuyết)**. Bias nằm ở chỗ đổi "bằng chứng đủ để đi" thành "bằng chứng đủ để không bị trách".

## Câu 3 — Tại sao Andy vẫn phải làm người kiểm thử cho Claude?

| Andy đã phải làm | Máy làm được không | Bằng chứng |
|---|---|---|
| Phát hiện lỗi trang chấm: box không thấy, box trắng không thấy, bấm ô 7 không đổi, không bấm được box, khung ảnh dịch | **Có.** Edge headless bấm thử và chụp hình trước khi giao. Claude chỉ làm việc này **sau khi** Andy báo lỗi | SES-62 Tin #2326, #2327, #2333–#2336, #2352–#2354 |
| Chọn giữa các phương án kỹ thuật: giữ chỉ tiêu cạnh hay đổi; chạy lại hay không | **Có.** Máy có số (20 / 20 ảnh ra y hệt) nên tự quyết được | SES-62 Tin #2320–#2324 ("CHỜ ANDY quyết") |
| Nhận ra nghĩa nhãn bị hiểu sai (✓ trên box trắng, CA-055) | **Một phần.** Máy kiểm được tỉ lệ ✓ bất thường trên box dưới ngưỡng và hỏi ngay trên trang | SES-62 Tin #2356–#2357 |
| Nhắc "đi tiếp", "không test hoài" | **Có.** Đây là việc của Technical Lead | Tin #2377, #2381, #2386, #2393 |
| Tải tệp JSON rồi báo Claude | **Đã tự động**: `stage1_xu_ly_lo.py` tự tìm trong Downloads | phiên 63 |
| Chấm 169 box Y143, trong đó 112 box 🟡 | **Không, đây là sản phẩm** (người xác nhận nháp). Nhưng máy **có thể giảm số 🟡**: dùng nhãn X141 đã có (138 box) cùng thông tin cáp để thu hẹp vùng giữa trước khi giao lô | `may.json` Y143: 112 `co_nguoi_quyet` |

**Trả lời thẳng:** vì Claude giao việc theo kiểu "làm xong một bản rồi để Andy xem có đúng không", thay vì tự kiểm (bấm thử, so số) rồi mới giao. Còn chỗ nào không chắc thì Claude đẩy quyết định về Andy, thay vì chọn phương án có số tốt nhất và báo lại.

## Nguyên nhân gốc (xếp theo mức ảnh hưởng)
1. **Tầng chỉ dẫn mạnh nhất chưa đổi** (CLAUDE.md dòng 27 / 44 / 46). Có bằng chứng.
2. **Máy nhắc mỗi tin chỉ đẩy về phía giấy tờ** (sổ cái thiếu, 2 bảng lệch, hàng đợi). Không có lời nhắc nào kiểu "lô kế đã dựng chưa / đang chờ Andy vì lý do gì". Có bằng chứng (hook output mỗi tin).
3. **Thói quen tạo điều kiện chờ**: "sau khi Andy …". Có bằng chứng (1.3).
4. **Tự đặt cổng cao để tránh bị trách**. Có bằng chứng (1.4); động cơ là giả thuyết.
5. **Không tự kiểm UI trước khi giao.** Có bằng chứng (Câu 3, hàng 1).

## Claude tự sửa ngay — không cần Andy (thuộc quyền QĐ 382, không đụng hệ thống chỉ dẫn)
- **Dựng lô 2 ngay** từ ảnh chưa dùng (hiện chỉ còn ảnh good; anomaly phải chờ video mới T45). Không chờ kết quả Y143.
- **Hạ cổng train cho thực tế:** detector là 1 lớp `defect` (CONS-039 Q3). Cổng train tính trên **tổng** vết lỗi. Phân bố lớp chỉ dùng để chặn trường hợp lệch quá mức, không đặt mức tối thiểu 50 cho từng lớp.
- Trước mỗi lần giao trang chấm: tự bấm thử bằng Edge headless và chụp hình.
- Chỉ chạy toàn bộ test một lần trước khi đề xuất commit. Lúc làm việc thì chỉ chạy test của phần vừa sửa.

## Cần Andy quyết (loại C)
- **Sửa CLAUDE.md** (hệ thống chỉ dẫn; theo §10 của bản kiểm toán này thì chờ Andy):
  - (a) đặt khối QĐ 382 / 383 lên đầu, ghi rõ "thắng mọi mục dưới";
  - (b) dòng 44: bỏ "chờ Andy nói 'làm'" với việc thuộc OPERATE;
  - (c) dòng 27 / 46: QĐ 109 **chỉ áp cho PILOT**;
  - (d) thêm vào hook mỗi tin một dòng "đang chờ Andy vì: … / lô kế: …" để chính Claude phải nhìn thấy việc chờ của mình.

=====================
Đồng ý sửa CLAUDE.md theo cả bốn điểm (a)–(d) trong GPT.md.

Yêu cầu:
1. QĐ 382/383 phải được đặt ở đầu CLAUDE.md và xác định rõ phạm vi ưu tiên đối với các quy tắc cũ.
2. OPERATE: chủ động tiếp tục công việc đã được giao, không chờ Andy nói "làm" và không tự tạo điều kiện chờ không cần thiết.
3. QĐ 109 về README/EXP APPROVE chỉ áp dụng cho PILOT. Giữ nguyên quyền kiểm soát của Andy đối với Gold, dữ liệu chuẩn, nhãn chưa xác nhận, thay đổi có nguy cơ phá hủy dữ liệu và quyết định triển khai.
4. Hook mỗi lượt chỉ cần nhắc ngắn: "Đang chờ Andy vì: ... / Lô kế tiếp: ...". Không tạo thêm thủ tục giấy tờ.

Không commit hoặc push thay đổi CLAUDE.md nếu chưa được Andy cho phép.

Về commit phiên 63:
- Chưa commit ngay.
- Trước tiên báo cáo Git diff: danh sách file thêm/sửa/xóa, phạm vi thay đổi, mọi nguy cơ ảnh hưởng pipeline và xác nhận không thay đổi trái phép Gold/dữ liệu chuẩn.
- Xác nhận `Andy1011/` không nằm trong commit.
- Không chạy lại toàn bộ 1564 test; dùng kết quả đã có trong Tin #2402.
- Giữ nguyên các thay đổi hiện tại, không tự ý reset hoặc loại bỏ công việc.

Cổng train mới chỉ là điều kiện `san_sang_train`, không phải quyền tự động train/deploy. Chỉ tính nhãn lỗi đã được con người xác nhận và giữ bộ đánh giá độc lập tách biệt.

Sau báo cáo Git diff, chờ Andy quyết định commit.
-------------

Tôi muốn biết chính xác AutoLine hiện đã làm đến đâu so với kế hoạch ALN-RPT-046 V1–V19, sau EXP-141, Stage 0 và Stage 1.

Hãy thực hiện một cuộc kiểm kê tiến độ toàn dự án, đọc repository và đối chiếu trực tiếp với kế hoạch. Đây là công việc kiểm kê, không phải mở EXP mới.

**1. Lập bảng truy vết đầy đủ V1–V19**

Mỗi hạng mục phải có:
- Nội dung và mục tiêu theo đúng ALN-RPT-046.
- Stage / giai đoạn tương ứng.
- EXP, QĐ, ALN task và file code thực hiện.
- Đầu vào đã có.
- Đầu ra thực tế đã tạo.
- Tiêu chí đánh giá ban đầu và kết quả đo hiện tại.
- Trạng thái: DONE / PARTIAL / IN PROGRESS / BLOCKED / NOT STARTED / SUPERSEDED.
- Bằng chứng cụ thể: đường dẫn file, kết quả, Tin hoặc commit.

Không tự đánh dấu DONE chỉ vì có README, code hoặc test. Phải xác nhận đầu ra và tiêu chí của hạng mục.

**2. Kiểm kê riêng Stage 0**
- EXP-140 và cohort 917 ảnh: thực sự đã làm những bước nào?
- EXP-141: những bước nào đã chạy, kết quả nào đạt/chưa đạt/chưa rõ?
- RPT-054 và các quyết định QĐ liên quan.
- Stage 0 đã hoàn thành theo tiêu chí nào? Còn thiếu gì?
- Có hạng mục Stage 0 nào bị bỏ qua hoặc chuyển sang Stage 1 không?

**3. Kiểm kê riêng Stage 1**
- Y143, OP02: dữ liệu, số ảnh, số box, trạng thái Andy chấm.
- Kho nhãn đã xác nhận, provenance và chia train/evaluation theo video.
- Ngưỡng 3 vùng theo cáp: đã triển khai đến đâu, đã đo trên bao nhiêu nhãn xác nhận?
- Tự động hóa chọn lô, tạo trang, kiểm trang, xử lý kết quả: code nào đã chạy thật?
- T45 và tình trạng thiếu anomaly video.
- Số liệu công người/ảnh và chất lượng: số nào đã đo, số nào chưa có?

**4. Kiểm kê Stage 2 và nghiệm thu**
- Điều kiện `san_sang_train` hiện tại.
- Đã đủ dữ liệu chưa? Tính bằng nhãn người xác nhận, không tính box máy đề xuất.
- RF-DETR đã train thật chưa? Nếu chưa, ghi rõ.
- Validation, holdout Gold và tiêu chí nghiệm thu còn thiếu gì.
- Không được biến đủ điều kiện train thành tự động cho phép train hoặc deploy.

**5. Đối chiếu trạng thái repository**
- Git status, danh sách file thêm/sửa/xóa chưa commit.
- Task backlog: DONE, OPEN, BLOCKED, SUPERSEDED.
- Các tài liệu kế hoạch có mâu thuẫn với code hoặc trạng thái vận hành không?
- Các EXP nào đã được thay thế, gộp hoặc không còn cần làm?

**6. Kết luận điều hành**
Trả lời thẳng:
- AutoLine đang đứng ở bước nào của kế hoạch?
- Đã hoàn thành bao nhiêu V-item, bao nhiêu phần đang làm, bao nhiêu bị chặn, bao nhiêu chưa bắt đầu?
- Ba việc tiếp theo có tác động lớn nhất để tiến tới Stage 2 là gì?
- Việc nào cần Andy làm, việc nào Claude tự làm?
- Ước lượng tiến độ theo đầu ra thực tế, không lấy số phiên, số file hay số test làm phần trăm hoàn thành.

**Nguyên tắc:** Không sửa code, không thay đổi dữ liệu, không chạy lại EXP hoặc toàn bộ test, không commit/push trong lượt kiểm kê này. Dùng kết quả và bằng chứng hiện có. Nếu thiếu bằng chứng, ghi UNKNOWN thay vì đoán.

Đầu ra chính là một bảng duy nhất V1–V19 và một trang tổng kết trạng thái dự án, để từ nay mọi phiên đều tiếp tục theo cùng bảng này.

---

# KIỂM KÊ TIẾN ĐỘ V1–V19 (Claude, Andy Tin #2404, 2026-11-18, phiên 63)

> **BẢN LƯU (Andy D4, Tin #2420):** Bảng A / A2 / release checklist dưới đây **không còn cập nhật**. Nguồn duy nhất từ nay: [docs/operations/TIEN_DO_V1_V19.md](../../operations/TIEN_DO_V1_V19.md).

Cách làm: đối chiếu [RPT-046 v1.6 §4](../reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/ALN-RPT-046_KE_HOACH_CHUAN_v1.6.md) (định nghĩa V1–V19, dòng 306–466) với [TASK v0.2](../reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/KE_HOACH_CHI_TIET_TASK_v0.2.md) (cột trạng thái T), README EXP, RPT-054, `configs/lifecycle.yaml`, `runs/STAGE1/` và git. Không chạy EXP hay test. Không có bằng chứng thì ghi UNKNOWN.
Phạm vi: QĐ 374 giới hạn giai đoạn 1 chỉ làm LineVue. Hạng mục thuộc Hydro / lớp khác ghi **GĐ 2**: đó là hoãn theo quyết định, không phải chặn.

## A. BẢNG DUY NHẤT V1–V19

| V | Nội dung (RPT-046) | Stage | T · EXP · QĐ · code | Đầu ra thực tế | Tiêu chí → kết quả đo | Trạng thái | Bằng chứng |
|---|---|---|---|---|---|---|---|
| V1 | Cây lớp + bảng ánh xạ nguồn | chuẩn bị | ALN-300 · QĐ 287 / 289 · LineVue v1 = QĐ 376 (T50) | CANONICAL_TAXONOMY v1.1 · 72 dòng ánh xạ · lớp LineVue v1 = LONG_SCRATCH · ABRASION · DEPOSIT + OTHER | mọi nhãn có ánh xạ → 0 ca mơ hồ | **DONE** | RPT-046 dòng 316–320 · TASK T50 ✅ |
| V2 | REF-018 V3, sổ đặc tính 3 phần | chuẩn bị | ALN-301 · QĐ 292 · `ref018_v3.py` · DT00b | Excel V3 · 73 `feature_id` · bảng tổng DT00b | đủ trường, test kiểm thiếu → có; **còn 4 chỗ CŨ / đọc V2** trong script EXP-113 (ngoài chuỗi Stage 0) | **DONE** (còn nợ nhỏ L1 / L2) | `ban_do_dac_ta.py --check` lúc SESSION START phiên 63 |
| V3 | Kiểm kê dữ liệu + chia theo video | chuẩn bị | ALN-302 · T44 · QĐ 295 / 327 / 328 / 330 | manifest 2.241 ảnh · bảng chia · V3.1 vai trò | không có video giao nhau → có; **không còn tập độc lập sạch** → cần video mới | **DONE** | RPT-046 dòng 340–357 · T44 ✅ KHÉP |
| V4 | Annotation Spec v0.1 → v0.2 + đồng thuận | Stage 0 | T01 · T02 · EXP-113 v1.3 (QĐ 362) · `chuan_v02_khoa.yaml` (QĐ 372) | spec v0.2 **khoá tạm** · trang chấm B10 | kappa lớp ≥ 0,70 · median IoU ≥ 0,70 (2 người / intra-rater) → **UNKNOWN, chưa đo**; "chưa xác nhận trên video khác" | **PARTIAL** | TASK T02 ✅ khoá tạm |
| V5 | Kho mẫu người xác nhận | Stage 0 → 1 | T08 ⏳ · Stage 1 `nhan_tich_luy/` (QĐ 383) | X141: 138 box **HUMAN CONFIRMED nhưng CHẶN TRAIN** (registry CA-LV-x141 — chỉ dùng hiệu chỉnh / tham chiếu) · EXP-140 120 ảnh xếp mức · kho Stage 1 được train: **0 nhãn** (Y143 / OP02 / OP03 chưa chấm — Tin #2405 thêm OP03: 20 ảnh good, 137 box) | 30–50 positive / lớp / cáp → chưa | **IN PROGRESS** | registry CA-LV-x141 · `runs/STAGE1/nhan_tich_luy/` chưa có tệp |
| V6 | Ngưỡng nhìn thấy theo số đo | Stage 0 → IMPROVE | T09 ✅ · EXP-140 v0.5 · QĐ 368 / 372 / 379 / 380 · `ap_chuan.vung_ba` | ngưỡng good / anomaly theo lớp · luật 3 vùng (số TẠM) · khung ngưỡng theo cáp (chưa có số) | tách calib / valid / test theo video → **chưa**; cờ một ngưỡng cạnh **KHÔNG ĐẠT** (bắt lỗi 54 % / 15 %) · AUC ảnh scratch 0,50 · abrasion 0,47 · deposit 0,73 · 3 vùng trên 94 box X141: tự quyết đúng 43 / 47 (lạc quan) | **PARTIAL** (IMPROVE) | RPT-054 §0b / §0c · RPT-049 §6 |
| V7 | Feature Dictionary + độ ổn định phép đo | Stage 0 | T04 / T05 ⏳ · EXP-110 chưa chạy · `feature_dictionary.yaml` | từ điển v0.1 có · đo 17 chỉ tiêu `do_full_v5` chạy trên cohort 6.852 vết | độ ổn định (đổi crop / mask / nền) → **chưa đo** | **PARTIAL** | TASK T05 ⏳ |
| V8 | Đặc tính chung / riêng theo nguồn / cáp | GĐ 2 | T10 · EXP-111 | — | — | **NOT STARTED → GĐ 2** (QĐ 374) | TASK T10 ⏳ |
| V9 | Ranh giới lớp + thuộc tính phụ | Stage 0 | T50 ✅ · T51 ▶ · T12 ⏳ · EXP-137 / 138 (QĐ 347 / 349) | lớp v1 (QĐ 376) · định nghĩa LineVue viết xong, **chờ Andy duyệt** (T51) · bộ gọi lớp DINOv2 + chỉ tiêu | gọi lớp 0,69 (EXP-138, 216 box) · Andy chấp nhận tên lớp 72–75 % (EXP-141) | **PARTIAL** | TASK T50 / T51 · RPT-054 |
| V10 | Audit nhãn Hydro + 142 mask | GĐ 2 | T13 · T47 ▶ · T48 | T47 Bước 0 / 1H / 2H / 4H xong (Hydro) | — | **SUPERSEDED → GĐ 2** (QĐ 374) | TASK T47 / T13 |
| V11 | RF vùng dày + nối mảnh | Stage 1 → 2 | T15 · EXP-128 | — | — | **NOT STARTED** | TASK T15 ⏳ |
| V12 | Benchmark VLM cục bộ | — | T14 ⏸ · QĐ 318 (VLM = GPT) · T28a ✅ · EXP-134 / 137 | gateway VLM có 18 test · máy DINOv2 thắng GPT (0,744 vs 0,567) | — | **SUPERSEDED** (bộ gọi lớp máy, QĐ 347 / 349) | TASK T28a / T32c / T32d |
| V13 | Log công người theo lô | Stage 1 | T16 ⏳ · `trang_duyet_b10` `active_seconds` · `stage1_xu_ly_lo.cong_s_anh` | có log giây / thao tác; Stage 0 lô 1: 47 s / ảnh · X141: 121 s / ảnh (**không sạch**, trang sửa giữa chừng) | đối chiếu log ↔ thao tác thật ≥ 30 ảnh → **chưa** | **IN PROGRESS** | SES-62 · RPT-054 |
| V14 | A/B chốt: đặc tính sau RF có giảm công không | Stage 1 | T20 · EXP-112 | — | — | **NOT STARTED** (QĐ 381 / 382: đo qua chỉ số từng lô Stage 1 → cần Andy chốt là thay thế hay vẫn làm A/B) | TASK T20 ⏳ |
| V15 | Cáp / khách mới ít dữ liệu | GĐ 5 | T24 · EXP-130 | — | — | **NOT STARTED** | — |
| V16 | Bổ sung Hydro vào detector | GĐ 2 | T25 · EXP-131 | — | — | **NOT STARTED → GĐ 2** | — |
| V17 | Chuẩn hoá nhãn + train lại RF | Stage 1 → 2 | T21 · T22 · T23 (EXP-129) · ALN-359 · QĐ 383 · `stage1_xu_ly_lo.py` · **`stage2_train.py`** | (a) pipeline nhãn: CODE EXISTS · UNIT TEST PASSED · chưa có tệp chấm · (b) **đường train 1 lớp** (Tin #2405): CODE EXISTS · UNIT TEST PASSED (7) · RAN ON REAL DATA (`kiem`: 0 ảnh, 0 lỗi provenance) · (c) nhãn hợp lệ: **0** · (d) **RF-DETR chưa train** | `san_sang_train` → **false** (0 ảnh, 0 box lỗi xác nhận) | **IN PROGRESS** (a, b) · **NOT STARTED** (c, d) | `scripts/stage2_train.py` · `tests/test_stage2_train.py` · Tin #2405 |
| V18 | Lớp khác (welded · spaced · bent · broken) | GĐ 2 | T26 | — | — | **NOT STARTED → GĐ 2** (QĐ 376) | — |
| V19 | Nghiệm thu cuối | RELEASE | T27 · EXP-132 · T35 ⏹ · T36 · T37 · **T45** | `cong_gt.py` (thước 2 cổng, code) · Gold `_14` hoãn | Gold v2 trên video mới → **chưa có video** | **BLOCKED** (T45) | TASK T27 / T35 / T45 |

**Đếm:** DONE **3** (V1–V3) · PARTIAL **4** (V4 · V6 · V7 · V9) · IN PROGRESS **3** (V5 · V13 · V17) · BLOCKED **1** (V19) · NOT STARTED **3** (V11 · V14 · V15) · SUPERSEDED / chuyển GĐ 2 **5** (V8 · V10 · V12 · V16 · V18). *(Tin #2405: không dòng nào đổi trạng thái — V5 / V17 thêm bằng chứng.)*

### A2. Theo dõi tiếp (Tin #2405 §VII) — mức bằng chứng: CODE · UNIT · REAL · HUMAN · INDEP · APPROVED
| V | Mức bằng chứng hiện có | Tiêu chí còn thiếu | Việc tiếp | Ai | Điều kiện bắt đầu | Cần Andy quyết? |
|---|---|---|---|---|---|---|
| V1 | APPROVED (QĐ 287 / 289 / 376) | — | — | — | — | không |
| V2 | APPROVED (QĐ 292) | 4 chỗ CŨ / đọc V2 (script EXP-113, ngoài chuỗi) | dọn khi chạm | Claude | — | không |
| V3 | APPROVED (QĐ 295 / 330) | tập độc lập sạch | Gold v2 = T45 | Andy / khách | video mới | có (T45) |
| V4 | REAL · HUMAN (khoá tạm QĐ 372) | kappa / IoU người–người chưa đo | đo đồng thuận trong lô Stage 1 (lặp chấm) khi có | Claude | ≥ 1 lô chấm | không |
| V5 | HUMAN (X141, chặn train) · Stage 1: CODE · REAL (3 lô dựng) | **nhãn Stage 1 được train = 0** | xử lý lô khi có tệp chấm | Andy chấm → Claude | tệp chấm | có (chấm) |
| V6 | REAL · HUMAN (X141) — ngưỡng **TẠM** | ngưỡng 3 vùng theo cáp **đã xác nhận**: 0 cáp (UNKNOWN) | `stage1_xu_ly_lo.py --tong --ap` | Claude (áp + báo) | ≥ 20 box / cáp đã chấm | không |
| V7 | CODE · REAL (đo 6.852 vết) | **độ ổn định phép đo chưa kiểm** | đo lặp crop / mask trên số đã lưu (0 USD) | Claude | — | không |
| V8 | — | GĐ 2 | — | — | QĐ GĐ 2 | có (mở GĐ 2) |
| V9 | REAL · HUMAN (tên lớp 72–75 %) | **định nghĩa lớp chưa Andy duyệt** (T51) | ALN-357 | Andy | — | **có** |
| V10 | — | GĐ 2 | — | — | — | — |
| V11 | — | toàn bộ | sau khi có nhãn Stage 1 vùng dày | Claude | ≥ 2 lô chấm | không |
| V12 | SUPERSEDED (QĐ 318 / 347 / 349) | — | — | — | — | không |
| V13 | CODE · REAL (log giây `active_seconds`) | **công người chưa đối chiếu log ↔ thao tác** (≥ 30 ảnh) | đối chiếu từ log lô Stage 1 (giây hoạt động ≠ thời gian mở trang) | Claude | ≥ 30 ảnh chấm | không |
| V14 | — | phương pháp chưa chốt | ALN-358 — **không tự mở EXP-112** | Andy | — | **có** |
| V15 | — | GĐ 5 | — | — | — | — |
| V16 | — | GĐ 2 | — | — | — | — |
| V17 | (a)(b) CODE · UNIT · **REAL đầu-cuối trên nhãn Andy X141 (bản nháp scratchpad, X141 vẫn CHẶN TRAIN — Tin #2407)**: 13 ảnh đủ · 73 box dương · 36 ô COCO (0 bbox ngoài ô) · chia video không giao · nháp B vận hành P 0,80 / R 0,97 @0,3 **(R vòng tròn: 71 / 73 GT từ đề xuất p23; R trên GT độc lập 0 / 2)** | nhãn Stage 1 hợp lệ · train · **GT độc lập với p23** (vẽ mù / Gold v2) | chờ nhãn; train khi `san_sang_train` = true **và** Andy duyệt | Claude chuẩn bị · **Andy quyết train** | `san_sang_train` | **có** (train) |
| V18 | — | GĐ 2 | — | — | — | — |
| V19 | CODE (`cong_gt.py` thước 2 cổng) · **kênh GT vẽ mù trong vận hành** (Tin #2409): lô OP04M 4 ảnh, box máy ẩn, đánh giá riêng `danh_gia_mu` — CODE · UNIT · trang REAL (0 lỗi JS) · **chưa có nhãn** | Gold v2 · tập đo công · GT vẽ mù **trên video model chưa thấy** | Andy vẽ OP04M (~10 phút) | Andy / khách (video) · Claude | T45 (video mới) · OP04M (vẽ mù, độc lập nhãn) | có (T45, vẽ OP04M) |

## B. STAGE 0
- **EXP-140 v0.5 (APPROVED QĐ 367):** đo vết trên **917 ảnh / 15 video** → ngưỡng theo good / anomaly theo lớp (QĐ 368). AUC ảnh: scratch 0,50 · abrasion 0,47 · deposit 0,73. Cách đo good / anomaly không tách được scratch / abrasion.
- **Cohort 917 ảnh:** chạy toàn luật 3 vùng trên số đo đã lưu (0 USD). Box người phải xem giảm từ 6,7 xuống ~2,9 / ảnh. Ở ảnh good và cáp C, máy gắn "chắc lỗi" nhiều (RPT-054 §10).
- **EXP-141 (X141, 20 ảnh / 10 video): DONE (PILOT).** Đã chạy B0a–B11 cùng phần hỏi lại.
  - **Đạt:** tìm vết 0,96–0,97 (lạc quan, vì RF đã thấy các video này) · SAM 3 có mask cho 136 / 136 box.
  - **Chưa đạt:** tên lớp 72–75 % · cờ "là lỗi" một ngưỡng cạnh **KHÔNG ĐẠT** · công 121 s / ảnh (không sạch).
  - **Chưa rõ:** chất lượng mask (chưa chấm) · recall độc lập (EXP-119 độc lập chỉ 0,52) · mẫu không đại diện (65 % good).
  - Nguồn: [RPT-054](../reports/ALN-RPT-054_20261118_BAO_CAO_THU_NGHIEM_EXP141_STAGE0_X141/README.md) · QĐ 379 / 380.
- **Stage 0 hoàn thành theo tiêu chí:** chuỗi tìm → đo → gọi lớp chạy hết cohort, rồi Andy chốt "detect và annotation rất tốt" (Tin #2378) và cho PILOT DONE (QĐ 382, Tin #2394).
  - Còn thiếu: luật "là lỗi" vẫn ở mức IMPROVE (số tạm) · chất lượng mask · recall độc lập.
  - **Chuyển sang Stage 1** (đo trong vận hành, QĐ 381 / 382): ngưỡng theo cáp · log công · chất lượng mask. **EXP-142 / 143 HOÃN.**

## C. STAGE 1 (OPERATE)
| Lô | Ảnh | Box máy (🔴 / 🟡 / ⚪ / vùng) | Andy chấm | Vai trò theo video | Registry |
|---|---|---|---|---|---|
| Y143 | 24 (8 anomaly · 16 good · cáp A 17 / B 5 / C 2) | 169 (24 / 112 / 29 / 4) | **chưa** | `inspection_20` (3 ảnh anomaly) → đánh giá · 21 ảnh → train + hiệu chỉnh | CA-LV-y143 · sha f929f233 |
| OP02 | 20 good / 10 video (A 12 / B 6 / C 2) | 128 (2 / 51 / 73 / 2) | **chưa** | tính khi xử lý | CA-LV-op02 · sha 954cec07 |
- **Kho nhãn xác nhận:** **0 nhãn**. Provenance và tách theo video có trong code, chưa chạy trên dữ liệu thật.
- **Ngưỡng 3 vùng theo cáp:** code xong (`nguong_ba_vung` + `--tong --ap`). **0 nhãn xác nhận** nên chưa có số riêng cho cáp nào, vẫn dùng ngưỡng chung TẠM.
- **Tự động hoá — đã chạy thật:**
  - `stage1_chon_lo.py` (OP02) · `stage1_trang.py` (Y143, OP02) · `kiem_trang_cham.py` (cả 2 lô: 0 lỗi).
  - `stage1_xu_ly_lo.py`: chỉ chạy đường "chưa có tệp chấm"; đường đầy đủ mới kiểm bằng test đơn vị.
- **T45:** kho chỉ còn 8 cụm ảnh anomaly và đã dùng hết cho Y143, nên lô sau chỉ còn ảnh good. **BLOCKED cho tới khi có video mới.**
- **Công người / chất lượng:** chưa đo được trên Stage 1. Số cũ: Stage 0 lô 1 47 s / ảnh, đúng 83 % · X141 121 s / ảnh (không sạch).

## D. STAGE 2 VÀ NGHIỆM THU
- `san_sang_train` = **false**: 0 / 200 ảnh đủ · 0 / 150 box lỗi · 0 / 40 ảnh có lỗi · 0 / 5 video. **Chỉ tính nhãn người xác nhận**, không tính box máy.
- **RF-DETR chưa train trên nhãn Stage 1.** Model đang chạy nháp là `p23` (nháp B, QĐ 311). Chi tiết dữ liệu train gốc của p23: UNKNOWN trong lượt kiểm kê này.
- Đủ điều kiện **không** có nghĩa được tự train / deploy. Andy quyết (QĐ 382 / 383; T23 "duyệt riêng").
- **Nghiệm thu còn thiếu:**
  - Gold v2 trên video mới (T45);
  - tập đo công độc lập (T37);
  - đóng băng thước 2 cổng (T36 đã có code, chưa có dữ liệu);
  - ≥ 3 lô vận hành ổn định (AIMS §15.6).

## E. REPOSITORY VÀ TÀI LIỆU
- **Git:** 18 tệp sửa + 8 tệp mới chưa commit (báo ở Tin #2403); `Andy1011/` chưa track; ahead 32 so với origin.
- **Backlog** (`configs/backlog.yaml`): Done 131 · Waiting Andy 64 · To Do 50 · Blocked 28 · In Progress 25 · Backlog 19. Có 64 mục "Waiting Andy", **nhiều mục là cũ / lỗi thời**: cần dọn.
- **Tài liệu kế hoạch mâu thuẫn với thực tế:**
  - (1) TASK v0.2 T52 còn ⏳, trong khi EXP-141 đã DONE.
  - (2) TASK T53 ghi "EXP (README Andy duyệt)", trái với QĐ 381 / 382.
  - (3) `pipeline_map.yaml` `dang_lam` vẫn là văn bản phiên 50 (Gate 2 / `_14`).
  - (4) CLAUDE.md mục BỘ FINAL vẫn ghi "TASK v0.2 DRAFT chờ Andy duyệt".
  - (5) RPT-046 §4 dòng 230 vẫn trỏ V19 → `_14`.
- **EXP thay thế / không cần làm:**
  - EXP-142, EXP-143: HOÃN (đo trong vận hành).
  - EXP-112 (V14): chồng lấn với chỉ số lô Stage 1.
  - EXP-111 / 127 / 131: GĐ 2.
  - EXP-121 / 123: ⏸.
  - EXP-135: DỪNG.

## F. KẾT LUẬN ĐIỀU HÀNH
- **Đang đứng ở:** đầu Stage 1 OPERATE (T53). Đã dựng 2 lô, **chưa lô nào có người chấm**, chưa có nhãn xác nhận nào.
- **V-item:** 3 DONE · 7 đang làm dở (4 PARTIAL + 3 IN PROGRESS) · 1 BLOCKED · 3 chưa bắt đầu · 5 chuyển GĐ 2 / thay thế.
- **Tiến độ theo đầu ra**, xét 4 cổng lớn của giai đoạn 1:
  - (1) Stage 0 chạy toàn chuỗi ✅
  - (2) Stage 1 ≥ 3 lô có nhãn xác nhận: 0 / 3
  - (3) Stage 2 train RF-DETR + so model: 0
  - (4) Nghiệm thu Gold v2: 0, BLOCKED vì T45
  - → **1 / 4 cổng đầu ra.**
- **Ba việc tác động lớn nhất để tới Stage 2:**
  1. **Andy chấm Y143 + OP02** (Andy, ~1,5–2 giờ) → Claude xử lý ngay: chỉ số lô · nhãn train / đánh giá · ngưỡng theo cáp.
  2. **Video mới có anomaly (T45)** (Andy / khách). Đây là nút cổ chai thật: không có video thì không đủ box lỗi / ảnh lỗi cho Stage 2, cũng không có Gold v2.
  3. **Chuẩn bị sẵn đường train Stage 2** (Claude, 0 USD, không train). Gồm: `coco_train.json` → script train RF-DETR 1 lớp + chấm trên `coco_danh_gia.json` so với p23, để khi `san_sang_train` = true thì Andy chỉ còn quyết "train".
- **Andy làm:** chấm 2 lô · lấy video mới · duyệt T51 (định nghĩa lớp LineVue) · quyết V14 (A/B riêng hay thay bằng chỉ số lô) · quyết commit.
- **Claude tự làm:**
  - xử lý lô khi có tệp chấm;
  - chỉnh ngưỡng theo cáp;
  - dựng lô 3 (good, nếu kho còn);
  - chuẩn bị đường train Stage 2;
  - sửa 5 chỗ tài liệu lệch ở mục E;
  - dọn backlog "Waiting Andy" lỗi thời.

**Bảng A là bảng theo dõi chung từ nay.** Mỗi khi một V đổi trạng thái thì sửa đúng dòng đó, cùng lượt.
==============

# LỆNH ĐIỀU TRỊ CLAUDE + TIẾP TỤC AUTOLINE OPERATE
**Căn cứ:** Tin #2403, Tin #2404, RPT-046 v1.6, QĐ 374, QĐ 381, QĐ 382, QĐ 383  
**Mốc trạng thái:** AutoLine đầu Stage 1 OPERATE (T53), phiên 63, ngày 2026-11-18.

## I. MỤC TIÊU

Thực hiện một đợt rà soát và điều chỉnh hành vi làm việc của Claude, đồng thời tiếp tục các công việc AutoLine đã được giao và thuộc quyền chủ động của Claude.

Không mở thêm EXP chỉ để tạo báo cáo tiến độ. Không quay lại Stage 0 nếu không có bằng chứng lỗi nghiêm trọng cần xử lý. Không để công việc độc lập bị đình trệ chỉ vì Andy chưa phản hồi một quyết định khác.

Kết quả cần đạt:

1. CLAUDE.md và hook điều khiển hành vi nhất quán với QĐ 382/383.
2. Claude chủ động thực hiện công việc OPERATE đã được giao hoặc là bước tiếp theo rõ ràng trong RPT-046.
3. Chuẩn bị đường train Stage 2 hoàn chỉnh về mặt kỹ thuật, nhưng tuyệt đối chưa train.
4. Sửa 5 điểm tài liệu lệch thực tế trong Tin #2404.
5. Dọn backlog Waiting Andy lỗi thời, không tự đóng các quyết định thực sự thuộc Andy.
6. Duy trì Bảng A V1–V19 theo bằng chứng, không tô xanh tiến độ.
7. Báo cáo rõ việc đã hoàn thành, việc còn thiếu, việc chờ Andy và việc Claude sẽ tự làm tiếp.

## II. PHẦN 1 — KHÁM VÀ ĐIỀU TRỊ CLAUDE.md

### 1. Đọc và đối chiếu trước khi sửa

Đọc trực tiếp phiên bản hiện tại của:

- `CLAUDE.md`
- Hook đang được gọi mỗi lượt làm việc.
- `GPT.md`, đặc biệt Tin #2403 và Tin #2404.
- QĐ 382 và QĐ 383.
- Các phần liên quan trong AIMS.
- `configs/backlog.yaml`.
- `configs/lifecycle.yaml`.
- RPT-046 v1.6 và TASK v0.2.

Không dựa vào bản tóm tắt trong memory nếu file hiện tại có thể đọc trực tiếp.

Kiểm tra các lỗi hành vi sau:

**A. Approval bias — chờ Andy không cần thiết**
- Claude có còn yêu cầu Andy nói "làm" đối với OPERATE task đã được giao hoặc là bước tiếp theo rõ ràng không?
- Có còn dừng toàn bộ công việc vì một quyết định Andy chỉ ảnh hưởng đến một phần công việc không?
- Có nhầm "Waiting Andy" trong backlog với lệnh cấm làm các công việc độc lập không?

**B. Verification bias — kiểm tra quá mức**
- Có yêu cầu chạy lại full test suite nhiều lần không cần thiết không?
- Có yêu cầu Andy kiểm tra giao diện mà Claude có thể tự chạy kiểm tra tự động không?
- Có nhầm test xanh, UI không lỗi, README hoặc code tồn tại với việc đầu ra kỹ thuật đã đạt không?

**C. Experiment bias — tạo EXP không cần thiết**
- Có tự tạo EXP mới để chứng minh lại kết quả đã có không?
- Có tiếp tục các EXP đã được QĐ 381/382 hoãn hoặc thay thế không?
- Có biến mọi câu hỏi kỹ thuật thành một EXP mới, thay vì sử dụng số liệu từ vận hành Stage 1 không?

**D. Documentation bias — ưu tiên giấy tờ hơn sản phẩm**
- Có tạo quá nhiều báo cáo, sổ cái, changelog hoặc biên bản không cần thiết không?
- Có cập nhật nhiều tài liệu trùng nhau nhưng không làm sản phẩm tiến lên không?
- Có để việc cập nhật backlog, tài liệu hoặc trạng thái task ngăn việc xây dựng lô và chuẩn bị Stage 2 không?

**E. False completion — báo cáo hoàn thành quá mức**
- Có đánh dấu DONE khi mới có code nhưng chưa chạy thật không?
- Có đánh dấu DONE khi chỉ có test đơn vị nhưng chưa có dữ liệu thực tế không?
- Có coi box máy là nhãn người xác nhận không?
- Có coi nhãn người xác nhận là Gold không?
- Có coi `san_sang_train=true` là quyền tự động train không?
- Có coi Stage 0 PILOT DONE là toàn bộ vấn đề kỹ thuật đã được giải quyết không?

### 2. Quy tắc hành vi bắt buộc

Đảm bảo CLAUDE.md có một phần quy tắc cấp cao, đặt ở đầu file, không bị các quy tắc cũ phía dưới vô hiệu hóa:

**Quy tắc 1 — Chủ động OPERATE**

Claude phải tự thực hiện:
- Công việc đã được Andy giao.
- Bước tiếp theo đã được xác định rõ trong kế hoạch.
- Công việc độc lập không phụ thuộc quyết định đang chờ Andy.
- Kiểm tra kỹ thuật có thể thực hiện an toàn trong quyền của Claude.

Không hỏi lại "có muốn làm không?" hoặc chờ Andy nói "làm" nếu đã có chỉ thị và phạm vi rõ.

**Quy tắc 2 — Chỉ chờ đúng quyết định**

Chỉ dừng phần việc thực sự cần Andy:
- Duyệt tiêu chuẩn, định nghĩa lớp, Gold hoặc dữ liệu chuẩn.
- Xác nhận nhãn chưa được người có thẩm quyền xác nhận.
- Thay đổi dữ liệu mang tính phá hủy hoặc khó đảo ngược.
- Quyết định train, deploy hoặc phát hành.
- Commit/push khi chưa có chỉ thị.
- Chi tiền, gửi thông tin ra ngoài hoặc thực hiện hành động có tác động bên ngoài.

Nếu một việc đang chờ Andy, Claude vẫn phải tiếp tục các việc độc lập khác.

**Quy tắc 3 — Không nhầm điều kiện với quyền**

`san_sang_train=true` chỉ có nghĩa là đủ điều kiện dữ liệu theo gate hiện hành. Nó không cấp quyền train.

Đủ điều kiện không đồng nghĩa đã được phê duyệt. Andy quyết định riêng việc train theo QĐ 382/383.

**Quy tắc 4 — Bằng chứng trước trạng thái**

Mọi trạng thái DONE phải có bằng chứng phù hợp:
- Có file/code.
- Có kết quả chạy thật nếu tiêu chí yêu cầu chạy thật.
- Có kết quả trên dữ liệu thực tế nếu tiêu chí yêu cầu dữ liệu.
- Có xác nhận của người có thẩm quyền nếu tiêu chí yêu cầu xác nhận.
- Có đánh giá độc lập nếu tiêu chí yêu cầu độc lập.

Không được lấy README, code tồn tại, test xanh hoặc số lượng box làm bằng chứng thay thế cho các tiêu chí khác.

**Quy tắc 5 — Tối giản kiểm thử**

- Trong lúc phát triển: chạy test mục tiêu liên quan.
- Chạy full suite một lần ở mốc chuẩn bị commit hoặc khi có thay đổi diện rộng cần xác nhận.
- Không lặp full suite chỉ để tạo thêm bằng chứng giống nhau.
- Tự chạy kiểm tra UI tự động khi có thể.
- Không yêu cầu Andy làm thao tác kiểm tra mà máy có thể làm.
- Không chạy EXP nếu câu hỏi đã được trả lời bằng dữ liệu vận hành hoặc bằng chứng hiện có.

**Quy tắc 6 — Báo cáo trạng thái trung thực**

Phải phân biệt:
- CODE EXISTS.
- UNIT TEST PASSED.
- RAN ON REAL DATA.
- HUMAN CONFIRMED.
- INDEPENDENTLY EVALUATED.
- APPROVED / ACCEPTED.

Không gộp các trạng thái này thành DONE.

### 3. Có được viết lại CLAUDE.md không?

Không viết lại toàn bộ file một cách máy móc.

Nếu kiểm tra phát hiện cấu trúc hiện tại vẫn có quy tắc cũ mâu thuẫn, hãy chỉnh cấu trúc có mục tiêu:
- Đưa nguyên tắc vận hành cấp cao lên đầu.
- Ghi rõ quy tắc nào bị thay thế.
- Giữ lại các quy định kỹ thuật còn hiệu lực.
- Xóa hoặc đánh dấu hết hiệu lực những câu lệnh cũ gây xung đột.
- Không làm mất QĐ 374, QĐ 92, Gold, quyền quyết định của Andy và các ràng buộc an toàn dữ liệu.

Chỉ sửa những phần cần thiết để Claude không thể hiểu sai. Không viết thêm nhiều tầng quy tắc trùng lặp.

Sau khi sửa, kiểm tra lại toàn bộ CLAUDE.md từ đầu đến cuối để tìm mâu thuẫn nội bộ.

### 4. Hook

Kiểm tra hook hiện tại:
- Có đọc đúng nguồn trạng thái không?
- Có chỉ đọc `runs/STAGE1/` theo thiết kế không?
- Có tạo file hoặc sửa dữ liệu ngoài ý muốn không?
- Có hiển thị đúng việc đang chờ Andy và việc Claude vẫn tiếp tục làm không?
- Có biến mọi mục Waiting Andy thành trạng thái chặn toàn cục không?

Hook phải ngắn, chính xác và không tạo thêm giấy tờ.

Ví dụ cấu trúc thông tin:
`Đang chờ Andy: chấm Y143/OP02, duyệt T51. Claude tiếp tục: chuẩn bị đường train, sửa tài liệu, dọn backlog và các việc OPERATE độc lập.`

Không ghi "đang chờ Andy" nếu thực tế không có quyết định nào cần Andy.

## III. PHẦN 2 — CHUẨN BỊ ĐƯỜNG TRAIN STAGE 2

Đây là công việc được phép thực hiện ngay, nhưng chỉ chuẩn bị kỹ thuật.

Đọc và kiểm tra:
- `scripts/stage1_xu_ly_lo.py`
- Các script tạo COCO.
- `configs/lifecycle.yaml`
- Registry Stage 1.
- Cấu trúc `runs/STAGE1/`.
- Cấu hình model RF-DETR hiện có.
- Model nháp `p23`.
- Các tập `coco_train.json` và `coco_danh_gia.json` của Y143 nếu hiện có.
- Quy tắc chia tập theo video.
- Các điều kiện trong `san_sang_train`.

### 1. Đầu ra cần chuẩn bị

Tạo hoặc hoàn thiện đường chạy có khả năng thực hiện các bước sau khi đủ điều kiện và Andy cho phép:

1. Nhận nhãn Stage 1 đã được người xác nhận.
2. Kiểm tra provenance, registry, hash và trạng thái xác nhận.
3. Loại box máy chưa được xác nhận khỏi tập train.
4. Chuyển nhãn hợp lệ thành định dạng COCO cho RF-DETR một lớp `defect`.
5. Chia train/validation theo video, không để video giao nhau.
6. Giữ tập đánh giá độc lập tách khỏi train.
7. Kiểm tra ảnh, tọa độ box, nhãn, ảnh thiếu và box lỗi.
8. Kiểm tra phân bố theo video, cáp, nguồn và lớp lỗi.
9. Kiểm tra mất cân bằng dữ liệu.
10. Ghi cấu hình train, phiên bản model, hash dữ liệu và các tham số.
11. Chuẩn bị lệnh train có thể tái lập.
12. Chuẩn bị lệnh đánh giá model mới trên tập đánh giá độc lập.
13. Chuẩn bị so sánh với baseline `p23`.
14. Xuất báo cáo precision, recall, F1, recall theo video/cáp, false positive trên ảnh good và các chỉ số phù hợp.
15. Ghi rõ giới hạn của tập dữ liệu và các trường hợp chưa đủ bằng chứng.

### 2. Nguyên tắc dữ liệu và kiến trúc

- Detector hiện tại học một lớp `defect`; không tự ý biến thành detector nhiều lớp.
- Phân loại chi tiết có thể là bước gọi lớp riêng.
- Không khóa box dự đoán vào GT Hydro cũ.
- Không biến các box máy thành nhãn chuẩn.
- Không sử dụng dữ liệu chưa được xác nhận để train.
- Không đưa Gold hoặc tập đánh giá vào train.
- Không chia ngẫu nhiên theo ảnh nếu ảnh cùng video có thể rò rỉ sang hai tập.
- Không tự hạ gate để làm `san_sang_train` thành true.
- Không tạo thêm ngưỡng hoặc điều kiện không có căn cứ chỉ để ngăn train.
- Nếu gate hiện tại không phù hợp với detector một lớp, hãy phân tích bằng chứng và đề xuất chỉnh sửa riêng; không tự thay đổi gate có ảnh hưởng đến quyền train.

### 3. Điều cấm

Lượt này:
- KHÔNG train RF-DETR.
- KHÔNG fine-tune.
- KHÔNG deploy.
- KHÔNG thay model đang chạy.
- KHÔNG thay đổi Gold.
- KHÔNG tự xác nhận nhãn.
- KHÔNG sửa hoặc xóa dữ liệu gốc.
- KHÔNG gọi GPT hoặc API trả phí.
- KHÔNG tiêu tiền.

Kết quả phải là một đường chạy đã chuẩn bị và có thể kiểm tra bằng test mục tiêu, không phải một lần train thử.

## IV. PHẦN 3 — SỬA 5 ĐIỂM TÀI LIỆU LỆCH THỰC TẾ

Căn cứ Tin #2404, kiểm tra và cập nhật đúng các vị trí:

1. TASK T52: EXP-141 đã DONE theo QĐ 382, không tiếp tục ghi ⏳ nếu không có điều kiện còn thiếu thực sự.
2. TASK T53: bỏ yêu cầu README Andy duyệt nếu yêu cầu đó thuộc quy trình PILOT cũ và đã bị QĐ 381/382 thay thế. Giữ nguyên các quyền phê duyệt thực sự thuộc Andy.
3. `pipeline_map.yaml` mục `dang_lam`: cập nhật từ trạng thái phiên 50 sang trạng thái OPERATE hiện tại.
4. CLAUDE.md mục BỘ FINAL: không tiếp tục ghi TASK v0.2 DRAFT chờ Andy nếu trạng thái hiện hành đã được xác định khác.
5. RPT-046: sửa tham chiếu V19 đang trỏ `_14` nếu định nghĩa và quy trình nghiệm thu hiện hành đã thay đổi.

Không tự thay đổi định nghĩa V1–V19 nếu chưa có căn cứ. Không xóa lịch sử quyết định. Giữ traceability tới QĐ/Tin liên quan.

## V. PHẦN 4 — DỌN BACKLOG 64 MỤC WAITING ANDY

Đọc từng mục trong `configs/backlog.yaml`, phân loại thành:

- WAITING ANDY — thực sự cần quyết định hoặc dữ liệu từ Andy.
- READY FOR CLAUDE — có thể làm ngay.
- DONE — có bằng chứng đã hoàn thành.
- SUPERSEDED — đã bị quyết định hoặc quy trình mới thay thế.
- BLOCKED EXTERNAL — phụ thuộc khách hàng, video, nguồn dữ liệu hoặc bên ngoài.
- UNKNOWN — chưa đủ bằng chứng.

Nguyên tắc:
- Không đóng task chỉ vì task đã cũ.
- Không xóa lịch sử.
- Không chuyển một quyết định của Andy thành DONE.
- Không tạo thêm task trùng lặp.
- Không để một task WAITING ANDY chặn task khác không phụ thuộc nó.
- Chỉ sửa trạng thái khi có bằng chứng rõ.
- Giữ nguyên các quyết định và ràng buộc đã được Andy xác lập.

Đầu ra cần có số lượng trước/sau theo từng trạng thái và danh sách những mục thực sự còn chờ Andy.

## VI. PHẦN 5 — TIẾP TỤC STAGE 1 OPERATE

Baseline Tin #2404:

- Y143: 24 ảnh, 169 box, chưa chấm.
- OP02: 20 ảnh, 128 box, chưa chấm.
- Kho nhãn xác nhận: 0.
- T45: thiếu video anomaly mới.

Claude phải:

1. Tiếp tục các công việc Stage 1 độc lập với việc Andy chấm hai lô.
2. Nếu còn dữ liệu good chưa dùng và đúng điều kiện, chuẩn bị lô tiếp theo để mở rộng đánh giá báo nhầm.
3. Không dùng lô good thay thế lô anomaly.
4. Không tuyên bố đã có nhãn train nếu chưa có file chấm hợp lệ và xác nhận của Andy.
5. Khi có file chấm Y143/OP02, tự xử lý theo pipeline đã có, cập nhật chỉ số và registry, không hỏi lại có được xử lý không.
6. Báo cáo rõ các chỉ số theo lô, cáp và video.
7. Theo dõi công người bằng log thực tế, phân biệt active time và thời gian trang mở.
8. Tiếp tục đánh giá ngưỡng ba vùng theo cáp từ dữ liệu đã được xác nhận; chưa đủ dữ liệu thì ghi UNKNOWN, không tự bịa ngưỡng.

## VII. PHẦN 6 — DUY TRÌ BẢNG A V1–V19

Bảng A trong Tin #2404 là baseline.

Mỗi khi có bằng chứng mới, cập nhật đúng dòng V tương ứng. Bổ sung các trường:

- Trạng thái.
- Bằng chứng mới.
- Đầu ra thực tế.
- Tiêu chí còn thiếu.
- Việc tiếp theo.
- Người chịu trách nhiệm.
- Điều kiện bắt đầu.
- Có cần Andy quyết định không.

Không tạo một báo cáo tiến độ mới trùng lặp mỗi phiên.

Đặc biệt:
- V5: phân biệt X141 đã được Andy chấm với nhãn Stage 1 được phép train.
- V6: phân biệt ngưỡng tạm với ngưỡng đã xác nhận.
- V7: phân biệt đo được đặc tính với độ ổn định phép đo đã được kiểm chứng.
- V9: phân biệt kết quả gọi lớp với định nghĩa lớp đã được Andy duyệt.
- V13: phân biệt log thời gian với công người đã được đối chiếu.
- V14: giữ trạng thái chờ quyết định về phương pháp đánh giá; không tự mở EXP-112.
- V17: tách chuẩn bị pipeline, tạo nhãn hợp lệ và train RF-DETR.
- V19: Gold v2 phụ thuộc T45, nhưng các công việc chuẩn bị độc lập vẫn tiếp tục.

## VIII. QUYỀN HẠN VÀ GIỚI HẠN

Claude được phép chủ động:
- Đọc, kiểm tra và đối chiếu repository.
- Sửa CLAUDE.md và hook trong phạm vi điều trị hành vi nêu trên.
- Sửa 5 điểm tài liệu lệch thực tế.
- Phân loại và dọn backlog có bằng chứng.
- Hoàn thiện script và cấu hình chuẩn bị train.
- Chạy test mục tiêu cần thiết cho code thay đổi.
- Tiếp tục công việc OPERATE đã được giao.
- Cập nhật trạng thái và báo cáo.

Claude không được tự quyết:
- Thay đổi Gold hoặc tiêu chuẩn annotation.
- Xác nhận nhãn thay Andy.
- Thay đổi dữ liệu gốc hoặc xóa dữ liệu.
- Tự train, fine-tune hoặc deploy.
- Tự đổi model đang chạy.
- Tự thay đổi các quyết định kiến trúc đã được phê duyệt.
- Commit hoặc push.
- Chi tiền hoặc sử dụng API trả phí.

Không cần hỏi Andy trước mỗi việc nằm trong quyền chủ động trên. Nếu gặp một quyết định thuộc quyền Andy, chỉ dừng đúng phần đó và tiếp tục các phần độc lập.

## IX. KIỂM TRA SAU THAY ĐỔI

- Chạy test mục tiêu liên quan đến hook, CLAUDE.md, pipeline và script đã sửa.
- Không chạy full suite nhiều lần.
- Không chạy EXP.
- Không train.
- Không thay đổi dữ liệu.
- Kiểm tra diff để bảo đảm không có file ngoài phạm vi bị sửa.
- Không stage hoặc commit.

Nếu phát hiện rủi ro ngoài phạm vi, ghi rõ và không tự mở rộng thay đổi.

## X. BÁO CÁO KẾT QUẢ CUỐI

Trả lời theo cấu trúc:

### A. Chẩn đoán Claude
- Những nguyên nhân hành vi cũ đã tìm thấy.
- File/dòng gây ra.
- Đã sửa gì.
- Còn rủi ro nào.
- Có cần viết lại cấu trúc CLAUDE.md hay không và lý do.

### B. Stage 2
- Các file/script đã chuẩn bị.
- Quy trình train và đánh giá đã sẵn sàng đến bước nào.
- Test nào đã chạy.
- Những điều kiện còn thiếu.
- Xác nhận rõ RF-DETR chưa train.

### C. Tài liệu
- Danh sách 5 điểm đã sửa.
- File/dòng trước và sau.
- QĐ/Tin dùng làm căn cứ.

### D. Backlog
- Số lượng Waiting Andy trước và sau.
- Số mục đã chuyển Ready for Claude, Done, Superseded, Blocked External, Unknown.
- Danh sách quyết định thực sự cần Andy.

### E. Stage 1
- Trạng thái Y143 và OP02.
- Kho nhãn xác nhận.
- Lô tiếp theo nếu có.
- T45 còn thiếu gì.
- Việc Claude đang tiếp tục.

### F. Bảng A V1–V19
- Chỉ liệt kê những dòng thay đổi trạng thái hoặc có bằng chứng mới.
- Không đổi trạng thái khi chưa đủ bằng chứng.

### G. Git và phạm vi thay đổi
- Danh sách file thay đổi.
- Diff summary.
- Test đã chạy.
- Xác nhận không train, không deploy, không thay đổi Gold/dữ liệu gốc, không commit/push.

### H. Trạng thái chờ Andy
Chỉ liệt kê các quyết định thực sự cần Andy, ví dụ:
- Chấm Y143/OP02.
- Duyệt T51.
- Chốt V14.
- Cung cấp video anomaly T45.
- Quyết định train khi đủ điều kiện.
- Quyết định commit.

Cuối báo cáo phải có một câu rõ ràng:

**"Các công việc độc lập thuộc quyền Claude đã được tiếp tục; không có công việc OPERATE nào bị dừng chỉ vì đang chờ một quyết định khác của Andy."**

BẮT ĐẦU THỰC HIỆN. Không chỉ trả lời bằng kế hoạch. Không hỏi lại "có muốn làm không?".
---------------







# XÁC MINH PHỤC HỒI SAU TIN #2405

Không làm lại các công việc đã hoàn thành. Không viết lại CLAUDE.md. Đây là lượt kiểm tra chất lượng thay đổi và kiểm chứng hành vi.

## 1. Kiểm tra thay đổi

Đối chiếu toàn bộ diff của Tin #2405:
- 24 tệp sửa và 11 tệp mới.
- Phân biệt thay đổi do Claude chủ động với tệp do hook sinh.
- Kiểm tra không sửa Gold, chuẩn annotation, dữ liệu gốc, nhãn xác nhận hoặc cấu hình train ngoài phạm vi.
- Kiểm tra các thay đổi CLAUDE.md và hook không tạo quy tắc mâu thuẫn với QĐ 374, QĐ 92 và quyền quyết định của Andy.

Không chạy lại toàn bộ test chỉ để tạo thêm một con số xanh. Chỉ bổ sung test nếu phát hiện rủi ro cụ thể.

## 2. Kiểm chứng Stage2

Đọc và kiểm tra scripts/stage2_train.py cùng các module liên quan.

Làm rõ:
- `defect` đại diện cho lỗi hay toàn bộ vết thật gồm lỗi và vết chấp nhận?
- Nhãn lỗi, nhãn chấp nhận và nền được biểu diễn thế nào?
- Precision/recall/F1 có phân biệt đúng mục tiêu detector với mục tiêu phân loại lỗi không?
- `--chi-loi` thay đổi tập nhãn và đánh giá ra sao?
- COCO có đúng category, bbox, image ID, split theo video và provenance không?
- Holdout `danh_gia` có bị lọt vào train hoặc calibration không?
- So sánh với p23 có cùng tập đánh giá, cùng định nghĩa ground truth và cùng điều kiện IoU không?

Nếu chưa có nhãn xác nhận, ghi rõ phần nào chưa thể kiểm chứng. Không tự tạo nhãn giả để làm test.

Không train, không thay đổi cổng train.

## 3. Kiểm tra backlog

Đối chiếu 49 mục SUPERSEDED với quyết định hoặc công việc thay thế cụ thể.

Không đổi SUPERSEDED thành DONE. Không đóng UNKNOWN. Không tự ý xóa lịch sử.

Chỉ báo những mục thiếu căn cứ hoặc có khả năng phân loại sai.

## 4. Kiểm tra tính vận hành

Xác nhận hook:
- Chỉ đọc dữ liệu.
- Không tự sinh hoặc sửa dữ liệu nguồn ngoài chức năng đã định.
- Chỉ hiển thị đúng mục WAITING_ANDY.
- Không biến một quyết định đang chờ thành lý do dừng các việc độc lập.

Xác nhận các tài liệu sinh tự động nhất quán với nguồn Markdown.

## 5. Kiểm tra hành vi phục hồi

Trong công việc tiếp theo:
- Tự thực hiện việc độc lập đã được giao.
- Chỉ hỏi Andy khi có quyết định thực sự thuộc Andy.
- Khi gặp blocker, tiếp tục phần không bị blocker ảnh hưởng.
- Báo UNKNOWN khi không có bằng chứng.
- Không tự tuyên bố hoàn thành nếu chỉ có code hoặc unit test.

## 6. Báo cáo

Chỉ báo:
1. Lỗi thực sự tìm được.
2. Rủi ro chưa thể xác minh.
3. Những điểm đã xác minh an toàn.
4. Diff và test bổ sung nếu có.
5. Quyết định thực sự cần Andy.

Không tạo EXP mới, không mở rộng phạm vi, không train, không deploy, không commit/push.

==========
# TIN #2408 — BLIND GT INTEGRATION & STAGE2 VALIDATION

Tiếp tục thực hiện Master Execution Directive.

Tin #2407 đã có tiến bộ. Tiếp tục công việc kỹ thuật, không dừng ở báo cáo.

## A. Blind GT trong Stage1

Triển khai tùy chọn chèn 3–4 ảnh vẽ mù vào lô tiếp theo theo AIMS §15.4b.

Yêu cầu:

1. Chọn ảnh theo cơ chế có thể truy xuất và tái lập.
2. Người vẽ không nhìn thấy box máy, p23 hoặc kết quả dự đoán.
3. Người vẽ đánh dấu độc lập toàn bộ vết thật theo chuẩn hiện hành.
4. Lưu provenance riêng, phân biệt blind_human với machine_proposal và human_confirmed_machine.
5. Giữ nguyên ảnh gốc và hash.
6. Không trộn blind GT với nhãn xác nhận box máy.
7. Không cho ảnh đánh giá độc lập lọt vào train hoặc calibration.
8. Báo cáo riêng recall, precision và false negatives trên nhóm blind GT.

Trước khi triển khai, kiểm tra chính xác AIMS §15.4b và các QĐ liên quan. Không tự thay đổi chuẩn annotation.

## B. Phân biệt độc lập nhãn và độc lập model

Báo cáo phải tách:

- Nhãn được vẽ độc lập với đề xuất máy.
- Ảnh/video model từng thấy trong train.
- Ảnh/video chưa từng được model thấy.
- Kết quả trên tập đánh giá độc lập thực sự.

Không gọi kết quả blind GT trên video model đã thấy là đánh giá tổng quát hóa độc lập.

## C. Stage2 pipeline

Tiếp tục kiểm tra các sửa đổi Tin #2407:

- Khung dải cáp và ma_goc.
- Bbox vượt biên và clipping.
- COCO generation.
- Train/valid/test split theo video.
- Provenance.
- Ignore regions.
- Đường cơ sở nháp B.
- So sánh p23 tại operating threshold.

Bổ sung test cho các trường hợp biên có nguy cơ làm sai nhãn hoặc tọa độ. Không chạy toàn bộ test suite nếu chưa đến mốc cần thiết.

## D. Stage1 OPERATE

Theo dõi Y143, OP02, OP03.

Khi xuất hiện tệp chấm hợp lệ:
- Xử lý ngay.
- Tạo chỉ số theo lớp và cáp.
- Tính nhãn đủ điều kiện.
- Chạy stage2_train kiem.
- Kiểm tra train readiness.
- Không tự xác nhận nhãn hoặc train.

## E. Release checklist

Lập checklist theo từng tiêu chí có bằng chứng. Phân biệt development complete, technically verified, operationally ready, acceptance pending và approved for release.

Không tuyên bố RELEASE READY nếu chưa đạt tiêu chí nghiệm thu.

## F. Báo cáo

Dùng khung A–H như Tin #2407.

Không commit/push, không train, không sửa Gold hoặc cấu hình khóa khi chưa được phép.

Tiếp tục thực hiện các công việc kỹ thuật độc lập.

---

# RELEASE CHECKLIST (Claude, Tin #2409, 2026-11-18) — cập nhật đúng dòng khi có bằng chứng mới
**Mức:** DEV = development complete · TECH = technically verified · OPS = operationally ready · ACC = acceptance pending · APPR = approved for release · REL = released. **Toàn hệ thống hiện: chưa tới TECH** — không RELEASE READY (thiếu Gold v2 / đánh giá độc lập video mới / ≥ 3 lô ổn định / Andy duyệt).

| # | Tiêu chí | Mức hiện | Bằng chứng | Còn thiếu |
|---|---|---|---|---|
| 1 | Code quality | DEV | code Stage 1 / 2 có docstring + nguồn QĐ; 5 lỗi thật tìm + sửa qua chạy dữ liệu thật (Tin #2406–#2409) | review độc lập; type check chưa có |
| 2 | Regression tests | DEV | test hồi quy cho từng lỗi đã gặp (⚪ hàng loạt · vượt mép · ma_goc · trần video vẽ mù · in `gioi_han`) | toàn bộ test chạy lần cuối Tin #2402 (1564) — cần chạy lại trước commit |
| 3 | Integration tests | DEV | `test_ve_mu_va_bien` (Stage 1 → kho nhãn → Stage 2 gom / COCO / đánh giá) | — |
| 4 | End-to-end | TECH một phần | chạy đầu-cuối trên nhãn Andy X141 (scratchpad, Tin #2407) | E2E trên lô Stage 1 thật (chưa chấm) · `du_doan` / `train` chưa chạy |
| 5 | Dataset provenance | DEV | sha tệp chấm · registry · `nguoi_xac_nhan` · `luc_cham` · `duong_nguon` (RF_DETR / NGUOI_VE / BLIND_HUMAN) · MANIFEST | chưa có dataset thật |
| 6 | Model provenance | — | p23 = `runs/ALN-EXP-027/models/p23_hydro1_s0` (train_info) · MANIFEST ghi khởi tạo | chưa có model mới |
| 7 | Configuration | DEV | `lifecycle.yaml` · `chuan_v02_khoa.yaml` · `stage1_nhap.yaml` (QĐ 311, không đổi) | khoá sha cấu hình nháp B ở gói phát hành |
| 8 | Installation | — | — | chưa có hướng dẫn cài / requirements khoá phiên bản |
| 9 | Dependency | — | rfdetr · torch · playwright (msedge) · PIL · yaml đang chạy local | chưa liệt kê + khoá phiên bản |
| 10 | Hardware | DEV | RTX 2060 6 GB · p23 train 15 epoch ≈ 6 phút, VRAM đỉnh 4,6 GB | đo lại khi train thật |
| 11 | Logging | DEV | log thao tác + `active_seconds` trang chấm · `chi_so.json` · `THEO_DOI_LO.md` | log train / suy luận chưa có |
| 12 | Error handling | DEV | `train` từ chối khi chưa đủ / chưa duyệt · `chuan_bi` dừng khi lỗi provenance · `kiem_trang_cham` mã thoát 1 khi lỗi | — |
| 13 | Recovery | DEV | dataset khoá hash + seed → chạy lại cùng lệnh; tệp chấm không ghi đè (tên kèm sha) | chưa thử gián đoạn thật |
| 14 | Performance | — | chấm: Stage 0 lô 1 47 s / ảnh · X141 127 s / ảnh (không sạch) | đo trên lô Stage 1 |
| 15 | Documentation | DEV | AIMS §15 · CLAUDE.md 🚦 · docstring script | hướng dẫn vận hành tiếng Anh cho khách (T38) |
| 16 | Security / data | DEV | chạy local · không API trả phí · Gold không train · dữ liệu gốc chỉ đọc | — |
| 17 | Known limitations | DEV | GT vòng tròn với p23 · video model đã thấy · kho anomaly cạn · ⧉ trùng 21 % | ghi vào gói bàn giao |
| 18 | Rollback | — | model đang chạy = p23 (không đổi); model mới chỉ thay khi Andy duyệt | quy trình rollback viết thành văn |
| 19 | Versioning | DEV | git + sha dữ liệu / cấu hình / tệp chấm | gắn tag phát hành |
| 20 | Acceptance criteria | ACC chưa mở | thước 2 cổng `cong_gt.py` (code) · AIMS §15.6 | Gold v2 video mới (T45) · ≥ 3 lô ổn định · RPT nghiệm thu · Andy duyệt |