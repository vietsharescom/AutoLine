"""ALN-224 / 229 / 226 (Andy phiên 33): đo toàn bộ bộ ảnh Andy tự phân loại D:\\AutoLine\\Andy1011 (ảnh nguyên khung, KHÔNG box)
— Deposit 354 · Discoloration 40 · Shadow (Big strand 256 · Small cable 73 · Small strand 60) · space strand 2.

Mỗi ảnh (dùng ảnh GỐC trong data/raw/linevue — Andy1011 chỉ là bản copy để biết nhóm):
1. Mask dải cáp Qwen + SAM 3 (thiếu → GPU máy, 0 USD; 1 lần nạp model).
2. Đo pixel v3 cả dải cáp (ứng viên z ≥ 2,0) → mọi vết tối / sáng: tỉ lệ tương phản, diện tích / rộng / dài (sợi), cách mép.
3. Màu Lab (deposit_mau.do) cho ≤ 3 vết tối RÕ lớn nhất (để áp T2-S16).
4. Sàng lọc nâu đỏ (quet_nau_do.quet) cho cả ảnh.
Lưu từng ảnh: runs/ALN-EXP-065/andy1011/<stem>.json (chạy lại = bỏ qua ảnh đã có). Phân tích: andy1011_phan_tich.py.
Cờ tập để dành: E3 · Q4 · video _09 / _14 (chỉ báo riêng, không chọn ngưỡng trên đó). CPU (+ GPU mask), 0 USD.
"""
import json
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np
from scipy import ndimage as ndi

EXP = Path(__file__).resolve().parent
ROOT = EXP.parents[1]
sys.path.insert(0, str(EXP))
sys.path.insert(0, str(ROOT / "src"))
import nen_theo_soi_v3 as V3  # noqa: E402
import deposit_mau as DM  # noqa: E402
import quet_nau_do as Q  # noqa: E402
from autoline import be_rong_soi as BR  # noqa: E402

A = ROOT / "Andy1011"
LV = ROOT / "data/raw/linevue"
OUT = ROOT / "runs/ALN-EXP-065/andy1011"


def danh_sach():
    raw = {p.name: str(p.relative_to(LV)).replace("\\", "/") for p in LV.rglob("*.jpg")}
    nhom = defaultdict(list)
    for p in A.rglob("*.jpg"):
        nhom[raw[p.name]].append(str(p.parent.relative_to(A)).replace("\\", "/"))
    return nhom


def main():
    import yaml
    V3.K = 2.0
    OUT.mkdir(parents=True, exist_ok=True)
    nhom = danh_sach()
    e3, q4 = Q.tap_cam()
    sys.path.insert(0, str(EXP))
    import dai_cap_065 as D
    D.chay({r: LV / r for r in nhom})
    cf = yaml.safe_load((ROOT / "configs/stage1_nhap.yaml").read_text(encoding="utf-8"))["gop_vet_dai"]
    bang = json.loads((ROOT / cf["bang_soi"]).read_text(encoding="utf-8"))["video"]
    ds = sorted(nhom.items())
    if "--chi" in sys.argv:           # Andy phiên 33: "shadow và discoloration không cần đo" → chỉ nhóm được nêu
        chi = sys.argv[sys.argv.index("--chi") + 1].split(",")
        ds = [(r, ns) for r, ns in ds if any(n in chi for n in ns)]
    if "--xoay" in sys.argv:          # chạy song song: bắt đầu từ vị trí khác (ảnh đã có json thì bỏ qua)
        k = int(sys.argv[sys.argv.index("--xoay") + 1]) % len(ds)
        ds = ds[k:] + ds[:k]
    for i, (rel, ns) in enumerate(ds):
        fj = OUT / f"{Path(rel).stem}.json"
        if fj.exists():
            continue
        vid = BR.khoa_video(rel)
        soi = (bang.get(vid) or {}).get("soi_px", 69.3)
        mk = Q.mask_sam(rel)
        r = {"anh": rel, "nhom": ns, "video": vid, "soi_px": soi, "e3": rel in e3, "q4": rel in q4,
             "de_danh": rel in e3 or rel in q4 or vid in ("inspection_09", "inspection_14")}
        if mk is None:
            r["loi"] = "khong_mask"
        else:
            k = V3.do(Path(rel).stem, {"path": rel, "box": None, "soi": soi}, mask=mk, out=OUT / "px", ve_hinh=False)
            if not k:
                r["loi"] = "khong_khe"
            else:
                dmep = ndi.distance_transform_edt(mk) / soi
                vet = []
                for v in k["vet"]:
                    x, y, w, h = v["x"]
                    vet.append({"loai": v["loai"], "x": v["x"], "tl": v["ti_le_tuong_phan"], "z": v["z_tb"],
                                "dien_tich_soi2": round(v["so_px"] / soi ** 2, 4), "rong_soi": round(min(w, h) / soi, 3),
                                "dai_soi": round(max(w, h) / soi, 3), "mep_soi": round(float(dmep[y:y + h, x:x + w].min()), 3)})
                ro = sorted([v for v in vet if v["loai"] == "toi" and v["tl"] >= 0.30], key=lambda v: -v["dien_tich_soi2"])[:3]
                for v in ro:
                    m = DM.do(LV / rel, v["x"], soi) or {}
                    v.update({kk: round(float(m[kk]), 2) for kk in ("dL", "C_vet", "da", "db") if kk in m})
                r.update({"do_nham": k["do_nham"], "vet": vet, "nau_do": Q.quet(rel)})
        fj.write_text(json.dumps(r, ensure_ascii=False), encoding="utf-8")
        if i % 25 == 0:
            print(i, "/", len(nhom), rel[-45:], ns, flush=True)
    print("xong", len(nhom))


if __name__ == "__main__":
    main()
