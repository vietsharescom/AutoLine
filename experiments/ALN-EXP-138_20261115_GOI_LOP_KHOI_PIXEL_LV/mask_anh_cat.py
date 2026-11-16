"""ALN-EXP-138 v1.1 (Andy Tin #1869 "a") — mask dải cáp Qwen3-VL 2B + SAM 3 cho ảnh thiếu mask (122 ảnh cắt vòng 1–3, Andy1011/…/anh_cat)
bằng ĐÚNG hàm EXP-065 `dai_cap_065.chay` (cùng cấu hình EXP-019 dai_cap). Khoá = đường dẫn tuyệt đối ảnh cắt. GPU máy Andy, 0 USD.
    python experiments/ALN-EXP-138_…/mask_anh_cat.py"""
import json, sys
from collections import defaultdict
from pathlib import Path
HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "experiments/ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT")); sys.path.insert(0, str(ROOT / "src"))
import dai_cap_065 as D  # noqa: E402
nhan = json.loads((ROOT / "runs/ALN-EXP-118/cvat/exp118_cong_lop_khoa_20261115.json").read_text(encoding="utf-8"))["anh"]
cat = {}
for f in ("tam_cham_dep_abr_may.json", "tam_cham_vong2_may.json", "tam_cham_vong3_may.json"):
    j = json.loads((ROOT / "runs/ALN-EXP-118" / f).read_text(encoding="utf-8"))
    for u in (j if isinstance(j, list) else next(v for v in j.values() if isinstance(v, list))):
        if isinstance(u, dict) and "anh_cat" in u and "/" not in u["anh_goc"]:
            cat[str(Path(u["anh_cat"]))] = Path(u["anh_cat"])
ds = {k: p for k, p in cat.items() if p.exists()}
print("ảnh cắt cần mask:", len(ds), flush=True)
D.chay(ds)
