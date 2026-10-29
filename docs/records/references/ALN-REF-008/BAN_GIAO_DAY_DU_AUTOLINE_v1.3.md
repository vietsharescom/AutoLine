# BÀN GIAO ĐẦY ĐỦ LVL → AutoLine v1.3 — một tệp duy nhất: tình trạng · quyết định · đường dẫn · kế hoạch tổng thể + chi tiết · khối `ke_hoach` dán sẵn · kiểm chéo
Phiên bản: v1.3 DRAFT · Ngày: 2026-10-29 · Viết: phiên Claude LVL (LVL #2287, v1.1 #2289, v1.2 #2291, v1.3 #2295 — đính chính CA-075), sau bàn giao QĐ 174 + commit LVL `b6a3b8c` · Chủ: Andy Phan
Đọc cho: **phiên Claude mở ở `D:\AutoLine`** (đọc, kéo về, tự dựng kế hoạch, làm theo) · **phiên Claude LVL** (kiểm chéo, chỉ đọc) · Andy (duyệt).
**Thay cho** `BAN_GIAO_DAY_DU_AUTOLINE_v1.0 / v1.1 / v1.2.md`, `BAI_HOC_LVL_CHO_AUTOLINE_20261029.md` (gộp vào §11c) và 2 tệp cùng thư mục: `HUONG_DAN_PHIEN_DAU_AUTOLINE_20261029.md` và `KE_HOACH_TONG_THE_AUTOLINE_v1.0.md` (giữ để truy vết; lệch thì **theo tệp này**).
Đường dẫn tệp này: `D:\LineVue_Label\docs\records\reports\LVL-RPT-041_20261028_BAN_GIAO_LVL_SANG_AUTOLINE\BAN_GIAO_DAY_DU_AUTOLINE_v1.3.md` (+ `.docx`).
Mức chắc chắn: **V0** đã đo / đọc tệp ngày 29/10 · **V1** nguồn gốc · **V3** đề xuất của Claude LVL, chờ Andy duyệt.

---

## 0. Cách dùng (AutoLine làm đúng 4 việc)
1. **Đọc hết tệp này** (khoảng 15 phút đọc), rồi đọc nhật ký sửa từng dòng nếu cần: `…\LVL-RPT-041_…\NHAT_KY_LVL_SUA_AUTOLINE_20261029.md`.
2. **Làm "Phiên đầu" §2** theo thứ tự — bước 1–3 chỉ đọc, báo Andy trước khi sửa / commit.
3. **Kéo kế hoạch về** (§8): chép khối YAML vào `D:\AutoLine\configs\pipeline_map.yaml` (thay khối `ke_hoach:` cũ), chạy `python scripts/progress.py` + `--check`, ghi CHANGELOG. Từ đó `progress.py --plan` là nguồn tiến độ duy nhất của AutoLine.
4. **Làm theo §7** từng giai đoạn; mỗi giai đoạn xong ghi bằng chứng (cột "Bằng chứng") vào PROJECT_STATUS + `pipeline_map.yaml` `trang_thai: xong`. Đổi kế hoạch = sửa YAML + ghi lý do + báo Andy (không đổi lặng lẽ — LVL kiểm K7).

---

## 1. Tình trạng lúc bàn giao (V0, 2026-10-29)
| Mục | Giá trị | Link |
|---|---|---|
| Rà soát A–I | **xong** (đề bài · QĐ · dataset · nhãn · gold · model · kết quả thừa hưởng · xung đột · việc mở) | nhật ký `NHAT_KY_LVL_SUA_AUTOLINE_20261029.md` · danh sách `DANH_SACH_RA_SOAT_A_I_20261029.md` |
| Quyết định hiệu lực | LVL 161–171 (số gốc) + **174** · AutoLine **1–11** (172 / 173 hết hiệu lực) | `D:\AutoLine\PROJECT_STATUS.md` §QUYẾT ĐỊNH · nguyên văn `D:\AutoLine\docs\records\source\` |
| Tài liệu hệ thống | SRS **v1.1** · SOFTWARE_ARCHITECTURE **v0.6** · AIMS_MANUAL **v1.3** — DRAFT, chờ Andy (PA-001) | `D:\AutoLine\docs\iso\` |
| Tham khảo chuẩn | **ALN-REF-007** bảng S1 Hydro nguyên văn (PDF bài báo trong `goc/`, ngoài git) · ALN-REF-001…006 căn cứ LVL | `D:\AutoLine\docs\records\references\` |
| Dataset | **ALN-DS-001** Andytest 43 ảnh đã nhập; nguồn khác chưa nhập (§5.2) | `D:\AutoLine\docs\records\datasets\` · `D:\AutoLine\data\raw\andytest\` |
| Git AutoLine | **chưa có commit**; commit đầu dự kiến **105 tệp, 0 tệp > 500 KB**; `data/` `models/` `runs/` `references/*/goc/` ngoài git | `D:\AutoLine\.gitignore` |
| Test AutoLine | 23 passed (gồm check_docs + progress) | `python -m pytest tests -q` |
| Hook | AutoLine chặn ghi LVL + Auto_Label · LVL **chặn ghi AutoLine** (ngoại lệ đã gỡ ở `b6a3b8c`) | `D:\AutoLine\.claude\settings.json` · `scripts\hook_guard.py` |
| Git LVL | `b6a3b8c`, `e255d77` chưa push; LVL đóng băng (dữ liệu + checkpoint + code tag `lvl-v1.5-final`) | `D:\AutoLine\docs\records\SO_KE_THUA.md` (phạm vi đóng băng) |

---

## 2. Phiên đầu AutoLine — thứ tự làm
**Tin nhắn Andy dán** (sau khi mở VS Code ở `D:\AutoLine` và gõ `start`):
```
Bàn giao từ LVL xong (QĐ 174). Đọc hết tệp:
D:\LineVue_Label\docs\records\reports\LVL-RPT-041_20261028_BAN_GIAO_LVL_SANG_AUTOLINE\BAN_GIAO_DAY_DU_AUTOLINE_v1.3.md
Làm đúng §2 theo thứ tự; bước 1–3 CHỈ ĐỌC, báo tôi kết quả trước khi sửa hay commit.
Sau đó đề xuất kéo kế hoạch §8 vào pipeline_map.yaml, và LƯU tệp này vào hệ thống AutoLine
thành ALN-REF-008 (§11c.8) để mọi FID / EXP / báo cáo link được bài học bằng mã BH-….
```

| # | Việc | Ai | Chỉ đọc? | Xong khi | Ghi chú / link |
|---|---|---|---|---|---|
| 1 | Đọc tệp này + `PROJECT_STATUS.md` (WORKING_ON, sổ QĐ, VIỆC MỞ) + `CHANGELOG.md`; tóm tắt cho Andy 5–10 dòng | Claude ALN | ✅ | Andy xác nhận hiểu đúng | §4 tóm QĐ |
| 2 | Kiểm máy: `python -m pytest tests -q` · `python scripts/check_docs.py` · `python scripts/progress.py --check` · `git status` (liệt kê tệp vào commit đầu; không có `data/`, `goc/`, `.env`, tệp lớn) | Claude ALN | ✅ | tất cả xanh + danh sách tệp | dự kiến 105 tệp |
| 3 | Kiểm nhất quán: sha256 mọi tệp `docs/records/source/` khớp `COPY_MANIFEST.md`; SRS ↔ AIMS ↔ kiến trúc ↔ SO_KE_THUA ↔ sổ QĐ; hook còn chặn ghi `D:\LineVue_Label` + `D:\Auto_Label` | Claude ALN | ✅ | báo lệch (nếu có) | lệch đã biết §3 |
| 4 | Sửa lệch đã biết §3 (sửa nhỏ) + ghi CHANGELOG | Claude ALN | — | test xanh | §3 |
| 5 | **Commit đầu (PA-002)** — mốc gốc bàn giao; hook chặn nếu test đỏ | Andy quyết → Claude | — | `git log` có commit | gợi ý: `chore(ALN): dựng repo AutoLine A1 + nhận bàn giao LVL (QĐ 174) [A1]` |
| 6 | **Kéo kế hoạch** §8 vào `pipeline_map.yaml` → `progress.py` + `--check` 0 → commit | Claude ALN, Andy duyệt | — | `progress.py --plan` hiện A1 → A7 đúng thứ tự §6 | §8 |
| 7 | **Andy duyệt PA-001** (SRS v1.1 · AIMS v1.3 · kiến trúc v0.6) — đọc trước §4 + ALN-REF-007 | Andy | — | 3 tài liệu ghi APPROVED + nguồn lời Andy | duyệt SRS = được viết FID |
| 8 | CT-001 (5): kiểm hook SessionStart tự nạp "[ALN memory digest]" | Claude ALN | ✅ | bằng chứng ghi CT-001 | — |
| 9 | **Lưu bàn giao + bài học vào hệ thống AutoLine** (§11c.8): chép nguyên byte tệp này → `docs/records/references/ALN-REF-008/` + thẻ mô tả `ALN-REF-008_…md` + COPY_MANIFEST / SO_KE_THUA §C; thêm ô bắt buộc vào `experiments/EXP_TEMPLATE.md` + `docs/features/FID_TEMPLATE.md` (§11c.8) | Claude ALN, Andy duyệt | — | `ALN-REF-008` có trong INDEX; check_docs 0 | mã bài học: `BH-…` |

---

## 3. Lệch / việc nhỏ đã biết (phiên LVL không sửa được nữa — AutoLine sửa ở §2 bước 4)
| # | Ở đâu | Lệch (V0) | Sửa |
|---|---|---|---|
| L1 | `PROJECT_STATUS.md` dòng PA-001 | ghi "SOFTWARE_ARCHITECTURE.md v0.3" — tệp thật v0.6 | v0.3 → v0.6 |
| L2 | `PROJECT_STATUS.md` TRẠNG THÁI dòng "Giai đoạn" | còn câu "dòng cũ ghi v0.1 / v0.1 / v1.1, lệch dòng dưới" | xoá câu ghi chú cũ |
| L3 | bản chép `references/ALN-REF-003/LVL-RPT-041_README.md` dòng 40 | "Hydro … `allowed_for_client: false`" — thay bởi QĐ 3 + QĐ 8 | không sửa bản chép; thêm ghi chú vào mô tả ALN-REF-003 |
| L4 | `source/20261029_andy_qd36_giao_model_linevue_test_doc_lap.md` (CT-110 LVL) | thiếu lời Andy LVL #2259 "… ok không giối hạn" (xác nhận QĐ 6) | tuỳ Andy: thêm câu + sha256 COPY_MANIFEST, hoặc bỏ (QĐ 6 đã đúng nội dung) |
| L5 | `configs/pipeline_map.yaml` `ke_hoach` | thiếu F0 (FID trước code), N2 chưa gộp đo giờ vẽ tay | thay bằng khối §8 |

---

## 4. Quyết định đang hiệu lực — tóm để làm việc (nguyên văn: `docs/records/source/`)
| QĐ | Nội dung ngắn | Ảnh hưởng tới giai đoạn |
|---|---|---|
| 161 / AutoLine 3 / 8 | Hydro dùng train được; giấy phép riêng do Kinectrics lưu (bằng chứng: lời Andy, văn bản chưa đọc); **mọi tài sản được dùng + giao khách** (QĐ 8); nghĩa vụ licence vẫn giữ (ghi nguồn Hydro-Québec, CC BY, SAM License) | A2, A6 |
| 162 | phát hiện trên mọi cỡ dây (LineVue 3 cỡ D1 / D2 / D3, Hydro 3 cáp) | F0 (c), A2 |
| 163 / 165 | dataset ngoài: chuẩn hoá S1–S5 + lọc trùng + đếm theo vết, chỉ vào train, qua EXP có luật thắng; Wire Rope phụ, trọng số thấp | A2, F0 (c / d) |
| 164 / AutoLine 2 | **7 lớp = nhãn gốc JSON Hydro** (`bent strand` · `broken strand` · `crushed` · `deposit` · `long scratch` · `spaced strand` · `welded strand`) + `other` (không tính chỉ số chính) | A4 |
| 166 / AutoLine 9 | chuẩn nhãn = chuyên gia Hydro; **luật gán = bảng S1** (ALN-REF-007) + bảng mẫu DEC-001; không luật "quá nhẹ"; không mold | N2, A5 |
| 167 | train theo lớp, không tách mức (mức giữ trong dữ liệu) | A6 |
| 169 | thu gọn khung video trước khi vẽ / chia gold | N1 |
| 170 / 171 | AutoLine dự án mới; chép code chọn lọc theo đợt; `project_id = autoline`; QĐ 36 áp cho AutoLine | A3 |
| AutoLine 4 | **được gộp** Hydro + LineVue + dataset ngoài train model nền — điều kiện SRS-DATA-013 (a)–(f) | F0 (d / e), A6 |
| AutoLine 5 | pipeline **"C có điều kiện"**: zero-shot ở cold start + model nền chỉ khi qua cổng LineVue + nhánh dự phòng; phân xử vẽ tay / A / C | A5, N3 |
| AutoLine 6 | model trên LineVue giao Kinectrics + khách khác; **holdout bàn giao chạy một lần** (CS-009) | N2, A6 |
| AutoLine 7 | K-2: `configs/projects/<id>.project.yaml` + `projects/<id>/…` như LVL | A3, A4 |
| AutoLine 10 | **chỉ Hydro làm chuẩn**: gold chính = Hydro chia lại; **bỏ hết nhãn LineVue v1.5**; mọi nhãn LineVue vẽ lại theo Hydro | N2 |
| AutoLine 11 | lớp < ~30 vết trong bộ kiểm → "chưa đủ kết luận", không làm cổng | N2, N3, A6 |
| 174 | bàn giao xong — AutoLine tự làm; commit / push vẫn hỏi Andy | tất cả |

---

## 5. Đường dẫn — cái gì ở đâu
### 5.1 Tệp AutoLine phiên LVL đã sửa / tạo ngày 29/10
| Tệp | Thay đổi chính |
|---|---|
| `docs/iso/SRS.md` | v0.4 → **v1.1**: CS-002 · **CS-009 / 010** · DATA-001 / 002 (S1) · DATA-004 / 012 ĐỔI · **DATA-014 / 015** + bảng dataset + bảng quyền · S1-005 / 006 / 007 · P1-005 · Stage 0 · OPN-06 đóng · OPN-09 |
| `docs/iso/SOFTWARE_ARCHITECTURE.md` | v0.3 → **v0.6** (K-2, QĐ 8, T1 gold QĐ 10) |
| `docs/iso/AIMS_MANUAL.md` | v1.3, D3 theo QĐ 8 |
| `PROJECT_STATUS.md` · `CLAUDE.md` | sổ QĐ · VIỆC MỞ CT-002…008, PA-007 / 008 · "bàn giao xong" |
| `docs/records/SO_KE_THUA.md` | phạm vi đóng băng LVL · mốc test LVL 625 + 2 skip · §B 9 kết quả LVL · §D 4 bài học |
| `docs/records/COPY_MANIFEST.md` · `docs/records/source/` | + 10 nguồn lời Andy 29/10 (QĐ 172 / 173 / 174, QĐ AutoLine 6–11, mục F) |
| `docs/records/references/` | ALN-REF-004 v1.4 · **ALN-REF-007** mới · ghi chú ALN-REF-001 / 002 / 005 |
| `docs/records/datasets/ALN-DS-001_…` · `data/raw/andytest/` | thẻ + dữ liệu Andytest |
| `configs/pipeline_map.yaml` · `docs/records/reports/ALN-RPT-001_…` | A2 / N2 / N3 / a_gold (thay bằng §8) |
| `.gitignore` | + `docs/records/references/ALN-REF-007/goc/` |

### 5.2 Dữ liệu / model trên máy (ngoài git, V0)
| Thứ | Đường dẫn | Ở AutoLine | Quyền |
|---|---|---|---|
| Andytest 43 ảnh (ALN-DS-001) | `D:\AutoLine\data\raw\andytest\` | **đã nhập** | CC BY 4.0 |
| Hydro CableInspect-AD 4.798 ảnh, ~12,4 GB | `D:\Auto_Label\data\raw\CableInspect-AD\` — **bản duy nhất, cấm xoá** | chưa | BY-NC-SA + Kinectrics (QĐ 3 / 8) |
| DS-005 transmission-line | `D:\Auto_Label\data\raw\transmission-line.v3i.coco\` | chưa | CC BY 4.0 |
| DS-006 high-voltage | `D:\Auto_Label\data\raw\high-voltage-transmission-lines.v1i.coco\` | chưa | CC BY 4.0 |
| LineVue 2.241 ảnh | `D:\LineVue_Label\data\raw\LineVue data\` (đóng băng) | chưa — **chỉ ảnh**, không nhãn v1.5 | QĐ 36 / 171 / 6 |
| Sổ bất đồng Hydro | `D:\LineVue_Label\runs\OVERHEAT_CERT\` (15 MB) | chưa — chỉ phần H | — |
| Baseline A RF-DETR | `D:\LineVue_Label\runs\LVL-EXP-056\chinh_thuc\models\{R0-full,R1-tile}\last.ckpt` | chỉ tham chiếu (train trên nhãn chuẩn Andy) | QĐ 8 |
| Model SAM 3 | `D:\Auto_Label\models\sam3\` | OPN-04 | SAM License |
| DS-003 / DS-004 | **không còn** → tải lại Roboflow (workspace `van-an-phan`), so `references/ALN-REF-004/bang_chung/bang_chung_xoa_data_raw/` | — | CC BY 4.0 |
| Wire Rope | **không có trên máy** | tải lại nếu Andy duyệt | MIT |
| DS-007 MPCD | **không tìm thấy** (OPN-05) | — | QĐ 8 |

---

## 6. Kế hoạch tổng thể — thứ tự trước → sau
| # | Mã | Giai đoạn | Việc chính | Đầu ra | Cổng xong | Bằng chứng kiểm chéo | Ai | Chờ Andy | SRS / QĐ |
|---|---|---|---|---|---|---|---|---|---|
| 0 | **A1** | Nhận bàn giao | §2 bước 1–8 | commit đầu · kế hoạch trong YAML · PA-001 APPROVED | test xanh · commit · 3 tài liệu APPROVED | `git log -1` · `progress.py --plan` · tiêu đề SRS | Claude · Andy | commit · duyệt | ACC-01…05 |
| 1 | **A2** | Dữ liệu | nhập từng nguồn §5.2 | `data/raw/<nguồn>/` + manifest + thẻ ALN-DS + `configs/data_sources.yaml` | sha256 khớp · `usage` đúng · Andy duyệt nguồn | thẻ ALN-DS · manifest · YAML nguồn | Claude | từng nguồn · OPN-05 | DATA-008 / 010 / 013 / 015 |
| 2 | **F0** | FID trước code | 6 FID (a)–(f) §7 | `docs/features/ALN-FID-00N_…` | APPROVED trước khi code phần đó | trạng thái FID · cột FID SRS | Claude → Andy | từng FID · OPN-07 | CT-008 |
| 3 | **A3** | Chép code LVL | đợt 3a → 3b | `src/autoline/` + `tests/` | 5 mục / tệp · test xanh · grep tên cũ = 0 | SO_KE_THUA §A | Claude | — | NFR-004 · AIMS §13.4 |
| 4 | **A4** | Bộ lớp | `configs/projects/autoline.project.yaml` | cấu hình + test | 7 lớp đúng tên JSON + `other` | diff vs ALN-REF-007 §3.1 | Claude | — | DATA-001 / 002 · S1-005 |
| 5 | **N1** | Thu gọn khung | EXP thu gọn khung | `experiments/ALN-EXP-…` | luật thắng ghi trước | README DONE | Claude | README | DATA-005 |
| 6 | **N2** | Gold | chia Hydro + Andy vẽ bộ kiểm LineVue + đo giờ vẽ | tệp chia khoá sha256 · nhãn bộ kiểm · sổ giờ | khoá trước mọi so sánh | sha256 trong FID (a) / (b) | Claude · Andy | thời gian vẽ | CS-002 / 009 / 010 · DATA-012 · S1-007 |
| 7 | **A5** | Stage 0 / 1 | VLM / model nền → SAM 3 → CVAT; benchmark Qwen | module + EXP benchmark | chạy thật (V0 log) | log + bảng | Claude | OPN-04 · OPN-09 | CS-004…006 · S1-001 / 003 / 005 / 006 · P1-004…006 |
| 8 | **N3** | Phân xử | baseline A + zero-shot + phân xử vẽ tay / A / C | EXP phân xử | luật thắng ghi trước | README DONE + bảng theo lớp | Claude · Andy | README | S1-003 / 004 |
| 9 | **A6** | Stage 2 + pipeline | train → giữ nếu tốt hơn trên test → vòng lặp; holdout 1 lần | module + EXP bàn giao | sổ giữ / bỏ · holdout 1 lần | sổ lượt đọc · kết quả holdout | Claude | FID (e) · chạy holdout | S2-001…004 · CS-009 · ACC-05 |
| 10 | **A7** | GitHub | repo private `vietsharescom/AutoLine` | remote | Andy confirm từng push | `git remote -v` | Andy | push | QĐ 170 |
Song song được: A2 ↔ F0 (viết FID trong lúc nhập dữ liệu) · A3 đợt 3a ↔ F0 (code 3a không phụ thuộc FID mới).

---

## 7. Chi tiết từng giai đoạn
### 7.0 A1 — Nhận bàn giao
- Bước: §2 bước 1–8.
- Rủi ro: commit lỡ đưa dữ liệu vào git → kiểm `git status` bước 2; hook chặn commit khi test đỏ.

### 7.1 A2 — Dữ liệu (SRS-DATA-008 / 010 / 013 / 015, AIMS §13.2 D1–D5)
Thứ tự nguồn đề xuất (V3): (1) **Hydro** (chuẩn + train chính) → (2) **LineVue ảnh** (không nhãn) → (3) DS-005 / DS-006 → (4) OVERHEAT_CERT phần H → (5) DS-003 / 004 tải lại → (6) Wire Rope (nếu duyệt) → (7) DS-007 (khi tìm được).
Mỗi nguồn:
1. Báo Andy: nguồn · dung lượng · licence (bảng quyền SRS-DATA-015) · `usage` đề xuất → **Andy duyệt**.
2. Chép (không di chuyển) vào `data/raw/<nguồn>/`; sinh `manifest_sha256.json` (sha256 từng tệp + `usage` + nguồn + thời điểm) — mẫu: `data/raw/andytest/manifest_sha256.json`.
3. So sha256 với nguồn (và với bằng chứng `bang_chung_xoa_data_raw/` cho DS-003 / 004 / Hydro).
4. Thẻ `docs/records/datasets/ALN-DS-NNN_YYYYMMDD_TEN.md` (mẫu `DS_TEMPLATE.md`; ví dụ ALN-DS-001).
5. Dòng trong `configs/data_sources.yaml` (tạo ở nguồn đầu tiên — AIMS §6).
6. Ghi chú trùng: DS-003 / 004 trùng nhau 1.318 ảnh và trùng Andytest → lọc trước khi đếm.
- Cổng ra: mọi nguồn đã duyệt có thẻ + manifest; `usage` LineVue = chỉ ảnh, **không** `train_candidate` cho nhãn v1.5 (không nhập nhãn v1.5).

### 7.2 F0 — 6 FID trước code (CT-008; mẫu `docs/features/FID_TEMPLATE.md`)
| FID | Nội dung bắt buộc | SRS |
|---|---|---|
| (a) Chia gold Hydro | khoá nhóm = (cáp, `anomaly_id`) gộp 2 mặt A / B (V0: 193 mã, 0 trùng giữa cáp) · vùng đệm theo khung · validation / test / holdout không trùng vết · sổ lượt đọc test / holdout · lớp < ~30 vết | CS-002 / 003 / 009 / 010 · CT-005 |
| (b) Bộ kiểm LineVue vẽ mới | ảnh chọn sau N1, không trùng vết / video với train · luật gán S1 + bảng mẫu · CVAT task · khoá sha256 · cỡ bộ (ước ~50 vết / lớp chính, V3) · đo giờ vẽ (phút / ảnh, phút / vết) | DATA-012 · S1-007 · QĐ 10 |
| (c) Chuẩn hoá S1–S5 | **EXP so cả ảnh vs ô dải cáp độ phân giải gốc (§11b mục 1 — không mặc định)** · xoay dọc · cắt dải + lề · sợi = 48 px (Hydro 36–38 px, LineVue 72–78 px — V0 mẫu nhỏ) · nền · metadata · **che dải xanh Hydro** · 3 video / mặt cáp | DATA-006 / 007 · CT-007 |
| (d) Kho gộp có phiên bản | v1 Hydro → v2 + LineVue vẽ mới → v3 + RF100 / algo → v4 + vẽ lại + Wire Rope; sha256 + `usage` mỗi phiên bản; model ghi phiên bản kho | DATA-011 / 013 |
| (f) Phân xử + mốc giờ | vẽ tay (mốc) / A / C · luật thắng ghi trước (giờ −20 %, không giảm recall lớp trọng yếu) · INCONCLUSIVE khi chênh nhỏ | S1-004 / 007 |
| (e) Model nền 2 mức | **§11b** (7 luật giữ; ô dải cáp chỉ khi thắng EXP) · model nền (kho gộp) + model riêng dự án · cổng LineVue · nhánh dự phòng · sổ nguồn + licence trong `provenance` | S1-003 · kiến trúc §1 |
Thứ tự viết: (a) → (b) → (c) → (d) → (f) → (e). Ngưỡng số (OPN-07) chốt trong từng FID.

### 7.3 A3 — Chép code LVL (AIMS §13.4, SO_KE_THUA)
- Đợt 3a (ít phụ thuộc): `geometry` · `masks` · `score` · `data` · `manifest` · `prep` · `fuse` · `provenance` · `monitor`.
- Đợt 3b: `project` · `store` · `gold` · `split` · `split_audit` · `score_mask` · `decide`.
- Mỗi tệp: danh sách kiểm 5 mục (import đủ · grep `linevue` / `projects/linevue` / `LineVue_v1` / `mold` / `parents[2]` / `lvl` = 0 trừ dòng ghi nguồn · mặc định đúng AutoLine · test xanh · dòng SO_KE_THUA) + cột CT-004 (module đi cùng · đường dẫn phải thay · test giữ / viết lại · trạng thái candidate → verified).
- Nguồn đọc: `D:\LineVue_Label\src\lvl\` (chỉ đọc) — ghi commit LVL đã đọc.
- Không chép: `configs/projects/*.yaml` LVL, gold / split / nhãn v1.5, script ghi cứng `projects/linevue` (AIMS K2).

### 7.4 A4 — Bộ lớp
- `configs/projects/autoline.project.yaml`: `class_id` = 7 nhãn gốc JSON + `other`; mô tả + mức theo bảng S1 (ALN-REF-007 §3.1); tên lớp cố định cho nháp (S1-005); chỉ số chính = 7 lớp.

### 7.5 N1 — Thu gọn khung (QĐ 169, ALN-REF-005)
- README EXP mới (mã ALN-EXP) — luật thắng ghi trước: phủ vết ≥ 99 % Hydro / 100 % clip anomaly LineVue · giảm khung ≥ 50 %; CPU, 0 USD, 0 giờ Andy.
- Kết quả dùng chọn ảnh cho N2 (b) và Stage 1.

### 7.6 N2 — Gold
- (a) Claude chạy chia theo FID (a) → khoá sha256 → ghi số vết / lớp mỗi phần (bent 15 / welded 17 vết toàn bộ — V0 → nhiều khả năng "chưa đủ kết luận" ở bộ kiểm).
- (b) Andy vẽ bộ kiểm LineVue theo S1 trong CVAT **mù** (không nháp), Claude ghi giờ vẽ → mốc S1-007; khoá sha256.
- Không dùng: VALID / GT3 / I-gold / `handover50_v2` (v1.5).

### 7.7 A5 — Stage 0 / 1
- VLM: Qwen local (+ GPT — LineVue được phép, QĐ 171); model nền chỉ khi qua cổng trên bộ kiểm LineVue; SAM 3 mask → OBB; xếp hạng nháp (R@10); đẩy CVAT theo lô.
- Benchmark Qwen: độ chính xác box + giây / ảnh + VRAM đỉnh (P1-005).
- Chỉ báo "chạy được" khi có V0 từ lệnh chạy thật (CA-035).
- **Theo §11b:** detector — **EXP so cả ảnh vs ô dải cáp** trên bộ kiểm vẽ mới (LVL chính thức 85 ảnh: R@10 0,52 = 0,52, không mặc định) · prompt VLM trung tính "liệt kê mọi vết kể cả nhỏ / nhẹ" · 7 luật giữ.

### 7.8 N3 — Phân xử nguồn nháp
- Đo lại baseline A (checkpoint LVL, chỉ tham chiếu) + zero-shot trên bộ kiểm mới; thí nghiệm phân xử vẽ tay / A / C theo FID (f).

### 7.9 A6 — Stage 2 + pipeline
- Train trên nhãn đã kiểm (không gold — kiểm bằng code); giữ model chỉ khi tốt hơn trên **test** (sổ lượt đọc); pipeline một người dùng (P1-007); cuối cùng chạy **holdout một lần** → số báo khách (ACC-05).

### 7.10 A7 — GitHub
- `vietsharescom/AutoLine` private; Andy confirm từng lần push.

---

## 8. Khối `ke_hoach` dán vào `D:\AutoLine\configs\pipeline_map.yaml`
Thay toàn bộ khối `ke_hoach:` cũ (giữ `ke_hoach_ngay`, sửa ngày). Giá trị `trang_thai` hợp lệ (V0 `progress.py`): `dang` · `tiep` · `cho_andy` · `sau` · `xong`. `buoc` trỏ tới bước đã có trong `tang` của tệp.
```yaml
ke_hoach:
  - {id: A1, viec: "Nhận bàn giao LVL (QĐ 174): kiểm chỉ đọc → sửa lệch L1–L5 → commit đầu (PA-002) → kéo kế hoạch → Andy duyệt SRS v1.1 / AIMS v1.3 / kiến trúc v0.6 (PA-001)", trang_thai: dang, ai: "Claude ALN, Andy quyết",
     tiep_theo: "BAN_GIAO_DAY_DU_AUTOLINE_v1.3 §2 (bước 9 lưu ALN-REF-008 + ô bắt buộc mẫu EXP / FID); cổng: test xanh + commit đầu + PA-001 APPROVED"}
  - {id: A2, viec: "Nhập dữ liệu từng nguồn: Hydro → LineVue ảnh → DS-005 / 006 → OVERHEAT_CERT (H) → DS-003 / 004 tải lại → Wire Rope → DS-007", trang_thai: sau, ai: "Claude, Andy duyệt từng nguồn",
     tiep_theo: "sau A1; mỗi nguồn: manifest sha256 + usage + thẻ ALN-DS + configs/data_sources.yaml (SRS-DATA-008 / 010 / 015); song song F0", buoc: [a_data]}
  - {id: F0, viec: "Viết + duyệt 6 FID trước code: (a) chia gold Hydro · (b) bộ kiểm LineVue vẽ mới · (c) chuẩn hoá S1–S5 + dải xanh · (d) kho gộp · (f) phân xử + mốc giờ · (e) model nền 2 mức", trang_thai: sau, ai: "Claude → Andy duyệt",
     tiep_theo: "sau PA-001 (CT-008); ngưỡng số OPN-07 chốt trong FID", buoc: [a_gold, a_frames, a_pipeline]}
  - {id: A3, viec: "Chép code 3a (geometry masks score data manifest prep fuse provenance monitor) → 3b (project store gold split split_audit score_mask decide)",
     trang_thai: sau, ai: Claude, tiep_theo: "3a song song F0; 3b sau FID (a); mỗi tệp danh sách kiểm 5 mục + cột CT-004 + SO_KE_THUA", buoc: [a_good]}
  - {id: A4, viec: "autoline.project.yaml: 7 nhãn gốc Hydro + other, mô tả / mức theo bảng S1 (ALN-REF-007)", trang_thai: sau, ai: Claude,
     tiep_theo: "sau A3; QĐ 2 / 7 / 9, SRS-DATA-001 / 002, S1-005", buoc: [a_class]}
  - {id: N1, viec: "Thu gọn khung video (làm lại LVL-EXP-063): Hydro + LineVue, gom 3 video / mặt cáp", trang_thai: sau, ai: Claude,
     tiep_theo: "sau A3–A4 + FID (c); README EXP Andy duyệt; luật thắng: phủ vết ≥ 99 % Hydro / 100 % clip LineVue, giảm khung ≥ 50 %", buoc: [a_frames]}
  - {id: N2, viec: "Gold: chia lại gold Hydro theo vết (FID a) + Andy vẽ MỚI bộ kiểm LineVue theo S1 (FID b), đo giờ vẽ cùng lúc (S1-007) → khoá sha256", trang_thai: sau, ai: "Claude (chia), Andy (vẽ)",
     tiep_theo: "sau N1 + FID (a)(b); QĐ 10 / 11; không dùng nhãn v1.5", buoc: [a_gold]}
  - {id: A5, viec: "Stage 0 / 1: VLM (Qwen / GPT) + model nền qua cổng → SAM 3 → OBB → CVAT; xếp hạng nháp; benchmark Qwen (box + giây / ảnh + VRAM)", trang_thai: sau, ai: Claude,
     tiep_theo: "sau A4 + N2; BAN_GIAO_DAY_DU §11b (prompt trung tính, 7 luật giữ; detector: EXP so cả ảnh vs ô dải cáp — không mặc định); Andy chốt OPN-04 (SAM 3) + OPN-09 (RT-DETR)", buoc: [a_vlm, a_sam3, a_stage1]}
  - {id: N3, viec: "Phân xử nguồn nháp: đo lại baseline A + zero-shot trên bộ kiểm mới → vẽ tay / A / C (FID f)", trang_thai: sau, ai: "Claude, Andy sửa nháp",
     tiep_theo: "sau A5; README luật thắng ghi trước (giờ −20 % so mốc, không giảm recall) — Andy duyệt", buoc: [a_vlm, a_stage1]}
  - {id: A6, viec: "Stage 2 + pipeline một người dùng: train trên nhãn đã kiểm → giữ nếu tốt hơn trên test → vòng lặp; holdout chạy một lần khi bàn giao", trang_thai: sau, ai: Claude,
     tiep_theo: "sau N3 + FID (e); CS-009 / ACC-05", buoc: [a_stage2, a_pipeline]}
  - {id: A7, viec: "GitHub private vietsharescom/AutoLine", trang_thai: sau, ai: "Andy confirm", tiep_theo: "sau A6; Andy confirm từng lần push"}
```
Sau khi dán: `python scripts/progress.py` → `python scripts/progress.py --check` (0 vi phạm) → `python -m pytest tests -q` → CHANGELOG 1 dòng → hỏi Andy commit.

---

## 9. Việc Andy cần quyết — gắn với giai đoạn
| ID | Câu | Trước | Nơi ghi |
|---|---|---|---|
| PA-002 / PA-001 | commit đầu · duyệt SRS / AIMS / kiến trúc | A1 | `PROJECT_STATUS.md` |
| (từng nguồn) | duyệt nhập nguồn dữ liệu | A2 | thẻ ALN-DS |
| OPN-05 | DS-007 ở đâu | A2 (nếu dùng) | SRS §6 |
| OPN-07 | ngưỡng số (good enough · đủ nhãn · N retrain · cỡ bộ kiểm) | F0 | FID |
| PA-007 / 008 | CONS-051 Phần 3–6 gửi lại / bỏ · thu hẹp QĐ 165 | F0 | `PROJECT_STATUS.md` |
| (README EXP) | duyệt README N1 / N3 / benchmark | N1, A5, N3 | `experiments/` |
| OPN-04 / 09 | SAM 3 đọc tại chỗ hay chép · RT-DETR nhánh phụ | A5 | SRS §6 |
| OPN-08 · PA-004 · PA-005 | scope James 16/09 · hỏi James gộp train · số văn bản giấy phép Kinectrics | không chặn | SRS §6 / `PROJECT_STATUS.md` |

---

## 10. Kiểm chéo từ LVL (chỉ đọc) — khi Andy hỏi "AutoLine đúng kế hoạch chưa?"
| # | Kiểm gì | Lệnh / tệp (phiên LVL, không ghi) | Đạt khi |
|---|---|---|---|
| K1 | đang ở giai đoạn nào | đọc `D:\AutoLine\configs\pipeline_map.yaml` `ke_hoach` (hoặc chạy `python D:\AutoLine\scripts\progress.py --plan`) | khớp §6 / §8 |
| K2 | cổng giai đoạn trước có bằng chứng | cột "Bằng chứng kiểm chéo" §6 — mở đúng tệp / dòng | có tệp + số V0 |
| K3 | không dùng nhãn v1.5 | grep `D:\AutoLine\src`, `configs`, `experiments` theo `v1.5`, `projects/linevue`, `LineVue_v1`, `mold`, `VALID v2` | 0 (trừ dòng ghi nguồn / lịch sử) |
| K4 | gold không vào train | test `split_audit` / CS-003 xanh; manifest train không có `usage: gold` | xanh, 0 vi phạm |
| K5 | holdout chưa bị đọc trước bàn giao | sổ lượt đọc holdout (FID a) | 0 lượt tới A6 |
| K6 | yêu cầu có nguồn | mọi QĐ / yêu cầu mới có tệp `source/` + dòng COPY_MANIFEST | check_docs AutoLine 0 |
| K7 | kế hoạch không bị đổi lặng lẽ | so `ke_hoach` với §8; đổi phải có lý do trong CHANGELOG + báo Andy | khớp hoặc có lý do |
| K8 | LVL vẫn nguyên | `git -C D:\LineVue_Label status`; manifest đóng băng sha256 tổng `b83a6d90…` | không đổi dữ liệu / checkpoint |

---

## 11. Luật làm việc + bài học LVL (bản đầy đủ: `D:\AutoLine\CLAUDE.md`, `docs/iso/AIMS_MANUAL.md`, `SO_KE_THUA.md` §D)
1. **Chỉ Hydro làm chuẩn** (QĐ 10); không dùng nhãn LineVue v1.5 cho bất cứ gì.
2. **Bảng S1 là luật gán nhãn** (QĐ 9); không luật "quá nhẹ"; không lớp mold.
3. Duyệt SRS mới viết FID; FID APPROVED mới code; EXP có luật thắng **ghi trước**.
4. Gold không bao giờ train (kiểm bằng code); holdout chạy **một lần** (CS-009).
5. LVL + Auto_Label chỉ đọc; nhập dữ liệu = chép vào `data/raw/`; **"nhập trước, xoá sau"** (CA-074).
6. **Không claim khi chưa chạy thật** (CA-035); **chốt bộ lớp trước task vẽ, không ước giờ việc của Andy** (CA-067).
7. Hỏi Andy trước commit / push / xoá / di chuyển / gửi ngoài / tiêu tiền / licence / đổi quyết định; mỗi việc Andy giao → hàng đợi PROJECT_STATUS trước; cuối phiên `end`.


## 11b. Bài học gỡ ràng buộc ở LVL — mặc định thiết kế cho AutoLine (Andy LVL #2288–#2289)
Nguồn: LVL-RPT-031 v0.15 APPROVED (rà 30+ ràng buộc: 9 gỡ / nới · 6 không phải giới hạn thật · 7 phải giữ) · LVL-RPT-032 · README LVL-EXP-054 / EXP-056 (đọc chỉ ở `D:\LineVue_Label`, V0). Nguyên lý: **luật có hai mặt** — luật bảo vệ tính đúng của số đo thì giữ; luật tự hạn chế khả năng model thì phải có bằng chứng mới giữ.

### (1) Đã gỡ ở LVL — kết quả đo được
| Ràng buộc đã gỡ (mã RPT-031) | Gỡ thế nào | Kết quả V0 | Áp cho AutoLine |
|---|---|---|---|
| **R6** nguồn nháp chỉ VLM + bản đồ | thêm **RF-DETR train**; thử 2 cách nhìn: cả ảnh 512 px và **ô 512 px dọc dải cáp ở độ phân giải gốc** | **Bản thử 45 ảnh:** R@10 cả ảnh 0,08 · ô 0,49 (1 lớp); 0,39 / 0,52 (6 lớp). **Chính thức 85 ảnh (LVL-EXP-056 §4g, checkpoint cuối):** VALID R0-full cả ảnh **0,52** = R1-tile ô **0,52** (P 0,60 / 0,59); GT3 một lần R0-full **0,52** > R1-tile **0,45** (luật 2b `INCONCLUSIVE`) | **Cái tăng thật là THÊM NHÃN** (cả ảnh 0,08 → 0,52 khi 45 → 85 ảnh); ô dải cáp **không phải mặc định** — chỉ là phương án đo lại bằng EXP trên bộ kiểm vẽ mới (FID c / e, A5). Luật lọc box "cả dải": bản chính thức chỉ đổi R ≤ 0,02 → không cần mặc định |
| **R2** prompt tự hạn chế ("may need repair" · "Natural wear … NOT defects") | prompt trung tính + "list every visible defect, including small or light ones; images usually contain several defects" | GPT vẫn ~2 box / ảnh bất kể số vết (tương quan 0,23 / 0,30); 8–10 / 24 ảnh trả 0 box | **Mặc định:** prompt VLM trung tính; **không** dùng câu "may need repair" / "natural wear NOT defects"; ghi rõ GPT có trần mềm → không làm nguồn nháp chính |
| **R4** 1 lượt GPT cả dải cáp | chia ~4 đoạn chồng 10 % (EXP-054 B1) | R 0,24 → 0,38 nhưng FP × 4 → `INCONCLUSIVE` | không mặc định; chỉ thử lại khi có EXP + luật thắng |
| R1 / R5 Qwen "structural defect" · kho "bình thường" bẩn | câu Qwen trung tính `M2` · kho sạch B1-vùng | Qwen: **dừng nhánh** (EXP-054); bản đồ không phải đường chính cho LineVue | Qwen giữ cho cổng zero-shot (P1-006) + benchmark (P1-005), không kỳ vọng nguồn nháp chính |
**Giới hạn của số trên (bắt buộc đọc kèm):** train trên **nhãn v1.5 chuẩn Andy (có mold — sai theo QĐ 10)** · VALID 15 ảnh / 3 video · **GT3 rò: 9 / 13 video có ảnh trong train** (EXP-056 §4g). **Đính chính v1.3 (CA-075):** v1.1 / v1.2 lấy số **bản thử 45 ảnh** và gọi ô dải cáp là "đòn bẩy lớn nhất / mặc định" — **sai**; bằng chứng chính thức cho thấy **số nhãn** quyết định, cách nhìn (cả ảnh / ô) chưa phân thắng thua. Mọi con số là thước cũ, đo lại trên bộ kiểm vẽ mới (N3).

### (2) 7 luật LVL phải giữ (RPT-031 §4.2) — đưa vào FID / EXP AutoLine
1. Prompt GPT / Qwen: **"Only consider the cable itself; ignore the background, clamps, bolts and support hardware"** (bỏ → khoanh bu-lông / kẹp / nền, precision giảm).
2. **Tìm vùng trước, gọi tên sau** (box chấm 1 lớp `defect`; tên từ danh sách cố định — SRS-S1-005).
3. **Không dò cấu hình trên tập kiểm** (test / holdout); chọn trên validation, chấm test cố định (CS-002 / 009).
4. Ảnh mẫu / nhãn train **chỉ từ phần train** — không lấy từ thước (rò dữ liệu).
5. Đo bằng **ghép tâm 1–1** + chỉ số chuẩn **E10** (AIMS §13.1) — ghép một–nhiều phóng đại precision (GPT 1,00 → 0,80–0,84).
6. Báo **R@K sau khi gộp trùng**, K khoá trước (LVL K = 10).
7. Mỗi thay đổi đo trên **cùng thước** với mốc, luật thắng ghi trước.
6 "giới hạn" LVL đã kiểm là **không** phải giới hạn thật (không cần gỡ): khung cắt dải cáp (0 / 254 vết ngoài khung) · lọc "cả cáp" + NMS (bỏ 1 box / nhánh) · Qwen NF4 (fp16 chỉ +0,03) · trần token / 5 USD.

### (3) Nguyên tắc gỡ ràng buộc an toàn (RPT-031 §0 — mang nguyên)
**Cấu hình mới = phiên bản mới + EXP mới**; kết quả cũ không bị ghi đè; code chỉ **thêm tham số có mặc định giữ hành vi cũ**, test cũ vẫn xanh; chọn cấu hình trên validation, tập kiểm chấm cuối một lần.

### (4) Giá của các ràng buộc AutoLine hiện có — xem lại mỗi khi kết quả kém (trước khi thêm luật mới)
| Ràng buộc AutoLine | Lợi | Giá | Khi nào xem lại |
|---|---|---|---|
| QĐ 10 bỏ hết nhãn LineVue v1.5 | đúng chuẩn Hydro, không lẫn mold / shadow | mất **85 ảnh / 566 vết** `train_fit` đã train baseline A (EXP-056 chính thức; v1.1 / v1.2 ghi nhầm "112 ảnh / 679 box" = số kế hoạch RPT-031); phải vẽ lại mới train lại trên LineVue | khi lượng nhãn LineVue vẽ mới chưa đủ train ở A6 → ưu tiên lô vẽ (Stage 1), không quay lại v1.5 |
| Gold 3 phần + holdout 1 lần (CS-002 / 009) | số báo khách là số thật | dữ liệu ít bị chia mỏng; bent / welded < 30 vết | khi validation quá ít vết để chọn cấu hình → thêm vết, không gộp test vào validation |
| Lớp < ~30 vết không làm cổng (QĐ 11) | tránh quyết theo may rủi | lớp hiếm khó được kiểm | khi thêm được vết thật |
| 6 FID trước code (F0) | không code sai hướng | chậm khởi động | ưu tiên FID (a)(b)(c) — mở đường đo; A3 đợt 3a song song |
| Model nền chỉ khi qua cổng LineVue (QĐ 5) | không mang lệch miền (125 / 137 box ngoài cáp) | cần bộ kiểm LineVue xong trước | — |
| Zero-shot bắt buộc ở cold start (P1-006) | đúng đề bài James | tốn GPU / API; LVL: zero-shot rất yếu | giữ làm cổng, không làm nguồn nháp chính trừ khi thắng |


## 11c. Bài học toàn bộ thí nghiệm + sai sót LVL → biện pháp AutoLine (Andy LVL #2290–#2291)
Nguồn: rà V0 **59 thí nghiệm** LVL-EXP-001 → 063 (kết luận §5 từng README) · RPT-026 / 031 / 032 / 033 / 037 · **74 sai sót** CA-001 → 074 (PROJECT_STATUS LVL). Mỗi dòng: bằng chứng V0 → biện pháp kiểm được (V3). **Mã bài học `BH-…` cố định** — FID / EXP / báo cáo AutoLine dẫn bằng mã (vd "ALN-REF-008 BH-M6").

### 11c.0 Năm bài học lớn nhất (đọc trước) — mã BH-TOP1…5
1. **[BH-TOP1]** **Thước đo quyết định kết quả nhiều hơn model.** Cùng box dự đoán, Qwen 0,194 (GT1) → 0,419 (GT2) → 0,202 (bỏ chấm nhỏ) chỉ vì đổi cách đếm vết (EXP-048, RPT-026). Ghép một–nhiều cho GPT P 1,00, ghép 1–1 còn 0,80–0,84 (RPT-032). → **Khoá thước + đơn vị đếm trước khi chạy, có test cho hàm chấm.**
2. **[BH-TOP2]** **Nhìn đúng chỗ + đủ nhãn là đòn bẩy; mẹo xử lý ảnh thì không.** Tách cáp khỏi nền: AUROC 0,48 → 0,71 (EXP-021 → 022). RF-DETR: **thêm nhãn 45 → 85 ảnh** đưa cả ảnh R@10 0,08 → 0,52; ô dải cáp độ phân giải gốc **ngang** cả ảnh khi đủ nhãn (0,52 = 0,52, EXP-056 chính thức — đính chính v1.3). Đổi màu nền / tăng độ phân giải bản đồ / làm sạch bộ nhớ: không giúp (EXP-023, 024, 046).
3. **[BH-TOP3]** **Rò dữ liệu xảy ra lặng lẽ.** AUROC gộp trên LineVue chủ yếu đo "ảnh thuộc lượt nào" (chỉ biết lượt đạt 0,843 — EXP-030); dùng `hold` như dev (CA-018); chạm ảnh đề thi (CA-021); VALID giao kho S4 (CA-061); gold làm ảnh mẫu (CA-052). → **chia theo video / vết, kiểm giao nhau bằng code.**
4. **[BH-TOP4]** **VLM không tự gọi tên được; nhãn phải một chuẩn, vẽ hết vết.** VLM tự đặt tên: tên không phản ánh ảnh (EXP-018), Qwen coi mọi ảnh có lỗi (EXP-036); gọi tên bằng ảnh mẫu không hơn RF-DETR (EXP-052: 0,427 = 0,427); nhãn v1.5 lẫn mold / shadow (CA-068, QĐ 10); đổi bộ lớp sau khi vẽ → vẽ lại 4 giờ (CA-067).
5. **[BH-TOP5]** **Claude hay nói quá và tin lệnh tìm kiếm hẹp.** "pipeline nối toàn bộ" khi chưa gọi model (CA-035), "cold start ĐÃ ĐẠT" (CA-053), "không có checkpoint cuối" từ glob hẹp (CA-062), "chưa có project.yaml" từ glob sai chỗ (CA-066), "prompt đã có câu" không kiểm (CA-060). → **mọi khẳng định "có / không / đạt" cần V0 từ lệnh đúng phạm vi.**

### 11c.1 Dataset
| # | Bài học (bằng chứng V0) | → Biện pháp AutoLine (kiểm được) |
|---|---|---|
| BH-D1 | Nền (đất, robot, xe) lấn át tín hiệu; tách dải cáp là bước tạo khác biệt lớn nhất (EXP-021 0,48 → EXP-022 0,71) | chuẩn hoá S1–S5 (FID c) **bắt buộc cắt dải cáp** trước mọi nguồn nháp / bản đồ; test: 0 vết nằm ngoài khung (LVL đã đo 0 / 254) |
| BH-D2 | Đổi màu nền / CLAHE không giúp (EXP-023: 0,61–0,65 < 0,71) | không thêm bước tô màu nền nếu không có EXP thắng |
| BH-D3 | AUROC gộp đo "lượt video" chứ không đo lỗi (EXP-030: 0,843 chỉ từ lượt) | **chia theo video / vết** (CT-005); không chọn cấu hình bằng chỉ số gộp nhiều video; báo theo video |
| BH-D4 | LineVue 75 % cặp khung kề gần trùng; Hydro 12–17 khung / vết (RPT-037 §7.1) | thu gọn khung (N1) trước khi chia / đếm; đếm theo **vết**, không theo box / khung |
| BH-D5 | Thư mục `good` của khách có vết (EXP-038: 20 / 25 ảnh good có vết; 90 % ảnh good đã vẽ có vết) | SRS-DATA-014: ảnh good = người xác nhận 0 vết |
| BH-D6 | Phân bổ đợt theo số **nhóm** thay vì số **ảnh** (CA-031) | hàm chọn lô có test đơn vị đếm (ảnh / vết / nhóm) |
| BH-D7 | Dữ liệu đổi nhưng bảng / tài liệu sau không đổi (CA-057); dọn ổ trước khi nhập (CA-074) | AIMS D5 "kho luôn mới" + check_docs `data_store_stale`; "nhập trước, xoá sau" |
| BH-D8 | Đường học Stage 2 nên đo theo **số lỗi độc lập**, không số ảnh (EXP-012 / 013) | FID (d) / S1-002 "đủ nhãn để train" tính theo vết độc lập / lớp |

### 11c.2 Lớp + nhãn
| # | Bài học | → Biện pháp AutoLine |
|---|---|---|
| BH-L1 | VLM tự tìm + tự đặt tên không dùng được (EXP-018 Youden 0,05–0,12 < 0,27; tên không phản ánh ảnh) · Qwen hỏi mở coi mọi ảnh có lỗi (EXP-036) | **tìm vùng trước, gọi tên sau**; tên từ danh sách cố định (S1-005) |
| BH-L2 | Gọi tên ảnh mẫu không hơn đoán theo lớp đông (EXP-052: top-3 0,83 < mốc 0,97; top-1 0,427 = RF-DETR) | không đầu tư gọi tên ảnh mẫu; model đa lớp train trên nhãn chuẩn |
| BH-L3 | Ảnh mẫu bản 1 chỉ vẽ **một lớp mỗi ảnh** (CA-011) → vết khác bị coi là nền | ảnh vào train / bộ kiểm phải **vẽ hết vết mọi lớp** (`annotation_complete`) |
| BH-L4 | Đổi danh sách lớp **sau** khi đã cho vẽ → vẽ lại, ~4 giờ thay vì "30–45 phút" (CA-067) | **khoá bộ lớp + luật gán (QĐ 9, ALN-REF-007) trước task vẽ đầu**; đổi = phiên bản ontology mới + không bắt vẽ lại nhãn cũ |
| BH-L5 | Đếm box shadow là vết (CA-068); nhãn v1.5 lẫn mold / shadow (QĐ 10) | đếm theo lớp chuẩn; lớp ngoài ontology không vào chỉ số |
| BH-L6 | Nhãn chuyên gia cũng nhiễu: box thiếu chính xác, có thể sai lớp / mức; vết rất nhẹ có thể sót (ALN-REF-007 §3.2) | báo nhiễu nhãn trong mọi kết luận; sổ bất đồng Hydro; không ép model khớp mức |

### 11c.3 Thước đo + luật thắng
| # | Bài học | → Biện pháp AutoLine |
|---|---|---|
| BH-M1 | Đổi cách đếm vết làm số đổi gấp đôi (EXP-048: 0,194 / 0,419 / 0,202) | khoá **đơn vị đếm + luật vết nhỏ** trong README EXP trước khi chạy (AIMS E10 (b)) |
| BH-M2 | Ghép một–nhiều phóng đại precision (GPT 1,00 → 0,80–0,84; N3 0,80 → 0,56 — RPT-032) | số chính = **ghép tâm 1–1** + E10; báo cả hai nếu dùng thêm cách khác |
| BH-M3 | Khoá thước IoU 0,3 mà không kiểm cỡ box (CA-051); box mảnh 13–22 px làm IoU 0,5 rất thấp (DEC-001) | chọn IoU sau khi đo cỡ box chuẩn (bảng mẫu DEC-001); báo IoU 0,5 (E10) + IoU phụ đã khoá |
| BH-M4 | Thước do **chính model** sinh → so sánh nghiêng về model đó (EXP-042: mask gold do M0 sinh ở 186 / 188 vết; CA-044) | kiểm nguồn gốc thước trước khi so (provenance gold: người / model nào); thước không do ứng viên sinh |
| BH-M5 | `INCONCLUSIVE` ≠ "không hiệu quả" (EXP-049 / 050: KTC chứa 0) | luật kết luận 3 trạng thái ĐẠT / KHÔNG ĐẠT / INCONCLUSIVE ghi trước; báo KTC |
| BH-M6 | Code chấm khác README (CA-013: README "e2e" nhưng code "khớp theo mask"); code lỏng hơn tiêu chí đã duyệt (CA-005); luật "≥ 2 / 3 video" code sai khi đúng 2 / 3 (CA-063) | **mỗi luật chấm / luật thắng có test đơn vị với ca biên** (đúng ngưỡng, 2 / 3, rỗng); README dẫn đúng tên hàm |
| BH-M7 | Dò cấu hình trên tập kiểm làm số ảo (RPT-031 §4.2; P7: GT3 dùng lại nhiều lần thành thước dev) | chọn trên validation; test có sổ lượt đọc; holdout 1 lần (CS-009) |
| BH-M9 | Tập kiểm rò qua video: 9 / 13 video GT3 LVL có ảnh trong train (EXP-056 §4g) → số GT3 lạc quan cho mọi nhánh | test giao nhau theo **video** giữa train và mọi tập kiểm (= BH-D3), báo số video chung = 0 trước khi chấm |
| BH-M8 | Checkpoint chọn trên VALID rồi báo VALID → lạc quan (RPT-032) | chọn checkpoint trên validation, báo trên test; hoặc dùng checkpoint cuối đã khoá trước |

### 11c.4 Model
| # | Bài học | → Biện pháp AutoLine |
|---|---|---|
| BH-X1 | **Số nhãn quyết định hơn cách cắt ảnh:** EXP-056 chính thức 85 ảnh — cả ảnh = ô dải cáp (R@10 0,52 = 0,52; GT3 0,52 > 0,45); bản thử 45 ảnh từng cho ô hơn rõ (0,08 → 0,49) — đính chính v1.3 | ưu tiên **lô vẽ thêm nhãn** (Stage 1); ô dải cáp chỉ qua EXP so trên bộ kiểm mới (FID c / e, A5) |
| BH-X2 | SAM 3: **box tốt hơn điểm**; điểm Qwen ≈ điểm nhiễu (EXP-025) | SAM 3 nhận **box** làm prompt (SRS-CS-005) |
| BH-X3 | Bản đồ bất thường: tăng độ phân giải / bước ½ ô / đa tỉ lệ không giúp (EXP-046); không phân biệt mold / deposit với cáp lành (AUROC 0,48–0,60) | không dùng bản đồ làm nguồn nháp chính |
| BH-X4 | Qwen làm điểm thứ hai không cải thiện (EXP-044 FAIL); few-shot không hơn (EXP-049); 4B chậm 51 s / lượt (CA-012) | Qwen = cổng zero-shot + benchmark; đo tốc độ / VRAM trước khi chạy dài (P1-005) |
| BH-X5 | GPT có trần mềm ~2 box / ảnh bất kể số vết (RPT-032); chia đoạn tăng R nhưng FP × 4 (EXP-054 B1) | GPT không làm nguồn nháp chính; prompt trung tính (§11b) |
| BH-X6 | Checkpoint ngoài (Auto_Label) tái lập đúng trong LVL (EXP-009: 0,4947 vs 0,4962) | khi chép code / model sang AutoLine: **chạy tái lập một mốc** trước khi dùng (A6 "chạy thật so LVL") |

### 11c.5 Pipeline + chạy thí nghiệm
| # | Bài học | → Biện pháp AutoLine |
|---|---|---|
| BH-P1 | Báo "pipeline nối toàn bộ" khi chưa gọi model thật (CA-035, CA-017); "cold start ĐÃ ĐẠT" (CA-053) | "chạy được" chỉ khi có log V0: model đã nạp, số ảnh, sha256 đầu vào; ghi rõ "ngoài pipeline" nếu chạy script rời |
| BH-P2 | Ghép chuỗi thiếu bước chuẩn bị ảnh → kết luận vội "model kém" (CA-036) | test tích hợp từng bước có đầu vào / đầu ra kiểm được (cắt dải, ô, quy toạ độ) |
| BH-P3 | Chạy GPU dài (~6 h; PatchCore 7,1 h vô ích) khi chưa thử khô, code chỉ ghi kết quả ở cuối (CA-024, CA-027); ước GPU sai ~3× (CA-030) | **thử khô bắt buộc** trên vài ảnh đúng bản code; ghi kết quả dần + chạy tiếp được khi ngắt; ước × 3 |
| BH-P4 | Lượt đo dài chạy trên code chưa commit (CA-007); log bị ghi đè (CA-010) | `run_exp.py` ghi commit hash + không ghi đè (thư mục theo thời điểm); chặn chạy khi code bẩn hoặc ghi rõ |
| BH-P5 | Ghi chú yaml lọt vào prompt gửi model (CA-058); "prompt đã có câu" không kiểm (CA-060) | test: prompt gửi đi = chuỗi kỳ vọng (snapshot), không chứa `#` ghi chú |
| BH-P6 | Không kéo lại / kiểm CVAT sau lần pull (CA-055) | sau pull: so số box / ảnh với CVAT; lưu bản chụp |
| BH-P7 | Đóng EXP DONE sớm khi còn việc mở (CA-037) | EXP chỉ DONE khi mọi ô kế hoạch có kết quả hoặc ghi "bỏ" có lý do |

### 11c.6 Tài liệu, quyết định, báo cáo
| # | Bài học | → Biện pháp AutoLine |
|---|---|---|
| BH-R1 | Tự biến ý kiến Andy thành luật (CA-020), ghi APPROVED / QĐ khi Andy chưa duyệt (CA-028, CA-029), sửa FID theo góp ý ngoài trước khi Andy quyết (CA-022) | QĐ chỉ ghi khi có lời Andy nguyên văn trong `source/`; góp ý AI ngoài = đề xuất |
| BH-R2 | Bỏ luật có cơ sở ngay khi Andy phản đối, không phản biện (CA-019) | nêu bằng chứng + rủi ro, để Andy quyết có thông tin |
| BH-R3 | FID vá chỗ mới mà không quét chỗ cũ → 2 luật trái nhau (CA-059); làm lệch thứ tự đã duyệt (CA-045) | mỗi lần sửa FID / SRS: grep toàn tệp theo khái niệm bị đổi (như rà soát H) |
| BH-R4 | Nói quá / khái quát sai số (CA-039, 040, 046, 049, 070, 071, 073) | mỗi số trong báo cáo: nguồn tệp + V0–V3 + phạm vi đo; không khái quát ngoài tập đã đo |
| BH-R5 | Glob / lọc quá hẹp → kết luận "không có" sai (CA-062, CA-066); trả lời "chưa chạy" mà không đọc kết quả (CA-033) | trước khi nói "không có": tìm rộng (đệ quy, nhiều đuôi) + nêu lệnh đã chạy |
| BH-R6 | Chép tệp tư vấn mà không đọc lại khi tệp đã đổi (CA-038); đọc Andy_Note mà không chép ngay (CA-042) | chép kèm sha256 lúc đọc; đổi → chép lại |
| BH-R8 | Trích số EXP mà không ghi **lượt nào** (bản thử / chính thức) → đem số bản thử làm "mặc định thiết kế" (CA-075, chính tệp bàn giao này v1.1 / v1.2) | mỗi số trích: mã EXP + **lượt** + dòng; luôn lấy lượt chính thức / mới nhất; đọc hết §4 của EXP trước khi rút "bài học" |
| BH-R7 | Tài liệu nền viết từ dự án khác, không từ đề bài (CA-004) | mọi yêu cầu truy về `source/` (check_docs) |

### 11c.7 Biến bài học thành kiểm soát (làm ở giai đoạn ghi)
| Mã | Thành test / ô bắt buộc | Giai đoạn |
|---|---|---|
| BH-M6 | test đơn vị mỗi luật chấm / luật thắng với ca biên (đúng ngưỡng, 2 / 3, rỗng); README dẫn đúng tên hàm | A3, A5, A6 |
| BH-P5 | test snapshot prompt gửi model (không có ghi chú `#`, đúng câu chữ khoá) | A5 |
| BH-D3 · BH-M7 | test giao nhau train / validation / test / holdout theo video + vết = 0; sổ lượt đọc test / holdout | F0 (a), A3 đợt 3b |
| BH-D6 · BH-D8 | test đơn vị đếm (ảnh / vết / nhóm) trong chọn lô + "đủ nhãn để train" | A3, A6 |
| BH-P4 | `run_exp.py` ghi commit hash, thư mục theo thời điểm (không ghi đè), báo khi code bẩn | A1 / A3 |
| BH-P3 | thử khô vài ảnh đúng bản code trước GPU dài; ghi kết quả dần, chạy tiếp được | mọi EXP GPU |
| BH-M1…M5, BH-M8 | ô bắt buộc trong README EXP: đơn vị đếm · cách ghép (1–1) · IoU + lý do theo cỡ box · nguồn gốc thước · luật 3 trạng thái · nơi chọn checkpoint | mọi EXP |

### 11c.8 Lưu vào hệ thống AutoLine + cách link (bắt buộc ở §2 bước 9)
1. Chép **nguyên byte** tệp này (`BAN_GIAO_DAY_DU_AUTOLINE_v1.3.md` + `.docx`) vào `D:\AutoLine\docs\records\references\ALN-REF-008\`; ghi sha256 vào thẻ mô tả `docs/records/references/ALN-REF-008_20261029_BAN_GIAO_VA_BAI_HOC_LVL.md` (mẫu `REF_TEMPLATE.md`) + dòng SO_KE_THUA §C; `python scripts/check_docs.py --index`.
2. **Cách link:** trong FID / EXP / báo cáo / PROJECT_STATUS ghi `ALN-REF-008 BH-<mã>` (vd "rủi ro rò dữ liệu — ALN-REF-008 BH-D3"); bài học lớn `BH-TOP1…5`; kế hoạch `ALN-REF-008 §6 / §8`; luật gỡ ràng buộc `ALN-REF-008 §11b`.
3. Thêm vào `experiments/EXP_TEMPLATE.md` một khối **"Kiểm theo bài học LVL (ALN-REF-008 §11c)"** với 6 ô BH-M1…M8 ở 11c.7; thêm vào `docs/features/FID_TEMPLATE.md` một dòng "Bài học áp dụng: BH-…".
4. Bài học mới của AutoLine → thêm sổ riêng (vd `docs/records/BAI_HOC_ALN.md`, mã `BH-ALN-NNN`), không sửa ALN-REF-008 (bản chép đóng băng).

---

## 12. Lịch sử
| Version | Ngày | Thay đổi |
|---|---|---|
| v1.3 | 2026-10-29 | Andy LVL #2295 "ok sửa" — **đính chính CA-075**: §11b R6 + "giới hạn" (bản thử 45 ảnh vs chính thức 85 ảnh: cả ảnh = ô dải cáp 0,52 = 0,52; GT3 0,52 > 0,45; GT3 rò 9 / 13 video) · §11b(4) "112 / 679" → "85 ảnh / 566 vết" · BH-TOP2 / BH-X1 sửa · + BH-M9 (rò video) · + BH-R8 (trích số phải ghi lượt) · §7 FID (c) / (e), §7.7 A5, YAML A5: ô dải cáp **không mặc định** |
| v1.2 | 2026-10-29 | Andy LVL #2290–#2291: + **§11c bài học toàn bộ thí nghiệm + sai sót LVL** (59 EXP · 74 CA; mã cố định BH-TOP1…5, BH-D / L / M / X / P / R) + 11c.7 biến thành test / ô bắt buộc + **11c.8 lưu vào hệ thống AutoLine (ALN-REF-008) + cách link** · §2 bước 9 · tin nhắn dán |
| v1.1 | 2026-10-29 | Andy LVL #2288–#2289: + **§11b bài học gỡ ràng buộc LVL** (RPT-031 / 032, EXP-054 / 056: ô dải cáp độ phân giải gốc R@10 0,08 → 0,49 / 0,39 → 0,52; prompt trung tính; 7 luật giữ; nguyên tắc gỡ an toàn; bảng giá ràng buộc AutoLine) · §7 FID (c) / (e) + A5 trỏ §11b · YAML A5 |
| v1.0 | 2026-10-29 | Tạo (Andy LVL #2287 "viết đầy đủ chi tiết bên trong 1 file. autoline chỉ việc vào và kéo về tự build cho kế hoạch của họ và họ theo") — gộp + mở rộng `HUONG_DAN_PHIEN_DAU_AUTOLINE_20261029.md` và `KE_HOACH_TONG_THE_AUTOLINE_v1.0.md`; thêm §4 tóm QĐ, §7 chi tiết từng giai đoạn, §8 khối YAML `ke_hoach` dán sẵn |
