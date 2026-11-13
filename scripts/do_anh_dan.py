"""ALN-278 (Andy Tin #1149) — ĐO NGAY vết Andy dán: mọi khung của vết (hoặc 1 khung), cùng thước EXP-095
(z so nền cùng video, chuẩn hoá từ runs/ALN-EXP-095/do.json), trên LÕI BOX và MASK chuyên gia; so với phân bố từng vết
của scratch / bent / broken / crushed Hydro + scratch LineVue → in bảng + ghi nối vào docs/records/Andy_Note/SO_DO_ANH_ANDY_DAN.md.
    python scripts/do_anh_dan.py C1:028_00 [--khung C01_B01_frame_000324] [--tin 1148] [--lop "long scratch"]
"""
import ast, json, sys
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from datetime import datetime
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
E95 = ROOT / "experiments/ALN-EXP-095_20261112_BAN_DO_DAC_TRUNG_DEPOSIT_HYDRO"
sys.path.insert(0, str(E95))
HY = ROOT / "data/raw/cableinspect_ad"
SO = ROOT / "docs/records/Andy_Note/SO_DO_ANH_ANDY_DAN.md"
M = ["L_tb", "L_p10", "L_p90", "ti_toi", "ti_sang", "b", "C", "dai_toi", "rong_dai", "nham", "canh", "coh", "lech_huong", "vien"]
TEN = {"L_tb": "L* tb", "L_p10": "L* p10 (tối nhất)", "L_p90": "L* p90 (sáng nhất)", "ti_toi": "tỉ lệ pixel tối", "ti_sang": "tỉ lệ pixel sáng",
       "b": "b* (vàng)", "C": "C* độ màu", "dai_toi": "dải tối dọc sợi", "rong_dai": "bề rộng dải tối", "nham": "độ nhám", "canh": "năng lượng cạnh",
       "coh": "coh đồng hướng vân", "lech_huong": "lệch hướng so sợi", "vien": "lệch viền (lõm +)"}
SO_SANH = [("Hydro", "long scratch"), ("Hydro", "bent strand"), ("Hydro", "broken strand"), ("Hydro", "crushed"), ("LineVue", "long scratch")]


def _attr(a):
    at = a.get("attributes", {})
    return at if isinstance(at, dict) else ast.literal_eval(at)


def khung_cua_vet(cap, an, lop, chi_khung=None):
    d = json.loads((HY / f"cable_{cap}.json").read_text(encoding="utf-8"))
    cat = {c["id"]: c["name"] for c in d["categories"]}; im = {i["id"]: i["file_name"] for i in d["images"]}
    s = json.loads((HY / f"cable_{cap}_seg.json").read_text(encoding="utf-8"))
    ims = {str(i["id"]): i["file_name"] for i in s["images"]}
    from pycocotools import mask as MU
    seg = {}
    for a in s["annotations"]:
        if _attr(a).get("anomaly_id") != an or cat[int(a["category_id"])] != lop:
            continue
        sg = a["segmentation"] if isinstance(a["segmentation"], dict) else ast.literal_eval(a["segmentation"])
        seg[ims[str(a["image_id"])]] = MU.frPyObjects(sg, *sg["size"]) if isinstance(sg["counts"], list) else sg
    theo_anh = defaultdict(list)
    for a in d["annotations"]:
        at = _attr(a)
        theo_anh[im[a["image_id"]]].append({"lop": cat[a["category_id"]], "box": [float(v) for v in a["bbox"]], "vet": f"C{cap}:{at.get('anomaly_id')}",
                                            "an": at.get("anomaly_id"), "muc": at.get("gradation")})
    K = []
    for f, bs in sorted(theo_anh.items()):
        dich = [b | {"seg": seg.get(f)} for b in bs if b["an"] == an and b["lop"] == lop]
        if not dich or (chi_khung and Path(f).stem != chi_khung):
            continue
        K.append({"bo": "Hydro", "path": str(HY / f), "cap": cap, "video": f"C{cap}:" + Path(f).parts[-2], "boxes": bs, "dich": dich})
    return K


def chuan_va_phan_bo():
    D = json.loads((ROOT / "runs/ALN-EXP-095/do.json").read_text(encoding="utf-8"))
    nen_v = defaultdict(lambda: defaultdict(list))
    for r in D["vet"]:
        for z in r["nen"]:
            for m in M:
                if z.get(m) is not None:
                    nen_v[(r["bo"], r["video"])][m].append(z[m]); nen_v[(r["bo"], "*")][m].append(z[m])
    CH = {k: {m: (float(np.median(v)), max(float(np.median(np.abs(np.asarray(v) - np.median(v)))), 0.5 * float(np.std(v)), 1e-6)) for m, v in dd.items()}
          for k, dd in nen_v.items()}

    def zf(bo, video, m, x):
        if x is None:
            return None
        c = CH.get((bo, video)) if len(nen_v[(bo, video)][m]) >= 10 else None
        c = (c or CH[(bo, "*")]).get(m)
        return (x - c[0]) / c[1] if c else None
    V = defaultdict(lambda: defaultdict(list))
    for r in D["vet"]:
        for m in M:
            for vung in ("vung", "seg"):
                if r.get(vung):
                    z = zf(r["bo"], r["video"], m, r[vung].get(m))
                    if z is not None:
                        V[(r["bo"], r["lop"], r["vet"], vung)][m].append(z)
    PB = defaultdict(lambda: defaultdict(list))  # (bo, lop, vung) -> m -> [z trung vị mỗi vết]
    for (bo, lop, vet, vung), dd in V.items():
        for m, x in dd.items():
            PB[(bo, lop, vung)][m].append(float(np.median(x)))
    return zf, PB


def main():
    a = sys.argv[1:]; vet = a[0]; cap, an = vet[1:].split(":")
    lop = a[a.index("--lop") + 1] if "--lop" in a else "long scratch"
    kh = a[a.index("--khung") + 1] if "--khung" in a else None
    tin = a[a.index("--tin") + 1] if "--tin" in a else "?"
    import do_dac_trung as DD
    K = khung_cua_vet(int(cap), an, lop, kh)
    with ProcessPoolExecutor(max_workers=8) as ex:
        R = [r for x in ex.map(DD.do_khung, K) if x for r in x["vet"]]
    zf, PB = chuan_va_phan_bo()
    Z = {"vung": defaultdict(list), "seg": defaultdict(list)}
    for r in R:
        for m in M:
            for vung in ("vung", "seg"):
                if r.get(vung):
                    z = zf("Hydro", r["video"], m, r[vung].get(m))
                    if z is not None:
                        Z[vung][m].append(z)
    n_seg = sum(1 for r in R if r.get("seg"))
    dong = [f"\n## {datetime.now():%Y-%m-%d %H:%M} · Tin #{tin} · Hydro {lop} **C{cap}_{an}**" + (f" · khung {kh}" if kh else " · mọi khung"),
            f"Đo {len(R)} khung ({n_seg} có mask chuyên gia) · z so nền cùng video (thước EXP-095). Ô = trung vị [p10 … p90] các khung; cột so sánh = **trung vị z các vết** của lớp đó (box) — lấy từ EXP-095 (sơ bộ, CA-047).\n",
            "| Chỉ tiêu | **Vết này — box** | **Vết này — mask** | scratch Hydro (24) | bent Hydro | broken Hydro | crushed Hydro | scratch LineVue |",
            "|---|---|---|---|---|---|---|---|"]
    def o(x):
        if not x:
            return "—"
        x = np.asarray(x); return f"{np.median(x):+.2f} [{np.percentile(x, 10):+.1f} … {np.percentile(x, 90):+.1f}]"
    for m in M:
        ss = []
        for bo, l in SO_SANH:
            x = PB.get((bo, l, "vung"), {}).get(m)
            ss.append(f"{np.median(x):+.2f}" if x else "—")
        dong.append(f"| {TEN[m]} | {o(Z['vung'][m])} | {o(Z['seg'][m])} | " + " | ".join(ss) + " |")
    txt = "\n".join(dong) + "\n"
    print(txt)
    if not SO.exists():
        SO.write_text("# Sổ đo ảnh Andy dán (ALN-278, Andy Tin #1149: \"đo lại ngay từng ảnh khi andy dán và ghi ngay số liệu vào tìm sự khác biệt\")\n"
                      "Sinh bằng `python scripts/do_anh_dan.py`. z > 0 = cao hơn nền cáp lành cùng video. Thước + chuẩn hoá: ALN-EXP-095.\n", encoding="utf-8")
    with open(SO, "a", encoding="utf-8") as f:
        f.write(txt)


if __name__ == "__main__":
    main()
