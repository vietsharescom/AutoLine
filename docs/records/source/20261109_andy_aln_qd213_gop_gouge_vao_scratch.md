# Andy 2026-11-09 — QĐ 213: gộp gouge vào scratch (LineVue) khi số đo không chênh

Nguồn: chat phiên AutoLine 32 (giờ Andy UTC−5, 09/11), hàng đợi phiên 32 #19. Claude hỏi: chuyển 8 ảnh long scratch → gouge dựa vào dấu hiệu gì.

Nguyên văn Andy:
> "gouge nó sâu hơn vết to hơn nhưng khg bằng crushed crush thì dập. gouge thì bị mất vật liệu. calude xem nếu gouge và scratch số liệu khg chên nhâu thì gộp chung lại cùng 1 loại là scratch"

**Định nghĩa Andy:** gouge = **sâu hơn + to hơn** scratch nhưng nhẹ hơn crushed · **mất vật liệu** · crushed = **dập** (biến dạng).

**Điều kiện Andy đặt:** số đo gouge và scratch không chênh → gộp thành 1 loại **scratch**.

**Số đo (Claude, cùng lượt — EXP-065 §8.2, [`gouge_scratch.py`](../../../experiments/ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT/gouge_scratch.py)):** nhóm Andy 09/11, gouge 87 box (8 video) vs long scratch 248 box (11 video), 11 đặc tính trên ảnh gốc, AUC + KTC bootstrap 2.000 lần cụm video, tiêu chí khoá trước EXP-065 §5:
- **SÂU** (tối / lõm / tương phản): AUC 0,53 · 0,55 · 0,57 → **KHÔNG TÁCH**
- **MẤT VẬT LIỆU** (cạnh / khối tối / nhám / chấm): 0,52–0,54 → **KHÔNG TÁCH**; phá vân 0,74 → MỘT PHẦN
- **TO**: bề rộng 0,70 KHÔNG TÁCH — gouge còn **hẹp hơn** (0,25 vs 0,36 sợi), ngược định nghĩa; chỉ **độ dài** tách (gouge 0,64 vs scratch 2,18 sợi, AUC 0,90) — là box GPT, và chính tên "long scratch" đã là "dài"

→ Các dấu hiệu định nghĩa gouge (sâu · mất vật liệu · to) **không chênh** trên dữ liệu ảnh → **đạt điều kiện Andy → gộp**.

**Nội dung QĐ 213:**
- Chuẩn lớp AutoLine (LineVue): **gouge / gouge-nick gộp vào scratch** (một loại). Khớp quy đổi chữ GPT sẵn có (T2-N2: "scratch / gouge / scrape → long scratch").
- Độ dài giữ làm **thuộc tính** của vết scratch (ngắn / dài), không phải lớp.
- Phạm vi: chỉ đúng điều Andy hỏi. Không đổi gold Hydro, không train lại, không di chuyển thư mục ảnh của Andy. REF-017 Class Card (APPROVED QĐ 175) cập nhật ở phiên bản sau.
- Giới hạn: đặc tính đo trên box GPT lỏng; ảnh 2D không đo được độ sâu thật (REF-018 §7.5) → nếu sau này có dữ liệu 3D / box chặt cho thấy gouge tách → xét lại.
