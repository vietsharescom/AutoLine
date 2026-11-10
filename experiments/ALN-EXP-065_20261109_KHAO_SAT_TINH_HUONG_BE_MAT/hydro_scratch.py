"""ALN-EXP-065 — scratch LineVue (gộp gouge, QĐ 213) so với LONG SCRATCH HYDRO (nhãn chuyên gia, 3 cáp).

16 đặc tính (REF-018 do_vung) trên ảnh gốc; Hydro sợi 33 px (EXP-000, TẠM). Cụm Hydro = cáp × lượt (C0x_A0y) — nhiều khung
liên tiếp cùng 1 vết → KTC bootstrap theo cụm. Áp ngưỡng TẠM T2-S9 (LineVue) lên Hydro. Chỉ đo, CPU, 0 USD, không train.
"""
from __future__ import annotations

import json
import re
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

EXP = Path(__file__).resolve().parent
ROOT = EXP.parents[1]
sys.path.insert(0, str(EXP))
sys.path.insert(0, str(ROOT / "src"))
import dac_trung_scratch as DS  # noqa: E402
import nhom_andy as N  # noqa: E402
from autoline import be_rong_soi as BR  # noqa: E402

BM = N.BM
HY = ROOT / "data/raw/cableinspect_ad"
HY_SOI = 33.0
NGUONG = {"canh": (">=", 1.40), "bong_min": ("<=", 0.033)}


CUA_SO = (0.5, 1.7)   # rộng × dài (sợi) ≈ cỡ vết scratch LineVue trung vị
CHON = "chi_tiet"     # cách đặt cửa sổ theo lớp (Andy: "mỗi lớp có đặc tính riêng"):
#   chi_tiet = chỗ chi tiết mảnh mạnh nhất (scratch / welded) · sang = chỗ SÁNG nhất so nền (abrasion) · toi = chỗ TỐI nhất (deposit)


def tren_vet(g, rgb, box, soi):
    """Andy: 'đo trên vết' — cửa sổ cỡ vết trượt trong box, đặt theo CHON, đo 16 đặc tính ở đó."""
    from scipy import ndimage as ndi
    global LAST_WIN
    x, y, w, h = box
    cw, ch = max(4.0, CUA_SO[0] * soi), max(8.0, CUA_SO[1] * soi)
    if w <= cw and h <= ch:
        LAST_WIN = tuple(box)          # box nhỏ hơn cửa sổ → đo cả box
        return BM.do_vung(g, rgb, box, soi)
    H, W = g.shape
    x0, y0, x1, y1 = int(max(0, x)), int(max(0, y)), int(min(W, x + w)), int(min(H, y + h))
    c = g[y0:y1, x0:x1]
    if CHON == "chi_tiet":
        hp = np.abs(c - ndi.gaussian_filter(c, max(1.0, 0.15 * soi)))
    else:
        # lệch so nền mượt cỡ 1 sợi (bỏ độ cong): sáng → dương, tối → đổi dấu
        hp = c - ndi.gaussian_filter(c, max(2.0, 1.0 * soi))
        hp = hp if CHON == "sang" else -hp
    ww, hh = int(min(cw, x1 - x0)), int(min(ch, y1 - y0))
    S = ndi.uniform_filter(hp, size=(max(1, hh), max(1, ww)))
    yy, xx = np.unravel_index(np.argmax(S), S.shape)
    # CA-041: giữ cửa sổ NẰM TRONG box (bản đầu căn tâm → lòi ra nền / kẹp)
    bx = float(np.clip(x0 + xx - ww / 2, x0, x1 - ww))
    by = float(np.clip(y0 + yy - hh / 2, y0, y1 - hh))
    LAST_WIN = (bx, by, ww, hh)        # cửa sổ thật đã đo (để vẽ tấm kiểm)
    return BM.do_vung(g, rgb, (bx, by, ww, hh), soi)


LAST_WIN = None


def hydro(vet=False):
    out = []
    for cap in (1, 2, 3):
        d = json.loads((HY / f"cable_{cap}.json").read_text(encoding="utf-8"))
        cat = {c["id"]: c["name"] for c in d["categories"]}
        im = {i["id"]: i for i in d["images"]}
        theo = defaultdict(list)
        for a in d["annotations"]:
            if cat[a["category_id"]] == "long scratch":
                theo[a["image_id"]].append(a["bbox"])
        for iid, bs in theo.items():
            fn = im[iid]["file_name"]
            g, rgb = BM._nap(HY / fn)
            m = re.search(r"(C\d+_A\d+)", fn)
            cum = m.group(1) if m else str(Path(fn).parent)   # tên khác dạng → thư mục (cáp × lượt)
            for b in bs:
                f = tren_vet(g, rgb, tuple(b), HY_SOI) if vet else BM.do_vung(g, rgb, tuple(b), HY_SOI)
                if f:
                    out.append({"f": f, "vid": cum, "anh": fn})
    return out


def lv_tren_vet(lv, cung_co=False):
    """cung_co: thu nhỏ ảnh LineVue về đúng 33 px / sợi như Hydro (Andy: đặc tả phải phủ cả hai)."""
    from PIL import Image
    kho = N._kho()
    theo = defaultdict(list)
    for x in lv:
        p = (ROOT / "data/raw/linevue" / x["anh_goc"]) if x["nguon"].startswith("EXP-045") else (kho / x["anh_goc"])
        theo[p].append(x)
    out = []
    for p, xs in theo.items():
        im = Image.open(p).convert("RGB")
        for x in xs:
            s = float(x["soi_px_goc"])
            b = json.loads(x["box"])
            if cung_co:
                k = HY_SOI / s
                im2 = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
                rgb = np.asarray(im2)
                g = np.asarray(im2.convert("L"), np.float32)
                b, s = [v * k for v in b], HY_SOI
            else:
                rgb = np.asarray(im)
                g = np.asarray(im.convert("L"), np.float32)
            f = tren_vet(g, rgb, tuple(b), s)
            if f:
                out.append({"f": f, "vid": x["vid"]})
    return out


def main():
    vet = "--vet" in sys.argv
    dong, _ = N.khoa()
    ds = N.do(dong)
    for x in ds:
        x["vid"] = BR.khoa_video(x["anh_goc"])
    lv = [x for x in ds if x["nhom_andy"] in ("long_scratch", "gouge_nick")]
    cung = "--cung_co" in sys.argv
    if vet:
        lv = lv_tren_vet(lv, cung)
        vet = "cung_co" if cung else vet
    hy = hydro(vet)
    r = DS.so_cap(lv, hy, N.DTS)
    ket = {"so": {"linevue_scratch_gop": len(lv), "lv_video": len({x["vid"] for x in lv}),
                  "hydro_long_scratch": len(hy), "hy_cum": len({x["vid"] for x in hy}), "hy_anh": len({x["anh"] for x in hy})},
           "so_sanh": r, "ap_nguong_T2S9": {},
           # Andy: "min max" — khoảng từng bộ + khoảng GỘP phủ cả hai (đặc tả chung)
           "khoang": {d: {"linevue": BM.KS._pct([x["f"][d] for x in lv]), "hydro": BM.KS._pct([x["f"][d] for x in hy]),
                          "gop": BM.KS._pct([x["f"][d] for x in lv + hy])} for d in N.DTS}}
    for d, (op, t) in NGUONG.items():
        f = (lambda v: v >= t) if op == ">=" else (lambda v: v <= t)
        ket["ap_nguong_T2S9"][f"{d} {op} {t}"] = {"linevue": round(float(np.mean([f(x["f"][d]) for x in lv])), 3),
                                                  "hydro": round(float(np.mean([f(x["f"][d]) for x in hy])), 3)}
    both = lambda x: x["f"]["canh"] >= 1.3 and x["f"]["bong_min"] <= 0.05  # noqa: E731
    ket["ap_nguong_T2S9"]["canh >= 1.3 VA bong_min <= 0.05"] = {"linevue": round(float(np.mean([both(x) for x in lv])), 3),
                                                                 "hydro": round(float(np.mean([both(x) for x in hy])), 3)}
    (ROOT / ("runs/ALN-EXP-065/hydro_scratch" + ({True: "_tren_vet", "cung_co": "_tren_vet_cung_co"}.get(vet, "")) + ".json")).write_text(json.dumps(ket, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(ket["so"], ensure_ascii=False))
    for d in N.DTS:
        z = r[d]
        print(f"  {d:13s} LV {z['tv_scratch']:8.3f}  HY {z['tv_kia']:8.3f} | AUC {z['auc']} {z['ktc']} {z['ket_luan']}")
    print(json.dumps(ket["ap_nguong_T2S9"], ensure_ascii=False))
    _ve(lv, hy, r, vet)


def _ve(lv, hy, r, vet):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, axs = plt.subplots(2, 8, figsize=(22, 7))
    for ax, d in zip(axs.ravel(), N.DTS):
        ax.boxplot([[x["f"][d] for x in lv], [x["f"][d] for x in hy]], showfliers=False)
        ax.set_xticks([1, 2], ["LineVue", "Hydro"], fontsize=8)
        z = r[d]
        ax.set_title(d + "\nAUC " + str(z["auc"]) + (" KHÁC" if z["ket_luan"] == "TACH" else (" hơi khác" if z["ket_luan"] == "MOT PHAN" else " giống")), fontsize=8,
                     color="red" if z["ket_luan"] == "TACH" else ("orange" if z["ket_luan"] == "MOT PHAN" else "green"))
        if d in NGUONG:
            ax.axhline(NGUONG[d][1], color="purple", ls="--", lw=1)
    fig.suptitle(({True: "ĐO TRÊN VẾT (cửa sổ 0,5 × 1,7 sợi) · ", "cung_co": "TRÊN VẾT + CÙNG CỠ 33 px/sợi · "}.get(vet, "ĐO CẢ BOX · ")) + f"Scratch LineVue gộp gouge (n={len(lv)}) vs long scratch Hydro chuyên gia (n={len(hy)}) — xanh = giống · cam = hơi khác · đỏ = khác · tím đứt = ngưỡng T2-S9", fontsize=10)
    fig.tight_layout()
    fig.savefig(EXP / "figs" / ("scratch_lv_vs_hydro" + ({True: "_tren_vet", "cung_co": "_tren_vet_cung_co"}.get(vet, "")) + ".png"), dpi=100)


if __name__ == "__main__":
    main()
