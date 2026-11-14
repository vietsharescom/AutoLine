"""EXP-072 bước 3 (README §2) — AUC vùng li ti ↔ vết rời với NHÃN ANDY (Tin #1498), dùng lại số đo runs/ALN-EXP-072/ket_qua.json
(QĐ 227 — không đo lại). Gộp ô trùng vết (3 / 23 / 31 = 1 vết, Andy xác nhận) → 1 mẫu. KTC 95 % bootstrap theo VIDEO (2.000 lần).

  python experiments/ALN-EXP-072_20261110_VUNG_SCRATCH_DAY_DAC/phan_tich_andy.py

Ra: runs/ALN-EXP-072/ket_qua_andy.json · figs/andy_phan_bo.png · ghi nhãn vào figs/andy_cham_vung_roi.csv + _ANDY.xlsx (sheet Chấm).
"""
import csv
import json
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
FIG = HERE / "figs"
OUT = ROOT / "runs/ALN-EXP-072"
SEED = 20261114
DT = ["so_vet", "mat_do", "phu_dt", "kc_nn", "huong_tb", "phan_tan", "phu_ngang"]
TEN = {"so_vet": "số vết tối trong box", "mat_do": "mật độ vết (vết / sợi²)", "phu_dt": "phủ diện tích", "kc_nn": "khoảng cách vết gần nhất (sợi)",
       "huong_tb": "hướng trung vị (°)", "phan_tan": "phân tán hướng (0–1)", "phu_ngang": "phủ ngang (số làn sợi / bề rộng)"}

# Nhãn Andy Tin #1498 (nguyên văn): "THEO ĐỊNH NGHĨA THÌ CHỈ CÓ V: ô 1, ô 22 … ô 24 CŨNG NHÓM HƠN 6 VẾT LITI, 27 … DEPOSIT CHỨ KHÔNG
# PHẢI SCRATCH. VÀ NÓ LÀ VÙNG VẾT LITI. 29 LÀ VÙNG LITI. CHÍNH XÁC ô 3, 23 và 31 là cùng một vết" → ô còn lại = R.
V = {1, 22, 24, 27, 29}
GHI_CHU = {1: "V rõ", 22: "V rõ", 24: "V — nhóm > 6 vết li ti", 27: "V — lớp hiện tại scratch; bản chất quan sát deposit overheating, chưa chuyển (Andy Tin #1504)",
           29: "V", 3: "cùng vết với 23, 31", 23: "cùng vết với 3, 31", 31: "cùng vết với 3, 23"}
TRUNG = {23: 3, 31: 3}          # ô → ô đại diện


def auc(p, n):
    p, n = np.asarray(p, float), np.asarray(n, float)
    p, n = p[np.isfinite(p)], n[np.isfinite(n)]
    if len(p) < 3 or len(n) < 3:
        return None
    return float((p[:, None] > n[None, :]).mean() + 0.5 * (p[:, None] == n[None, :]).mean())


def ghi_nhan():
    rows = list(csv.DictReader(open(FIG / "andy_cham_vung_roi.csv", encoding="utf-8")))
    for r in rows:
        o = int(r["o"])
        r["andy_V_R"] = "V" if o in V else "R"
    try:
        with open(FIG / "andy_cham_vung_roi.csv", "w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
            w.writeheader()
            w.writerows(rows)
    except PermissionError:
        print("⚠️ CSV đang mở — chưa ghi nhãn vào csv")
    from openpyxl import load_workbook
    p = FIG / "andy_cham_vung_roi_ANDY.xlsx"
    wb = load_workbook(p)
    ws = wb["Chấm"]
    for row in ws.iter_rows(min_row=3):
        try:
            o = int(str(row[0].value))
        except (TypeError, ValueError):
            continue
        row[3].value = "V" if o in V else "R"
        row[4].value = (GHI_CHU.get(o, "") + " · Andy Tin #1498").strip(" ·")
    try:
        wb.save(p)
    except PermissionError:
        print("⚠️ xlsx đang mở — chưa ghi nhãn vào xlsx")
    return rows


def phan_tich(rows, bo_deposit=False):
    kq = {b["id"]: b for b in json.loads((OUT / "ket_qua.json").read_text(encoding="utf-8"))["box_linevue"]}
    mau = []
    for r in rows:
        o = int(r["o"])
        if o in TRUNG or (bo_deposit and o == 27):
            continue
        b = kq.get(r["id"])
        if not b or "toi" not in b:
            continue
        mau.append({"o": o, "id": r["id"], "video": r["video"], "nhan": "V" if o in V else "R", "toi": b["toi"]})
    rng = np.random.default_rng(SEED)
    vids = sorted({m["video"] for m in mau})
    ket = {"n": {"V": sum(m["nhan"] == "V" for m in mau), "R": sum(m["nhan"] == "R" for m in mau), "video": len(vids)}, "dac_trung": {}}
    for d in DT:
        pv = [m["toi"][d] for m in mau if m["nhan"] == "V"]
        pr = [m["toi"][d] for m in mau if m["nhan"] == "R"]
        a = auc(pv, pr)
        if a is None:
            continue
        bs = []
        for _ in range(2000):
            s = rng.choice(vids, size=len(vids))
            sel = [m for v in s for m in mau if m["video"] == v]
            b_ = auc([m["toi"][d] for m in sel if m["nhan"] == "V"], [m["toi"][d] for m in sel if m["nhan"] == "R"])
            if b_ is not None:
                bs.append(b_)
        lo, hi = float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))
        q = lambda x: [round(float(v), 3) for v in np.nanpercentile(np.asarray(x, float), [10, 50, 90])] if np.isfinite(np.asarray(x, float)).any() else None
        dat = (a >= 0.75 and lo > 0.5) or (a <= 0.25 and hi < 0.5)
        ket["dac_trung"][d] = {"ten": TEN[d], "auc": round(a, 3), "ktc95": [round(lo, 3), round(hi, 3)], "dat": dat,
                               "V_p10_p50_p90": q(pv), "R_p10_p50_p90": q(pr), "V_tung_o": {m["o"]: (round(m["toi"][d], 3) if np.isfinite(m["toi"][d]) else None) for m in mau if m["nhan"] == "V"}}
    return ket, mau


def ve(mau, ket):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    ds = [d for d in DT if d in ket["dac_trung"]]
    f, ax = plt.subplots(1, len(ds), figsize=(3.1 * len(ds), 3.6))
    for a, d in zip(np.atleast_1d(ax), ds):
        for n, c, x0 in (("R", "tab:blue", 0), ("V", "tab:red", 1)):
            y = [m["toi"][d] for m in mau if m["nhan"] == n and np.isfinite(m["toi"][d])]
            a.scatter(np.full(len(y), x0) + np.random.default_rng(1).uniform(-0.12, 0.12, len(y)), y, s=18, c=c, alpha=0.7)
        for m in mau:
            if m["nhan"] == "V" and np.isfinite(m["toi"][d]):
                a.annotate(str(m["o"]), (1.15, m["toi"][d]), fontsize=7)
        k = ket["dac_trung"][d]
        a.set_xticks([0, 1]); a.set_xticklabels([f"R ({ket['n']['R']})", f"V ({ket['n']['V']})"])
        a.set_title(f"{k['ten']}\nAUC {k['auc']} [{k['ktc95'][0]}–{k['ktc95'][1]}]", fontsize=8)
    f.suptitle("EXP-072 — vùng li ti (V, đỏ, số = ô) ↔ vết rời (R, xanh) · nhãn Andy Tin #1498 · số đo vết tối có sẵn", fontsize=10)
    f.tight_layout()
    f.savefig(FIG / "andy_phan_bo.png", dpi=90)
    plt.close(f)


def main():
    rows = ghi_nhan()
    ket, mau = phan_tich(rows)
    ket_bo27, _ = phan_tich(rows, bo_deposit=True)
    out = {"nhan_andy": {"V": sorted(V), "trung_vet": "3 = 23 = 31", "o27": "deposit, không phải scratch"},
           "chinh": ket, "bo_o27_deposit": ket_bo27}
    (OUT / "ket_qua_andy.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    ve(mau, ket)
    for ten, k in (("chính (gồm 27)", ket), ("bỏ 27 deposit", ket_bo27)):
        print(ten, k["n"])
        for d, x in k["dac_trung"].items():
            print(f"  {d:10s} AUC {x['auc']:.3f} [{x['ktc95'][0]:.3f}–{x['ktc95'][1]:.3f}] {'ĐẠT' if x['dat'] else ''}  V {x['V_p10_p50_p90']}  R {x['R_p10_p50_p90']}")


if __name__ == "__main__":
    main()
