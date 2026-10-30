

193 groups
↓
114 shared-frame clusters? có phải C1:001_00spaced strand;welded strand C1:002_00 là shared frame

D:\AutoLine\data\raw\cableinspect_ad\cable_{1,2,3}.json (V0, chỉ đọc).

1. Con số 114 đúng. Gom 193 vết thành nhóm, hai vết vào cùng nhóm khi chúng hiện trong cùng một ảnh, thì ra 114 cụm. Số này khớp với EXP-010 và ALN-CONS-009 bên AutoLine. Trong 114 cụm có 40 cụm gồm từ 2 vết trở lên; cụm lớn nhất có 9 vết.

2. "spaced strand; welded strand" là gì: đó là một vết được chuyên gia gán 2 lớp. Đây là chuyện đa nhãn, không liên quan tới chung khung.

3. Hai vết Andy hỏi: không có ảnh nào chứa cả hai (0 khung chung), và chúng nằm ở 2 cụm khác nhau.

Cụm	Các vết (lớp, số khung)	Vết nào chung khung với vết nào	Khung ví dụ
Cụm chứa 001_00 (4 vết)	000_02 (spaced, 15) · 001_00 (spaced + welded, 22) · 001_01 (spaced, 15) · 001_04 (crushed, 11)	000_02 ↔ 001_00 ↔ 001_01 ↔ 001_04 (nối thành chuỗi)	Cable_1/images/02/C01_A02_frame_000021.png có cả 000_02 và 001_00
Cụm chứa 002_00 (2 vết)	002_00 (spaced + welded, 18) · 002_01 (spaced, 13)	002_00 ↔ 002_01	Cable_1/images/03/C01_A03_frame_000055.png có cả 002_00 và 002_01
4. Cụm nối theo chuỗi: 000_02 và 001_04 không hề có ảnh chung với nhau. Chúng vẫn chung cụm vì cùng nối qua 001_00 và 001_01. Khi chia gold, cả cụm phải đi chung một phía (holdout hoặc cùng một fold). Nếu không, ảnh C01_A02_frame_000021.png sẽ vừa nằm ở phía train (qua 000_02) vừa nằm ở phía chấm (qua 001_00), tức là rò dữ liệu.

C1:000_01 vì sao có 40 Cụm chung khung
Số 40 là mã số của cụm (cụm thứ 40), không phải "có 40 cụm". C1:000_01 nằm một mình trong cụm mã 40.

Bằng chứng (V0, chỉ đọc):

Số này lấy từ cột cum_chung_khung trong D:\AutoLine\experiments\ALN-EXP-010_20261029_GROUP_EDA\results\group_summary.csv. Dòng của vết này: C1:000_01, …, cum_chung_khung = 40, holdout = train, fold = 2. Trong cột đó có 114 giá trị khác nhau, đúng bằng 114 cụm.
Mình đếm lại trên cable_1.json: vết 000_01 có 2 khung (C01_A02_frame_000000.png và frame_000003.png). Trong 2 khung này không có vết nào khác, nên cụm chỉ có 1 vết.
Vì sao mã lại là đúng 40:

group_eda.py dòng 75 xếp các cụm theo cỡ giảm dần (cụm nhiều vết đứng trước), cụm bằng cỡ nhau thì xếp theo tên vết đầu tiên. Sau đó đánh mã 0, 1, 2…
Có 40 cụm từ 2 vết trở lên, nên chúng lấy mã 0–39.
Các cụm chỉ có 1 vết bắt đầu từ mã 40. C1:000_01 có tên đứng đầu, nên nhận mã 40.
Mã cụm trùng với con số "40 cụm có từ 2 vết" mình nói ở tin trước chỉ là do cách đánh số, dễ gây nhầm. Nếu muốn, AutoLine có thể đổi tên cột thành ma_cum hoặc ghi chú "mã, không phải số lượng" trong README EXP-010. Andy có muốn mình ghi đề nghị này vào file nháp (N-06) không?

mã số thứ tự cụm khung? nhưng có nhiêu số 2 nhiều số 37

Đúng, đó là mã số của cụm. Số 2 và số 37 xuất hiện nhiều lần vì mỗi dòng trong bảng là một vết, không phải một cụm. Các vết cùng cụm thì cùng mã, nên mã cụm lặp lại đúng bằng số vết trong cụm đó.

Mình đếm lại cột cum_chung_khung trong D:\AutoLine\experiments\ALN-EXP-010_20261029_GROUP_EDA\results\group_summary.csv (V0, 193 dòng):

Mã cụm	Số vết trong cụm (= số dòng lặp mã)
0	9 (cụm lớn nhất)
1	7
2	5
3	5
4–8	4
9–19	3
20–39	2 (gồm 37)
40–113	1 (74 vết đứng một mình)
Ví dụ:

Cụm 2 gồm 5 vết trên cáp 3: C3:087_00 (deposit), C3:087_01 (deposit + long scratch), C3:087_02 (deposit), C3:088_00 (crushed), C3:103_00 (long scratch). Vì vậy số 2 hiện ở 5 dòng.
Cụm 37 gồm 2 vết: C3:089_00 và C3:089_01 (đều là deposit). Vì vậy số 37 hiện ở 2 dòng.

Cột "Cụm chung khung" là mã cụm, không phải số vết trong cụm.

Ba bằng chứng (V0, từ group_summary.csv của EXP-010):

Giá trị trong cột chạy từ 0 đến 113, trong khi cụm lớn nhất chỉ có 9 vết. Nếu cột này là số vết thì không có giá trị nào lớn hơn 9.
C1:000_01 đứng một mình trong cụm (1 vết) nhưng mang giá trị 40.
Cụm có giá trị 37 chỉ gồm 2 vết (C3:089_00, C3:089_01).
Muốn biết một cụm có bao nhiêu vết, đếm số dòng có cùng mã đó. Ví dụ mã 2 xuất hiện ở 5 dòng, tức cụm 2 có 5 vết.
Với C1:000_02 thì số 4 vừa là mã cụm, vừa trùng đúng số vết trong cụm. Đây là trùng hợp: các cụm mã 4 đến 8 đều có 4 vết. Ví dụ phản chứng: cụm mã 37 chỉ có 2 vết, cụm mã 40 chỉ có 1 vết. Vậy cột này vẫn là mã cụm.

Biết "khung dùng chung" bằng cách nào: trong nhãn chuyên gia cable_1.json, mỗi box ghi ảnh nào (image_id) và vết nào (anomaly_id). Nếu cùng một ảnh có box của 2 vết khác nhau thì ảnh đó là khung dùng chung của 2 vết, tức cả 2 vết cùng hiện trong một tấm ảnh. Đây là dữ liệu của chuyên gia Hydro, không phải phỏng đoán.

Cụm mã 4 có 4 vết, nối với nhau qua 3 cặp khung chung (V0, đếm trên D:\AutoLine\data\raw\cableinspect_ad\cable_1.json):

Cặp vết	Số khung chung	Ví dụ khung (ảnh có cả 2 vết)
000_02 + 001_00	12	C01_A02_frame_000015.png, …000018.png
001_00 + 001_01	5	C01_A03_frame_000018.png, …000019.png
001_01 + 001_04	5	C01_A03_frame_000028.png, …000029.png
Vì sao ra đúng 4 vết: nối các cặp lại thành chuỗi:


000_02 ──12 khung── 001_00 ──5 khung── 001_01 ──5 khung── 001_04
000_02 và 001_04 không có khung nào chung trực tiếp, nhưng vẫn nối được với nhau qua chuỗi này. Chuỗi dừng ở 4 vết vì không còn vết nào khác chung khung với bất kỳ vết nào trong 4 vết đó. Vì vậy cụm có 4 thành viên.

Cách đánh mã: sau khi gom xong cả 114 cụm, code xếp cụm theo cỡ giảm dần (cụm 9 vết, 7 vết, 5 vết, 5 vết, rồi 4 vết…) và đánh mã 0, 1, 2, 3, 4… Cụm này là cụm 4 vết đầu tiên trong thứ tự đó, nên nhận mã 4.

Vì sao không chia 70/15/15 bình thường, mà phải chia theo "cụm chung khung"
Kết luận: Hydro là ảnh cắt từ video. Một vết hiện ở nhiều khung liền nhau và quay lại ở 3 lượt quay. Nếu chia ngẫu nhiên theo ảnh thì gần như mọi ảnh dùng để chấm đều có vết mà model đã học ở train, nên điểm cao giả. Mình đã đo trực tiếp (V0) trên 4.798 ảnh, 193 vết.

Nói thêm hai mốc cho rõ: Andy viết 75/15/15, nhưng tổng đó là 105 %, chắc ý Andy là 70/15/15. Trong mô phỏng, mình gộp 15 + 15 thành 30 % "phần chấm", tức chia 70/30.

1. Số liệu: mô phỏng 3 cách chia, mỗi cách 20 lần, phần chấm 30 % (V0)
[Image]

Cách chia	% ảnh chấm có vết đã thấy ở train	% vết chấm có khung nằm ở train	% ảnh chấm có khung kề ±3 ở train
Ngẫu nhiên theo ảnh (kiểu 70/30 thường)	99,9 %	99,6 %	93,3 %
Theo vết (anomaly_id)	31,4 %	46,7 %	31,2 %
Theo cụm chung khung	0 %	0 %	22,5 %
Chia ngẫu nhiên: gần như toàn bộ bài thi là "đề đã giải". Model chỉ cần nhớ mặt vết là đạt điểm cao, không chứng minh được nó phát hiện được vết mới.
Chia theo vết vẫn rò 31 %: có 511 ảnh chứa từ 2 vết trở lên. Một ảnh như vậy có thể vừa là ảnh train (qua vết A) vừa là ảnh chấm (qua vết B).
Chia theo cụm: 0 % rò vết. Vẫn còn 22,5 % ảnh chấm có khung kề bên nằm ở train. Lý do: khung kề cùng đoạn dây, cùng nền, cùng ánh sáng, nhưng thuộc cụm khác hoặc là khung sạch. Đây là lý do có "vùng đệm ±15 khung" (CT-018).
2. "Cụm chung khung" dùng để làm gì
[Image]

Khung dùng chung là một ảnh có box của ≥ 2 vết. Ví dụ C01_A02_frame_000015.png có cả vết 000_02 (xanh) và 001_00 (đỏ).
Cụm chung khung là nhóm các vết nối với nhau qua những khung dùng chung, kể cả nối gián tiếp. Cụm mã 4: 000_02 —12 khung— 001_00 —5 khung— 001_01 —5 khung— 001_04.
Công dụng: cụm là đơn vị nhỏ nhất được chia. Cả cụm đi về cùng một phía (holdout hoặc cùng một fold), nên không ảnh nào vừa ở train vừa ở phần chấm. 193 vết gom lại thành 114 cụm.
3. Mức "light; partial; superficial" của C1:001_00
Andy ghi "C1:000_00", nhưng dòng có đúng chuỗi mức đó trong group_summary.csv là C1:001_00 (dòng 4). Mình giải thích theo C1:001_00.

[Image]

Mức là gì: độ nặng do chuyên gia gán cho từng box, theo bảng S1 của Hydro (ALN-REF-007):

Lớp	Mức
Spaced strand	light = hở nhẹ, chưa thấy lớp sợi bên dưới · important = thấy lớp sợi dưới
Welded strand	superficial = còn nhận ra từng sợi · partial = các sợi đã dính vào nhau · deep = một sợi bị đứt rời
Vì sao một vết có 3 mức: C1:001_00 là một vết vật lý mang 2 lớp. Phía spaced strand được gán light. Phía welded strand được gán superficial hoặc partial, tùy góc nhìn:

Lượt A02 (6 khung): toàn light (spaced).
Lượt A03 (16 khung): superficial (welded).
Khung A02 frame 18 và 21 có thêm box welded / partial (xem hình H3, hàng trên).
Bài báo gốc ghi rõ: "Depending on the point of view, a defect can be associated with different grades" (tr. 4, ALN-REF-007 §3.2).

Số liệu về mức (V0, 193 vết):

140 vết chỉ có 1 mức, 53 vết có từ 2 mức trở lên.
103 vết chỉ ở mức light. 72 vết có ít nhất 1 mức nặng (important / deep / complete / extracted).
Ý nghĩa của mức trong việc chia:

Mức không phải đơn vị chia: một vết có nhiều mức, và theo SRS-DATA-003 thì train theo lớp, không tách mức.
Nhưng mức nên dùng để phân tầng, sao cho holdout và mỗi fold đều có cả vết nhẹ lẫn vết nặng. Nếu không, holdout có thể toàn vết light (dễ sót, nhãn nhiễu, tr. 30) hoặc toàn vết nặng (dễ thấy), và điểm báo khách lệch theo hướng đó.
V0: CONS-009 và FID-001 của AutoLine hiện chưa phân tầng theo mức. Đây là một đề xuất mới (V3).
4. Tất cả các khả năng rò trong bộ Hydro này
#	Nguồn rò	Vì sao	Bằng chứng / minh hoạ	Chặn bằng
L1	Cùng vết, khung kề nhau	video chạy chậm nên khung liền nhau gần giống hệt	H3 hàng trên (A02 frame 15 / 18 / 21); trung vị 15 khung / vết (V0); bài báo tr. 30: "consecutive frames overlap"	chia theo vết hoặc cụm
L2	Cùng vết, khác lượt quay	mỗi mặt cáp quay 3 lần	H5 (C1:022_00, mặt B, 3 lượt B01 / B02 / B03); cáp 1: 42 / 76 vết có ≥ 3 lượt (V0); bài báo tr. 30: "each cable side has been recorded three times"	chia theo vết (không bao giờ tách 1 vết)
L3	Cùng vết, 2 mặt cáp (A / B)	vết nằm ở cạnh dây nên thấy từ cả 2 mặt	5 vết hiện ở cả 2 mặt (RPT-003 §4, V1)	khoá nhóm (cáp, mã vết) gộp 2 mặt
L4	Khung dùng chung giữa 2 vết	1 ảnh chứa box của 2 vết khác nhau	H2; 511 ảnh có từ 2 vết; chia theo vết vẫn rò 31,4 % (H4)	cụm chung khung
L5	Khung kề khác cụm / khung sạch	cùng đoạn dây, nền, ánh sáng, chỉ không có cùng vết	H4: còn 22,5 % khi chia theo cụm	vùng đệm ±N khung (CT-018); đánh đổi: mất 200–250 box train / fold
L6	Cùng cáp, cùng buổi quay	cáp 2 mờ gấp ~10–20 lần cáp khác (EXP-010, V1); model có thể học "kiểu cáp" thay vì học vết	ALN-DAY-20261029 (EXP-010 S7)	chỉ số phụ bỏ 1 cáp ra (PL-E.2 E6)
L7	Dải xanh đáy ảnh	che băng dính đánh dấu chỗ vết; nếu không che hết, model học băng dính thay vì học vết	H1–H3 (dải xanh); bài báo tr. 16	che dải xanh khi chuẩn hoá (FID-003)
L8	Rò do chọn nhiều lần	chọn ngưỡng / model / prompt trên chính phần chấm, hoặc đọc holdout nhiều lần	luật CS-009 / ACC-05	holdout khoá sha256, đọc 1 lần; chọn trên validation bên trong train
Ngoài ra, khi gộp dữ liệu train (QĐ 4), còn rò khác: bộ ngoài trùng ảnh với nhau, và ảnh Roboflow được tăng mẫu ×2,4–4,9 (SRS-DATA-007). Bộ kiểm chỉ lấy từ Hydro và LineVue thì tránh được loại rò này.

Hình và script nằm trong scratchpad (chỉ đọc dữ liệu AutoLine, không ghi gì sang AutoLine):

Hình H1–H5: C:\Users\PC\AppData\Local\Temp\claude\d--LineVue-Label\2353f8b7-2bc0-41e1-92c5-939327bf907f\scratchpad\figs\
Số mô phỏng: C:\Users\PC\AppData\Local\Temp\claude\d--LineVue-Label\2353f8b7-2bc0-41e1-92c5-939327bf907f\scratchpad\leak_sim.json
Script tính số: C:\Users\PC\AppData\Local\Temp\claude\d--LineVue-Label\2353f8b7-2bc0-41e1-92c5-939327bf907f\scratchpad\leak_sim.py
Hai việc Andy có thể chọn tiếp:

(a) Ghi đề xuất "phân tầng theo mức" và bảng L1–L8 (kèm hình và lệnh kiểm) vào file nháp N-06 cho AutoLine.
(b) Gom thành một trang minh hoạ để gửi người khác.

Khung 16, 17, 19, 20 không có trong bộ dữ liệu ngay từ đầu. Nhóm làm dataset Hydro chỉ phát hành 1 khung trong mỗi 3 khung của video, nên số khung nhảy 15 → 18 → 21. AutoLine không làm mất khung nào.

Bằng chứng (V0, đếm tên tệp trong D:\AutoLine\data\raw\cableinspect_ad\):

Thư mục Cable_1/images/02/ có liên tiếp …frame_000000, 000003, 000006, 000009, 000012, 000015, 000018, 000021…
Tổng 4.798 ảnh, khớp đúng số trong bài báo gốc. Vậy bản trên máy đầy đủ, không thiếu tệp.
Bước nhảy theo từng video:

Video	Số ảnh	Bước nhảy số khung
16 / 18 video (vd C01_A02, C02_, C03_)	153–281	3 (lấy 1 bỏ 2)
C01_A03	667	1 (giữ mọi khung)
C01_B03	585	1 (giữ mọi khung)
Tổng là 18 video: 3 cáp × 2 mặt (A / B) × 3 lượt quay.

Ảnh hưởng tới việc chia gold:

Hai video C01_A03 và C01_B03 giữ mọi khung, nên một vết ở đó có gấp khoảng 3 lần số ảnh so với video khác. Ví dụ: C1:001_00 có 6 khung ở A02 nhưng 16 khung ở A03 (tin trước).
Đếm theo ảnh thì 2 video này nặng gấp 3; đếm theo vết hoặc cụm thì không bị lệch. Đây là thêm một lý do không chia theo ảnh.
"Vùng đệm ±15 khung" (CT-018) cũng lệch theo: ±15 số khung bằng ±5 ảnh ở video bước 3, nhưng ±15 ảnh ở 2 video bước 1. ALN-CONS-009 câu 3 của AutoLine đã nêu đúng vấn đề này.
Lưu ý nhỏ: thư mục images/02 chứa cả A02 và B02 (mặt A và mặt B của lượt quay 2). Muốn biết ảnh thuộc video nào thì đọc tên tệp (C01_A02 hay C01_B02), đừng dựa vào tên thư mục.
Andy quan sát đúng về A02 15 → 18. Còn A03 frame 18 không phải ảnh A02 frame 15: hai ảnh chụp cùng một chỗ trên cáp nhưng ở lượt quay khác, và khớp với A02 khoảng frame 27, không phải frame 15.

[Image]

1. A02 15 → 18 → 21: camera trôi dọc dây, vết đi từ mép phải sang trái (box lấy từ cable_1.json, V0)

Khung	Box của C1:001_00
A02 15	chỉ có spaced / light (x = 1687, sát mép phải). Phần welded chưa vào khung hình
A02 18	spaced / light (x = 1312) + welded / partial (x = 1528). Hai box chồng nhau, vì đây là một vết mang 2 lớp (bài báo tr. 16: "left side … light spaced strand, right side … partially welded")
A02 21	spaced (x = 937) + welded / partial (x = 1146). Cả hai trôi sang trái khoảng 380 px
2. A03 frame 18 là ảnh nào

Mình lần theo vị trí box welded của 001_00 qua từng khung (V0):

A02 (bước 3)	x		A03 (bước 1)	x
frame 18	1528		frame 9	1536
frame 21	1146		frame 12	1132
frame 24	783		frame 15	747
frame 27	459		frame 18	369
frame 30	154		frame 20	127
Ở A03 frame 18, chỗ welded nằm ở x = 369. Vị trí này gần với A02 frame 27 (x = 459), không phải A02 15. Tức là cùng một chỗ trên cáp, chụp lại ở lượt sau.
Không phải cùng một ảnh. Đo độ giống bằng tương quan ảnh: A03 18 so với A02 15 / 18 / 21 chỉ đạt 0,46–0,52. Trong khi hai khung kề nhau trong cùng lượt (A02 15 và 18) đạt 0,63. Lượt khác thì góc, ánh sáng và vị trí dây trong khung hơi lệch. Ví dụ ở A03, dây nằm thấp hơn và nghiêng khác.
3. Điểm đáng chú ý cho chuẩn nhãn

Cùng chỗ welded đó, ở A02 chuyên gia gán "partial", còn ở A03 gán "superficial". Ngoài ra, ở A03 không có box spaced của 001_00. Có hai cách hiểu:

Đúng như bài báo nói "mức thay đổi theo góc nhìn" (tr. 4).
Hoặc là nhiễu nhãn, bài báo cũng tự nhận ở tr. 30.
Hệ quả: khi chấm model, không nên chấm theo mức, chỉ chấm theo lớp (SRS-DATA-003). Mức chỉ dùng để báo cáo và phân tầng khi chia.

Liên quan tới rò dữ liệu: đây chính là nguồn rò L2 (cùng vết, khác lượt). Nếu A02 frame 27 nằm ở train và A03 frame 18 nằm ở phần chấm, model đã thấy đúng chỗ đó dù hai ảnh khác nhau. Đó là lý do phải giữ nguyên một vết qua cả 3 lượt về cùng một phía.

----------

Sổ cái là tệp Daily Reports.md:

Phần A, tổng dự án: đề bài, trạng thái LVL (đóng băng) và AutoLine (đang ở E2, 0 / 8 cổng), QĐ 176, số liệu chính của hai bộ dữ liệu.
Phần B, nhật ký theo ngày: mục mới nhất ở trên. Mỗi ngày gồm Làm gì, Nổi bật, Hình minh hoạ và Chờ Andy. Đã ghi 2 ngày:
30/10: chia gold Hydro, 8 nguồn rò (L1–L8), cụm chung khung, mức (gradation), bước khung. Kèm 6 hình hiện ngay trong tệp.
29/10: phản biện kế hoạch, dataset, EDA LineVue, QĐ 176.
Phần C, danh mục hình: mỗi hình ghi rõ dữ liệu dùng và script tạo ra nó.
Quy ước: mục cũ không sửa. Có sai thì đính chính ở mục ngày mới. Số liệu ghi mức V0–V3, và có ghi nguồn ảnh Hydro-Québec.
Hình trong figs/: H1, H2, H3b, H4 (kèm số liệu H4_leak_sim.json), H5, H6.

H3 cũ có hàng dưới sai nên mình không đưa vào; H3b thay cho nó.
H5 đã sửa tiêu đề: đây là ba lượt quay của mặt B (B01 / B02 / B03). Bản trước ghi nhầm là A.
Script trong scripts/: 5 tệp, chỉ đọc dữ liệu Hydro bên AutoLine, chạy lại được để ra đúng các hình trên.

Lưu ý: thư mục đã có sẵn tệp Daily Reports.doc (0 byte) do Andy tạo lúc 8:05 sáng nay. Mình để nguyên, không ghi đè. Nếu Andy cần bản Word, mình có thể xuất từ tệp .md ra .docx (kèm hình). Andy muốn xuất không?
Mình đã cập nhật sổ cái Daily Reports.md với các điểm chính từ 09/10 tới nay. Chưa commit.

1. Phần A có thêm bảng "Dòng thời gian dự án", gồm 8 chặng:

Chặng	Ngày	Điểm chính
0. Đề bài	09/10	3 slide James
1. Dựng nền	10–11/10	bộ ISO, 6 FID; zero-shot Qwen F1 0,31 so với GPT 0,74
2. Thử từng khâu trên Hydro	12–17/10	Stage 2 RF-DETR train lại F1 0,64–0,66, cao hơn hẳn zero-shot Qwen 0,07–0,09
3. Chuyển sang LineVue	17–20/10	Gold v1; nháp Qwen F1 ≈ 0,01, Phase 1B KHÔNG ĐẠT
4. Dừng Qwen	21–24/10	QĐ 94; GT3 cho thấy nháp chỉ tìm được 21–28 % vết
5. RF-DETR làm nguồn nháp chính	25–27/10	R@10 0,52; pipeline 9 / 9 bước code xong, nhưng nháp chưa tốt
6. Chuẩn Hydro + đóng băng	28/10	7 lớp Hydro; nhãn v1.5 sai chuẩn nên đóng băng LVL, chuyển sang AutoLine
7. Bàn giao + giám sát AutoLine	29–30/10	QĐ 174 / 176; phản biện, chia gold, rò dữ liệu
2. Phần B có thêm nhật ký từng ngày từ 09/10 đến 28/10:

Mục mới nhất nằm trên cùng. Mỗi ngày có hai phần: Làm gì và Nổi bật (số chính, quyết định, sai sót).
Các mục này viết lại từ nhật ký ngày LVL-DAY-* và git log, nên ghi mức V1 (đọc lại hồ sơ, không đo lại).
Riêng 12–16/10 không có nhật ký ngày, nên mình tóm tắt theo git log và đã ghi rõ điều này trong sổ.
Các số về sau bị thay thì có ghi chú "về sau". Ví dụ: GPT + bản đồ đạt 0,58 trên dev ngày 21/10, nhưng sau đó GT3 cho thấy số trên dev bị thổi phồng.