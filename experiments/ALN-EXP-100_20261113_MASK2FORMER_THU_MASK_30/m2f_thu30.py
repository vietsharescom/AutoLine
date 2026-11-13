"""ALN-EXP-100 (QĐ 267) — Mask2Former Hydro (Auto_Label exp073 m2f7_s0..s2, chỉ đọc) vẽ mask 30 box scratch LineVue thu_mask_30.
Cùng 30 box + cùng thước góc trục với scripts/mask_scratch_lv.py (SAM 3 / pixel, runs/ALN-278/mask_scratch_lv.json).
Chính (README §3.1): cắt vùng quanh box (tỉ lệ 16:9 như ảnh train) → 1024 × 576 → chọn query điểm cao nhất có mask chồng box (bất kể lớp)
→ giữ phần trong box ∩ dải cáp. Ghi kèm (không kết luận): cả khung 1024 × 576 như lúc train.
    python experiments/ALN-EXP-100_20261113_MASK2FORMER_THU_MASK_30/m2f_thu30.py
"""
import json, sys, time
from pathlib import Path
import cv2
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
for p in ("src", "scripts", "experiments/ALN-EXP-067_20261110_DAC_TINH_VET_TRONG_BOX_CHUYEN_GIA"):
    sys.path.insert(0, str(ROOT / p))
CKPT = Path(r"D:\Auto_Label\experiments\exp073")          # QĐ 267 — chỉ đọc
SEEDS = (0, 1, 2)
SIZE = (1024, 576)
MEAN = np.array([0.485, 0.456, 0.406], np.float32); STD = np.array([0.229, 0.224, 0.225], np.float32)   # như Auto_Label exp033 to_tensor
VIEW = ROOT / "Andy1011/KHAO_SAT_DAC_TINH/01_scratch/LINEVUE/thu_mask_30/m2f"
RUN = ROOT / "runs/ALN-EXP-100"


def to_tensor(img):
    import torch
    x = cv2.resize(img, SIZE, interpolation=cv2.INTER_LINEAR).astype(np.float32) / 255.0
    return torch.from_numpy(((x - MEAN) / STD).transpose(2, 0, 1)).unsqueeze(0)


def du_doan(model, rgb, labels):
    """→ list (mask H×W bool, điểm, lớp) query điểm ≥ 0,05."""
    import torch
    H, W = rgb.shape[:2]
    with torch.no_grad():
        o = model(pixel_values=to_tensor(rgb).cuda())
    pr = o.class_queries_logits[0].softmax(-1)[:, :len(labels)]
    mk = o.masks_queries_logits[0].sigmoid()
    out = []
    for q in torch.nonzero(pr.max(-1).values >= 0.05).flatten().tolist():
        full = torch.nn.functional.interpolate(mk[q][None, None], size=(H, W), mode="bilinear", align_corners=False)[0, 0] > 0.5
        if bool(full.any()):
            out.append((full.cpu().numpy(), float(pr[q].max()), labels[int(pr[q].argmax())]))
    return out


def chon(inst, trong, min_px=20):
    """query điểm cao nhất có ≥ min_px pixel trong box."""
    c = [(s, m, l) for m, s, l in inst if (m & trong).sum() >= min_px]
    if not c:
        return None, None, None
    s, m, l = max(c, key=lambda t: t[0])
    return m, s, l


def main():
    import torch
    from transformers import Mask2FormerForUniversalSegmentation
    import do_vet_box as E67
    import quet_nau_do as Q
    import mask_scratch_lv as MS
    L = E67.linevue("long scratch")
    rng = np.random.default_rng(MS.SEED); L = [L[i] for i in rng.permutation(len(L))[:MS.N]]   # đúng 30 box thu_mask_30
    cu = {r["stt"]: r for r in json.loads((ROOT / "runs/ALN-278/mask_scratch_lv.json").read_text(encoding="utf-8"))}
    VIEW.mkdir(parents=True, exist_ok=True); RUN.mkdir(parents=True, exist_ok=True)
    data = []
    for i, k in enumerate(L, 1):
        img = cv2.imread(str(k["path"])); cap = Q.mask_sam(k["tep"])
        if img is None or cap is None:
            continue
        b = next(x for x in k["box_tat_ca"] if x["vet"] == k["vet"])["box"]
        assert i in cu and cu[i]["vet"] == k["vet"], f"lệch danh sách 30 box ở {i}"
        data.append((i, k, img, cap.astype(bool), b))
    print("box:", len(data), "· ảnh", data[0][2].shape, flush=True)
    kq = {d[0]: {"stt": d[0], "vet": d[1]["vet"], "tep": d[1]["tep"], "box": d[4], "box_px": int(d[4][2] * d[4][3]),
                 "sam_lech": cu[d[0]]["sam_lech"], "sam_dr": cu[d[0]]["sam_dr"], "px_lech": cu[d[0]]["px_lech"], "px_dr": cu[d[0]]["px_dr"]}
          for d in data}
    mask_luu = {}
    t0 = time.time()
    for sd in SEEDS:
        model = Mask2FormerForUniversalSegmentation.from_pretrained(str(CKPT / f"m2f7_s{sd}")).cuda().eval()
        labels = [model.config.id2label[j] for j in range(len(model.config.id2label))]
        for i, k, img, cap, b in data:
            x, y, w, h = map(int, b); Hh, Ww = cap.shape
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY); rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
            trong = np.zeros_like(cap); trong[y:y + h, x:x + w] = True
            # chính: cắt 16:9 quanh box
            ch = max(h * 1.5 + 60, (w * 1.5 + 60) * 9 / 16); cw = ch * 16 / 9
            cx, cy = x + w / 2, y + h / 2
            x0, y0 = int(max(0, cx - cw / 2)), int(max(0, cy - ch / 2)); x1, y1 = int(min(Ww, cx + cw / 2)), int(min(Hh, cy + ch / 2))
            inst = du_doan(model, rgb[y0:y1, x0:x1], labels)
            full = []
            for m, s, l in inst:
                M = np.zeros_like(cap); M[y0:y1, x0:x1] = m; full.append((M, s, l))
            m, s, l = chon(full, trong)
            # ghi kèm: cả khung
            mf, sf, lf = chon(du_doan(model, rgb, labels), trong)
            r = kq[i]
            for ten, mm, ss, ll in (("crop", m, s, l), ("khung", mf, sf, lf)):
                if mm is None:
                    r[f"{ten}_s{sd}"] = {"lech": None, "dr": None, "px": 0, "diem": None, "lop": None}
                    continue
                mm = mm & trong & cap
                le, dr = MS.lech(mm, cap, b, gray) if mm.sum() >= 20 else (None, None)
                r[f"{ten}_s{sd}"] = {"lech": le, "dr": dr, "px": int(mm.sum()), "diem": round(ss, 3), "lop": ll,
                                     "manh": int(__import__("scipy.ndimage", fromlist=["label"]).label(mm)[1])}
                if ten == "crop" and sd == 0:
                    mask_luu[i] = mm
            print(sd, i, k["vet"], "crop", None if r[f"crop_s{sd}"]["lech"] is None else round(r[f"crop_s{sd}"]["lech"], 1),
                  r[f"crop_s{sd}"]["lop"], flush=True)
        del model; torch.cuda.empty_cache()
    print(f"thời gian {time.time() - t0:.0f} s", flush=True)
    (RUN / "m2f_thu30.json").write_text(json.dumps(list(kq.values()), ensure_ascii=False, indent=1, default=float), encoding="utf-8")
    # tấm 4 cột cho Andy (seed 0, crop)
    for i, k, img, cap, b in data:
        x, y, w, h = b; cx, cy = x + w / 2, y + h / 2; s = max(w, h) * 1.5 + 60
        x0, y0 = int(max(0, cx - s / 2)), int(max(0, cy - s / 2)); x1, y1 = int(min(img.shape[1], cx + s / 2)), int(min(img.shape[0], cy + s / 2))
        cu_anh = cv2.imread(str(next((ROOT / "Andy1011/KHAO_SAT_DAC_TINH/01_scratch/LINEVUE/thu_mask_30").glob(f"{i:02d}_*.jpg"))))
        t = img.copy(); mm = mask_luu.get(i)
        if mm is not None:
            t[mm] = (0.5 * t[mm] + 0.5 * np.array([0, 255, 0])).astype(np.uint8)
        cv2.rectangle(t, (int(x), int(y)), (int(x + w), int(y + h)), (0, 0, 255), 2)
        t = t[y0:y1, x0:x1]; t = cv2.resize(t, (500, int(t.shape[0] * 500 / t.shape[1])), interpolation=cv2.INTER_CUBIC)
        le = kq[i]["crop_s0"]["lech"]
        cv2.putText(t, f"M2F lech {le:.0f} do" if le is not None else "M2F -", (6, 24), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
        hm = max(t.shape[0], cu_anh.shape[0])
        t = cv2.copyMakeBorder(t, 0, hm - t.shape[0], 6, 0, cv2.BORDER_CONSTANT, value=(255, 255, 255))
        cu_anh = cv2.copyMakeBorder(cu_anh, 0, hm - cu_anh.shape[0], 0, 0, cv2.BORDER_CONSTANT, value=(255, 255, 255))
        cv2.imwrite(str(VIEW / f"{i:02d}_{k['vet'].replace(':', '_')}.jpg"), np.hstack([cu_anh, t]), [cv2.IMWRITE_JPEG_QUALITY, 92])


if __name__ == "__main__":
    main()
