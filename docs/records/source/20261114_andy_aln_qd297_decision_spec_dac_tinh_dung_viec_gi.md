# QĐ 297 — REF-018 V3 Phần D Decision Specification: "đặc tính nào được dùng vào việc gì" (Andy Tin #1480 / #1481, 2026-11-14, phiên 47)

Bối cảnh: Andy double check V2 với Copilot (Tin #1471, [DOUBLE_CHECK_COPILOT_20261114.md](../reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/V2_REF018_V3/DOUBLE_CHECK_COPILOT_20261114.md)) → kế hoạch P1–P8. Claude mô tả mục đích P7 (Tin #1480): 5 hành động máy với box (gắn cờ · xếp hạng · gợi lớp · chấm mức · loại box), mỗi hành động cần trạng thái tối thiểu; hiện không đặc tính nào được loại box.

Nguyên văn Andy:
> *"Lập bảng khung 'đặc tính nào được dùng vào việc gì'. MÔ TẢ MỤC ĐÍCH"* (Tin #1480)
> *"ĐỒNG Ý GHI NGAY VÀO CHI TIẾT"* (Tin #1481)

Quyết định:
1. Thêm **Phần D Decision Specification** vào REF-018 V3: [configs/ref018_v3/decision_spec.yaml](../../../configs/ref018_v3/decision_spec.yaml) — mục đích · 6 loại việc · 5 hành động + trạng thái tối thiểu · 70 dòng (1 / đặc tính).
2. Chỉ cột **việc** ghi tay (Claude suy, `viec_suy: true`, Andy kiểm); **quyền · phạm vi · bằng chứng · điều kiện lên quyền** tính từ machine_spec bằng code ([ref018_v3.py](../../../src/autoline/ref018_v3.py) `quyet_dinh_dong`) — không lệch khi trạng thái đổi.
3. Phạm vi = nguồn có **n + vùng đo + AUC**; nguồn khác = chưa được. **Loại box chỉ khi OPERATIONAL_VALIDATED** — hiện 0 dòng.
4. Test: [tests/test_ref018_v3.py](../../../tests/test_ref018_v3.py) (5 test Phần D). Cảnh báo, không chặn (QĐ 275).
Ngoài phạm vi: không đo lại, không đổi trạng thái / số V2, không đổi pipeline.
