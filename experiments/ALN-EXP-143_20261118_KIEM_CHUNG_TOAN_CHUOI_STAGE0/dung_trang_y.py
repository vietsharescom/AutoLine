"""EXP-143 S1 / S2: dựng trang chấm lô Y143 (scripts/trang_duyet_b10.py chế độ lô Y) từ số đo ĐÃ CÓ của cohort X140F — không chạy GPU.
Box = nháp B X140F (top 7) · mask = runs/ALN-EXP-140/mask_v5/<ma_goc>.npz · máy (lớp · 3 vùng · Ngưỡng 1 / 2) lưu riêng may_Y143.json (KHÔNG đưa lên trang).
Ảnh `ve_mu`: không đề xuất (Andy vẽ hết vết LỖI) · ảnh `xac_nhan`: box máy, cờ ẩn ("an"), lớp máy rỗng. Câu hỏi chấm in trên đầu trang (CA-055).
Ra: runs/ALN-EXP-143/review/duyet.html. 0 USD.
    python experiments/ALN-EXP-143_…/dung_trang_y.py
"""
import json
import os
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "scripts")]
from autoline import ap_chuan as A  # noqa: E402

LO = ROOT / "runs/STAGE1/lo_Y143"
X140F = ROOT / "runs/STAGE1/lo_X140F"
KHO = ROOT / "data/raw/linevue"
OUT = ROOT / "runs/ALN-EXP-143"
RV = OUT / "review"
CAU_HOI = ("Theo chuẩn KHÁCH (James chia good / anomaly): <b>✓ Lỗi</b> = khách sẽ để ảnh vào anomaly vì vết này · "
           "<b>◐ Chấp nhận</b> = vết thật nhưng khách để good · <b>✗ Sai</b> = không có vết (mép cáp, ánh sáng, bụi rời, vật lạ) · "
           "<b>⧉ Trùng</b> = cùng vết với box khác. Ảnh <b>VẼ MÙ</b>: tự vẽ MỌI vết LỖI. Máy sót vết lỗi → vẽ thêm. Chọn lớp cho mọi box ✓.")


def main():
    from PIL import Image
    ck = A.doc_chuan()
    ds = json.loads((LO / "danh_sach.json").read_text(encoding="utf-8"))["anh"]
    nh = json.loads((X140F / "nhap.json").read_text(encoding="utf-8"))
    theo = defaultdict(list)
    for b in nh["box"]:
        theo[b["frame"]].append(b)
    vj = json.loads((ROOT / "runs/ALN-EXP-140/vet_full.json").read_text(encoding="utf-8"))["vet"]
    idx = {}
    VET = defaultdict(list)
    for k, r in enumerate(vj):
        VET[r["box"]].append(r)
        idx.setdefault(r["box"], []).append(k + 1)
    (RV / "mask").mkdir(parents=True, exist_ok=True)
    roi, may = [], []
    for a in ds:
        g = a["ma_goc"]
        p = KHO / a["path"]
        W, H = Image.open(p).size
        dx = []
        npz = ROOT / "runs/ALN-EXP-140/mask_v5" / f"{g}.npz"
        nhan = np.load(npz)["nhan"] if npz.exists() else None
        for i, b in enumerate(theo.get(g, [])):
            bid = f"{g}#{i}"
            vs = VET.get(bid, [])
            big = max(vs, key=lambda r: r["dt"]) if vs else None
            lop = A.lop_sau_chan(big["lop"], big, ck) if big else "UNCERTAIN"
            lop = "UNCERTAIN" if lop == "CHUA_RO" else lop
            x0, y0, x1, y1 = b["points"]
            pid = f"{a['ma']}-p{i}"
            mk = None
            if nhan is not None and vs:
                mm = np.isin(nhan, idx[bid])
                if mm.any():
                    mk = f"mask/{pid}.png"
                    Image.fromarray((mm * 255).astype(np.uint8)).save(RV / mk)
            may.append({"id": pid, "anh": a["ma"], "ma_goc": g, "video": a["run"], "thu_muc": a["thu_muc"], "cap": a.get("cap"), "che_do": a["che_do"],
                        "box_xyxy": b["points"], "n_vet": len(vs), "lop_may": lop, "d_canh": A.la_loi(vs, ck)[1] if vs else None,
                        "vung_ba": A.vung_ba(vs, ck)[0], "co_n1": bool(vs) and A.la_loi(vs, ck, "qd372")[0],
                        "co_n2": bool(vs) and A.la_loi(vs, ck, "qd368", lop)[0]})
            if a["che_do"] == "xac_nhan":
                dx.append({"id": pid, "box": [round(x0, 1), round(y0, 1), round(x1 - x0, 1), round(y1 - y0, 1)], "lop": "", "co": "an",
                           "nguon": "RF_DETR", "mask": mk, "dac_tinh": {}, "ly_do": "" if vs else "không có mask"})
        roi.append({"ma": a["ma"], "anh": Path(os.path.relpath(p, RV)).as_posix(), "w": W, "h": H, "video": a["run"], "cap": a.get("cap"),
                    "ve_mu": a["che_do"] == "ve_mu", "de_xuat": dx})
    import yaml
    spec = yaml.safe_load((ROOT / "configs/ref018_v3/defect_spec.yaml").read_text(encoding="utf-8"))
    lop_chon = ["", "LONG_SCRATCH", "ABRASION", "DEPOSIT", "OTHER", "UNCERTAIN"]
    dn = {}
    for l in spec["lop"]:
        if l["node"] in lop_chon and l.get("dinh_nghia_linevue") and l["node"] not in dn:
            dn[l["node"]] = l["dinh_nghia_linevue"]
    goi = {"ten": "EXP-143 Y143", "tieu_de": "Chấm lô Y143 — kiểm chứng toàn chuỗi Stage 0 (EXP-143)", "cau_hoi": CAU_HOI,
           "lop_chon": lop_chon, "dinh_nghia": dn, "soi_px": ck["tham_so_an"]["soi_px_theo_cap"], "roi": roi}
    (RV / "goi_verify.json").write_text(json.dumps(goi, ensure_ascii=False, indent=1), encoding="utf-8")
    (OUT / "may_Y143.json").write_text(json.dumps({"lo": "Y143", "chuan_sha256": ck["_sha256"][:12], "box": may}, ensure_ascii=False, indent=1), encoding="utf-8")
    import trang_duyet_b10 as T
    print("→", T.sinh(RV), "·", len(roi), "ảnh ·", sum(len(r["de_xuat"]) for r in roi), "box hiện ·", sum(r["ve_mu"] for r in roi), "ảnh vẽ mù")


if __name__ == "__main__":
    main()
