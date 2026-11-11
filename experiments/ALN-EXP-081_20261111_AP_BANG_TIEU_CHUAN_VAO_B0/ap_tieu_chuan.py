"""ALN-EXP-081 (QĐ 239, Andy "viết ngay làm cho tôi thấy ngay"): áp bảng đặc tính kỹ thuật vào đầu ra B0.

Gỡ lỗi nào trên B0: (1) công GÁN LỚP (L01: 5,8 thao tác / ảnh — lớn nhất), (2) box rác cần người xem, (3) vết dày đặc vỡ mảnh.
Mỗi luật = 1 mã dòng trong `configs/tieu_chuan_ky_thuat.yaml`; số được KIỂM có trong chữ của dòng đó (lệch → DỪNG).
Hành động đúng như bảng ghi: GỢI Ý LỚP · CỜ · GOM VÙNG CÙNG LỚP. KHÔNG xoá box.
Thứ tự áp các dòng (cây quyết định bên dưới) là Claude sắp — ghi rõ trong README §2.
Bộ: pilot T11 OOF (2 seed) · L01 (GPT + RF) · E2 (chỉ RF). Không E3. 0 USD.
"""
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
import yaml
from scipy import ndimage as ndi

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
E079 = next((ROOT / "experiments").glob("ALN-EXP-079_*"))
sys.path.insert(0, str(E079))
sys.path.insert(0, str(ROOT / "src"))
import kiem_box as K1  # noqa: E402
import kiem_box_v3 as V3  # noqa: E402

RUNS = ROOT / "runs/ALN-EXP-081"
YAML = ROOT / "configs/tieu_chuan_ky_thuat.yaml"

# ---- luật: (mã dòng, số, chuỗi phải có trong dòng YAML) — đọc bảng theo mã dòng, không tự đặt số
LUAT = {
    "SCR_NGANG": ("T2-01", 0.25, "ngang ≥ 0,25"),
    "SCR_DAI": ("T2-01", 1.0, "dài ≥ 1 sợi"),
    "DAI_RONG": ("T2-G12", 3.5, "dài/rộng < 3,5"),
    "CRU_DAI": ("T2-G12", 1.5, "dài ≤ 1,5 sợi"),
    "DEP_NGANG": ("T2-03", 0.35, "ngang ≥ 0,35 sợi"),
    "DEP_DT": ("T2-S16", 0.014, "≥ 0,014 sợi²"),
    "LAP_LO": ("T2-S16", 0.01, "0,01–0,03 sợi²"),
    "LAP_HI": ("T2-S16", 0.03, "0,01–0,03 sợi²"),
    "DEP_DL": ("T2-S16", -35, "ΔL* ≤ −35"),
    "DEP_C": ("T2-S16", 6, "C* ≤ 6"),
    "MOC_C": ("T2-S16", 10, "C* ≥ 10"),
    "RO": ("T2-S15", 0.30, "≥ 0,30"),
    "RO_DAI": ("T2-S15", 0.15, "dài ≥ 0,15 sợi"),
    "VUNG_N": ("T2-G4", 3, "≥ 3 vết CÙNG lớp"),
    "VUNG_KHE": ("T2-G4", 0.5, "khe ≤ 0,5 sợi"),
}


def kiem_bang():
    d = {r["id"]: r for r in yaml.safe_load(YAML.read_text(encoding="utf-8"))["dong"]}
    loi = []
    for k, (ma, _, chu) in LUAT.items():
        r = d.get(ma)
        txt = " ".join(str(r.get(x, "")) for x in ("ten", "thong_so", "nguong")) if r else ""
        if chu not in txt:
            loi.append(f"{k}: '{chu}' không có trong {ma}")
    if loi:
        raise SystemExit("DỪNG — bảng tiêu chuẩn lệch luật:\n" + "\n".join(loi))
    return {k: v[1] for k, v in LUAT.items()}


def lop_chuan(s):
    s = (s or "").lower()
    return "scratch" if "scratch" in s or "gouge" in s else s


def dac_trung(img_bgr, g, mk, b, so, cv2, L):
    """Đặc trưng 1 box (đơn vị sợi): ngang · dài · dài/rộng · vết thấy rõ (T2-S15) · vết TỐI lớn nhất (sợi²) + ΔL* · C* (T2-S16)."""
    x, y, w, h = b
    H, W = g.shape
    p = int(0.5 * so)
    X0, Y0, X1, Y1 = max(0, int(x) - p), max(0, int(y) - p), min(W, int(x + w) + p), min(H, int(y + h) + p)
    c = g[Y0:Y1, X0:X1]
    inb = np.zeros(c.shape, bool)
    inb[max(0, int(y) - Y0):max(0, int(y) - Y0) + int(h), max(0, int(x) - X0):max(0, int(x) - X0) + int(w)] = True
    mc = mk[Y0:Y1, X0:X1] if mk is not None else np.ones(c.shape, bool)
    vanh = (~inb) & mc
    out = {"ngang": min(w, h) / so, "dai": max(w, h) / so, "tl": max(w, h) / max(min(w, h), 1e-6),
           "ro": False, "toi_dt": 0.0, "dL": np.nan, "C": np.nan}
    if vanh.sum() < 30 or (inb & mc).sum() < 10:
        return out
    med = float(np.median(c[vanh]))
    lech = (c - med) / max(med, 1.0)
    vung = inb & mc
    lab, n = ndi.label((np.abs(lech) >= L["RO"]) & vung)
    if n:
        sl = ndi.find_objects(lab)
        out["ro"] = any(max(s[0].stop - s[0].start, s[1].stop - s[1].start) >= L["RO_DAI"] * so for s in sl)
    lab, n = ndi.label((lech <= -L["RO"]) & vung)
    if n:
        dem = np.bincount(lab.ravel())
        dem[0] = 0
        k = int(dem.argmax())
        out["toi_dt"] = float(dem[k] / so ** 2)
        lab_img = cv2.cvtColor(img_bgr[Y0:Y1, X0:X1], cv2.COLOR_BGR2LAB).astype(np.float32)
        Lc, A, B = lab_img[..., 0] * 100 / 255, lab_img[..., 1] - 128, lab_img[..., 2] - 128
        m = lab == k
        out["dL"] = float(Lc[m].mean() - np.median(Lc[vanh]))
        out["C"] = float(np.sqrt(A[m].mean() ** 2 + B[m].mean() ** 2))
    return out


def goi_y(f, L):
    """→ (lớp gợi ý | None, [cờ], [mã dòng đã dùng]). Không xoá box."""
    if not f["ro"]:
        return None, ["khong_thay_vet"], ["T2-S15"]
    dai_mo = f["tl"] >= L["DAI_RONG"]
    if dai_mo:
        if f["ngang"] >= L["SCR_NGANG"] and f["dai"] >= L["SCR_DAI"]:
            return "scratch", [], ["T2-G12", "T2-01"]
        return "scratch", ["sat_nguong"], ["T2-G12", "T2-B1"]
    t = f["toi_dt"]
    if t >= L["DEP_DT"] and f["ngang"] >= L["DEP_NGANG"]:
        if L["LAP_LO"] <= t <= L["LAP_HI"]:
            if f["dL"] <= L["DEP_DL"] and f["C"] <= L["DEP_C"]:
                return "deposit", [], ["T2-S16", "T2-03"]
            if f["C"] >= L["MOC_C"]:
                return None, ["moc_bui"], ["T2-S16"]
            return None, ["xem_deposit_moc"], ["T2-S16"]
        return "deposit", [], ["T2-S16", "T2-03"]
    if 0 < t < L["DEP_DT"] and f["C"] >= L["MOC_C"]:
        return None, ["moc_bui"], ["T2-S16"]
    if f["dai"] <= L["CRU_DAI"]:
        return "crushed", ["xem_crushed"], ["T2-G12"]
    if f["ngang"] >= L["SCR_NGANG"] and f["dai"] >= L["SCR_DAI"]:
        return "scratch", [], ["T2-01"]
    return None, ["sat_nguong"], ["T2-B1"]


def gom_vung_cung_lop(hang, so, L):
    """T2-G4: ≥ 3 box CÙNG lớp gợi ý, khe ≤ 0,5 sợi cả 2 trục → 1 box vùng. Box không có lớp: giữ nguyên."""
    theo = defaultdict(list)
    out = []
    for h in hang:
        (theo[h["lop"]].append(h["box"]) if h["lop"] else out.append(h["box"]))
    for lop, bs in theo.items():
        out += K1.gop_vung(bs, L["VUNG_KHE"] * so) if len(bs) >= L["VUNG_N"] else bs
    return out


def gt_lop(b, refs, no, score, tv):
    mt = score.match([score.Pred("u", "a", "x", tuple(b))], [score.GoldBox(r["id"], "a", "x", tuple(r["box"])) for r in refs], iou=0.3, by_class=False)
    if mt.pairs:
        g = mt.pairs[0][1]
        return next(lop_chuan(r["lop"]) for r in refs if r["id"] == g)
    tam = [r for r in refs if tv.tam_trong(tuple(b), r["box"], *no)]
    return lop_chuan(max(tam, key=lambda r: score.iou(tuple(b), r["box"]))["lop"]) if tam else None


def chay_bo(bo, G6, T, gv, cf, bang, rcf, L, cv2, score, tv):
    if bo == "pilot":
        anh, refs_, bd, G, raw_f, mdir, seeds, no = G6.nap_tap("pilot")
        ds, ref, crops, _, _ = T.nap_pilot()
        dsa = {a["ma"]: dict(a, path=x["path"]) for a, x in zip(ds, anh)} if all(a["ma"] == x["ma"] for a, x in zip(ds, anh)) else None
        ds_dung = [dict(a, path=next(x["path"] for x in anh if x["ma"] == a["ma"])) for a in ds]
        raws = {s: raw_f(s) for s in seeds}
    else:
        ds_dung, ref, crops, mdir, raw = V3.nap_bo(bo)
        V3._va_e1(T, bo, ds_dung, ref)
        G = G6._gpt_luot0(T, ds_dung, ref, G6._rs(V3.L01 / "goi_gpt_v23.jsonl")) if bo == "l01" else {}
        raws = {0: raw}
    no = (T.E1.CFG["cham"]["tam_no_px"], T.E1.CFG["cham"]["tam_no_ti_le"])
    hang_all, so_lieu = [], defaultdict(list)
    for s, raw in raws.items():
        U0, U1 = {}, {}
        for a in ds_dung:
            m = a["ma"]
            _, refs, _, _ = T.E1._anh_lv(a, ref, None)
            khe = G6._khe(a, cf, bang, mdir)[0]
            so = (khe / cf["gop_vet_dai"]["khe_soi"]) if khe else 69.3
            img = cv2.imread(str(ROOT / "data/raw/linevue" / a["path"]))
            g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY).astype(np.float32)
            q_ = mdir / f"{m}.png"
            mk = (cv2.imread(str(q_), cv2.IMREAD_GRAYSCALE) > 0) if q_.exists() else None
            gp = [{"id": f"G{i}", "box": list(b)} for i, b in enumerate(G.get(m, []))]
            rf = [{"id": f"R{i}", "box": list(b["box"]), "score": b["score"]} for i, b in enumerate(raw.get(m, []))]
            t = G6.truy_vet_anh(gp, rf, rcf, mask=G6._mask_gian(q_, cf["loc_dai_cap_k_px"]), khe_px=khe, u2="iomin")
            hang = []
            for q in t["final"]:
                b = tuple(q["final_xywh"])
                f = dac_trung(img, g, mk, b, so, cv2, L)
                lop, co, ma = goi_y(f, L)
                gl = gt_lop(b, refs, no, score, tv)
                h = {"bo": bo, "seed": s, "ma": m, "box": list(b), "lop": lop, "co": co, "dong": ma, "gt": gl, "dung": gl is not None,
                     **{k: (None if isinstance(v, float) and np.isnan(v) else v) for k, v in f.items()}}
                hang.append(h)
            hang_all += hang
            U0[m] = [h["box"] for h in hang]
            U1[m] = gom_vung_cung_lop(hang, so, L)
        for ten, U in (("B0", U0), ("B0 + vùng cùng lớp (T2-G4)", U1)):
            d = gv.danh_gia(T, ds_dung, ref, crops, U)
            d["F1"] = 2 * d["P03"] * d["R03"] / max(d["P03"] + d["R03"], 1e-9)
            so_lieu[ten].append(d)
    tb = {t_: {k: round(float(np.mean([r[k] for r in v])), 4) for k in ("P03", "R03", "F1", "R_tam", "box_anh", "thao_tac_anh")} for t_, v in so_lieu.items()}
    n_anh = len(ds_dung) * len(raws)
    khop = [h for h in hang_all if h["dung"]]
    dung_lop = sum(h["lop"] == h["gt"] for h in khop)
    co_lop = sum(h["lop"] is not None for h in khop)
    tat_ca_scr = sum(h["gt"] == "scratch" for h in khop)
    co_dem = Counter(c for h in hang_all for c in h["co"])
    co_sai = Counter(c for h in hang_all if not h["dung"] for c in h["co"])
    lop = {"box_B0": len(hang_all), "box_trung_vet": len(khop),
           "goi_y_dung": dung_lop, "goi_y_co_lop": co_lop,
           "acc_goi_y": round(dung_lop / max(len(khop), 1), 3),
           "acc_moi_box_la_scratch": round(tat_ca_scr / max(len(khop), 1), 3),
           "gan_lop_anh_truoc": round(len(khop) / n_anh, 2),
           "gan_lop_anh_sau": round((len(khop) - dung_lop) / n_anh, 2),
           "gt_lop": dict(Counter(h["gt"] for h in khop)),
           "nham": dict(Counter(f"{h['gt']}→{h['lop']}" for h in khop if h["lop"] != h["gt"])),
           "co": {c: {"n": n, "sai_that": co_sai[c], "ti_le_sai": round(co_sai[c] / n, 2)} for c, n in co_dem.items()},
           "box_rac": sum(not h["dung"] for h in hang_all)}
    return {"cham": tb, "lop": lop}, hang_all


def main():
    import cv2
    from autoline import score
    from autoline import tim_vung as tv
    L = kiem_bang()
    G6 = K1._mod("ALN-EXP-046_*/g.py", "g046")
    cf, cf_sha = G6._cau_hinh()
    T, gv = G6._tp()
    bang = G6._bang_soi(cf)
    rcf = {"gate": cf["rf"]["gate"], "iom": cf["rf"]["iom"], "top_k": cf["rf"]["top_k"]}
    out, hang = {"cau_hinh_sha": cf_sha, "luat": {k: {"dong": v[0], "so": v[1]} for k, v in LUAT.items()}, "bo": {}}, []
    for bo in ("pilot", "l01", "e2"):                       # pilot TRƯỚC (E1.CFG gốc), rồi vá cho L01 / E2
        r, h = chay_bo(bo, G6, T, gv, cf, bang, rcf, L, cv2, score, tv)
        out["bo"][bo] = r
        hang += h
        print(bo, json.dumps(r, ensure_ascii=False))
    RUNS.mkdir(parents=True, exist_ok=True)
    (RUNS / "hang_box.json").write_text(json.dumps(hang, ensure_ascii=False), encoding="utf-8")
    (HERE / "ket_qua.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    ve(out)
    ve_anh(hang, cv2)


def ve(out):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    bos = list(out["bo"])
    nh = {"pilot": "pilot T11", "l01": "L01", "e2": "E2 (chỉ RF)"}
    f, ax = plt.subplots(1, 3, figsize=(16, 4.8))
    x = np.arange(len(bos))
    a = ax[0]
    for k, (key, c, t) in enumerate((("acc_moi_box_la_scratch", "#999", "đoán mọi box = scratch"), ("acc_goi_y", "tab:blue", "gợi ý lớp theo bảng"))):
        v = [out["bo"][b]["lop"][key] for b in bos]
        a.bar(x + (k - 0.5) * 0.38, v, 0.38, color=c, label=t)
        for xi, vi in zip(x, v):
            a.text(xi + (k - 0.5) * 0.38, vi, f"{vi:.2f}", ha="center", va="bottom", fontsize=8)
    a.set_title("Lớp gợi ý đúng (box trúng vết)")
    a.set_ylim(0, 1.1)
    a = ax[1]
    for b in bos:
        lo = out["bo"][b]["lop"]
        lo["gan_lop_anh_moi_scratch"] = round(lo["gan_lop_anh_truoc"] * (1 - lo["acc_moi_box_la_scratch"]), 2)
    for k, (key, c, t) in enumerate((("gan_lop_anh_truoc", "#999", "người gán mọi box"), ("gan_lop_anh_moi_scratch", "#cfcfcf", "máy đoán mọi box = scratch"),
                                     ("gan_lop_anh_sau", "tab:blue", "gợi ý theo bảng"))):
        v = [out["bo"][b]["lop"][key] for b in bos]
        a.bar(x + (k - 1) * 0.27, v, 0.27, color=c, label=t)
        for xi, vi in zip(x, v):
            a.text(xi + (k - 1) * 0.27, vi, f"{vi:.2f}", ha="center", va="bottom", fontsize=7)
    a.set_title("Thao tác gán lớp / ảnh (ước máy)")
    a = ax[2]
    t0, t1 = "B0", "B0 + vùng cùng lớp (T2-G4)"
    for k, (t, c) in enumerate(((t0, "#999"), (t1, "tab:blue"))):
        v = [out["bo"][b]["cham"][t]["F1"] for b in bos]
        a.bar(x + (k - 0.5) * 0.38, v, 0.38, color=c, label=t)
        for xi, vi, b in zip(x, v, bos):
            a.text(xi + (k - 0.5) * 0.38, vi, f"{vi:.2f}\nR {out['bo'][b]['cham'][t]['R03']:.2f}", ha="center", va="bottom", fontsize=7)
    a.set_title("F1 @IoU 0,3 (box, không lớp)")
    a.set_ylim(0, 1.0)
    for a in ax:
        a.set_xticks(x)
        a.set_xticklabels([nh[b] for b in bos])
        a.legend(fontsize=7, loc="upper right")
    f.suptitle("EXP-081 — áp bảng đặc tính kỹ thuật vào B0 (gợi ý lớp · cờ · gom vùng cùng lớp; không xoá box)", fontsize=12)
    f.tight_layout()
    f.savefig(HERE / "figs" / "so_sanh.png", dpi=80)
    plt.close(f)


def ve_anh(hang, cv2):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    MAU = {"scratch": "tab:blue", "deposit": "tab:orange", "crushed": "tab:purple", None: "red"}
    chon = []
    for bo in ("pilot", "l01", "e2"):
        ma = Counter(h["ma"] for h in hang if h["bo"] == bo and h["seed"] == 0 and (h["lop"] in ("deposit", "crushed") or h["co"]))
        chon += [(bo, m) for m, _ in ma.most_common(2)]
    f, ax = plt.subplots(1, len(chon), figsize=(2.7 * len(chon), 8))
    for a, (bo, m) in zip(np.atleast_1d(ax), chon):
        H = [h for h in hang if h["bo"] == bo and h["ma"] == m and h["seed"] == 0]
        V3_ds = V3.nap_bo(bo)[0] if bo != "pilot" else None
        p = next(x["path"] for x in V3_ds if x["ma"] == m) if V3_ds else next(
            x["path"] for x in json.loads((ROOT / "runs/ALN-044/pilot/danh_sach.json").read_text(encoding="utf-8"))["anh"] if x["ma"] == m)
        im = cv2.cvtColor(cv2.imread(str(ROOT / "data/raw/linevue" / p)), cv2.COLOR_BGR2RGB)
        xs = [h["box"][0] for h in H] + [h["box"][0] + h["box"][2] for h in H]
        x0, x1 = max(0, int(min(xs)) - 120), min(im.shape[1], int(max(xs)) + 120)
        a.imshow(im[:, x0:x1])
        for h in H:
            x, y, w, hh = h["box"]
            a.add_patch(plt.Rectangle((x - x0, y), w, hh, fill=False, ec=MAU.get(h["lop"], "red"), lw=1.4, ls="-" if h["dung"] else "--"))
            nhan = (h["lop"] or "") + ("·" + ",".join(h["co"]) if h["co"] else "")
            a.text(x - x0, y - 3, nhan[:22], color=MAU.get(h["lop"], "red"), fontsize=5.5, backgroundcolor=(1, 1, 1, 0.6))
        a.set_title(f"{bo.upper()} {m}", fontsize=8)
        a.axis("off")
    f.suptitle("màu = lớp gợi ý (xanh scratch · cam deposit · tím crushed · đỏ = chỉ cờ) · nét liền = box trúng vết người · nét đứt = box rác", fontsize=9)
    f.tight_layout()
    f.savefig(HERE / "figs" / "anh.png", dpi=80)
    plt.close(f)


if __name__ == "__main__":
    main()
