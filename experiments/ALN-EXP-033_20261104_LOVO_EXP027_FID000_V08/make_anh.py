"""ALN-EXP-033 — hình minh hoạ (sau DONE, không đổi số): box máy đã lưu của EXP-027 tô màu theo loại FID-000 v0.9 N3.
Không train, không gọi API, không chấm số mới. Đọc gold E3 để vẽ → GHI sổ đọc gold (LG-5).

    python experiments/ALN-EXP-033_20261104_LOVO_EXP027_FID000_V08/make_anh.py

f2_loai_box.png  — box máy chia theo loại (từ lovo.json, trung bình seed)
f3_anh_that.png  — ảnh thật: GPT · Hydro 1 · U2 (seed 0), màu theo loại
f4_vi_du.png     — phóng to từng ví dụ: TP · kéo sửa · trùng · xoá · bất định, ghi IoU
"""
import importlib.util
import json
import time
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from PIL import Image, ImageDraw, ImageFont  # noqa: E402

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sp = importlib.util.spec_from_file_location("s0", next((ROOT / "experiments").glob("ALN-EXP-027_*/s0.py")))
S0 = importlib.util.module_from_spec(sp)
sp.loader.exec_module(S0)
from autoline import score as SC  # noqa: E402

SEED = 0
CHON = ["E3-01", "E3-05", "E3-17", "E3-16"]          # nhiều vết · vệt to · cáp to · ảnh không có gold; + 2 ảnh inspection_04 (tự thêm)
LOAI = ["tp", "fp_keo", "fp_trung", "bat_dinh", "fp_xoa"]
TEN_LOAI = {"tp": "khớp IoU ≥ 0,5 (TP)", "fp_keo": "kéo sửa (tâm trong vết chưa khớp)", "fp_trung": "trùng (vết đã khớp)",
            "bat_dinh": "trong vùng bất định (ngoài mẫu số P)", "fp_xoa": "cần xoá"}
MAU = {"tp": (30, 90, 230), "fp_keo": (150, 60, 200), "fp_trung": (240, 140, 0), "bat_dinh": (150, 150, 150), "fp_xoa": (220, 30, 30)}
GOLD = (0, 170, 0)
FIGS = HERE / "figs"


def hex_(c):
    return "#%02x%02x%02x" % c


def font(n):
    try:
        return ImageFont.truetype("arial.ttf", n)
    except OSError:
        return ImageFont.load_default()


def hinh_loai_box():
    """f2: chỉ đọc lovo.json — không đọc gold."""
    T = json.loads((HERE / "lovo.json").read_text(encoding="utf-8"))["tom_tat"]
    nguon = [("gpt_v23", "GPT v2.3"), ("p23_hydro1", "Hydro 1"), ("u2_gpt_hydro1", "U2 (GPT + Hydro 1)")]
    k_lovo = {"tp": "tp", "fp_keo": "fp_keo", "fp_trung": "fp_trung", "bat_dinh": "n_bat_dinh", "fp_xoa": "fp_xoa"}
    fig, (a, b) = plt.subplots(1, 2, figsize=(13, 3.8), gridspec_kw={"width_ratios": [1.6, 1]})
    for i, (k, ten) in enumerate(nguon):
        x = 0
        for lo in LOAI:
            v = T[k][k_lovo[lo]]
            a.barh(i, v, left=x, color=hex_(MAU[lo]), edgecolor="white", label=TEN_LOAI[lo] if i == 0 else None)
            if v >= 6:
                a.text(x + v / 2, i, f"{v:.0f}", ha="center", va="center", color="white", fontsize=9)
            x += v
        a.text(x + 2, i, f"{x:.0f} box · P@0,5 = {T[k]['P_05']:.2f}", va="center", fontsize=9)
    a.set_yticks(range(3), [t for _, t in nguon])
    a.set_xlim(0, 185)
    a.set_xlabel("box máy trên 20 ảnh gold E3 (trung bình seed)")
    a.set_title("(a) Người duyệt sẽ gặp gì: box máy chia theo loại (FID-000 v0.9 N3)", fontsize=10)
    a.legend(fontsize=8, frameon=False, loc="upper center", bbox_to_anchor=(0.5, -0.22), ncol=3)
    for s in ("top", "right"):
        a.spines[s].set_visible(False)
    # (b) vết gold: khớp / bị bỏ sót (60 vết)
    for i, (k, ten) in enumerate(nguon):
        tp = T[k]["tp"]
        b.barh(i, tp, color=hex_(MAU["tp"]))
        b.barh(i, 60 - tp, left=tp, color="#dddddd")
        b.text(tp / 2, i, f"{tp:.0f}", ha="center", va="center", color="white", fontsize=9)
        b.text(tp + (60 - tp) / 2, i, f"sót IoU 0,5: {60 - tp:.0f}", ha="center", va="center", fontsize=8)
    b.set_yticks(range(3), ["", "", ""])
    b.set_xlim(0, 60)
    b.set_xlabel("60 vết gold")
    b.set_title("(b) Vết gold: khớp @ 0,5 / chưa khớp", fontsize=10)
    for s in ("top", "right"):
        b.spines[s].set_visible(False)
    fig.tight_layout()
    fig.savefig(FIGS / "f2_loai_box.png", dpi=130)
    plt.close(fig)


def ve_hop(d, b, mau, w):
    if isinstance(b[0], (list, tuple)):
        d.polygon([tuple(p) for p in b], outline=mau, width=w)
    else:
        d.rectangle([b[0], b[1], b[0] + b[2], b[1] + b[3]], outline=mau, width=w)


def main():
    FIGS.mkdir(exist_ok=True)
    hinh_loai_box()
    d = S0.nap()
    e3, ref = d["e3"], d["ref_e3"]
    with open(S0.RUNS / "so_doc_gold.jsonl", "a", encoding="utf-8") as f:                 # LG-5
        f.write(json.dumps({"at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                            "buoc": "ALN-EXP-033 make_anh (hình minh hoạ sau DONE, không chấm số mới)",
                            "gold_sha256": S0.C["gold"]["sha256"], "script_sha256": S0._sha(Path(__file__))}) + "\n")
    anh = {a["ma"]: a for a in e3}
    frames = sorted(ref)
    chon = list(dict.fromkeys(CHON[:3] + sorted(m for m in frames if anh[m]["run"] == "inspection_04") + CHON[3:]))
    crops = S0._crops()
    cf = S0._r(S0.RUNS / "diem_lam_viec.json")["chon"]
    rf = {m: S0.lay_nhap(v, **cf) for m, v in S0._r(S0.RUNS / "preds" / f"p23_hydro1_s{SEED}.json").items()}
    rs = {}
    for x in (S0.RUNS / S0.C["gpt"]["jsonl"]).read_text(encoding="utf-8").splitlines():
        if x.strip():
            r = json.loads(x)
            if r["key"] not in rs or not r.get("error"):
                rs[r["key"]] = r
    gb = {a["ma"]: [tuple(b) for _, b in S0.E1._anh_lv(a, ref, rs[f"lv|{a['ma']}|x1|0"])[0]] for a in e3}
    nhanh = [("GPT v2.3", gb), (f"Hydro 1 · seed {SEED}", rf), (f"U2 · seed {SEED}", S0.gop_u2(gb, rf))]

    golds = [SC.GoldBox(f"{m}#g{i}", m, "defect", tuple(b["bbox"])) for m in frames for i, b in enumerate(ref[m]["box"])]
    bat_dinh = {m: [tuple(b["bbox"]) for b in ref[m]["bat_dinh"]] for m in frames}
    loai_nh = []
    for _, bx in nhanh:
        preds = [SC.Pred(f"{m}#p{i}", m, "defect", tuple(b)) for m in frames for i, b in enumerate(bx.get(m, []))]
        fp = SC.fp_ba_loai(preds, golds, set(frames), bat_dinh=bat_dinh)
        loai_nh.append(({p.pred_id: p for p in preds}, fp["loai"]))

    # f3 — ảnh thật: hàng = nguồn, cột = ảnh
    o_w, o_h, top, left = 330, 600, 95, 190
    out = Image.new("RGB", (left + o_w * len(chon), top + o_h * len(nhanh) + 70), "white")
    dr0 = ImageDraw.Draw(out)
    for j, ma in enumerate(chon):
        n_g, n_b = len(ref[ma]["box"]), len(ref[ma]["bat_dinh"])
        dr0.text((left + j * o_w + 8, 10), f"{ma} · {anh[ma]['run'].replace('_20240617', '')}", fill="black", font=font(18))
        dr0.text((left + j * o_w + 8, 36), f"{n_g} vết gold · {n_b} bất định", fill="#444", font=font(16))
    for i, (ten, nb) in enumerate(nhanh):
        dr0.text((10, top + i * o_h + o_h // 2 - 20), ten, fill="black", font=font(20))
        pmap, loai = loai_nh[i]
        for j, ma in enumerate(chon):
            im = Image.open(S0.RAW / anh[ma]["path"]).convert("RGB")
            dr = ImageDraw.Draw(im)
            for b in ref[ma]["bat_dinh"]:
                ve_hop(dr, b.get("obb") or b["bbox"], (230, 200, 0), 3)
            for b in ref[ma]["box"]:
                ve_hop(dr, b.get("obb") or b["bbox"], GOLD, 5)
            dem = {k: 0 for k in LOAI}
            for pid, p in pmap.items():
                if p.frame_id == ma:
                    ve_hop(dr, p.box, MAU[loai[pid]], 4)
                    dem[loai[pid]] += 1
            x0, y0, x1, y1 = [int(round(v)) for v in crops[ma]]
            c = im.crop((x0, y0, x1, y1))
            c.thumbnail((o_w - 16, o_h - 46))
            out.paste(c, (left + j * o_w + 8, top + i * o_h))
            dr0.text((left + j * o_w + 8, top + i * o_h + c.size[1] + 4),
                     " ".join(f"{k.replace('fp_', '')}:{v}" for k, v in dem.items() if v), fill="#333", font=font(14))
    y = top + o_h * len(nhanh) + 15
    x = 10
    for k, c in [("gold", GOLD), ("bất định (gold)", (230, 200, 0))] + [(TEN_LOAI[k], MAU[k]) for k in LOAI]:
        dr0.rectangle([x, y + 4, x + 26, y + 22], outline=c, width=4)
        dr0.text((x + 32, y + 2), k, fill="black", font=font(16))
        x += 46 + int(dr0.textlength(k, font=font(16)))
    out.save(FIGS / "f3_anh_that.jpg", quality=88)

    # f4 — phóng to ví dụ (U2 seed 0): mỗi loại 1–2 ví dụ, ghi IoU với vết gần nhất
    pmap, loai = loai_nh[2]
    gtheo = {}
    for g in golds:
        gtheo.setdefault(g.frame_id, []).append(g)
    vd = []
    for lo, n in (("tp", 2), ("fp_keo", 3), ("fp_trung", 1), ("bat_dinh", 1), ("fp_xoa", 2)):
        ung = sorted((pid for pid in pmap if loai[pid] == lo), key=lambda pid: -pmap[pid].box[2] * pmap[pid].box[3])
        ung = [pid for pid in ung if pmap[pid].frame_id in chon] + [pid for pid in ung if pmap[pid].frame_id not in chon]
        da = set()
        for pid in ung:                                                                    # mỗi loại: ví dụ ở ảnh khác nhau
            if len(da) < n and pmap[pid].frame_id not in da:
                da.add(pmap[pid].frame_id)
                vd.append((lo, pid))
    o, cot = 360, 5
    hang = -(-len(vd) // cot)
    out = Image.new("RGB", (o * cot, (o + 80) * hang), "white")
    dr0 = ImageDraw.Draw(out)
    for k, (lo, pid) in enumerate(vd):
        j, oy = k % cot, (k // cot) * (o + 80)
        p = pmap[pid]
        gs = gtheo.get(p.frame_id, [])
        iou_max = max((SC.iou(p.box, g.box) for g in gs), default=0.0)
        g_gan = max(gs, key=lambda g: SC.iou(p.box, g.box), default=None)
        ks = [p.box] + ([g_gan.box] if g_gan and iou_max > 0 else [])
        x0, y0 = min(b[0] for b in ks), min(b[1] for b in ks)
        x1, y1 = max(b[0] + b[2] for b in ks), max(b[1] + b[3] for b in ks)
        pad = max(40, 0.35 * max(x1 - x0, y1 - y0))
        im = Image.open(S0.RAW / anh[p.frame_id]["path"]).convert("RGB")
        dr = ImageDraw.Draw(im)
        for b in ref[p.frame_id]["bat_dinh"]:
            ve_hop(dr, b.get("obb") or b["bbox"], (230, 200, 0), 3)
        for b in ref[p.frame_id]["box"]:
            ve_hop(dr, b.get("obb") or b["bbox"], GOLD, 4)
        ve_hop(dr, p.box, MAU[lo], 4)
        cx, cy = p.box[0] + p.box[2] / 2, p.box[1] + p.box[3] / 2
        dr.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=MAU[lo])
        c = im.crop((max(0, int(x0 - pad)), max(0, int(y0 - pad)), min(im.width, int(x1 + pad)), min(im.height, int(y1 + pad))))
        s = min((o - 10) / c.width, (o - 10) / c.height)                                  # phóng to cả ô nhỏ
        c = c.resize((max(1, int(c.width * s)), max(1, int(c.height * s))), Image.LANCZOS)
        out.paste(c, (j * o + 5, oy + 5))
        dr0.text((j * o + 8, oy + o + 4), TEN_LOAI[lo].split(" (")[0], fill=hex_(MAU[lo]), font=font(18))
        dr0.text((j * o + 8, oy + o + 28), f"{p.frame_id} · IoU với vết gần nhất {iou_max:.2f}", fill="#333", font=font(15))
        dr0.text((j * o + 8, oy + o + 50), f"box {p.box[2]:.0f}×{p.box[3]:.0f} px · chấm = tâm box", fill="#666", font=font(15))
    out.save(FIGS / "f4_vi_du.jpg", quality=90)
    print("ảnh:", chon)
    print("ví dụ:", [(lo, pid) for lo, pid in vd])
    print("ok figs/f2_loai_box.png · f3_anh_that.jpg · f4_vi_du.jpg")


if __name__ == "__main__":
    main()
