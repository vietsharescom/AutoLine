"""Hinh minh hoa ro du lieu Hydro. Chi doc D:/AutoLine/data/raw; ghi hinh vao thu muc tham so 1."""
import json, ast, collections, sys, os
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as pa
from PIL import Image

OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
ROOT = "D:/AutoLine/data/raw/cableinspect_ad"
d = json.load(open(f"{ROOT}/cable_1.json", encoding="utf-8"))
cat = {str(c["id"]): c["name"] for c in d["categories"]}
fn = {str(im["id"]): im["file_name"] for im in d["images"]}
boxes = collections.defaultdict(list)  # file -> [(vet, lop, muc, bbox)]
for a in d["annotations"]:
    at = a["attributes"]; at = ast.literal_eval(at) if isinstance(at, str) else at
    bb = a["bbox"]; bb = ast.literal_eval(bb) if isinstance(bb, str) else bb
    boxes[fn[str(a["image_id"])]].append((at["anomaly_id"], cat[str(a["category_id"])], at["gradation"], [float(x) for x in bb]))
COL = {"000_02": "#00b4ff", "001_00": "#ff3b30", "001_01": "#ffcc00", "001_04": "#34c759"}

def show(ax, f, only=None, title=""):
    im = Image.open(f"{ROOT}/{f}").convert("RGB"); ax.imshow(im); ax.set_axis_off()
    for v, lop, muc, (x, y, w, h) in boxes[f]:
        if only and v not in only: continue
        c = COL.get(v, "white")
        ax.add_patch(pa.Rectangle((x, y), w, h, fill=False, ec=c, lw=2))
        ax.text(x, y - 8, f"{v} {lop} / {muc}", color=c, fontsize=7, weight="bold",
                bbox=dict(fc="black", alpha=.6, pad=1))
    ax.set_title(title, fontsize=9)

# H1: C1:001_00 — cung 1 vet, muc doi theo goc nhin / luot quay
fs = ["Cable_1/images/02/C01_A02_frame_000015.png", "Cable_1/images/03/C01_A03_frame_000007.png",
      "Cable_1/images/03/C01_A03_frame_000015.png"]
fig, axs = plt.subplots(1, 3, figsize=(18, 4.2))
for ax, f in zip(axs, fs):
    show(ax, f, only={"001_00"}, title=f.split("/")[-1])
fig.suptitle("H1 — C1:001_00: MỘT vết vật lý, 2 lớp (spaced + welded), mức khác nhau theo lượt quay / góc nhìn", fontsize=11)
fig.tight_layout(); fig.savefig(f"{OUT}/H1_C1_001_00_muc.png", dpi=110); plt.close(fig)

# H2: khung dung chung + chuoi cum 4
fig = plt.figure(figsize=(18, 6.5))
ax1 = fig.add_axes([0.0, 0.25, 0.5, 0.7]); show(ax1, "Cable_1/images/02/C01_A02_frame_000015.png",
    only={"000_02", "001_00"}, title="C01_A02_frame_000015.png — 1 ảnh chứa 2 vết (000_02 + 001_00) = KHUNG DÙNG CHUNG")
ax2 = fig.add_axes([0.5, 0.25, 0.5, 0.7]); show(ax2, "Cable_1/images/03/C01_A03_frame_000028.png",
    only={"001_01", "001_04"}, title="C01_A03_frame_000028.png — 001_01 + 001_04")
ax3 = fig.add_axes([0.03, 0.0, 0.94, 0.2]); ax3.set_axis_off(); ax3.set_xlim(0, 10); ax3.set_ylim(0, 1)
xs = [0.8, 3.6, 6.4, 9.2]; names = ["000_02", "001_00", "001_01", "001_04"]; links = ["12 khung chung", "5 khung chung", "5 khung chung"]
for x, n in zip(xs, names):
    ax3.add_patch(pa.FancyBboxPatch((x - .55, .3), 1.1, .4, boxstyle="round", fc=COL[n], ec="black"))
    ax3.text(x, .5, n, ha="center", va="center", weight="bold")
for i, l in enumerate(links):
    ax3.annotate("", (xs[i + 1] - .6, .5), (xs[i] + .6, .5), arrowprops=dict(arrowstyle="-", lw=2))
    ax3.text((xs[i] + xs[i + 1]) / 2, .78, l, ha="center", fontsize=9)
ax3.text(5, .05, "Cụm chung khung mã 4 = 4 vết nối thành chuỗi → phải đi CÙNG một phía (train hoặc chấm)", ha="center", fontsize=10, weight="bold")
fig.savefig(f"{OUT}/H2_khung_dung_chung_cum4.png", dpi=110); plt.close(fig)

# H3: khung ke nhau gan trung + 3 luot cung mot cho
fig, axs = plt.subplots(2, 3, figsize=(18, 7))
row1 = ["Cable_1/images/02/C01_A02_frame_000015.png", "Cable_1/images/02/C01_A02_frame_000018.png", "Cable_1/images/02/C01_A02_frame_000021.png"]
for ax, f in zip(axs[0], row1): show(ax, f, only={"001_00"}, title="lượt A02 — " + f.split("_")[-1])
r2 = [f for f in sorted(boxes) if any(v == "001_01" for v, *_ in boxes[f])]
by_pass = {}
for f in r2:
    by_pass.setdefault(f.split("/")[2], f)
for ax, (ps, f) in zip(axs[1], sorted(by_pass.items())[:3]):
    show(ax, f, only={"001_01"}, title=f"001_01 ở lượt {ps} — " + f.split("/")[-1])
for ax in axs[1][len(by_pass):]: ax.set_axis_off()
fig.suptitle("H3 — Hàng trên: khung kề nhau gần như giống hệt. Hàng dưới: cùng một vết quay lại ở các lượt khác nhau", fontsize=11)
fig.tight_layout(); fig.savefig(f"{OUT}/H3_khung_ke_va_luot.png", dpi=110); plt.close(fig)

# H4: so do ro
sim = json.load(open(sys.argv[2], encoding="utf-8"))["ket_qua_trung_binh_20_seed"]
names = {"1_ngau_nhien_theo_anh": "Ngẫu nhiên theo ảnh\n(70/30 kiểu thường)", "2_theo_vet": "Theo vết\n(anomaly_id)",
         "3_theo_cum_chung_khung": "Theo cụm\nchung khung"}
mets = [("anh_eval_vet_da_thay_o_train_%", "% ảnh chấm có vết ĐÃ thấy ở train"),
        ("vet_eval_co_khung_o_train_%", "% vết chấm có khung nằm ở train"),
        ("anh_eval_co_khung_ke_ben_o_train_%", "% ảnh chấm có khung kề (±3) ở train")]
fig, ax = plt.subplots(figsize=(12, 5)); w = .26
for j, (m, lab) in enumerate(mets):
    vals = [sim[k][m] for k in names]
    bars = ax.bar([i + (j - 1) * w for i in range(3)], vals, w, label=lab)
    for b, v in zip(bars, vals): ax.text(b.get_x() + b.get_width() / 2, v + 1, f"{v:g}", ha="center", fontsize=9)
ax.set_xticks(range(3)); ax.set_xticklabels(list(names.values())); ax.set_ylim(0, 110); ax.set_ylabel("%")
ax.legend(fontsize=9); ax.set_title("H4 — Rò dữ liệu khi chia Hydro (4.798 ảnh, 193 vết), trung bình 20 lần chia, 30 % làm phần chấm (V0)")
fig.tight_layout(); fig.savefig(f"{OUT}/H4_ro_theo_cach_chia.png", dpi=110); plt.close(fig)
print("xong", os.listdir(OUT))
