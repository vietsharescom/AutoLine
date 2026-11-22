# QĐ 409 — Định nghĩa BENT STRAND (LineVue): sợi bung CHỒNG lên sợi khác · HỞ sợi · KHE XÉO (không song song như space strand) (Andy, phiên 71, 2026-11-21)

Nguyên văn Andy:
> *"tương tự lớp này cũng là hiếm tôi sẽ dán hình vào phân tích. claude lấy lại định nghĩa bent strand là cộng sợi bung ra chồng lên sợi khác, hở sợ và góc khe space xéo chứ không song song như space strand "D:\AutoLine\data\raw\linevue\anomaly\Bent strand""* (Tin #2845)

## Quyết định
1. **BENT_STRAND (LineVue)** = **sợi bung ra, chồng lên sợi khác**, làm **hở sợi**, và **khe giữa sợi XÉO** (lệch hướng xoắn) — khác **SPACED_STRAND**: khe hở nhưng **song song** hướng xoắn.
2. Lớp hiếm — Andy dán hình để phân tích; Claude đo theo định nghĩa này (`scripts/do_bent.py`).

## Không thuộc QĐ này
- Phạm vi giai đoạn: BENT vẫn giai đoạn 2 (QĐ 376; Andy Tin #2844 "giai đoạn sau") — QĐ 409 chỉ là định nghĩa, không đưa BENT vào lớp v1 (khác WELDED QĐ 408).
- Ngưỡng — chưa có (1 ảnh dùng được).

## Ghi vào
`configs/ref018_v3/defect_spec.yaml` v0.22 BENT_STRAND (`dinh_nghia_linevue` · `do_linevue_v0`) · PROJECT_STATUS §QUYẾT ĐỊNH · SO_CAI SC-20261121-20.
