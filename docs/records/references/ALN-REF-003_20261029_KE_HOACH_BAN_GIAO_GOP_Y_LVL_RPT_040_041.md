# ALN-REF-003 — Kế hoạch AutoLine + bàn giao + góp ý SRS / kiến trúc (LVL-RPT-040 v0.8, LVL-RPT-041)
ID: ALN-REF-003 | Version: v1.1 | Status: DONE | Date: 2026-10-29
Nguồn: LVL-RPT-040 v0.8 APPROVED (QĐ 170) · LVL-RPT-041 v0.5 bàn giao + 3 tệp đi kèm (góp ý SRS, góp ý kiến trúc, danh sách chuyển) — chép nguyên byte | Độ tin cậy: V1 | Thẻ: kế hoạch, bàn giao, AutoLine
Dự án: AutoLine (project_id: autoline)

## 1. Tóm tắt (3–5 dòng điều cần nhớ)
- **RPT-040 v0.8 (APPROVED):** kế hoạch A0–A7 (§5), module chép 3a / 3b (§3), khung ISO (§4), **§4b dataset** (hiện trạng, vai trò từng bộ, nguồn nhập), quyền đọc LVL (§6). **Không** chứa phương án pipeline (chỉ chép pipeline hiện có).
- **RPT-041:** trạng thái LVL đóng băng, manifest sha256 (§3), nơi còn dữ liệu (§4), QĐ mang sang (§5), luật phiên (§6), A1 (§7.1), câu hỏi (§8 — 3 câu đã trả lời 29/10).
- **GOP_Y_SRS** (8 điểm + §2b pipeline C + §2c ba báo cáo RPT-037 / 039 / 040) → SRS v0.2 / v0.3. **GOP_Y_KIEN_TRUC** (8 điểm, K-1 / K-2) → SOFTWARE_ARCHITECTURE v0.3. **DANH_SACH_CHUYEN_SANG** → nội dung ALN-REF-001…006.
- **GOP_Y_AIMS** (6 điểm) → AIMS v1.3. **DOC_TRUOC** = thứ tự làm 1 → 4 (danh sách chuyển → SRS → kiến trúc → AIMS).
- Các tệp góp ý đổi nhiều lần trong ngày 29/10 — bản lưu ở đây là bản **cuối** (đọc lúc làm hàng đợi ALN #6): GOP_Y_SRS `219be7af…` (7 điểm, sửa SRS v0.2) → `53e6ce8f…` (8 điểm + §2b / §2c) → `3c29cafe…` (**điểm 6 rút lại**: IoU 0,5 = E10); GOP_Y_KIEN_TRUC `a2e314e6…` → `413b5947…` (điểm 2: `usage` chứa `train_candidate`, không `usage.train`).
- **Ghi chú 2026-10-29 (L3, ALN-RPT-002):** bản chép `LVL-RPT-041_README.md` dòng 40 ghi Hydro `allowed_for_client: false` — **đã thay** bởi QĐ 3 (giấy phép Kinectrics) + QĐ 8 (duyệt hết bản quyền, được giao khách). Không sửa bản chép (nguyên byte). Bàn giao hiện hành: **ALN-REF-008** (BG v1.3).

## 2. Dùng cho
A2–A7 · SRS (DATA-008, DATA-010, NFR-005…007) · SOFTWARE_ARCHITECTURE v0.3 · AIMS §13.4 (danh sách kiểm 5 mục).

## 3. Nội dung (tệp gốc trong ALN-REF-003/, chép nguyên byte 2026-10-29; liên kết tương đối bên trong trỏ hồ sơ LVL — tra ở `D:\LineVue_Label`)
| Tệp (trong thư mục REF) | Nguồn LVL (`D:\LineVue_Label\…`) | sha256 | Bytes |
|---|---|---|---|
| `LVL-RPT-040_README.md` | `docs/records/reports/LVL-RPT-040_20261028_PHUONG_AN_AUTOLINE_LAM_MOI/README.md` | `b369ce6b47691a10bab76bcf1f8e1ee786f1772ba525f0a1e7c212e900a4b08c` | 44360 |
| `LVL-RPT-041_README.md` | `docs/records/reports/LVL-RPT-041_20261028_BAN_GIAO_LVL_SANG_AUTOLINE/README.md` | `b286ab64221452dcc95481c87dede9fdef7ebb62add9b2768fe544c3167ee7c2` | 20086 |
| `GOP_Y_SRS_AUTOLINE_20261029.md` | `docs/records/reports/LVL-RPT-041_20261028_BAN_GIAO_LVL_SANG_AUTOLINE/GOP_Y_SRS_AUTOLINE_20261029.md` | `3c29cafef85f0495c33527b7a96ed5027f42809fc5a88fefb02ab3a23224ce31` | 14715 |
| `GOP_Y_KIEN_TRUC_AUTOLINE_20261029.md` | `docs/records/reports/LVL-RPT-041_20261028_BAN_GIAO_LVL_SANG_AUTOLINE/GOP_Y_KIEN_TRUC_AUTOLINE_20261029.md` | `413b5947c69e488b26b485f16f3712b7f7f361714f68dfbde212ee467e8fddd4` | 5914 |
| `GOP_Y_AIMS_AUTOLINE_20261029.md` | `docs/records/reports/LVL-RPT-041_20261028_BAN_GIAO_LVL_SANG_AUTOLINE/GOP_Y_AIMS_AUTOLINE_20261029.md` | `a5dfe73b53b399ae603d81dae695f0ed0e5bb7a39bfc0903e3ed29777994111e` | 5581 |
| `DOC_TRUOC_CHO_AUTOLINE.md` | `docs/records/reports/LVL-RPT-041_20261028_BAN_GIAO_LVL_SANG_AUTOLINE/DOC_TRUOC_CHO_AUTOLINE.md` | `f2bac10d02367a9f2d1c86e8a3050d8d8014040a530c3b216100f67c98955b95` | 1368 |
| `DANH_SACH_CHUYEN_SANG_AUTOLINE_20261029.md` | `docs/records/reports/LVL-RPT-041_20261028_BAN_GIAO_LVL_SANG_AUTOLINE/DANH_SACH_CHUYEN_SANG_AUTOLINE_20261029.md` | `4af97dcba4d6b9e68b4e4e7229f6b7f7a5727fa21a06fbfd4c402185e1e8c2d4` | 6940 |
