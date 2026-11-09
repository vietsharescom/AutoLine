"""ALN-EXP-062 (QĐ 209 / 210) — RESET: đo lại nền trên dự đoán đã lưu (CPU) + C0a suy luận lại không NMS (GPU, bước riêng).

    python scripts/run_exp.py ALN-EXP-062 -- python experiments/ALN-EXP-062_20261109_RESET_DO_LAI_NEN/rs.py --buoc do      (CPU)
    ... --buoc c0a        (GPU — chạy sau khi GPU rảnh; rồi --buoc do lại để thêm C0a)

Đo nền, KHÔNG chọn cấu hình, KHÔNG đổi vận hành. Phần thuần có test: tests/test_reset_do_lai_nen.py.
"""
import argparse
import importlib.util
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
RUNS = ROOT / "runs" / "ALN-EXP-062"
NGUONG_C0 = (0.01, 0.05, 0.10, 0.20, 0.30, 0.40, 0.50)
BUOC = ("raw_input", "gate", "iom", "iom_topk", "u2", "mask", "gop_dai")
NHAN138 = {"pilot": ROOT / "runs/ALN-176/cvat/pilot_t11_khoa_20261105_qd138.json",
           "q4": ROOT / "runs/ALN-176/cvat/q4_exp032_khoa_20261105_qd138.json"}
Q4_KHAC = {"p33": ROOT / "runs/ALN-199/q4/preds/p33_hydro1_s{s}.json",
           "p33ak": ROOT / "runs/ALN-199/am_kho/q4/preds/p33_hydro1_s{s}.json",
           "p23ak": ROOT / "runs/ALN-199/khong_l01/q4/preds/p33_hydro1_s{s}.json"}
VUNG_K, VUNG_IOMIN, VUNG_X = 3, 0.7, (0.3, 0.5, 0.7)


# ============================================================ phần thuần
def tam_trong(b, r, no):
    """Tâm box b (xywh) nằm trong vết r (xywh) nới `no` = (px, tỉ lệ) như tim_vung.tam_trong."""
    from autoline import tim_vung as tv
    return tv.tam_trong(tuple(b), tuple(r), *no)


def trang_thai_vet(boxes, refs, cap_iou_vet, no):
    """4 trạng thái mỗi vết (EXP-062 §2.3 B): dai_dien_iou (ghép 1–1 IoU 0,3) · lech_hinh (còn box chứa tâm, không ghép IoU)
    · mat_han (không box nào chứa tâm) ; bi_gop = cờ phụ: một box chứa tâm vết này cũng chứa tâm vết khác."""
    out = {}
    chua = [[tam_trong(b, r["box"], no) for r in refs] for b in boxes]
    for j, r in enumerate(refs):
        co_tam = [i for i in range(len(boxes)) if chua[i][j]]
        if r["id"] in cap_iou_vet:
            st = "dai_dien_iou"
        elif co_tam:
            st = "lech_hinh"
        else:
            st = "mat_han"
        gop = any(sum(chua[i]) >= 2 for i in co_tam)
        out[r["id"]] = {"trang_thai": st, "bi_gop": gop}
    return out


def cum_vung(boxes, khe, k=VUNG_K):
    """Vùng giả định (F): nhóm box GT CÙNG LỚP liền nhau (khe giữa 2 box ≤ khe px theo cả 2 trục) — thành phần liên thông ≥ k box
    → [(lớp, bbox xywh bao, [chỉ số box])]. boxes = [(lớp, xywh)]."""
    n = len(boxes)
    cha = list(range(n))

    def tim(i):
        while cha[i] != i:
            cha[i] = cha[cha[i]]
            i = cha[i]
        return i

    def gan(a, b):
        (_, x), (_, y) = a, b
        dx = max(0.0, max(x[0], y[0]) - min(x[0] + x[2], y[0] + y[2]))
        dy = max(0.0, max(x[1], y[1]) - min(x[1] + x[3], y[1] + y[3]))
        return a[0] == b[0] and dx <= khe and dy <= khe

    for i in range(n):
        for j in range(i + 1, n):
            if gan(boxes[i], boxes[j]):
                cha[tim(i)] = tim(j)
    nhom = defaultdict(list)
    for i in range(n):
        nhom[tim(i)].append(i)
    out = []
    for idx in nhom.values():
        if len(idx) >= k:
            xs = [boxes[i][1] for i in idx]
            x0, y0 = min(b[0] for b in xs), min(b[1] for b in xs)
            x1, y1 = max(b[0] + b[2] for b in xs), max(b[1] + b[3] for b in xs)
            out.append((boxes[idx[0]][0], [x0, y0, x1 - x0, y1 - y0], sorted(idx)))
    return out


def iomin(a, b):
    ix = max(0.0, min(a[0] + a[2], b[0] + b[2]) - max(a[0], b[0]))
    iy = max(0.0, min(a[1] + a[3], b[1] + b[3]) - max(a[1], b[1]))
    m = min(a[2] * a[3], b[2] * b[3])
    return ix * iy / m if m > 0 else 0.0


def do_phu(may, vung, buoc=4.0):
    """Diện tích (∪ box máy) ∩ vùng / diện tích vùng — lưới điểm bước px."""
    x0, y0, w, h = vung
    xs = np.arange(x0 + buoc / 2, x0 + w, buoc)
    ys = np.arange(y0 + buoc / 2, y0 + h, buoc)
    if not len(xs) or not len(ys):
        return 0.0
    X, Y = np.meshgrid(xs, ys)
    phu = np.zeros_like(X, dtype=bool)
    for b in may:
        phu |= (X >= b[0]) & (X <= b[0] + b[2]) & (Y >= b[1]) & (Y <= b[1] + b[3])
    return float(phu.mean())


def mde_mo_phong(delta_video, n_video=(5, 10, 15, 20, 30), power=0.8, B=2000, seed=0):
    """D2 — MDE dự kiến cho hiệu ứng GIẢM (Δ < 0): lấy mẫu lại Δ theo video đã định tâm + δ; KTC 95 % xấp xỉ chuẩn
    (TB ± 1,96·sd/√N); power = tỉ lệ cận trên < 0. Trả {N: MDE (số dương = mức giảm thao tác / ảnh)} hoặc None nếu < 3 video."""
    d = np.asarray([v for v in delta_video if v is not None], float)
    if len(d) < 3:
        return None
    goc = d - d.mean()
    rng = np.random.default_rng(seed)
    luoi = np.round(np.arange(0.0, 2.01, 0.02), 2)
    out = {}
    for N in n_video:
        mde = None
        for dl in luoi:
            mau = goc[rng.integers(0, len(goc), (B, N))] - dl
            tb, sd = mau.mean(1), mau.std(1, ddof=1)
            if float(((tb + 1.96 * sd / np.sqrt(N)) < 0).mean()) >= power:
                mde = float(dl)
                break
        out[N] = mde
    return out


# ============================================================ nạp
def _mod(glob, ten):
    sp = importlib.util.spec_from_file_location(ten, next((ROOT / "experiments").glob(glob)))
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


def _r(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def _w(p, o):
    p = Path(p)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(o, ensure_ascii=False, indent=1, default=str), encoding="utf-8")


def _lop138(tap, refs_anh):
    """Lớp QĐ 138 cho từng vết thước (ghép theo toạ độ)."""
    moi = _r(NHAN138[tap])["anh"]
    out = {}
    for m, rs in refs_anh.items():
        bs = moi.get(m, {}).get("box", [])
        for r in rs:
            hit = [b["lop"] for b in bs if all(abs(u - v) < 0.6 for u, v in zip(b["bbox"], r["box"]))]
            out[(m, r["id"])] = hit[0] if hit else "?"
    return out


# ============================================================ đo
def buoc_do():
    G6 = _mod("ALN-EXP-046_*/g.py", "g046")
    BR = G6.BR
    from autoline import score
    cf, cf_sha = G6._cau_hinh()
    T, gv = G6._tp()
    bang = G6._bang_soi(cf)
    rcf = {"gate": cf["rf"]["gate"], "iom": cf["rf"]["iom"], "top_k": cf["rf"]["top_k"]}
    ket = {"cau_hinh_sha": cf_sha, "luu_y": "Đo nền, không chọn cấu hình; pilot = OOF p23 (2 seed), Q4 = p23 3 seed (đã xem nhiều lần — chẩn đoán)"}

    def cau_hinh(G, R, m, masks, khe, ten):
        """→ (list xywh cuối, kết quả truy vết | None)."""
        gp = [{"id": f"G{i}", "box": list(b)} for i, b in enumerate(G.get(m, []))]
        rf = [{"id": f"R{i}", "box": list(b["box"]), "score": b["score"]} for i, b in enumerate(R.get(m, []))]
        if ten.startswith("C0b@") or ten.startswith("C0a@"):
            t = float(ten.split("@")[1])
            return [tuple(b["box"]) for b in rf if b["score"] >= t], None
        g = {"C1": ([], rcf, masks[m], khe[m], "iomin", None), "C2": (gp, rcf, masks[m], khe[m], "iomin", None),
             "C3": (gp, rcf, masks[m], khe[m], "u2r", 0.10),
             "G1_tho": (gp, {**rcf, "top_k": 10}, None, None, "iomin", None), "G2_gop": (gp, {**rcf, "top_k": 10}, None, khe[m], "iomin", None),
             "G3a_top7": (gp, rcf, None, khe[m], "iomin", None), "G3b_loc": (gp, {**rcf, "top_k": 10}, masks[m], khe[m], "iomin", None)}[ten]
        gpp, c, mk, kh, u2, nb = g
        rff = [b for b in rf if b["score"] >= nb] if nb else rf
        tv = G6.truy_vet_anh(gpp, rff, c, mask=mk, khe_px=kh, u2=u2)
        return [tuple(x["final_xywh"]) for x in tv["final"]], tv

    def chay(tap, c0a=None):
        anh, refs, bd, G, raw_f, mdir, seeds, no = G6.nap_tap(tap)
        if tap == "pilot":
            ds, ref, crops, _, _ = T.nap_pilot()
        else:
            ds, ref = T.nap_q4()
            crops = {r["ma"]: r["crop_xyxy"] for r in T._r(T.Q4 / "dai_cap" / "dai_cap.json")["anh"]}
        masks = {a["ma"]: G6._mask_gian(mdir / f"{a['ma']}.png", cf["loc_dai_cap_k_px"]) for a in anh}
        khe = {a["ma"]: G6._khe(a, cf, bang, mdir)[0] for a in anh}
        vid = {a["ma"]: a["video"] for a in anh}
        loai = {a["ma"]: ("good" if a["path"].startswith("good") else "anomaly") for a in anh}
        lop = _lop138(tap, refs)
        cfgs = [f"C0b@{t:.2f}" for t in NGUONG_C0] + ["C1", "C2", "C3", "G1_tho", "G2_gop", "G3a_top7", "G3b_loc"]
        if c0a:
            cfgs += [f"C0a@{t:.2f}" for t in NGUONG_C0]
        mo_hinh = {"p23": raw_f}
        if tap == "q4":
            for k, p in Q4_KHAC.items():
                mo_hinh[k] = (lambda s, p=p: _r(str(p).format(s=s)))
        bang_kq, so_tt, audit, per_anh = defaultdict(list), defaultdict(lambda: defaultdict(Counter)), [], defaultdict(dict)
        so_vet = sum(len(v) for v in refs.values())
        co_box = {"nguoi": [], "may_B0": [], "rf_tho": []}
        for mo, f in mo_hinh.items():
            for s in seeds:
                R = f(s)
                Ra = (c0a(tap, s) if (c0a and mo == "p23") else None)
                for ten in cfgs:
                    if mo != "p23" and not (ten.startswith("C0b") or ten in ("C1", "C2")):
                        continue
                    if ten.startswith("C0a") and Ra is None:
                        continue
                    U, TV = {}, {}
                    for a in anh:
                        U[a["ma"]], TV[a["ma"]] = cau_hinh(G, Ra if ten.startswith("C0a") else R, a["ma"], masks, khe, ten)
                    d = gv.danh_gia(T, ds, ref, crops, U)
                    tt = {a["ma"]: gv.thao_tac(T, [a], ref, {a["ma"]: U[a["ma"]]}) for a in ds}
                    tl = defaultdict(list)
                    for a in ds:
                        tl[loai[a["ma"]]].append(tt[a["ma"]]["thao_tac_anh"])
                    bang_kq[f"{mo}|{ten}"].append({"seed": s, **{x: d[x] for x in ("P03", "R03", "P05", "R05", "R_tam", "box_anh", "thao_tac_anh", "xoa_anh", "ve_them_anh")},
                                                   **{f"thao_tac_{k}": float(np.mean(v)) for k, v in tl.items()}})
                    per_anh[f"{mo}|{ten}"][s] = {m: tt[m]["thao_tac_anh"] for m in tt}
                    # (B) sổ thay đổi đại diện từng bước — chỉ p23 C1 / C2
                    if mo == "p23" and ten in ("C1", "C2"):
                        for a in anh:
                            m, tv = a["ma"], TV[a["ma"]]
                            for st in BUOC:
                                if st not in tv["buoc"]:
                                    continue
                                bx = tv["buoc"][st]
                                bd_ = G6.bieu_dien(bx, refs[m], no)
                                for vid_, x in trang_thai_vet(bx, refs[m], set(bd_["iou"]), no).items():
                                    so_tt[f"{ten}|{st}"][x["trang_thai"]][lop[(m, vid_)]] += 1
                                    so_tt[f"{ten}|{st}"]["bi_gop"][lop[(m, vid_)]] += int(x["bi_gop"] and x["trang_thai"] != "mat_han")
                                    if ten == "C2" and st == "gop_dai" and x["trang_thai"] != "dai_dien_iou":
                                        # phả hệ: box RF chứa tâm vết này bị bỏ ở bước nào
                                        vb = next(q["box"] for q in refs[m] if q["id"] == vid_)
                                        bo = [{"nguon": r["source"], "diem": r["raw_score"], "ly_do_bo": r["drop_reason"]}
                                              for r in tv["box"]
                                              if tam_trong([r["raw_xyxy"][0], r["raw_xyxy"][1], r["raw_xyxy"][2] - r["raw_xyxy"][0],
                                                            r["raw_xyxy"][3] - r["raw_xyxy"][1]], vb, no)]
                                        audit.append({"loai": "vet_khong_dai_dien_iou", "tap": tap, "seed": s, "ma": m, "vet": vid_, "lop": lop[(m, vid_)],
                                                      "trang_thai": x["trang_thai"], "bi_gop": x["bi_gop"], "box_chua_tam": bo})
                        if ten == "C2" and s == seeds[0]:
                            for a in anh:
                                for r in refs[a["ma"]]:
                                    co_box["nguoi"].append(r["box"])
                                co_box["may_B0"] += [list(b) for b in U[a["ma"]]]
                                co_box["rf_tho"] += [b["box"] for b in R.get(a["ma"], []) if b["score"] >= 0.3]
                    # (C) ⑤ RF ≥ 0,3 không GT — chỉ p23 C0b@0.30 seed đầu
                    if mo == "p23" and ten == "C0b@0.30" and s == seeds[0]:
                        for a in anh:
                            m = a["ma"]
                            for b in R.get(m, []):
                                if b["score"] >= 0.3 and not any(tam_trong(b["box"], r["box"], no) for r in refs[m]) \
                                        and not any(tam_trong(b["box"], q, no) for q in bd.get(m, [])):
                                    audit.append({"loai": "rf_cao_khong_gt", "tap": tap, "seed": s, "ma": m, "box": b["box"], "diem": b["score"]})
                    # (F) vùng giả định — p23 C2 / C3
                    if mo == "p23" and ten in ("C2", "C3"):
                        for X in VUNG_X:
                            tong = Counter()
                            for a in anh:
                                m = a["ma"]
                                if khe[m] is None:
                                    continue
                                vungs = cum_vung([(lop[(m, r["id"])], r["box"]) for r in refs[m]], khe[m])
                                tong["vung"] += len(vungs)
                                tong["vet_trong_vung"] += sum(len(v[2]) for v in vungs)
                                pr = [score.Pred(f"m{i}", "a", "x", tuple(b)) for i, b in enumerate(U[m])]
                                gd = [score.GoldBox(r["id"], "a", "x", tuple(r["box"])) for r in refs[m]]
                                tp = {p for p, _, _ in score.match(pr, gd, iou=0.3, by_class=False).pairs}
                                for i, b in enumerate(U[m]):
                                    if f"m{i}" not in tp and any(iomin(b, v[1]) >= VUNG_IOMIN for v in vungs):
                                        tong["fp_mien"] += 1
                                for v in vungs:
                                    tong["vung_tp"] += int(do_phu(U[m], v[1]) >= X)
                                tong["may"] += len(U[m])
                                tong["tp"] += len(tp)
                            bang_kq[f"p23|{ten}|vung_X{X}"].append({"seed": s, **tong, "P03_thuong": tong["tp"] / max(1, tong["may"]),
                                                                     "P03_vung": tong["tp"] / max(1, tong["may"] - tong["fp_mien"]),
                                                                     "giam_xoa_anh": tong["fp_mien"] / len(anh)})
        # (D1) Δ ghép cặp theo ảnh, cụm video — so C2 (p23)
        d1 = {}
        for k in [k for k in per_anh if k.startswith("p23|") and k != "p23|C2"]:
            row = []
            for s in seeds:
                if s not in per_anh[k]:
                    continue
                dv = defaultdict(lambda: [0.0, 0])
                for m, v in per_anh[k][s].items():
                    dv[vid[m]][0] += v - per_anh["p23|C2"][s][m]
                    dv[vid[m]][1] += 1
                tb, ktc = G6._bootstrap_video({x: tuple(y) for x, y in dv.items()})
                row.append({"seed": s, "tb": tb, "ktc95_video": ktc, "theo_video": {x: y[0] / y[1] for x, y in dv.items()}})
            d1[k] = row
        # (D2) MDE dự kiến từ Δ theo video của C3 − C2 (trung bình seed)
        dvs = defaultdict(list)
        for r in d1.get("p23|C3", []):
            for x, y in r["theo_video"].items():
                dvs[x].append(y)
        d2 = mde_mo_phong([float(np.mean(v)) for v in dvs.values()])
        tom = {k: {x: round(float(np.mean([r[x] for r in L if r.get(x) is not None])), 4) for x in L[0] if x != "seed" and isinstance(L[0][x], (int, float))}
               for k, L in bang_kq.items()}
        so_tt_out = {k: {st: dict(c) for st, c in v.items()} for k, v in so_tt.items()}
        co = {k: {"canh_ngan_tv": round(float(np.median([min(b[2], b[3]) for b in v])), 1) if v else None,
                  "canh_dai_tv": round(float(np.median([max(b[2], b[3]) for b in v])), 1) if v else None, "n": len(v)} for k, v in co_box.items()}
        return {"so_anh": len(anh), "so_vet": so_vet, "vet_moi_anh": round(so_vet / len(anh), 3), "so_video": len(set(vid.values())),
                "anh_trong": sum(1 for a in anh if not refs[a["ma"]]), "seeds": list(seeds), "tom": tom, "so_trang_thai": so_tt_out,
                "d1": {k: [{x: y for x, y in r.items() if x != "theo_video"} for r in v] for k, v in d1.items()}, "d2_mde": d2,
                "co_box": co, "audit": audit, "chi_tiet": {k: v for k, v in bang_kq.items()}}

    c0a = None
    if (RUNS / "c0a").exists():
        def c0a(tap, s):
            p = RUNS / "c0a" / f"{tap}_s{s}.json"
            return _r(p) if p.exists() else None
    ket["pilot"] = chay("pilot", c0a)
    ket["q4"] = chay("q4", c0a)
    ket["e_kiem_ke"] = kiem_ke_video(G6)
    _w(HERE / "ket_qua.json", ket)
    keys = ("thao_tac_anh", "P03", "R03", "R_tam", "box_anh")
    print(json.dumps({t: {k: {x: v.get(x) for x in keys} for k, v in ket[t]["tom"].items() if k.startswith("p23|")} for t in ("pilot", "q4")},
                     ensure_ascii=False, indent=1))


def kiem_ke_video(G6):
    """(E) video LineVue trong kho vs video đã dùng (train / chọn rule / chấm)."""
    BR = G6.BR
    kho = ROOT / "data/raw/linevue"
    tat_ca = Counter()
    for p in kho.rglob("*"):
        if p.suffix.lower() in (".jpg", ".jpeg", ".png"):
            tat_ca[BR.khoa_video(str(p.relative_to(kho)).replace("\\", "/"))] += 1
    dung = defaultdict(set)
    nguon = {"pilot": ROOT / "runs/ALN-044/pilot/danh_sach.json", "q4": ROOT / "runs/ALN-EXP-032/lo_quyet_dinh.json",
             "e2_e3": ROOT / "runs/ALN-135/e2_e3_danh_sach.json", "l01": ROOT / "runs/STAGE1/lo_L01/danh_sach.json"}
    def duong_dan(o):
        if isinstance(o, dict):
            for v in o.values():
                yield from duong_dan(v)
        elif isinstance(o, list):
            for v in o:
                yield from duong_dan(v)
        elif isinstance(o, str) and "/" in o and o.lower().endswith((".jpg", ".jpeg", ".png")):
            yield o

    for k, p in nguon.items():
        if not p.exists():
            continue
        for s in duong_dan(_r(p)):
            v = BR.khoa_video(s.replace("\\", "/").split("linevue/")[-1])
            if v in tat_ca:
                dung[v].add(k)
    chua = sorted(v for v in tat_ca if v not in dung)
    return {"so_video_kho": len(tat_ca), "so_anh_kho": sum(tat_ca.values()), "video_da_dung": {v: sorted(k) for v, k in dung.items()},
            "video_chua_dung": {v: tat_ca[v] for v in chua},
            "ghi_chu": "khoá video theo đường dẫn ảnh trong tệp danh sách pilot / Q4 / E2-E3 / L01; `_09` dùng chấm điểm 10 khung (QĐ 154 / 205, không GT box); không chấm gì ở EXP-062"}


def buoc_c0a():
    """C0a — suy luận lại p23 KHÔNG NMS (mỗi ô điểm ≥ 0,01). Pilot OOF fold model seed 0 / 1; Q4 p23 seed 0–2. Kiểm tái lập: áp NMS 0,5 → so bản đã lưu."""
    from PIL import Image
    import rfdetr
    A = _mod("ALN-EXP-021_*/a.py", "a021")
    T = _mod("ALN-EXP-032_*/tp.py", "tp")
    E1 = A.E1
    ds, _, _ = A.nap()
    path = {a["ma"]: a["path"] for a in ds}
    tinfo = _r(ROOT / "runs/ALN-EXP-021/tiles.json")
    du = _r(ROOT / "runs/ALN-EXP-021/du_lieu.json")
    tl = {}

    def du_doan(ck, im, tiles):
        m = rfdetr.RFDETRSmall(pretrain_weights=str(ck)) if not isinstance(ck, rfdetr.RFDETRSmall) else ck
        got = []
        for t in tiles:
            d = m.predict(im.crop(tuple(int(round(x)) for x in t)), threshold=A.C["predict"]["min_score"])
            for (x1, y1, x2, y2), sc in zip(d.xyxy, d.confidence):
                got.append({"box": [float(x1) + t[0], float(y1) + t[1], float(x2 - x1), float(y2 - y1)], "score": float(sc)})
        return got

    def model_oof(s, f):
        if s == 0 and f <= 3:
            p = ROOT / "runs/ALN-EXP-022/models" / f"hydro1_f{f}" / "train_info.json"
        else:
            p = ROOT / "runs/ALN-EXP-026/models" / f"hydro1_s{s}_f{f}" / "train_info.json"
        return ROOT / _r(p)["last"]

    for s in (0, 1):
        p = RUNS / "c0a" / f"pilot_s{s}.json"
        if p.exists():
            continue
        out = {}
        for f, v in du["fold"].items():
            m = rfdetr.RFDETRSmall(pretrain_weights=str(model_oof(s, int(f))))
            for ma in v["T1"]["kiem"]:
                im = Image.open(ROOT / E1.CFG["lv"]["anh"] / path[ma]).convert("RGB")
                out[ma] = du_doan(m, im, tinfo[ma])
        _w(p, out)
        cu = T.rf_cv(s)
        tl[f"pilot_s{s}"] = {"box_khong_nms": sum(len(x) for x in out.values()),
                             "khop_sau_nms": sum(len(A.nms_keep(out[m], A.C["predict"]["nms_iou"])) == len(cu.get(m, [])) for m in out), "so_anh": len(out)}
    dq, _ = T.nap_q4()
    crops = {r["ma"]: r["crop_xyxy"] for r in T._r(T.Q4 / "dai_cap" / "dai_cap.json")["anh"]}
    for s in (0, 1, 2):
        p = RUNS / "c0a" / f"q4_s{s}.json"
        if p.exists():
            continue
        m = rfdetr.RFDETRSmall(pretrain_weights=str(ROOT / _r(ROOT / "runs/ALN-EXP-027/models" / f"p23_hydro1_s{s}" / "train_info.json")["last"]))
        out = {}
        for a in dq:
            im = Image.open(ROOT / T.S0.E1_CFG["lv"]["anh"] / a["path"]).convert("RGB")
            out[a["ma"]] = du_doan(m, im, A.square_tiles(crops[a["ma"]], *im.size, A.C["tile"]["size"], A.C["tile"]["overlap"]))
        _w(p, out)
        cu = T._r(T.Q4 / "preds" / f"p23_hydro1_s{s}.json")
        tl[f"q4_s{s}"] = {"box_khong_nms": sum(len(x) for x in out.values()),
                          "khop_sau_nms": sum(len(A.nms_keep(out[m], A.C["predict"]["nms_iou"])) == len(cu.get(m, [])) for m in out), "so_anh": len(out)}
    _w(RUNS / "c0a" / "kiem_tai_lap.json", tl)
    print(json.dumps(tl, ensure_ascii=False))


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--buoc", required=True, choices=("do", "c0a"))
    a = ap.parse_args(argv)
    globals()[f"buoc_{a.buoc}"]()


if __name__ == "__main__":
    main()
