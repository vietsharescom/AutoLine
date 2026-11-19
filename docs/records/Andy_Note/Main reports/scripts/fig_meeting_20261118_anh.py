"""Ảnh minh hoạ cho hình tóm tắt tuần (Andy Tin #2482) — ảnh LineVue thật + box thật:
(a) máy đề xuất (lô OP04, màu luật 3 vùng) · (b) người xác nhận (quyết định Andy trên cùng ảnh) ·
(c) đo tìm vết vẽ mù GE20: vết Andy vẽ (không thấy máy) ↔ box máy → trúng / sót.
Nguồn: runs/STAGE1/lo_OP04/review/verify_ket_qua.json · runs/STAGE1/lo_GE20/{may.json, review/verify_ket_qua.json}. Tham số --en: chữ tiếng Anh."""
import json
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Rectangle  # noqa: E402
from PIL import Image  # noqa: E402

EN = "--en" in sys.argv
ROOT = Path(__file__).resolve().parents[5]
KHO = ROOT / "data/raw/linevue"
OUT = Path(__file__).resolve().parents[1] / "figs" / ("meeting_20261118_anh_en.png" if EN else "meeting_20261118_anh.png")
S1 = ROOT / "runs/STAGE1"
L = (lambda vi, en: en if EN else vi)


def j(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def iou(a, b):
    iw, ih = max(0, min(a[2], b[2]) - max(a[0], b[0])), max(0, min(a[3], b[3]) - max(a[1], b[1]))
    i = iw * ih
    u = (a[2] - a[0]) * (a[3] - a[1]) + (b[2] - b[0]) * (b[3] - b[1]) - i
    return i / u if u > 0 else 0


def khung(boxes, W, H, le=120):
    x0 = max(0, min(b[0] for b in boxes) - le)
    y0 = max(0, min(b[1] for b in boxes) - le)
    x1 = min(W, max(b[2] for b in boxes) + le)
    y1 = min(H, max(b[3] for b in boxes) + le)
    return x0, y0, x1, y1


def ve(a, im, boxes, crop, tieu_de):
    x0, y0, x1, y1 = crop
    a.imshow(im.crop((int(x0), int(y0), int(x1), int(y1))))
    for (bx0, by0, bx1, by1), mau, ls, nhan in boxes:
        a.add_patch(Rectangle((bx0 - x0, by0 - y0), bx1 - bx0, by1 - by0, fill=False, ec=mau, lw=2.4, ls=ls))
        if nhan:
            a.text(bx1 - x0 + 4, by0 - y0 + 10, nhan, color="white", fontsize=9, fontweight="bold",
                   bbox=dict(boxstyle="round,pad=0.15", fc=mau, ec=mau, alpha=0.9))
    a.set_title(tieu_de, fontsize=12.5, fontweight="bold", loc="left")
    a.axis("off")


# ---- OP04: chọn ảnh có nhiều quyết định nhất, có cả lỗi lẫn chấp nhận
vf = j(S1 / "lo_OP04/review/verify_ket_qua.json")["roi"]
ds = {a["ma"]: a for a in j(S1 / "lo_OP04/danh_sach.json")["anh"]}
diem = lambda r: (sum(d.get("qd") == "giu" for d in r["de_xuat"]) > 0) * 100 + sum(bool(d.get("qd")) for d in r["de_xuat"])  # noqa: E731
ma = max(vf, key=lambda m: diem(vf[m]))
im = Image.open(KHO / ds[ma]["path"]).convert("RGB")
W, H = im.size
xy = lambda b: [b[0], b[1], b[0] + b[2], b[1] + b[3]]  # noqa: E731
dx = vf[ma]["de_xuat"]
MAU_CO = {"do": "#e53935", "chua_do": "#1e88e5", "xam": "#e0e0e0", "cam": "#fb8c00"}
TEN_CO = {"do": L("chắc lỗi", "sure defect"), "chua_do": L("không chắc", "unsure"), "xam": L("chắc chấp nhận", "sure OK"), "cam": "ABRASION"}
crop = khung([xy(d["box_may"]) for d in dx], W, H)
MAU_QD = {"giu": ("#2e7d32", L("✓ lỗi", "✓ defect")), "chap_nhan": ("#1565c0", L("◐ chấp nhận", "◐ acceptable")),
          "bo": ("#c62828", L("✗ sai", "✗ false")), "trung": ("#757575", L("⧉ trùng", "⧉ duplicate"))}

fig, ax = plt.subplots(1, 3, figsize=(18, 7.6))
fig.suptitle(L("Minh hoạ trên ảnh LineVue thật — máy đề xuất → người xác nhận → đo tìm vết",
               "Real LineVue images — machine proposes → human confirms → detection measured"), fontsize=17, fontweight="bold")
ve(ax[0], im, [(xy(d["box_may"]), MAU_CO.get(d.get("co"), "#e0e0e0"), "-", TEN_CO.get(d.get("co"), "")) for d in dx], crop,
   L(f"① Máy đề xuất — {ma}\n{len(dx)} box · màu = luật 3 vùng", f"① Machine proposes — {ma}\n{len(dx)} boxes · colour = 3-zone rule"))
ve(ax[1], im, [(xy(d.get("box") or d["box_may"]), MAU_QD[d["qd"]][0], "-", MAU_QD[d["qd"]][1]) for d in dx if d.get("qd") in MAU_QD]
   + [(xy(t["box"]), "#2e7d32", "--", L("+ vẽ thêm", "+ added")) for t in vf[ma].get("them", [])], crop,
   L("② Người xác nhận — cùng ảnh\nmỗi box 1 nút, nhãn vào kho train", "② Human confirms — same image\none click per box → training labels"))

# ---- GE20: ảnh có cả trúng lẫn sót
g = j(S1 / "lo_GE20/review/verify_ket_qua.json")["roi"]
may = j(S1 / "lo_GE20/may.json")["box"]
dg = {a["ma"]: a for a in j(S1 / "lo_GE20/danh_sach.json")["anh"]}
best = None
for m, r in g.items():
    gt = [xy(t["box"]) for t in r.get("them", [])]
    pr = [b["box_xyxy"] for b in may if b["anh"] == m]
    trung = [any(iou(x, p) >= 0.3 for p in pr) for x in gt]
    if gt and any(trung) and not all(trung):
        k = (len(gt), sum(trung))
        if best is None or k > best[0]:
            best = (k, m, gt, pr, trung)
_, m, gt, pr, trung = best
im2 = Image.open(KHO / dg[m]["path"]).convert("RGB")
crop2 = khung(gt + pr, *im2.size, le=60)
bx = [(p, "#fdd835", ":", None) for p in pr] + [(x, "#2e7d32" if t else "#c62828", "-", (L("trúng", "found") if t else L("sót", "missed"))) for x, t in zip(gt, trung)]
ve(ax[2], im2, bx, crop2,
   L(f"③ Đo tìm vết (vẽ mù) — {m}\nngười vẽ {len(gt)} vết · máy trúng {sum(trung)} · sót {len(gt) - sum(trung)}",
     f"③ Detection check (blind) — {m}\nhuman drew {len(gt)} · machine found {sum(trung)} · missed {len(gt) - sum(trung)}"))
ax[2].text(0.0, -0.06, L("Vàng chấm = box máy (ẩn khi người vẽ) · xanh = vết máy tìm được · đỏ = vết máy sót",
                         "Yellow dotted = machine boxes (hidden while drawing) · green = found · red = missed"),
           transform=ax[2].transAxes, fontsize=9.5, color="#333", va="top")
plt.tight_layout(rect=[0, 0.02, 1, 0.93])
OUT.parent.mkdir(parents=True, exist_ok=True)
plt.savefig(OUT, dpi=125)
print(OUT, "·", ma, "·", m)
