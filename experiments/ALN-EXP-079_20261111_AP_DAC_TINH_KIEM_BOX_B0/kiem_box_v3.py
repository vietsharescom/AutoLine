"""ALN-EXP-079 v3 (QĐ 237 áp tiếp — Andy phiên 36 "làm NGAY"): kiểm dòng tiêu chuẩn T2-L1 trên 2 bộ CHƯA dùng chọn ngưỡng.

Gỡ lỗi nào trên đầu ra B0: báo nhầm (box máy cần xoá) — đo trên chính box cuối B0 của L01 / E2.
Ngưỡng ĐỌC từ `configs/tieu_chuan_ky_thuat.yaml` dòng T2-L1 (`loc_box`) — KHÔNG chọn lại, KHÔNG gõ cứng.
Box "GPT + RF cùng chỉ" được miễn (như v2). So B0 ↔ B0 + T2-L1: P / R / F1 @IoU 0,3 · R tâm · box / ảnh · thao tác / ảnh · vết mất.

  --buoc rf_e2 : RF-DETR p23_hydro1_s0 trên 10 ảnh E2 (GPU máy, 0 USD) — cách suy luận như tp.q4_rf (ô vuông trong dải cáp)
  --buoc cham  : L01 (GPT v2.3 + RF lô Stage 1 sẵn có) + E2 (chỉ RF, KHÔNG gọi GPT) → bảng + hình
Giới hạn: nhãn L01 = người sửa từ nháp máy → nghiêng theo máy. E2 thiếu GPT → B0 chỉ phần RF.
"""
import argparse
import copy
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "src"))
import kiem_box as K1  # noqa: E402
import kiem_box_v2 as V2  # noqa: E402

RUNS = ROOT / "runs/ALN-EXP-079"
L01 = ROOT / "runs/STAGE1/lo_L01"
E2_NHAN = ROOT / "runs/ALN-176/cvat/e2_khoa_20261105_qd138.json"
L01_NHAN = ROOT / "runs/ALN-176/cvat/stage1_L01_khoa_20261105_qd138.json"
E2_DS = ROOT / "runs/ALN-135/e2_e3_danh_sach.json"
E2_DC = ROOT / "runs/ALN-EXP-027/dai_cap"
E2_RF = RUNS / "e2/preds/p23_hydro1_s0.json"
KHOA = ("inspection_09_", "inspection_14_")       # QĐ 153 — không dùng


def _r(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def _w(p, o):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(o, ensure_ascii=False, indent=1), encoding="utf-8")


def _chuan_ref(nh, mas):
    out = {}
    for m in mas:
        x = nh.get(m) or {"box": []}
        out[m] = {"box": [{"lop": b["lop"], "bbox": list(b["bbox"])} for b in x.get("box", [])],
                  "bat_dinh": [{"bbox": list(b["bbox"]), "ly_do": b.get("ly_do", "")} for b in x.get("bat_dinh", [])]}
    return out


def nap_bo(bo):
    """→ ds [{ma, path, sha256, video, thu_muc}], ref {ma: {box, bat_dinh}}, crops, thư mục mask, G (GPT), raw RF."""
    if bo == "l01":
        A_ = _r(L01 / "danh_sach.json")["anh"]
        ds = [{"ma": a["ma"], "path": a["path"], "sha256": a["sha256"], "video": a["run"], "thu_muc": a["thu_muc"]} for a in A_]
        crops = {r["ma"]: r["crop_xyxy"] for r in _r(L01 / "dai_cap/dai_cap.json")["anh"]}
        mdir, raw = L01 / "dai_cap/mask", _r(L01 / "preds_rf.json")["anh"]
        nhan = L01_NHAN
    else:
        A_ = _r(E2_DS)["e2"]
        ds = [{"ma": a["ma"], "path": a["path"], "sha256": a["sha256"], "video": a["run"], "thu_muc": a["thu_muc"]} for a in A_]
        crops = {r["ma"]: r["crop_xyxy"] for r in _r(E2_DC / "dai_cap.json")["anh"] if r["ma"].startswith("E2-")}
        mdir = E2_DC / "mask"
        raw = _r(E2_RF) if E2_RF.exists() else None
        nhan = E2_NHAN
    bi = [a["ma"] for a in ds if any(k in a["path"] for k in KHOA)]
    if bi:
        raise SystemExit(f"DỪNG: {bo} có ảnh _09 / _14 khoá (QĐ 153): {bi}")
    ref = _chuan_ref(_r(nhan)["anh"], [a["ma"] for a in ds])
    return ds, ref, crops, mdir, raw


def _va_e1(T, bo, ds, ref):
    """Như tp._va_e1_q4 nhưng ghi vào runs/ALN-EXP-079/<bo> — thước chấm E1 trỏ tới bộ này."""
    d = RUNS / bo
    f_ds, f_ref = d / "e1_ds.json", d / "e1_ref.json"
    _w(f_ds, {"anh": ds})
    _w(f_ref, {"anh": ref})
    c = copy.deepcopy(T.S0.E1_CFG)
    c["lv"].update(danh_sach=str(f_ds.relative_to(ROOT)), danh_sach_sha256=T._sha(f_ds), tham_chieu=str(f_ref.relative_to(ROOT)),
                   tham_chieu_sha256=T._sha(f_ref), so_anh=len(ds), so_box=sum(len(v["box"]) for v in ref.values()),
                   so_bat_dinh=sum(len(v["bat_dinh"]) for v in ref.values()))
    T.E1.CFG, T.E1.RUNS = c, d
    T.E1.kiem_khoa = lambda: None


def rf_e2():
    from PIL import Image
    import rfdetr
    G6 = K1._mod("ALN-EXP-046_*/g.py", "g046")
    T, _ = G6._tp()
    ds, ref, crops, _, _ = nap_bo("e2")
    if E2_RF.exists():
        print("đã có", E2_RF)
        return
    info = _r(ROOT / "runs/ALN-EXP-027/models/p23_hydro1_s0/train_info.json")
    m = rfdetr.RFDETRSmall(pretrain_weights=str(ROOT / info["last"]))
    out = {}
    for a in ds:
        im = Image.open(ROOT / T.S0.E1_CFG["lv"]["anh"] / a["path"]).convert("RGB")
        got = []
        for t in T.A.square_tiles(crops[a["ma"]], *im.size, T.A.C["tile"]["size"], T.A.C["tile"]["overlap"]):
            dd = m.predict(im.crop(tuple(int(round(v)) for v in t)), threshold=T.A.C["predict"]["min_score"])
            for (x1, y1, x2, y2), sc in zip(dd.xyxy, dd.confidence):
                got.append({"box": [float(x1) + t[0], float(y1) + t[1], float(x2 - x1), float(y2 - y1)], "score": float(sc)})
        out[a["ma"]] = T.A.nms_keep(got, T.A.C["predict"]["nms_iou"])
    _w(E2_RF, out)
    print(f"RF p23_hydro1_s0 E2: {sum(len(v) for v in out.values())} box thô / {len(out)} ảnh", flush=True)


def _vet_phu(ub, refs, no, tv, score):
    """id vết được phủ: khớp IoU 0,3 hoặc tâm box nằm trong vết (luật tâm E1)."""
    mt = score.match([score.Pred(f"u{i}", "a", "x", tuple(b)) for i, b in enumerate(ub)],
                     [score.GoldBox(r["id"], "a", "x", tuple(r["box"])) for r in refs], iou=0.3, by_class=False)
    s = {g for _, g, _ in mt.pairs}
    s |= {r["id"] for r in refs if any(tv.tam_trong(tuple(b), r["box"], *no) for b in ub)}
    return s


def cham_bo(bo, G6, T, gv, cf, bang, rcf, loc, cv2, score, tv):
    from scipy import ndimage as ndi
    ds, ref, crops, mdir, raw = nap_bo(bo)
    if raw is None:
        raise SystemExit("DỪNG: chưa có RF E2 — chạy --buoc rf_e2 trước")
    _va_e1(T, bo, ds, ref)
    if bo == "l01":
        G = G6._gpt_luot0(T, ds, ref, G6._rs(L01 / "goi_gpt_v23.jsonl"))
    else:
        G = {}                                             # E2: KHÔNG gọi GPT (chưa có QĐ tiền)
    no = (T.E1.CFG["cham"]["tam_no_px"], T.E1.CFG["cham"]["tam_no_ti_le"])
    U = {"B0": {}, "B0+T2-L1": {}}
    co, n_box, n_hai, dong = 0, 0, 0, []
    for a in ds:
        m = a["ma"]
        _, refs, _, _ = T.E1._anh_lv(a, ref, None)
        masks = G6._mask_gian(mdir / f"{m}.png", cf["loc_dai_cap_k_px"])
        khe = G6._khe(a, cf, bang, mdir)[0]
        so = (khe / cf["gop_vet_dai"]["khe_soi"]) if khe else 69.3
        g = cv2.cvtColor(cv2.imread(str(ROOT / "data/raw/linevue" / a["path"])), cv2.COLOR_BGR2GRAY).astype(np.float32)
        q_ = mdir / f"{m}.png"
        mk = (cv2.imread(str(q_), cv2.IMREAD_GRAYSCALE) > 0) if q_.exists() else None
        dmep = ndi.distance_transform_edt(mk) if mk is not None else None
        gp = [{"id": f"G{i}", "box": list(b)} for i, b in enumerate(G.get(m, []))]
        rf = [{"id": f"R{i}", "box": list(b["box"]), "score": b["score"]} for i, b in enumerate(raw.get(m, []))]
        rfd = {r["id"]: r["score"] for r in rf}
        t = G6.truy_vet_anh(gp, rf, rcf, mask=masks, khe_px=khe, u2="iomin")
        ub = [tuple(q["final_xywh"]) for q in t["final"]]
        phu = _vet_phu(ub, refs, no, tv, score)
        giu = []
        for q, b in zip(t["final"], ub):
            ch = q["merge_parent_ids"]
            hai = any(c.startswith("G") for c in ch) and any(c.startswith("R") for c in ch)
            dt = V2.dac_trung(g, mk, dmep, b, so, q, rfd)
            bi = (not hai) and any(np.isfinite(dt[k]) and ((dt[k] < v["nguong"]) if v["chieu_loai"] == "<" else (dt[k] > v["nguong"]))
                                   for k, v in loc.items())
            n_box += 1
            n_hai += hai
            co += bi
            dong.append({"ma": m, "box": list(b), "hai": hai, "co": bi, "tp95": dt["tp95"],
                         "dung": bool(_vet_phu([b], refs, no, tv, score)), "nguon": "GPT+RF" if hai else ("GPT" if dt["la_gpt"] else "RF")})
            if not bi:
                giu.append(b)
        U["B0"][m], U["B0+T2-L1"][m] = ub, giu
        dong_mat = sorted(phu - _vet_phu(giu, refs, no, tv, score))
        for d in dong:
            if d["ma"] == m:
                d["vet_mat_anh"] = dong_mat
    ket = {}
    for ten, u in U.items():
        d = gv.danh_gia(T, ds, ref, crops, u)
        d["F1"] = round(2 * d["P03"] * d["R03"] / max(d["P03"] + d["R03"], 1e-9), 4)
        ket[ten] = d
    vet_mat = sum(len(set(x["vet_mat_anh"])) for x in {d["ma"]: d for d in dong}.values())
    for ten in ket:
        ket[ten]["dR_tam"] = round(ket[ten]["R_tam"] - ket["B0"]["R_tam"], 4)
        ket[ten]["dThao_tac"] = round(ket[ten]["thao_tac_anh"] - ket["B0"]["thao_tac_anh"], 4)
    ket["B0+T2-L1"]["vet_mat"] = vet_mat
    ket["B0"]["vet_mat"] = 0
    tom = {"anh": len(ds), "vet": sum(len(v["box"]) for v in ref.values()), "bat_dinh": sum(len(v["bat_dinh"]) for v in ref.values()),
           "box_B0": n_box, "box_GPT_RF_mien": n_hai, "box_co": co, "box_co_dung": sum(d["co"] and d["dung"] for d in dong),
           "box_co_sai": sum(d["co"] and not d["dung"] for d in dong), "co_gpt": bool(G)}
    return {"tom": tom, "ket": ket, "box": dong}


def luat(k):
    """Luật A–D đề xuất (EXP-076 §2b) cho 1 tập: A = thao tác giảm và R tâm giảm ≤ 0,03; C = R tâm giảm > 0,03 hoặc thao tác tăng."""
    x = k["B0+T2-L1"]
    if x["dR_tam"] < -0.03 or x["dThao_tac"] > 0:
        return "C"
    if x["dThao_tac"] < 0:
        return "A"
    return "D (không đổi)"


def cham():
    import cv2
    from autoline import score
    from autoline import tim_vung as tv
    G6 = K1._mod("ALN-EXP-046_*/g.py", "g046")
    cf, cf_sha = G6._cau_hinh()
    T, gv = G6._tp()
    bang = G6._bang_soi(cf)
    rcf = {"gate": cf["rf"]["gate"], "iom": cf["rf"]["iom"], "top_k": cf["rf"]["top_k"]}
    loc = V2.doc_yaml()                                    # T2-L1 từ YAML — không chọn lại
    out = {"cau_hinh_sha": cf_sha, "T2-L1_tu_yaml": loc, "bo": {}}
    for bo in ("l01", "e2"):
        r = cham_bo(bo, G6, T, gv, cf, bang, rcf, loc, cv2, score, tv)
        r["luat"] = luat(r["ket"])
        out["bo"][bo] = r
        print(bo, json.dumps(r["tom"], ensure_ascii=False), "→", r["luat"])
        for t_, x in r["ket"].items():
            print(f"  {t_:9s} P {x['P03']:.3f} R {x['R03']:.3f} F1 {x['F1']:.3f} Rtâm {x['R_tam']:.3f} ({x['dR_tam']:+.3f}) "
                  f"box/ảnh {x['box_anh']:.2f} thao tác {x['thao_tac_anh']:.2f} ({x['dThao_tac']:+.2f}) vết mất {x['vet_mat']}")
    _w(RUNS / "ket_qua_v3.json", out)
    _w(HERE / "ket_qua_v3.json", {k: v for k, v in out.items() if k != "bo"} |
       {"bo": {b: {"tom": r["tom"], "ket": r["ket"], "luat": r["luat"]} for b, r in out["bo"].items()}})
    ve(out)
    ve_anh(out, cv2)


def ve(out):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    f, ax = plt.subplots(1, 3, figsize=(15, 4.6))
    bos = list(out["bo"])
    nhan_bo = {"l01": "L01 (GPT + RF)", "e2": "E2 (chỉ RF)"}
    for a, (chi, nhan) in zip(ax, (("F1", "F1 @IoU 0,3"), ("R_tam", "Recall theo tâm"), ("thao_tac_anh", "Thao tác người / ảnh"))):
        x = np.arange(len(bos))
        for k, (t, c) in enumerate((("B0", "#888888"), ("B0+T2-L1", "tab:blue"))):
            v = [out["bo"][b]["ket"][t][chi] for b in bos]
            a.bar(x + (k - 0.5) * 0.38, v, 0.38, color=c, label=t)
            for xi, vi in zip(x, v):
                a.text(xi + (k - 0.5) * 0.38, vi, f"{vi:.2f}", ha="center", va="bottom", fontsize=8)
        a.set_xticks(x)
        a.set_xticklabels([f"{nhan_bo[b]}\nluật: {out['bo'][b]['luat']}" for b in bos], fontsize=9)
        a.set_title(nhan)
        a.legend(fontsize=8)
    f.suptitle("EXP-079 v3 — T2-L1 (tương phản p95 < 0,33, đọc YAML) trên 2 bộ chưa dùng chọn ngưỡng", fontsize=12)
    f.tight_layout()
    (HERE / "figs").mkdir(exist_ok=True)
    f.savefig(HERE / "figs" / "v3_so_sanh.png", dpi=80)
    plt.close(f)


def ve_anh(out, cv2):
    """Mỗi bộ: tới 4 ảnh có box bị cờ — xanh lá = vết người · xám = box giữ · đỏ = box bị cờ (T2-L1)."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    hang = []
    for bo, r in out["bo"].items():
        ds, ref, crops, _, _ = nap_bo(bo)
        path = {a["ma"]: a["path"] for a in ds}
        mas = [m for m in dict.fromkeys(d["ma"] for d in r["box"] if d["co"])][:4]
        for m in mas:
            hang.append((bo, m, path[m], ref[m]["box"], [d for d in r["box"] if d["ma"] == m], crops.get(m)))
    if not hang:
        return
    f, ax = plt.subplots(1, len(hang), figsize=(2.6 * len(hang), 7.5))
    ax = np.atleast_1d(ax)
    for a, (bo, m, p, gt, bx, cr) in zip(ax, hang):
        im = cv2.cvtColor(cv2.imread(str(ROOT / "data/raw/linevue" / p)), cv2.COLOR_BGR2RGB)
        x0, x1 = (int(cr[0]), int(cr[2])) if cr else (0, im.shape[1])
        a.imshow(im[:, x0:x1])
        for b in gt:
            x, y, w, h = b["bbox"]
            a.add_patch(plt.Rectangle((x - x0, y), w, h, fill=False, ec="lime", lw=1.6))
        for d in bx:
            x, y, w, h = d["box"]
            a.add_patch(plt.Rectangle((x - x0, y), w, h, fill=False, ec="red" if d["co"] else "#cccccc", lw=1.2, ls="--" if d["co"] else "-"))
        nd, ns = sum(d["co"] and d["dung"] for d in bx), sum(d["co"] and not d["dung"] for d in bx)
        a.set_title(f"{bo.upper()} {m}\ncờ: {ns} sai · {nd} đúng", fontsize=8)
        a.axis("off")
    f.suptitle("xanh lá = vết người · xám = box B0 giữ · đỏ đứt = box bị cờ T2-L1", fontsize=10)
    f.tight_layout()
    f.savefig(HERE / "figs" / "v3_anh.png", dpi=80)
    plt.close(f)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--buoc", choices=["rf_e2", "cham"], required=True)
    a = ap.parse_args()
    rf_e2() if a.buoc == "rf_e2" else cham()
