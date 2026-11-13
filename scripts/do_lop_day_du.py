"""ALN-278 (Andy Tin #1152 "đo thêm mẫu để có số liệu thống kê chính xác") — đo ĐỦ MỌI KHUNG mọi vết một lớp Hydro
(EXP-095 chỉ ≤ 4 khung / vết), cùng thước EXP-095, box + mask chuyên gia → runs/ALN-278/<lop>_hydro_day_du.json,
rồi so theo BOX (từng box) với LineVue cùng lớp (runs/ALN-EXP-095/do.json) → bảng ghi nối SO_DO_ANH_ANDY_DAN.md.
    python scripts/do_lop_day_du.py "long scratch"
"""
import json, sys
from concurrent.futures import ProcessPoolExecutor
from datetime import datetime
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / "scripts"))
import do_anh_dan as A
sys.path.insert(0, str(A.E95))
HY = ROOT / "data/raw/cableinspect_ad"
OUT = ROOT / "runs/ALN-278"; OUT.mkdir(parents=True, exist_ok=True)


def main():
    lop = sys.argv[1]
    import do_dac_trung as DD
    vets = set()
    for cap in (1, 2, 3):
        d = json.loads((HY / f"cable_{cap}.json").read_text(encoding="utf-8"))
        cat = {c["id"]: c["name"] for c in d["categories"]}
        for a in d["annotations"]:
            if cat[a["category_id"]] == lop:
                vets.add((cap, A._attr(a).get("anomaly_id")))
    K = [k for cap, an in sorted(vets) for k in A.khung_cua_vet(cap, an, lop)]
    print(lop, len(vets), "vết ·", len(K), "khung", flush=True)
    with ProcessPoolExecutor(max_workers=8) as ex:
        R = [r for x in ex.map(DD.do_khung, K, chunksize=4) if x for r in x["vet"]]
    tep = OUT / f"{lop.replace(' ', '_')}_hydro_day_du.json"
    tep.write_text(json.dumps(R, ensure_ascii=False), encoding="utf-8")
    zf, _ = A.chuan_va_phan_bo()
    D = json.loads((ROOT / "runs/ALN-EXP-095/do.json").read_text(encoding="utf-8"))
    LV = [r for r in D["vet"] if r["bo"] == "LineVue" and r["lop"] == lop]

    def z(rs, bo, vung, m):
        return np.array([v for r in rs if r.get(vung) for v in [zf(bo, r["video"], m, r[vung].get(m))] if v is not None])

    def o(x):
        return f"{np.median(x):+.2f} [{np.percentile(x, 10):+.1f} … {np.percentile(x, 90):+.1f}]" if len(x) else "—"
    n_seg = sum(1 for r in R if r.get("seg"))
    dong = [f"\n## {datetime.now():%Y-%m-%d %H:%M} · Tin #1152 · {lop} — Hydro ĐỦ MỌI KHUNG ({len(R)} box / {len(vets)} vết, {n_seg} có mask) ↔ LineVue ({len(LV)} box)",
            "Đơn vị = TỪNG BOX (không gộp vết). Ô = trung vị [p10 … p90] z so nền cùng video. Hàng cuối: lệch hướng tính bằng ĐỘ (°, chưa chuẩn hoá) + tỉ lệ box lệch > 15° so hướng sợi.\n",
            "| Chỉ tiêu | Hydro box | Hydro mask | LineVue box |", "|---|---|---|---|"]
    for m in A.M:
        if m == "vien":
            continue
        dong.append(f"| {A.TEN[m]} | {o(z(R, 'Hydro', 'vung', m))} | {o(z(R, 'Hydro', 'seg', m))} | {o(z(LV, 'LineVue', 'vung', m))} |")
    def deg(rs, vung):
        x = np.array([r[vung]["lech_huong"] for r in rs if r.get(vung) and r[vung].get("lech_huong") is not None])
        return f"{np.median(x):.1f}° [{np.percentile(x, 10):.1f} … {np.percentile(x, 90):.1f}] · > 15°: {100 * (x > 15).mean():.0f} %" if len(x) else "—"
    dong.append(f"| lệch hướng (độ) | {deg(R, 'vung')} | {deg(R, 'seg')} | {deg(LV, 'vung')} |")
    txt = "\n".join(dong) + "\n"; print(txt)
    with open(A.SO, "a", encoding="utf-8") as f:
        f.write(txt)


if __name__ == "__main__":
    main()
