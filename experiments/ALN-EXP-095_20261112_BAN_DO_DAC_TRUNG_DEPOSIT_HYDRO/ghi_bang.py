"""ALN-EXP-095 → ghi kết quả vào configs/tieu_chuan_ky_thuat.yaml (giữ định dạng tay: chèn dòng, không dump lại YAML).
(1) thêm định nghĩa chỉ tiêu dạng TƯƠNG ĐỐI `z_*` (nhóm "6 Tổng quát") trước `bang_loi:` · (2) mỗi lớp: chèn ≤ 6 dòng chỉ tiêu EXP-095
(tốt nhất mỗi nguồn + chéo nguồn) ngay trước `muc:` của lớp. Chạy lại được: xoá dòng `nguon: EXP-095` cũ trước khi chèn.
Trạng thái TAM_REVIEW — Andy review từng đặc tính (Tin #1126); ngưỡng z chỉ mô tả (gold Hydro chưa chia — ALN-025)."""
import json, re
from pathlib import Path

HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[1]
Y = ROOT / "configs/tieu_chuan_ky_thuat.yaml"
K = json.loads((HERE / "thong_ke.json").read_text(encoding="utf-8"))
import thong_ke as T  # noqa: E402  (chỉ lấy TEN — thong_ke chạy lại toàn bộ khi import; chấp nhận, < 1 phút)

LOP_Y = {"deposit": "deposit", "long scratch": "scratch", "crushed": "crushed", "welded strand": "welded strand", "spaced strand": "spaced strand",
         "bent strand": "bent strand", "broken strand": "broken strand", "abrasion": "abrasion"}
CACH = {"L_tb": "L* tb vùng − trung vị dải", "L_p10": "L* p10 vùng − trung vị dải", "L_p90": "L* p90 vùng − trung vị dải",
        "ti_toi": "tỉ lệ pixel L* < trung vị dải − 2 MAD", "ti_sang": "tỉ lệ pixel L* > trung vị dải + 2 MAD", "a": "a* tb − trung vị dải",
        "b": "b* tb − trung vị dải", "C": "C* tb", "C_p90": "C* p90", "dai_toi": "tỉ lệ pixel tối còn lại sau mở hình thái thanh 0,5 sợi theo hướng sợi",
        "rong_dai": "2 × max khoảng cách trong dải tối ÷ sợi", "nham": "|Laplace| (Gauss σ 1) tb", "cham": "số chấm tối < 0,02 sợi² / sợi²",
        "coh": "structure tensor coherence trong vùng", "canh": "độ lớn gradient Sobel tb", "lech_huong": "|hướng vân trong vùng − hướng sợi toàn dải| (°)",
        "vien": "(trung vị bề rộng dải ±2 sợi ngoài − bề rộng nhỏ nhất trong vùng) ÷ sợi"}


def q(s):
    return '"' + str(s).replace('"', "'") + '"'


txt = Y.read_text(encoding="utf-8")
lines = [l for l in txt.splitlines() if "nguon: EXP-095" not in l]
# (0) dòng gốc T2-Z1
ROW_Z1 = '  - {id: T2-Z1, tang: "2 Tổng quát", nhom: Đặc trưng tổng quát, ten: "ĐẶC TRƯNG TỔNG QUÁT 8 lớp — z so nền cáp cùng video (EXP-095, QĐ 259 / 260)", don_vi: "z", thong_so: "Hydro 7 lớp + LineVue 4 lớp: xem experiments/ALN-EXP-095_20261112_BAN_DO_DAC_TRUNG_DEPOSIT_HYDRO/README.md §5", nguong: "mô tả — gold Hydro chưa chia (ALN-025), chưa chốt", mo_ta: "Chỉ tiêu tính TƯƠNG ĐỐI nền cáp lành cùng video để dùng cho khách mới ít ảnh", dac_trung: "", anh: [experiments/ALN-EXP-095_20261112_BAN_DO_DAC_TRUNG_DEPOSIT_HYDRO/figs/ban_do_auc_8_lop.png], tai_lieu: [experiments/ALN-EXP-095_20261112_BAN_DO_DAC_TRUNG_DEPOSIT_HYDRO/README.md], nguon: V1, trang_thai: TAM, viec: "Andy review từng đặc tính (Tin #1126)"}  # nguon: EXP-095'
i_ct = next(i for i, l in enumerate(lines) if l.startswith("chi_tieu:"))
lines.insert(i_ct, ROW_Z1)
# (1) định nghĩa z_*
i_bl = next(i for i, l in enumerate(lines) if l.startswith("bang_loi:"))
dn = [f"  - {{ma: z_{m}, nhom: \"6 Tổng quát (z)\", ten: {q(T.TEN[m] + ' — dạng tương đối')}, don_vi: \"z (MAD nền cùng video)\", "
      f"cach_tinh: {q(CACH[m] + '; z = (vùng − trung vị nền cùng video) ÷ MAD nền cùng video; vùng = lõi box co 15 % ∩ dải cáp')}, "
      f"y_nghia: \"Dùng được trên cáp khác cỡ / vật liệu (QĐ 259)\", nguon: T2-Z1}}  # nguon: EXP-095" for m in T.TEN]
lines[i_bl:i_bl] = dn
# (2) mỗi lớp
for lop, R in K["lop"].items():
    ly = LOP_Y.get(lop)
    if not ly:
        continue
    try:
        i0 = next(i for i, l in enumerate(lines) if re.match(rf"\s*- lop: {re.escape(ly)}\s*$", l))
    except StopIteration:
        continue
    i_muc = next(i for i in range(i0, len(lines)) if lines[i].strip().startswith("muc:"))
    chon, rows = [], []
    for bo in ("Hydro", "LineVue"):
        for r in R["nguon"].get(bo, {}).get("chi_tieu", [])[:3]:
            if r["ma"] not in chon:
                chon.append(r["ma"])
    for r in R.get("cheo", [])[:2]:
        if r["ma"] not in chon:
            chon.append(r["ma"])
    for m in chon[:6]:
        def o(bo):
            x = next((r for r in R["nguon"].get(bo, {}).get("chi_tieu", []) if r["ma"] == m), None)
            if not x:
                return "—"
            return (f"AUC {x['auc']} [{x['ktc'][0]}–{x['ktc'][1]}] chiều {x['chieu']} nền · nhất quán {int(100 * x['nhat_quan'])} % · "
                    f"z vết {x['vet_p10_50_90'][1]} [{x['vet_p10_50_90'][0]} … {x['vet_p10_50_90'][2]}] ({x['n']} vết)")
        c = next((r for r in R.get("cheo", []) if r["ma"] == m), None)
        ng = (f"z {c['nguong_hy_z']} (HY) / {c['nguong_lv_z']} (LV) — chéo: HY→LV {c['ba_hy_sang_lv']} · LV→HY {c['ba_lv_sang_hy']}"
              if c else "chỉ một nguồn — chưa kiểm chéo")
        rows.append(f"      - {{ma: z_{m}, vai_tro: tong_quat, nguong: {q(ng)}, dai_lv: {q(o('LineVue'))}, dai_hy: {q(o('Hydro'))}, nguon: T2-Z1, "
                    f"trang_thai: REVIEW}}  # nguon: EXP-095")
    lines[i_muc:i_muc] = rows
Y.write_text("\n".join(lines) + "\n", encoding="utf-8")
print("đã chèn", len(dn), "định nghĩa z_* + dòng chỉ tiêu 8 lớp")
