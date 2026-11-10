"""ALN-EXP-065 — Andy chia lại nhóm bộ ảnh cắt sạch (phiên 32): khoá ảnh chụp + đo đặc tính theo nhóm mới.

1. Khoá: thư mục hiện tại của mỗi ảnh trong runs/ALN-EXP-065/cat_chuan = nhãn Andy mới → nhom_andy_v1_20261109.csv
2. Đo 16 đặc tính box (9 cũ + 7 bề mặt, REF-018 dac_tinh_be_mat.do_vung) trên ẢNH GỐC + box gốc (không trên ảnh cắt).
3. Mỗi nhóm: trung vị (p10–p90) · cặp nhóm: AUC nhãn CŨ vs nhãn MỚI (cùng ảnh) · ảnh Andy chuyển: số đo gần nhóm mới hơn nhóm cũ?
CPU, 0 USD. Không dùng nhãn LineVue v1.5 (QĐ 92). Không đặt ngưỡng (khảo sát).
"""
from __future__ import annotations

import csv
import hashlib
import importlib.util
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
EXP = Path(__file__).resolve().parent
CC = ROOT / "runs/ALN-EXP-065/cat_chuan"
sys.path.insert(0, str(ROOT / "docs/records/references/ALN-REF-018"))
import dac_tinh_be_mat as BM  # noqa: E402
import tach_crushed_scratch as TC  # noqa: E402

DTS = BM.CU + list(BM.MOI)
MIN_NHOM = 10


def _kho() -> Path:
    sp = importlib.util.spec_from_file_location("hinh_ten", ROOT / "experiments/ALN-EXP-039_20261106_GPT_GOI_TEN_HYDRO/hinh_ten.py")
    HT = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(HT)
    return Path(HT.KS.KHO)


def khoa(ban="v3"):
    """Đọc bản KHOÁ nhóm Andy (không đọc thư mục sống). CA-042 (phiên 33): bản cũ tự ghi đè v1 theo thư mục hiện tại →
    lẫn thay đổi Andy làm sau. Nay: v1 / v2 đã có → chỉ đọc; v1 chưa có → tạo từ thư mục (lần đầu)."""
    tep = {"v1": EXP / "nhom_andy_v1_20261109.csv", "v2": EXP / "nhom_andy_v2_20261110.csv", "v3": EXP / "nhom_andy_v3_20261110.csv"}[ban]
    for lui in ("v3", "v2", "v1"):   # bản yêu cầu chưa có → lùi về bản cũ hơn
        if tep.exists():
            break
        tep = EXP / {"v3": "nhom_andy_v3_20261110.csv", "v2": "nhom_andy_v2_20261110.csv", "v1": "nhom_andy_v1_20261109.csv"}[lui]
    if tep.exists():
        with open(tep, encoding="utf-8-sig") as f:
            dong = list(csv.DictReader(f))
        for r in dong:
            r["doi"] = r["doi"] == "True"
        return dong, hashlib.sha256(tep.read_bytes()).hexdigest()
    goc = {Path(r["tep"]).name: r for r in csv.DictReader(open(CC / "chi_muc.csv", encoding="utf-8-sig"))}
    dong = []
    for p in sorted(CC.rglob("*.png")):
        r = goc[p.name]
        dong.append(r | {"nhom_cu": Path(r["tep"]).parent.name, "nhom_andy": p.parent.name,
                         "doi": Path(r["tep"]).parent.name != p.parent.name})
    ra = EXP / "nhom_andy_v1_20261109.csv"
    with open(ra, "x", encoding="utf-8-sig", newline="") as f:   # "x": không bao giờ ghi đè
        w = csv.DictWriter(f, fieldnames=list(dong[0]))
        w.writeheader()
        w.writerows(dong)
    return dong, hashlib.sha256(ra.read_bytes()).hexdigest()


def do(dong):
    kho = _kho()
    theo_anh = defaultdict(list)
    for r in dong:
        p = (ROOT / "data/raw/linevue" / r["anh_goc"]) if r["nguon"].startswith("EXP-045") else (kho / r["anh_goc"])
        theo_anh[p].append(r)
    for p, rs in theo_anh.items():
        g, rgb = BM._nap(p)
        for r in rs:
            f = BM.do_vung(g, rgb, tuple(json.loads(r["box"])), float(r["soi_px_goc"]))
            r["f"] = f
    return [r for r in dong if r.get("f")]


def _manh(a):
    return None if a is None else round(max(a, 1 - a), 3)


def tom(ds):
    nhom = defaultdict(list)
    for r in ds:
        nhom[r["nhom_andy"]].append(r)
    ket = {"so": {k: len(v) for k, v in nhom.items()}, "theo_nhom": {}, "cap": {}, "chuyen": {}}
    for k, v in nhom.items():
        ket["theo_nhom"][k] = {d: BM.KS._pct([x["f"][d] for x in v]) for d in DTS}
    lon = sorted(k for k, v in nhom.items() if len(v) >= MIN_NHOM and k != "o_F_EXP045")
    # cặp: độ tách mạnh nhất (max(AUC, 1 − AUC)) với nhãn CŨ vs MỚI trên cùng ảnh
    for i, a in enumerate(lon):
        for b in lon[i + 1:]:
            hang = {}
            for d in DTS:
                moi = TC.auc([x["f"][d] for x in ds if x["nhom_andy"] == a], [x["f"][d] for x in ds if x["nhom_andy"] == b])
                cu = TC.auc([x["f"][d] for x in ds if x["nhom_cu"] == a], [x["f"][d] for x in ds if x["nhom_cu"] == b])
                hang[d] = {"moi": _manh(moi), "cu": _manh(cu)}
            top = sorted(hang, key=lambda d: -(hang[d]["moi"] or 0))[:3]
            ket["cap"][f"{a} ↔ {b}"] = {"top3_moi": {d: hang[d] for d in top},
                                        "tot_nhat_moi": hang[top[0]]["moi"],
                                        "tot_nhat_cu": max((h["cu"] or 0) for h in hang.values())}
    # ảnh chuyển: gần nhóm mới hơn nhóm cũ? (tham chiếu = ảnh KHÔNG chuyển; chuẩn hoá theo IQR toàn bộ)
    on = [x for x in ds if not x["doi"]]
    iqr = {d: (np.subtract(*np.percentile([x["f"][d] for x in ds], [75, 25])) or 1.0) for d in DTS}
    med = {k: {d: float(np.median([x["f"][d] for x in on if x["nhom_andy"] == k])) for d in DTS}
           for k in {x["nhom_andy"] for x in on}}
    for x in ds:
        if not x["doi"] or x["nhom_cu"] not in med or x["nhom_andy"] not in med or x["nhom_cu"] == "o_F_EXP045":
            continue
        a, b = x["nhom_cu"], x["nhom_andy"]
        d_cu = np.mean([abs(x["f"][d] - med[a][d]) / iqr[d] for d in DTS])
        d_moi = np.mean([abs(x["f"][d] - med[b][d]) / iqr[d] for d in DTS])
        ket["chuyen"][x["id"]] = {"cu": a, "moi": b, "kc_cu": round(float(d_cu), 2), "kc_moi": round(float(d_moi), 2),
                                  "gan_moi_hon": bool(d_moi < d_cu)}
    v = list(ket["chuyen"].values())
    ket["chuyen_tong"] = {"so": len(v), "gan_moi_hon": sum(z["gan_moi_hon"] for z in v),
                          "theo_huong": {f"{a}→{b}": f"{sum(z['gan_moi_hon'] for z in v if z['cu'] == a and z['moi'] == b)}/"
                                                     f"{sum(1 for z in v if z['cu'] == a and z['moi'] == b)}"
                                         for a, b in Counter((z['cu'], z['moi']) for z in v)}}
    return ket


def ve(ds, ket):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    nh = [k for k in ["abrasion", "long_scratch", "gouge_nick", "deposit", "welded_strand"] if ket["so"].get(k, 0) >= MIN_NHOM]
    chon = ["coh", "bong_min", "chenh_sang", "do_nham", "dai_tren_rong", "khoi_toi"]
    fig, axs = plt.subplots(2, 3, figsize=(16, 8.5))
    for ax, d in zip(axs.ravel(), chon):
        dl = [[x["f"][d] for x in ds if x["nhom_andy"] == k and not x["doi"]] for k in nh]
        ax.boxplot(dl, showfliers=False)
        for i, k in enumerate(nh, 1):
            mv = [x["f"][d] for x in ds if x["nhom_andy"] == k and x["doi"]]
            ax.scatter(np.full(len(mv), i) + np.random.default_rng(0).uniform(-.15, .15, len(mv)), mv,
                       c="red", s=18, zorder=3, label="ảnh Andy chuyển vào" if i == 1 else None)
        ax.set_xticks(range(1, len(nh) + 1), [f"{k}\n(n={ket['so'][k]})" for k in nh], fontsize=8)
        ax.set_title(f"{d} — {BM.MOI.get(d, (d,))[0] if d in BM.MOI else d}", fontsize=9)
        ax.grid(alpha=.3)
    axs[0, 0].legend(fontsize=8)
    fig.suptitle("Nhóm Andy chia lại (09/11) — hộp = ảnh giữ nguyên nhóm · chấm đỏ = ảnh Andy chuyển vào nhóm đó", fontsize=11)
    fig.tight_layout()
    fig.savefig(EXP / "figs" / "nhom_andy_dac_tinh.png", dpi=110)
    plt.close(fig)


def main():
    dong, sha = khoa()
    ds = do(dong)
    ket = tom(ds)
    ket["khoa"] = {"tep": "nhom_andy_v1_20261109.csv", "sha256": sha, "so_anh": len(dong), "do_duoc": len(ds),
                   "doi_nhom": sum(r["doi"] for r in dong)}
    (ROOT / "runs/ALN-EXP-065").mkdir(parents=True, exist_ok=True)
    (ROOT / "runs/ALN-EXP-065/nhom_andy.json").write_text(json.dumps(ket, ensure_ascii=False, indent=1), encoding="utf-8")
    ve(ds, ket)
    print(json.dumps({k: ket[k] for k in ["khoa", "so", "chuyen_tong"]}, ensure_ascii=False, indent=1))
    for c, v in ket["cap"].items():
        print(c, "| moi", v["tot_nhat_moi"], "| cu", v["tot_nhat_cu"], "|", {d: h["moi"] for d, h in v["top3_moi"].items()})


if __name__ == "__main__":
    main()
