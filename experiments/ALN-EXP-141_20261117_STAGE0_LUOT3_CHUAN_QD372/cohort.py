"""ALN-EXP-141 — chạy TOÀN HỆ THỐNG Stage 0 trên cohort X140F (917 ảnh, README §2 "máy chạy cả cohort — chỉ báo phân bố") · Andy Tin #2381
"chạy toàn hệ thống stage 0 và chỉnh dần, không ngồi đây chờ".

Dùng lại (QĐ 227 / 339): nháp B `runs/STAGE1/lo_X140F/nhap.json` + đo vết SAM 3 `runs/ALN-EXP-140/vet_full.json` (cùng code do_full_v5,
nhap sha khớp — kiểm) · lớp v0.5 có sẵn trong vet_full (bộ gọi lớp goi_lop_full sha 01c73e0c). Áp MỚI (đọc YAML, ap_chuan):
lớp sau chặn ABRASION · cờ Ngưỡng 1 (≥ 88) · cờ Ngưỡng 2 (QĐ 368 theo lớp) · **luật 3 vùng QĐ 380** · vùng ABRASION pixel sáng (px / sợi theo cáp).
Ra: runs/ALN-EXP-141/cohort/ket_qua_cohort.json + hinh_cohort.png · không nhãn người → chỉ phân bố (box / ảnh mỗi vùng = ước công người). 0 USD, CPU.
    python scripts/run_exp.py ALN-EXP-141 --parent-run-id … -- python experiments/ALN-EXP-141_…/cohort.py
"""
import hashlib
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

import cv2
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
from autoline import ap_chuan as A  # noqa: E402

LO = ROOT / "runs/STAGE1/lo_X140F"
VET = ROOT / "runs/ALN-EXP-140/vet_full.json"
KHO = ROOT / "data/raw/linevue"
OUT = ROOT / "runs/ALN-EXP-141/cohort"


def sha(p, n=12):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()[:n]


def main():
    import yaml
    ck = A.doc_chuan()
    v = json.loads(VET.read_text(encoding="utf-8"))
    if v["nhap_sha256"][:12] != sha(LO / "nhap.json"):
        raise SystemExit("[cohort] vet_full không cùng nháp X140F hiện tại — dừng")
    ds = json.loads((LO / "danh_sach.json").read_text(encoding="utf-8"))["anh"]
    nh = json.loads((LO / "nhap.json").read_text(encoding="utf-8"))
    nbox = Counter(b["frame"] for b in nh["box"])
    B = defaultdict(list)
    for r in v["vet"]:
        B[r["box"]].append(r)
    lc = yaml.safe_load((ROOT / "configs/stage1_nhap.yaml").read_text(encoding="utf-8"))["gop_vet_dai"]["loai_cap"]
    anh = []
    for j, a in enumerate(ds):
        ma = a["ma"]
        q = LO / "dai_cap" / "mask" / f"{ma}.png"
        im = cv2.imdecode(np.fromfile(str(KHO / a["path"]), np.uint8), 1)
        cap0 = (cv2.imread(str(q), 0) > 0) if q.exists() else np.ones(im.shape[:2], bool)
        rong = int(cap0.any(0).sum()) if cap0.any() else 0
        loai = next((r["loai"] for r in lc if r["dai_min"] <= rong < r["dai_max"]), None)
        vung = A.vung_abrasion(im, A.co_mask(cap0, ck), ck, A.soi_px(loai, ck, "theo_cap"))
        dem = Counter()
        lop_dem = Counter()
        for i in range(nbox.get(ma, 0)):
            vs = B.get(f"{ma}#{i}", [])
            big = max(vs, key=lambda r: r["dt"]) if vs else None
            lop = A.lop_sau_chan(big["lop"] if big else "UNCERTAIN", big, ck) if big else "UNCERTAIN"
            lop = "UNCERTAIN" if lop == "CHUA_RO" else lop
            lop_dem[lop] += 1
            dem["box"] += 1
            dem["co_n1"] += A.la_loi(vs, ck, "qd372")[0] if vs else 0
            dem["co_n2"] += A.la_loi(vs, ck, "qd368", lop)[0] if vs else 0
            dem[A.vung_ba(vs, ck)[0]] += 1
        anh.append({"ma": ma, "video": a["run"], "thu_muc": a["thu_muc"], "cap": loai, "vung_abrasion": len(vung), "lop": dict(lop_dem), **dem})
        if (j + 1) % 100 == 0:
            print(f"  {j + 1} / {len(ds)}", flush=True)
    tong = {}
    for tm in ("good", "anomaly", "tat_ca"):
        s = [r for r in anh if tm == "tat_ca" or r["thu_muc"] == tm]
        n = len(s)
        f = lambda k: round(sum(r.get(k, 0) for r in s) / n, 2)
        tong[tm] = {"anh": n, "box_tb": f("box"), "co_n1_tb": f("co_n1"), "co_n2_tb": f("co_n2"),
                    "chac_chap_nhan_tb": f("chac_chap_nhan"), "co_nguoi_quyet_tb": f("co_nguoi_quyet"), "chac_loi_tb": f("chac_loi"),
                    "vung_abrasion_tb": f("vung_abrasion"),
                    "anh_co_chac_loi": sum(r.get("chac_loi", 0) > 0 for r in s), "anh_khong_box_can_xem": sum(r.get("co_nguoi_quyet", 0) + r.get("vung_abrasion", 0) == 0 for r in s)}
    theo_cap = {c: {"anh": sum(r["cap"] == c for r in anh),
                    "co_nguoi_quyet_tb": round(np.mean([r.get("co_nguoi_quyet", 0) for r in anh if r["cap"] == c] or [0]), 2),
                    "chac_loi_tb": round(np.mean([r.get("chac_loi", 0) for r in anh if r["cap"] == c] or [0]), 2)}
                for c in sorted({r["cap"] for r in anh if r["cap"]})}
    out = {"exp": "ALN-EXP-141 cohort X140F (Andy Tin #2381)", "nguon": {"vet_full": sha(VET), "nhap": sha(LO / "nhap.json"), "chuan": ck["_sha256"][:12]},
           "nguong": {"n1": ck["buoc_2_la_loi"]["nguong"], "n2": ck["buoc_2_la_loi_qd368"]["nguong_theo_lop"],
                      "ba_vung": {k: ck["buoc_2_ba_vung_tam"][k] for k in ("chi_tieu", "chac_chap_nhan_duoi", "chac_loi_tren")}},
           "tong": tong, "theo_cap": theo_cap, "anh": anh}
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "ket_qua_cohort.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    hinh(anh)
    print(json.dumps({k: out[k] for k in ("nguong", "tong", "theo_cap")}, ensure_ascii=False, indent=1))


def hinh(anh):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(figsize=(8, 3.6))
    nhom = [("chac_chap_nhan", "chắc chấp nhận (máy cho qua)", "#9e9e9e"), ("co_nguoi_quyet", "cờ — người quyết", "#f9a825"),
            ("chac_loi", "chắc lỗi (người kiểm mẫu)", "#c62828")]
    x = np.arange(2)
    day = np.zeros(2)
    for k, ten, mau in nhom:
        vals = np.array([np.mean([r.get(k, 0) for r in anh if r["thu_muc"] == tm]) for tm in ("good", "anomaly")])
        ax.bar(x, vals, bottom=day, color=mau, label=ten)
        for xi, (b, v_) in enumerate(zip(day, vals)):
            if v_ > 0.25:
                ax.text(xi, b + v_ / 2, f"{v_:.1f}", ha="center", va="center", fontsize=9)
        day += vals
    ax.set_xticks(x, [f"good ({sum(r['thu_muc'] == 'good' for r in anh)} ảnh)", f"anomaly ({sum(r['thu_muc'] == 'anomaly' for r in anh)} ảnh)"])
    ax.set_ylabel("box / ảnh")
    ax.set_title("Cohort X140F 917 ảnh — luật 3 vùng (QĐ 380, số TẠM): box mỗi ảnh theo vùng", fontsize=10)
    ax.legend(fontsize=8, loc="upper right")
    fig.tight_layout()
    fig.savefig(OUT / "hinh_cohort.png", dpi=120)


if __name__ == "__main__":
    main()
