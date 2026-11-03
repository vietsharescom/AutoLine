"""ALN-EXP-021 §4b — phân tích box sai (FP) và điểm tin cậy, offline trên dự đoán đã lưu (fold 1–3, checkpoint cuối). 0 USD, không train.
FP chia nhóm: anh_sach (ảnh Andy 0 vết) · trung_vet (tâm rơi vào vết đã có box đúng — box thừa trên cùng vết) · lech_vet (chạm vết, IoU 0,1–0,3)
· bat_dinh (rơi vào vùng bất định) · nen (không chạm vết nào). So GPT v2.3 cùng ảnh. Ghi runs/ALN-EXP-021/phan_tich_fp.json + figs/fp_phan_tich.png.
"""
import importlib.util
import json
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
RUNS = ROOT / "runs/ALN-EXP-021"
import sys  # noqa: E402
sys.path.insert(0, str(ROOT / "src"))
from autoline import score  # noqa: E402
from autoline import tim_vung as tv  # noqa: E402

sp = importlib.util.spec_from_file_location("e1", next((ROOT / "experiments").glob("ALN-EXP-019_*/e1.py")))
E1 = importlib.util.module_from_spec(sp)
sp.loader.exec_module(E1)
ds, ref = E1.nap_lv()
pr = {}
for f in (1, 2, 3):
    pr.update(json.loads((RUNS / "preds" / f"T1_f{f}_last.json").read_text(encoding="utf-8")))
ds_k = [a for a in ds if a["ma"] in pr]
_, _, rs = E1._du_lieu_lv("goi_lv_v23.jsonl")
CF = E1.CFG["cham"]


def nhom(preds, a):
    """preds = [(id, box, score)] → {id: nhóm}, số TP."""
    _, refs, bd, _ = E1._anh_lv(a, ref, None)
    m = score.match([score.Pred(i, "a", "x", tuple(b)) for i, b, _ in preds],
                    [score.GoldBox(r["id"], "a", "x", tuple(r["box"])) for r in refs], iou=0.3, by_class=False)
    tp = {p for p, _, _ in m.pairs}
    out = {}
    for i, b, _ in preds:
        if i in tp:
            out[i] = "TP"
        elif not refs:
            out[i] = "anh_sach"
        elif any(tv.tam_trong(b, r["box"], CF["tam_no_px"], CF["tam_no_ti_le"]) for r in refs):
            out[i] = "trung_vet"
        elif any(score.iou(tuple(b), tuple(r["box"])) >= 0.1 for r in refs):
            out[i] = "lech_vet"
        elif any(tv.tam_trong(b, x["box"], CF["tam_no_px"], CF["tam_no_ti_le"]) for x in bd):
            out[i] = "bat_dinh"
        else:
            out[i] = "nen"
    return out, len(tp)


def phan(nguon):
    dem, diem = {}, {"TP": [], "FP": []}
    for a in ds_k:
        if nguon == "rf":
            p = [(f"r{n}", tuple(b["box"]), b["score"]) for n, b in enumerate(sorted(pr[a["ma"]], key=lambda b: -b["score"])[:10])]
        else:
            p = [(i, b, None) for i, b in E1._anh_lv(a, ref, rs.get(f"lv|{a['ma']}|x1|0"))[0]]
        g, _ = nhom(p, a)
        for i, b, s in p:
            dem[g[i]] = dem.get(g[i], 0) + 1
            if s is not None:
                diem["TP" if g[i] == "TP" else "FP"].append(s)
    return dem, diem


def auroc(pos, neg):
    if not pos or not neg:
        return None
    return float(np.mean([(p > n) + 0.5 * (p == n) for p in pos for n in neg]))


rf, rf_s = phan("rf")
g23, _ = phan("gpt")
# P chỉ trên ảnh có vết + P khi bỏ box thừa trùng vết (gộp tốt hơn)
co_vet = [a for a in ds_k if ref[a["ma"]]["box"]]
out = {"rf_top10": rf, "gpt_v23": g23, "anh_kiem": len(ds_k), "anh_sach": len(ds_k) - len(co_vet),
       "auroc_diem_tp_vs_fp": auroc(rf_s["TP"], rf_s["FP"]),
       "diem_trung_vi": {"TP": float(np.median(rf_s["TP"])) if rf_s["TP"] else None, "FP": float(np.median(rf_s["FP"]))}}
tong = sum(rf.values())
out["P_rf_top10"] = rf.get("TP", 0) / tong
out["P_rf_neu_bo_anh_sach"] = rf.get("TP", 0) / (tong - rf.get("anh_sach", 0))
out["P_rf_neu_bo_anh_sach_va_trung_vet"] = rf.get("TP", 0) / (tong - rf.get("anh_sach", 0) - rf.get("trung_vet", 0))
(RUNS / "phan_tich_fp.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
(HERE / "phan_tich_fp.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(out, ensure_ascii=False, indent=1))

import matplotlib  # noqa: E402
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
NH = ["TP", "trung_vet", "lech_vet", "anh_sach", "bat_dinh", "nen"]
NHAN = {"TP": "đúng (IoU ≥ 0,3)", "trung_vet": "box thừa trên vết\nđã có (trùng)", "lech_vet": "chạm vết, lệch\n(IoU 0,1–0,3)",
        "anh_sach": "ảnh sạch", "bat_dinh": "vùng bất định", "nen": "nền / không chạm vết"}
MAU = {"TP": "#2a9d55", "trung_vet": "#f4a261", "lech_vet": "#e9c46a", "anh_sach": "#d62828", "bat_dinh": "#a8a8a8", "nen": "#6c757d"}
fig, axs = plt.subplots(1, 2, figsize=(13, 4.3), gridspec_kw={"width_ratios": [1.5, 1]})
for y, (ten, d) in enumerate((("GPT v2.3", g23), ("RF-DETR top 10", rf))):
    x = 0
    for k in NH:
        v = d.get(k, 0)
        if v:
            axs[0].barh(y, v, left=x, color=MAU[k], label=NHAN[k] if y == 1 else None)
            axs[0].text(x + v / 2, y, str(v), ha="center", va="center", fontsize=8, color="white" if k in ("TP", "anh_sach", "nen") else "black")
            x += v
axs[0].set_yticks([0, 1])
axs[0].set_yticklabels(["GPT v2.3\n(4,3 box/ảnh)", "RF-DETR top 10\n(10 box/ảnh)"])
axs[0].set_xlabel("số box trên 15 ảnh kiểm")
axs[0].legend(fontsize=7.5, frameon=False, ncol=3, loc="upper center", bbox_to_anchor=(0.5, -0.18))
axs[0].set_title("Box sai đến từ đâu (IoU 0,3)", fontsize=10)
axs[0].spines[["top", "right"]].set_visible(False)
bins = np.linspace(0, max(rf_s["TP"] + rf_s["FP"]) + 0.01, 20)
axs[1].hist(rf_s["FP"], bins=bins, alpha=0.6, color="#d62828", label=f"box sai ({len(rf_s['FP'])})")
axs[1].hist(rf_s["TP"], bins=bins, alpha=0.8, color="#2a9d55", label=f"box đúng ({len(rf_s['TP'])})")
axs[1].set_xlabel("điểm tin cậy RF-DETR")
axs[1].set_title(f"Điểm tin cậy: đúng vs sai — AUROC {out['auroc_diem_tp_vs_fp']:.2f}", fontsize=10)
axs[1].legend(fontsize=8, frameon=False)
axs[1].spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig(HERE / "figs" / "fp_phan_tich.png", dpi=130)
print("ok")
