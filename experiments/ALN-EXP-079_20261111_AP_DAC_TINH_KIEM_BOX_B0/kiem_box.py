"""ALN-EXP-079 (QĐ 237 — chạy thử trước, kế hoạch sau): áp BẢNG ĐẶC TÍNH KỸ THUẬT lên đầu ra B0 → có giúp pipeline không.

    python scripts/run_exp.py ALN-EXP-079 -- python experiments/ALN-EXP-079_20261111_AP_DAC_TINH_KIEM_BOX_B0/kiem_box.py

Đầu ra B0 có sẵn (pilot OOF 2 seed · Q4 3 seed, như EXP-062 / 078), cùng cách chấm gv.danh_gia (IoU 0,3, R tâm, thao tác / ảnh).
Mỗi box cuối B0 qua các KIỂM (box có cả GPT + RF làm cha → miễn kiểm, giữ đầu — EXP-078: P 0,50–0,65):
  K1 mép   — tâm box cách mép mask dải cáp ≤ 0,5 sợi                                         (luật chỗ rơi EXP-078)
  K2 vạch  — cạnh ngắn ≤ 0,35 sợi và dài / ngắn ≥ 4 (khe sợi / vệt mảnh)                    (EXP-078)
  K3 chấm  — diện tích box ≤ 0,36 sợi²                                                       (EXP-078 · chấm nền EXP-077)
  K4 không vết rõ — trong box ∩ dải cáp KHÔNG có thành phần liền ≥ π(0,15 sợi)² px lệch ≥ 30 % so trung vị vành 0,5 sợi
                    (T2-S15 ngưỡng thấy rõ 0,30 · cỡ = chấm nền T2-S0 / EXP-077)
  K6 vùng dày đặc — ≥ 3 box cuối gần nhau (khe ≤ 0,5 sợi cả 2 trục) → thay bằng 1 box bao      (T2-G4 · QĐ 164)
Box bị cờ = "người bỏ qua" (không xoá thật — chỉ để đo). Bóng (T1-15) chưa áp: hàm hiện chỉ cho ranh giới bóng, chưa khoá.
Ngưỡng = số đã có trong bảng tiêu chuẩn, KHÔNG dò trên dữ liệu này. CPU, 0 USD, không GPT / train / E3.
Ra runs/ALN-EXP-079/ket_qua.json · ket_qua.json (gọn) · figs/*.png.
"""
import importlib.util
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

import cv2
import numpy as np
from scipy import ndimage as ndi

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
OUT = ROOT / "runs" / "ALN-EXP-079"
TL, MEP, VACH_N, VACH_TL, CHAM, KHE_VUNG = 0.30, 0.5, 0.35, 4.0, 0.36, 0.5
BIEN = {"B0": (), "K1": ("K1",), "K2": ("K2",), "K3": ("K3",), "K4": ("K4",), "K1-4": ("K1", "K2", "K3", "K4"),
        "K6": ("K6",), "K1-4+K6": ("K1", "K2", "K3", "K4", "K6")}


def _mod(glob, ten):
    sp = importlib.util.spec_from_file_location(ten, next((ROOT / "experiments").glob(glob)))
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


def co_vet_ro(g, mk, b, soi):
    """K4: có thành phần liền ≥ π(0,15 sợi)² px lệch ≥ 30 % so trung vị vành trong box ∩ mask không."""
    H, W = g.shape
    x, y, w, h = [int(round(v)) for v in b]
    p = int(0.5 * soi)
    X0, Y0, X1, Y1 = max(0, x - p), max(0, y - p), min(W, x + w + p), min(H, y + h + p)
    c = g[Y0:Y1, X0:X1]
    inb = np.zeros(c.shape, bool)
    inb[max(0, y - Y0):max(0, y - Y0) + h, max(0, x - X0):max(0, x - X0) + w] = True
    mc = mk[Y0:Y1, X0:X1] if mk is not None else np.ones(c.shape, bool)
    vanh = (~inb) & mc
    if vanh.sum() < 30 or (inb & mc).sum() < 10:
        return True                       # không đo được → không cờ
    med = float(np.median(c[vanh]))
    lech = (np.abs(c - med) / max(med, 1.0) >= TL) & inb & mc
    lab, n = ndi.label(lech)
    if not n:
        return False
    return bool(np.bincount(lab.ravel())[1:].max() >= np.pi * (0.15 * soi) ** 2)


def gop_vung(boxes, khe):
    """K6: cụm ≥ 3 box (khe ≤ khe px cả 2 trục) → 1 box bao; còn lại giữ."""
    n = len(boxes)
    cha = list(range(n))

    def f(i):
        while cha[i] != i:
            cha[i] = cha[cha[i]]
            i = cha[i]
        return i
    for i in range(n):
        for j in range(i + 1, n):
            a, b = boxes[i], boxes[j]
            gx = max(0, max(a[0], b[0]) - min(a[0] + a[2], b[0] + b[2]))
            gy = max(0, max(a[1], b[1]) - min(a[1] + a[3], b[1] + b[3]))
            if gx <= khe and gy <= khe:
                cha[f(i)] = f(j)
    nhom = defaultdict(list)
    for i in range(n):
        nhom[f(i)].append(i)
    out = []
    for L in nhom.values():
        if len(L) >= 3:
            xs = [boxes[i][0] for i in L] + [boxes[i][0] + boxes[i][2] for i in L]
            ys = [boxes[i][1] for i in L] + [boxes[i][1] + boxes[i][3] for i in L]
            out.append((min(xs), min(ys), max(xs) - min(xs), max(ys) - min(ys)))
        else:
            out += [boxes[i] for i in L]
    return out


def main():
    G6 = _mod("ALN-EXP-046_*/g.py", "g046")
    NA = _mod("ALN-EXP-065_*/nhom_andy.py", "nhom_andy")
    cf, cf_sha = G6._cau_hinh()
    T, gv = G6._tp()
    bang = G6._bang_soi(cf)
    rcf = {"gate": cf["rf"]["gate"], "iom": cf["rf"]["iom"], "top_k": cf["rf"]["top_k"]}
    ket = {"cau_hinh_sha": cf_sha, "nguong": {"TL": TL, "MEP": MEP, "VACH_N": VACH_N, "VACH_TL": VACH_TL, "CHAM": CHAM, "KHE_VUNG": KHE_VUNG}, "tap": {}}
    mau_hinh = {}
    for tap in ("pilot", "q4"):
        anh, refs, bd, G, raw, mdir, seeds, no = G6.nap_tap(tap)
        if tap == "pilot":
            ds, ref, crops, _, _ = T.nap_pilot()
        else:
            ds, ref = T.nap_q4()
            crops = {r["ma"]: r["crop_xyxy"] for r in T._r(T.Q4 / "dai_cap" / "dai_cap.json")["anh"]}
        masks = {a["ma"]: G6._mask_gian(mdir / f"{a['ma']}.png", cf["loc_dai_cap_k_px"]) for a in anh}
        khe = {a["ma"]: G6._khe(a, cf, bang, mdir)[0] for a in anh}
        anh_g, mk_raw, dmep, soi = {}, {}, {}, {}
        for a in anh:
            m = a["ma"]
            p = ROOT / "data/raw/linevue" / a["path"]
            if not p.exists():
                p = Path(NA._kho()) / a["path"]
            anh_g[m] = cv2.cvtColor(cv2.imread(str(p)), cv2.COLOR_BGR2GRAY).astype(np.float32)
            q = mdir / f"{m}.png"
            mk = (cv2.imread(str(q), cv2.IMREAD_GRAYSCALE) > 0) if q.exists() else None
            mk_raw[m] = mk
            dmep[m] = ndi.distance_transform_edt(mk) if mk is not None else None
            soi[m] = (khe[m] / cf["gop_vet_dai"]["khe_soi"]) if khe[m] else 69.3
        theo = defaultdict(list)
        dem_co = defaultdict(Counter)
        for s in seeds:
            R = raw(s)
            U = {k: {} for k in BIEN}
            for a in anh:
                m = a["ma"]
                gp = [{"id": f"G{i}", "box": list(b)} for i, b in enumerate(G.get(m, []))]
                rf = [{"id": f"R{i}", "box": list(b["box"]), "score": b["score"]} for i, b in enumerate(R.get(m, []))]
                t = G6.truy_vet_anh(gp, rf, rcf, mask=masks[m], khe_px=khe[m], u2="iomin")
                so = soi[m]
                ban = []
                for q in t["final"]:
                    b = tuple(q["final_xywh"])
                    hai = any(c.startswith("G") for c in q["merge_parent_ids"]) and any(c.startswith("R") for c in q["merge_parent_ids"])
                    co = set()
                    if not hai:
                        cx, cy = int(round(b[0] + b[2] / 2)), int(round(b[1] + b[3] / 2))
                        if dmep[m] is not None and (not (0 <= cy < dmep[m].shape[0] and 0 <= cx < dmep[m].shape[1]) or dmep[m][cy, cx] <= MEP * so):
                            co.add("K1")
                        ngan, dai = min(b[2], b[3]), max(b[2], b[3])
                        if ngan <= VACH_N * so and dai / max(ngan, 1e-6) >= VACH_TL:
                            co.add("K2")
                        if b[2] * b[3] <= CHAM * so ** 2:
                            co.add("K3")
                        if not co_vet_ro(anh_g[m], mk_raw[m], b, so):
                            co.add("K4")
                    ban.append((b, co, hai))
                    for k in co:
                        dem_co[s][k] += 1
                    dem_co[s]["box"] += 1
                    if hai:
                        dem_co[s]["mien_gpt_rf"] += 1
                for ten, ks in BIEN.items():
                    giu = [b for b, co, _ in ban if not (co & set(k for k in ks if k != "K6"))]
                    if "K6" in ks and khe[m]:
                        giu = gop_vung(giu, KHE_VUNG * so)
                    U[ten][m] = giu
                if s == seeds[0]:
                    mau_hinh[(tap, m)] = (a["path"], [(b, sorted(co), hai) for b, co, hai in ban], refs[m])
            for ten in BIEN:
                d = gv.danh_gia(T, ds, ref, crops, U[ten])
                F1 = 2 * d["P03"] * d["R03"] / max(d["P03"] + d["R03"], 1e-9)
                theo[ten].append({"seed": s, "P03": d["P03"], "R03": d["R03"], "F1": round(F1, 4), "R_tam": d["R_tam"], "box_anh": d["box_anh"],
                                  "thao_tac_anh": d["thao_tac_anh"], "xoa_anh": d["xoa_anh"], "ve_them_anh": d["ve_them_anh"], "keo_anh": d.get("keo_anh")})
        tb = {ten: {k: round(float(np.mean([r[k] for r in L if r.get(k) is not None])), 4) for k in L[0] if k != "seed"} for ten, L in theo.items()}
        b0 = tb["B0"]
        for ten in tb:
            tb[ten]["dR_tam"] = round(tb[ten]["R_tam"] - b0["R_tam"], 4)
            tb[ten]["dThao_tac"] = round(tb[ten]["thao_tac_anh"] - b0["thao_tac_anh"], 4)
        co_tb = {k: round(float(np.mean([c.get(k, 0) for c in dem_co.values()])), 1) for k in set().union(*dem_co.values())}
        ket["tap"][tap] = {"so_anh": len(anh), "seeds": list(seeds), "trung_binh": tb, "so_box_bi_co": co_tb, "theo_seed": theo}
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "ket_qua.json").write_text(json.dumps(ket, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    gon = {k: v for k, v in ket.items() if k != "tap"} | {"tap": {t: {x: y for x, y in v.items() if x != "theo_seed"} for t, v in ket["tap"].items()}}
    (HERE / "ket_qua.json").write_text(json.dumps(gon, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    for t, v in ket["tap"].items():
        print("==", t, "box bị cờ:", v["so_box_bi_co"])
        for ten, x in v["trung_binh"].items():
            print(f"  {ten:9s} P {x['P03']:.3f} R {x['R03']:.3f} F1 {x['F1']:.3f} Rtâm {x['R_tam']:.3f} ({x['dR_tam']:+.3f}) box/ảnh {x['box_anh']:.2f} thao tác {x['thao_tac_anh']:.2f} ({x['dThao_tac']:+.2f})")
    ve(ket, mau_hinh, NA)


def ve(ket, mau_hinh, NA):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    (HERE / "figs").mkdir(exist_ok=True)
    f, ax = plt.subplots(1, 3, figsize=(20, 5.5))
    ten = list(BIEN)
    for a, (chi, nhan) in zip(ax, (("P03", "Precision @0,3"), ("F1", "F1 @0,3"), ("thao_tac_anh", "Thao tác người / ảnh"))):
        x = np.arange(len(ten))
        for k, (t, c) in enumerate((("pilot", "tab:blue"), ("q4", "tab:orange"))):
            a.bar(x + (k - 0.5) * 0.38, [ket["tap"][t]["trung_binh"][n][chi] for n in ten], 0.38, color=c, label=t)
        a.set_xticks(x)
        a.set_xticklabels(ten, rotation=30, fontsize=9)
        a.set_title(nhan)
        a.legend(fontsize=8)
    f.suptitle("EXP-079 — B0 so B0 + kiểm theo bảng đặc tính (K1 mép · K2 vạch · K3 chấm · K4 không vết rõ ≥ 0,30 · K6 gộp vùng dày đặc)", fontsize=12)
    f.tight_layout()
    f.savefig(HERE / "figs" / "so_sanh.png", dpi=75)
    plt.close(f)
    # 6 ảnh: box giữ / box bị cờ + lý do
    chon = [k for k in mau_hinh if k[0] == "pilot"][:3] + [k for k in mau_hinh if k[0] == "q4"][:3]
    f, ax = plt.subplots(2, 3, figsize=(21, 13))
    for a, k in zip(ax.ravel(), chon):
        path, ban, refs = mau_hinh[k]
        p = ROOT / "data/raw/linevue" / path
        if not p.exists():
            p = Path(NA._kho()) / path
        a.imshow(cv2.cvtColor(cv2.imread(str(p)), cv2.COLOR_BGR2RGB))
        for r in refs:
            bx, by, bw, bh = r["box"]
            a.add_patch(plt.Rectangle((bx, by), bw, bh, fill=False, ec="lime", lw=2.2))
        for b, co, hai in ban:
            c = "deepskyblue" if not co else "red"
            a.add_patch(plt.Rectangle((b[0], b[1]), b[2], b[3], fill=False, ec=c, lw=1.6, ls="-" if not co else "--"))
            if co:
                a.text(b[0], b[1] - 4, ",".join(co), color="red", fontsize=8, weight="bold")
        a.set_title(f"{k[0]} {k[1]} · máy {len(ban)} box · bị cờ {sum(1 for _, co, _ in ban if co)}", fontsize=11)
        a.axis("off")
    f.suptitle("EXP-079 — xanh lá = người vẽ · xanh dương = box máy GIỮ · đỏ đứt = box máy BỊ CỜ (chữ = kiểm nào: K1 mép · K2 vạch · K3 chấm · K4 không vết rõ)", fontsize=12)
    f.tight_layout()
    f.savefig(HERE / "figs" / "anh_kiem.png", dpi=60)
    plt.close(f)


if __name__ == "__main__":
    main()
