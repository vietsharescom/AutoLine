"""ALN-EXP-134 v1.1 (QĐ 346, Andy Tin #1818) — GPT CLASSIFICATION trên 222 box nhãn Andy v5, chạy MỚI 2 biến thể:
  A = ảnh + box đánh số + Class Card v2 (configs/prompts/goi_ten_v2.yaml system_A)
  B = A + Feature Card v2 LOVO từng box (system_B + dòng `dong_gpt` của feature_card_v2_lovo.json)
Lõi cổng T28a (`vlm_gateway.Cong`: trần USD · gọi lại · kiểm đầu ra) + adapter OpenAI T28c; schema v2 (enum 11 nhãn + feature_ids).
Ảnh > 7 box → tách request ≤ 7 box (thứ tự box khoá). Nhãn Andy KHÔNG vào prompt — chỉ dùng chấm ở cham_v11.py.

    python scripts/run_exp.py ALN-EXP-134 -- python experiments/ALN-EXP-134_…/chay_v11.py --kho   # 0 USD, adapter giả, dựng ảnh + khoá
    python scripts/run_exp.py ALN-EXP-134 -- python experiments/ALN-EXP-134_…/chay_v11.py --het   # gọi GPT, ghi runs/ALN-EXP-134/v11/
v1.3 (Andy Tin #1835): --prompt configs/prompts/goi_ten_v2_1.yaml --out runs/ALN-EXP-134/v21 — cùng box / ảnh / Feature Card, chỉ đổi prompt.
"""
import argparse
import hashlib
import json
import sys
from collections import defaultdict
from pathlib import Path

import cv2
import numpy as np
import yaml

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
from autoline import vlm_gateway as G  # noqa: E402

RAW = ROOT / "data/raw/linevue"
OUT = ROOT / "runs/ALN-EXP-134/v11"
NHAN = ROOT / "runs/ALN-EXP-118/cvat/exp118_cong_lop_khoa_20261115.json"      # registry bo_nhan exp118_cong_lop (sha trong data_sources.yaml)
FC = HERE / "feature_card_v2_lovo.json"
PR = ROOT / "configs/prompts/goi_ten_v2.yaml"
SC = ROOT / "configs/prompts/goi_ten_v2.schema.json"
SOI = json.loads((ROOT / "experiments/ALN-EXP-044_20261107_BE_RONG_SOI_LUAT_GOP_VET_DAI/soi_px.json").read_text(encoding="utf-8"))
MAX_BOX = 7


def _sha(b):
    return hashlib.sha256(b if isinstance(b, bytes) else json.dumps(b, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


def soi_px(video):
    v = str(video).replace("new_", "")
    return float((SOI["video"].get(v) or {}).get("soi_px") or SOI.get("trung_vi_loai_A", 69.3))


def bo_hoi():
    fc = json.loads(FC.read_text(encoding="utf-8"))["the"]
    A = json.loads(NHAN.read_text(encoding="utf-8"))["anh"]
    hang = []
    for anh in sorted(A):
        bx = [b for b in A[anh]["box"] if b["vong"] == "goc" and b["id"] in fc]
        if not bx:
            continue
        bx.sort(key=lambda b: b["id"])
        for k in range(0, len(bx), MAX_BOX):
            phan = bx[k:k + MAX_BOX]
            hang.append({"ma": f"{Path(anh).stem}#{k // MAX_BOX}", "anh": anh, "video": fc[phan[0]["id"]]["video"],
                         "boxes": [{"so": i + 1, "box_id": b["id"], "box": b["bbox"]} for i, b in enumerate(phan)]})
    return hang, fc


def anh_gui(row, cfg):
    im = cv2.imdecode(np.fromfile(str(RAW / row["anh"]), np.uint8), cv2.IMREAD_COLOR)
    soi = soi_px(row["video"])
    ve = im.copy()
    for b in row["boxes"]:
        x, y, w, h = [int(round(v)) for v in b["box"]]
        cv2.rectangle(ve, (x, y), (x + w, y + h), (0, 255, 255), 3)
        ty = y - 8 if y - 8 >= 30 else min(ve.shape[0] - 6, y + h + 34)
        cv2.putText(ve, f"B{b['so']}", (x, ty), cv2.FONT_HERSHEY_SIMPLEX, 1.1, (0, 255, 255), 3)
    k = cfg["anh_toan_canh_rong"] / ve.shape[1]
    imgs = [cv2.resize(ve, None, fx=k, fy=k, interpolation=cv2.INTER_AREA)]
    v = int(max(16, cfg["o_cat_vanh_soi"] * soi))
    for b in row["boxes"]:
        x, y, w, h = [int(round(t)) for t in b["box"]]
        c = im[max(0, y - v):y + h + v, max(0, x - v):x + w + v]
        s = cfg["o_cat_canh_dai"] / max(c.shape[:2])
        if s < 1:
            c = cv2.resize(c, None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
        imgs.append(c)
    return [cv2.imencode(".jpg", a, [cv2.IMWRITE_JPEG_QUALITY, cfg["jpeg_q"]])[1].tobytes() for a in imgs], soi


def prompt(row, enc, soi, nhanh, P, fc):
    he = (P["system_A"] if nhanh == "A" else P["system_B"]).replace("{soi_px}", f"{soi:.0f}")
    user = f"Image has {len(row['boxes'])} boxes: " + ", ".join(f"B{b['so']}" for b in row["boxes"]) + "."
    if nhanh == "B":
        user += "\nFeature Card per box:\n" + "\n".join(f"B{b['so']}: {fc[b['box_id']]['dong_gpt']}" for b in row["boxes"])
    return {"system": he, "user": user, "images": enc}


def chay(che_do, gioi_han=None, readme="ALN-EXP-134 v1.1 (QĐ 346)"):
    cfg = yaml.safe_load((HERE / "config.yaml").read_text(encoding="utf-8"))
    P = yaml.safe_load(PR.read_text(encoding="utf-8"))
    schema = json.loads(SC.read_text(encoding="utf-8"))
    cfg = dict(cfg, prompt_version=f"goi_ten_v{P['prompt_version']}", top_k=MAX_BOX)
    hang, fc = bo_hoi()
    OUT.mkdir(parents=True, exist_ok=True)
    khoa = {"readme": readme, "prompt_file": str(PR.relative_to(ROOT)), "model_id": cfg["model_id"], "sha_A": P["sha256_A"], "sha_B": P["sha256_B"],
            "schema_sha": _sha(SC.read_bytes()), "feature_card_sha": json.loads(FC.read_text(encoding="utf-8"))["sha256"],
            "nhan_sha": _sha(NHAN.read_bytes()), "bo_hoi_sha": _sha(hang), "n_request_moi_nhanh": len(hang), "n_box": sum(len(r["boxes"]) for r in hang)}
    (OUT / "khoa.json").write_text(json.dumps(khoa, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"bộ hỏi: {khoa['n_box']} box · {len(hang)} request / nhánh · khoá ghi {OUT / 'khoa.json'}", flush=True)
    if che_do == "kho":
        cfg = dict(cfg, adapter="gia", uoc_usd_moi_anh=0, ngan_sach_usd_anh=0, ngan_sach_usd_lo=0)
    cong = G.Cong(cfg=cfg, enum=P["lop_enum"])
    cong.schema = schema
    f_ket = OUT / ("ket_kho.jsonl" if che_do == "kho" else "ket.jsonl")
    xong = set()
    if f_ket.exists():
        xong = {(d["ma"], d["nhanh"]) for d in map(json.loads, f_ket.read_text(encoding="utf-8").splitlines()) if not d.get("schema_fail")}
    da_ghi_tho = 0
    for i, row in enumerate(hang[:gioi_han] if gioi_han else hang):
        enc, soi = anh_gui(row, cfg)
        if che_do == "kho" and i < 2:
            (OUT / "kho").mkdir(exist_ok=True)
            (OUT / "kho" / f"{i}_toan_canh.jpg").write_bytes(enc[0])
        for nhanh in ("A", "B"):
            if (row["ma"], nhanh) in xong:
                continue
            cong.cfg["cau_hinh"] = nhanh
            c = [{"candidate_id": f"B{b['so']}", "diem": 100 - b["so"]} for b in row["boxes"]]
            try:
                kq = cong.goi_ten(f"{row['ma']}|{nhanh}", c, prompt(row, enc, soi, nhanh, P, fc))
            except G.VuotNganSach as e:
                print("DỪNG:", e, flush=True)
                return
            rec = {"ma": row["ma"], "anh": row["anh"], "video": row["video"], "nhanh": nhanh, "ket": kq, "usd": cong.log[-1]["usd"],
                   "schema_fail": cong.log[-1]["schema_fail"], "loi": cong.log[-1]["loi"], "box_map": {f"B{b['so']}": b["box_id"] for b in row["boxes"]}}
            with open(f_ket, "a", encoding="utf-8") as fh:
                fh.write(json.dumps(rec, ensure_ascii=False) + "\n")
        tho = getattr(cong.adapter, "tho", [])
        if len(tho) > da_ghi_tho:
            with open(OUT / "raw.jsonl", "a", encoding="utf-8") as fh:
                for t in tho[da_ghi_tho:]:
                    fh.write(json.dumps(t, ensure_ascii=False) + "\n")
            da_ghi_tho = len(tho)
        if (i + 1) % 10 == 0:
            print(f"  {i + 1} / {len(hang)} request · đã tiêu {cong.da_tieu_usd:.3f} USD", flush=True)
    print(f"XONG · đã tiêu {cong.da_tieu_usd:.4f} USD", flush=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--kho", action="store_true")
    g.add_argument("--het", action="store_true")
    ap.add_argument("--gioi-han", type=int, default=None, help="chỉ N request đầu (lượt thử)")
    ap.add_argument("--prompt", default=None, help="tệp prompt (mặc định goi_ten_v2.yaml)")
    ap.add_argument("--out", default=None, help="thư mục ghi (mặc định runs/ALN-EXP-134/v11)")
    ap.add_argument("--readme", default="ALN-EXP-134 v1.1 (QĐ 346)")
    a = ap.parse_args()
    if a.prompt:
        PR = ROOT / a.prompt
    if a.out:
        OUT = ROOT / a.out
    chay("kho" if a.kho else "het", a.gioi_han, a.readme)
