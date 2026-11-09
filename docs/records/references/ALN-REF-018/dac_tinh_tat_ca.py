"""ALN-REF-018 — ĐẶC TÍNH KỸ THUẬT mọi loại lỗi (Andy phiên 31): MIN / p10 / trung vị / p90 / MAX của hình học + nội dung pixel,
từng lớp × từng bộ (LineVue · Hydro · gộp) + ĐỘ TÁCH của lớp so với các lớp còn lại (một-chọi-phần-còn-lại, cùng bộ) → căn cứ cột "dùng cho".
Nhãn: LineVue pilot · E2 · E3 (chỉ thống kê) · Q4 · L01 (QĐ 138) · Hydro 3 cáp. CHỈ ĐO — CPU, 0 USD, không đổi vận hành.
Ảnh 2D KHÔNG đo được độ sâu thật → "do_toi_lom" là chỉ số THAY THẾ (vùng trong box tối hơn vành bao nhiêu MAD).

    python docs/records/references/ALN-REF-018/dac_tinh_tat_ca.py → dac_tinh_tat_ca.json
"""
import json
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import do_noi_dung_crushed as DN  # noqa: E402
import khao_sat_toan_bo as KS  # noqa: E402
import tach_crushed_scratch as TC  # noqa: E402

ROOT = KS.ROOT
DAC_TINH = {   # mã: (tên, đơn vị, nhóm)
    "rong_soi": ("Bề rộng box", "sợi", "Hình học"), "dai_soi": ("Chiều dài box", "sợi", "Hình học"),
    "rong_px": ("Bề rộng box", "px", "Hình học"), "dai_px": ("Chiều dài box", "px", "Hình học"),
    "dai_tren_rong": ("Dài / rộng (độ thuôn)", "lần", "Hình học"), "dien_tich_soi2": ("Diện tích box", "sợi²", "Hình học"),
    "sang_tb": ("Độ sáng trung bình trong box", "0–255", "Ánh sáng"), "chenh_sang": ("Chênh sáng trong − vành", "0–255", "Ánh sáng"),
    "do_toi_lom": ("Độ tối lõm (thay cho độ sâu)", "MAD", "Ánh sáng"), "do_sang_noi": ("Độ sáng nổi (phản xạ)", "MAD", "Ánh sáng"),
    "toi": ("Tỉ lệ điểm tối", "0–1", "Pixel"), "sang": ("Tỉ lệ điểm sáng", "0–1", "Pixel"),
    "coh": ("Độ đồng hướng vân (sợi còn song song)", "trong / vành", "Pixel"), "goc": ("Lệch hướng vân", "độ", "Pixel"),
    "tuong_phan": ("Tương phản", "trong / vành", "Pixel"), "canh": ("Mật độ cạnh", "trong / vành", "Pixel"),
}


def do_box(g, box, soi):
    f = DN.dac_trung(g, box, soi)
    if f is None:
        return None
    x, y, w, h = box
    H, W = g.shape
    p = 0.5 * soi
    X0, Y0, X1, Y1 = int(max(0, x - p)), int(max(0, y - p)), int(min(W, x + w + p)), int(min(H, y + h + p))
    c = g[Y0:Y1, X0:X1]
    m = np.zeros(c.shape, bool)
    m[int(y - Y0):int(y - Y0 + h), int(x - X0):int(x - X0 + w)] = True
    tr, va = c[m], c[~m]
    med = float(np.median(va))
    mad = float(np.median(np.abs(va - med))) + 1e-6
    f.update({"rong_soi": min(w, h) / soi, "dai_soi": max(w, h) / soi, "rong_px": min(w, h), "dai_px": max(w, h),
              "dai_tren_rong": max(w, h) / max(1e-6, min(w, h)), "dien_tich_soi2": w * h / soi ** 2,
              "sang_tb": float(tr.mean()), "chenh_sang": float(tr.mean() - va.mean()),
              "do_toi_lom": (med - float(np.percentile(tr, 10))) / mad, "do_sang_noi": (float(np.percentile(tr, 90)) - med) / mad})
    return f


def lv():
    import yaml
    from autoline import be_rong_soi as BR
    cf = yaml.safe_load((ROOT / "configs/stage1_nhap.yaml").read_text(encoding="utf-8"))["gop_vet_dai"]
    soi = {k: v["soi_px"] for k, v in KS._r(cf["bang_soi"])["video"].items()}
    out = defaultdict(list)
    for ten, f_nhan, f_ds, k in KS.LV:
        path = {a["ma"]: a["path"] for a in KS._r(f_ds)[k]}
        for ma, v in KS._r(f_nhan)["anh"].items():
            s = soi.get(BR.khoa_video(path[ma]))
            if not s or not v["box"]:
                continue
            g = np.asarray(Image.open(ROOT / "data/raw/linevue" / path[ma]).convert("L"), np.float32)
            for b in v["box"]:
                f = do_box(g, b["bbox"], s)
                if f:
                    out[b["lop"]].append(f)
    return out


def hy():
    out = defaultdict(list)
    for cap in (1, 2, 3):
        d = json.loads((ROOT / f"data/raw/cableinspect_ad/cable_{cap}.json").read_text(encoding="utf-8"))
        cat = {c["id"]: c["name"] for c in d["categories"]}
        im = {i["id"]: i for i in d["images"]}
        theo = defaultdict(list)
        for a in d["annotations"]:
            theo[a["image_id"]].append((cat[a["category_id"]], a["bbox"]))
        for iid, bx in theo.items():
            g = np.asarray(Image.open(ROOT / "data/raw/cableinspect_ad" / im[iid]["file_name"]).convert("L"), np.float32)
            for lop, b in bx:
                f = do_box(g, b, KS.HY_SOI)
                if f:
                    out[lop].append(f)
        print("hydro cable", cap, "xong", flush=True)
    return out


def tom(theo_lop):
    ket = {}
    for lop, ds in theo_lop.items():
        khac = [x for l, v in theo_lop.items() if l != lop for x in v]
        ket[lop] = {"so_box": len(ds)}
        for dt in DAC_TINH:
            v = [x[dt] for x in ds]
            a = TC.auc(v, [x[dt] for x in khac]) if khac else None
            ket[lop][dt] = KS._pct(v) | ({"do_tach_so_lop_khac": round(max(a, 1 - a), 3), "chieu": "cao hơn" if a >= 0.5 else "thấp hơn"} if a is not None else {})
    return ket


def main():
    L, H = lv(), hy()
    G = defaultdict(list)
    for src in (L, H):
        for l, v in src.items():
            G[l] += v
    ket = {"dac_tinh": {k: {"ten": t, "don_vi": u, "nhom": n} for k, (t, u, n) in DAC_TINH.items()},
           "ghi_chu": "độ tách 0,5 = không phân biệt lớp này với lớp khác · 1 = phân biệt hết; so cùng bộ. do_toi_lom là chỉ số thay thế độ sâu (ảnh 2D).",
           "linevue": tom(L), "hydro": tom(H), "hai_bo": {l: {dt: KS._pct([x[dt] for x in v]) for dt in DAC_TINH} | {"so_box": len(v)} for l, v in G.items()}}
    (HERE / "dac_tinh_tat_ca.json").write_text(json.dumps(ket, ensure_ascii=False, indent=1), encoding="utf-8")
    for bo in ("linevue", "hydro"):
        print("==", bo)
        for l, x in ket[bo].items():
            top = sorted(((x[d].get("do_tach_so_lop_khac", 0), d) for d in DAC_TINH), reverse=True)[:3]
            print(f"   {l:14s} {x['so_box']:5d} · tách tốt nhất: " + " · ".join(f"{d} {t}" for t, d in top))


if __name__ == "__main__":
    main()
