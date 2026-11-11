"""EXP-091 (QĐ 249) bước 1 — Hydro E1: ứng viên = hợp box cuối (GPT ∪ RF, U2) + (chỉ RF), nguồn g / r / b. KHÔNG đọc ra / vẽ nhãn.
GPT: câu trả lời đã lưu EXP-019 (runs/ALN-EXP-019/goi_hy.jsonl, zoom ×1) — không gọi mới. RF p23_hydro1_s0 (GPU) theo ô trên dải cáp Hydro
(mask nền xanh — mask_hydro EXP-067). Lọc dải cáp giãn 8 px + gộp vết dài khe 0,5 × 33 px (sợi Hydro TẠM T1-04).
5 khung nhóm "chua_xem" chọn bằng seed 20261112 trong các khung có ≥ 1 box GPT. → runs/ALN-EXP-091/xem/ · ung_vien.json
⚠️ RF khởi tạo từ model Auto_Label đã train trên Hydro → có thể đã học khung này.
"""
import importlib.util
import json
import random
import sys
from pathlib import Path

import cv2
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
for p in ("src", "experiments/ALN-EXP-067_20261110_DAC_TINH_VET_TRONG_BOX_CHUYEN_GIA", "experiments/ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT",
          "docs/records/references/ALN-REF-018", "experiments/ALN-EXP-019_20261102_E1_GPT_TIM_VUNG"):
    sys.path.insert(0, str(ROOT / p))
OUT = ROOT / "runs/ALN-EXP-091/xem"
HY = ROOT / "data/raw/cableinspect_ad"
SOI = 33.0


def _mod(p, ten):
    sp = importlib.util.spec_from_file_location(ten, p)
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


def nap():
    E = _mod(ROOT / "experiments/ALN-EXP-019_20261102_E1_GPT_TIM_VUNG/e1.py", "e1")
    x16, D, khung, theo, cum, nhom = E.nap_hy()
    rs = {}
    for x in (ROOT / "runs/ALN-EXP-019/goi_hy.jsonl").read_text(encoding="utf-8").splitlines():
        if x.strip():
            r = json.loads(x)
            if r["key"] not in rs or not r.get("error"):
                rs[r["key"]] = r
    G = {}
    for k in khung:
        rec = rs.get(f"hy|{k}|x1")
        if not rec:
            continue
        G[k] = [g for bb in (rec.get("parsed") or {}).get("boxes", []) if (g := E.quy_ve_goc(bb.get("bbox_2d"), rec["crop_xyxy"], rec["wh_gui"][0], rec["wh_gui"][1], 1))]
    return E, D, khung, theo, nhom, G


def chon(khung, nhom, G):
    ung = sorted(k for k in khung if nhom[k] == "chua_xem" and G.get(k))
    return sorted(random.Random(20261112).sample(ung, 5))


def ung_vien(G6, S0, rfm, D, k, G, cf):
    import do_vet_box as DV
    from PIL import Image
    im = cv2.imread(str(HY / D["khung"][k]["tep"]))
    mk = DV.mask_hydro(im)
    ys, xs = np.nonzero(mk)
    crop = (float(xs.min()), float(ys.min()), float(xs.max()), float(ys.max()))
    pil = Image.open(HY / D["khung"][k]["tep"]).convert("RGB")
    got = []
    for t in S0.A.square_tiles(crop, *pil.size, S0.A.C["tile"]["size"], S0.A.C["tile"]["overlap"]):
        dd = rfm.predict(pil.crop(tuple(int(round(v)) for v in t)), threshold=S0.A.C["predict"]["min_score"])
        for (x1, y1, x2, y2), sc in zip(dd.xyxy, dd.confidence):
            got.append({"box": [float(x1) + t[0], float(y1) + t[1], float(x2 - x1), float(y2 - y1)], "score": float(sc)})
    raw = S0.A.nms_keep(got, S0.A.C["predict"]["nms_iou"])
    rf = [{"id": f"R{i}", "box": list(b["box"]), "score": b["score"]} for i, b in enumerate(raw)]
    gp = [{"id": f"G{i}", "box": list(b)} for i, b in enumerate(G.get(k, []))]
    k8 = cf["loc_dai_cap_k_px"]
    mg = cv2.dilate(mk.astype(np.uint8), np.ones((2 * k8 + 1, 2 * k8 + 1), np.uint8)) > 0
    rcf = {"gate": cf["rf"]["gate"], "iom": cf["rf"]["iom"], "top_k": cf["rf"]["top_k"]}
    kw = dict(mask=mg, khe_px=cf["gop_vet_dai"]["khe_soi"] * SOI, u2="iomin")
    b0 = [tuple(round(v, 1) for v in f["final_xywh"]) for f in G6.truy_vet_anh(gp, rf, rcf, **kw)["final"]]
    ro = [tuple(round(v, 1) for v in f["final_xywh"]) for f in G6.truy_vet_anh([], rf, rcf, **kw)["final"]]
    uv = [{"box": list(b), "nguon": "b" if b in ro else "g"} for b in b0] + [{"box": list(b), "nguon": "r"} for b in ro if b not in b0]
    return uv, mk, im, len(raw)


def main():
    import rfdetr
    G6 = _mod(next((ROOT / "experiments").glob("ALN-EXP-046_*/g.py")), "g046")
    S0 = _mod(next((ROOT / "experiments").glob("ALN-EXP-027_*/s0.py")), "s0")
    cf, _ = G6._cau_hinh()
    E, D, khung, theo, nhom, G = nap()
    ks = chon(khung, nhom, G)
    info = json.loads((ROOT / "runs/ALN-EXP-027/models/p23_hydro1_s0/train_info.json").read_text(encoding="utf-8"))
    rfm = rfdetr.RFDETRSmall(pretrain_weights=str(ROOT / info["last"]))
    OUT.mkdir(parents=True, exist_ok=True)
    ra = {}
    mau = {"g": (255, 0, 255), "r": (255, 160, 0), "b": (0, 255, 0)}
    for k in ks:
        uv, mk, im, n_raw = ung_vien(G6, S0, rfm, D, k, G, cf)
        ra[k] = {"tep": D["khung"][k]["tep"], "rf_tho": n_raw, "ung_vien": uv}
        ys, xs = np.nonzero(mk)
        x0, x1 = max(0, int(xs.min()) - 40), min(im.shape[1], int(xs.max()) + 40)
        y0, y1 = max(0, int(ys.min()) - 40), min(im.shape[0], int(ys.max()) + 40)
        ngang = (x1 - x0) > (y1 - y0)
        xm, ym = (x0 + x1) // 2, (y0 + y1) // 2
        phan = [("a", (x0, y0, xm + 40, y1)), ("b", (xm - 40, y0, x1, y1))] if ngang else [("a", (x0, y0, x1, ym + 40)), ("b", (x0, ym - 40, x1, y1))]
        for ten, (X0, Y0, X1, Y1) in phan:
            kz = 1.5
            c = cv2.resize(im[Y0:Y1, X0:X1].copy(), None, fx=kz, fy=kz, interpolation=cv2.INTER_CUBIC)
            for X in range((X0 // 50 + 1) * 50, X1, 50):
                u = int((X - X0) * kz)
                cv2.line(c, (u, 0), (u, c.shape[0]), (0, 255, 255), 1)
                cv2.putText(c, str(X), (u + 2, 14), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (0, 255, 255), 1)
            for Y in range((Y0 // 50 + 1) * 50, Y1, 50):
                v = int((Y - Y0) * kz)
                cv2.line(c, (0, v), (c.shape[1], v), (0, 255, 255), 1)
                cv2.putText(c, str(Y), (2, v - 3), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (0, 255, 255), 1)
            for i, u in enumerate(uv):
                b = u["box"]
                p1 = (int((b[0] - X0) * kz), int((b[1] - Y0) * kz))
                p2 = (int((b[0] + b[2] - X0) * kz), int((b[1] + b[3] - Y0) * kz))
                cv2.rectangle(c, p1, p2, mau[u["nguon"]], 2)
                cv2.putText(c, f"C{i}{u['nguon']}", (p1[0], max(12, p1[1] - 4)), cv2.FONT_HERSHEY_SIMPLEX, 0.6, mau[u["nguon"]], 2)
            L = int(SOI * kz)
            cv2.rectangle(c, (8, 30), (8 + L, 40), (0, 220, 255), -1)
            cv2.putText(c, "1 soi = 33 px", (8, 58), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 220, 255), 1)
            cv2.imwrite(str(OUT / f"{k}_{ten}.png"), c)
        print(k, "rf_tho", n_raw, "ung_vien", len(uv), [(i, u["nguon"], [round(v) for v in u["box"]]) for i, u in enumerate(uv)], flush=True)
    (OUT / "ung_vien.json").write_text(json.dumps(ra), encoding="utf-8")


if __name__ == "__main__":
    main()
