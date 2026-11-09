"""ALN-REF-018 — VÙNG LẪN crushed + long scratch (vết khác lớp sát nhau ≤ 1 sợi): tiêu chí dáng box + độ đồng hướng vân
có tách được từng vết trong vùng không? Nhãn thật LineVue (pilot · E2 · E3 · Q4 · L01; E3 chỉ thống kê) + Hydro. CHỈ ĐO, CPU, 0 USD.
So TRONG CÙNG ẢNH (cặp crushed ↔ scratch cùng vùng) → tránh lệch do ảnh / video khác nhau.

    python docs/records/references/ALN-REF-018/vung_lan_crushed.py → vung_lan_crushed.json + hinh/vung_lan_*.png
"""
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import do_noi_dung_crushed as DN  # noqa: E402
import khao_sat_toan_bo as KS  # noqa: E402

ROOT = KS.ROOT
GAN = 1.0          # vết khác lớp cách ≤ 1 sợi = cùng vùng


def diem(f, dai, ti_le):
    """Điểm 'nghi crushed' đơn giản (không học): ngắn + gọn + vân mất đồng hướng → cao. Mỗi thành phần đưa về ~[0, 1]."""
    return (1 - min(dai / 3.0, 1)) + (1 - min(ti_le / 6.0, 1)) + max(0.0, min((1.05 - f["coh"]) / 0.2, 1))


def anh_mau(g_rgb, cap, ten):
    x0 = min(b[1][0] for b in cap) - 40
    y0 = min(b[1][1] for b in cap) - 40
    x1 = max(b[1][0] + b[1][2] for b in cap) + 40
    y1 = max(b[1][1] + b[1][3] for b in cap) + 40
    c = g_rgb.crop((int(max(0, x0)), int(max(0, y0)), int(x1), int(y1)))
    d = ImageDraw.Draw(c)
    for lop, (x, y, w, h), s in cap:
        col = (255, 60, 60) if lop == "crushed" else (60, 160, 255)
        d.rectangle([x - max(0, x0), y - max(0, y0), x - max(0, x0) + w, y - max(0, y0) + h], outline=col, width=3)
        d.text((x - max(0, x0) + 2, y - max(0, y0) + 2), f"{s:.2f}", fill=col)
    k = 360 / max(1, c.height)
    c.resize((max(1, int(c.width * k)), 360)).save(HERE / "hinh" / ten)


def chay(nguon):
    """nguon = iterator (ten_anh, anh_xam, anh_rgb_loader, [(lop, xywh)], soi)."""
    cap_anh, so_vung, mau = [], 0, []
    for ten, g, rgb, bx, soi in nguon:
        c = [b for b in bx if b[0] == "crushed"]
        s = [b for b in bx if b[0] == "long scratch"]
        lan_c = [b for b in c if any(KS.khe(b[1], t[1]) / soi <= GAN for t in s)]
        if not lan_c:
            continue
        lan_s = [t for t in s if any(KS.khe(b[1], t[1]) / soi <= GAN for b in lan_c)]
        so_vung += 1
        cham = []
        for lop, b in lan_c + lan_s:
            f = DN.dac_trung(g, b, soi)
            if f:
                w, h = b[2], b[3]
                cham.append((lop, b, diem(f, max(w, h) / soi, max(w, h) / max(1e-6, min(w, h)))))
        dc = [x[2] for x in cham if x[0] == "crushed"]
        ds = [x[2] for x in cham if x[0] == "long scratch"]
        if dc and ds:
            cap_anh.append({"anh": ten, "crushed": len(dc), "scratch": len(ds),
                            "ti_le_cap_dung": round(float(np.mean([[a > b for b in ds] for a in dc])), 3)})
            if len(mau) < 3:
                mau.append((ten, rgb, cham))
    return cap_anh, so_vung, mau


def nguon_lv():
    import yaml
    from autoline import be_rong_soi as BR
    cf = yaml.safe_load((ROOT / "configs/stage1_nhap.yaml").read_text(encoding="utf-8"))["gop_vet_dai"]
    soi = {k: v["soi_px"] for k, v in KS._r(cf["bang_soi"])["video"].items()}
    for ten, f_nhan, f_ds, k in KS.LV:
        path = {a["ma"]: a["path"] for a in KS._r(f_ds)[k]}
        for ma, v in KS._r(f_nhan)["anh"].items():
            s = soi.get(BR.khoa_video(path[ma]))
            bx = [(b["lop"], b["bbox"]) for b in v["box"]]
            if s and any(b[0] == "crushed" for b in bx):
                p = ROOT / "data/raw/linevue" / path[ma]
                yield f"{ten}/{ma}", np.asarray(Image.open(p).convert("L"), np.float32), (lambda p=p: Image.open(p).convert("RGB")), bx, s


def nguon_hy():
    for cap in (1, 2, 3):
        d = json.loads((ROOT / f"data/raw/cableinspect_ad/cable_{cap}.json").read_text(encoding="utf-8"))
        cat = {c["id"]: c["name"] for c in d["categories"]}
        im = {i["id"]: i for i in d["images"]}
        theo = {}
        for a in d["annotations"]:
            theo.setdefault(a["image_id"], []).append((cat[a["category_id"]], a["bbox"]))
        for iid, bx in theo.items():
            lops = {b[0] for b in bx}
            if "crushed" in lops and "long scratch" in lops:
                p = ROOT / "data/raw/cableinspect_ad" / im[iid]["file_name"]
                yield Path(im[iid]["file_name"]).stem, np.asarray(Image.open(p).convert("L"), np.float32), (lambda p=p: Image.open(p).convert("RGB")), bx, KS.HY_SOI


def main():
    ket = {}
    for bo, ng in (("linevue", nguon_lv()), ("hydro", nguon_hy())):
        cap, so_vung, mau = chay(ng)
        tl = [c["ti_le_cap_dung"] for c in cap]
        ket[bo] = {"so_anh_co_vung_lan": so_vung, "so_anh_so_duoc_cap": len(cap),
                   "ti_le_cap_xep_dung_trung_binh": round(float(np.mean(tl)), 3) if tl else None,
                   "anh_tach_hoan_toan": sum(1 for x in tl if x == 1.0), "chi_tiet": cap}
        for i, (ten, rgb, cham) in enumerate(mau):
            anh_mau(rgb(), cham, f"vung_lan_{bo}_{i + 1}.png")
        print(bo, {k: v for k, v in ket[bo].items() if k != "chi_tiet"})
    (HERE / "vung_lan_crushed.json").write_text(json.dumps(ket, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
