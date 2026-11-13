# Andy — nhận xét scratch Hydro ↔ LineVue (Tin #1147, 2026-11-12, phiên 41)

Bối cảnh: Andy review thư mục `Andy1011/cABLEhYDRO/SCRATCH_HYDRO_CAT/` (419 ảnh scratch Hydro, cắt quanh vết, ALN-278). Hình kèm: [C1_004_04_andy_chi_vet.png](20261112_andy_aln_nhan_xet_scratch_hydro/C1_004_04_andy_chi_vet.png) — vết C1_004_04, 2 mũi tên xanh Andy chỉ vệt scratch.

Nguyên văn Andy:
> *"ghi note, vết scratch trên hydro to hơn có nhưng vết lớn gần như là bent hay broke nhưng không phải. khác hẳn vết scratch của linevue thì mảnh và dày đặc thì scratch của hydro ít hơn thưa hơn. và màu sắc của cáp đồng màu vết scratch nên khó nhận diện độ sáng. và đa phần là giống vết này trong hình"*

Ý chính (Claude tóm, không thêm):
1. Scratch Hydro **to hơn**; có vết lớn trông gần như bent / broken nhưng **không phải** bent / broken.
2. Scratch LineVue **mảnh, dày đặc**; scratch Hydro **ít, thưa**.
3. Cáp Hydro **cùng màu với vết scratch** → khó nhận diện bằng độ sáng.
4. Đa số scratch Hydro giống vết C1_004_04 trong hình.

## Tin #1148 — hỏi vết C1_028_00
Hình: [C1_028_00_andy_vet_so_1.png](20261112_andy_aln_nhan_xet_scratch_hydro/C1_028_00_andy_vet_so_1.png). Nguyên văn: *"vết số 1 là gì? to hơn scratch bình thường và giống như bent hơn là scratch"*.
Claude trả lời (V1 — nhìn ảnh, chưa đo): vệt sáng là chỗ vết xước cắt NGANG qua đỉnh nhiều sợi (góc vết ≠ góc xoắn sợi), cạo phẳng đỉnh sợi → mặt kim loại phẳng bóng; không thấy khe tối / sợi nhô khỏi lớp xoắn như bent. Số EXP-095 (sơ bộ, CA-047): bent ↔ scratch Hydro tách bằng tỉ lệ pixel tối AUC 0,95 · dải tối dọc sợi 0,93 (bent tối hơn). Chờ Andy xác nhận.

## Tin #1158 — Cable 2 là cáp khác, scratch trắng kiểu sơn
Hình: [C1_A02_189_vs_C2_B01_502_andy.png](20261112_andy_aln_nhan_xet_scratch_hydro/C1_A02_189_vs_C2_B01_502_andy.png) (trái C01_A02_frame_000189 · phải C02_B01_frame_000502, vết C2_072_00). Nguyên văn: *"C02_B01_frame_000502__C2_072_00 hình này nền là cáp khác, sần sùi hơn bề mặt gồ ghề nhám, đen hơn. vết scratch thì trắng theo kiểu vết sơn hơn là vết xước bề mặt. tôi đã nhìn hình thật và đây là 1 nhóm kiểu khác. kích thước vết và kiểu xước giống nhưng màu thì khác."*
Số đo (V0, [KHAO_SAT_SCRATCH_HYDRO](../Andy_Note/KHAO_SAT_SCRATCH_HYDRO/README.md) + EXP-095 dac_tinh_cap): cáp C2 L* nền 60,8 (C1 68,6 · C3 70–73) · C* 4,2 (2,2–3,0) · coh toàn dải 0,60 (0,82–0,86) → tối hơn, nhiều màu hơn, vân rối = sần. Scratch mask trung vị theo cáp: tỉ lệ sáng z C1 4,1 · **C2 13,3** · C3 10,5; L* tb C1 1,5 · **C2 8,7** · C3 2,6; nhám C1 5,8 · C2 4,3 · C3 2,5.

## Tin #1168 — C2_066_01 vết rất nhỏ, nhiều đốm không liền
Hình: [C02_B03_279_C2_066_01_dom_roi.png](20261112_andy_aln_nhan_xet_scratch_hydro/C02_B03_279_C2_066_01_dom_roi.png). Nguyên văn: *"vết này rất nhỏ và chia làm nhiều đốm không liền. sẽ detect thế nào và khả năng nhận dạng thế nào? trong bản data hiện ghi gì C2_066_01"*.
Số (scratch_data.csv): 13 box / 3 lượt quay, chuyên gia vẽ 1 box dài ~12,7 sợi × rộng ~1 sợi bao cả chuỗi đốm; mask 4 box (B01): tỉ lệ sáng z +2,9 · L* tb +3,7 · nhám +1,8 · góc trục 13,5° · diện tích 2,2 sợi²; box B01 / B03 mọi chỉ tiêu ÂM (ti_sang −0,4 … −1,0, nhám −0,6 … −1,4), b* box B03 +2,7 … +3,9 (vết nằm mép trên cáp, giáp nền xanh); B02 box dương nhẹ (+1,7 / +1,0).

Loại: nhận xét chuyên gia / quan sát dữ liệu (chưa phải QĐ). Dùng cho: ALN-278 (phân tích scratch Hydro), bảng đặc trưng long scratch (bang_loi), T19 khung 2 tầng (chỉ tiêu độ sáng yếu ở Hydro).
