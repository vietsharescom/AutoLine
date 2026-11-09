"""ALN-EXP-061 (QĐ 208) — khôi phục recall khi bỏ GPT độc quyền: RF yếu đồng thuận GPT · ngưỡng riêng crushed. 0 USD, không gọi GPT, không train.

    python scripts/run_exp.py ALN-EXP-061 -- python experiments/ALN-EXP-061_20261109_KHOI_PHUC_RF_YEU/kp.py --buoc du_doan   # GPU máy Andy
    python scripts/run_exp.py ALN-EXP-061 -- python experiments/ALN-EXP-061_20261109_KHOI_PHUC_RF_YEU/kp.py --buoc nhanh     # CPU

du_doan: chạy lại suy luận RF (10 model fold OOF pilot · 3 seed p23 Q4) ghi thêm LỚP; kiểm tái lập với dự đoán đã lưu.
nhanh: B0 · B1 = S3 (RF ≥ 0,10 + u2r) · B1G1 (+ bỏ GPT độc quyền) · B2 (B1G1 + RF yếu đồng thuận thay box GPT) ·
       B3_t (B1G1 + crushed ≥ t vượt lọc 0,10) · B4_t (B2 + B3_t), t ∈ {0,01 · 0,03 · 0,05}. Chọn trên OOF pilot so B1 → Q4 một lần.
Phần thuần (doi_rf_yeu · loc_rf_lop · gop_nham) có test: tests/test_khoi_phuc_rf_yeu.py.
"""
import argparse
import importlib.util
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
RUNS = ROOT / "runs" / "ALN-EXP-061"
RF_DO, IOU_DO, RF_MIN = 0.10, 0.10, 0.01
T_CRUSHED = ()   # QĐ 208 §2 điểm 3: kiểm lớp thấy class_id không tách được crushed (crushed ↔ id 0 / 2 / 1) → B3 / B4 KHÔNG chạy (README §4.1)
LOP = ["crushed", "deposit", "long scratch", "welded strand"]


# ============================================================ phần thuần
def _iou(a, b):
    ix = max(0.0, min(a[0] + a[2], b[0] + b[2]) - max(a[0], b[0]))
    iy = max(0.0, min(a[1] + a[3], b[1] + b[3]) - max(a[1], b[1]))
    i = ix * iy
    u = a[2] * a[3] + b[2] * b[3] - i
    return i / u if u > 0 else 0.0


def doi_rf_yeu(gpt, rf_raw, cho_doi=True):
    """Box GPT: giữ nếu có RF ≥ 0,10 đỡ; độc quyền → thay bằng box RF yếu (0,01–0,10) IoU ≥ 0,10 lớn nhất (nếu cho_doi), không có → bỏ.
    Trả (gpt_moi, so_doc_quyen, so_doi)."""
    out, dq, doi = [], 0, 0
    for g in gpt:
        if any(r["score"] >= RF_DO and _iou(g, r["box"]) >= IOU_DO for r in rf_raw):
            out.append(tuple(g))
            continue
        dq += 1
        if cho_doi:
            yeu = [r for r in rf_raw if RF_MIN <= r["score"] < RF_DO and _iou(g, r["box"]) >= IOU_DO]
            if yeu:
                out.append(tuple(max(yeu, key=lambda r: (_iou(g, r["box"]), r["score"]))["box"]))
                doi += 1
    return out, dq, doi


def loc_rf_lop(rf, nguong=RF_DO, t_crushed=None):
    """Giữ RF ≥ nguong; nếu t_crushed: thêm box lớp crushed có điểm ≥ t_crushed."""
    return [b for b in rf if b["score"] >= nguong or (t_crushed is not None and b.get("lop") == "crushed" and b["score"] >= t_crushed)]


def gop_nham(box_may, vet, khe_px):
    """Box máy chứa tâm ≥ 2 vết: 'hop_le' nếu mọi cặp vết cách nhau ≤ khe_px (luật gộp vết dài), ngược lại 'nham'. Trả Counter."""
    c = Counter()
    for b in box_may:
        trong = [v for v in vet if b[0] <= v[0] + v[2] / 2 <= b[0] + b[2] and b[1] <= v[1] + v[3] / 2 <= b[1] + b[3]]
        if len(trong) < 2:
            continue
        xa = False
        for i in range(len(trong)):
            for j in range(i + 1, len(trong)):
                a_, b_ = trong[i], trong[j]
                dx = max(0.0, max(a_[0], b_[0]) - min(a_[0] + a_[2], b_[0] + b_[2]))
                dy = max(0.0, max(a_[1], b_[1]) - min(a_[1] + a_[3], b_[1] + b_[3]))
                if max(dx, dy) > khe_px:
                    xa = True
        c["nham" if xa else "hop_le"] += 1
    return c


# ============================================================ chạy
def _mod(glob, ten):
    sp = importlib.util.spec_from_file_location(ten, next((ROOT / "experiments").glob(glob)))
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


def _w(p, o):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(o, ensure_ascii=False), encoding="utf-8")


def _lop(cid):
    return LOP[cid - 1] if 1 <= cid <= len(LOP) else (LOP[cid] if 0 <= cid < len(LOP) else f"id{cid}")


def buoc_du_doan():
    import rfdetr
    from PIL import Image
    A = _mod("ALN-EXP-021_*/a.py", "a021")
    T = _mod("ALN-EXP-032_*/tp.py", "tp032")
    NEN = ROOT / "runs" / "ALN-EXP-021"
    tinfo = json.loads((NEN / "tiles.json").read_text(encoding="utf-8"))
    du = json.loads((NEN / "du_lieu.json").read_text(encoding="utf-8"))["fold"]
    ds_p, _, _ = A.nap()
    raw_dir = ROOT / A.E1.CFG["lv"]["anh"] if hasattr(A, "E1") else ROOT / "data/raw/linevue"
    cid_all = Counter()

    def chay(ck, anh, tiles_of):
        m = rfdetr.RFDETRSmall(pretrain_weights=str(ck))
        out = {}
        for a in anh:
            im = Image.open(raw_dir / a["path"]).convert("RGB")
            got = []
            for t in tiles_of(a, im):
                d = m.predict(im.crop(tuple(int(round(x)) for x in t)), threshold=A.C["predict"]["min_score"])
                for (x1, y1, x2, y2), s, c in zip(d.xyxy, d.confidence, d.class_id):
                    cid_all[int(c)] += 1
                    got.append({"box": [float(x1) + t[0], float(y1) + t[1], float(x2 - x1), float(y2 - y1)], "score": float(s), "cid": int(c)})
            out[a["ma"]] = A.nms_keep(got, A.C["predict"]["nms_iou"])
        return out

    def ck_pilot(s, f):
        if s == 0 and f <= 3:
            return ROOT / "runs/ALN-EXP-022/models" / f"hydro1_f{f}", ROOT / "runs/ALN-EXP-022/preds" / f"hydro1_f{f}_last.json"
        return ROOT / "runs/ALN-EXP-026/models" / f"hydro1_s{s}_f{f}", ROOT / "runs/ALN-EXP-026/preds" / f"hydro1_s{s}_f{f}_last.json"

    kiem = {}
    for s in (0, 1):
        p = RUNS / "preds" / f"pilot_s{s}.json"
        if p.exists():
            continue
        out, cu = {}, {}
        for f in (1, 2, 3, 4, 5):
            mdir, pcu = ck_pilot(s, f)
            info = json.loads((mdir / "train_info.json").read_text(encoding="utf-8"))
            anh = [a for a in ds_p if a["ma"] in du[str(f)]["T1"]["kiem"]]
            out.update(chay(ROOT / info["last"], anh, lambda a, im: tinfo[a["ma"]]))
            cu.update(json.loads(pcu.read_text(encoding="utf-8")))
        _w(p, out)
        kiem[f"pilot_s{s}"] = _so(out, cu)
    ds_q, _ = T.nap_q4()
    crops = {r["ma"]: r["crop_xyxy"] for r in T._r(T.Q4 / "dai_cap" / "dai_cap.json")["anh"]}
    for s in (0, 1, 2):
        p = RUNS / "preds" / f"q4_s{s}.json"
        if p.exists():
            continue
        info = json.loads((ROOT / "runs/ALN-EXP-027/models" / f"p23_hydro1_s{s}" / "train_info.json").read_text(encoding="utf-8"))
        out = chay(ROOT / info["last"], ds_q, lambda a, im: A.square_tiles(crops[a["ma"]], *im.size, A.C["tile"]["size"], A.C["tile"]["overlap"]))
        _w(p, out)
        kiem[f"q4_s{s}"] = _so(out, json.loads((T.Q4 / "preds" / f"p23_hydro1_s{s}.json").read_text(encoding="utf-8")))
    kiem["class_id_dem"] = dict(cid_all)
    _w(RUNS / "kiem_tai_lap.json", kiem)
    print(json.dumps(kiem, ensure_ascii=False, indent=1))


def _so(moi, cu):
    """Tái lập: cùng số box / ảnh; box khớp (IoU ≥ 0,99) và |Δ điểm| < 1e-3 theo thứ tự điểm."""
    anh = khop = box = box_khop = 0
    dmax = 0.0
    for m, bc in cu.items():
        bm = moi.get(m, [])
        anh += 1
        khop += len(bm) == len(bc)
        for x, y in zip(sorted(bm, key=lambda b: -b["score"]), sorted(bc, key=lambda b: -b["score"])):
            box += 1
            ok = _iou(x["box"], y["box"]) >= 0.99 and abs(x["score"] - y["score"]) < 1e-3
            box_khop += ok
            dmax = max(dmax, abs(x["score"] - y["score"]))
    return {"anh": anh, "anh_cung_so_box": khop, "cap_box": box, "cap_khop": box_khop, "ti_le_khop": round(box_khop / max(1, box), 4), "d_diem_max": round(dmax, 5)}


def buoc_nhanh():
    PN = _mod("ALN-EXP-054_*/pn.py", "pn054")
    GQ = _mod("ALN-EXP-055_*/gq.py", "gq055")
    G6 = _mod("ALN-EXP-046_*/g.py", "g046")
    cf, cf_sha = G6._cau_hinh()
    T, gv = G6._tp()
    bang = G6._bang_soi(cf)
    them = G6._them_audit()
    rcf = {"gate": cf["rf"]["gate"], "iom": cf["rf"]["iom"], "top_k": cf["rf"]["top_k"]}
    v060 = json.loads((ROOT / "experiments/ALN-EXP-060_20261109_VET_CHI_GPT_BAT/ket_qua.json").read_text(encoding="utf-8"))

    def nhanh_list(chon=None):
        L = [("B0", None), ("B1", None), ("B1G1", None), ("B2", None)] + [(f"B3_{t}", t) for t in T_CRUSHED] + [(f"B4_{t}", t) for t in T_CRUSHED]
        return L if chon is None else [x for x in L if x[0] in ("B0", "B1", "B1G1", chon)]

    def chay_nhanh(ten, t, G, R, anh, masks, khe):
        U = {}
        for a in anh:
            m = a["ma"]
            rf_raw = R.get(m, [])
            for b in rf_raw:
                b.setdefault("lop", _lop(b.get("cid", -1)))
            if ten == "B0":
                g, rf, u2 = list(G.get(m, [])), rf_raw, "iomin"
            else:
                u2 = "u2r"
                if ten == "B1":
                    g = list(G.get(m, []))
                else:
                    g, _, _ = doi_rf_yeu([list(x) for x in G.get(m, [])], rf_raw, cho_doi=ten.startswith(("B2", "B4")))
                rf = loc_rf_lop(rf_raw, RF_DO, t if ten.startswith(("B3", "B4")) else None)
            gp = [{"id": f"G{i}", "box": list(b)} for i, b in enumerate(g)]
            rfi = [{"id": f"R{i}", "box": list(b["box"]), "score": b["score"]} for i, b in enumerate(rf)]
            U[m] = [tuple(x["final_xywh"]) for x in G6.truy_vet_anh(gp, rfi, rcf, mask=masks[m], khe_px=khe[m], u2=u2)["final"]]
        return U

    def tap(ten_tap, nh_list):
        anh, refs, bd, G, raw_cu, mdir, seeds, no = G6.nap_tap(ten_tap)
        if ten_tap == "pilot":
            ds, ref, crops, _, _ = T.nap_pilot()
        else:
            ds, ref = T.nap_q4()
            crops = {r["ma"]: r["crop_xyxy"] for r in T._r(T.Q4 / "dai_cap" / "dai_cap.json")["anh"]}
        masks = {a["ma"]: G6._mask_gian(mdir / f"{a['ma']}.png", cf["loc_dai_cap_k_px"]) for a in anh}
        khe = {a["ma"]: G6._khe(a, cf, bang, mdir)[0] for a in anh}
        vid = {a["ma"]: a["video"] for a in anh}
        loai = {a["ma"]: ("good" if a["path"].startswith("good") else "anomaly") for a in anh}
        ref_d = {"cu": ref, "cu_audit": G6.thuoc_audit(ref, them.get(ten_tap, {}))}
        kq = {tt: defaultdict(list) for tt in ref_d}
        ktc = defaultdict(list)
        vet18 = defaultdict(lambda: Counter())
        dsv = [v for v in v060[ten_tap]["vet"]]
        for s in seeds:
            R = json.loads((RUNS / "preds" / f"{ten_tap}_s{s}.json").read_text(encoding="utf-8"))
            U = {n: chay_nhanh(n, t, G, R, anh, masks, khe) for n, t in nh_list}
            for tt, rf_ in ref_d.items():
                for n, Uk in U.items():
                    gn = Counter()
                    lop_r = Counter()
                    lop_n = Counter()
                    for a in ds:
                        _, rr, _, _ = T.E1._anh_lv(a, rf_, None)
                        gn.update(gop_nham(Uk[a["ma"]], [list(r["box"]) for r in rr], khe[a["ma"]] or 0))
                        b = G6.bieu_dien(Uk[a["ma"]], [{"id": r["id"], "box": list(r["box"])} for r in rr], no)
                        tam = set(b["tam"])
                        for r in rr:
                            l = r.get("lop") or "vet_chua_ve"
                            lop_n[l] += 1
                            lop_r[l] += r["id"] in tam
                        if tt == "cu_audit":
                            for v in dsv:
                                if v["seed"] == s and v["ma"] == a["ma"]:
                                    vid_ = next((r["id"] for r in rr if [round(x, 1) for x in r["box"]] == v["box"]), None)
                                    vet18[n]["tong"] += 1
                                    vet18[n]["con_dai_dien"] += vid_ in tam if vid_ else 0
                    tl = {lo: round(sum(gv.thao_tac(T, [a], rf_, {a["ma"]: Uk[a["ma"]]})["thao_tac_anh"] for a in ds if loai[a["ma"]] == lo)
                                    / max(1, sum(1 for a in ds if loai[a["ma"]] == lo)), 4) for lo in ("good", "anomaly")}
                    kq[tt][n].append({"seed": s, **PN._bang(G6, T, gv, ds, rf_, crops, Uk, no), **GQ._vet_mat(G6, T, ds, rf_, Uk, U["B1"], no),
                                      "thao_tac_good": tl["good"], "thao_tac_anomaly": tl["anomaly"], "gop_nham": gn.get("nham", 0), "gop_hop_le": gn.get("hop_le", 0),
                                      **{f"R_tam_{l}": round(lop_r[l] / lop_n[l], 4) for l in lop_n if lop_n[l]},
                                      **{f"rac_anh_{lo}": v["rac_anh"] for lo, v in GQ._rac_theo_loai(G6, T, ds, rf_, Uk, no, loai).items()}})
                    if tt == "cu" and n not in ("B0", "B1"):
                        ktc[n].append(PN._ktc(G6, T, gv, ds, rf_, Uk, U["B1"], vid)[1])
        tom = {tt: {k: PN._tb(L) for k, L in q.items()} for tt, q in kq.items()}
        return tom, dict(ktc), {k: dict(v) for k, v in vet18.items()}

    ket = {"cau_hinh_sha": cf_sha, "kiem_tai_lap": json.loads((RUNS / "kiem_tai_lap.json").read_text(encoding="utf-8"))}
    tom_p, ktc_p, v18_p = tap("pilot", nhanh_list())
    b1 = tom_p["cu"]["B1"]
    ung = {n: tom_p["cu"][n] for n, _ in nhanh_list() if n not in ("B0", "B1", "B1G1")}
    ok = [n for n, m in ung.items() if m["thao_tac_anh"] < b1["thao_tac_anh"] and m["R_tam"] >= b1["R_tam"] - 0.02 - 1e-9
          and m["R03"] >= b1["R03"] - 0.02 - 1e-9 and m["P03"] >= b1["P03"] - 1e-9 and m["gop_nham"] <= b1["gop_nham"] + 1e-9]
    chon = min(ok, key=lambda n: (ung[n]["thao_tac_anh"], n)) if ok else None
    ket["pilot"] = {"tom": tom_p, "ktc_thao_tac_vs_B1": ktc_p, "vet18": v18_p, "nhanh_chon": chon,
                    "xep_loai": PN.xep_loai(chon is not None, ktc_p.get(chon, [])) if chon else "KHÔNG ĐẠT (không nhánh nào qua luật)"}
    tom_q, ktc_q, v18_q = tap("q4", nhanh_list(chon) if chon else nhanh_list("B2"))
    ket["q4"] = {"luu_y": "Q4 đã bị xem ở EXP-053–060 → chẩn đoán / xác nhận định hướng", "tom": tom_q, "ktc_thao_tac_vs_B1": ktc_q, "vet18": v18_q}
    (HERE / "ket_qua.json").write_text(json.dumps(ket, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    keys = ("P03", "R03", "R_tam", "R05", "thao_tac_anh", "thao_tac_good", "thao_tac_anomaly", "vet_mat_tam", "gop_nham", "gop_hop_le", "R_tam_crushed")
    print(json.dumps({"chon": chon, "xep_loai": ket["pilot"]["xep_loai"], "ktc_p": ktc_p, "v18_p": v18_p, "v18_q": v18_q,
                      "pilot": {k: {x: v.get(x) for x in keys} for k, v in tom_p["cu"].items()},
                      "q4": {k: {x: v.get(x) for x in keys} for k, v in tom_q["cu"].items()}, "ktc_q": ktc_q}, ensure_ascii=False, indent=1, default=str))


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--buoc", required=True, choices=("du_doan", "nhanh"))
    a = ap.parse_args(argv)
    buoc_du_doan() if a.buoc == "du_doan" else buoc_nhanh()


if __name__ == "__main__":
    main()
