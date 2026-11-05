"""ALN-EXP-035 v0.1 (QĐ 134): luật gộp nháp theo kiểu lỗi. Chọn 1 cấu hình trên PILOT (2 seed kiểm chéo), xác nhận MỘT lượt trên Q4 (3 seed).
Chỉ dự đoán / lượt GPT đã lưu (EXP-019 / 022 / 026 / 032) — không train, không gọi API, không đọc gold E3.

    python scripts/run_exp.py ALN-EXP-035 -- python experiments/ALN-EXP-035_20261105_LUAT_GOP_THEO_KIEU_LOI/lg.py --buoc chon
    python scripts/run_exp.py ALN-EXP-035 --parent-run-id <id> -- python .../lg.py --buoc xac_nhan
"""
import argparse
import importlib.util
import json
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
sp = importlib.util.spec_from_file_location("vd", next((ROOT / "experiments").glob("ALN-EXP-034_*/vd.py")))
VD = importlib.util.module_from_spec(sp)
sp.loader.exec_module(VD)                      # cham() = C1 tách dài / ngắn · C2 · loại box N3 (EXP-034); VD.TP = tp.py EXP-032
TP, S0 = VD.TP, VD.S0
OUT = ROOT / "runs" / "ALN-EXP-035"
GATE, IOM = TP.DIEM["gate"], 0.5
GAN_HYDRO, NMS_VUN = 0.3, 0.3                  # README §3.1 (a) / (b) — khoá trước
GOC_NOI = 10.0                                 # (d) lệch trục ≤ 10° (box thẳng: cùng hướng dài)
CAU = ["U2 gốc", "Khoá QĐ 125", "Khoá + (a)", "Khoá + (b)", "Khoá + (d)", "(a)+(b)+(c)", "(a)+(b)+(c)+(d)"]
SO_LUAT = {"U2 gốc": 0, "Khoá QĐ 125": 2, "Khoá + (a)": 3, "Khoá + (b)": 3, "Khoá + (d)": 3, "(a)+(b)+(c)": 3, "(a)+(b)+(c)+(d)": 4}


def _w(p, o):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(o, ensure_ascii=False, indent=1, default=lambda x: x.item()), encoding="utf-8")


def nms(boxes, t):
    """boxes đã xếp điểm giảm dần → bỏ box IoMin ≥ t với box đã giữ (b: gom box vụn Hydro chồng nhau)."""
    keep = []
    for b in boxes:
        if all(S0._iomin(b, k) < t for k in keep):
            keep.append(b)
    return keep


def noi(boxes):
    """(d) nối box dọc vết: 2 box cùng hướng dài (box thẳng → cùng đứng / cùng nằm), khe dọc trục ≤ cạnh ngắn nhỏ hơn,
    chồng ngang ≥ 50 % bề ngang hẹp hơn → thay bằng box bao. Lặp tới khi không nối thêm."""
    bx = [tuple(b) for b in boxes]
    doi = True
    while doi:
        doi = False
        for i in range(len(bx)):
            for j in range(i + 1, len(bx)):
                a, b = bx[i], bx[j]
                da, db = a[3] >= a[2], b[3] >= b[2]                 # True = đứng
                if da != db:
                    continue
                if da:
                    ngang = min(a[0] + a[2], b[0] + b[2]) - max(a[0], b[0])
                    khe = max(a[1], b[1]) - min(a[1] + a[3], b[1] + b[3])
                    hep, ngan = min(a[2], b[2]), min(a[2], b[2])
                else:
                    ngang = min(a[1] + a[3], b[1] + b[3]) - max(a[1], b[1])
                    khe = max(a[0], b[0]) - min(a[0] + a[2], b[0] + b[2])
                    hep, ngan = min(a[3], b[3]), min(a[3], b[3])
                if ngang >= 0.5 * hep and khe <= ngan:
                    x0, y0 = min(a[0], b[0]), min(a[1], b[1])
                    x1, y1 = max(a[0] + a[2], b[0] + b[2]), max(a[1] + a[3], b[1] + b[3])
                    bx[i] = (x0, y0, x1 - x0, y1 - y0)
                    del bx[j]
                    doi = True
                    break
            if doi:
                break
    return bx


def cau_hinh(G, GL, Rall, MK):
    """7 cấu hình README §3.1 cho MỘT seed. G = GPT lượt 0 · GL = 3 lượt · Rall = Hydro sau cổng + IoMin (đã xếp điểm) · MK = mask k = 8."""
    R10 = {m: v[:10] for m, v in Rall.items()}
    R7 = {m: v[:7] for m, v in Rall.items()}
    R7b = {m: nms(v, NMS_VUN)[:7] for m, v in Rall.items()}
    lap = {m: [b for b in G[m] if TP._ho_tro(b, GL[m]) >= 2] for m in G}
    ga = {m: [b for b in G[m] if TP._ho_tro(b, GL[m]) >= 2 or any(S0._iomin(b, r) >= GAN_HYDRO for r in Rall.get(m, []))] for m in G}
    mk = lambda U: {m: [b for b in v if TP._trong_mask(b, MK[m])] for m, v in U.items()}  # noqa: E731
    khoa = mk(TP.gop(lap, R7))
    abc = mk(TP.gop(ga, R7b))
    return {"U2 gốc": TP.gop(G, R10), "Khoá QĐ 125": khoa, "Khoá + (a)": mk(TP.gop(ga, R7)), "Khoá + (b)": mk(TP.gop(lap, R7b)),
            "Khoá + (d)": {m: noi(v) for m, v in khoa.items()}, "(a)+(b)+(c)": abc, "(a)+(b)+(c)+(d)": {m: noi(v) for m, v in abc.items()}}


def do(pr, ds, ref):
    k = VD.cham(pr, ds, ref)
    n = len(ds)
    return {"R05": k["C1_tat_ca"]["R05"], "R_tam": k["C1_tat_ca"]["R_tam"], "P05": k["P05_C1"], "box_anh": k["n_pred"] / n,
            "can_xoa_anh": (k["fp"]["fp_xoa"] + k["fp"]["fp_trung"]) / n, "keo_anh": k["fp"]["fp_keo"] / n, "tp": k["fp"]["tp"],
            "C2_R": k["C2"]["R"], "C2_P": k["C2"]["P"]}


def tb(rows):
    return {key: float(np.mean([r[key] for r in rows if r[key] is not None])) for key in rows[0]}


def pilot():
    ds, ref, _, G, _ = TP.nap_pilot()
    GL = TP._gpt_luot(ds, ref)
    MK = {m: v[8] for m, v in TP._masks(ds).items()}
    kq = {}
    for s in (0, 1):
        raw = TP.rf_cv(s)
        Rall = {a["ma"]: S0.lay_nhap(raw[a["ma"]], gate=GATE, iom=IOM) for a in ds}
        for ten, pr in cau_hinh(G, GL, Rall, MK).items():
            kq.setdefault(ten, []).append(do(pr, ds, ref))
    return {t: {"theo_seed": v, "tb": tb(v)} for t, v in kq.items()}


def q4(chon):
    from PIL import Image
    ds, ref = TP.nap_q4()
    with open(OUT / "so_doc_q4.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps({"at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "buoc": "ALN-EXP-035 xac_nhan", "q4_nhan_sha256": TP.Q4_NHAN_SHA}) + "\n")
    rs = {}
    for x in (TP.Q4 / "goi_q4_v23_3luot.jsonl").read_text(encoding="utf-8").splitlines():
        if x.strip():
            r = json.loads(x)
            if r["key"] not in rs or not r.get("error"):
                rs[r["key"]] = r
    GL = {a["ma"]: [[tuple(b) for _, b in VD.E1._anh_lv(a, ref, rs.get(f"lv|{a['ma']}|x1|{l}"))[0]] for l in (0, 1, 2)] for a in ds}
    G = {m: v[0] for m, v in GL.items()}
    MK = {a["ma"]: TP._mask_gian(np.asarray(Image.open(TP.Q4 / "dai_cap" / "mask" / f"{a['ma']}.png")) > 0, 8) for a in ds}
    kq = {}
    for s in TP.SEEDS_Q4:
        raw = TP._r(TP.Q4 / "preds" / f"p23_hydro1_s{s}.json")
        Rall = {a["ma"]: S0.lay_nhap(raw[a["ma"]], gate=GATE, iom=IOM) for a in ds}
        allc = cau_hinh(G, GL, Rall, MK)
        for ten in dict.fromkeys(["U2 gốc", "Khoá QĐ 125", chon]):
            kq.setdefault(ten, []).append(do(allc[ten], ds, ref))
    return {t: {"theo_seed": v, "tb": tb(v)} for t, v in kq.items()}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--buoc", required=True, choices=["chon", "xac_nhan"])
    a = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    if a.buoc == "chon":
        kq = pilot()
        k = kq["Khoá QĐ 125"]["tb"]
        hop = [t for t in CAU if kq[t]["tb"]["R05"] >= k["R05"] - 0.03 and kq[t]["tb"]["R_tam"] >= k["R_tam"] - 0.05]
        chon = min(hop, key=lambda t: (round(kq[t]["tb"]["can_xoa_anh"], 6), SO_LUAT[t]))
        out = {"loai": "ALN-EXP-035 bước chọn — pilot 23 ảnh, RF-DETR kiểm chéo seed 0 / 1, GPT 3 lượt; luật chọn §5", "chon": chon,
               "hop_le": hop, "theo_cau_hinh": kq}
        for base in (OUT, HERE):
            _w(base / "chon.json", out)
        for t in CAU:
            v = kq[t]["tb"]
            print(f"{t:18s} R@0,5 {v['R05']:.3f} R tâm {v['R_tam']:.3f} P@0,5 {v['P05']:.3f} box/ảnh {v['box_anh']:.1f} "
                  f"cần xoá/ảnh {v['can_xoa_anh']:.2f} kéo/ảnh {v['keo_anh']:.2f} C2 R {v['C2_R']:.2f} P {v['C2_P']:.2f}{'  ← hợp lệ' if t in hop else ''}")
        print("CHỌN:", chon)
    else:
        chon = json.loads((HERE / "chon.json").read_text(encoding="utf-8"))["chon"]
        kq = q4(chon)
        k, c = kq["Khoá QĐ 125"]["tb"], kq[chon]["tb"]
        giam = 1 - c["can_xoa_anh"] / k["can_xoa_anh"] if k["can_xoa_anh"] else None
        dat = chon != "Khoá QĐ 125" and giam is not None and giam >= 0.20 and c["R05"] >= k["R05"] - 0.03
        out = {"loai": "ALN-EXP-035 xác nhận — Q4 30 ảnh, 3 seed, MỘT lượt; tiêu chí §5", "chon": chon, "giam_can_xoa": giam,
               "dR05": c["R05"] - k["R05"], "ket_luan": "DAT" if dat else "KHONG_DAT", "theo_cau_hinh": kq}
        for base in (OUT, HERE):
            _w(base / "xac_nhan.json", out)
        for t, v in kq.items():
            v = v["tb"]
            print(f"{t:18s} R@0,5 {v['R05']:.3f} R tâm {v['R_tam']:.3f} P@0,5 {v['P05']:.3f} box/ảnh {v['box_anh']:.1f} "
                  f"cần xoá/ảnh {v['can_xoa_anh']:.2f} kéo/ảnh {v['keo_anh']:.2f} C2 R {v['C2_R']:.2f} P {v['C2_P']:.2f}")
        print(f"giảm cần xoá {giam:.1%} · ΔR@0,5 {c['R05'] - k['R05']:+.3f} → {out['ket_luan']}")


if __name__ == "__main__":
    main()
