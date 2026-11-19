# %% [markdown]
# # Xem chuẩn XƯỚC — sửa ngưỡng → chạy lại → thấy kết quả ngay (Andy Tin #2515 · ALN-RPT-055 · T55)
# Chỉ đọc số ĐÃ ĐO (0 USD, không đo lại ảnh, không đổi YAML):
#   - box Y143 + box có nhãn Andy : runs/STAGE1/khao_sat_xuoc/khao_sat_xuoc.xlsx  (scripts/khao_sat_xuoc.py)
#   - cohort good / anomaly       : runs/ALN-EXP-140/vet_full.json (917 ảnh, 6.852 vết)
# Cách chạy:
#   (1) VS Code: bấm "Run Cell" trên từng ô `# %%` (cần gói ipykernel — VS Code tự hỏi cài lần đầu), hoặc
#   (2) Terminal: python scripts/xem_chuan_xuoc.py  → in bảng + ghi hình runs/STAGE1/khao_sat_xuoc/xem_chuan_xuoc.png
# Đơn vị: dài / rộng = sợi · dt = sợi² · sang = độ sáng vết so vành (L*) · d_canh = năng lượng cạnh vết − vành · v_coh = tensor coh trong vết

# %% ① TIÊU CHUẨN — SỬA Ở ĐÂY
HYDRO_LIGHT = 1 / 3                                   # Hydro: rộng < 1/3 sợi = light
TRAN_GOOD = {"A": 0.418, "B": 0.451, "C": 1.194}      # p90 bề rộng vết lớn nhất / ảnh good (QĐ 368) — runs/STAGE1/khao_sat_xuoc/nguong_de_xuat.json


def vung(r: dict) -> str:
    """Trả 'chap_nhan' | 'nguoi' | 'loi' cho MỘT vết / box. r có: cap, rong_p90, dai, dt, sang, d_canh, v_coh, toi.
    Sửa luật tuỳ ý (thêm điều kiện dài, cạnh …) rồi chạy lại các ô dưới."""
    tran = TRAN_GOOD.get(r["cap"], HYDRO_LIGHT)
    if r["rong_p90"] < HYDRO_LIGHT:
        return "chap_nhan"
    if r["rong_p90"] >= tran:
        return "loi"
    return "nguoi"


# Ví dụ luật khác (bỏ dấu # để thử):
# def vung(r):                                          # luật đang chạy (QĐ 380): chỉ độ sáng
#     return "chap_nhan" if r["sang"] < 0.229 else "loi" if r["sang"] > 16.2 else "nguoi"
# def vung(r):                                          # bề rộng + xước dài ≥ 10 sợi thì đưa người
#     v = "chap_nhan" if r["rong_p90"] < HYDRO_LIGHT else "loi" if r["rong_p90"] >= TRAN_GOOD.get(r["cap"], 1) else "nguoi"
#     return "nguoi" if v == "chap_nhan" and r["dai"] >= 10 else v

# %% ② NẠP SỐ ĐÃ ĐO
import json
from collections import Counter, defaultdict
from pathlib import Path

import pandas as pd

_p = Path(__file__).resolve() if "__file__" in globals() else Path.cwd().resolve()
ROOT = next(d for d in [_p, *_p.parents] if (d / "configs").is_dir() and (d / "runs").is_dir())   # chạy từng ô: cwd = scripts/ → dò lên gốc dự án
D = ROOT / "runs/STAGE1/khao_sat_xuoc"
X = D / "khao_sat_xuoc.xlsx"
y143 = pd.read_excel(X, "4_Y143_box_xuoc")            # 123 box xước máy, lô Y143
nhan = pd.read_excel(X, "3_box_nhan_nguoi")           # 102 box xước Andy chấm (OP04 + X141) — KHÔNG phải Gold
anh = pd.read_excel(X, "5_cohort_moi_cap")[["ma", "thu_muc", "cap"]]
vet = [v for v in json.loads((ROOT / "runs/ALN-EXP-140/vet_full.json").read_text(encoding="utf-8"))["vet"] if v.get("lop") == "LONG_SCRATCH"]
cap_anh = dict(zip(anh.ma, anh.cap))
tm_anh = dict(zip(anh.ma, anh.thu_muc))
print(f"Y143 {len(y143)} box · nhãn Andy {len(nhan)} box · cohort {len(vet)} vết xước / {len(anh)} ảnh")

# %% ③ ÁP TIÊU CHUẨN → KẾT QUẢ
THU_TU = ["chap_nhan", "nguoi", "loi"]
y143["vung_moi"] = [vung(r) for r in y143.to_dict("records")]
nhan["vung_moi"] = [vung(r) for r in nhan.to_dict("records")]

print("\n[1] Lô Y143 — số box mỗi vùng (người phải xem = 'nguoi')")
print(pd.crosstab(y143.vung_moi, y143.cap, margins=True).reindex(THU_TU + ["All"]).fillna(0).astype(int))
print("\n    so với luật đang chạy (cột = vùng cũ theo độ sáng):")
print(pd.crosstab(y143.vung_moi, y143.vung_may).reindex(THU_TU).fillna(0).astype(int))

print("\n[2] Nhãn Andy (không phải chuyên gia — chỉ để tham khảo): Andy gọi lỗi / chấp nhận rơi vào vùng nào")
print(pd.crosstab(nhan.vung_moi, nhan.muc).reindex(THU_TU).fillna(0).astype(int))

print("\n[3] good ↔ anomaly (cohort): % ảnh có ≥ 1 vết xước vùng 'loi' / 'nguoi'")
theo_anh = defaultdict(set)
for v in vet:
    r = {**v, "cap": cap_anh.get(v["ma"])}
    if r["cap"] is None:
        continue
    theo_anh[v["ma"]].add(vung(r))
bang = []
for (thu, cap), g in anh.groupby(["thu_muc", "cap"]):
    n = len(g)
    bang.append({"thu_muc": thu, "cap": cap, "anh": n,
                 "co_loi_%": round(100 * sum("loi" in theo_anh[m] for m in g.ma) / n),
                 "co_nguoi_%": round(100 * sum("nguoi" in theo_anh[m] for m in g.ma) / n)})
print(pd.DataFrame(bang).to_string(index=False))
print("    (ngưỡng tách tốt: anomaly cao hơn good rõ rệt; bằng nhau = không tách)")

# %% ④ XEM ẢNH TỪNG VÙNG (Y143) — ảnh cắt có sẵn ở runs/STAGE1/lo_Y143/review/o/
import matplotlib
if "__file__" in globals() and __name__ == "__main__":
    matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image

MOI_VUNG = 12                                          # số ảnh tối đa mỗi vùng
O = ROOT / "runs/STAGE1/lo_Y143/review/o"
fig, ax = plt.subplots(len(THU_TU), MOI_VUNG, figsize=(MOI_VUNG * 1.6, len(THU_TU) * 2.6))
for i, vg in enumerate(THU_TU):
    rs = y143[y143.vung_moi == vg].sort_values("rong_p90", ascending=False).head(MOI_VUNG).to_dict("records")
    for j in range(MOI_VUNG):
        a = ax[i, j]
        a.axis("off")
        if j < len(rs):
            r = rs[j]
            a.imshow(Image.open(O / f"{r['id']}.jpg"))
            a.set_title(f"{r['id'][5:]} {r['cap']}\nrộng {r['rong_p90']:.2f} dài {r['dai']:.0f}\nsáng {r['sang']:.1f}", fontsize=7)
    ax[i, 0].text(-0.15, 0.5, f"{vg}\n({(y143.vung_moi == vg).sum()})", transform=ax[i, 0].transAxes, ha="right", va="center", fontsize=10)
plt.tight_layout()
plt.savefig(D / "xem_chuan_xuoc.png", dpi=110)
print(f"\nHình: {D / 'xem_chuan_xuoc.png'}")
if matplotlib.get_backend().lower() != "agg":
    plt.show()
