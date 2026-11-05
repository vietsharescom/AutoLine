"""ALN-EXP-034 — hình kết quả. f1 từ ket_qua.json (không đọc nhãn). f2 = ảnh Q4 thật: vết dài + box U2 (seed 0) — đọc nhãn Q4 → ghi sổ.
    python experiments/ALN-EXP-034_20261104_VET_DAI_Q4/make_fig.py
"""
import importlib.util
import json
import time
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

HERE = Path(__file__).resolve().parent
FIGS = HERE / "figs"
FIGS.mkdir(exist_ok=True)
d = json.loads((HERE / "ket_qua.json").read_text(encoding="utf-8"))
NG = ["GPT v2.3", "Hydro 1", "U2 gốc", "Cấu hình khoá QĐ 125"]
TEN = {"GPT v2.3": "GPT v2.3", "Hydro 1": "Hydro 1", "U2 gốc": "U2", "Cấu hình khoá QĐ 125": "Locked cfg (QĐ 125)"}
fig, (a, b) = plt.subplots(1, 2, figsize=(14, 4.6), gridspec_kw={"width_ratios": [1.3, 1]})
cot = [("R05_dai", "R@0.5 long", "#2a6fdb"), ("R05_ngan", "R@0.5 short", "#9fc0f0"), ("R_tam_dai", "centre-hit long", "#bbbbbb"),
       ("C2_R", "C2 coverage R (all)", "#6aa84f"), ("C3_R_doan", "C3 segment R", "#e07b39")]
w = 0.16
for j, (k, lab, c) in enumerate(cot):
    v = [d["theo_nguon"][n]["tb"][k] for n in NG]
    a.bar([i + (j - 2) * w for i in range(len(NG))], v, w, color=c, label=lab)
a.set_xticks(range(len(NG)), [TEN[n] for n in NG])
a.set_ylim(0, 1)
a.set_ylabel("recall (mean over seeds)")
a.set_title(f"(a) Q4: {d['q4']['vet']} defects, {d['q4']['vet_dai_gt4']} long (side ratio > 4 on OBB)", fontsize=10)
a.legend(fontsize=8, frameon=False, ncol=3, loc="upper left")
for k, lab, c in (("P05_C1", "C1 P@0.5", "#2a6fdb"), ("C2_P", "C2 P", "#6aa84f"), ("C3_P", "C3 P", "#e07b39")):
    b.plot(range(len(NG)), [d["theo_nguon"][n]["tb"][k] for n in NG], "o-", color=c, label=lab)
b.plot(range(len(NG)), [d["theo_nguon"][n]["tb"]["keo_ti_le_vet_dai"] for n in NG], "s--", color="#a64d79", label="share of 'fix-shape' boxes on long defects")
b.set_xticks(range(len(NG)), [TEN[n] for n in NG])
b.set_ylim(0, 1)
b.set_title("(b) Precision by scoring rule · where 'fix-shape' boxes sit", fontsize=10)
b.legend(fontsize=8, frameon=False)
for ax in (a, b):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
fig.tight_layout()
fig.savefig(FIGS / "f1_ket_qua.png", dpi=130)
plt.close(fig)

# f2 — ảnh thật Q4: 3 ảnh có nhiều vết dài, vết gold (xanh lá) + box U2 seed 0 (tím = tâm trong vết · đỏ = ngoài vết)
from PIL import Image, ImageDraw, ImageFont  # noqa: E402
sp = importlib.util.spec_from_file_location("vd", HERE / "vd.py")
VD = importlib.util.module_from_spec(sp)
sp.loader.exec_module(VD)
ds, ref = VD.TP.nap_q4()
with open(VD.OUT / "so_doc_q4.jsonl", "a", encoding="utf-8") as f:
    f.write(json.dumps({"at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "buoc": "ALN-EXP-034 make_fig (hình ảnh thật)",
                        "q4_nhan_sha256": VD.TP.Q4_NHAN_SHA}) + "\n")
U = VD.nguon(ds, ref)["U2 gốc"][0]
anh = {a["ma"]: a for a in ds}
chon = sorted(anh, key=lambda m: -sum(VD.truc(b)[4] > VD.NGUONG_DAI for b in ref[m]["box"]))[:3]
crops = {r["ma"]: r["crop_xyxy"] for r in VD.TP._r(VD.TP.Q4 / "dai_cap" / "dai_cap.json")["anh"]}
try:
    fo = ImageFont.truetype("arial.ttf", 20)
except OSError:
    fo = ImageFont.load_default()
o_w, o_h = 420, 820
out = Image.new("RGB", (o_w * len(chon), o_h + 60), "white")
dr0 = ImageDraw.Draw(out)
for j, m in enumerate(chon):
    im = Image.open(VD.S0.RAW / anh[m]["path"]).convert("RGB")
    dr = ImageDraw.Draw(im)
    gb = ref[m]["box"]
    for g in gb:
        p = g.get("obb")
        if p:
            dr.polygon([tuple(x) for x in p], outline=(0, 170, 0), width=5)
        else:
            x, y, w_, h = g["bbox"]
            dr.rectangle([x, y, x + w_, y + h], outline=(0, 170, 0), width=5)
    for b in U.get(m, []):
        trong = any(VD.SC._tam_trong(b, tuple(g["bbox"])) for g in gb)
        dr.rectangle([b[0], b[1], b[0] + b[2], b[1] + b[3]], outline=(150, 60, 200) if trong else (220, 30, 30), width=4)
    x0, y0, x1, y1 = crops[m]
    c = im.crop((int(x0), int(y0), int(x1), int(y1)))
    c.thumbnail((o_w - 10, o_h - 10))
    out.paste(c, (j * o_w + 5, 5))
    n_dai = sum(VD.truc(b)[4] > VD.NGUONG_DAI for b in gb)
    dr0.text((j * o_w + 8, o_h + 8), f"{m}: {len(gb)} defects, {n_dai} long", fill="black", font=fo)
out.save(FIGS / "f2_anh_that.jpg", quality=88)
print("ok", chon)
