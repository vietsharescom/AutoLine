"""ALN-EXP-068 (QĐ 230): so đo pixel v3 ↔ v4 trên ĐÚNG tập EXP-067 deposit (Hydro 39 vết × ≤ 3 khung + LineVue nhóm Andy v2).

python so_v3_v4.py --lop deposit [--thu N] [--tien_trinh 4]

QĐ 227: v3 KHÔNG đo lại — lấy từ runs/ALN-EXP-067/<lop>/ket_qua.json (khung, box, khối v3) + px v3; ảnh đo = ảnh EXP-067 đã chuẩn hoá
bóng (runs/ALN-EXP-067/<lop>/<key>.png); mỗi việc lưu runs/ALN-EXP-068/khung/<key>__<vết>.json, chạy lại bỏ qua; thống kê theo VẾT
(Hydro anomaly_id · LineVue gom frame ≤ 30 — do_vet_box.gom_vet_lv).
Mỗi box (như EXP-067): vết rõ (tl ≥ 0,30; tối + MÀU) có tâm trong box nới 0,25 sợi → gom khối (KHÔNG bỏ vạch theo bề rộng —
v4 đã bỏ vạch trên đường khe) → khối lớn nhất.
Số (README §2): S1 vết / box (trung vị theo vết) · S2 vết tối rõ ngoài mọi box / khung · S3 % box không vết rõ · S4 tấm kiểm 50 ô
(25 Hydro + 25 LineVue; vàng đứt = khối v3 · đỏ = khối v4) → Andy chấm. Nhánh MÀU: % box deposit có vết màu.
KHE / MÉP (Andy: trọng tâm): vạch trên đường khe bị bỏ (v4) / khung · vết tối rõ sát mép mask < 0,25 sợi / khung (v3 ↔ v4) — cả 2 bộ.
CPU, 0 USD, không train.
"""
import argparse
import csv
import json
import sys
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import cv2
import numpy as np
from scipy import ndimage as ndi

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
E67 = ROOT / "experiments/ALN-EXP-067_20261110_DAC_TINH_VET_TRONG_BOX_CHUYEN_GIA"
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(E67))
import do_vet_box as D  # noqa: E402
import nen_theo_soi_v4 as V4  # noqa: E402

OUT = ROOT / "runs/ALN-EXP-068"
FIG = HERE / "figs"
TL, NOI = 0.30, 0.25


def _trong(v, b, soi, noi=NOI):
    return D.trong(v, b, soi, noi)


def viec(lop):
    """Danh sách việc = đúng tập EXP-067 (cùng seed, cùng sợi LineVue) + khung v3 tương ứng."""
    import yaml
    ds = D.hydro(lop, np.random.default_rng(D.SEED)) + D.linevue(lop)
    cf = yaml.safe_load((ROOT / "configs/stage1_nhap.yaml").read_text(encoding="utf-8"))["gop_vet_dai"]
    bang = json.loads((ROOT / cf["bang_soi"]).read_text(encoding="utf-8"))["video"]
    for k in ds:
        if k["bo"] == "LineVue":
            k["soi"] = (bang.get(k["cap"]) or {}).get("soi_px", 69.3)
    k67 = json.loads((ROOT / "runs/ALN-EXP-067" / lop.replace(" ", "_") / "ket_qua.json").read_text(encoding="utf-8"))
    v3 = {}
    for kh in k67["khung"]:
        for b in kh["box"]:
            v3[(kh["tep"], b.get("vet_box", b["vet"]))] = (kh, b)
    return ds, v3


def mot(arg):
    k, v3, lop = arg
    key0 = (k["bo"][:2] + "_" + Path(k["tep"]).stem).replace(" ", "_")
    fk = OUT / "khung" / f"{key0}__{k['vet'].replace(':', '_')}.json"
    if fk.exists():
        return json.loads(fk.read_text(encoding="utf-8"))
    if v3 is None:
        return {"loi": "khong_co_v3", "tep": k["tep"], "vet": k["vet"]}
    kh3, b3 = v3
    r = D.chuan_bi(k, None)
    if r is None:
        return {"loi": "khong_mask", "tep": k["tep"], "vet": k["vet"]}
    im, mk, soi, boxes, key = r
    H, W = mk.shape
    p = Path(kh3["anh_do"])
    if not p.exists():
        return {"loi": "khong_anh_067", "tep": k["tep"], "vet": k["vet"]}
    fpx = OUT / "px" / f"{key}.json"
    if fpx.exists():   # QĐ 227: nhiều box cùng khung (LineVue 56 box / 22 ảnh) → đo v4 MỘT lần / khung
        k4 = json.loads(fpx.read_text(encoding="utf-8"))
    else:
        try:
            k4 = V4.do(key, {"path": str(p), "box": None, "soi": soi}, mask=mk, out=OUT / "px")
        except Exception as e:  # một khung lỗi không hỏng lượt
            return {"loi": f"loi:{type(e).__name__}:{e}"[:200], "tep": k["tep"], "vet": k["vet"]}
    if not k4:
        return {"loi": "khong_khe", "tep": k["tep"], "vet": k["vet"]}
    vet = [v for v in k4["vet"] if v["ti_le_tuong_phan"] >= TL]
    if kh3.get("co_bong"):   # như EXP-067: bỏ vết chạm ranh giới bóng
        _, _, _, _, rg = D.DA.bong_anh(im, mk, soi)
        if rg is not None:
            vet = [v for v in vet if not rg[v["x"][1]:v["x"][1] + v["x"][3], v["x"][0]:v["x"][0] + v["x"][2]].any()]
    toi = [v for v in vet if v["loai"] == "toi"]
    mau = [v for v in vet if v["loai"] == "mau"]
    ngoai = [v for v in toi if not any(_trong(v, bb["box"], soi, 0.5) for bb in boxes)]
    # v3: vết tối rõ sát mép (tính lại từ px v3 EXP-067 + mask)
    dmep = ndi.distance_transform_edt(mk) / soi
    f3 = ROOT / "runs/ALN-EXP-067" / lop.replace(" ", "_") / "px" / f"{key}.json"
    mep3 = None
    if f3.exists():
        p3 = json.loads(f3.read_text(encoding="utf-8"))
        t3 = [v for v in p3["vet"] if v["loai"] == "toi" and v["ti_le_tuong_phan"] >= TL]
        mep3 = sum(float(dmep[v["x"][1]:v["x"][1] + v["x"][3], v["x"][0]:v["x"][0] + v["x"][2]].min()) < 0.25 for v in t3)
    b = next(bb for bb in boxes if bb["vet"] == k["vet"])
    x, y, w, h = b["box"]
    tv = [v for v in toi + mau if _trong(v, b["box"], soi)]
    kh = D.khoi(tv, soi, H, W, bo_vach=False)
    kt = D.khoi([v for v in tv if v["loai"] == "toi"], soi, H, W, bo_vach=False)
    o = {"bo": k["bo"], "tep": k["tep"], "cap": k["cap"], "soi": soi, "anh_do": str(p), "vet": k["vet"], "muc": b["muc"],
         "box": [round(v, 1) for v in b["box"]],
         "v3": {"vet_tren_box": b3.get("vet_tren_box", 0.0), "khoi": b3.get("khoi"), "co_vet_ro": b3["co_vet_ro"],
                "ngoai_box": kh3["vet_toi_ro_ngoai_box"], "sat_mep": mep3},
         "v4": {"vet_tren_box": round(kh["so_px"] / max(1.0, w * h), 4) if kh else 0.0,
                "vet_tren_box_toi": round(kt["so_px"] / max(1.0, w * h), 4) if kt else 0.0,
                "khoi": kh["x"] if kh else None, "co_vet_ro": kh is not None, "co_mau": any(v["loai"] == "mau" for v in tv),
                "ngoai_box": len(ngoai), "sat_mep": sum(v["mep_soi"] < 0.25 for v in toi), "vach_khe_bo": k4["vach_khe_bo"],
                "so_vet_mau_khung": k4["so_vet_mau"]}}
    fk.parent.mkdir(parents=True, exist_ok=True)
    fk.write_text(json.dumps(o, ensure_ascii=False), encoding="utf-8")
    return o


def tong(res):
    ok = [r for r in res if "loi" not in r]
    # gom vết LineVue theo frame (QĐ 227) — dùng lại do_vet_box.gom_vet_lv trên cấu trúc khung giả
    gia = [{"bo": r["bo"], "tep": r["tep"], "cap": r["cap"], "box": [{"vet": r["vet"]}]} for r in ok]
    D.gom_vet_lv(gia)
    for r, g in zip(ok, gia):
        r["vet_gop"] = g["box"][0]["vet"]
    ket = {"loi": defaultdict(int)}
    for r in res:
        if "loi" in r:
            ket["loi"][r["loi"].split(":")[0]] += 1
    for bo in ("Hydro", "LineVue"):
        L = [r for r in ok if r["bo"] == bo]
        theo = defaultdict(list)
        for r in L:
            theo[r["vet_gop"]].append(r)
        def tv(fn):
            return float(np.median([np.median([fn(r) for r in R]) for R in theo.values()])) if theo else None
        khung = {}
        for r in L:   # số theo khung (một khung có thể nhiều việc)
            khung[r["tep"]] = r
        def tk(fn):
            x = [fn(r) for r in khung.values() if fn(r) is not None]
            return float(np.median(x)) if x else None
        s = {"n_viec": len(L), "n_vet": len(theo), "n_khung": len(khung),
             "S1_v3": tv(lambda r: r["v3"]["vet_tren_box"]), "S1_v4": tv(lambda r: r["v4"]["vet_tren_box"]),
             "S1_v4_chi_toi": tv(lambda r: r["v4"]["vet_tren_box_toi"]),
             "S2_v3": tk(lambda r: r["v3"]["ngoai_box"]), "S2_v4": tk(lambda r: r["v4"]["ngoai_box"]),
             "S3_v3": round(float(np.mean([not r["v3"]["co_vet_ro"] for r in L])), 3) if L else None,
             "S3_v4": round(float(np.mean([not r["v4"]["co_vet_ro"] for r in L])), 3) if L else None,
             "box_co_vet_mau": round(float(np.mean([r["v4"]["co_mau"] for r in L])), 3) if L else None,
             "khe_vach_bo_moi_khung_v4": tk(lambda r: r["v4"]["vach_khe_bo"]),
             "sat_mep_moi_khung_v3": tk(lambda r: r["v3"]["sat_mep"]), "sat_mep_moi_khung_v4": tk(lambda r: r["v4"]["sat_mep"])}
        if s["S1_v3"] and s["S1_v4"] is not None:
            s["S1_lan"] = round(s["S1_v4"] / max(s["S1_v3"], 1e-9), 2)
        if s["S2_v3"]:
            s["S2_tang"] = round(s["S2_v4"] / s["S2_v3"] - 1, 3)
        ket[bo] = s
    h, l = ket.get("Hydro", {}), ket.get("LineVue", {})
    s1 = all(x.get("S1_lan", 0) >= 2 for x in (h, l))
    s2 = all(x.get("S2_tang", 9) <= 0.20 for x in (h, l))
    ket["ket_luan_so_bo"] = ("DÙNG v4 nếu S4 (Andy) ≥ 80 %" if s1 and s2 else
                             "MỘT PHẦN" if any(x.get("S1_lan", 0) >= 2 for x in (h, l)) else "GIỮ v3") + \
        f" — S1 ≥ 2 lần cả 2 bộ: {s1} · S2 tăng ≤ 20 % cả 2 bộ: {s2} · S4 chờ Andy chấm tấm kiểm"
    ket["loi"] = dict(ket["loi"])
    return ket, ok


def tam_kiem(ok):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    chon = []
    for bo in ("Hydro", "LineVue"):
        theo = defaultdict(list)
        for r in ok:
            if r["bo"] == bo:
                theo[r["vet_gop"]].append(r)
        L = [R[len(R) // 2] for R in theo.values()]
        L = [L[i] for i in np.linspace(0, len(L) - 1, min(25, len(L))).astype(int)] if L else []
        chon += L
    FIG.mkdir(parents=True, exist_ok=True)
    with open(FIG / "tam_kiem_50.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["o", "bo", "vet", "tep", "v3_vet_tren_box", "v4_vet_tren_box", "andy_v4_dung_cho (1/0)", "andy_v3_dung_cho (1/0)", "ghi_chu"])
        for i, r in enumerate(chon, 1):
            w.writerow([i, r["bo"], r["vet"], r["tep"], r["v3"]["vet_tren_box"], r["v4"]["vet_tren_box"], "", "", ""])
    fig, ax = plt.subplots(5, 10, figsize=(26, 15))
    for i, (a, r) in enumerate(zip(ax.ravel(), chon), 1):
        im = cv2.cvtColor(cv2.imread(r["anh_do"]), cv2.COLOR_BGR2RGB)
        s = r["soi"]
        x, y, w, h = [int(v) for v in r["box"]]
        p = int(1.5 * s)
        X0, Y0 = max(0, x - p), max(0, y - p)
        a.imshow(im[Y0:y + h + p, X0:x + w + p])
        a.add_patch(plt.Rectangle((x - X0, y - Y0), w, h, fill=False, ec="deepskyblue", lw=1.0))
        if r["v3"]["khoi"]:
            kx, ky, kw, kh = r["v3"]["khoi"]
            a.add_patch(plt.Rectangle((kx - X0, ky - Y0), kw, kh, fill=False, ec="yellow", lw=1.0, ls="--"))
        if r["v4"]["khoi"]:
            kx, ky, kw, kh = r["v4"]["khoi"]
            a.add_patch(plt.Rectangle((kx - X0, ky - Y0), kw, kh, fill=False, ec="red", lw=1.3))
        a.set_title(f"{i}. {r['bo'][:2]} {r['vet'][-10:]}{' M' if r['v4']['co_mau'] else ''}\nv3 {r['v3']['vet_tren_box']:.2f} → v4 {r['v4']['vet_tren_box']:.2f}", fontsize=7)
        a.set_xticks([]); a.set_yticks([])
    for a in ax.ravel()[len(chon):]:
        a.axis("off")
    fig.suptitle("EXP-068 TẤM KIỂM 50 ô — XANH = box người · VÀNG ĐỨT = khối v3 · ĐỎ = khối v4 (M = có vết màu). "
                 "Andy ghi SỐ Ô khối v4 SAI chỗ (tam_kiem_50.csv).", fontsize=12)
    fig.tight_layout()
    fig.savefig(FIG / "tam_kiem_50.png", dpi=72)
    plt.close(fig)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--lop", default="deposit")
    ap.add_argument("--thu", type=int, default=0)
    ap.add_argument("--tien_trinh", type=int, default=4)
    a = ap.parse_args()
    ds, v3 = viec(a.lop)
    eda = {"viec": len(ds), "Hydro_vet": len({k["vet"] for k in ds if k["bo"] == "Hydro"}),
           "Hydro_khung": len({k["tep"] for k in ds if k["bo"] == "Hydro"}), "LineVue_box": sum(k["bo"] == "LineVue" for k in ds),
           "LineVue_anh": len({k["tep"] for k in ds if k["bo"] == "LineVue"}), "co_v3": sum((k["tep"], k["vet"]) in v3 for k in ds)}
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "eda.json").write_text(json.dumps(eda, ensure_ascii=False, indent=1), encoding="utf-8")
    print("EDA", eda, flush=True)
    if a.thu:   # thử: lấy đều Hydro + LineVue
        hy = [k for k in ds if k["bo"] == "Hydro"]
        lv = [k for k in ds if k["bo"] == "LineVue"]
        ds = hy[:: max(1, len(hy) // (a.thu // 2 or 1))][: a.thu // 2] + lv[:: max(1, len(lv) // (a.thu - a.thu // 2 or 1))][: a.thu - a.thu // 2]
    args = [(k, v3.get((k["tep"], k["vet"])), a.lop) for k in ds]
    with ProcessPoolExecutor(max_workers=a.tien_trinh) as ex:
        res = list(ex.map(mot, args, chunksize=1))
    ket, ok = tong(res)
    ten = "ket_qua_thu.json" if a.thu else "ket_qua.json"
    (OUT / ten).write_text(json.dumps(ket | {"viec": res}, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    print(json.dumps(ket, ensure_ascii=False, indent=1))
    if not a.thu:
        tam_kiem(ok)


if __name__ == "__main__":
    main()
