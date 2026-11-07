"""ALN-EXP-044 v0.2 (QĐ 163) — khảo sát bề rộng sợi + luật gộp vết dài QĐ 133 Q1. 0 USD.

    python scripts/run_exp.py ALN-EXP-044 -- python experiments/ALN-EXP-044_20261107_BE_RONG_SOI_LUAT_GOP_VET_DAI/gv.py --buoc soi
Bước soi: đo từng ảnh pilot (25) + Q4 (30) trong mask dải cáp đã lưu → trung vị theo video → soi_px_may.json
          + hình thước figs/soi_theo_video.png cho Andy xác nhận (README §3.1 bước 4).
"""
import argparse
import json
import statistics as st
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
from autoline import be_rong_soi as B  # noqa: E402

RUNS = ROOT / "runs" / "ALN-EXP-044"
FIG = HERE / "figs"
ANH = ROOT / "data" / "raw" / "linevue"
BO = {
    "pilot": {"ds": ROOT / "runs/ALN-044/pilot/danh_sach.json", "dc": ROOT / "runs/ALN-EXP-019/dai_cap"},
    "q4": {"ds": ROOT / "runs/ALN-EXP-032/q4/e1_ds.json", "dc": ROOT / "runs/ALN-EXP-032/q4/dai_cap"},
}
CU = (72, 78)            # số cũ LineVue (LVL, 18 / 20 ảnh) — khoảng đối chiếu ± 15 %


def _video(path):
    """Khoá video lấy từ TÊN TỆP gốc (danh sách Q4 đặt tên ngắn khác pilot: old_video_1_20240617 = old_old_video_1_k_655xxx_win_20240617_10_06_12)."""
    import re
    m = re.search(r"(new_inspection_\d+|old_old_video_\d+)", path)
    return m.group(1).replace("new_", "") if m else Path(path).stem


def nap(bo):
    c = BO[bo]
    ds = json.loads(c["ds"].read_text(encoding="utf-8"))["anh"]
    dc = {r["ma"]: r for r in json.loads((c["dc"] / "dai_cap.json").read_text(encoding="utf-8"))["anh"]}
    return [(a, dc.get(a["ma"]), c["dc"] / "mask" / f"{a['ma']}.png") for a in ds]


def buoc_soi():
    from PIL import Image
    rows = []
    for bo in BO:
        for a, d, fm in nap(bo):
            r = {"bo": bo, "ma": a["ma"], "video": _video(a["path"]), "path": a["path"]}
            if d is None or not fm.exists():
                r.update(soi_px=None, ly_do="khong_mask")
            else:
                g = np.asarray(Image.open(ANH / a["path"]).convert("L"), dtype=np.float32)
                m = np.asarray(Image.open(fm)) > 127
                r.update(B.do_soi(g, m), crop_xyxy=d.get("crop_xyxy"))
                if r["soi_px"] is None:
                    r["ly_do"] = "khong_dinh"
            rows.append(r)
            print(f"  {bo} {r['ma']} {r['video']}: sợi {r.get('soi_px')} px · góc {r.get('goc_do')}° · ngang {r.get('kc_ngang_px')} · nhất quán {r.get('nhat_quan')} · dải {r.get('rong_dai_px')} px", flush=True)
    RUNS.mkdir(parents=True, exist_ok=True)
    (RUNS / "soi_anh.json").write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")
    vid = {}
    for v in sorted({r["video"] for r in rows}):
        g = [r for r in rows if r["video"] == v]
        s = [r["soi_px"] for r in g if r["soi_px"]]
        dai = [r["rong_dai_px"] for r in g if r.get("rong_dai_px")]
        goc = [r["goc_do"] for r in g if r.get("goc_do") is not None]
        ngang = [r["kc_ngang_px"] for r in g if r.get("kc_ngang_px")]
        med = round(st.median(s), 1) if s else None
        vid[v] = {"soi_px_may": med, "so_anh": len(g), "do_duoc": len(s),
                  "p25_p75": [round(float(np.percentile(s, 25)), 1), round(float(np.percentile(s, 75)), 1)] if s else None,
                  "dai_cap_px": round(st.median(dai), 0) if dai else None,
                  "so_soi_thay": round(st.median(dai) / med, 1) if (s and dai) else None,
                  "ngoai_khoang_cu": (med is None) or not (CU[0] * 0.85 <= med <= CU[1] * 1.15),
                  "goc_do": round(st.median(goc), 1) if goc else None,
                  "kc_ngang_px": round(st.median(ngang), 1) if ngang else None,
                  "soi_px_andy": None}
    (HERE / "soi_px_may.json").write_text(json.dumps(vid, ensure_ascii=False, indent=1), encoding="utf-8")
    ve_thuoc(rows, vid)
    print("\nvideo | sợi máy ⊥ (px) | khe ngang (px) | góc xoắn (°) | đo được / ảnh | p25–p75 | dải cáp | ngoài 72–78 ± 15 %")
    for v, x in vid.items():
        print(f"{v} | {x['soi_px_may']} | {x['kc_ngang_px']} | {x['goc_do']} | {x['do_duoc']}/{x['so_anh']} | {x['p25_p75']} | {x['dai_cap_px']} | {x['ngoai_khoang_cu']}")


def ve_thuoc(rows, vid):
    """Mỗi video 1 khung (khung nhất quán cao nhất): cắt ô vuông giữa dải cáp, kẻ vạch đỏ cách nhau soi_px_may suốt chiều cao
    → Andy so vạch với khe tối giữa sợi (README §3.1 bước 4). Video máy không đo được: không vạch, ghi "Andy đo tay"."""
    from PIL import Image, ImageDraw, ImageFont
    FIG.mkdir(exist_ok=True)
    o = 300
    try:
        f = ImageFont.truetype("arial.ttf", 15)
    except OSError:
        f = ImageFont.load_default()
    tiles = []
    for i, (v, x) in enumerate(vid.items(), 1):
        g = [r for r in rows if r["video"] == v and r.get("crop_xyxy")]
        if not g:
            continue
        r = max(g, key=lambda r: r.get("nhat_quan") or 0)
        x0, y0, x1, y1 = r["crop_xyxy"]
        im = Image.open(ANH / r["path"]).convert("RGB")
        w = x1 - x0
        ym = (y0 + y1) // 2
        cr = im.crop((x0, max(0, ym - w // 2), x1, min(im.height, ym + w // 2))).convert("RGBA")
        s = x["soi_px_may"]
        kc, goc = x.get("kc_ngang_px"), x.get("goc_do") or 0.0
        if s and kc:
            # vạch song song sợi: x(y) = x0 + (y - yg) * tan(góc); chọn pha để vạch rơi vào chỗ tối nhất (khe)
            xam = np.asarray(cr.convert("L"), dtype=np.float32)
            H, W = xam.shape
            ys = np.arange(0, H, 2)
            tg = np.tan(np.radians(goc))
            def _toi(ph):
                v = []
                xx = ph
                while xx < W + abs(tg) * H:
                    xs = (xx + (ys - H / 2) * tg).astype(int)
                    ok = (xs >= W * 0.2) & (xs < W * 0.8)
                    if ok.any():
                        v.append(xam[ys[ok], xs[ok]].mean())
                    xx += kc
                return np.mean(v) if v else 1e9
            pha = min(np.arange(0, kc, 1.0), key=_toi)
            lop = Image.new("RGBA", cr.size, (0, 0, 0, 0))
            d = ImageDraw.Draw(lop)
            xx = pha - kc * (1 + int(abs(tg) * H / kc))
            while xx < W + abs(tg) * H:
                d.line([(xx - H / 2 * tg, 0), (xx + H / 2 * tg, H)], fill=(255, 30, 30, 150), width=max(2, int(W / 150)))
                xx += kc
            cr = Image.alpha_composite(cr, lop)
        cr = cr.convert("RGB").resize((o, o))
        can = Image.new("RGB", (o, o + 44), "white")
        can.paste(cr, (0, 44))
        dd = ImageDraw.Draw(can)
        dd.text((4, 2), f"#{i} {v[:24]}", fill="black", font=f)
        dd.text((4, 22), (f"1 soi = {s} px (goc {goc} do) {x['do_duoc']}/{x['so_anh']} anh" if s else f"may KHONG do duoc -> Andy do tay ({r['ma']})"),
                fill=(180, 0, 0) if not s else "black", font=f)
        tiles.append(can)
    n = 5
    G = Image.new("RGB", (n * (o + 10), ((len(tiles) + n - 1) // n) * (o + 54)), "white")
    for k, t in enumerate(tiles):
        G.paste(t, ((k % n) * (o + 10), (k // n) * (o + 54)))
    G.save(FIG / "soi_theo_video.png")


# ============================================================ bước hoc / q4 (README §3.3–§3.6)
MUC = (0.0, 0.5, 1.0, 1.5, 2.0)                  # khe gộp theo sợi (0 = không gộp, đường cơ sở)
SOI_SHA = "1f26bfb62d89676be27ed3524e313b88a8f14f356b8bfa08a5059d86f8faf41b"   # soi_px.json khoá (Andy xác nhận thước theo loại cáp)
SEED_HOC = (0, 1)                                 # pilot: RF-DETR Hydro 1 out-of-fold đủ 5 fold ở seed 0 và 1


def _tp():
    import importlib.util
    sp = importlib.util.spec_from_file_location("tp", next((ROOT / "experiments").glob("ALN-EXP-032_*/tp.py")))
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


def _soi():
    import hashlib
    f = HERE / "soi_px.json"
    if hashlib.sha256(f.read_bytes()).hexdigest() != SOI_SHA:
        raise SystemExit("DỪNG: soi_px.json lệch sha khoá")
    return {k: v["soi_px"] for k, v in json.loads(f.read_text(encoding="utf-8"))["video"].items()}


def ap_gop(U, ds, soi, muc):
    """Gộp box nháp (xywh) mỗi ảnh theo luật Q1, khe = muc × sợi của video chứa ảnh."""
    out = {}
    for a in ds:
        bs = [[b[0], b[1], b[0] + b[2], b[1] + b[3]] for b in U.get(a["ma"], [])]
        if muc > 0:
            bs = B.gop_vet_dai(bs, muc * soi[_video(a["path"])])
        out[a["ma"]] = [(b[0], b[1], b[2] - b[0], b[3] - b[1]) for b in bs]
    return out


def thao_tac(T, ds, ref, U, iou=0.3):
    """Ước công người (FID-000 N3 như EXP-033) ở IoU 0,3: giữ · kéo sửa · xoá · vẽ thêm; box trong vùng bất định = bỏ qua."""
    from autoline import score
    from autoline import tim_vung as tv
    cf = T.E1.CFG["cham"]
    no = (cf["tam_no_px"], cf["tam_no_ti_le"])
    d = {"giu": 0, "keo": 0, "xoa": 0, "ve_them": 0, "bo_qua": 0}
    for a in ds:
        _, refs, bd, _ = T.E1._anh_lv(a, ref, None)
        ub = U[a["ma"]]
        mt = score.match([score.Pred(f"u{i}", "a", "x", tuple(b)) for i, b in enumerate(ub)],
                         [score.GoldBox(r["id"], "a", "x", tuple(r["box"])) for r in refs], iou=iou, by_class=False)
        khop = {p for p, _, _ in mt.pairs}
        vet_khop = {g for _, g, _ in mt.pairs}
        vet_keo = set()
        d["giu"] += len(khop)
        con = [(i, b) for i, b in enumerate(ub) if f"u{i}" not in khop]
        con.sort(key=lambda x: -max((score.iou(x[1], r["box"]) for r in refs), default=0))
        for i, b in con:
            if any(tv.tam_trong(b, x["box"], *no) for x in bd):
                d["bo_qua"] += 1
                continue
            tam_vet = [r for r in refs if tv.tam_trong(b, r["box"], *no) and r["id"] not in vet_khop and r["id"] not in vet_keo]
            if tam_vet:
                vet_keo.add(max(tam_vet, key=lambda r: score.iou(b, r["box"]))["id"])
                d["keo"] += 1
            else:
                d["xoa"] += 1
        d["ve_them"] += sum(r["id"] not in vet_khop and r["id"] not in vet_keo for r in refs)
    n = len(ds)
    d["thao_tac_anh"] = round((d["keo"] + d["xoa"] + d["ve_them"]) / n, 3)
    d.update({f"{k}_anh": round(d[k] / n, 3) for k in ("keo", "xoa", "ve_them")})
    return d


def danh_gia(T, ds, ref, crops, U):
    _, h3, h5 = T.S0._cham(ds, ref, crops, U)
    tt = thao_tac(T, ds, ref, U)
    return {"P03": h3["iou"]["p"], "R03": h3["iou"]["r"], "F03": h3["iou"].get("f1"), "P05": h5["iou"]["p"], "R05": h5["iou"]["r"],
            "R_tam": h3["tam"]["r"], "P_tam": h3["tam"]["p"], "box_anh": round(sum(len(v) for v in U.values()) / len(ds), 2), **tt}


def vi_pham_nhan(T, ds, ref, soi, muc):
    """Cặp box NHÃN NGƯỜI cùng trục (chồng ngang ≥ 50 %) có khe dọc trục ≤ muc × sợi mà vẫn tách riêng — chỉ gắn cờ."""
    n_cap, vp, ds_vp = 0, 0, []
    for a in ds:
        _, refs, _, _ = T.E1._anh_lv(a, ref, None)
        bs = [(r["id"], [r["box"][0], r["box"][1], r["box"][0] + r["box"][2], r["box"][1] + r["box"][3]]) for r in refs]
        for i in range(len(bs)):
            for j in range(i + 1, len(bs)):
                x, y = bs[i][1], bs[j][1]
                if min(x[2], y[2]) - max(x[0], y[0]) < 0.5 * min(x[2] - x[0], y[2] - y[0]):
                    continue
                n_cap += 1
                if muc > 0 and B._gop_duoc(x, y, muc * soi[_video(a["path"])]):
                    vp += 1
                    ds_vp.append([a["ma"], bs[i][0], bs[j][0]])
    return {"cap_cung_truc": n_cap, "vi_pham": vp, "ds": ds_vp}


def theo_video(T, ds, ref, crops, U):
    out = {}
    for v in sorted({_video(a["path"]) for a in ds}):
        d = [a for a in ds if _video(a["path"]) == v]
        r = {a["ma"]: ref[a["ma"]] for a in d} if isinstance(ref, dict) else ref
        x = danh_gia(T, d, ref, crops, {a["ma"]: U[a["ma"]] for a in d})
        out[v] = {k: x[k] for k in ("P03", "R03", "thao_tac_anh", "box_anh")} | {"anh": len(d)}
    return out


def buoc_hoc():
    T = _tp()
    soi = _soi()
    ds, ref, crops, G, _ = T.nap_pilot()
    kq = {}
    for s in SEED_HOC:
        raw = T.rf_cv(s)
        R = {a["ma"]: T.S0.lay_nhap(raw[a["ma"]], gate=T.DIEM["gate"], iom=T.DIEM["iom"], top_k=T.DIEM["top_k"]) for a in ds}
        U0 = T.S0.gop_u2(G, R)
        kq[str(s)] = {}
        for muc in MUC:
            U = ap_gop(U0, ds, soi, muc)
            kq[str(s)][str(muc)] = danh_gia(T, ds, ref, crops, U) | {"theo_video": theo_video(T, ds, ref, crops, U)}
    tb = {str(m): {k: float(np.mean([kq[str(s)][str(m)][k] for s in SEED_HOC])) for k in ("P03", "R03", "P05", "R05", "R_tam", "box_anh", "thao_tac_anh", "keo_anh", "xoa_anh", "ve_them_anh")}
          for m in MUC}
    vp = {str(m): vi_pham_nhan(T, ds, ref, soi, m) for m in MUC}
    chon, ly_do = chon_muc(tb)
    out = {"loai": "ALN-EXP-044 bước hoc — pilot (25 − P17 / P19), U2 = GPT v2.3 ∪ RF-DETR Hydro 1 out-of-fold, seed 0 / 1; IoU 0,3 chính (QĐ 161)",
           "anh": len(ds), "soi_sha": SOI_SHA, "trung_binh": tb, "theo_seed": kq, "vi_pham_nhan": vp, "muc_chon": chon, "ly_do_chon": ly_do}
    RUNS.mkdir(parents=True, exist_ok=True)
    (HERE / "hoc_ket_qua.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    in_bang("PILOT (chọn mức)", tb, vp)
    print(f"\n→ MỨC CHỌN: {chon} sợi — {ly_do}")


def chon_muc(tb):
    """README §3.5: ít thao tác / ảnh nhất với R@0,3 giảm ≤ 0,02 so mức 0; hoà (< 0,1 / ảnh) → gần 1,0; không mức nào giảm ≥ 0,1 → 'gộp không giúp'."""
    goc = tb["0.0"]
    hop = [m for m in MUC if m > 0 and tb[str(m)]["R03"] >= goc["R03"] - 0.02]
    if not hop or min(tb[str(m)]["thao_tac_anh"] for m in hop) > goc["thao_tac_anh"] - 0.1:
        return 1.0, "gộp KHÔNG giúp (không mức nào giảm ≥ 0,1 thao tác / ảnh mà giữ R@0,3) — Q4 chấm mức 1,0 để mô tả"
    tot = min(tb[str(m)]["thao_tac_anh"] for m in hop)
    hoa = [m for m in hop if tb[str(m)]["thao_tac_anh"] - tot < 0.1]
    m = min(hoa, key=lambda x: abs(x - 1.0))
    return m, f"ít thao tác nhất trong các mức giữ R@0,3 (hoà < 0,1 / ảnh: {hoa} → gần 1,0)"


def in_bang(ten, tb, vp):
    print(f"\n{ten}\nmức (sợi) | P@0,3 | R@0,3 | P@0,5 | R@0,5 | R tâm | box/ảnh | thao tác/ảnh (kéo · xoá · vẽ thêm) | nhãn người vi phạm")
    for m in MUC:
        x = tb[str(m)]
        print(f"{m} | {x['P03']:.3f} | {x['R03']:.3f} | {x['P05']:.3f} | {x['R05']:.3f} | {x['R_tam']:.3f} | {x['box_anh']:.2f} | "
              f"{x['thao_tac_anh']:.2f} ({x['keo_anh']:.2f} · {x['xoa_anh']:.2f} · {x['ve_them_anh']:.2f}) | {vp[str(m)]['vi_pham']}/{vp[str(m)]['cap_cung_truc']}")


def buoc_q4():
    T = _tp()
    soi = _soi()
    hoc = json.loads((HERE / "hoc_ket_qua.json").read_text(encoding="utf-8"))
    chon = hoc["muc_chon"]
    ds, ref = T.nap_q4()
    T._va_e1_q4(ds, ref)
    crops = {r["ma"]: r["crop_xyxy"] for r in T._r(T.Q4 / "dai_cap" / "dai_cap.json")["anh"]}
    rs = {}
    for x in (T.Q4 / "goi_q4_v23_3luot.jsonl").read_text(encoding="utf-8").splitlines():
        if x.strip():
            r = json.loads(x)
            if r["key"] not in rs or not r.get("error"):
                rs[r["key"]] = r
    G = {a["ma"]: [tuple(b) for _, b in T.E1._anh_lv(a, ref, rs.get(f"lv|{a['ma']}|x1|0"))[0]] for a in ds}
    kq = {}
    for s in T.SEEDS_Q4:
        raw = T._r(T.Q4 / "preds" / f"p23_hydro1_s{s}.json")
        R = {a["ma"]: T.S0.lay_nhap(raw[a["ma"]], gate=T.DIEM["gate"], iom=T.DIEM["iom"], top_k=T.DIEM["top_k"]) for a in ds}
        U0 = T.S0.gop_u2(G, R)
        kq[str(s)] = {str(m): danh_gia(T, ds, ref, crops, ap_gop(U0, ds, soi, m)) for m in MUC}
        kq[str(s)]["theo_video_chon"] = theo_video(T, ds, ref, crops, ap_gop(U0, ds, soi, chon))
        kq[str(s)]["theo_video_0"] = theo_video(T, ds, ref, crops, U0)
    keys = ("P03", "R03", "P05", "R05", "R_tam", "box_anh", "thao_tac_anh", "keo_anh", "xoa_anh", "ve_them_anh")
    tb = {str(m): {k: float(np.mean([kq[str(s)][str(m)][k] for s in T.SEEDS_Q4])) for k in keys} for m in MUC}
    mm = {str(m): {k: [min(kq[str(s)][str(m)][k] for s in T.SEEDS_Q4), max(kq[str(s)][str(m)][k] for s in T.SEEDS_Q4)] for k in ("P03", "R03", "thao_tac_anh")} for m in MUC}
    vp = {str(m): vi_pham_nhan(T, ds, ref, soi, m) for m in MUC}
    out = {"loai": "ALN-EXP-044 bước q4 — MỘT lượt chấm; mức chọn trên pilot; các mức khác chỉ mô tả (E11)", "muc_chon": chon,
           "anh": len(ds), "soi_sha": SOI_SHA, "trung_binh_3_seed": tb, "min_max": mm, "theo_seed": kq, "vi_pham_nhan": vp}
    (HERE / "q4_ket_qua.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    in_bang(f"Q4 (mức chọn {chon} sợi — các mức khác chỉ mô tả)", tb, vp)
    ve_duong(hoc["trung_binh"], tb, chon)


def ve_duong(hoc, q4, chon):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(1, 3, figsize=(12, 3.4), dpi=140)
    for tb, ten, mau in ((hoc, "pilot (chọn)", "#8a9bb0"), (q4, "Q4 (thước)", "#d0703a")):
        xs = list(MUC)
        ax[0].plot(xs, [tb[str(m)]["P03"] for m in xs], "-o", color=mau, label=ten)
        ax[1].plot(xs, [tb[str(m)]["R03"] for m in xs], "-o", color=mau, label=ten)
        ax[2].plot(xs, [tb[str(m)]["thao_tac_anh"] for m in xs], "-o", color=mau, label=ten)
    for a, t in zip(ax, ("Precision @ IoU 0,3", "Recall @ IoU 0,3", "Thao tác người / ảnh")):
        a.set_title(t, fontsize=10)
        a.set_xlabel("khe gộp (số sợi; 0 = không gộp)", fontsize=8)
        a.axvline(chon, color="#bbb", ls="--", lw=1)
        for s in ("top", "right"):
            a.spines[s].set_visible(False)
    ax[0].legend(fontsize=8, frameon=False)
    fig.suptitle(f"ALN-EXP-044 — gộp vết dài theo sợi: mức chọn {chon} sợi (vạch đứt)", fontsize=10, x=0.01, ha="left")
    plt.tight_layout()
    FIG.mkdir(exist_ok=True)
    plt.savefig(FIG / "gop_theo_muc.png")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--buoc", required=True, choices=["soi", "hoc", "q4"])
    a = ap.parse_args()
    {"soi": buoc_soi, "hoc": buoc_hoc, "q4": buoc_q4}[a.buoc]()
