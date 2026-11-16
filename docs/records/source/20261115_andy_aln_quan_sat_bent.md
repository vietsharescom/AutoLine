# Andy — quan sát mắt người về BENT (Tin #1853, 2026-11-15, phiên 53)

Bối cảnh: sau khi Claude gom toàn bộ 15 vết BENT Hydro ([tấm xem](../../../experiments/ALN-EXP-137_20261115_BO_GOI_LOP_MAY_8_LOP/khao_sat_bent/xem/)); Andy vẽ đỏ lên 2 vết:
- [Hình 1](20261115_andy_aln_quan_sat_bent/andy_bent_1_C1_035.png) — C1:035_00, khung 000390 / 000393 / 000396: đường đỏ = **đường viền cáp nhô lên rồi dốc xuống** tại chỗ sợi bung.
- [Hình 2](20261115_andy_aln_quan_sat_bent/andy_bent_2_C1_032.png) — C1:032_00, khung 000510 / 000513 / 000516 / 000519: số 1 · 2 · 3 + đường đỏ theo mép dưới cáp.

Nguyên văn Andy:
> *"quan sát mặt người về bent: 1. gấp khúc của strand bị uốn con xoắn làm cho bung tạo gap hai strand. và dễ nghi là space strand. nhưng khi bung theo xoắn thì có sự chênh lệch khoảng hẹp to nhỏ (space strand thì gần như gap song song). vết bên gấp có tạo dốc. 2. nhìn thấy sợi bên trong"*

Dấu hiệu rút ra (để đo, chưa là luật):
1. **Khe không đều** dọc sợi (chỗ hẹp chỗ to) — SPACED khe gần song song.
2. **Đường viền cáp có dốc / gấp khúc** tại chỗ sợi bung (nhìn ở mép cáp).
3. **Thấy sợi lớp trong** qua khe.

**Bổ sung Tin #1854** — [Hình 3](20261115_andy_aln_quan_sat_bent/andy_bent_3_chong_soi.png) (Andy vẽ móc đỏ ở mép trên khe):
> *"khe này cũng vậy bị xoắn và tách 1 strand lên trên không còn vị trí bình thường. lúc này sợi lệch và nằm chồng lên sợi kia. nhìn thấy khe hở xéo."*

4. **Sợi tách khỏi vị trí, nằm CHỒNG lên sợi bên cạnh** → thấy **khe hở XÉO** (khe cắt chéo hướng xoắn, không chạy song song các khe khác).

**Bổ sung Tin #1855** — [Hình 4](20261115_andy_aln_quan_sat_bent/andy_bent_4_C2_057_01.png) (C2:057_01, khung 000728 / 000731 / 000734): Andy *"tương tự"* — sợi bung vồng lên trên đường viền cáp (dấu hiệu 2 + 1).
Claude kiểm nhãn chuyên gia cùng khung: mỗi khung có **cùng lúc** BENT (057_01) + SPACED (057_00) + 3 box BROKEN (057_00, gồm đầu sợi lòi ra nền xanh) → vết BENT nằm trong **cụm nhiều lỗi**; ô cắt quanh BENT dễ dính lỗi bên cạnh (máy C3 gọi vết này BROKEN).

**Bổ sung Tin #1856 – #1858** — định nghĩa + [Hình 5](20261115_andy_aln_quan_sat_bent/andy_bent_5_C3_108_box_lech.png) (C3:108_00, khung C03_B01_frame_000519):
> *"hình này số 1 kiểu của ngấn là crush mà chưa đứt (vì đứt là broken) nên nếu vẽ box đây không có đúng. chính xác phải là mục 2 là khe lúc bị bent có gãy strand đo góc sẽ thấy"*

5. **Box chuyên gia đặt LỆCH chỗ** ở C3:108_00: box (số 1) trùm một **ngấn kiểu crushed, chưa đứt** — không phải BENT. Vết BENT thật là **khe bên cạnh (số 2)**, nơi sợi bị **gãy khúc** → **đo góc khe sẽ thấy** chỗ đổi hướng.
→ Hệ quả: (a) nhãn Hydro BENT có box đặt lệch → máy C3 gọi vết này CRUSHED là **khớp nội dung box**; (b) đo BENT phải tìm **khe gần box**, không chỉ trong box; (c) thêm số đo **góc gãy dọc 1 khe** (khe đổi hướng).

**Bổ sung Tin #1859** — [Hình 6](20261115_andy_aln_quan_sat_bent/andy_bent_6_C3_105_box_lech.png) (C3:105_00, khung 000300 / 000303):
> *"nhìn hình này box 2 không đúng. bent phải là khe 1"*

6. **Box chuyên gia lệch chỗ lần 2** ở C3:105_00: box (số 2) trùm vùng sợi có vết sáng dưới khe; BENT thật là **khe tối hình nêm phía trên (số 1)**, nơi sợi bị lệch / gãy khúc.
**Danh sách box lệch (Andy xác nhận):** C3:108_00 · C3:105_00.

**Tin #1860 — kết luận của Andy:**
> *"do vậy ground truth của người sẽ bị sai không đồng nhất. đó là lý do phải dùng phương pháp pixel"*

→ Khớp kiến trúc hiện hành (QĐ 319 / 324: đi từ pixel, lớp gọi sau; chuẩn = cây lớp + đặc tả đo; Hydro GT không là chuẩn). Bằng chứng mới: 2 / 15 vết BENT Hydro có box đặt lệch khỏi chỗ lỗi (C3:108_00 · C3:105_00), dù Hydro ghi "≥ 4 chuyên gia, thống nhất qua 5 vòng".
