"""ALN-EXP-041 — bản đồ đặc trưng từng lớp RF-DETR (README v0.1 APPROVED, QĐ 160). 0 USD, không train.

    python scripts/run_exp.py ALN-EXP-041 -- python experiments/ALN-EXP-041_20261106_BAN_DO_DAC_TRUNG_RFDETR/rf.py --buoc <du_doan|ban_do>
du_doan: RF-DETR 7 lớp Hydro trên 258 khung Hydro E1 + 43 ảnh LineVue bộ train (pilot trừ P17 / P19 · E2 · L01);
         RF-DETR 1 lớp p23 trên E2 + L01 (chưa học). Ô vuông 512, chồng 25 %, ngưỡng 0,3, NMS IoU 0,5 theo lớp.
ban_do:  đặc điểm (EXP-040) + chân dung / Cohen d / giống hình DINOv2 (RPT-031) theo lớp RF-DETR × bộ; ghép GPT / người theo luật tâm E1.
Không chạy trên gold E3 / Q4 / `_09` / `_14`.
"""
import argparse
import collections
import importlib.util
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
RUNS = ROOT / "runs" / "ALN-EXP-041"
FIG = HERE / "figs"
HYDRO7 = ["bent strand", "broken strand", "crushed", "deposit", "long scratch", "spaced strand", "welded strand"]   # EXP-029 tb.HYDRO7
CK = {"hydro7": "models/rfdetr_hydro_lvl_exp010/box_s0/checkpoint_best_total.pth", "hydro1_p23": "runs/ALN-EXP-027/models/p23_hydro1_s0/last.ckpt"}
O, CHONG, NGUONG, NMS = 512, 0.25, 0.3, 0.5
LV_BO = {"pilot": ("runs/ALN-044/pilot/danh_sach.json", "anh", "runs/ALN-176/cvat/pilot_t11_khoa_20261105_qd138.json"),
         "e2": ("runs/ALN-135/e2_e3_danh_sach.json", "e2", "runs/ALN-176/cvat/e2_khoa_20261105_qd138.json"),
         "l01": ("runs/STAGE1/lo_L01/danh_sach.json", "anh", "runs/ALN-176/cvat/stage1_L01_khoa_20261105_qd138.json")}


def _mod(ten, tep):
    sp = importlib.util.spec_from_file_location(ten, tep)
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


def _r(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def _w(p, o):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(o, ensure_ascii=False, indent=1), encoding="utf-8")


def anh():
    """→ danh sách {ma, bo, tep, nguoi: [{lop, bbox}]} cho Hydro E1 + LineVue bộ train."""
    TH = _mod("ten_hy", ROOT / "experiments/ALN-EXP-039_20261106_GPT_GOI_TEN_HYDRO/ten_hy.py")
    D, theo, ds = TH.khung_e1()
    out = [{"ma": k, "bo": "hydro", "tap": "e1", "tep": str(D["raw"] / D["khung"][k]["tep"]),
            "nguoi": [{"lop": b["lop"], "bbox": list(b["bbox"])} for b in theo.get(k, [])]} for k in ds]
    for bo, (ds_tep, khoa, nhan) in LV_BO.items():
        dsa = {a["ma"]: a for a in _r(ROOT / ds_tep)[khoa]}
        nh = _r(ROOT / nhan)["anh"]
        for ma, a in dsa.items():
            if ma in ("P17", "P19") or "inspection_09_" in a["path"] or "inspection_14_" in a["path"]:
                continue
            out.append({"ma": ma, "bo": "linevue", "tap": bo, "tep": str(ROOT / "data/raw/linevue" / a["path"]), "path": a["path"],
                        "nguoi": [{"lop": b["lop"], "bbox": list(b["bbox"])} for b in nh.get(ma, {}).get("box", [])]})
    return out


def _iou(a, b):
    ix0, iy0 = max(a[0], b[0]), max(a[1], b[1])
    ix1, iy1 = min(a[0] + a[2], b[0] + b[2]), min(a[1] + a[3], b[1] + b[3])
    i = max(0.0, ix1 - ix0) * max(0.0, iy1 - iy0)
    u = a[2] * a[3] + b[2] * b[3] - i
    return i / u if u > 0 else 0.0


def _nms(bs):
    bs = sorted(bs, key=lambda b: -b["diem"])
    giu = []
    for b in bs:
        if all(not (g["lop"] == b["lop"] and _iou(g["bbox"], b["bbox"]) > NMS) for g in giu):
            giu.append(b)
    return giu


def _o_vuong(W, H):
    buoc = int(O * (1 - CHONG))
    xs = sorted({min(x, max(0, W - O)) for x in range(0, max(1, W - O) + buoc, buoc)})
    ys = sorted({min(y, max(0, H - O)) for y in range(0, max(1, H - O) + buoc, buoc)})
    return [(x, y) for y in ys for x in xs]


def du_doan():
    import rfdetr
    from PIL import Image
    ds = anh()
    out = {}
    for ten, ck in CK.items():
        m = rfdetr.RFDETRSmall(pretrain_weights=str(ROOT / ck))
        chay = [a for a in ds if ten == "hydro7" or (a["bo"] == "linevue" and a["tap"] in ("e2", "l01"))]
        res = {}
        for a in chay:
            im = Image.open(a["tep"]).convert("RGB")
            got = []
            for x0, y0 in _o_vuong(*im.size):
                d = m.predict(im.crop((x0, y0, x0 + min(O, im.width), y0 + min(O, im.height))), threshold=NGUONG)
                for (x1, y1, x2, y2), sc, cid in zip(d.xyxy, d.confidence, d.class_id):
                    if ten == "hydro7":
                        if not 0 <= int(cid) < 7:
                            continue
                        lop = HYDRO7[int(cid)]
                    else:
                        lop = "lỗi"
                    got.append({"lop": lop, "diem": float(sc), "bbox": [float(x1) + x0, float(y1) + y0, float(x2 - x1), float(y2 - y1)]})
            res[a["ma"]] = _nms(got)
        out[ten] = res
        del m
        print(ten, len(chay), "ảnh ·", sum(len(v) for v in res.values()), "box")
    _w(RUNS / "du_doan.json", {"cau_hinh": {"o": O, "chong": CHONG, "nguong": NGUONG, "nms": NMS, "ck": CK}, "anh": ds, "du_doan": out})


def ban_do():
    from autoline import tim_vung as tv
    BD = _mod("bd", ROOT / "experiments/ALN-EXP-040_20261106_BAN_DO_DINH_NGHIA_LOI/bd.py")
    DT = _mod("dt", ROOT / "docs/records/reports/ALN-RPT-031_20261106_BAN_DO_DAC_TRUNG_TEN_GPT/dt.py")
    HT = _mod("hinh_ten", ROOT / "experiments/ALN-EXP-039_20261106_GPT_GOI_TEN_HYDRO/hinh_ten.py")
    from PIL import Image
    dd = _r(RUNS / "du_doan.json")
    ds = {a["ma"]: a for a in dd["anh"]}
    # box GPT cùng ảnh (Hydro: EXP-039 · LineVue: RPT-026 theo đường dẫn ảnh)
    gpt = collections.defaultdict(list)
    for b in HT.nap_hy():
        gpt[b["khung"]].append(b)
    p2ma = {a.get("path"): m for m, a in ds.items() if a["bo"] == "linevue"}
    for b in HT.nap_lv():
        if b["anh"] in p2ma:
            gpt[p2ma[b["anh"]]].append(b)
    rows = []
    for ten, res in dd["du_doan"].items():
        for ma, bs in res.items():
            a = ds[ma]
            im = np.asarray(Image.open(a["tep"]).convert("RGB"))
            for k, b in enumerate(bs):
                f = BD.dac_diem(im, b["bbox"])
                if f is None:
                    continue
                ng = [n["lop"] for n in a["nguoi"] if tv.tam_trong(tuple(b["bbox"]), tuple(n["bbox"]), 5, 0.25)]
                gp = [g["nhom"] for g in gpt.get(ma, []) if tv.tam_trong(tuple(b["bbox"]), (g["x"], g["y"], g["w"], g["h"]), 5, 0.25)]
                rows.append({"id": f"{'R7' if ten == 'hydro7' else 'R1'}-{ma}-{k:02d}", "model": ten, "bo": a["bo"], "nhan": b["lop"],
                             "ten": b["lop"], "diem": b["diem"], "chuyen_gia": ng[0] if ng else "không trúng", "gpt": gp[0].split(" (")[0] if gp else "-",
                             "anh": ma, "tep": a["tep"], "bbox": b["bbox"], "dac": f})
    for r in rows:
        r["hinh"] = DT.hinh(r["dac"]["rong"], r["dac"]["dai"])
    E = DT.embed(rows)
    kq = {"box": dict(collections.Counter(f"{r['model']}|{r['bo']}" for r in rows)), "nhom": {}, "cap": [], "ma_tran": {}}
    g = collections.OrderedDict()
    for (mo, bo) in (("hydro7", "hydro"), ("hydro7", "linevue"), ("hydro1_p23", "linevue")):
        for lop in sorted({r["nhan"] for r in rows if r["model"] == mo and r["bo"] == bo}):
            xs = [i for i, r in enumerate(rows) if r["model"] == mo and r["bo"] == bo and r["nhan"] == lop]
            if len(xs) >= 5:
                g[(mo, bo, lop)] = xs
    tam = {k: E[v].mean(0) for k, v in g.items()}
    keys = list(g)
    sim = np.array([[float(tam[a] @ tam[b] / (np.linalg.norm(tam[a]) * np.linalg.norm(tam[b]))) for b in keys] for a in keys])
    for k, idx in g.items():
        xs = [rows[i] for i in idx]
        cd = DT.chan_dung(xs)
        cd["gpt_tai_box"] = dict(collections.Counter(r["gpt"] for r in xs).most_common(4))
        cd["dien_hinh"] = [rows[idx[j]]["id"] for j in np.argsort(np.linalg.norm(E[idx] - tam[k], axis=1))[:8]]
        cd["diem_tv"] = round(float(np.median([r["diem"] for r in xs])), 2)
        kq["nhom"]["|".join(k)] = cd
    for mo, bo in (("hydro7", "hydro"), ("hydro7", "linevue")):
        ks = [k for k in keys if k[0] == mo and k[1] == bo]
        for i, a in enumerate(ks):
            for b in ks[i + 1:]:
                kq["cap"].append({"bo": bo, "a": a[2], "b": b[2], "khac": DT.khac_nhau([rows[j] for j in g[a]], [rows[j] for j in g[b]])})
        kq["ma_tran"][f"{mo}|{bo}|chuyen_gia"] = _dem(rows, mo, bo, "chuyen_gia")
        kq["ma_tran"][f"{mo}|{bo}|gpt"] = _dem(rows, mo, bo, "gpt")
    kq["giong_hinh"] = {"khoa": ["·".join((("R7" if k[0] == "hydro7" else "R1"), k[1][:2].upper(), k[2])) for k in keys], "cos": np.round(sim, 3).tolist()}
    _w(HERE / "ket_qua.json", kq)
    _w(RUNS / "rows.json", [{k: v for k, v in r.items()} for r in rows])
    ve(rows, g, keys, sim, kq)
    for k, v in kq["nhom"].items():
        print(k, v["n"], {d: v[d][1] for d in ("rong", "dai", "ti_le")}, "chuyên gia", v["chuyen_gia"], "gpt", v["gpt_tai_box"])


def _dem(rows, mo, bo, cot):
    c = collections.Counter(f"{r['nhan']} → {r[cot]}" for r in rows if r["model"] == mo and r["bo"] == bo)
    return dict(c.most_common())


def ve(rows, g, keys, sim, kq):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from PIL import Image, ImageDraw, ImageFont
    FIG.mkdir(exist_ok=True)
    fig, a = plt.subplots(figsize=(10, 8.5))
    im = a.imshow(sim, cmap="viridis", vmin=sim.min(), vmax=1)
    lab = kq["giong_hinh"]["khoa"]
    a.set_xticks(range(len(lab)), lab, rotation=60, ha="right", fontsize=8)
    a.set_yticks(range(len(lab)), lab, fontsize=8)
    for i in range(len(lab)):
        for j in range(len(lab)):
            a.text(j, i, f"{sim[i, j]:.2f}", ha="center", va="center", fontsize=6, color="white" if sim[i, j] < (sim.min() + 1) / 2 else "black")
    fig.colorbar(im, fraction=0.046)
    a.set_title("Độ giống hình giữa các lớp RF-DETR (R7 = 7 lớp Hydro · R1 = 1 lớp p23; HY / LI = bộ)")
    fig.tight_layout()
    fig.savefig(FIG / "h2_giong_hinh.png", dpi=110)
    plt.close(fig)
    f, fb = ImageFont.truetype("arial.ttf", 12), ImageFont.truetype("arialbd.ttf", 14)
    byid = {r["id"]: r for r in rows}
    L, o, cao = 270, 140, 140 + 22
    can = Image.new("RGB", (L + 8 * o, 10 + len(keys) * (cao + 6)), "white")
    d = ImageDraw.Draw(can)
    cache = {}
    for i, k in enumerate(keys):
        y0 = 6 + i * (cao + 6)
        v = kq["nhom"]["|".join(k)]
        d.text((6, y0 + 4), f"{'RF 7 lớp' if k[0] == 'hydro7' else 'RF 1 lớp'} · {k[2]}", fill=(0, 110, 0), font=fb)
        d.text((6, y0 + 24), f"{'Hydro' if k[1] == 'hydro' else 'LineVue'} · {v['n']} box · điểm TV {v['diem_tv']}", fill="black", font=f)
        d.text((6, y0 + 42), f"rộng {v['rong'][1]:.0f} · dài {v['dai'][1]:.0f} · dài/rộng {v['ti_le'][1]:.1f}", fill="black", font=f)
        d.text((6, y0 + 60), "người: " + ", ".join(f"{a} {b}" for a, b in list(v["chuyen_gia"].items())[:2])[:36], fill=(0, 70, 170), font=f)
        d.text((6, y0 + 78), "GPT: " + ", ".join(f"{a} {b}" for a, b in list(v["gpt_tai_box"].items())[:2])[:38], fill=(200, 100, 0), font=f)
        for j, rid in enumerate(v["dien_hinh"]):
            r = byid[rid]
            if r["tep"] not in cache:
                cache = {r["tep"]: Image.open(r["tep"]).convert("RGB")}
            imm = cache[r["tep"]]
            x, y, w, h = r["bbox"]
            s = max(w, h) * 1.35 + 30
            x0, y1 = max(0, x + w / 2 - s / 2), max(0, y + h / 2 - s / 2)
            cr = imm.crop((int(x0), int(y1), int(min(imm.width, x0 + s)), int(min(imm.height, y1 + s)))).copy()
            ImageDraw.Draw(cr).rectangle([x - x0, y - y1, x - x0 + w, y - y1 + h], outline=(0, 200, 0), width=max(2, int(s / 110)))
            can.paste(cr.resize((o - 4, o - 4)), (L + j * o + 2, y0))
            d.text((L + j * o + 3, y0 + o - 3), f"{r['chuyen_gia'][:12]} · {r['gpt'][:8]}", fill=(60, 60, 60), font=f)
    can.save(FIG / "h3_dien_hinh.png")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--buoc", required=True, choices=["du_doan", "ban_do"])
    {"du_doan": du_doan, "ban_do": ban_do}[ap.parse_args().buoc]()
