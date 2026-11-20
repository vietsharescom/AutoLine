# Andy 2026-11-20 — tiêu chí khi review tiêu chuẩn xước v0 (Tin #2635, phiên 67)

Bối cảnh: Claude dựng trang review tiêu chuẩn xước v0 (RPT-055 §0d, `scripts/trang_tieu_chuan_v0.py`); Andy chấm thử, tải `review_tieu_chuan_v0.json` (bản sao: `runs/STAGE1/khao_sat_xuoc/review_tieu_chuan_v0.json`).

Nguyên văn Andy:
> *"tôi chấm thử file đầu tiên. nhận xét: 1. scratch 1 vết chiều dài khoản 3 sơ vẫn ok. nhưng trong file thì vết xước từ trên xuống dưới ngắt ra nhiều đoạn. tôi cho là không đạt. 2. vết deposit do rubber khá nhiều và vết này là không đạ. 3. dây cấp nhỏ sợi to theo jame trong good đa phần là đạt. tôi củng áp theo tiêu chí đó. tương tư 4. là hình cap to nhưng sợi nhỏ đa phần là đạt"* (Tin #2635)

Tiêu chí rút ra (Claude ghi lại, chờ Andy xác nhận thành QĐ):
1. Xước **một vết** dài khoảng 3 sợi → **đạt**. Xước chạy **từ trên xuống, đứt thành nhiều đoạn** → **không đạt**.
2. **Deposit do cao su (rubber)**, nhiều vết → **không đạt**.
3. Cáp **nhỏ, sợi to** — theo thư mục good của James phần lớn đạt → Andy áp theo: **đạt**.
4. Cáp **to, sợi nhỏ** — phần lớn đạt → **đạt**.

Bổ sung (trang ảnh tổng, ảnh Y143-02):
> *"tôi nhìn hình đầu tiên là thấy không đạt vì có rubber khá lớn chưa nói là có nhiều sước và abrassion y143 02 đầu tiến"* (Tin #2636)
> *"hình 2 sước dọc trên 4 vết dọc từ trên xuống đã khg đạt, chưa kề bên phải có vài vết nữa"* (Tin #2637)

Rút ra: (5) đạt / không đạt quyết theo **cả ảnh**, cộng nhiều lớp (cao su lớn + nhiều xước + mài mòn) · (6) **4 đoạn xước dọc nối từ trên xuống** (Y143-02: chuỗi 4 box, phủ ~7 sợi) → **không đạt** · (7) máy **bỏ sót** vài vết bên phải Y143-02 → trang có Shift + bấm để Andy đánh dấu chỗ bỏ sót.

Trạng thái: **tiêu chí review của Andy** (người quyết chuẩn) — chưa đánh số QĐ; Claude đề xuất gom thành tiêu chuẩn xước v1 sau khi có số đo cho tiêu chí 1 (đứt đoạn) và tiêu chí 2 (deposit cao su).
