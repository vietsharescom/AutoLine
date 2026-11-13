"""ALN-278 (Andy Tin #1183) — LineVue 2.241 ảnh: lọc bộ ảnh KHÔNG TRÙNG (khung liền nhau cùng video gần giống) cho Andy review + phân nhóm.
1. CHÉP (không di chuyển, không sửa) từ data/raw/linevue → Andy1011/KHAO_SAT_DAC_TINH/00_LINEVUE_CHUA_PHAN_NHOM/anh/<anomaly|good>/ (Tin #1184: bản cắt gọn ở anh_cat/ do cat_anh_lv_track.py; bản chép thô đã bỏ)
2. Trùng = cùng video (be_rong_soi.khoa_video) + dHash 16×16 Hamming ≤ NGUONG so ảnh đại diện cụm (khung xếp theo số f); mỗi cụm giữ 1 ảnh NÉT nhất
   (phương sai Laplace) → chi_muc.csv ghi mọi ảnh: cụm · đại diện · ảnh trùng · nhãn Andy cũ (nhóm Andy v2 nếu có).
    python scripts/loc_anh_lv_khong_trung.py [--nguong 20]
"""
import csv, re, shutil, sys
from collections import defaultdict
from pathlib import Path
import cv2
import numpy as np

ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / "src"))
from autoline import be_rong_soi as BR
LV = ROOT / "data/raw/linevue"; OUT = ROOT / "Andy1011/KHAO_SAT_DAC_TINH/00_LINEVUE_CHUA_PHAN_NHOM"   # Tin #1186 quy hoạch
NG = int(sys.argv[sys.argv.index("--nguong") + 1]) if "--nguong" in sys.argv else 20


def dh(p, n=16):
    g = cv2.imread(str(p), cv2.IMREAD_GRAYSCALE)
    a = cv2.resize(g, (n + 1, n), interpolation=cv2.INTER_AREA).astype(np.int16)
    return (a[:, 1:] > a[:, :-1]).flatten(), float(cv2.Laplacian(g, cv2.CV_64F).var())


def so_khung(stem):
    m = re.search(r"_f(\d+)", stem)
    return int(m.group(1)) if m else 0


def main():
    anh = sorted(p for d in ("anomaly", "good") for p in (LV / d).glob("*") if p.suffix.lower() in (".jpg", ".png", ".jpeg"))
    nhan = {}
    for x in csv.DictReader(open(ROOT / "experiments/ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT/nhom_andy_v2_20261110.csv", encoding="utf-8")):
        nhan.setdefault(Path(x["anh_goc"]).stem, set()).add(x["nhom_andy"])
    theo_video = defaultdict(list)
    for p in anh:
        theo_video[BR.khoa_video(p.name)].append(p)
    dong, giu = [], []
    for v, ps in sorted(theo_video.items()):
        ps = sorted(ps, key=lambda p: (so_khung(p.stem), p.name))
        cum = []  # [đại diện hash, [(p, hash, nét)]]
        for p in ps:
            h, net = dh(p)
            if cum and int((cum[-1][0] != h).sum()) <= NG:
                cum[-1][1].append((p, h, net))
            else:
                cum.append([h, [(p, h, net)]])
        for i, (_, L) in enumerate(cum):
            dd = max(L, key=lambda t: t[2])[0]; ma_cum = f"{v}_c{i:03d}"; giu.append(dd)
            for p, h, net in L:
                dong.append([p.name, p.parent.name, v, so_khung(p.stem), ma_cum, len(L), int(p == dd), round(net, 1),
                             "+".join(sorted(nhan.get(p.stem, []))), str(p)])
    for p in giu:
        d = OUT / "anh" / p.parent.name; d.mkdir(parents=True, exist_ok=True)
        if not (d / p.name).exists():
            shutil.copy2(p, d / p.name)
    with open(OUT / "chi_muc.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["anh", "thu_muc_goc", "video", "so_khung", "ma_cum", "so_anh_trong_cum", "la_dai_dien (đã chép)", "do_net", "nhan_andy_cu (nhóm v2)", "duong_dan_goc"])
        w.writerows(dong)
    n_a = sum(1 for p in giu if p.parent.name == "anomaly"); n_g = len(giu) - n_a
    print(f"{len(anh)} ảnh · {len(theo_video)} video → {len(giu)} ảnh đại diện (anomaly {n_a} · good {n_g}) · ngưỡng dHash {NG} → {OUT}")


if __name__ == "__main__":
    main()
