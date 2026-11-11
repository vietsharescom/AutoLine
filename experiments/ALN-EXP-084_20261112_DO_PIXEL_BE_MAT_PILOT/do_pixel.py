"""EXP-084 (QĐ 242) — Claude tự dò bề mặt cáp bằng PIXEL + bảng đặc tính (không GPT, không RF, không train). Lô mẫu pilot T11.
Các bước (khai báo TRƯỚC khi chạy; số đọc từ bảng qua EXP-081.kiem_bang, không chỉnh theo nhãn):
  1. Dải cáp = mask có sẵn (EXP-019), co vào 0,25 sợi để bỏ mép cáp.
  2. Nền cục bộ = trung vị xám cửa sổ 1 sợi (cv2.medianBlur). Lệch = (xám − nền) / nền.
  3. Đốm = thành phần liên thông |lệch| ≥ 0,30 (T2-S15), nối mảnh cách ≤ 0,1 sợi, cạnh dài ≥ 0,15 sợi (T2-S15).
  4. Mỗi đốm → box bao → dac_trung + goi_y của EXP-081 (T2-S15 · T2-G12 · T2-01 · T2-B1 · T2-03 · T2-S16): scratch · deposit · crushed · mốc / bụi; 'khong_thay_vet' / 'sat_nguong' → bỏ.
  5. Chấm với nhãn pilot (chỉ báo số): box @IoU 0,3 không xét lớp + lớp của box trúng. Hình mẫu cho Andy xem.
"""
import importlib.util
import json
import sys
from collections import Counter
from pathlib import Path

import numpy as np
from scipy import ndimage as ndi

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
KIEU = sys.argv[1] if sys.argv[1:] else "v2"   # v1 = nền vuông 1 sợi · v2 = nền dọc hướng sợi
CO_MEP, NOI_MANH = 0.25, 0.1          # Claude chọn (không có trong bảng) — ghi README §2
MAU = {"scratch": (0, 200, 255), "deposit": (255, 140, 0), "crushed": (200, 0, 200), "moc_bui": (0, 220, 0)}


def _nap(p, ten):
    sp = importlib.util.spec_from_file_location(ten, p)
    m = importlib.util.module_from_spec(sp)
    sys.path.insert(0, str(Path(p).parent))
    sp.loader.exec_module(m)
    return m


def huong_soi(g, mk):
    """Góc (độ) hướng sợi trong dải cáp: tensor cấu trúc — sợi vuông góc với gradient trội."""
    import cv2
    gf = cv2.GaussianBlur(g.astype(np.float32), (0, 0), 2)
    gx, gy = cv2.Sobel(gf, cv2.CV_32F, 1, 0), cv2.Sobel(gf, cv2.CV_32F, 0, 1)
    m = mk
    jxx, jyy, jxy = float((gx[m] ** 2).sum()), float((gy[m] ** 2).sum()), float((gx[m] * gy[m]).sum())
    return np.degrees(0.5 * np.arctan2(2 * jxy, jxx - jyy)) + 90.0


def nen_doc_soi(g, mk, so, cv2):
    """v2: nền = trung vị DỌC hướng sợi (dài 2 sợi, rộng 1 px, ảnh thu 1/2) → rãnh / vệt sáng chạy dọc sợi thành nền."""
    goc = huong_soi(g, mk)
    H, W = g.shape
    s = 0.5
    nho = cv2.resize(g, (int(W * s), int(H * s)), interpolation=cv2.INTER_AREA)
    c = (nho.shape[1] / 2, nho.shape[0] / 2)
    M = cv2.getRotationMatrix2D(c, goc - 90.0, 1.0)
    xoay = cv2.warpAffine(nho, M, (nho.shape[1], nho.shape[0]), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    k = max(3, int(2 * so * s) | 1)
    nen_x = ndi.median_filter(xoay, size=(k, 1))
    nen = cv2.warpAffine(nen_x, cv2.invertAffineTransform(M), (nho.shape[1], nho.shape[0]), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    return cv2.resize(nen, (W, H), interpolation=cv2.INTER_LINEAR).astype(np.float32), goc


def do_anh(img, mk, so, L, X81, cv2, kieu="v2"):
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    if kieu == "v1":
        nen = cv2.medianBlur(g, min(int(so) | 1, 255)).astype(np.float32)
    else:
        nen, _ = nen_doc_soi(g, mk, so, cv2)
    lech = (g.astype(np.float32) - nen) / np.maximum(nen, 1.0)
    vung = cv2.erode(mk.astype(np.uint8), np.ones((int(CO_MEP * so) * 2 + 1,) * 2, np.uint8)) > 0
    bin_ = (np.abs(lech) >= L["RO"]) & vung
    n_noi = max(1, int(NOI_MANH * so))
    noi = cv2.dilate(bin_.astype(np.uint8), np.ones((n_noi, n_noi), np.uint8)) > 0
    lab, n = ndi.label(noi & vung)
    out = []
    gf = g.astype(np.float32)
    for s in ndi.find_objects(lab):
        if s is None:
            continue
        h, w = s[0].stop - s[0].start, s[1].stop - s[1].start
        if max(h, w) < L["RO_DAI"] * so:
            continue
        b = (s[1].start, s[0].start, w, h)
        f = X81.dac_trung(img, gf, mk, b, so, cv2, L)
        lop, co, dong = X81.goi_y(f, L)
        if "moc_bui" in co:
            lop = "moc_bui"
        if lop is None:
            continue
        out.append({"box": [float(v) for v in b], "lop": lop, "dong": dong, "ngang": round(f["ngang"], 3), "dai": round(f["dai"], 3)})
    return out, bin_


def main():
    import cv2
    E = ROOT / "experiments"
    X81 = _nap(next(E.glob("ALN-EXP-081_*/ap_tieu_chuan.py")), "x081")
    G6 = X81.K1._mod("ALN-EXP-046_*/g.py", "g046")
    from autoline import score
    from autoline import tim_vung as tv
    L = X81.kiem_bang()
    cf, _ = G6._cau_hinh()
    bang = G6._bang_soi(cf)
    T, _ = G6._tp()
    anh, _, bd, _, _, mdir, _, no = G6.nap_tap("pilot")
    ds, ref, _, _, _ = T.nap_pilot()
    path = {a["ma"]: a["path"] for a in anh}
    kq, C, nham = {}, Counter(), Counter()
    for a in ds:
        m = a["ma"]
        a2 = dict(a, path=path[m])
        _, refs, _, _ = T.E1._anh_lv(a2, ref, None)
        refs = [{"id": r["id"], "box": tuple(r["box"]), "lop": X81.lop_chuan(r.get("lop"))} for r in refs]
        img = cv2.imread(str(ROOT / "data/raw/linevue" / path[m]))
        q = mdir / f"{m}.png"
        if not q.exists():
            continue
        mk = cv2.imread(str(q), cv2.IMREAD_GRAYSCALE) > 0
        khe = G6._khe({"ma": m, "path": path[m]}, cf, bang, mdir)[0]
        so = (khe / cf["gop_vet_dai"]["khe_soi"]) if khe else 69.3
        det, _ = do_anh(img, mk, so, L, X81, cv2, KIEU)
        # chấm (chỉ báo số): box trong vùng bất định bỏ qua
        det_c = [d for d in det if not any(tv.tam_trong(tuple(d["box"]), x, *no) for x in bd[m])]
        mt = score.match([score.Pred(f"d{i}", "a", "x", tuple(d["box"])) for i, d in enumerate(det_c)],
                         [score.GoldBox(r["id"], "a", "x", r["box"]) for r in refs], iou=0.3, by_class=False)
        tp = len(mt.pairs)
        C["TP"] += tp
        C["FP"] += len(det_c) - tp
        C["FN"] += len(refs) - tp
        C["vet"] += len(refs)
        C["anh"] += 1
        for p, gid, _ in mt.pairs:
            dl = det_c[int(p[1:])]["lop"]
            gl = next(r["lop"] for r in refs if r["id"] == gid)
            nham[f"{gl}→{dl}"] += 1
            C["lop_dung"] += dl == gl
        # tâm đốm trong vết người vẽ (tiêu chí rộng — chỉ chẩn đoán)
        C["tam_trong_vet"] += sum(any(tv.tam_trong(tuple(d["box"]), r["box"], *no) for r in refs) for d in det_c)
        for d in det_c:
            C[f"lop|{d['lop']}"] += 1
        kq[m] = {"path": path[m], "soi_px": so, "det": det, "gt": [{"box": list(r["box"]), "lop": r["lop"]} for r in refs]}
    P = C["TP"] / max(C["TP"] + C["FP"], 1)
    R = C["TP"] / max(C["vet"], 1)
    tong = {"anh": C["anh"], "vet": C["vet"], "box_do": C["TP"] + C["FP"], "box_anh": round((C["TP"] + C["FP"]) / max(C["anh"], 1), 1),
            "TP": C["TP"], "FP": C["FP"], "FN": C["FN"], "P": round(P, 3), "R": round(R, 3), "F1": round(2 * P * R / max(P + R, 1e-9), 3),
            "tam_trong_vet": C["tam_trong_vet"], "lop_dung_tren_TP": C["lop_dung"],
            "theo_lop": {k.split("|")[1]: v for k, v in C.items() if k.startswith("lop|")}, "nham_lop": dict(nham),
            "gt_lop": dict(Counter(g["lop"] for v in kq.values() for g in v["gt"]))}
    print(json.dumps(tong, ensure_ascii=False))
    (HERE / f"ket_qua_{KIEU}.json").write_text(json.dumps({"tong": tong, "tham_so_claude": {"co_mep_soi": CO_MEP, "noi_manh_soi": NOI_MANH}}, ensure_ascii=False, indent=1), encoding="utf-8")
    out = ROOT / "runs/ALN-EXP-084"
    out.mkdir(parents=True, exist_ok=True)
    (out / f"do_pixel_pilot_{KIEU}.json").write_text(json.dumps(kq, ensure_ascii=False), encoding="utf-8")
    ve(kq, tong, cv2)


def ve(kq, tong, cv2):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Patch
    (HERE / "figs").mkdir(exist_ok=True)
    mas = sorted(kq)
    for trang in range(0, len(mas), 6):
        nhom = mas[trang:trang + 6]
        f, axs = plt.subplots(1, len(nhom), figsize=(3.6 * len(nhom), 9))
        for ax, m in zip(np.atleast_1d(axs), nhom):
            v = kq[m]
            im = cv2.cvtColor(cv2.imread(str(ROOT / "data/raw/linevue" / v["path"])), cv2.COLOR_BGR2RGB)
            for gt in v["gt"]:
                x, y, w, h = [int(t) for t in gt["box"]]
                cv2.rectangle(im, (x, y), (x + w, y + h), (255, 255, 255), 2, lineType=cv2.LINE_4)
            for d in v["det"]:
                x, y, w, h = [int(t) for t in d["box"]]
                cv2.rectangle(im, (x, y), (x + w, y + h), MAU[d["lop"]], 3)
            xs = [b["box"][0] for b in v["det"] + v["gt"]] + [b["box"][0] + b["box"][2] for b in v["det"] + v["gt"]]
            x0 = max(0, int(min(xs, default=0)) - 120)
            x1 = min(im.shape[1], int(max(xs, default=im.shape[1])) + 120)
            ax.imshow(im[:, x0:x1])
            ax.set_title(f"{m}: máy {len(v['det'])} · người {len(v['gt'])}", fontsize=9)
            ax.axis("off")
        f.legend(handles=[Patch(color=np.array(c) / 255, label=k) for k, c in MAU.items()] + [Patch(facecolor="white", edgecolor="k", label="người vẽ (trắng)")],
                 loc="lower center", ncol=5, fontsize=9)
        f.suptitle(f"EXP-084 {KIEU} — Claude dò pixel + bảng đặc tính, pilot (trang {trang // 6 + 1}) · tổng: P {tong['P']} · R {tong['R']} · F1 {tong['F1']} @IoU 0,3", fontsize=11)
        f.tight_layout(rect=(0, 0.05, 1, 1))
        f.savefig(HERE / "figs" / f"lo_mau_{KIEU}_{trang // 6 + 1}.png", dpi=70)
        plt.close(f)


if __name__ == "__main__":
    main()
