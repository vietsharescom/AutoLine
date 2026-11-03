"""Phân tích từng box E1-LV (Andy #785): mỗi box Andy → lớp · bề rộng · IoU tốt nhất với box GPT · trúng tâm? (v2.2 chính / v2.3 khám phá, ×1);
mỗi box GPT → TP / FP + IoU tốt nhất + diện tích tương đối dải. Ra: tung_box_lv.csv + tóm tắt theo ảnh (in)."""
import csv
import importlib.util
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
sp = importlib.util.spec_from_file_location("e1", HERE / "e1.py")
e1 = importlib.util.module_from_spec(sp)
sp.loader.exec_module(e1)
from autoline import score, tim_vung as tv  # noqa: E402

ds, ref, _ = e1._du_lieu_lv()
ban = {"v22": e1._du_lieu_lv("goi_lv.jsonl")[2], "v23": e1._du_lieu_lv("goi_lv_v23.jsonl")[2]}
c = e1.CFG["cham"]
hang, tom = [], []
for a in ds:
    m = a["ma"]
    dong = {}
    for v, rs in ban.items():
        preds, refs, bd, _ = e1._anh_lv(a, ref, rs.get(f"lv|{m}|x1|0"))
        kq = tv.cham_anh(preds, refs, bd, c, che_do="a")
        rec = rs.get(f"lv|{m}|x1|0")
        S = (rec["crop_xyxy"][2] - rec["crop_xyxy"][0]) * (rec["crop_xyxy"][3] - rec["crop_xyxy"][1])
        for r in refs:
            iou = max((score.iou(r["box"], b) for _, b in preds), default=0.0)
            tam = any(tv.tam_trong(b, r["box"], c["tam_no_px"], c["tam_no_ti_le"]) for _, b in preds)
            dong.setdefault(r["id"], {"anh": m, "loai": "andy", "id": r["id"], "lop": r["lop"], "rong_px": round(r["canh"], 1)})
            dong[r["id"]][f"{v}_iou"] = round(iou, 2)
            dong[r["id"]][f"{v}_ket_qua"] = "TP" if r["id"] not in kq["fn_id"] else ("dung_cho_khong_khit" if tam else "BO_SOT")
        for pid, b in preds:
            iou = max((score.iou(r["box"], b) for r in refs), default=0.0)
            hang.append({"anh": m, "loai": f"gpt_{v}", "id": pid, "lop": "", "rong_px": round(min(b[2], b[3]), 1),
                         f"{v}_iou": round(iou, 2), f"{v}_ket_qua": "FP" if pid in kq["fp_id"] else ("ignore" if pid not in kq["fp_id"] and iou < c["iou"] else "TP"),
                         "dien_tich_phan_tram_dai": round(100 * b[2] * b[3] / S, 1)})
        tom.append((m, v, len(refs), len(preds), kq["iou"]["tp"], kq["iou"]["fp"], kq["tam"]["tp"]))
    hang += list(dong.values())
cot = ["anh", "loai", "id", "lop", "rong_px", "v22_iou", "v22_ket_qua", "v23_iou", "v23_ket_qua", "dien_tich_phan_tram_dai"]
with open(e1.RUNS / "tung_box_lv.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=cot)
    w.writeheader()
    for h in hang:
        w.writerow({k: h.get(k, "") for k in cot})
print("ảnh | v2.2: Andy · GPT · TP · FP · đúng chỗ | v2.3: …")
by = {}
for m, v, n, g, tp, fp, tam in tom:
    by.setdefault(m, {})[v] = f"{n}·{g}·{tp}·{fp}·{tam}"
for m in by:
    print(m, "|", by[m]["v22"], "|", by[m]["v23"])
for h in hang:
    if h["loai"] == "gpt_v22":
        print("GPT v2.2", h["anh"], h["id"], h["v22_ket_qua"], "IoU", h["v22_iou"], "diện tích", h["dien_tich_phan_tram_dai"], "% dải")
