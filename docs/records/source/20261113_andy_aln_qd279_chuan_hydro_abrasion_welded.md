# QĐ 279 — Chuẩn định nghĩa = Hydro · abrasion định nghĩa bổ sung LineVue · welded theo Hydro · overheat dộp = deposit (Andy Tin #1397, 2026-11-13, phiên 46)

Bối cảnh: ALN-300 (RPT-046 v1.4 V1 cây lớp), sau QĐ 278. Claude còn chờ M3 (welded_doc / welded strand) – M6 ở [V1_CAY_LOP README](../reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/V1_CAY_LOP/README.md) §4.

Nguyên văn Andy:
> *"tất cả định nghĩa bám theo hydro là chuẩn. abrassin thì bổ sung định nghĩa cho linevue (mài mòn sàng bế mặt), welded theo quan sát thì khi chạy thậm chí đứt hydro định nghĩa weld. trong linevue chỉ có 1 mẫu là chảy tran bề mặt và trạng thái biến đồi vạt chất cáp. còn mới overheat làm dộp bề mặt thì đ6ồng ý hydro là deposit"* (Tin #1397)

Cách hiểu của Claude (không phải lời Andy): "sàng" = sáng; "chạy" = chảy; "tran" = tràn; "vạt chất" = vật chất.

Quyết định:
1. **Mọi lớp có ở Hydro: định nghĩa Hydro S1 là chuẩn** (`configs/taxonomy/hydro7_manifest.yaml`). LineVue không đổi định nghĩa các lớp này.
2. **Abrasion** (Hydro không có): định nghĩa **bổ sung cho LineVue = mài mòn làm sáng bề mặt**; đo theo QĐ 212 / 215.
3. **Welded strand = theo Hydro**: kim loại **chảy**, kể cả chảy làm **đứt** sợi (mức deep S1). LineVue theo quan sát của Andy chỉ có **1 mẫu** — chảy tràn bề mặt, vật chất cáp biến đổi.
4. **Overheat làm dộp / sém bề mặt mà chưa chảy = deposit** (đồng ý Hydro; khẳng định QĐ 220).
→ Chốt M3 của V1: nhãn cũ `welded strand` / `welded_doc` chỉ nhận welded khi thấy kim loại chảy; còn lại deposit.

Đối chiếu (Claude ghi, chờ Andy): `nhom_andy_v3` đang có welded 4 box / 2 ảnh / 2 video (A3-084 + A6-014 = inspection_04 f00010642 · A4-014 + A6-013 = inspection_22 f00081648); Andy nói 1 mẫu — có thể là mẫu khung 76 (QĐ 256, "đã chảy kim loại, rất hiếm"). Chưa di chuyển ảnh / sửa CSV.
Chưa quyết: M4–M6 · quy tắc mở lớp §3b · README đo crushed ↔ abrasion.
