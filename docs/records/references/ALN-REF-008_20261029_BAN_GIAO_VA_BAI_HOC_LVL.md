# ALN-REF-008 — Bàn giao đầy đủ LVL → AutoLine v1.3 + bài học LVL (mã BH-…)
ID: ALN-REF-008 | Version: v1.0 | Status: DONE | Date: 2026-10-29
Nguồn: `D:\LineVue_Label\docs\records\reports\LVL-RPT-041_20261028_BAN_GIAO_LVL_SANG_AUTOLINE\BAN_GIAO_DAY_DU_AUTOLINE_v1.3.md` (+ `.docx`) v1.3 DRAFT, phiên Claude LVL (LVL #2287 / #2289 / #2291 / #2295) — chép nguyên byte | Độ tin cậy: V1 (bản gốc LVL) — số trong tệp theo mức V0–V3 ghi tại chỗ | Thẻ: bàn giao, kế hoạch, bài học, gỡ ràng buộc, đo lường
Dự án: AutoLine (project_id: autoline)

## 1. Tóm tắt (3–5 dòng điều cần nhớ)
- Một tệp duy nhất cho bàn giao LVL → AutoLine: tình trạng · quyết định hiệu lực · đường dẫn · kế hoạch tổng thể A1 → A7 + F0 (§6) · chi tiết từng giai đoạn (§7) · khối `ke_hoach` YAML (§8) · kiểm chéo K1–K8 (§10). **Thay** v1.0 / v1.1 / v1.2 (lệch thì theo v1.3).
- **§11b bài học gỡ ràng buộc** (nguồn lời Andy LVL #2288–#2289): "luật có hai mặt"; prompt VLM trung tính; **7 luật LVL phải giữ**; nguyên tắc gỡ an toàn; bảng giá ràng buộc AutoLine. **Đính chính v1.3 (CA-075 LVL):** ô dải cáp độ phân giải gốc **không phải mặc định** — LVL-EXP-056 chính thức 85 ảnh: cả ảnh = ô (R@10 0,52 = 0,52; GT3 0,52 > 0,45 — V0 phiên ALN 2026-10-29 đọc README EXP-056 §4g); chỉ dùng ô khi thắng EXP trên bộ kiểm mới.
- **§11c bài học toàn bộ LVL** (59 EXP · 74 CA, + CA-075 đính chính ở v1.3; nguồn #2290–#2291): mã cố định **BH-TOP1…5**, BH-D (dataset) · L (lớp / nhãn) · M (thước đo, gồm BH-M9 rò qua video) · X (model) · P (pipeline) · R (tài liệu, gồm BH-R8 trích số phải ghi lượt) + 11c.7 biến bài học thành test / ô bắt buộc.
- **Cách link** (11c.8): FID / EXP / báo cáo / PROJECT_STATUS ghi `ALN-REF-008 BH-<mã>` (vd "rủi ro rò dữ liệu — ALN-REF-008 BH-D3"); kế hoạch `ALN-REF-008 §6 / §8`; luật gỡ ràng buộc `ALN-REF-008 §11b`. Bài học mới của AutoLine → sổ riêng (`BH-ALN-NNN`), **không sửa** bản chép này.

## 2. Dùng cho
Kế hoạch A1 → A7 + F0 (`configs/pipeline_map.yaml` khi Andy duyệt Y-04) · mọi FID / EXP (ô "Kiểm theo bài học LVL" — 11c.8 mục 3, chờ Andy) · SO_KE_THUA (kế hoạch chép A3 theo ALN-RPT-002 PL-A) · [ALN-RPT-002](../reports/ALN-RPT-002_20261029_TU_KIEM_SAN_SANG_AUTOLINE/README.md) · SRS-CS-002 / 003 / 009 · SRS-S1-004 / 005 · SRS-P1-005 / 006 · SRS-DATA-005 / 007.

## 3. Nội dung (tệp gốc trong ALN-REF-008/, chép nguyên byte 2026-10-29)
| Tệp (trong thư mục REF) | Nguồn LVL (`D:\LineVue_Label\…`) | sha256 | Bytes |
|---|---|---|---|
| `BAN_GIAO_DAY_DU_AUTOLINE_v1.3.md` | `docs/records/reports/LVL-RPT-041_20261028_BAN_GIAO_LVL_SANG_AUTOLINE/BAN_GIAO_DAY_DU_AUTOLINE_v1.3.md` @`de096d2` (LVL commit 2026-10-29; sha khớp, V0) | `2a6246432879dddce972d93475a2818f4e6ada0a1a9610a5baddaae04cc39424` | 52947 |
| `BAN_GIAO_DAY_DU_AUTOLINE_v1.3.docx` | cùng thư mục, `.docx` | `5c27907d6f972185cfabb9b685e367ec9bd9a617f0d471007b2350a3b6c03d68` | 62605 |
Nguồn lời Andy của §11b / §11c: [source/20261029_andy_bai_hoc_go_rang_buoc_cho_autoline.md](../source/20261029_andy_bai_hoc_go_rang_buoc_cho_autoline.md) (#2288–#2291, COPY_MANIFEST).
Bản cũ không chép (chỉ trỏ link LVL, lệch thì theo v1.3): `BAN_GIAO_DAY_DU_AUTOLINE_v1.0 / v1.1 / v1.2.md`, `BAI_HOC_LVL_CHO_AUTOLINE_20261029.md`, `HUONG_DAN_PHIEN_DAU_AUTOLINE_20261029.md`, `KE_HOACH_TONG_THE_AUTOLINE_v1.0.md`.
**Ghi chú phiên ALN:** các tệp `.md` chép còn link tương đối trỏ hồ sơ LVL (không có ở AutoLine) — tra ở `D:\LineVue_Label` (chỉ đọc). Tệp gốc ở LVL đổi → chép bản mới, ghi sha cũ → mới (AIMS §6).
