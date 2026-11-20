# QĐ 395 — Chuẩn hoá lên ISO_lean_template cho mọi dự án: vòng đời PILOT → RELEASE + IPO × 5M (Andy, phiên 66, 2026-11-19 / 20)

Bối cảnh: Tin #2578 — Claude đưa phần kiểm soát AI của AutoLine lên `D:\ISO\ISO_lean_template` (v1.1) và báo hai phần AutoLine có, dùng chung được nhưng cần Andy quyết có chuẩn hoá cho mọi dự án: vòng đời (AutoLine AIMS §15 + `configs/lifecycle.yaml`, QĐ 381) và phân tích IPO × 5M (AIMS §16, QĐ 388). Tin #2579 / #2580: thêm phần báo cáo notebook (AIMS §16.5).

Nguyên văn Andy (tin dán, Tin #2582):
> *"Tin #2578 chuẩn hoá lên template mọi dự án*
> *Vòng đời PILOT → BUILD → OPERATE → IMPROVE → RELEASE (AutoLine AIMS §15).*
> *Quy trình phân tích IPO × 5M (AutoLine AIMS §16)."*

## Quyết định
Đưa lên template bản **chung** (bỏ phần riêng AutoLine: Stage 1, Gold v2 / T45, luật 3 vùng, lô LineVue):
1. **Vòng đời** — AIMS template §15 (5 giai đoạn · cổng chuyển + ai quyết · OPERATE theo lô + đo kèm · IMPROVE trong lúc chạy · RELEASE · quyền · chống "thiên về kiểm chứng") + khung `configs/lifecycle.yaml` + test.
2. **IPO × 5M** — AIMS template §16 (khi nào áp · thứ tự A → B → C · ma trận 15 ô · máy ép) + mẫu notebook có ô ma trận + test; §16.5 = báo cáo bằng notebook (đã đưa Tin #2580, đánh số lại cho khớp AutoLine).

Ghi template cần Andy mở quyền ("cho phép ghi ngoài"); commit template = Andy.
