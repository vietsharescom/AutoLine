"""ALN-282 (Andy Tin #1216 / #1217): "claude hay gpt hay rf vẽ box nhanh trước theo tiêu chuẩn hiện nay rồi tôi review lại"
→ RF-DETR Hydro 1 lớp (p23_hydro1_s0, như nháp Stage 1) vẽ box nháp trên 1.408 ảnh cắt
Andy1011/KHAO_SAT_DAC_TINH/00_LINEVUE_CHUA_PHAN_NHOM/anh_cat. Luật = Hạng 1 "h B3 chỉ RF" (EXP-092) NMS IoU 0,5 · gate cả ảnh 0,3, BỎ top-7 → giữ box ≥ 0,2 (Andy Tin #1242);
KHÔNG gộp vết dài (cần bảng sợi theo video — Andy sửa khi review). Không GPT, 0 USD (QĐ 201). Lớp để trống — Andy gán khi review.
Chạy trên ảnh GỐC (data/raw, ô 512 như lúc train) trong dải cắt [cat_x0, cat_x1] → toạ độ trừ cat_x0 = toạ độ ảnh cắt.
→ 00_LINEVUE_CHUA_PHAN_NHOM/rf_nhap.json  (rồi scripts/trang_review_lv.py sinh trang review)
    python scripts/rf_nhap_lv_khao_sat.py
"""
import csv, importlib.util, json, sys, time
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / "src"))
OUT = ROOT / "Andy1011/KHAO_SAT_DAC_TINH/00_LINEVUE_CHUA_PHAN_NHOM"
MODEL = "runs/ALN-EXP-027/models/p23_hydro1_s0"
GATE, TOP_K, NMS_IOU, MIN_SCORE, TILE, OVL = 0.3, None, 0.5, 0.01, 512, 0.10
DIEM_NHAP = 0.2   # Andy Tin #1240 / #1242: bỏ top-7 (1.063 / 1.063 ảnh bị cắt đúng 7 box) → giữ mọi box ≥ 0,2 sau NMS; box thô ≥ 0,01 lưu rf_tho.json


def _a():
    sp = importlib.util.spec_from_file_location("a21", next((ROOT / "experiments").glob("ALN-EXP-021_*/a.py")))
    m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m


def main():
    A = _a()
    import rfdetr
    info = json.loads((ROOT / MODEL / "train_info.json").read_text(encoding="utf-8"))
    m = rfdetr.RFDETRSmall(pretrain_weights=str(ROOT / info["last"]))
    rows = [r for r in csv.DictReader(open(OUT / "chi_muc.csv", encoding="utf-8-sig")) if r["ten_track"]]
    kq, tho, t0 = {}, {}, time.time()
    for i, r in enumerate(rows, 1):
        im = Image.open(r["duong_dan_goc"]).convert("RGB"); W, H = im.size
        x0, x1 = int(r["cat_x0"]), int(r["cat_x1"])
        # dải rộng > 512 px: chia cột ≤ 512 (square_tiles chỉ trượt theo trục dài)
        n_cot = max(1, -(-(x1 - x0) // TILE)); buoc = (x1 - x0) / n_cot
        got = []
        for c in range(n_cot):
            cx0, cx1 = x0 + c * buoc, x0 + (c + 1) * buoc
            for t in A.square_tiles((cx0, 0, cx1, H), W, H, TILE, OVL):
                dd = m.predict(im.crop(tuple(int(round(v)) for v in t)), threshold=MIN_SCORE)
                for (a1, b1, a2, b2), sc in zip(dd.xyxy, dd.confidence):
                    got.append({"box": [float(a1) + t[0], float(b1) + t[1], float(a2 - a1), float(b2 - b1)], "score": float(sc)})
        v = A.nms_keep(got, NMS_IOU)
        tho[f"{r['thu_muc_goc']}/{r['ten_track']}"] = [{"bbox": [round(b["box"][0] - x0, 1), round(b["box"][1], 1), round(b["box"][2], 1), round(b["box"][3], 1)], "score": round(b["score"], 3)} for b in v]
        v = [] if (not v or v[0]["score"] < GATE) else [b for b in v if b["score"] >= DIEM_NHAP][:TOP_K]
        kq[f"{r['thu_muc_goc']}/{r['ten_track']}"] = [{"bbox": [round(b["box"][0] - x0, 1), round(b["box"][1], 1), round(b["box"][2], 1), round(b["box"][3], 1)],
                                                        "score": round(b["score"], 3)} for b in v]
        if i % 100 == 0:
            print(f"{i} / {len(rows)} · {time.time() - t0:.0f} s", flush=True)
    out = {"loai": "ALN-282 nháp RF trên ảnh cắt LineVue — chờ Andy review", "model": MODEL,
           "luat": {"nms_iou": NMS_IOU, "gate": GATE, "top_k": TOP_K, "diem_nhap": DIEM_NHAP, "min_score": MIN_SCORE, "gop_vet_dai": False},
           "giay": round(time.time() - t0, 1), "so_anh": len(kq), "so_box": sum(len(v) for v in kq.values()), "anh": kq}
    (OUT / "rf_tho.json").write_text(json.dumps({"model": MODEL, "nms_iou": NMS_IOU, "min_score": MIN_SCORE, "anh": tho}, ensure_ascii=False), encoding="utf-8")
    (OUT / "rf_nhap.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print("xong:", out["so_anh"], "ảnh ·", out["so_box"], "box ·", out["giay"], "s")


if __name__ == "__main__":
    main()
