"""ALN-EXP-065 / QĐ 215 — ảnh Andy gửi (E1 v2.3, vết dọc 2 biên): good/val_normal_new_inspection_05_unspecified_f00082426_000403.jpg.
Vùng đo = TOÀN dải cáp (mask Qwen + SAM 3, dai_cap_065.py) → đo pixel v2 (khe theo hàng + nền theo vị trí ngang trên sợi) →
vết tối / sáng + vị trí ngang (0 biên … 1 giữa). Hình: figs/pixel/ANDY_f00082426/v2_so_sanh.png. CPU, 0 USD.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image

EXP = Path(__file__).resolve().parent
ROOT = EXP.parents[1]
sys.path.insert(0, str(EXP))
sys.path.insert(0, str(ROOT / "src"))
import nen_theo_soi_v2 as V2  # noqa: E402
from autoline import be_rong_soi as BR  # noqa: E402

REL = "good/val_normal_new_inspection_05_unspecified_f00082426_000403.jpg"


def main():
    rec = json.loads((ROOT / "runs/ALN-EXP-065/dai_cap/dai_cap.json").read_text(encoding="utf-8"))[REL]
    m = np.asarray(Image.open(ROOT / f"runs/ALN-EXP-065/dai_cap/mask/{rec['khoa']}.png")) > 0
    ys, xs = np.nonzero(m)
    box = [int(xs.min()), int(ys.min()), int(np.ptp(xs) + 1), int(np.ptp(ys) + 1)]
    import yaml
    cf = yaml.safe_load((ROOT / "configs/stage1_nhap.yaml").read_text(encoding="utf-8"))["gop_vet_dai"]
    bang = json.loads((ROOT / cf["bang_soi"]).read_text(encoding="utf-8"))["video"] if Path(ROOT / cf["bang_soi"]).exists() else {}
    soi = (bang.get(BR.khoa_video(REL)) or {}).get("soi_px", 69.3)
    k = V2.do("ANDY_f00082426", {"path": REL, "box": box, "soi": soi})
    # vị trí ngang từng vết theo mask
    H = m.shape[0]
    for v in k["vet"]:
        cy = int(min(H - 1, max(0, v["tam_xy"][1])))
        d = BR._doan_dai_nhat(m[cy])
        if d:
            pos = (v["tam_xy"][0] - d[0]) / max(1, d[1] - d[0])
            v["pos"], v["d_bien"] = round(pos, 3), round(2 * min(max(pos, 0), max(1 - pos, 0)), 3)
    toi = [v for v in k["vet"] if v["loai"] == "toi" and "d_bien" in v]
    sang = [v for v in k["vet"] if v["loai"] == "sang" and "d_bien" in v]
    tom = {"soi_px": soi, "box_dai": box, "so_vet_toi": len(toi), "so_vet_sang": len(sang),
           "toi_sat_bien_lt_0_3": sum(v["d_bien"] < 0.3 for v in toi), "sang_sat_bien_lt_0_3": sum(v["d_bien"] < 0.3 for v in sang),
           "do_nham": k["do_nham"], "ti_le_co_nen": k["ti_le_co_nen_vung"]}
    (ROOT / "runs/ALN-EXP-065/pixel_v2/ANDY_f00082426.json").write_text(json.dumps(k | {"tom": tom}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(tom, ensure_ascii=False))


if __name__ == "__main__":
    main()
