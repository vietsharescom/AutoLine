"""ALN-EXP-023 L-a (QĐ 106, Andy #866): gộp nháp GPT v2.3 + RF-DETR (EXP-021) offline trên 15 ảnh kiểm fold 1–3, 0 USD.
Biến thể khai trước trong README §2 (G · R · R10 · U1–U4); báo cả bảng + chồng lấn vết chỉ G / chỉ R / cả hai / không ai.
Ghi runs/ALN-EXP-023/la.json + la.json + figs/la_chong_lan.png, figs/la_pr.png.
"""
import importlib.util
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
A_DIR = ROOT / "experiments" / "ALN-EXP-021_20261103_A_RFDETR_TILE_PILOT_CHUAN_HYDRO"
sp = importlib.util.spec_from_file_location("a", A_DIR / "a.py")
A = importlib.util.module_from_spec(sp)
sp.loader.exec_module(A)
E1 = A.E1
OUT = ROOT / "runs" / "ALN-EXP-023"
OUT.mkdir(parents=True, exist_ok=True)


def iomin(a, b):
    ix0, iy0 = max(a[0], b[0]), max(a[1], b[1])
    ix1, iy1 = min(a[0] + a[2], b[0] + b[2]), min(a[1] + a[3], b[1] + b[3])
    if ix1 <= ix0 or iy1 <= iy0:
        return 0.0
    return (ix1 - ix0) * (iy1 - iy0) / max(1e-6, min(a[2] * a[3], b[2] * b[3]))


def nms_iomin(boxes, t=0.5):
    """boxes = [(id, box, uu_tien)] — giữ theo uu_tien giảm dần, bỏ box lồng / trùng (IoMin ≥ t) box đã giữ."""
    keep = []
    for b in sorted(boxes, key=lambda b: -b[2]):
        if all(iomin(b[1], k[1]) < t for k in keep):
            keep.append(b)
    return keep


def rf_nhap(v, gate=None, k=None, chi_iomin=False):
    v = sorted(v, key=lambda b: -b["score"])
    if gate is not None and (not v or v[0]["score"] < gate):
        return []
    if chi_iomin:
        v = [{"box": b[1], "score": b[2]} for b in nms_iomin([(i, b["box"], b["score"]) for i, b in enumerate(v)])]
    return v[:k] if k else v


ds, ref, crops = A.nap()
raw = {}
for f in (1, 2, 3):
    raw.update(json.loads((A.RUNS / "preds" / f"T1_f{f}_last.json").read_text(encoding="utf-8")))
ds_k = [a for a in ds if a["ma"] in raw]
sach = {a["ma"] for a in ds_k if not ref[a["ma"]]["box"]}
c3 = dict(E1.CFG["cham"], iou=0.3, fp_nho_px=10, phu_ti_le=0.5)
c5 = dict(E1.CFG["cham"], iou=0.5, fp_nho_px=10, phu_ti_le=0.5)

_, _, rs = E1._du_lieu_lv("goi_lv_v23.jsonl")
G = {a["ma"]: [tuple(b) for _, b in E1._anh_lv(a, ref, rs.get(f"lv|{a['ma']}|x1|0"))[0]] for a in ds_k}
R = {m: [tuple(b["box"]) for b in rf_nhap(raw[m], gate=0.3, k=10, chi_iomin=True)] for m in raw}
R5 = {m: [tuple(b["box"]) for b in rf_nhap(raw[m], gate=0.3, k=5, chi_iomin=True)] for m in raw}
R10 = {m: [tuple(b["box"]) for b in rf_nhap(raw[m], k=10)] for m in raw}


def gop(g, r, gpt_truoc=True, loc=True):
    out = {}
    for m in g:
        bx = [(f"g{i:03d}", b, 2.0 if gpt_truoc else 1.0) for i, b in enumerate(g[m])] + \
             [(f"r{i:03d}", b, 1.0 - i * 1e-3 if gpt_truoc else 2.0 - i * 1e-3) for i, b in enumerate(r.get(m, []))]
        out[m] = [b[1] for b in (nms_iomin(bx) if loc else bx)]
    return out


BIEN = {"G — GPT v2.3": G, "R — RF-DETR cổng + IoMin + top 10": R, "R10 — RF-DETR top 10 (cũ)": R10,
        "U1 — G ∪ R, không lọc": gop(G, R, loc=False), "U2 — G ∪ R, IoMin, GPT ưu tiên": gop(G, R, True),
        "U3 — G ∪ R, IoMin, RF-DETR ưu tiên": gop(G, R, False), "U4 — G ∪ R top 5, IoMin, GPT ưu tiên": gop(G, R5, True)}


def cham(pr_box):
    pr = {m: [(f"p{n:03d}", b) for n, b in enumerate(v)] for m, v in pr_box.items()}
    k3, _ = A._cham_tap(ds_k, ref, crops, pr, c3)
    k5, _ = A._cham_tap(ds_k, ref, crops, pr, c5)
    h3, h5 = A._tong(k3, ds_k, ref), A._tong(k5, ds_k, ref)
    tp3 = {i for k in k3 for i in k["tp_ref"]}
    tam = {i for k in k3 for i in k["vet_tim_thay"]}
    return {"P": h3["iou"]["p"], "R03": h3["iou"]["r"], "R05": h5["iou"]["r"], "R_tam": h3["tam"]["r"],
            "box_anh": h3["box_moi_anh"], "box_anh_sach": sum(len(pr_box.get(m, [])) for m in sach),
            "nho20_iou03": h3["theo_canh_ngan"]["<20"]}, tp3, tam


kq, hit = {}, {}
for ten, pr in BIEN.items():
    kq[ten], tp3, tam = cham(pr)
    hit[ten] = (tp3, tam)
refs = [r for a in ds_k for r in E1._anh_lv(a, ref, None)[1]]
lop = {r["id"]: r.get("lop", "?") for r in refs}
canh = {r["id"]: r["canh"] for r in refs}
chong = {}
for thuoc, j in (("IoU 0,3", 0), ("ghép tâm", 1)):
    g, r = hit["G — GPT v2.3"][j], hit["R — RF-DETR cổng + IoMin + top 10"][j]
    ids = set(lop)
    nhom = {"chỉ GPT": g - r, "chỉ RF-DETR": r - g, "cả hai": g & r, "không ai": ids - g - r}
    chong[thuoc] = {k: {"n": len(v), "lop": {l: sum(lop[i] == l for i in v) for l in sorted(set(lop.values()))},
                        "<20px": sum(canh[i] < 20 for i in v)} for k, v in nhom.items()}
u1 = kq["U1 — G ∪ R, không lọc"]["R03"]
mx = max(kq["G — GPT v2.3"]["R03"], kq["R — RF-DETR cổng + IoMin + top 10"]["R03"])
muc = "BỔ TRỢ" if u1 - mx >= 0.05 else "TRÙNG NHAU"
out = {"loai": "L-a offline khám phá (QĐ 102 / 106) — 15 ảnh kiểm fold 1–3 EXP-021, 43 vết", "anh_kiem": len(ds_k),
       "anh_sach": len(sach), "so_vet": len(lop), "bien_the": kq, "chong_lan": chong,
       "muc_ghi_truoc": {"R03_U1": u1, "max_R03_mot_nguon": mx, "chenh": u1 - mx, "ket": muc}}
for p in (OUT / "la.json", HERE / "la.json"):
    p.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
for ten, v in kq.items():
    print(f"{ten:40s} P {v['P'] and round(v['P'], 3)!s:6} R@0,3 {round(v['R03'], 3):5} R@0,5 {round(v['R05'], 3):5} "
          f"R tâm {round(v['R_tam'], 3):5} box/ảnh {v['box_anh']:4.1f} ảnh sạch {v['box_anh_sach']:3d} <20 {v['nho20_iou03']}")
for t, v in chong.items():
    print(t, {k: x["n"] for k, x in v.items()})
print("mức ghi trước:", out["muc_ghi_truoc"])

# --- hình (dataviz: slot 1 xanh = GPT, slot 2 cam = RF-DETR, slot 3 aqua = cả hai, xám = không ai; số ghi trực tiếp)
import matplotlib  # noqa: E402
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
MAU = {"chỉ GPT": "#2a78d6", "chỉ RF-DETR": "#eb6834", "cả hai": "#1baf7a", "không ai": "#c9c8c2"}
INK, INK2, NEN = "#0b0b0b", "#52514e", "#fcfcfb"
fig, ax = plt.subplots(figsize=(8.5, 3.3), facecolor=NEN)
ax.set_facecolor(NEN)
for y, thuoc in enumerate(("IoU 0,3", "ghép tâm")):
    x0 = 0
    for k in ("cả hai", "chỉ GPT", "chỉ RF-DETR", "không ai"):
        n = chong[thuoc][k]["n"]
        if n:
            ax.barh(y, n - 0.15, left=x0, height=0.55, color=MAU[k], edgecolor=NEN, linewidth=2)
            ax.text(x0 + n / 2, y, str(n), ha="center", va="center", fontsize=9, color=INK)
        x0 += n
ax.set_yticks([0, 1], ["IoU 0,3", "ghép tâm"], color=INK2)
ax.set_xlim(0, len(lop))
ax.set_xlabel(f"số vết (tổng {len(lop)}, 15 ảnh kiểm)", color=INK2)
ax.legend(handles=[plt.Rectangle((0, 0), 1, 1, color=MAU[k]) for k in MAU], labels=list(MAU), ncol=4, frameon=False,
          loc="upper center", bbox_to_anchor=(0.5, -0.32), fontsize=8.5, labelcolor=INK2)
ax.set_title("Vết GPT v2.3 và RF-DETR bắt được — trùng hay khác nhau", fontsize=10, color=INK)
ax.spines[["top", "right", "left"]].set_visible(False)
ax.tick_params(left=False, colors=INK2)
fig.tight_layout()
(HERE / "figs").mkdir(exist_ok=True)
fig.savefig(HERE / "figs" / "la_chong_lan.png", dpi=140, facecolor=NEN)

fig, ax = plt.subplots(figsize=(8.5, 5), facecolor=NEN)
ax.set_facecolor(NEN)
for ten, v in kq.items():
    mau = MAU["chỉ GPT"] if ten.startswith("G") else MAU["chỉ RF-DETR"] if ten.startswith("R") else MAU["cả hai"]
    ax.scatter(v["R03"], v["P"], s=40 + 10 * v["box_anh"], color=mau, edgecolor=NEN, linewidth=2, zorder=3)
    ax.annotate(f"{ten.split(' — ')[0]} ({v['box_anh']:.1f} box/ảnh)", (v["R03"], v["P"]), textcoords="offset points",
                xytext=(7, 3), fontsize=8, color=INK2)
ax.set_xlabel("R @ IoU 0,3", color=INK2)
ax.set_ylabel("P @ IoU 0,3", color=INK2)
ax.set_title("L-a — nháp từng nguồn (xanh GPT · cam RF-DETR) và nháp gộp (aqua); cỡ chấm = box / ảnh", fontsize=9.5, color=INK)
ax.grid(alpha=0.25, color=INK2)
ax.spines[["top", "right"]].set_visible(False)
ax.tick_params(colors=INK2)
fig.tight_layout()
fig.savefig(HERE / "figs" / "la_pr.png", dpi=140, facecolor=NEN)
print("ok")
