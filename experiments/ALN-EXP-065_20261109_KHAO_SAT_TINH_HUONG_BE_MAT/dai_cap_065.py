"""ALN-EXP-065 §3 — cắt DẢI CÁP bằng Qwen3-VL 2B + SAM 3 (cùng cấu hình EXP-019 config.yaml dai_cap: gian 0 px) cho mọi ảnh có
box nhóm Andy (abrasion · scratch · deposit · welded) + ảnh Andy gửi (f00082426_000403). GPU máy Andy, 0 USD, model cục bộ.
Ra: runs/ALN-EXP-065/dai_cap/mask/<khoa>.png + dai_cap.json (khoá = sha256 12 ký tự đường dẫn tương đối). Chạy lại = bỏ qua ảnh đã có.
Lý do (vi_tri_bien.py): ước lượng nhanh (vân sợi IoU 0,73 · cạnh dọc 0,80 so SAM 3 pilot) không đủ cho câu hỏi "dọc 2 biên".
"""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

import numpy as np
import yaml
from PIL import Image

EXP = Path(__file__).resolve().parent
ROOT = EXP.parents[1]
sys.path.insert(0, str(EXP))
sys.path.insert(0, str(ROOT / "src"))
import nhom_andy as N  # noqa: E402
from autoline import dai_cap as dc  # noqa: E402

OUT = ROOT / "runs/ALN-EXP-065/dai_cap"
C = yaml.safe_load((ROOT / "experiments/ALN-EXP-019_20261102_E1_GPT_TIM_VUNG/config.yaml").read_text(encoding="utf-8"))["dai_cap"]
ANDY = "good/val_normal_new_inspection_05_unspecified_f00082426_000403.jpg"
NHOM = ("abrasion", "long_scratch", "gouge_nick", "deposit", "welded_strand")


def khoa(rel):
    return hashlib.sha256(rel.encode()).hexdigest()[:12]


def danh_sach():
    dong, _ = N.khoa()
    kho = N._kho()
    ds = {}
    for x in dong:
        if x["nhom_andy"] in NHOM:
            p = (ROOT / "data/raw/linevue" / x["anh_goc"]) if x["nguon"].startswith("EXP-045") else (kho / x["anh_goc"])
            ds[x["anh_goc"]] = p
    ds[ANDY] = ROOT / "data/raw/linevue" / ANDY
    return ds


def main():
    chay(danh_sach())


def chay(ds):
    """ds = {đường dẫn tương đối: Path ảnh} → chạy Qwen + SAM 3 cho ảnh chưa có (phiên 33: pixel v3 gọi thêm F082 / F023)."""
    (OUT / "mask").mkdir(parents=True, exist_ok=True)
    fj = OUT / "dai_cap.json"
    kq = json.loads(fj.read_text(encoding="utf-8")) if fj.exists() else {}
    todo = [(r, p) for r, p in ds.items() if r not in kq]
    print(len(ds), "ảnh ·", len(todo), "cần chạy", flush=True)
    if not todo:
        return
    q = dc.Qwen(ROOT / C["qwen_dir"], C["qwen_max_pixels"], C["qwen_max_new_tokens"])
    boxes = {}
    try:
        for r, p in todo:
            img = Image.open(p).convert("RGB")
            rec = q.ask(img)
            b = dc.box_cap(dc.parse_rel1000(rec["raw"], *img.size) or [])
            boxes[r] = None if b is None else [round(v, 1) for v in b]
            print("  Qwen", r[-40:], rec["sec"], "s →", boxes[r], flush=True)
    finally:
        q.close()
    s = dc.Sam3Box(ROOT / C["sam3_dir"])
    try:
        for r, p in todo:
            b = boxes[r]
            row = {"path": str(p), "qwen_box_xywh": b, "co": []}
            if b is None:
                row["co"] = ["no_box"]
            else:
                img = Image.open(p).convert("RGB")
                m, iou = s.segment(img, [b[0], b[1], b[0] + b[2], b[1] + b[3]])
                mg = dc.gian(m, C["gian_px"])
                k = khoa(r)
                Image.fromarray((mg * 255).astype(np.uint8), "L").save(OUT / "mask" / f"{k}.png")
                row.update(khoa=k, sam3_iou=round(iou, 4), mask_frac=round(float(mg.mean()), 5), co=dc.co_chat_luong(float(mg.mean()), iou, C))
            kq[r] = row
            print("  SAM 3", r[-40:], row.get("sam3_iou"), row["co"], flush=True)
            fj.write_text(json.dumps(kq, ensure_ascii=False, indent=1), encoding="utf-8")
    finally:
        s.close()


if __name__ == "__main__":
    main()
