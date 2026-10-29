# ALN-REF-009 — Bằng chứng bài học LVL (RPT-031 / 032, EXP-054 / 056) + bảng mẫu luật gán LVL-DEC-001
ID: ALN-REF-009 | Version: v1.0 | Status: DONE | Date: 2026-10-29
Nguồn: hồ sơ LVL @`b6a3b8c` (không đổi tới `de096d2`, không nằm trong `git status` LVL — V0 2026-10-29) (chỉ đọc) — chép nguyên byte | Độ tin cậy: V1 (bản gốc LVL; số trong tệp theo thước **v1.5**, phải đo lại) | Thẻ: bằng chứng, gỡ ràng buộc, RF-DETR ô dải cáp, prompt, luật gán Hydro
Dự án: AutoLine (project_id: autoline)

## 1. Tóm tắt (3–5 dòng điều cần nhớ)
- Bằng chứng gốc cho **ALN-REF-008 §11b / §11c** (bài học gỡ ràng buộc): RPT-031 v0.15 APPROVED (30+ ràng buộc · 7 luật giữ §4.2 · 6 "không phải giới hạn thật" §4.1) · RPT-032 (GPT trần mềm, ghép 1–1) · EXP-054 v0.5 (Status **APPROVED**, có kết quả §4–§5; prompt / chia đoạn INCONCLUSIVE; Qwen dừng nhánh) · EXP-056 v0.7 (RF-DETR cả ảnh vs ô dải cáp).
- **Đọc EXP-056 phải phân lượt (AIMS E14):** §4a **bản thử 45 ảnh** (cả ảnh 0,08 → ô 0,49) ≠ §4g **chính thức 85 ảnh / 566 vết** (cả ảnh 0,52 = ô 0,52 VALID; GT3 0,52 > 0,45; GT3 rò 9 / 13 video) — CA-001 ALN / CA-075 LVL.
- **LVL-DEC-001** = **bảng mẫu luật gán** (cách chuyên gia Hydro vẽ box theo lớp × mức, đơn vị sợi) — nửa còn lại của luật gán nhãn cùng bảng S1 (QĐ 9, SRS-DATA-002); vá M10 (trước chỉ trỏ link LVL).

## 2. Dùng cho
SRS-DATA-002 (bảng mẫu) · SRS-S1-008 (EXP cả ảnh vs ô) · SRS-CS-004 (prompt) · SRS-P1-004 / 005 · AIMS E11–E14 · SO_KE_THUA §B · FID (b) bộ kiểm LineVue vẽ mới · N2 · N3.

## 3. Nội dung (tệp gốc trong ALN-REF-009/, chép nguyên byte 2026-10-29)
| Tệp (trong thư mục REF) | Nguồn LVL (`D:\LineVue_Label\…`) | sha256 | Bytes |
|---|---|---|---|
| `LVL-RPT-031_README.md` | `docs/records/reports/LVL-RPT-031_20261025_DE_XUAT_GO_RANG_BUOC_STAGE0/README.md` | `469e66b40030eb8669cf55e27f25964b814c639dd936004f5d110c37415772ef` | 69144 |
| `LVL-RPT-032_README.md` | `docs/records/reports/LVL-RPT-032_20261026_BAO_CAO_THU_NGHIEM_VONG2_PROPOSAL/README.md` | `cf716f7b6deeb1b853bd5a8d0aa4bebd76d2952af6f7a53f5c5cba5d2022c637` | 20767 |
| `LVL-EXP-054_README.md` | `experiments/LVL-EXP-054_20261025_PROMPT_V16_GPT_QWEN_GT3/README.md` | `f404cad5a233ce6fb95430e2fac4b0ccd76732ba5df99ebb611b5f4ea58f053d` | 21546 |
| `LVL-EXP-056_README.md` | `experiments/LVL-EXP-056_20261025_RFDETR_O_DAI_CAP_2X2/README.md` | `df6f5e27610c081c7fcb6feb7374ea73875dfc87ef51af654957d3f2e14cde91` | 46030 |
| `LVL-DEC-001_20261023_CHUAN_VET_LINEVUE_THEO_HYDRO.md` | `docs/records/decisions/LVL-DEC-001_20261023_CHUAN_VET_LINEVUE_THEO_HYDRO.md` | `b7037a2985cff97b39845de4b0984ea4bd4955308f6d81ffa6fde9c0e196aa9c` | 7851 |
Các tệp chép còn link tương đối trỏ hồ sơ LVL — tra ở `D:\LineVue_Label` (chỉ đọc). DEC-001 nói về "chuẩn vết LineVue theo Hydro" thời v1.5: **dùng phần bảng mẫu đo trên nhãn chuyên gia Hydro (§3)**; phần nhắc mold / nhãn v1.5 không áp dụng (QĐ 9 / 10 / 12).
