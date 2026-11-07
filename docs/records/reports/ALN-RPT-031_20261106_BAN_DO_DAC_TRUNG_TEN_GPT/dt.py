#!/usr/bin/env python3
"""ALN-RPT-031 — bản đồ đặc trưng từng nhóm tên GPT (nhóm của RPT-030), LineVue + Hydro: chân dung số đo · khác nhau giữa nhóm ·
cùng tên khác bộ · độ giống hình (DINOv2) · ảnh điển hình. 0 USD — đọc đặc điểm đã đo ở ALN-EXP-040 (`runs/ALN-EXP-040/do.json`)
+ tính embedding DINOv2 cho box GPT (máy cục bộ).

  python docs/records/reports/ALN-RPT-031_20261106_BAN_DO_DAC_TRUNG_TEN_GPT/dt.py
Ra: ket_qua.json · figs/h1_dac_diem.png · figs/h2_giong_hinh.png · figs/h3_dien_hinh.png"""
import collections
import json
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
DO = ROOT / "runs/ALN-EXP-040/do.json"
FIG = HERE / "figs"
NHOM = ["scratch (xước)", "abrasion (mài mòn)", "gouge (khoét / rãnh)", "scrape (cạo)", "dent / crush (dập / lõm)",
        "hư sợi (đứt / nứt / tách / sứt)", "ăn mòn / bẩn / vật lạ", "khác"]
NGAN = {n: n.split(" (")[0] for n in NHOM}
DAC = [("rong", "bề rộng px"), ("dai", "chiều dài px"), ("ti_le", "dài / rộng"), ("toi", "tối hơn nền (độ lệch chuẩn vành)"),
       ("nham", "độ nhám trong box"), ("canh", "mật độ cạnh"), ("bao_hoa", "bão hoà màu so vành")]
MIN_BOX = 5


def hinh(r, d):
    if d / max(r, 1) >= 4 and r < 40:
        return "dài mảnh"
    if d < 60:
        return "ngắn nhỏ"
    if r >= 60:
        return "to dày"
    return "gọn / vừa"


def nap():
    rows = [r for r in json.loads(DO.read_text(encoding="utf-8")) if r["nhom_box"] == "gpt"]
    for r in rows:
        r["hinh"] = hinh(r["dac"]["rong"], r["dac"]["dai"])
    return rows


def nhom_cua(rows):
    g = collections.OrderedDict()
    for bo in ("linevue", "hydro"):
        for n in NHOM:
            xs = [r for r in rows if r["bo"] == bo and r["nhan"] == n]
            if len(xs) >= MIN_BOX:
                g[(bo, n)] = xs
    return g


def chan_dung(xs):
    out = {"n": len(xs), "so_ten": len({r["ten"] for r in xs}), "ten": collections.Counter(r["ten"] for r in xs).most_common(4),
           "hinh": dict(collections.Counter(r["hinh"] for r in xs)), "chuyen_gia": dict(collections.Counter(r["chuyen_gia"] for r in xs if r["chuyen_gia"]).most_common(4))}
    for k, _ in DAC:
        v = np.array([r["dac"][k] for r in xs])
        out[k] = [round(float(np.percentile(v, 25)), 2), round(float(np.median(v)), 2), round(float(np.percentile(v, 75)), 2)]
    return out


def khac_nhau(a, b, top=3):
    """Cohen d từng đặc điểm (b so a; log cho rong / dai / ti_le) → top đặc điểm khác nhất."""
    out = []
    for k, ten in DAC:
        x = np.array([r["dac"][k] for r in a], float)
        y = np.array([r["dac"][k] for r in b], float)
        if k in ("rong", "dai", "ti_le"):
            x, y = np.log(x + 1), np.log(y + 1)
        s = np.sqrt((x.var(ddof=1) + y.var(ddof=1)) / 2) + 1e-9
        out.append((k, ten, float((y.mean() - x.mean()) / s)))
    return sorted(out, key=lambda t: -abs(t[2]))[:top]


def embed(rows):
    import torch
    from PIL import Image
    from transformers import AutoModel
    dv = AutoModel.from_pretrained(str(ROOT / "models/dinov2_small")).eval().to("cuda")
    mu, sd = torch.tensor([0.485, 0.456, 0.406]).view(3, 1, 1), torch.tensor([0.229, 0.224, 0.225]).view(3, 1, 1)
    E, cache = [], {}
    for r in rows:
        if r["tep"] not in cache:
            cache = {r["tep"]: Image.open(r["tep"]).convert("RGB")}
        im = cache[r["tep"]]
        x, y, w, h = r["bbox"]
        s = max(w, h) * 1.35 + 30
        x0, y0 = max(0, x + w / 2 - s / 2), max(0, y + h / 2 - s / 2)
        o = im.crop((int(x0), int(y0), int(min(im.width, x0 + s)), int(min(im.height, y0 + s)))).resize((224, 224))
        t = (torch.tensor(np.asarray(o), dtype=torch.float32).permute(2, 0, 1) / 255 - mu) / sd
        with torch.no_grad():
            E.append(dv(pixel_values=t[None].to("cuda")).last_hidden_state[0, 1:].mean(0).float().cpu().numpy())
    E = np.stack(E)
    return E / (np.linalg.norm(E, axis=1, keepdims=True) + 1e-9)


def main():
    rows = nap()
    g = nhom_cua(rows)
    E = embed(rows)
    pos = {id(r): i for i, r in enumerate(rows)}
    keys = list(g)
    tam = {k: E[[pos[id(r)] for r in g[k]]].mean(0) for k in keys}
    sim = np.array([[float(np.dot(tam[a], tam[b]) / (np.linalg.norm(tam[a]) * np.linalg.norm(tam[b]))) for b in keys] for a in keys])
    kq = {"nguon": "runs/ALN-EXP-040/do.json (box GPT; LineVue đã bỏ video _09)", "nhom": {}, "cap": [], "cung_ten": [],
          "giong_hinh": {"khoa": [f"{bo[:2].upper()}·{NGAN[n]}" for bo, n in keys], "cos": np.round(sim, 3).tolist()}}
    for k in keys:
        kq["nhom"][f"{k[0]}|{k[1]}"] = chan_dung(g[k])
        idx = [pos[id(r)] for r in g[k]]
        d = np.linalg.norm(E[idx] - tam[k], axis=1)
        kq["nhom"][f"{k[0]}|{k[1]}"]["dien_hinh"] = [g[k][j]["id"] for j in np.argsort(d)[:8]]
    for bo in ("linevue", "hydro"):
        ks = [k for k in keys if k[0] == bo]
        for i, a in enumerate(ks):
            for b in ks[i + 1:]:
                kq["cap"].append({"bo": bo, "a": a[1], "b": b[1], "khac": khac_nhau(g[a], g[b])})
    for n in NHOM:
        if ("linevue", n) in g and ("hydro", n) in g:
            kq["cung_ten"].append({"nhom": n, "khac": khac_nhau(g[("linevue", n)], g[("hydro", n)], 4),
                                   "cos": round(float(sim[keys.index(("linevue", n)), keys.index(("hydro", n))]), 3)})
    (HERE / "ket_qua.json").write_text(json.dumps(kq, ensure_ascii=False, indent=1), encoding="utf-8")
    ve(rows, g, keys, sim, kq)
    for k, v in kq["nhom"].items():
        print(k, v["n"], {d: v[d][1] for d, _ in DAC}, v["hinh"])


def ve(rows, g, keys, sim, kq):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from PIL import Image, ImageDraw, ImageFont
    FIG.mkdir(parents=True, exist_ok=True)
    # h1 — hộp số đo từng đặc điểm, LineVue (cam) cạnh Hydro (xanh)
    fig, ax = plt.subplots(len(DAC), 1, figsize=(15, 3.0 * len(DAC)))
    for a, (k, ten) in zip(ax, DAC):
        data, lab, mau = [], [], []
        for n in NHOM:
            for bo, c in (("linevue", "#e08a1e"), ("hydro", "#2f6fd0")):
                if (bo, n) in g:
                    data.append([r["dac"][k] for r in g[(bo, n)]])
                    lab.append(f"{NGAN[n]}\n{'LV' if bo == 'linevue' else 'HY'} ({len(g[(bo, n)])})")
                    mau.append(c)
        bp = a.boxplot(data, patch_artist=True, showfliers=False, widths=0.6)
        for p, c in zip(bp["boxes"], mau):
            p.set_facecolor(c)
            p.set_alpha(0.6)
        a.set_xticks(range(1, len(lab) + 1), lab, fontsize=8)
        a.set_title(ten, fontsize=11)
        if k in ("rong", "dai", "ti_le"):
            a.set_yscale("log")
        a.grid(axis="y", alpha=0.3)
    fig.suptitle("Chân dung số đo từng nhóm tên GPT — cam = LineVue · xanh = Hydro (hộp = 25–75 %, vạch = trung vị)", fontsize=13)
    fig.tight_layout(rect=(0, 0, 1, 0.98))
    fig.savefig(FIG / "h1_dac_diem.png", dpi=100)
    plt.close(fig)
    # h2 — độ giống hình (cos tâm DINOv2)
    fig, a = plt.subplots(figsize=(10, 8.5))
    im = a.imshow(sim, cmap="viridis", vmin=sim.min(), vmax=1)
    lab = kq["giong_hinh"]["khoa"]
    a.set_xticks(range(len(lab)), lab, rotation=60, ha="right", fontsize=9)
    a.set_yticks(range(len(lab)), lab, fontsize=9)
    for i in range(len(lab)):
        for j in range(len(lab)):
            a.text(j, i, f"{sim[i, j]:.2f}", ha="center", va="center", fontsize=7, color="white" if sim[i, j] < (sim.min() + 1) / 2 else "black")
    fig.colorbar(im, fraction=0.046)
    a.set_title("Độ giống hình giữa các nhóm tên GPT (cos tâm DINOv2; 1 = giống hệt)")
    fig.tight_layout()
    fig.savefig(FIG / "h2_giong_hinh.png", dpi=110)
    plt.close(fig)
    # h3 — 8 ảnh điển hình (gần tâm nhóm) mỗi nhóm × bộ
    f, fb = ImageFont.truetype("arial.ttf", 12), ImageFont.truetype("arialbd.ttf", 14)
    byid = {r["id"]: r for r in rows}
    L, o, cao = 260, 140, 140 + 22
    can = Image.new("RGB", (L + 8 * o, 10 + len(keys) * (cao + 6)), "white")
    d = ImageDraw.Draw(can)
    cache = {}
    for i, k in enumerate(keys):
        y0 = 6 + i * (cao + 6)
        v = kq["nhom"][f"{k[0]}|{k[1]}"]
        d.text((6, y0 + 4), f"{NGAN[k[1]]} · {'LineVue' if k[0] == 'linevue' else 'Hydro'}", fill=(200, 100, 0) if k[0] == "linevue" else (0, 80, 200), font=fb)
        d.text((6, y0 + 26), f"{v['n']} box · {v['so_ten']} tên", fill="black", font=f)
        d.text((6, y0 + 44), f"rộng {v['rong'][1]:.0f} · dài {v['dai'][1]:.0f} px", fill="black", font=f)
        d.text((6, y0 + 62), f"dài/rộng {v['ti_le'][1]:.1f} · tối {v['toi'][1]:+.2f}", fill="black", font=f)
        d.text((6, y0 + 80), "hình: " + max(v["hinh"], key=v["hinh"].get), fill=(90, 90, 90), font=f)
        if v["chuyen_gia"]:
            d.text((6, y0 + 98), "chuyên gia: " + ", ".join(f"{a} {b}" for a, b in list(v["chuyen_gia"].items())[:2])[:34], fill=(0, 70, 170), font=f)
        for j, rid in enumerate(v["dien_hinh"]):
            r = byid[rid]
            if r["tep"] not in cache:
                cache = {r["tep"]: Image.open(r["tep"]).convert("RGB")}
            im = cache[r["tep"]]
            x, y, w, h = r["bbox"]
            s = max(w, h) * 1.35 + 30
            x0, y1 = max(0, x + w / 2 - s / 2), max(0, y + h / 2 - s / 2)
            cr = im.crop((int(x0), int(y1), int(min(im.width, x0 + s)), int(min(im.height, y1 + s)))).copy()
            ImageDraw.Draw(cr).rectangle([x - x0, y - y1, x - x0 + w, y - y1 + h], outline=(255, 140, 0) if k[0] == "linevue" else (0, 90, 255),
                                         width=max(2, int(s / 110)))
            can.paste(cr.resize((o - 4, o - 4)), (L + j * o + 2, y0))
            d.text((L + j * o + 3, y0 + o - 3), f"{rid} {r['ten'][:13]}", fill=(60, 60, 60), font=f)
    can.save(FIG / "h3_dien_hinh.png")


if __name__ == "__main__":
    main()
