# ALN-REF-012 — Quy trình chuẩn quản lý dự án AI theo lưu đồ pipeline (bài mẫu, lấy AutoLine làm ví dụ)
ID: ALN-REF-012 | Version: v1.0 | Status: DONE | Date: 2026-10-31
Nguồn: ISO/IEC 5338:2023 (tóm tắt [IEC](https://webstore.iec.ch/publication/90754), [SCC](https://scc-ccn.ca/standardsdb/standards/2053580)) · ISO/IEC/IEEE 29148 truy vết yêu cầu (nguồn thứ cấp: [Wikipedia](https://en.wikipedia.com/wiki/Requirements_traceability), [ReqView](https://reqview-homepage.netlify.app/blog/requirements-traceability-matrix)) · CRISP-ML(Q) ([ml-ops.org](https://ml-ops.org/content/crisp-ml), [Studer và cộng sự, arXiv 2003.05155](https://arxiv.org/pdf/2003.05155v1)) · 3 slide James (`docs/records/source/20261009_james_slides/`) · Andy phiên 2026-10-31 (hàng đợi #260–#264) | Độ tin cậy: V2 (toàn văn ISO phải mua, chưa đọc; cách áp dụng là của Claude, V3) | Thẻ: ISO, quản lý dự án, pipeline, template
Dự án: AutoLine (project_id: autoline)

## 1. Tóm tắt (điều cần nhớ)
1. **Quản lý theo lưu đồ của hệ thống, không theo đợt viết code.** Lưu đồ nguồn (ở đây: 3 slide James) là xương sống; mọi thứ khác treo vào từng bước của lưu đồ.
2. **Mỗi bước có một chuỗi cố định:** thiết kế (FID) viết → duyệt → code + test → nối vào chỗ chạy → thí nghiệm (EXP) chạy → ĐẠT → nghiệm thu → sang bước kế.
3. **Một bảng duy nhất** (ma trận truy vết, RTM) cho người giám sát: dòng = bước, cột = FID / code / EXP / kết quả / việc. Máy tính từ hồ sơ, không ai sửa tay.
4. **Mỗi FID thuộc đúng một bước; mỗi epic là một đoạn liền của lưu đồ.** Không có FID kiểu "đợt chép code" gom nhiều bước.
5. **Làm vượt bước chỉ khi bước trước đang chờ người**, và phải ghi rõ trong ô "đang làm".

## 2. Dùng cho
- AutoLine: `configs/pipeline_map.yaml` (mục `quy_trinh`, `dang_lam`) → `scripts/progress.py` → bảng "Quy trình từng bước" đầu `docs/records/Andy_Note/Main reports/pipeline.html`.
- Dự án mới: chép mục 3.2–3.8 làm khung; thay lưu đồ nguồn và danh sách bước.
- Đề xuất chia lại epic theo bước (§3.7) **chờ Andy duyệt** (hàng đợi #263); chưa áp dụng.

## 3. Nội dung

### 3.1 Chuẩn căn cứ (thế giới làm gì)
| Chuẩn | Nói gì (tóm tắt) | Lấy gì vào quy trình |
|---|---|---|
| **ISO/IEC 5338:2023** — vòng đời hệ thống AI (JTC 1/SC 42) | Quản lý AI theo **giai đoạn vòng đời**; dựa trên ISO/IEC/IEEE 12207 (phần mềm) + 15288 (hệ thống), thêm quy trình riêng cho AI. Phần không phải AI dùng lại 12207 / 15288 | Lưu đồ nguồn = các giai đoạn vòng đời của dự án |
| **ISO/IEC/IEEE 29148** — kỹ thuật yêu cầu, truy vết | Ma trận truy vết: **dòng = yêu cầu**, cột = thiết kế → code → test → bằng chứng → trạng thái; truy xuôi (nhu cầu → vận hành) và ngược (tệp → yêu cầu gốc) | Bảng một trang: dòng = bước, cột = FID → code → EXP → kết quả |
| **CRISP-ML(Q)** — quy trình dự án ML có đảm bảo chất lượng | 6 pha có thứ tự: hiểu bài toán + dữ liệu → chuẩn bị dữ liệu → xây model → đảm bảo chất lượng → triển khai → theo dõi. **Mỗi pha: danh sách việc + rủi ro + cách kiểm.** Được quay lại pha trước theo kết quả; model chỉ triển khai sau khi bước đánh giá đạt | Mỗi bước có FID (việc) + EXP (kiểm); cổng đạt trước khi sang bước kế |

Ba chuẩn cùng một ý: **lưu đồ → giai đoạn → bước → thiết kế → làm → kiểm → cổng → bước kế.**

### 3.2 Bảy luật
| # | Luật | Vì sao |
|---|---|---|
| L1 | Lưu đồ nguồn là gốc. Bước thêm ngoài lưu đồ phải có nguồn (quyết định chủ dự án) ghi ngay cạnh | Biết phần nào là đề bài, phần nào là mình thêm |
| L2 | Mỗi bước có đủ ô: FID · code · EXP · việc · cổng | Thiếu ô nào thấy ngay |
| L3 | Mỗi FID thuộc **một** bước. Code hạ tầng dùng chung cũng chia theo bước dùng nó | FID "đã duyệt" phải nói được bước nào gần xong |
| L4 | Code viết khi bước cần và **nối ngay vào chỗ chạy**; code chưa nối ghi `IMPLEMENTED_UNWIRED`, không tính là xong | Code nằm im không chứng minh được gì |
| L5 | EXP là cổng: README + tiêu chí chốt **trước** khi chạy; kết quả ĐẠT / KHÔNG ĐẠT / INCONCLUSIVE theo luật đã chốt | Không chỉnh ngưỡng sau khi thấy số |
| L6 | Xong bước mới sang bước kế. Làm song song chỉ khi bước trước **chờ người**, ghi trong ô "đang làm" | Không bỏ trống bước giữa |
| L7 | Bảng sinh tự động từ hồ sơ; người chỉ sửa: thứ tự bước, mã gắn vào bước, ô "đang làm" | Bảng không thể nói khác hồ sơ |

### 3.3 Tầng quản lý (từ trên xuống)
```
Lưu đồ nguồn (đề bài)            3 slide James
 └─ Giai đoạn (phase)            P0 chuẩn bị · P1 cold start · P2 Stage 1 · P3 Stage 2 · P4 bàn giao
     └─ Epic                     một đoạn liền của lưu đồ (1 epic = 1 hoặc vài bước kề nhau)
         └─ Bước                 một ô trên lưu đồ (vd "VLM finds items")
             ├─ FID              thiết kế: làm gì, đầu vào → đầu ra, test, tiêu chí (DRAFT → APPROVED → DONE)
             │   └─ Code + test  tệp ghi ở dòng "Làm ở:" của FID; test đỏ trước
             ├─ EXP              thí nghiệm kiểm bước: README + tiêu chí chốt trước → chạy → ĐẠT?
             ├─ Việc backlog     ALN-nnn: ai làm, chờ gì (blocked_by), khi nào
             └─ Cổng             điều kiện sang bước kế (FID DONE + EXP ĐẠT)
Hàng đợi phiên                   mỗi yêu cầu của chủ dự án → 1 dòng, trỏ về bước
```

### 3.4 Mỗi bước quản lý gì (các cột của bảng)
| Cột | Nội dung | Ai điền |
|---|---|---|
| Bước | số + tên theo lưu đồ | người (một lần) |
| Nguồn lưu đồ | "Slide 1 bước 3" hoặc "thêm — QĐ …" | người (một lần) |
| Epic | mã epic | người (một lần) |
| FID — viết | có tệp? phiên bản | máy (tệp `docs/features/`) |
| FID — duyệt | DRAFT = chờ duyệt · APPROVED / DONE = đã duyệt | máy (dòng Status) |
| FID — code | số tệp code có / số tệp FID khai ("Làm ở:") | máy (kiểm tệp tồn tại) |
| FID — nghiệm thu | DONE = code + test + nối + kiểm xong | máy (Status DONE) |
| EXP — chạy | DRAFT chờ duyệt README · APPROVED chưa chạy · DONE đã chạy | máy |
| EXP — kết quả | ĐẠT · KHÔNG ĐẠT · INCONCLUSIVE (từ §5 Kết luận) | máy |
| Việc | mã backlog + trạng thái | máy (backlog) |
| Trạng thái bước | **XONG** = mọi FID DONE + mọi EXP DONE · **một phần** = đã có hồ sơ · **chưa** | máy |
| Đang làm | bước · mã · còn thiếu · sẽ làm | người (cập nhật mỗi lần đổi việc) |

### 3.5 Định nghĩa trạng thái
- **FID:** DRAFT (đang viết, chờ duyệt) → APPROVED (được bắt đầu code) → DONE (nghiệm thu: code + test xanh + đã nối + bằng chứng). Bản mới DRAFT trong khi bản cũ DONE còn hiệu lực → ghi rõ, bảng vẫn tính nghiệm thu theo bản cũ.
- **EXP:** DRAFT (README chờ duyệt) → APPROVED (được chạy) → DONE + kết luận ĐẠT / KHÔNG ĐẠT / INCONCLUSIVE.
- **Code:** có tệp ≠ xong. `IMPLEMENTED_UNWIRED` = có code + test nhưng chưa có chỗ chạy nào gọi.
- **Bước:** XONG · một phần · chưa (máy tính, §3.4).

### 3.6 Vòng làm một bước
1. Đọc lưu đồ nguồn + lời chủ dự án → yêu cầu trong SRS (truy về tệp nguồn).
2. Viết **FID DRAFT**: đầu vào → xử lý → đầu ra, test, tiêu chí, câu hỏi cần duyệt.
3. Chủ dự án **duyệt** → APPROVED.
4. **Test đỏ trước** → code → test xanh.
5. **Nối** vào chỗ chạy thật (script / điểm vào); ghi bằng chứng.
6. Viết **README EXP** (tiêu chí chốt trước) → duyệt → chạy bằng `run_exp.py`.
7. Kết luận theo luật đã chốt. ĐẠT → FID **DONE** → bước XONG → bước kế. KHÔNG ĐẠT / INCONCLUSIVE → quay lại 2 hoặc 6 (phiên bản mới), không sửa ngưỡng.
8. Mỗi lần đổi việc → cập nhật ô "đang làm"; sinh lại bảng.

### 3.7 Ví dụ áp dụng: AutoLine (2026-10-31)
**Lưu đồ nguồn:** slide 1 Cold start (1 Define class → 2 Build gold set → 3 VLM finds items → 4 SAM 3 masks → 5 Good enough? → YES / NO) · slide 2 Stage 1 / Stage 2 · slide 3 Action items (1 LineVue GPT test ~50 ảnh · 2 Qwen benchmark · 3 Pipeline build).

**Bảng bước** (nguồn: `configs/pipeline_map.yaml` mục `quy_trinh`; trạng thái lấy từ `pipeline.html` ngày 2026-10-31):
| Bước | Lưu đồ | FID | EXP | Trạng thái |
|---|---|---|---|---|
| 0 Kho dữ liệu | thêm (AIMS §13.2) | — | — | XONG (bằng chứng: 9 bộ, sha256) |
| 1 EDA | thêm (CT-013) | — | 000 ĐẠT · 010 ĐẠT | XONG |
| 2 Define class: type · anchors · prompts | Slide 1 bước 1 | 007 duyệt, code 1/5 · 014 chưa viết | — | một phần |
| 3 Chuẩn hoá ảnh | thêm (QĐ 32, 33, 36, 41, 53) | 003 duyệt, code 0/2 | 013 KHÔNG ĐẠT · 015 chờ duyệt | một phần — **đang làm** |
| 4 Thu gọn khung LineVue | thêm (SRS-DATA-005) | chưa viết | 011 KHÔNG ĐẠT · 001 chưa viết | một phần |
| 5 Build gold set | Slide 1 bước 2 | 000 · 001 · 002 chưa viết · 006 code 2/8 · 013 | 012 KHÔNG ĐẠT | một phần |
| 6 VLM finds items | Slide 1 bước 3 · Slide 3 mục 1, 2 | 014 · 008 chưa viết · 013 | 003 chưa xong · 014 chưa viết | một phần |
| 7 SAM 3 → mask → OBB | Slide 1 bước 4 | 008 chưa viết | — | chưa |
| 8 Good enough? | Slide 1 bước 5 | 000 · 005 code 9/9 chưa nối | 004 · 009 chưa viết | một phần |
| 9 Stage 1 | Slide 2 trên | 009 · 010 chưa viết | 005 · 006 | chưa |
| 10 Stage 2 | Slide 2 dưới | 004 · 011 chưa viết | 002 · 007 | chưa |
| 11 Pipeline một người dùng | Slide 3 mục 3 | 012 chưa viết | 008 | chưa |

**Epic theo bước (đề xuất, chờ Andy duyệt — #263):** E0 nền ISO · E1 dữ liệu + EDA (0–1) · E2 define class (2) · E3 chuẩn bị ảnh (3–4) · E4 gold + thước đo (5) · E5 Stage 0 (6–8) · E6 Stage 1 (9) · E7 Stage 2 (10) · E8 pipeline + bàn giao (11).

### 3.8 Cấu hình mẫu (chép cho dự án mới)
```yaml
dang_lam:                       # người cập nhật mỗi lần đổi việc
  buoc: 3
  ma: EXP-015
  viec: ALN-038 dải cáp LineVue
  thieu: README chưa duyệt · FID-003 code 0/2 · bộ chặn chưa nối
  se_lam: duyệt → test đỏ → code → thử khô → kiểm mắt → chạy đủ → bước 4
ten_chua_viet:                  # FID / EXP đã lên kế hoạch nhưng chưa có tệp
  FID-014: khai báo lớp — class card + anchor + prompt
code_tep:                       # chỉ khi dòng "Làm ở:" của FID không ghi đúng tệp
  FID-000: [src/autoline/score.py, src/autoline/stats.py]
quy_trinh:                      # thứ tự = thứ tự lưu đồ
  - {so: 2, ten: "Define class: type · anchors · prompts", james: "Slide 1 bước 1", epic: E2,
     fid: [FID-007, FID-014], exp: [], viec: [ALN-041, ALN-055]}
  - {so: 0, ten: Kho dữ liệu, james: "thêm — AIMS §13.2", epic: E1, fid: [], exp: [],
     xong_tay: "9 bộ · sha256 · 0 biến động"}          # bước không có FID: bằng chứng ghi tay
```
Kiểm tự động (`progress.py --check`, chạy trong pytest): mọi FID / EXP có tệp phải nằm trong ít nhất một bước · `dang_lam.buoc` phải có · bảng HTML phải khớp hồ sơ.

### 3.9 Lỗi đã gặp ở AutoLine (đừng lặp lại)
| Lỗi | Hậu quả | Luật chặn |
|---|---|---|
| FID-005, FID-006 đặt theo "đợt chép code", gom code của bước 5, 8, 10 | FID "đã duyệt" không cho biết bước nào xong | L3 |
| Dồn công vào bước 5 + hạ tầng chấm trong khi bước 2, 3, 4 còn trống | Nhiều code xong mà không có gì chạy qua (`guard_points.yaml` 0 điểm vào) | L4, L6 |
| Epic E2 / E4 gom nhiều bước không kề nhau | Không nhìn ra tiến độ theo lưu đồ | §3.7 epic theo bước |
| Kế hoạch chỉ nói trong chat, không vào bảng | Chủ dự án không giám sát được | L7 |
| Báo "viết FID-003 v1.3" khi v1.2 APPROVED đã có cách làm | Làm thừa, mất lòng tin | Đọc FID thật trước khi đề xuất (AIMS §8) |

### 3.10 Checklist mở dự án mới
- [ ] Lưu lưu đồ nguồn vào `docs/records/source/` (ảnh + lời chủ dự án nguyên văn).
- [ ] Kê bước theo lưu đồ; bước thêm ghi nguồn (L1).
- [ ] Chia giai đoạn → epic theo đoạn liền của lưu đồ.
- [ ] Mỗi bước: tên FID dự kiến + EXP kiểm (ghi `ten_chua_viet`).
- [ ] Ghi `quy_trinh` + `dang_lam`; chạy `progress.py`; mở `pipeline.html` kiểm bảng.
- [ ] Mỗi phiên: cập nhật `dang_lam`, sinh lại bảng, báo "đang ở bước mấy, FID nào, thiếu gì, sẽ làm gì".
