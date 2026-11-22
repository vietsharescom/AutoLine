# QĐ 407 — Kim loại CHẢY tràn bề mặt cáp LineVue (sợi chưa đứt) = WELDED_STRAND theo định nghĩa Hydro (Andy, phiên 71, 2026-11-21)

Nguyên văn Andy:
> *"welded là lớp hiếm nhưng cũng gom được vài ảnh chứnng minh nó giống định nghĩa hydro, kim loại tan chảy. nhưng linevue thì chảy tràn bề mặt hy dro thì chảy đứt sợi. phân tích đặc tính ánh sáng biến dạng vật liệu...lấy đặc trưng "D:\AutoLine\data\raw\linevue\anomaly\Welded""* (Tin #2837)
> *"nó là welded theo đinh nghĩa hydro, chảy"* (Tin #2839 — trả lời câu hỏi Claude Tin #2837: chảy tràn LineVue là WELDED hay DEPOSIT bậc nặng theo QĐ 258 d)
> *"đó chính là lớ rất quan trọng mà hiện nay linvue đang thiếu"* (Tin #2840 — ghi kèm; chưa phải quyết định đổi phạm vi giai đoạn, xem mục dưới)

## Quyết định
1. Vết **kim loại chảy** trên cáp LineVue — **chảy tràn bề mặt, sợi chưa đứt** (thư mục `anomaly/Welded`: giọt / cục chảy _19 · lớp chảy tràn nứt _49) — là lớp **WELDED_STRAND** theo định nghĩa Hydro (kim loại chảy). Dấu hiệu là **chảy**, không phải đứt sợi: LineVue chảy tràn, Hydro chảy đứt — cùng lớp, khác dạng.
2. Thay phần định nghĩa "chảy tràn mặt cáp chưa đứt = DEPOSIT bậc nặng" (QĐ 258 d) và câu định nghĩa "chảy tràn mặt cáp chưa đứt LineVue = deposit" (dẫn QĐ 283) trong `defect_spec`.

## Không thuộc QĐ này (chưa quyết — hỏi Andy)
- **QĐ 283** (4 box cụ thể thư mục welded_strand cũ = deposit): QĐ 407 không xét lại 4 box đó.
- **Phạm vi giai đoạn (QĐ 374 / 376):** WELDED vẫn ghi giai đoạn 2 (gặp ở giai đoạn 1 → OTHER "người xem") cho tới khi Andy quyết đưa WELDED vào danh sách lớp LineVue v1.
- Ngưỡng `WELDED.dac_tinh_linevue_v2` (nứt ngắn ≥ 10 % + ô sáng L* ≥ 60 + chói ≥ 5 %) vẫn TẠM (4 ảnh, 2 video).

## Ghi vào
`configs/ref018_v3/defect_spec.yaml` v0.20 (WELDED_STRAND · DEPOSIT) · PROJECT_STATUS §QUYẾT ĐỊNH · SO_CAI SC-20261121-18 · ALN-RPT-057 dòng 22.
