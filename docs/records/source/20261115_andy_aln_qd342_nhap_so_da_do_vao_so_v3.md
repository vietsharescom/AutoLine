# QĐ 342 — Nhập số đã đo (đang nằm trong chữ) lên cột AUC / n / vùng đo của Sổ đặc tính V3 · nhắc "tra cứu trước khi phát biểu" mỗi tin (Andy Tin #1779, 2026-11-15, phiên 52)

Bối cảnh: Tin #1776 – #1778 — Andy: deposit / welded / abrasion **đã đo rồi**, Claude phải xem báo cáo trước khi phát biểu. Tra sổ cái: EXP-095 (8 lớp, 665 vết) · EXP-069 · EXP-070 · EXP-075 đã đo, số nằm trong cột chữ `nguong` / `dai` của sổ V3, cột `auc` / `n` trống → sổ hiện như "chưa đo". Claude đề xuất (Tin #1778): (1) nhập số cũ vào sổ · (2) dòng nhắc tra cứu mỗi tin.

Nguyên văn Andy:
> *"làm ngay"* (Tin #1779)

Đã làm:
1. `scripts/nhap_so_cu_vao_so.py`: chép số AUC / n / chiều từ chữ cùng ô lên cột (không đo mới, không đổi số) — **44 ô nguồn**, **27 dòng CANDIDATE → MEASURED** (quyền tối đa `chi_gan_co`, QĐ 337). Vùng đo chỉ điền cho họ `z_mad_video` (EXP-095 §3.1: Hydro mask người · LineVue pixel lệch nền trong box); dòng khác thiếu vùng đo giữ CANDIDATE. Mỗi ô ghi `nhap_tu_chu: QĐ 342`; LineVue EXP-095 ghi `nhan_luc_do` = nhóm Andy v2 (trước v5) → box đổi lớp v3 → v5 cần đo lại.
2. Dòng nhắc mỗi tin (AIMS REMIND-LINE): "TRA CỨU TRƯỚC KHI PHÁT BIỂU (CA-053): `python scripts/tra_cuu.py <từ khoá>`".
3. Excel sổ V3 sinh lại khi tệp không bị mở (lần đầu báo PermissionError — Andy đang mở Excel).
