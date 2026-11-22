# QĐ 408 — WELDED vào danh sách lớp LineVue giai đoạn 1 ở mức GỌI TÊN bằng luật + người xác nhận · CHƯA train RF tới khi đủ nhãn (Andy, phiên 71, 2026-11-21)

Nguyên văn Andy:
> *"đó chính là lớ rất quan trọng mà hiện nay linvue đang thiếu"* (Tin #2840)
> *"tôi hỏi nếu đưa vào mà chưa đủ nhãn train thì sao?"* (Tin #2841)
> *"đồng ý"* (Tin #2842 — đồng ý khuyến nghị Claude Tin #2841)

Khuyến nghị Claude được đồng ý (Tin #2841, nguyên ý): đưa WELDED vào danh sách lớp giai đoạn 1 **ở mức gọi tên bằng luật + người xác nhận**, **chưa train RF**; đặt ngưỡng trước khi train (vd ≥ 30 box người xác nhận từ ≥ 3 video — số Claude đề xuất, chưa đo).

## Quyết định
1. **Danh sách lớp LineVue v1 (sửa QĐ 376 mục 2 riêng cho WELDED):** LONG_SCRATCH · ABRASION · DEPOSIT · **WELDED_STRAND** + OTHER. CRUSHED · BENT · BROKEN · SPACED vẫn giai đoạn 2.
2. **Cách có tên WELDED khi chưa đủ nhãn:** GPT + RF tìm vết như hiện nay → **luật gọi tên tầng 2** (`WELDED.dac_tinh_linevue_v2`: nứt ngắn ≥ 10 % + ô nứt sáng L* ≥ 60 + chói ≥ 5 %, cùng ô) điền sẵn "nghi welded" → **người xác nhận** đổi tên / bỏ. Theo QĐ 406: luật không lọc box, không tự kết luận.
3. **Chưa train RF lớp WELDED.** Box welded người xác nhận được lưu làm nhãn, tích luỹ trong vận hành. Ngưỡng tối thiểu trước khi train: **≥ 30 box người xác nhận từ ≥ 3 video** + tập kiểm riêng (đề xuất, chưa đo). Đủ ngưỡng ≠ quyền train — cổng train vẫn Andy quyết (CLAUDE.md §5).

## Không thuộc QĐ này
- ~~Gộp nhãn welded Hydro để train — chưa quyết.~~ **ĐÃ QUYẾT — KHÔNG** (Andy Tin #2843 *"Có gộp nhãn welded Hydro vào để train không.? không"*): nhãn WELDED giai đoạn 1 chỉ từ LineVue.
- ~~Xét 5 ảnh `anomaly/Deposit` inspection_29 bị bật luật chặt có phải welded~~ — **KHÔNG phải welded** (mép cặn nâu sát kim loại trần): Claude thêm màu b* p90 < 15 → luật tầng 2 = `luat_chat_v2` (nứt + sáng + chói + trắng xám) — **Andy đồng ý Tin #2849** *"đồng ý Tin #2848 — Luật welded \"nứt ngắn + sáng + chói\""*. Ngưỡng vẫn TẠM (4 ảnh).
- QĐ 283 (4 box cũ = deposit) — giữ.

## Bổ sung
- Andy Tin #2843 dán 2 ảnh: `anomaly/Bent strand` old_defect_folder idx001194 (kẻ góc sợi mép ↔ hướng xoắn) + 1 ảnh inspection_14 (Gold — Claude không đo, CA-061 / 062) → Andy Tin #2844 *"giai đoạn sau"*: BENT giữ giai đoạn 2 (QĐ 376), không phân tích bây giờ.

## Ghi vào
`configs/ref018_v3/defect_spec.yaml` v0.21 (WELDED_STRAND.pham_vi_gd1 · quy_trinh_qd408) · `configs/backlog.yaml` ALN-393 · PROJECT_STATUS §QUYẾT ĐỊNH · SO_CAI SC-20261121-19.
