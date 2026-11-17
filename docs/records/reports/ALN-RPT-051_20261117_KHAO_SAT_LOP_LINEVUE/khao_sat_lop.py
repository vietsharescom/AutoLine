"""ALN-RPT-051 · T50 (QĐ 374 / 375, Andy Tin #2208 / #2223) — KHẢO SÁT LỚP LINEVUE: số lớp · loại · tên do dữ liệu LineVue quyết.

Phân tích lại 0 USD (QĐ 339) — KHÔNG chạy model mới:
  vào  runs/ALN-EXP-140/vet_full.json  (lô X140F: 917 ảnh đại diện LineVue đã lọc trùng khung, KHÔNG có `_14` TG · `_09` EF · E3 / Q4;
       6.852 vết = SAM 3 trong box nháp B, đủ đặc tính Sổ V3 dạng vết − vành `d_*` + cỡ theo sợi)
       runs/STAGE1/lo_X140F/nhap.json + danh_sach.json (toạ độ box + sha ảnh, ALN-DS-003 qua registry — kiểm sha khi cắt ảnh)
  làm  1) vector đặc tính mỗi vết (chỉ đặc tính đo, không dùng tên lớp máy) → chuẩn hoá trung vị / IQR, cắt ±5
       2) gom cụm KMeans (seed cố định) — chọn k theo silhouette trong 6–14, rồi Andy gộp / tách / đặt tên
       3) mỗi cụm: số vết · ảnh · video · tỉ lệ vết nằm trong ảnh ANOMALY (so nền chung) · lớp bộ gọi lớp v0.5 (chỉ để đối chiếu)
       4) tấm xem mỗi cụm: 12 vết gần tâm cụm, ưu tiên ảnh anomaly, khác video
  ra   figs/cum_XX.jpg · figs/tong_quan.png · ket_qua.json · KHAO_SAT_LOP_LINEVUE.xlsx
    python docs/records/reports/ALN-RPT-051_20261117_KHAO_SAT_LOP_LINEVUE/khao_sat_lop.py
"""
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
VET = ROOT / "runs/ALN-EXP-140/vet_full.json"
NHAP = ROOT / "runs/STAGE1/lo_X140F/nhap.json"
DS = ROOT / "runs/STAGE1/lo_X140F/danh_sach.json"
KHO = ROOT / "data/raw/linevue"
FIGS = HERE / "figs"
SEED = 20261117
DAC_TINH = ["d_L_tb", "d_L_p10", "d_L_p90", "d_ti_toi", "d_ti_sang", "d_a", "d_b", "d_C", "d_C_p90", "d_dai_toi", "d_rong_dai",
            "d_nham", "d_cham", "d_coh", "d_canh", "d_lech_huong"]
CO = ["rong_p90", "dt", "dai"]          # cỡ theo sợi → log


def vector(v):
    X = np.array([[e.get(k) if e.get(k) is not None else np.nan for k in DAC_TINH] +
                  [np.log1p(max(e.get(k) or 0.0, 0.0)) for k in CO] for e in v], dtype=float)
    med = np.nanmedian(X, 0)
    iqr = np.nanpercentile(X, 75, 0) - np.nanpercentile(X, 25, 0)
    iqr[iqr == 0] = 1.0
    Z = (X - med) / iqr
    Z = np.where(np.isnan(Z), 0.0, Z)
    return np.clip(Z, -5, 5)


def chon_k(Z):
    from sklearn.cluster import KMeans
    from sklearn.metrics import silhouette_score
    rng = np.random.default_rng(SEED)
    mau = rng.choice(len(Z), min(3000, len(Z)), replace=False)
    diem = {}
    for k in range(6, 15):
        lab = KMeans(k, n_init=10, random_state=SEED).fit_predict(Z)
        diem[k] = float(silhouette_score(Z[mau], lab[mau]))
    return max(diem, key=diem.get), diem


def box_theo_vet():
    d = json.loads(NHAP.read_text(encoding="utf-8"))
    theo = {}
    for b in d["box"]:
        theo.setdefault(b["frame"], []).append(b["points"])
    return theo


def tam_xem(cum, idx_chon, v, boxes, anh, out):
    from PIL import Image, ImageDraw
    o = []
    for i in idx_chon:
        e = v[i]
        ma, j = e["box"].split("#")
        x0, y0, x1, y1 = boxes[ma][int(j)]
        a = anh[ma]
        p = KHO / a["path"]
        b = p.read_bytes()
        if hashlib.sha256(b).hexdigest() != a["sha256"]:
            raise SystemExit(f"sha lệch {p}")            # CA-052: đọc qua registry, kiểm sha
        im = Image.open(p).convert("RGB")
        w, h = x1 - x0, y1 - y0
        m = max(w, h) * 0.6 + 20
        c = im.crop((max(x0 - m, 0), max(y0 - m, 0), min(x1 + m, im.width), min(y1 + m, im.height)))
        dr = ImageDraw.Draw(c)
        dr.rectangle([x0 - max(x0 - m, 0), y0 - max(y0 - m, 0), x1 - max(x0 - m, 0), y1 - max(y0 - m, 0)],
                     outline=(255, 60, 60) if e["thu_muc"] == "anomaly" else (60, 200, 60), width=3)
        c.thumbnail((220, 220))
        k = Image.new("RGB", (230, 250), "white")
        k.paste(c, ((230 - c.width) // 2, 5))
        ImageDraw.Draw(k).text((5, 230), f"{e['video'][-12:]} {e['thu_muc'][:4]} {e['lop'][:5]}", fill="black")
        o.append(k)
    cot = 6
    sheet = Image.new("RGB", (cot * 230, ((len(o) + cot - 1) // cot) * 250 + 30), "white")
    ImageDraw.Draw(sheet).text((8, 8), f"CUM {cum:02d} — khung do = anh anomaly, xanh = anh good · chu: video · thu muc · lop may v0.5",
                               fill="black")
    for n, k in enumerate(o):
        sheet.paste(k, ((n % cot) * 230, 30 + (n // cot) * 250))
    sheet.save(out, quality=88)


def main():
    from sklearn.cluster import KMeans
    v = json.loads(VET.read_text(encoding="utf-8"))["vet"]
    anh = {a["ma"]: a for a in json.loads(DS.read_text(encoding="utf-8"))["anh"]}
    boxes = box_theo_vet()
    Z = vector(v)
    k, diem = chon_k(Z)
    km = KMeans(k, n_init=20, random_state=SEED).fit(Z)
    lab = km.labels_
    nen_anom = float(np.mean([e["thu_muc"] == "anomaly" for e in v]))
    FIGS.mkdir(exist_ok=True)
    cum = []
    for c in range(k):
        ii = np.where(lab == c)[0]
        anom = [i for i in ii if v[i]["thu_muc"] == "anomaly"]
        dist = np.linalg.norm(Z[ii] - km.cluster_centers_[c], axis=1)
        thu_tu = ii[np.argsort(dist)]
        chon, vid = [], Counter()
        for uu_tien in (True, False):                     # ưu tiên ảnh anomaly, mỗi video ≤ 3
            for i in thu_tu:
                if len(chon) >= 12:
                    break
                if (v[i]["thu_muc"] == "anomaly") == uu_tien and i not in chon and vid[v[i]["video"]] < 3:
                    chon.append(int(i)); vid[v[i]["video"]] += 1
        tam_xem(c, chon, v, boxes, anh, FIGS / f"cum_{c:02d}.jpg")
        tam = {kk: float(np.median([v[i].get(kk) or 0 for i in ii])) for kk in ("rong_p90", "dt", "dai", "d_L_tb", "d_ti_sang",
                                                                                  "d_ti_toi", "d_C", "d_nham", "d_canh", "d_coh")}
        cum.append({"cum": c, "n_vet": int(len(ii)), "n_anh": len({v[i]["ma"] for i in ii}), "n_video": len({v[i]["video"] for i in ii}),
                    "n_vet_anomaly": len(anom), "ti_le_anomaly": round(len(anom) / len(ii), 3),
                    "nang_so_nen": round(len(anom) / len(ii) / nen_anom, 2),
                    "n_video_anomaly": len({v[i]["video"] for i in anom}),
                    "lop_may_v05": dict(Counter(v[i]["lop"] for i in ii).most_common()), "trung_vi": tam,
                    "tam_xem": f"figs/cum_{c:02d}.jpg", "vet_chon": [v[i]["box"] for i in chon]})
    cum.sort(key=lambda r: -r["ti_le_anomaly"])
    kq = {"t50": "ALN-RPT-051", "vao": {"vet_full": str(VET.relative_to(ROOT)), "n_vet": len(v), "n_anh": len(anh),
                                         "nen_ti_le_anomaly": round(nen_anom, 3)},
          "k": k, "silhouette": diem, "dac_tinh": DAC_TINH + [f"log1p({c})" for c in CO], "seed": SEED, "cum": cum}
    (HERE / "ket_qua.json").write_text(json.dumps(kq, ensure_ascii=False, indent=1), encoding="utf-8")
    try:
        import pandas as pd
        rows = [{**{x: r[x] for x in ("cum", "n_vet", "n_anh", "n_video", "n_vet_anomaly", "ti_le_anomaly", "nang_so_nen", "n_video_anomaly")},
                 **{f"tv_{a}": round(b, 3) for a, b in r["trung_vi"].items()},
                 "lop_may_v05": json.dumps(r["lop_may_v05"], ensure_ascii=False), "tam_xem": r["tam_xem"],
                 "TEN_ANDY": "", "GOP_VOI": "", "GHI_CHU": ""} for r in cum]
        pd.DataFrame(rows).to_excel(HERE / "KHAO_SAT_LOP_LINEVUE.xlsx", index=False)
    except Exception as ex:  # noqa: BLE001
        print("xlsx lỗi:", ex)
    ve_tong_quan(cum, nen_anom)
    print(f"k = {k} · silhouette {diem[k]:.3f} · {len(v)} vết · nền anomaly {nen_anom:.0%}")
    for r in cum:
        print(f"cụm {r['cum']:02d}: {r['n_vet']:5d} vết · {r['n_video']:2d} video · anomaly {r['ti_le_anomaly']:.0%} (x{r['nang_so_nen']}) · "
              f"rộng {r['trung_vi']['rong_p90']:.2f} sợi · dt {r['trung_vi']['dt']:.2f} · máy {list(r['lop_may_v05'])[:2]}")
    return 0


def ve_tong_quan(cum, nen):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(figsize=(10, 5))
    xs = [f"{r['cum']:02d}" for r in cum]
    ax.bar(xs, [r["ti_le_anomaly"] for r in cum], color=["#c0392b" if r["nang_so_nen"] >= 1.3 else "#7f8c8d" for r in cum])
    ax.axhline(nen, ls="--", color="black", lw=1)
    ax.text(len(xs) - 0.5, nen + 0.01, f"nền {nen:.0%}", ha="right", fontsize=8)
    for i, r in enumerate(cum):
        ax.text(i, r["ti_le_anomaly"] + 0.01, f"n={r['n_vet']}\n{r['n_video']}v", ha="center", fontsize=7)
    ax.set_ylabel("tỉ lệ vết nằm trong ảnh anomaly")
    ax.set_xlabel("cụm (xếp theo tỉ lệ anomaly)")
    ax.set_title("T50 — cụm vết LineVue theo đặc tính (917 ảnh, 0 USD) · đỏ = giàu anomaly ≥ 1,3 × nền")
    fig.tight_layout()
    fig.savefig(FIGS / "tong_quan.png", dpi=130)


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
