# ALN-REF-015 — Chuẩn 7 lớp có hình (tổng hợp Hydro + GPT + luật AutoLine đã kiểm)
ID: ALN-REF-015 | Version: v1.0 | Status: APPROVED | Date: 2026-11-01
Nguồn: (1) bài báo Hydro CableInspect-AD, arXiv 2409.20353 — Table S1 tr. 16, Figure 1 tr. 2, tr. 4 / 31 ([ALN-REF-007](ALN-REF-007_20261029_CHUAN_GAN_NHAN_HYDRO_BANG_S1_NGUYEN_VAN.md); bản Andy tải lại `references/Documents/2409.20353v1.pdf` cùng sha `43898a1e…`) · (2) ảnh chụp bài báo `references/Documents/hydro/` · (3) GPT: `Andy_Note/GPT.md` (3 bản chép trong [`ca_kho_andy/`](../reports/ALN-RPT-009_20261101_CHUAN_LOP_CO_BANG_CHUNG/ca_kho_andy/)) + `references/Documents/GPT 7 CLASSES/` · (4) luật AutoLine đã kiểm: [ALN-RPT-009 v1.2](../reports/ALN-RPT-009_20261101_CHUAN_LOP_CO_BANG_CHUNG/README.md) (QĐ 70–75) | Độ tin cậy: S1 + Figure 1 = **V1**; luật AutoLine = **V0** (bài kiểm mù); GPT = **V3** (diễn giải)
Dự án: AutoLine (project_id: autoline) | Andy #490: "hình ảnh và quy định trong file của hydro và cả của gpt là quá rõ … tổng hợp bản chuẩn có hình ảnh. và đi tiếp code"

## 1. Cách đọc — mỗi dòng mang 1 nhãn nguồn (QĐ 63, FID-014 §3.1b)
| Nhãn | Là gì | Engine chạy chính dùng? |
|---|---|---|
| `HYDRO_SOURCE` | S1 nguyên văn + Figure 1 + lời bài báo Hydro | có |
| `AUTOLINE_OPERATIONAL` | luật Andy qua bài kiểm mù (T01 / T03) | có |
| `GPT_DIEN_GIAI` | câu GPT — **chỉ** để diễn đạt; dùng được khi **trùng nghĩa** một dòng có nguồn ở trên | không tự dùng |
| `UNRESOLVED` | chưa có bằng chứng | không → `uncertain` |

**Hydro không công bố luật nhận diện lớp bằng hình** — chỉ tên lớp, mức S1, ảnh mẫu, và câu: *"The anomaly type and grade are assigned based on the appearance of the anomaly in the image, which matches the description defined by the experts"* (tr. 31; "description" đó không công bố).

## 2. Ảnh mẫu Hydro (Figure 1, bài báo tr. 2) — `HYDRO_SOURCE`
![Hydro Figure 1](ALN-REF-015/mau/hydro_figure1.png)
> *"Figure 1: Examples of anomalies. On each image, the anomaly types (grades) are annotated (masks outlined). The grades here are (I)mportant, (L)ight, (C)omplete, (E)xtracted and (D)eep. Anomalies such as long scratches(I) are hard to spot, whereas deposit(I) and spaced strands(I) are easier."* · tr. 16: *"The defect labeled as 005_00 has multiple anomaly types: the left side of the defect is a light-spaced strand, while the right side is a partially welded strand."*

## 3. Chuẩn từng lớp
Ảnh "box chuyên gia" = 2 nhóm vết Hydro **Andy đã xem** (REF-011), không thuộc bài kiểm T01 / T03 (seed 20261105, [`tao_ref015.py`](ALN-REF-015/tao_ref015.py), danh sách `mau/mau.json`); trái = cắt sát, phải = ngữ cảnh, khung vàng = box chuyên gia.

### 3.1 bent strand
- **Định nghĩa:** một sợi bị cong hoặc lệch khỏi đường đi bình thường — `GPT_DIEN_GIAI`, **trùng nghĩa H-01** → dùng với nhãn `AUTOLINE_OPERATIONAL`.
- **Dấu hiệu:** sợi **cong / gập ngay tại khe** (khe hình thang) — `AUTOLINE_OPERATIONAL` H-01 (T01 16 / 18).
- **Không phải spaced:** khe giữa hai sợi vẫn song song → spaced (H-01).
- **Mức S1** `HYDRO_SOURCE`: light *Distortion smaller than the width of a strand.* · important *Distortion bigger than the width of a strand.* — đo bằng box không cho lại mức (EXP-016) → mức theo nhãn người.

![bent](ALN-REF-015/mau/bent_strand.png)

### 3.2 spaced strand
- **Định nghĩa:** khoảng hở bất thường giữa hai sợi liền kề — `GPT_DIEN_GIAI`, trùng nghĩa H-01 / H-03 / H-04 → `AUTOLINE_OPERATIONAL`.
- **Dấu hiệu:** khe giữa **hai sợi vẫn song song**, sợi nguyên, không chảy / đứt (H-01, H-03, H-04).
- **Mức S1** `HYDRO_SOURCE`: light *Slightly spaced, the next layer of strands cannot be seen.* · important *Next layer of strands can be seen.* — ảnh và nhãn lệch hai chiều (RPT-009 E-03, E-04) → mức theo nhãn người.

![spaced](ALN-REF-015/mau/spaced_strand.png)

### 3.3 broken strand
- **Định nghĩa:** có sợi bị đứt, tính liên tục của sợi bị phá vỡ — `GPT_DIEN_GIAI`, trùng S1 + H-04 → `AUTOLINE_OPERATIONAL`.
- **Dấu hiệu:** chính sợi bị cắt / đứt / biến dạng, kể cả **đoạn sợi lòi ra ngoài cáp, nằm trên nền** (extracted) — H-04 (T01 17 / 20); ghi chú T01 câu 27.
- **Mức S1** `HYDRO_SOURCE`: partial *The strand is modified but still connected.* · complete *The strand is completely cut but still in place.* · extracted *The strand is cut; part of it is seen outside of the cable.*

![broken](ALN-REF-015/mau/broken_strand.png)

### 3.4 welded strand
- **Định nghĩa:** kim loại **chảy do nhiệt làm biến đổi sợi** — lời Andy #482 / #483; `UNRESOLVED` với deposit (H-02 v3 `HYPOTHESIS`), `AUTOLINE_OPERATIONAL` với spaced (H-03 v2, T03 24 / 27, người áp Claude).
- **Dấu hiệu:** sợi chảy / dính liền / rỗ do chảy / đứt hẳn tại chỗ hàn (deep — **dễ nhầm broken**). Chỉ sém đen / chấm trên bề mặt, kim loại chưa hư → nghiêng deposit (H-02 v3, chưa kiểm).
- **Mức S1** `HYDRO_SOURCE`: superficial *Each strand is identifiable.* · partial *Strands are fused together.* · deep *A strand is completely disconnected by the fusion.*
- **Ảnh:** chỉ Figure 1 (§2: `welded strand(P)`) — 17 / 17 nhóm welded đã nằm trong bài kiểm T03, không lấy ảnh để giữ T03 sạch cho người kiểm sau.

### 3.5 deposit
- **Định nghĩa:** vật liệu lạ tích tụ / bám **phủ lên** bề mặt sợi, sợi dưới còn nguyên — `GPT_DIEN_GIAI`; phân biệt welded = `UNRESOLVED`.
- **Dấu hiệu:** lớp bám phủ lên; vết **sém nhiệt nhẹ chưa hư bề mặt kim loại** vẫn là deposit (Andy #483 — C3:086_01, C2:051_00, C1:009_00).
- **Mức S1** `HYDRO_SOURCE`: light *Deposit is smaller than the width of a strand.* · important *Deposit is bigger than the width of a strand.* — mức đổi theo khung; giả thuyết độ nhô H-05 `HYPOTHESIS`.

![deposit](ALN-REF-015/mau/deposit.png)

### 3.6 crushed
- **Định nghĩa:** cấu trúc cáp / sợi bị **ép bẹp hoặc biến dạng do lực nén** — `GPT_DIEN_GIAI`; **chưa kiểm** → `UNRESOLVED` (đề xuất T02 crushed ↔ broken: còn 17 crushed + 7 broken chưa xem; 0 vết có cả hai).
- **Mức S1** `HYDRO_SOURCE`: light *Crushed part is smaller than the width of a strand.* · important *Crushed part is bigger than the width of a strand.*

![crushed](ALN-REF-015/mau/crushed.png)

### 3.7 long scratch
- **Định nghĩa:** vết xước / rãnh **mảnh, dài, chạy theo hướng sợi** — `GPT_DIEN_GIAI`; **chưa kiểm** → `UNRESOLVED`. Hydro: *"long scratches(I) are hard to spot"*.
- **Mức S1** `HYDRO_SOURCE`: light *Scratch width smaller than 1/3 of a strand width.* · important *Scratch width bigger than 1/3 of a strand width.*

![long scratch](ALN-REF-015/mau/long_scratch.png)

## 4. Bảng tóm tắt cặp
| Cặp | Luật | Nguồn | Bằng chứng |
|---|---|---|---|
| bent ↔ spaced | sợi cong tại khe → bent; khe giữa sợi song song → spaced | `AUTOLINE_OPERATIONAL` H-01 | T01 16 / 18 |
| spaced ↔ broken | sợi đứt / biến dạng → broken; sợi nguyên, khe song song → spaced | `AUTOLINE_OPERATIONAL` H-04 | T01 17 / 20 |
| spaced ↔ welded | sợi chảy / rỗ / đứt do hàn → welded; khe song song → spaced | `AUTOLINE_OPERATIONAL` H-03 v2 | T03 24 / 27 (Claude áp) |
| deposit ↔ welded | kim loại chảy làm biến đổi sợi → welded; lớp phủ / sém chưa hư → deposit | `UNRESOLVED` (H-02 v3 `HYPOTHESIS`) | T03 21 / 27 INCONCLUSIVE |
| crushed ↔ broken · crushed ↔ long scratch · … | GPT: ép bẹp → crushed; đứt → broken; xước dài → long scratch | `UNRESOLVED` | chưa kiểm |

## 5. Tài liệu GPT trong `references/Documents/GPT 7 CLASSES/` — KHÔNG dùng làm chuẩn ảnh
- Ảnh do AI tạo, minh hoạ **cáp thép kiểu wire rope**, không phải ảnh cáp Hydro; bảng "Hydro – 7 Class Definitions with Visual Examples" **đặt tên Hydro nhưng không phải của Hydro**: dùng lớp **"melted"** (Hydro không có — Hydro là *welded strand*), **thiếu long scratch**, thêm "uncertain" như một lớp.
- GPT tự ghi (`GPT.md`): *"không nên coi hình minh họa là ảnh chuẩn Hydro hay dùng chúng làm ground truth"* · *"Không dùng ảnh minh họa tổng hợp … làm anchor, training data hoặc bằng chứng"*.
- Phần **chữ** GPT dùng được để diễn đạt (§3 nhãn `GPT_DIEN_GIAI`). Chỗ GPT khác bằng chứng: *"vừa cong vừa có khe hở → uncertain"* — đã thay bằng H-01 (PASS).

## 6. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v1.0 | 2026-11-01 | **APPROVED — QĐ 82** (Andy #525 "duyệt ALN-131: duyệt REF-015"); nội dung không đổi. [Nguồn](../source/20261101_andy_aln_qd82_duyet_ref015.md) |
| v1.0 | 2026-11-01 | Tạo theo Andy #490: tổng hợp S1 + Figure 1 Hydro + định nghĩa GPT + luật H-01…H-04 + 12 ảnh box chuyên gia (6 lớp; welded chỉ Figure 1). DRAFT — chờ Andy duyệt; nội dung luật = RPT-009 v1.2 (không thêm luật mới) |
