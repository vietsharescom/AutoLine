"""ALN-224 (Andy "ok", phiên 33) — đo TỪNG VẾT trên bộ lỗi khó vẽ (51 ô kho_ve) + tấm kiểm loại từng vết.

1. Mỗi ô: đo pixel v3 (ứng viên z ≥ 2,0, vùng = box ô ∩ mask dải cáp Qwen + SAM 3 — thiếu mask thì chạy GPU máy).
2. Mỗi vết (tối + sáng): tỉ lệ tương phản (QĐ 217: tối ≥ 0,30 = rõ; sáng dùng tạm cùng mức, CHƯA kiểm) · |z| · cỡ ·
   dài (sợi) · khoảng cách mép cáp (sợi) · cặp tối–sáng (vết khác loại gần nhất, sợi) · độ nhám cục bộ (MAD quanh vết / MAD vùng).
3. Luật mép MỚI (Andy bien_bui_den_moc: chấm đen sát mép là thứ cần đo): chỉ bỏ BÓNG LIỀN dọc mép = vết cách mép < 0,25 sợi
   VÀ dài ≥ 0,5 sợi VÀ mảnh (cao / rộng ≥ 4); chấm rời sát mép GIỮ.
4. Bảng theo ô / nhóm: số vết · số vết rõ · box thước dài bao nhiêu sợi chứa bao nhiêu vết rõ.
5. Tấm kiểm: vết rõ, ≤ 6 / nhóm, ≤ 2 / ô, cả tối và sáng, xáo · Andy chọn: bui / deposit / abrasion / scratch / khong_loi / khong_chac.
Q4: chỉ định nghĩa lớp / chẩn đoán, không đặt ngưỡng. CPU (+ GPU nếu thiếu mask), 0 USD.
Ra: runs/ALN-EXP-065/kho_ve_do/ · figs/kho_ve/tam_kiem_*.png · kho_ve_phieu.csv
"""
from __future__ import annotations

import csv
import json
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage as ndi

EXP = Path(__file__).resolve().parent
ROOT = EXP.parents[1]
sys.path.insert(0, str(EXP))
sys.path.insert(0, str(ROOT / "src"))
import nen_theo_soi_v3 as V3  # noqa: E402

KV = ROOT / "runs/ALN-EXP-065/kho_ve"
OUT = ROOT / "runs/ALN-EXP-065/kho_ve_do"
FIG = EXP / "figs/kho_ve"
RO = 0.30
SEED = 20261110


def bong_lien_mep(v, mep):
    x, y, w, h = v["x"]
    return mep < 0.25 and v["dai_soi"] >= 0.5 and max(w, h) / max(1, min(w, h)) >= 4


def do_o(d):
    soi = float(d["soi_px"])
    box = json.loads(d["box"])
    mk = V3.mask_cap(d["anh_goc"])
    if mk is None:
        return None
    k = V3.do(d["ma_o"], {"path": d["anh_goc"], "box": box, "soi": soi}, mask=mk, out=OUT / "pixel", ve_hinh=False)
    if not k:
        return None
    dmep = ndi.distance_transform_edt(mk) / soi
    G = np.asarray(Image.open(ROOT / "data/raw/linevue" / d["anh_goc"]).convert("L")).astype(float)
    vet, bo_mep = [], 0
    for v in k["vet"]:
        x, y, w, h = v["x"]
        mep = float(dmep[y:y + h, x:x + w].min())
        if bong_lien_mep(v, mep):
            bo_mep += 1
            continue
        r = int(0.5 * soi)
        vung = G[max(0, y - r):y + h + r, max(0, x - r):x + w + r]
        nham = float(np.median(np.abs(vung - np.median(vung)))) * 1.4826 / max(1e-6, k["do_nham"])
        vet.append({**v, "mep_soi": round(mep, 3), "nham_cuc_bo": round(nham, 2), "ro": v["ti_le_tuong_phan"] >= RO})
    for v in vet:   # cặp: vết KHÁC loại gần nhất
        khac = [u for u in vet if u["loai"] != v["loai"]]
        v["cap_soi"] = round(min((np.hypot(u["tam_xy"][0] - v["tam_xy"][0], u["tam_xy"][1] - v["tam_xy"][1]) for u in khac),
                                 default=9e9) / soi, 3)
    return {"ma_o": d["ma_o"], "bo": d["bo"], "nhom": d["nhom"], "anh": d["anh_goc"], "box": box, "soi_px": soi,
            "dai_box_soi": float(d["dai_soi"]), "do_nham": k["do_nham"], "bo_bong_mep": bo_mep, "vet": vet}


def main():
    V3.K = 2.0
    OUT.mkdir(parents=True, exist_ok=True)
    with open(KV / "chi_muc.csv", encoding="utf-8-sig") as f:
        ds = list(csv.DictReader(f))
    kq = []
    for d in ds:
        fj = OUT / f"{d['ma_o']}.json"
        if fj.exists():
            r = json.loads(fj.read_text(encoding="utf-8"))
        else:
            r = do_o(d)
            if r is None:
                print(d["ma_o"], "bỏ (không mask / không khe)")
                continue
            fj.write_text(json.dumps(r, ensure_ascii=False), encoding="utf-8")
        kq.append(r)
        t = [v for v in r["vet"] if v["loai"] == "toi"]
        s = [v for v in r["vet"] if v["loai"] == "sang"]
        print(r["ma_o"], r["nhom"], f"tối {len(t)} (rõ {sum(v['ro'] for v in t)}) · sáng {len(s)} (rõ {sum(v['ro'] for v in s)}) · bỏ bóng mép {r['bo_bong_mep']}", flush=True)
    tong(kq)
    tam_kiem(kq)


def tong(kq):
    nh = defaultdict(lambda: defaultdict(float))
    for r in kq:
        g = nh[r["nhom"]]
        g["o"] += 1
        g["dai_box_soi"] += r["dai_box_soi"]
        for v in r["vet"]:
            g[f"{v['loai']}"] += 1
            g[f"{v['loai']}_ro"] += v["ro"]
            if v["ro"] and v["mep_soi"] < 0.25:
                g["ro_sat_mep"] += 1
            if v["ro"] and v["cap_soi"] <= 0.3:
                g["ro_co_cap"] += 1
        g["bo_bong_mep"] += r["bo_bong_mep"]
    bang = {n: {k: round(v, 1) for k, v in g.items()} for n, g in sorted(nh.items())}
    for n, g in bang.items():
        g["vet_ro_moi_o"] = round((g.get("toi_ro", 0) + g.get("sang_ro", 0)) / g["o"], 1)
        g["dai_box_tb_soi"] = round(g["dai_box_soi"] / g["o"], 1)
    (OUT / "tong_nhom.json").write_text(json.dumps(bang, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(bang, ensure_ascii=False, indent=1))


def tam_kiem(kq):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    rng = np.random.default_rng(SEED)
    chon = []
    theo_nhom = defaultdict(list)
    for r in kq:
        ro = [v for v in r["vet"] if v["ro"]]
        rng.shuffle(ro)
        # ≤ 2 / ô, ưu tiên 1 tối + 1 sáng
        t = [v for v in ro if v["loai"] == "toi"][:1] + [v for v in ro if v["loai"] == "sang"][:1]
        t += [v for v in ro if v not in t][:2 - len(t)]
        for v in t:
            theo_nhom[r["nhom"]].append({**v, "ma_o_goc": r["ma_o"], "bo": r["bo"], "nhom": r["nhom"], "anh": r["anh"], "soi_px": r["soi_px"]})
    for n, L in theo_nhom.items():
        rng.shuffle(L)
        chon += L[:6]
    rng.shuffle(chon)
    for i, v in enumerate(chon, 1):
        v["o"] = f"V{i:02d}"
    (OUT / "khoa_tam_kiem.json").write_text(json.dumps(chon, ensure_ascii=False, indent=1), encoding="utf-8")
    with open(EXP / "kho_ve_phieu_v2.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["o", "thay (ro / mo / khong)", "loi (co / khong / khong_chac)", "ten_defect (bui / moc / deposit / abrasion / scratch / khac)", "ghi_chu"])
        for v in chon:
            w.writerow([v["o"], "", "", "", ""])
    FIG.mkdir(parents=True, exist_ok=True)
    for t in range(0, len(chon), 10):
        nhom = chon[t:t + 10]
        fig, ax = plt.subplots(2, 5, figsize=(18, 9.5))
        for a in ax.flat:
            a.axis("off")
        for a, v in zip(ax.flat, nhom):
            im = np.asarray(Image.open(ROOT / "data/raw/linevue" / v["anh"]).convert("RGB"))
            H, W = im.shape[:2]
            bx, by, bw, bh = v["x"]
            r = max(int(1.5 * v["soi_px"]), int(max(bw, bh) / 2 + 0.5 * v["soi_px"]))
            cx, cy = bx + bw / 2, by + bh / 2
            x0, x1, y0, y1 = int(max(0, cx - r)), int(min(W, cx + r)), int(max(0, cy - r)), int(min(H, cy + r))
            a.imshow(im[y0:y1, x0:x1], interpolation="lanczos")
            a.add_patch(plt.Rectangle((bx - x0 - 3, by - y0 - 3), bw + 6, bh + 6, fill=False,
                                      ec="red" if v["loai"] == "toi" else "cyan", lw=1.6))
            a.set_title(f"{v['o']} — vết {'TỐI (đỏ)' if v['loai'] == 'toi' else 'SÁNG (xanh)'}", fontsize=11, fontweight="bold")
        fig.suptitle(f"Tấm kiểm lỗi khó vẽ — trang {t // 10 + 1}: mỗi ô chọn bụi / deposit / abrasion / scratch / không lỗi / không chắc "
                     "cho đúng VẾT trong khung (khung đỏ = vết tối, xanh = vết sáng). Chấm mù — không ghi số đo.", fontsize=11)
        fig.tight_layout()
        fig.subplots_adjust(top=0.9)
        fig.savefig(FIG / f"tam_kiem_{t // 10 + 1}.png", dpi=85)
        plt.close(fig)
    print("tấm kiểm", len(chon), "vết →", FIG)


if __name__ == "__main__":
    main()
