"""ALN-EXP-073 v0.4 (QĐ 232, Andy phiên 35 "VẬY LÀM ĐI TÔI DUYỆT"): DEPOSIT ↔ MỐC / MOLD, mẫu âm mới, cùng thước khối v3.

Dương  = deposit: runs/ALN-EXP-067_khoiv3/deposit/ket_qua.json → "vet" (Hydro 39 · LineVue 20; khối v3 = lan viền + cắt đúng box).
Âm LV  = mốc Andy xác nhận: 4 box QĐ 231 (sua_nhom_lv_phien34.csv) + 18 vết mốc kho_ve phiên 33 (runs/ALN-EXP-065/kho_ve_do).
         Vết kho_ve không có box → box = khung vết nới 0,5 sợi mỗi phía. Bỏ ảnh E3 / Q4 (như dương).
Âm HY  = CHẤM ĐEN NHỎ ngoài mọi box Hydro (chuyên gia không quan tâm = không phải lỗi theo chuẩn Hydro). Máy chọn (Claude, QĐ 232) trên
         các khung Hydro đã đo ở EXP-067 khối v3, từ px v3 có sẵn (QĐ 227): vết tối, tỉ lệ tương phản ≥ 0,40, diện tích 0,005–0,10 sợi²,
         dài / rộng ≤ 2, rộng ≥ 3 px, tâm ngoài mọi box (nới 0,5 sợi), cách mép mask ≥ 0,5 sợi; ≤ 2 chấm / khung (seed 20261110).
         Tham số đặt TRƯỚC khi chạy. Box = chấm nới 0,5 sợi. Andy liếc 1 tấm cả lô.
Mọi âm đo bằng CÙNG hàm do_vet_box.mot_khung --khoi_v3 như dương (sửa lệch đơn vị khối ↔ vết đơn của v0.2 / v0.3).
⚠️ Âm Hydro chọn theo cỡ / hình dạng / tỉ lệ tương phản → không chấm AUC Hydro trên các đặc trưng đó (vòng lặp); chỉ màu / bề mặt.
Ra: runs/ALN-EXP-073_v04/ket_qua.json · figs_v04/*.png. CPU, 0 USD, không train / GPT.
"""
import ast
import csv
import glob
import json
import sys
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import cv2
import numpy as np
from scipy import ndimage as ndi

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
E67 = ROOT / "experiments/ALN-EXP-067_20261110_DAC_TINH_VET_TRONG_BOX_CHUYEN_GIA"
sys.path.insert(0, str(E67))
if "--khoi_v3" not in sys.argv:
    sys.argv.append("--khoi_v3")          # do_vet_box đọc cờ lúc import → khối v3 (TRE bật, không nới)
import do_vet_box as D  # noqa: E402

OUT = ROOT / "runs/ALN-EXP-073_v04"
FIG = HERE / "figs_v04"
SEED = 20261110
CHAM = {"tl_min": 0.40, "dt_min": 0.005, "dt_max": 0.10, "tl_dai_rong": 2.0, "rong_px": 3, "mep_soi": 0.5, "moi_khung": 2}
DT_DEP, RONG_DEP = 0.014, 0.07           # T2-S16 (1)
DAC_CO = ["dien_tich_toi_soi2", "rong_soi", "dai_soi", "tl_tb"]
DAC_MAU = ["dL", "C_vet", "da", "db", "coh", "canh", "do_nham", "bao_hoa", "bong_min", "chenh_sang"]


def lv_path(rel):
    p = D.LV / rel
    return p if p.exists() else D.N._kho() / rel


def box_lv_anh():
    """Mọi box nhóm Andy v2 (sau sửa QĐ 231) theo ảnh — để mot_khung loại vùng nền đúng."""
    rows = list(csv.DictReader(open(D.E65 / "nhom_andy_v2_20261110.csv", encoding="utf-8")))
    sua = {x["id"]: x["nhom_moi"] for x in csv.DictReader(open(E67 / "sua_nhom_lv_phien34.csv", encoding="utf-8"))}
    out = defaultdict(list)
    for x in rows:
        lop = sua.get(x["id"], x["nhom_andy"])
        out[x["anh_goc"]].append({"lop": lop, "box": [float(v) for v in ast.literal_eval(x["box"])],
                                  "vet": f"LV:{x['id']}", "muc": None})
    return out


def am_linevue():
    e3, q4 = D.Q.tap_cam()
    theo_anh = box_lv_anh()
    viec, bo = [], []
    # (1) 4 box QĐ 231
    for x in csv.DictReader(open(E67 / "sua_nhom_lv_phien34.csv", encoding="utf-8")):
        a = x["anh_goc"]
        if a in e3 or a in q4:
            bo.append((x["id"], "E3/Q4"))
            continue
        viec.append({"bo": "LineVue", "tep": a, "path": lv_path(a), "cap": D.BR.khoa_video(a), "vet": f"LV:{x['id']}",
                     "box_tat_ca": theo_anh[a], "nguon_am": "QĐ 231"})
    # (2) 18 vết mốc kho_ve phiên 33
    g = json.loads((ROOT / "runs/ALN-EXP-065/kho_ve_do/ghep.json").read_text(encoding="utf-8"))["o"]
    khoa = {v["o"]: v for v in json.loads((ROOT / "runs/ALN-EXP-065/kho_ve_do/khoa_tam_kiem.json").read_text(encoding="utf-8"))}
    for r in g:
        if r["loai"] != "moc_den" or r["vet"] != "toi":
            continue
        v = khoa[r["o"]]
        a = v["anh"]
        if a in e3 or a in q4:
            bo.append((r["o"], "E3/Q4"))
            continue
        x, y, w, h = v["x"]
        p = 0.5 * 69.3                                     # cùng sợi mặc định LineVue như dương (do_vet_box.chuan_bi)
        b = {"lop": "moc", "box": [x - p, y - p, w + 2 * p, h + 2 * p], "vet": f"KV:{r['o']}", "muc": None}
        viec.append({"bo": "LineVue", "tep": a, "path": lv_path(a), "cap": D.BR.khoa_video(a), "vet": b["vet"],
                     "box_tat_ca": theo_anh.get(a, []) + [b], "nguon_am": "kho_ve phiên 33"})
    return viec, bo


def am_hydro(k67):
    """Chấm đen nhỏ ngoài mọi box trên các khung Hydro EXP-067 khối v3."""
    hy = {k["tep"]: k for k in D.hydro("deposit", np.random.default_rng(D.SEED))}
    rng = np.random.default_rng(SEED)
    viec, seen = [], set()
    for kh in k67["khung"]:
        if kh["bo"] != "Hydro" or kh["tep"] in seen or kh["tep"] not in hy:
            continue
        seen.add(kh["tep"])
        key = Path(kh["anh_do"]).stem
        f = next(iter(glob.glob(str(ROOT / f"runs/ALN-EXP-067/*/px/{key}.json"))), None)
        if not f:
            continue
        soi = float(kh["soi"])
        im = cv2.imread(kh["anh_do"])
        mk = D.mask_hydro(np.ascontiguousarray(cv2.imread(str(D.HY / kh["tep"]))))
        if im is None or mk is None:
            continue
        mk = np.ascontiguousarray(mk.T)
        dmep = ndi.distance_transform_edt(mk)
        boxes = [[b["box"][1], b["box"][0], b["box"][3], b["box"][2]] for b in hy[kh["tep"]]["box_tat_ca"]]   # toạ độ chuyển vị
        p = 0.5 * soi
        ung = []
        for v in json.loads(Path(f).read_text(encoding="utf-8"))["vet"]:
            if v["loai"] != "toi" or v["ti_le_tuong_phan"] < CHAM["tl_min"]:
                continue
            x, y, w, h = v["x"]
            dt = v["so_px"] / soi ** 2
            if not (CHAM["dt_min"] <= dt <= CHAM["dt_max"]) or min(w, h) < CHAM["rong_px"] or max(w, h) / max(1, min(w, h)) > CHAM["tl_dai_rong"]:
                continue
            cx, cy = v["tam_xy"]
            if any(bx - p <= cx <= bx + bw + p and by - p <= cy <= by + bh + p for bx, by, bw, bh in boxes):
                continue
            if dmep[int(cy), int(cx)] < CHAM["mep_soi"] * soi:
                continue
            ung.append(v)
        for j in sorted(rng.permutation(len(ung))[:CHAM["moi_khung"]]):
            v = ung[j]
            x, y, w, h = v["x"]
            # box chấm (toạ độ ảnh GỐC chưa chuyển vị — chuan_bi sẽ chuyển vị lại)
            bt = [x - p, y - p, w + 2 * p, h + 2 * p]
            b = {"lop": "cham_den", "box": [bt[1], bt[0], bt[3], bt[2]], "vet": f"HC:{key}:{j}", "muc": None}
            viec.append({"bo": "Hydro", "tep": kh["tep"], "path": D.HY / kh["tep"], "cap": hy[kh["tep"]]["cap"], "vet": b["vet"],
                         "box_tat_ca": hy[kh["tep"]]["box_tat_ca"] + [b], "nguon_am": "chấm đen máy chọn",
                         "cham": {"tl": v["ti_le_tuong_phan"], "dt_soi2": round(v["so_px"] / soi ** 2, 4), "x_chuyen_vi": v["x"]}})
    return viec


def lam(arg):
    i, k, lop = arg
    r, loi = D._lam((i, k, lop, str(OUT / "do")))
    if r is None:
        return {"vet": k["vet"], "bo": k["bo"], "loi": loi}
    b = next((x for x in r["box"] if x["vet"] == k["vet"]), None)
    return {"vet": k["vet"], "bo": k["bo"], "tep": k["tep"], "nguon_am": k["nguon_am"], "anh_do": r["anh_do"], "soi": r["soi"],
            "cham": k.get("cham"), "b": b}


def auc(p, n):
    p, n = np.asarray(p, float), np.asarray(n, float)
    if len(p) < 3 or len(n) < 3:
        return None
    return float((p[:, None] > n[None, :]).mean() + 0.5 * (p[:, None] == n[None, :]).mean())


def auc_bs(p, n, rng, B=2000):
    p, n = [x for x in p if x is not None and np.isfinite(x)], [x for x in n if x is not None and np.isfinite(x)]
    a = auc(p, n)
    if a is None:
        return None
    bs = [auc(rng.choice(p, len(p)), rng.choice(n, len(n))) for _ in range(B)]
    lo, hi = np.percentile(bs, [2.5, 97.5])
    huong = "deposit >" if a >= 0.5 else "deposit <"
    m = max(a, 1 - a)
    cd = lo if a >= 0.5 else 1 - hi
    return {"auc": round(a, 3), "huong": huong, "manh": round(m, 3), "can_duoi": round(float(cd), 3), "n": [len(p), len(n)],
            "trung_vi_deposit": round(float(np.median(p)), 3), "trung_vi_am": round(float(np.median(n)), 3)}


def qua(f):
    return f.get("dien_tich_toi_soi2", 0) >= DT_DEP and f.get("rong_soi", 0) >= RONG_DEP


def main():
    k67 = json.loads((ROOT / "runs/ALN-EXP-067_khoiv3/deposit/ket_qua.json").read_text(encoding="utf-8"))
    duong = {b: [v["f"] for v in k67["vet"].values() if v["bo"] == b and v.get("f")] for b in ("Hydro", "LineVue")}
    lv, bo_lv = am_linevue()
    hy = am_hydro(k67)
    print("âm LineVue:", len(lv), "bỏ E3/Q4:", bo_lv, "· chấm Hydro ứng viên:", len(hy), flush=True)
    OUT.mkdir(parents=True, exist_ok=True)
    viec = [(i, k, "moc") for i, k in enumerate(lv)] + [(len(lv) + i, k, "cham_den") for i, k in enumerate(hy)]
    with ProcessPoolExecutor(max_workers=6) as ex:
        res = list(ex.map(lam, viec, chunksize=2))
    ok = [r for r in res if r.get("b") and r["b"].get("co_vet_ro")]
    am = {"LineVue": [r["b"] for r in ok if r["bo"] == "LineVue"], "Hydro": [r["b"] for r in ok if r["bo"] == "Hydro"]}
    rng = np.random.default_rng(SEED)
    ket = {"tham_so_cham": CHAM, "n_duong": {b: len(v) for b, v in duong.items()},
           "n_am": {b: len(v) for b, v in am.items()}, "am_loi_hoac_khong_vet": [r for r in res if not (r.get("b") and r["b"].get("co_vet_ro"))],
           "bo_e3_q4": bo_lv, "luat_T2S16": {}, "auc": {}}
    for b in ("LineVue", "Hydro"):
        ket["luat_T2S16"][b] = {"deposit_qua": round(float(np.mean([qua(f) for f in duong[b]])), 3),
                                "am_qua": round(float(np.mean([qua(f) for f in am[b]])), 3) if am[b] else None}
        dac = (DAC_CO + DAC_MAU) if b == "LineVue" else DAC_MAU      # Hydro: âm chọn theo cỡ / tương phản → bỏ (vòng lặp)
        ket["auc"][b] = {d: auc_bs([f.get(d) for f in duong[b]], [f.get(d) for f in am[b]], rng) for d in dac}
    # kết luận theo tiêu chí README v0.4 §2
    L = ket["luat_T2S16"]
    giu = L["LineVue"]["deposit_qua"] >= 0.85 and (L["LineVue"]["am_qua"] or 0) <= 0.25 and L["Hydro"]["deposit_qua"] >= 0.85
    tot = [(d, a) for d, a in ket["auc"]["LineVue"].items() if a and a["manh"] >= 0.75 and a["can_duoi"] > 0.65]
    ket["ket_luan"] = "LUẬT CŨ GIỮ" if giu else ("LUẬT CŨ CẦN SỬA" if tot else
                      ("KHÔNG TÁCH" if all((a is None or a["manh"] < 0.70) for a in ket["auc"]["LineVue"].values()) else "CHƯA RÕ (giữa ngưỡng)"))
    ket["dac_trung_tot_LineVue"] = [d for d, _ in sorted(tot, key=lambda t: -t[1]["manh"])]
    (OUT / "ket_qua.json").write_text(json.dumps(ket | {"chi_tiet": res}, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    print(json.dumps({k: v for k, v in ket.items() if k != "am_loi_hoac_khong_vet"}, ensure_ascii=False, indent=1, default=str))
    ve(ok, duong, am)


def _o(a, r, mau):
    im = cv2.cvtColor(cv2.imread(r["anh_do"]), cv2.COLOR_BGR2RGB)
    s = r["soi"]
    bx, by, bw, bh = [int(v) for v in r["b"]["box"]]
    p = int(1.5 * s)
    X0, Y0 = max(0, bx - p), max(0, by - p)
    a.imshow(im[Y0:by + bh + p, X0:bx + bw + p])
    import matplotlib.pyplot as plt
    a.add_patch(plt.Rectangle((bx - X0, by - Y0), bw, bh, fill=False, ec="deepskyblue", lw=1.2))
    if r["b"].get("khoi"):
        x, y, w, h = r["b"]["khoi"]
        a.add_patch(plt.Rectangle((x - X0, y - Y0), w, h, fill=False, ec=mau, lw=1.4))
    a.set_xticks([]), a.set_yticks([])


def ve(ok, duong, am):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    FIG.mkdir(parents=True, exist_ok=True)
    # 1. tấm chấm đen Hydro (Andy liếc cả lô)
    H = [r for r in ok if r["bo"] == "Hydro"]
    H = [H[i] for i in sorted(np.random.default_rng(SEED).permutation(len(H))[:20])]
    f, ax = plt.subplots(4, 5, figsize=(16, 14))
    for i, (a, r) in enumerate(zip(ax.ravel(), H), 1):
        _o(a, r, "red")
        a.set_title(f"{i}. {Path(r['tep']).stem[-18:]}\n{r['b']['dien_tich_toi_soi2']:.3f} s² · ΔL {r['b'].get('dL', np.nan):.0f}", fontsize=8)
    for a in ax.ravel()[len(H):]:
        a.axis("off")
    f.suptitle("EXP-073 v0.4 — CHẤM ĐEN NHỎ Hydro máy chọn (ngoài mọi box chuyên gia) · xanh = box chấm · đỏ = khối v3 máy đo\n"
               "Andy liếc: đúng là chấm đen (không phải lỗi) cả lô? Sai thì nói số ô.", fontsize=12)
    f.tight_layout()
    f.savefig(FIG / "tam_cham_den_hydro.png", dpi=70)
    plt.close(f)
    # 2. mốc LineVue (22) để đối chiếu
    M = [r for r in ok if r["bo"] == "LineVue"]
    n = len(M)
    c = 6
    f, ax = plt.subplots((n + c - 1) // c, c, figsize=(18, 3.3 * ((n + c - 1) // c)))
    for i, (a, r) in enumerate(zip(np.ravel(ax), M), 1):
        _o(a, r, "red")
        a.set_title(f"{i}. {r['vet']} ({r['nguon_am']})\n{r['b']['dien_tich_toi_soi2']:.3f} s²", fontsize=8)
    for a in np.ravel(ax)[n:]:
        a.axis("off")
    f.suptitle("EXP-073 v0.4 — MỐC LineVue Andy xác nhận, đo bằng khối v3 (xanh = box · đỏ = khối)", fontsize=12)
    f.tight_layout()
    f.savefig(FIG / "moc_linevue.png", dpi=70)
    plt.close(f)
    # 3. phân bố deposit ↔ âm
    f, ax = plt.subplots(2, 4, figsize=(18, 8))
    for row, b in enumerate(("LineVue", "Hydro")):
        for col, (d, lg) in enumerate((("dien_tich_toi_soi2", True), ("dL", False), ("C_vet", False), ("coh", False))):
            a = ax[row, col]
            for L, cl, t in ((duong[b], "tab:brown", "deposit"), (am[b], "tab:blue", "mốc" if b == "LineVue" else "chấm đen")):
                x = np.asarray([v.get(d, np.nan) for v in L], float)
                x = x[np.isfinite(x)]
                a.hist(np.log10(np.maximum(x, 1e-4)) if lg else x, bins=15, alpha=0.55, color=cl, label=f"{t} ({len(x)})", density=True)
            if d == "dien_tich_toi_soi2":
                a.axvline(np.log10(DT_DEP), ls=":", color="k")
            a.set_title(f"{b} — {d}{' (log10)' if lg else ''}", fontsize=9)
            a.legend(fontsize=7)
    f.suptitle("EXP-073 v0.4 — deposit ↔ mốc (LineVue) / chấm đen (Hydro), cùng khối v3 · vạch chấm = ngưỡng cũ T2-S16 0,014 sợi²", fontsize=12)
    f.tight_layout()
    f.savefig(FIG / "phan_bo.png", dpi=75)
    plt.close(f)


if __name__ == "__main__":
    main()
