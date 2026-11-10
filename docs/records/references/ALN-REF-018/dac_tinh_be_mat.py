"""ALN-REF-018 §1.6 — ĐẶC TÍNH BỀ MẶT đo được (Andy phiên 32: "abrasion đã định nghĩa chưa? … vùng thô ráp … bóng mờ nhô lên
… bề mặt xù xì … vết dơ bụi nhầm với cặn đen deposit"). CHỈ ĐO — CPU, 0 USD, không đổi vận hành, không train.

Vùng có lớp: box GPT LineVue đã được Andy đặt lớp từng ô (RPT-030 `danh_dau_andy_v3_20261107.csv`).
Nền so sánh: cửa sổ trong dải cáp 25 ảnh pilot (EXP-019 dai_cap), KHÔNG chạm box nhãn pilot (QĐ 138) — nền có thể còn
vết chưa vẽ (pilot thiếu 12–13 vết) → "nền" = bề mặt bình thường gần đúng, chứa cả bụi / thô / bóng tự nhiên.
Mọi đặc tính tính TƯƠNG ĐỐI với vành 0,5 sợi quanh box (khử khác biệt ánh sáng giữa video) và theo đơn vị sợi.

    python docs/records/references/ALN-REF-018/dac_tinh_be_mat.py → dac_tinh_be_mat.json + hinh/be_mat_*.png
"""
import csv
import json
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage as ndi

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import dac_tinh_tat_ca as DT  # noqa: E402
import khao_sat_toan_bo as KS  # noqa: E402
import tach_crushed_scratch as TC  # noqa: E402

ROOT = KS.ROOT
RPT030 = ROOT / "docs/records/reports/ALN-RPT-030_20261106_BANG_QUAN_SAT_TEN_GPT"
SOI_MAC_DINH = 69.3     # như EXP-045 f1.py khi video chưa có trong bảng sợi
RNG = np.random.default_rng(20261109)

MOI = {   # mã: (tên, đơn vị, phát hiện cái gì)
    "do_nham": ("Độ nhám (năng lượng chi tiết nhỏ < 0,15 sợi) trong / vành", "lần", "thô ráp / xù xì"),
    "mat_do_cham": ("Mật độ chấm tối nhỏ (≤ 0,15 sợi)", "chấm / sợi²", "bụi / chấm đen / mốc"),
    "khoi_toi": ("Khối tối liền lớn nhất / diện tích box", "0–1", "deposit (một khối) vs bụi (rời rạc)"),
    "bong_min": ("Tỉ lệ điểm sáng MÀ mịn (sáng > p75 vành, gradient < trung vị vành)", "0–1", "mài bóng / abrasion"),
    "sang_deu": ("Độ lệch sáng trong / vành", "lần", "mảng phẳng đều (abrasion) vs lốm đốm"),
    "bao_hoa": ("Độ bão hoà màu trong − vành", "0–255", "biến màu / gỉ / cặn có màu"),
    "do_do": ("Độ đỏ (R − G) trong − vành", "0–255", "gỉ hồng / discoloration"),
}
CU = ["rong_soi", "dai_soi", "dai_tren_rong", "chenh_sang", "do_toi_lom", "do_sang_noi", "coh", "tuong_phan", "canh"]
CAP = [("abrasion", "nen"), ("abrasion", "long scratch"), ("abrasion", "deposit"), ("deposit", "nen"),
       ("deposit", "welded strand"), ("deposit", "long scratch"), ("long scratch", "nen"), ("gouge-nick", "long scratch"),
       ("abrasion", "khong loi"), ("deposit", "khong loi")]


def do_moi(g, rgb, box, soi):
    x, y, w, h = box
    H, W = g.shape
    p = 0.5 * soi
    X0, Y0, X1, Y1 = int(max(0, x - p)), int(max(0, y - p)), int(min(W, x + w + p)), int(min(H, y + h + p))
    c = g[Y0:Y1, X0:X1]
    m = np.zeros(c.shape, bool)
    m[int(y - Y0):int(y - Y0 + h), int(x - X0):int(x - X0 + w)] = True
    if m.sum() < 30 or (~m).sum() < 30:
        return None
    hp = c - ndi.gaussian_filter(c, max(1.0, 0.15 * soi))
    gm = ndi.gaussian_filter(np.hypot(ndi.sobel(c, 1), ndi.sobel(c, 0)), 1.0)
    va = c[~m]
    med = float(np.median(va))
    mad = 1.4826 * float(np.median(np.abs(va - med))) + 1e-6
    toi = m & (c < med - 2.5 * mad)
    lab, n = ndi.label(toi)
    dt = np.bincount(lab.ravel())[1:] if n else np.array([])
    nho = (np.pi * (0.15 * soi) ** 2)
    so_cham = int(((dt >= 4) & (dt <= nho)).sum())
    dien_soi2 = m.sum() / soi ** 2
    sang = m & (c > np.percentile(va, 75)) & (gm < np.median(gm[~m]))
    r = rgb[Y0:Y1, X0:X1].astype(np.float32)
    mx, mn = r.max(2), r.min(2)
    s = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1e-6) * 255, 0)
    rg = r[..., 0] - r[..., 1]
    return {"do_nham": float(hp[m].std() / (hp[~m].std() + 1e-6)),
            "mat_do_cham": so_cham / max(dien_soi2, 1e-6),
            "khoi_toi": float(dt.max() / m.sum()) if n else 0.0,
            "bong_min": float(sang.sum() / m.sum()),
            "sang_deu": float(c[m].std() / (va.std() + 1e-6)),
            "bao_hoa": float(s[m].mean() - s[~m].mean()),
            "do_do": float(rg[m].mean() - rg[~m].mean())}


def do_vung(g, rgb, box, soi):
    f = DT.do_box(g, box, soi)
    n = do_moi(g, rgb, box, soi)
    if f is None or n is None:
        return None
    return {k: f[k] for k in CU} | n


def _soi():
    import yaml
    from autoline import be_rong_soi as BR
    cf = yaml.safe_load((ROOT / "configs/stage1_nhap.yaml").read_text(encoding="utf-8"))["gop_vet_dai"]
    bang = {k: v["soi_px"] for k, v in KS._r(cf["bang_soi"])["video"].items()}
    return lambda path: bang.get(BR.khoa_video(path))


def _nap(tep):
    im = Image.open(tep).convert("RGB")
    rgb = np.asarray(im)
    return np.asarray(im.convert("L"), np.float32), rgb


def gom_lop(soi_f):
    """Box GPT LineVue + lớp Andy v3 (theo ID)."""
    import importlib.util
    sp = importlib.util.spec_from_file_location("hinh_ten", ROOT / "experiments/ALN-EXP-039_20261106_GPT_GOI_TEN_HYDRO/hinh_ten.py")
    HT = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(HT)
    with open(RPT030 / "danh_dau_andy_v3_20261107.csv", encoding="utf-8-sig") as f:
        lop = {r["ID"]: r["lop_andy"] for r in csv.DictReader(f) if r["bo"] == "LineVue"}
    out, mau, thieu_soi = defaultdict(list), defaultdict(list), 0
    theo_tep = defaultdict(list)
    for b in HT.nap_lv():
        if b["id"] in lop:
            theo_tep[b["tep"]].append(b)
    for tep, bs in theo_tep.items():
        g, rgb = _nap(tep)
        kho = Path(HT.KS.KHO)
        s = soi_f(str(Path(tep).relative_to(kho)).replace("\\", "/")) if Path(tep).is_relative_to(kho) else None
        if not s:
            thieu_soi += 1
            s = SOI_MAC_DINH
        for b in bs:
            ten = _ten(lop[b["id"]])
            f = do_vung(g, rgb, (b["x"], b["y"], b["w"], b["h"]), s)
            if f:
                out[ten].append(f | {"id": b["id"]})
                mau[ten].append((tep, (b["x"], b["y"], b["w"], b["h"]), f))
    return out, mau, thieu_soi


def _ten(l):
    l = l.lower()
    if l.startswith("abrasion"):
        return "abrasion"
    if l.startswith("khác"):
        return "khac (corrosion / boc lop)"
    if l.startswith("không"):
        return "khong loi"
    return l


def gom_nen(soi_f, so_moi_anh=10):
    """Cửa sổ nền trong dải cáp pilot, cỡ ≈ abrasion trung vị (1,2 × 5 sợi), không chạm box nhãn pilot."""
    nhan = KS._r("runs/ALN-176/cvat/pilot_t11_khoa_20261105_qd138.json")["anh"]
    ds = {a["ma"]: a["path"] for a in KS._r("runs/ALN-044/pilot/danh_sach.json")["anh"]}
    dc = {a["ma"]: a for a in KS._r("runs/ALN-EXP-019/dai_cap/dai_cap.json")["anh"]}
    out, mau = [], []
    for ma, path in ds.items():
        s = soi_f(path) or SOI_MAC_DINH
        g, rgb = _nap(ROOT / "data/raw/linevue" / path)
        H, W = g.shape
        x0, _, x1, _ = json.loads(dc[ma]["crop_xyxy"]) if isinstance(dc[ma]["crop_xyxy"], str) else dc[ma]["crop_xyxy"]
        bw, bh = 1.2 * s, 5 * s
        cx0, cx1 = x0 + 0.2 * (x1 - x0), x1 - 0.2 * (x1 - x0) - bw
        gt = [b["bbox"] for b in (nhan.get(ma) or {}).get("box", [])]
        dat = 0
        for _ in range(200):
            if dat >= so_moi_anh or cx1 <= cx0:
                break
            x, y = RNG.uniform(cx0, cx1), RNG.uniform(s, H - bh - s)
            if any(x < gx + gw + s and x + bw > gx - s and y < gy + gh + s and y + bh > gy - s for gx, gy, gw, gh in gt):
                continue
            f = do_vung(g, rgb, (x, y, bw, bh), s)
            if f:
                out.append(f | {"id": f"{ma}-nen{dat}"})
                mau.append((str(ROOT / "data/raw/linevue" / path), (x, y, bw, bh), f))
                dat += 1
    return out, mau


def tom(L):
    dts = CU + list(MOI)
    ket = {"theo_lop": {}, "cap": {}}
    for l, ds in L.items():
        ket["theo_lop"][l] = {"so_vung": len(ds)} | {d: KS._pct([x[d] for x in ds]) for d in dts}
    for a, b in CAP:
        if a not in L or b not in L:
            continue
        hang = []
        for d in dts:
            if "nen" in (a, b) and d in ("rong_soi", "dai_soi", "dai_tren_rong"):
                continue   # cửa sổ nền cỡ cố định → so hình học với nền là giả
            u = TC.auc([x[d] for x in L[a]], [x[d] for x in L[b]])
            hang.append((round(max(u, 1 - u), 3), d, "cao hơn" if u >= 0.5 else "thấp hơn"))
        hang.sort(reverse=True)
        ket["cap"][f"{a} | {b}"] = {"n": [len(L[a]), len(L[b])], "tach_tot_nhat": [{"dac_tinh": d, "do_tach": t, "chieu": f"{a} {c}"} for t, d, c in hang[:4]]}
    return ket


def ve(L, mau):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    thu_tu = [l for l in ("nen", "abrasion", "deposit", "long scratch", "gouge-nick", "welded strand", "khong loi", "khac (corrosion / boc lop)") if l in L]
    fig, ax = plt.subplots(2, 4, figsize=(18, 8))
    for a, d in zip(ax.ravel(), ["do_nham", "mat_do_cham", "khoi_toi", "bong_min", "sang_deu", "bao_hoa", "chenh_sang", "coh"]):
        a.boxplot([[x[d] for x in L[l]] for l in thu_tu], showfliers=False)
        a.set_xticks(range(1, len(thu_tu) + 1), [f"{l[:12]}\n(n={len(L[l])})" for l in thu_tu], fontsize=7, rotation=30)
        a.set_title((MOI.get(d) or DT.DAC_TINH.get(d))[0][:48], fontsize=8)
    fig.suptitle("ALN-REF-018 §1.6 — đặc tính bề mặt LineVue theo lớp Andy (RPT-030 v3) so với nền pilot", fontsize=11)
    fig.tight_layout()
    fig.savefig(HERE / "hinh" / "be_mat_hop_so_sanh.png", dpi=110)
    plt.close(fig)
    # tấm mẫu: mỗi lớp 6 vùng (3 điển hình theo đặc tính tách tốt nhất + 3 ngẫu nhiên)
    lop_ve = [l for l in ("nen", "abrasion", "deposit", "khac (corrosion / boc lop)", "khong loi") if l in mau]
    fig, ax = plt.subplots(len(lop_ve), 6, figsize=(15, 3.2 * len(lop_ve)))
    for i, l in enumerate(lop_ve):
        ds = mau[l]
        chon = [ds[j] for j in RNG.choice(len(ds), min(6, len(ds)), replace=False)]
        for j in range(6):
            a = ax[i, j]
            a.axis("off")
            if j >= len(chon):
                continue
            tep, (x, y, w, h), f = chon[j]
            im = Image.open(tep).convert("RGB")
            p = max(w, h) * 0.35 + 20
            cr = im.crop((int(max(0, x - p)), int(max(0, y - p)), int(min(im.width, x + w + p)), int(min(im.height, y + h + p))))
            a.imshow(cr)
            a.add_patch(matplotlib.patches.Rectangle((x - max(0, x - p), y - max(0, y - p)), w, h, fill=False, ec="yellow", lw=1.2))
            a.set_title(f"{l[:10]} · nhám {f['do_nham']:.2f} · chấm {f['mat_do_cham']:.1f}\nkhối {f['khoi_toi']:.2f} · bóng {f['bong_min']:.2f} · bão hoà {f['bao_hoa']:.0f}", fontsize=7)
    fig.tight_layout()
    fig.savefig(HERE / "hinh" / "be_mat_mau_theo_lop.png", dpi=100)
    plt.close(fig)


def main():
    soi_f = _soi()
    L, mau, thieu = gom_lop(soi_f)
    nen, mau_nen = gom_nen(soi_f)
    L["nen"], mau["nen"] = nen, mau_nen
    ket = {"nguon": {"vung_co_lop": "RPT-030 danh_dau_andy_v3_20261107.csv (box GPT, lớp Andy)", "nen": "25 ảnh pilot, dải cáp EXP-019, ngoài box pilot QĐ 138",
                     "anh_khong_co_bang_soi": thieu, "soi_mac_dinh": SOI_MAC_DINH},
           "dac_tinh_moi": {k: {"ten": t, "don_vi": u, "phat_hien": p} for k, (t, u, p) in MOI.items()},
           "ghi_chu": "độ tách 0,5 = không phân biệt · 1 = tách hết (AUC một cặp). n < 10 chỉ tham khảo. Box GPT lỏng (ôm cả nền) → đặc tính bị pha loãng.",
           } | tom(L)
    (HERE / "dac_tinh_be_mat.json").write_text(json.dumps(ket, ensure_ascii=False, indent=1), encoding="utf-8")
    ve(L, mau)
    print("số vùng:", {l: len(v) for l, v in L.items()}, "· ảnh không có bảng sợi:", thieu)
    for c, v in ket["cap"].items():
        print(f"{c:42s} n={v['n']} · " + " · ".join(f"{x['dac_tinh']} {x['do_tach']} ({x['chieu']})" for x in v["tach_tot_nhat"][:3]))


if __name__ == "__main__":
    main()
