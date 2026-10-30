"""ALN-EXP-013 — vung cap theo than nghieng · gan trung khac vai · thuoc + dau la tren nen (README v1.0 APPROVED, QD 32). Chi doc data/raw; khong model.
Thu kho: --limit-images 60 (ghi runs/ALN-EXP-013/dry/). Chinh thuc: ghi results/ + figs/."""
import argparse
import collections
import csv
import json
import random
import statistics as st
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

import cv2
import numpy as np
import yaml

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "experiments/ALN-EXP-012_20261030_CHIA_HYDRO_PHUONG_AN_B"))
from autoline.leak_guard import sha256_file  # noqa: E402
from split_sim import load, near_dups, ssim_aligned  # noqa: E402

RONG_CHUAN, CAO_CHUAN = 1920, 300


def fit_line(xs, y, cfg, seed):
    r = np.random.default_rng(seed)
    best, bm = None, -1
    tol = cfg["ransac_sai_px"]
    for _ in range(cfg["ransac_lan"]):
        i, j = r.choice(len(xs), 2, replace=False)
        if xs[i] == xs[j]:
            continue
        m = (y[j] - y[i]) / (xs[j] - xs[i])
        c = y[i] - m * xs[i]
        n = (np.abs(y - (m * xs + c)) < tol).sum()
        if n > bm:
            bm, best = n, (m, c)
    ok = np.abs(y - (best[0] * xs + best[1])) < tol
    m, c = np.polyfit(xs[ok], y[ok], 1)
    return float(m), float(c)


def do_anh(im, cfg, seed=0):
    """Mat na than cap → 2 mep thang → dai nan thang + thuoc / dau la ngoai than cap."""
    v = cfg["vung_cap"]
    h, w = im.shape[:2]
    B, G, R = [im[:, :, i].astype(int) for i in range(3)]
    solid = (np.abs(B) < 12) & (np.abs(G - 128) < 12) & (np.abs(R) < 12)
    rows = solid.mean(axis=1) > 0.95
    top = h
    while top > 0 and rows[top - 1]:
        top -= 1
    ng = (~((G > R + 12) & (G > B + 12)))[:top].astype(np.uint8)
    m8 = cv2.morphologyEx(ng, cv2.MORPH_CLOSE, np.ones((v["khep_doc_px"], 1), np.uint8))
    m8 = cv2.morphologyEx(m8, cv2.MORPH_OPEN, np.ones((v["mo_px"], v["mo_px"]), np.uint8))
    n, lab, stats, _ = cv2.connectedComponentsWithStats(m8, connectivity=8)
    if n < 2:
        return None
    body_id = 1 + int(np.argmax(stats[1:, cv2.CC_STAT_AREA]))
    body = lab == body_id
    xs, up, dn = [], [], []
    for x in range(0, w, v["buoc_cot_px"]):
        yy = np.where(body[:, x])[0]
        if len(yy):
            xs.append(x), up.append(yy[0]), dn.append(yy[-1] + 1)
    if len(xs) < 20:
        return None
    xs, up, dn = np.array(xs), np.array(up), np.array(dn)
    mu, cu = fit_line(xs, up, v, seed)
    md, cd = fit_line(xs, dn, v, seed + 1)
    rong = (cd + md * w / 2) - (cu + mu * w / 2)
    # nan thang: moi cot lay doan [mep tren, mep duoi] co ve CAO_CHUAN hang
    gx = np.arange(RONG_CHUAN, dtype=np.float32) * (w / RONG_CHUAN)
    t = (np.arange(CAO_CHUAN, dtype=np.float32) + 0.5) / CAO_CHUAN
    map_x = np.tile(gx, (CAO_CHUAN, 1))
    y0, y1 = mu * gx + cu, md * gx + cd
    map_y = y0[None, :] + t[:, None] * (y1 - y0)[None, :]
    strip = cv2.remap(im, map_x, map_y.astype(np.float32), cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE)
    g = cv2.cvtColor(strip, cv2.COLOR_BGR2GRAY)
    # ngoai than cap: thanh phan khong xanh >= dien tich toi thieu, bo le 60 px quanh mep (soi chia)
    yy, xx = np.mgrid[0:top, 0:w]
    tren = yy < mu * xx + cu - cfg["dau_la"]["le_mep_px"]
    duoi = yy > md * xx + cd + cfg["dau_la"]["le_mep_px"]
    sang = (ng == 1)
    sang = cv2.morphologyEx(sang.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)).astype(bool)
    r = {"top": top, "mu": mu, "cu": cu, "md": md, "cd": cd, "rong": float(rong), "nghieng": abs(mu) * w, "net": round(float(cv2.Laplacian(g, cv2.CV_64F, ksize=3).var()), 1), "sang": round(float(g.mean()), 1)}
    dct = cv2.dct(cv2.resize(g, (32, 32), interpolation=cv2.INTER_AREA).astype(np.float32))[:8, :8]
    r["phash"] = int("".join("1" if x else "0" for x in (dct > np.median(dct)).ravel()), 2)
    r["nho"] = cv2.resize(g, (320, 80), interpolation=cv2.INTER_AREA)
    r["thuoc_hang"], r["dau_la"] = None, []
    for ten, vung in (("tren", tren), ("duoi", duoi)):
        mm = (sang & vung).astype(np.uint8)
        k, ll, ss, _ = cv2.connectedComponentsWithStats(mm, connectivity=8)
        for i in range(1, k):
            x, y, ww, hh, a = ss[i]
            if a < cfg["dau_la"]["dien_tich_min"]:
                continue
            cham_dai = ten == "duoi" and y + hh >= top - 1
            if cham_dai:
                r["thuoc_hang"] = min(r["thuoc_hang"], int(y)) if r["thuoc_hang"] is not None else int(y)
            else:
                r["dau_la"].append({"vung": ten, "x": int(x), "y": int(y), "w": int(ww), "h": int(hh), "dt": int(a)})
    return r, strip


def ve_mep(im, r):
    w = im.shape[1]
    out = im.copy()
    cv2.line(out, (0, int(r["cu"])), (w, int(r["mu"] * w + r["cu"])), (0, 0, 255), 3)
    cv2.line(out, (0, int(r["cd"])), (w, int(r["md"] * w + r["cd"])), (0, 0, 255), 3)
    return out


def doc(raw, fn):
    return cv2.imdecode(np.fromfile(str(raw / fn), np.uint8), cv2.IMREAD_COLOR)


def luu_luoi(tiles, cot, path):
    rows = [np.hstack(tiles[i:i + cot] + [np.zeros_like(tiles[0])] * (cot - len(tiles[i:i + cot]))) for i in range(0, len(tiles), cot)]
    cv2.imwrite(str(path), np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 88])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default=str(HERE / "config.yaml"))
    ap.add_argument("--limit-images", type=int)
    A = ap.parse_args()
    cfg = yaml.safe_load(open(A.config, encoding="utf-8"))
    raw = ROOT / cfg["data"]["hydro"]
    dry = bool(A.limit_images)
    out = ROOT / "runs/ALN-EXP-013/dry" if dry else HERE / "results"
    fig = out / "figs" if dry else HERE / "figs"
    xem = out / "xem_tay" if dry else ROOT / "runs/ALN-EXP-013/xem_tay"
    for d in (out, fig, xem):
        d.mkdir(parents=True, exist_ok=True)
    frames, boxes = load(raw)
    bang = {r["image_id"]: r for r in csv.DictReader(open(ROOT / cfg["bang_anh"], encoding="utf-8"))}
    role = {fn: int(r["fold"]) for fn, r in bang.items() if r["fold"] != ""}
    bb = collections.defaultdict(list)
    for b in boxes:
        bb[b["fn"]].append(b)
    names = sorted(frames)
    if dry:
        names = names[::max(1, len(names) // A.limit_images)][:A.limit_images]
    img = {}
    for i, fn in enumerate(names):
        kq = do_anh(doc(raw, fn), cfg)
        img[fn] = kq[0] if kq else {"loi": True}
        if i % 500 == 0:
            print("anh", i, flush=True)
    good = {fn: r for fn, r in img.items() if "loi" not in r}
    lo, hi = cfg["vung_cap"]["rong_tin_cay_px"]
    khong_tin = sorted(fn for fn, r in img.items() if "loi" in r or not lo <= r["rong"] <= hi)
    res = {"anh": len(img), "ROI_UNRELIABLE": len(khong_tin), "ROI_UNRELIABLE_ti_le": round(len(khong_tin) / len(img), 4), "ROI_UNRELIABLE_ds": khong_tin[:100],
           "input_manifest_sha256": sha256_file(raw / "manifest_sha256.json"), "config_sha256": sha256_file(A.config), "code_sha256": sha256_file(__file__), "phep_chia_sha256": sha256_file(ROOT / cfg["phep_chia"]),
           "code_version": subprocess.run(["git", "-C", str(ROOT), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip(), "timestamp": datetime.now(timezone.utc).isoformat(timespec="seconds")}
    # chan doan box: cach cu (dai ngang) vs moi, theo lop x cap; khong co nguong
    dem = collections.defaultdict(lambda: [0, 0, 0])
    for b in boxes:
        r = good.get(b["fn"])
        if not r:
            continue
        x, y, bw, bh = b["bbox"]
        cx, cy = x + bw / 2, y + bh / 2
        rr = bang[b["fn"]]
        k = (frames[b["fn"]][2], b["lop"])
        dem[k][0] += 1
        dem[k][1] += r["mu"] * cx + r["cu"] <= cy <= r["md"] * cx + r["cd"]
        dem[k][2] += rr["roi_a"] != "" and int(rr["roi_a"]) <= cy <= int(rr["roi_b"])
    res["box_trong_vung"] = {f"cap{k[0]}|{k[1]}": {"box": v[0], "moi": round(v[1] / v[0], 4), "cu": round(v[2] / v[0], 4)} for k, v in sorted(dem.items())}
    # do lai dieu kien anh (CA-007)
    gg = collections.defaultdict(list)
    for fn, r in good.items():
        gg[f"cap{frames[fn][2]}_luot{frames[fn][4]}"].append(r)
    res["G"] = {x: {"anh": len(v), "net_tv": st.median(y["net"] for y in v), "sang_tv": st.median(y["sang"] for y in v), "rong_tv": round(st.median(y["rong"] for y in v), 1), "nghieng_tv": round(st.median(y["nghieng"] for y in v), 1)} for x, v in sorted(gg.items())}
    # thuoc + dau la
    co = {fn for fn, r in good.items() if r["thuoc_hang"] is not None}
    co_box = {fn for fn in good if fn in bb}
    theo_video = collections.defaultdict(lambda: [0, 0])
    for fn in good:
        theo_video[frames[fn][0]][0] += fn in co
        theo_video[frames[fn][0]][1] += 1
    hang = [good[fn]["thuoc_hang"] for fn in co]
    res["N3"] = {"anh_co_thuoc": len(co), "ti_le": round(len(co) / max(1, len(good)), 4), "ti_le_co_box": round(len(co & co_box) / max(1, len(co_box)), 4), "ti_le_khong_box": round(len(co - co_box) / max(1, len(good) - len(co_box)), 4),
                 "theo_video": {k: f"{a}/{b}" for k, (a, b) in sorted(theo_video.items())}, "hang_cao_nhat_min": min(hang, default=None), "hang_p1": int(np.percentile(hang, 1)) if hang else None,
                 "hang_tv": st.median(hang) if hang else None}
    # trong moi video: co thuoc lech theo co box khong (loai bo hieu ung video)
    tv = []
    for v in sorted(theo_video):
        fs = [fn for fn in good if frames[fn][0] == v]
        a = [fn in co for fn in fs if fn in co_box]
        b = [fn in co for fn in fs if fn not in co_box]
        if len(a) >= 10 and len(b) >= 10:
            tv.append({"video": v, "co_box": round(sum(a) / len(a), 3), "khong_box": round(sum(b) / len(b), 3), "n": [len(a), len(b)]})
    res["N3"]["trong_video"] = tv
    if hang:
        cat = min(hang) - cfg["dau_la"]["le_cat_px"]
        res["N3"]["hang_to_de_xuat"] = cat
        res["N3"]["box_bi_to"] = sum(1 for b in boxes if b["bbox"][1] + b["bbox"][3] > cat)
        res["N3"]["box_tam_bi_to"] = sum(1 for b in boxes if b["bbox"][1] + b["bbox"][3] / 2 > cat)
        res["N3"]["anh_than_cap_bi_to"] = sum(1 for r in good.values() if max(r["cd"], r["md"] * 1920 + r["cd"]) > cat)
    dl = [(fn, d) for fn, r in good.items() for d in r["dau_la"]]
    res["dau_la"] = {"so_dau": len(dl), "so_anh": len({f for f, _d in dl}), "theo_vung": dict(collections.Counter(d["vung"] for _f, d in dl)), "theo_video": dict(collections.Counter(frames[f][0] for f, _d in dl).most_common(18))}
    (out / "dau_la.json").write_text(json.dumps([{"fn": f, **d} for f, d in dl], ensure_ascii=False, indent=0), encoding="utf-8")
    print(json.dumps({k: res[k] for k in ("anh", "ROI_UNRELIABLE", "N3", "dau_la")}, ensure_ascii=False)[:2500], flush=True)
    # gan trung
    fps = cfg["fps_goc"]
    use = {fn: r for fn, r in good.items() if fn not in khong_tin}
    cnt, cand = near_dups(use, frames, role, cfg, fps)
    for c in cand:
        if c["loai"] == "UNRESOLVED":
            c["loai"] = "CHO_XEM_TAY"
            c["ssim_can_chinh"] = ssim_aligned(use[c["a"]]["nho"], use[c["b"]]["nho"])
    res["N2"] = {"ung_vien_theo_nguong": {str(t): v for t, v in sorted(cnt.items())}, "theo_loai": dict(collections.Counter(c["loai"] for c in cand)), "anh_da_hash": len(use), "anh_khong_co_vai": sum(fn not in role for fn in use)}
    cc = collections.Counter()
    for c in cand:
        if c["loai"] == "CHO_XEM_TAY":
            va, vb = c["video_a"], c["video_b"]
            cc["cung_video" if va == vb else "cung_cap_mat" if va[:5] == vb[:5] else "cung_cap_khac_mat" if va[:3] == vb[:3] else "khac_cap"] += 1
    res["N2"]["cho_xem_theo_quan_he"] = dict(cc)
    cand.sort(key=lambda c: -c.get("ssim_can_chinh", -9))
    (out / "ung_vien_gan_trung.json").write_text(json.dumps(cand, ensure_ascii=False, indent=0), encoding="utf-8")
    print(json.dumps(res["N2"], ensure_ascii=False), flush=True)
    # luoi xem tay gan trung: moi cap 2 dai nan thang, 4 cap / luoi
    xem_cap = [c for c in cand if c["loai"] == "CHO_XEM_TAY"]
    for s in range(0, len(xem_cap), 4):
        tt = []
        for j, c in enumerate(xem_cap[s:s + 4]):
            for k in "ab":
                strip = do_anh(doc(raw, c[k]), cfg)[1]
                st_ = cv2.resize(strip, (1500, 234), interpolation=cv2.INTER_AREA)
                cv2.putText(st_, f"#{s + j} {k} {Path(c[k]).stem} ssim={c.get('ssim_can_chinh')}", (8, 22), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)
                tt.append(st_)
            tt.append(np.zeros((12, 1500, 3), np.uint8))
        cv2.imwrite(str(xem / f"gan_trung_{s // 4:03d}.jpg"), np.vstack(tt), [cv2.IMWRITE_JPEG_QUALITY, 90])
    # mau N1: 18 tang x 3 + 6 lech nhat; khong trung 360 anh tien kiem
    rng0 = random.Random(20261030)
    tang = collections.defaultdict(list)
    for fn, f in frames.items():
        tang[(f[2], f[3], f[4])].append(fn)
    da_dung = {fn for k in sorted(tang) for fn in rng0.sample(sorted(tang[k]), 20)}
    rng = random.Random(cfg["seed"])
    mau = []
    for k in sorted(tang):
        ds = sorted(fn for fn in tang[k] if fn in good and fn not in da_dung)
        mau += [{"fn": fn, "ly_do": "tang"} for fn in rng.sample(ds, min(3, len(ds)))]
    chon = {m["fn"] for m in mau}
    tv_r = st.median(r["rong"] for r in good.values())
    lech = sorted((fn for fn in good if fn not in chon and fn not in da_dung), key=lambda fn: -(good[fn]["nghieng"] + 3 * abs(good[fn]["rong"] - tv_r)))
    mau += [{"fn": fn, "ly_do": "lech_nhat"} for fn in lech[:cfg["vung_cap"]["xem_tay"] - len(mau)]]
    (out / "mau_n1_60.json").write_text(json.dumps(mau, ensure_ascii=False, indent=0), encoding="utf-8")
    for s in range(0, len(mau), 12):
        luu_luoi([cv2.resize(ve_mep(doc(raw, m["fn"]), good[m["fn"]])[:900], (640, 300)) for m in mau[s:s + 12]], 3, xem / f"n1_{s // 12:02d}.jpg")
    # luoi 60 anh thuoc: phan day
    m60 = json.load(open(ROOT / cfg["mau_60_thuoc"], encoding="utf-8"))
    if dry:
        m60 = m60[:12]
    for s in range(0, len(m60), 15):
        tt = [cv2.resize(doc(raw, m["fn"])[780:905], (1280, 83)) for m in m60[s:s + 15]]
        cv2.imwrite(str(xem / f"thuoc_{s // 15:02d}.jpg"), np.vstack(tt), [cv2.IMWRITE_JPEG_QUALITY, 90])
    # luoi dau la: moi video toi da 1, lay dien tich lon nhat
    best = {}
    for f, d in dl:
        v = frames[f][0]
        if v not in best or d["dt"] > best[v][1]["dt"]:
            best[v] = (f, d)
    tt = []
    for v, (f, d) in sorted(best.items()):
        im = doc(raw, f)
        cv2.rectangle(im, (d["x"], d["y"]), (d["x"] + d["w"], d["y"] + d["h"]), (0, 255, 255), 3)
        tt.append(cv2.resize(im[:900], (640, 300)))
    if tt:
        luu_luoi(tt, 3, xem / "dau_la.jpg")
    (out / "ket_qua_exp013.json").write_text(json.dumps(res, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    with open(out / "bang_vung_cap.csv", "w", encoding="utf-8", newline="") as fp:
        cw = csv.writer(fp)
        cw.writerow(["image_id", "mu", "cu", "md", "cd", "rong", "ROI_UNRELIABLE", "net", "sang", "thuoc_hang", "so_dau_la"])
        for fn in sorted(img):
            r = img[fn]
            cw.writerow([fn] + ([round(r[k], 5) for k in ("mu", "cu", "md", "cd")] + [round(r["rong"], 1), fn in khong_tin, r["net"], r["sang"], r["thuoc_hang"] if r["thuoc_hang"] is not None else "", len(r["dau_la"])] if "loi" not in r else [""] * 4 + ["", True, "", "", "", ""]))
    print("xong", json.dumps(res["G"], ensure_ascii=False)[:1500], flush=True)
    print(json.dumps(res["box_trong_vung"], ensure_ascii=False)[:2500], flush=True)


if __name__ == "__main__":
    main()
