# ALN-REF-010 — Chat Andy gửi nhầm vào LVL 2026-10-30 (LVL #2320–#2333): chia gold Hydro, nguồn rò, cụm chung khung
ID: ALN-REF-010 | Version: v1.0 | Status: DONE | Date: 2026-10-30
Nguồn: `D:\LineVue_Label\docs\records\reports\LVL-RPT-041_20261028_BAN_GIAO_LVL_SANG_AUTOLINE\CHAT_NHAM_LVL_20261030_CHO_AUTOLINE.md` (Claude LVL tổng hợp, LVL #2334; mục N-06 của `NHAP_GUI_AUTOLINE_20261029.md`) — chép nguyên byte | Độ tin cậy: V2 (Claude LVL tổng hợp); **số chính đã được phiên ALN tự kiểm lại, V0, 2026-10-30** (§4) | Thẻ: chia gold, rò dữ liệu, cụm chung khung, mức lỗi, bước khung
Dự án: AutoLine (project_id: autoline)

## 1. Tóm tắt (3–5 dòng điều cần nhớ)
- Andy chat nhầm vào phiên LVL sáng 30/10 (#2320–#2333). Lời Andy được chép nguyên văn; trả lời Claude LVL được tóm tắt kèm số.
- Mô phỏng rò (LVL đo, V0 theo LVL): chia ngẫu nhiên theo ảnh → 99,9 % ảnh chấm có vết đã thấy ở train; chia theo vết → 31,4 %; chia theo cụm chung khung → 0 %. Riêng tỉ lệ ảnh có khung kề ±3 ở train vẫn còn 22,5 % — đây là lý do giữ vùng đệm. Có bảng 8 nguồn rò L1–L8.
- Cột `cum_chung_khung` trong `group_summary.csv` là **mã cụm**, không phải số vết (Andy đọc nhầm 3 lần). Có 511 ảnh chứa ≥ 2 vết; 53 / 193 vết có ≥ 2 mức.
- C01_A03 / C01_B03 có bước khung 1 (16 video còn lại bước 3). Có 2 khoảng hở lẻ ở C02_A01 (27) và C02_A03 (114). Cùng một chỗ có thể mang mức khác nhau giữa các lượt (A02 partial / A03 superficial) → chấm theo lớp, không theo mức.
- §2 của tệp có 6 đề nghị a–f (Andy chưa quyết; mục (a) phân tầng theo mức cần Andy quyết).

## 2. Dùng cho
FID-001 (chia gold Hydro) · [ALN-CONS-009](../consultations/ALN-CONS-009_20261030_CONSULTATION_REQUEST_CHIA_GOLD_HYDRO.md) · EXP-000 (điểm lạ bước khung) · EXP-010 (`group_summary.csv`: tên cột) · FID-000 (chấm theo lớp) · CT-018 (vùng đệm).

## 3. Nội dung (tệp gốc trong ALN-REF-010/, chép nguyên byte 2026-10-30)
| Tệp (trong thư mục REF) | Nguồn LVL (`D:\LineVue_Label\…`) | sha256 | Bytes |
|---|---|---|---|
| `CHAT_NHAM_LVL_20261030_CHO_AUTOLINE.md` | `docs/records/reports/LVL-RPT-041_20261028_BAN_GIAO_LVL_SANG_AUTOLINE/CHAT_NHAM_LVL_20261030_CHO_AUTOLINE.md` (LVL **chưa commit**, `??`; sha khớp lúc chép, V0) | `960ac35b32b57b08c6b887f4e183509ca746b89a8b876edfb143dbb749db5f0c` | 14576 |

| `figs/H1_C1_001_00_muc.png` | `docs/records/Andy_Note/Main reports/figs/` **trong AutoLine** (thư mục này không có ở LVL; xem ghi chú) | `0cdce6d8c7ad1c8953a8f527ccda93d951f288fa199b06b2cd4fb85ac23e7af0` | 719083 |
| `figs/H2_khung_dung_chung_cum4.png` | như trên | `7c9a7b8cc5fbd241dcb66955d0226f0520b009b094a3ac252aefc1b12ff7ed83` | 1360847 |
| `figs/H3b_cung_vet_khac_luot.png` | như trên | `0a5b1c9ab183c9ce12740bc9f001617f72aa0ed8b15deb74d4dab2c840d4a8af` | 1163557 |
| `figs/H4_leak_sim.json` | như trên | `eeb7e985481f094f351a4f2ec6e1f4a409abf6e3659829c6a030c707c928d360` | 2155 |
| `figs/H4_ro_theo_cach_chia.png` | như trên | `50879b3b9031a4baa69f31a3688a18209651b63e134b419ef99f2f28570f5681` | 40362 |
| `figs/H5_mot_vet_ba_luot.png` | như trên | `9568c24e45d861bb7ac504ef9ee748582ef9f5f1d74192b4cd77b56bdf5a1f8e` | 893056 |
| `figs/H6_A02_vs_A03.png` | như trên | `c1f2594d0b902f4a0f845d758f74640f87372117552fc7edc714ef7f10e8c4d5` | 1830310 |
| `scripts/h3b.py` | `docs/records/Andy_Note/Main reports/scripts/` trong AutoLine | `3926beb4c8177e611e917bfaebeb50a35e1db749296e929545755eb53ec8cf49` | 1910 |
| `scripts/h5.py` | như trên | `0b2e1abcb8748300dc55f8f31e95f2979ca615eae15c4ad24dd89c3a7bbf2c55` | 1923 |
| `scripts/h6.py` | như trên | `ac0ba0f3520e0a6a8d9e5f88176621723c3cd09760d79dcfbac510bf6e6cafde` | 2404 |
| `scripts/leak_figs.py` | như trên | `d71976e91025bf53469893df1108d0e9cf95f936f10d09842fe80e96c92dab7a` | 5695 |
| `scripts/leak_sim.py` | như trên | `9f660c571c8739f299430d4a9a873ec4ba04c4af80f8b7b16e18eeaf341ec9a9` | 3985 |
| `scripts/md_to_docx.py` | như trên | `540936d48e6a4b1b23b560ba45c0b7c3cdfbf9e4dec0f58a95b71e679fb37251` | 3998 |

Ảnh H1–H3b, H5, H6 lấy từ dữ liệu Hydro-Québec CableInspect-AD, giấy phép CC BY-NC-SA 4.0; dùng lại phải ghi nguồn.

**Ghi chú phiên ALN:**
- Tệp hướng dẫn (§0 bước 3) ghi hình + script nằm ở `D:\LineVue_Label\docs\records\Andy_Note\Main reports\`. Ngày 2026-10-30 thư mục này **không có** ở LVL, chỉ có ở `D:\AutoLine\docs\records\Andy_Note\Main reports\` (Andy chỉ đường dẫn, Tin #158; git `??`). Hình được chép từ đó, sha khớp từng tệp (V0); bản ở Andy_Note giữ nguyên.
- Link tương đối `../../Andy_Note/Main%20reports/…` trong bản chép, tính từ thư mục `ALN-REF-010/`, trỏ đúng vào `docs/records/Andy_Note/Main reports/` của AutoLine. Bản trong thư mục REF là bản lưu hồ sơ.
- Lời Andy nguyên văn (§1) đã chép vào [source/20261030_andy_chat_nham_lvl_chia_gold_ro_du_lieu.md](../source/20261030_andy_chat_nham_lvl_chia_gold_ro_du_lieu.md) (COPY_MANIFEST; 11 câu khớp bằng máy). #2325 / #2326 được xem là yêu cầu cho FID-001.

## 4. Tự kiểm lại (phiên ALN 2026-10-30, chỉ đọc `data/raw/cableinspect_ad/`)
| Mục | Theo LVL | ALN đo (V0) | Kết quả |
|---|---|---|---|
| ảnh · có vết · vết · cụm · ảnh ≥ 2 vết · trung vị khung / vết | 4.798 · 2.639 · 193 · 114 · 511 · 15 | 4.798 · 2.639 · 193 · 114 · 511 · 15 | khớp |
| Mô phỏng rò 20 seed (`scripts/leak_sim.py`) | H4: 99,9 / 31,4 / 0 · khung kề 93,3 / 31,2 / 22,5 | JSON chạy lại **trùng sha** với `figs/H4_leak_sim.json` | khớp |
| Bước khung | 16 video bước 3; C01_A03 (667), C01_B03 (585) bước 1 | đúng như vậy; tổng 4.798 | khớp |
| Khoảng hở lẻ | C02_A01: 27 · C02_A03: 114 | đúng; không còn khoảng hở lẻ nào khác | khớp |
| Mức theo vết | 140 có 1 mức · 53 có ≥ 2 mức · 103 chỉ light · 72 có mức nặng | 140 · 53 · 103 · 72 | khớp — **72 tính "nặng" = complete / deep / extracted / important** (không tính partial / superficial); 90 vết có ít nhất một mức khác light. LVL không ghi định nghĩa này |
Script kiểm: `leak_sim.py` (bản trong REF) + 2 script tạm của phiên (không lưu hồ sơ).
