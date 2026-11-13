"""ALN-EXP-102 v0.2 (QĐ 269) — W1 truy vết vết mất trong nháp Hạng 1 (B3 chỉ RF). CPU, 0 USD, không GPT, không chạy model.

    python scripts/run_exp.py ALN-EXP-102 -- python experiments/ALN-EXP-102_20261113_TRUY_VET_MAT_VET_B3/tv102.py

Phần thuần (bo_theo_buoc · phu_theo_buoc · truy_vet_vet) có test: tests/test_exp102_truy_vet.py — không đọc tệp.
Chuỗi box = EXP-046 g.truy_vet_anh(nms="iou", u2="iou", GPT rỗng) — đã kiểm khớp stage1_lo (tests/test_stage1_hang1.py).
(A) recall từng bước = score.match 1–1 (nhiều cặp trước, IoU sau) · (B) bước mất đầu tiên = vết không còn box nào IoU ≥ ngưỡng.
"""
import csv
import hashlib
import importlib.util
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
RUNS = ROOT / "runs" / "ALN-EXP-102"
FIG = HERE / "figs"
BUOC = ("tho", "gate", "nms", "top7", "u2", "dai_cap", "gop_dai")
TEN_BUOC = {"tho": "RF thô", "gate": "gate cả ảnh 0,3", "nms": "NMS IoU 0,5", "top7": "top-7", "u2": "U2 IoU", "dai_cap": "dải cáp 8 px",
            "gop_dai": "gộp vết dài"}
NHOM_DAI = ((0, 3, "< 3 sợi"), (3, 10, "3–10 sợi"), (10, 1e9, "≥ 10 sợi"))   # Claude đặt để báo theo cỡ (không phải luật)


# ============================================================ phần thuần
def _iou(a, b):
    ix = max(0.0, min(a[0] + a[2], b[0] + b[2]) - max(a[0], b[0]))
    iy = max(0.0, min(a[1] + a[3], b[1] + b[3]) - max(a[1], b[1]))
    u = a[2] * a[3] + b[2] * b[3] - ix * iy
    return ix * iy / u if u > 0 else 0.0


def bo_theo_buoc(tv):
    """Kết quả truy_vet_anh → {bước: {box_id: xywh}} theo cờ của từng box (không theo danh sách không ID).
    Bước gop_dai: box mới F{j} (cha = merge_parent_ids)."""
    rf = [r for r in tv["box"] if r["source"] == "rf"]
    xywh = {r["source_box_id"]: [r["raw_xyxy"][0], r["raw_xyxy"][1], r["raw_xyxy"][2] - r["raw_xyxy"][0], r["raw_xyxy"][3] - r["raw_xyxy"][1]]
            for r in rf}
    out = {"tho": {r["source_box_id"] for r in rf}}
    out["gate"] = {r["source_box_id"] for r in rf if r["drop_reason"] != "gate"}
    ly = {r["source_box_id"]: r["drop_reason"] for r in rf}
    out["nms"] = {k for k in out["gate"] if ly[k] not in ("nms_iou", "iom")}
    out["top7"] = {r["source_box_id"] for r in rf if r["after_gate_topk"]}
    out["u2"] = {r["source_box_id"] for r in rf if r["after_u2"]}
    out["dai_cap"] = {r["source_box_id"] for r in rf if r["after_mask"]}
    res = {s: {k: xywh[k] for k in out[s]} for s in BUOC[:-1]}
    res["gop_dai"] = {f["id"]: list(f["final_xywh"]) for f in tv["final"]}
    return res


def phu_theo_buoc(bb, refs, thr):
    """(B) {vết: {bước: [box_id có IoU ≥ thr]}} — 'còn phủ' không ghép 1–1."""
    return {r["id"]: {s: sorted(k for k, b in bb[s].items() if _iou(b, r["box"]) >= thr - 1e-9) for s in BUOC} for r in refs}


def truy_vet_vet(tv, bb, refs, thr):
    """→ {vết: {buoc_mat_dau_tien, phu_lai_sau_gop, box_bi_loai, ly_do, box_thang, iou_box_thang}}.
    buoc_mat_dau_tien = bước đầu tiên không còn box phủ (None = còn phủ tới cuối · 'tho' = RF thô không có box phủ).
    Mất ở bước s: box phủ ở bước trước bị loại ở s → ghi box IoU cao nhất trong số đó + lý do + box thắng (NMS / U2)."""
    rec = {r["source_box_id"]: r for r in tv["box"]}
    phu = phu_theo_buoc(bb, refs, thr)
    out = {}
    for r in refs:
        p = phu[r["id"]]
        mat = next((s for s in BUOC if not p[s]), None)
        o = {"buoc_mat_dau_tien": mat, "phu_lai_sau_gop": False, "box_bi_loai": None, "ly_do": None, "box_thang": None, "iou_box_thang": None,
             "phu": {s: len(p[s]) for s in BUOC}}
        if mat is not None and mat != "tho":
            truoc = BUOC[BUOC.index(mat) - 1]
            ung = sorted(p[truoc], key=lambda k: -_iou(bb[truoc][k], r["box"]))
            k = ung[0]
            o["box_bi_loai"] = k
            if mat == "gop_dai":
                o["ly_do"] = "gop_dai_lam_hong"                    # box con bị gộp vào box mới không còn IoU ≥ thr
                o["box_thang"] = rec[k]["after_long_merge"] if k in rec else None
                if o["box_thang"] in bb["gop_dai"]:
                    o["iou_box_thang"] = round(_iou(bb["gop_dai"][o["box_thang"]], r["box"]), 4)
            else:
                o["ly_do"] = rec[k]["drop_reason"]
                o["box_thang"] = rec[k]["matched_source_box"]
                if o["box_thang"] in rec:
                    xy = rec[o["box_thang"]]["raw_xyxy"]
                    o["iou_box_thang"] = round(_iou([xy[0], xy[1], xy[2] - xy[0], xy[3] - xy[1]], r["box"]), 4)
        if not p["dai_cap"] and p["gop_dai"]:
            o["phu_lai_sau_gop"] = True                            # gộp tạo box mới phủ lại vết
        out[r["id"]] = o
    return out


def kiem_bat_bien(tv):
    """Lỗi bất biến (rỗng = đúng): box bị loại phải có lý do · NMS / U2 phải có box thắng · box gộp truy được box con · số box không tăng trừ gộp."""
    loi = []
    for r in tv["box"]:
        if r["source"] != "rf":
            continue
        giu_cuoi = r["after_mask"] is True
        if not giu_cuoi and not r["drop_reason"]:
            loi.append(f"{r['source_box_id']}: bị loại không lý do")
        if r["drop_reason"] in ("nms_iou", "iom", "u2_iou_trung") and not r["matched_source_box"]:
            loi.append(f"{r['source_box_id']}: {r['drop_reason']} không box thắng")
    con = {r["source_box_id"] for r in tv["box"] if r["after_mask"] is True}
    for f in tv["final"]:
        if not f["merge_parent_ids"] or not set(f["merge_parent_ids"]) <= con:
            loi.append(f"{f['id']}: không truy được box con")
    n = [len(tv["buoc"][s]) for s in ("gate", "iom", "iom_topk", "u2", "mask")]
    if any(b > a for a, b in zip(n, n[1:])):
        loi.append(f"số box tăng qua các bước {n}")
    return loi


# ============================================================ phần nạp + chạy
def _nap(p, ten):
    sp = importlib.util.spec_from_file_location(ten, p)
    m = importlib.util.module_from_spec(sp)
    sys.path.insert(0, str(Path(p).parent))
    sp.loader.exec_module(m)
    return m


def _sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def _w(p, o):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(o, ensure_ascii=False, indent=1), encoding="utf-8")


def _match(boxes, refs, thr, score):
    if not boxes or not refs:
        return set()
    mt = score.match([score.Pred(k, "a", "x", tuple(b)) for k, b in sorted(boxes.items())],
                     [score.GoldBox(r["id"], "a", "x", tuple(r["box"])) for r in refs], iou=thr, by_class=False)
    return {g for _, g, _ in mt.pairs}


def main():
    import cv2
    from PIL import Image
    X82 = _nap(next((ROOT / "experiments").glob("ALN-EXP-082_*/gop_moi.py")), "x082")
    G6 = X82._mod("ALN-EXP-046_*/g.py", "g046")
    from autoline import score
    from autoline import tim_vung as tv_
    cf, cf_sha = G6._cau_hinh()
    assert cf["rf"]["nms"] == "iou" and cf["gop"]["luat"] == "u2_iou" and cf["gpt"]["bat"] is False, "stage1_nhap.yaml không phải Hạng 1"
    bang = G6._bang_soi(cf)
    rcf = {"gate": cf["rf"]["gate"], "iom": cf["rf"]["iom"], "top_k": cf["rf"]["top_k"]}
    k92 = json.loads(next((ROOT / "experiments").glob("ALN-EXP-092_*/ket_qua.json")).read_text(encoding="utf-8"))
    run = {"cau_hinh": "configs/stage1_nhap.yaml", "cau_hinh_sha": cf_sha, "rcf": rcf, "khe_soi": cf["gop_vet_dai"]["khe_soi"],
           "code_sha": {p: _sha(ROOT / p) for p in ("src/autoline/score.py", "src/autoline/tim_vung.py",
                                                   str(next((ROOT / "experiments").glob("ALN-EXP-046_*/g.py")).relative_to(ROOT)),
                                                   str((HERE / "tv102.py").relative_to(ROOT)))},
           "tap": {}}
    ket, dong_vet, dong_box, loi_bb = {}, [], [], []
    for tap in ("pilot", "q4"):
        anh, refs, bd, G, raw, mdir, seeds, no = G6.nap_tap(tap)
        masks = {a["ma"]: G6._mask_gian(mdir / f"{a['ma']}.png", cf["loc_dai_cap_k_px"]) for a in anh}
        khe = {a["ma"]: G6._khe(a, cf, bang, mdir)[0] for a in anh}
        dt = {}
        for m, mk in masks.items():
            dt[m] = None if mk is None else cv2.distanceTransform((~mk).astype(np.uint8), cv2.DIST_L2, 5)
        run["tap"][tap] = {"anh": len(anh), "vet": sum(len(refs[a["ma"]]) for a in anh), "video": len({a["video"] for a in anh}),
                           "seeds": list(seeds), "mask_sha": {a["ma"]: _sha(mdir / f"{a['ma']}.png") for a in anh if (mdir / f"{a['ma']}.png").exists()}}
        theo_seed = []
        for s in seeds:
            R = raw(s)
            run["tap"][tap].setdefault("rf_tong_box", {})[str(s)] = sum(len(R.get(a["ma"], [])) for a in anh)
            A = {thr: Counter() for thr in (0.3, 0.5)}
            mat = {thr: Counter() for thr in (0.3, 0.5)}
            ly = Counter()
            k3 = Counter()
            for a in anh:
                m = a["ma"]
                soi = (khe[m] / cf["gop_vet_dai"]["khe_soi"]) if khe[m] else None
                rf = [{"id": f"R{i}", "box": list(b["box"]), "score": b["score"]} for i, b in enumerate(R.get(m, []))]
                t = G6.truy_vet_anh([], rf, rcf, mask=masks[m], khe_px=khe[m], nms="iou", u2="iou")
                loi_bb += [f"{tap} s{s} {m}: {e}" for e in kiem_bat_bien(t)]
                bb = bo_theo_buoc(t)
                for st, ten in (("gate", "gate"), ("nms", "iom"), ("top7", "iom_topk"), ("u2", "u2"), ("dai_cap", "mask"), ("gop_dai", "gop_dai")):
                    assert len(bb[st]) == len(t["buoc"][ten]), (tap, s, m, st)
                # số chính để đối chiếu RPT-039 / EXP-092 (cùng hàm chấm EXP-082)
                c3, _ = X82.cham([b for b in bb["gop_dai"].values()], refs[m], bd[m], no, score, tv_, 0.3)
                k3 += c3
                diem = {r["id"]: r["score"] for r in rf}
                tv05 = truy_vet_vet(t, bb, refs[m], 0.5)
                for thr in (0.3, 0.5):
                    for st in BUOC:
                        A[thr][st] += len(_match(bb[st], refs[m], thr, score))
                    tvv = truy_vet_vet(t, bb, refs[m], thr)
                    for r in refs[m]:
                        o = tvv[r["id"]]
                        mat[thr][o["buoc_mat_dau_tien"] or "con"] += 1
                        if thr == 0.3:
                            x, y, w, h = r["box"]
                            dai = (max(w, h) / soi) if soi else None
                            ung = [(k, b) for k, b in bb["tho"].items()]
                            tot = max(ung, key=lambda kb: _iou(kb[1], r["box"]), default=None)
                            cx, cy = x + w / 2, y + h / 2
                            kc = min((np.hypot(b[0] + b[2] / 2 - cx, b[1] + b[3] / 2 - cy) for _, b in ung), default=None)
                            loai = None
                            if o["buoc_mat_dau_tien"] == "tho":
                                loai = "gan_iou_thap" if any(tv_.tam_trong(b, r["box"], *no) for _, b in ung) else "khong_gan"
                                ly["tho_" + loai] += 1
                            elif o["buoc_mat_dau_tien"]:
                                ly[o["ly_do"]] += 1
                            dong_vet.append({"tap": tap, "seed": s, "anh": m, "video": a["video"], "vet_id": r["id"],
                                             "box_xywh": [round(v, 1) for v in r["box"]], "soi_px": round(soi, 1) if soi else None,
                                             "dai_soi": round(dai, 2) if dai else None, "rong_soi": round(min(w, h) / soi, 2) if soi else None,
                                             "so_box_tho": len(ung), "box_tho_tot": tot[0] if tot else None,
                                             "iou_tot": round(_iou(tot[1], r["box"]), 4) if tot else 0.0,
                                             "diem_rf_tot": diem.get(tot[0]) if tot else None,
                                             "kc_tam_soi": round(kc / soi, 2) if (kc is not None and soi) else None,
                                             **{f"phu_{st}": o["phu"][st] for st in BUOC},
                                             "buoc_mat_dau_tien": o["buoc_mat_dau_tien"] or "", "box_bi_loai": o["box_bi_loai"] or "",
                                             "ly_do": o["ly_do"] or "", "box_thang": o["box_thang"] or "", "iou_box_thang": o["iou_box_thang"],
                                             "phu_lai_sau_gop": o["phu_lai_sau_gop"], "loai_khong_phu": loai or "",
                                             "mat_05": tv05[r["id"]]["buoc_mat_dau_tien"] or "",
                                             "trang_thai": "ghep_vet" if not o["buoc_mat_dau_tien"] else "vet_can_xem", "cau_hinh_sha": cf_sha[:12]})
                # vòng đời box
                mk, d = masks[m], dt[m]
                for r in t["box"]:
                    xy = r["raw_xyxy"]
                    x0, y0, x1, y1 = [int(round(v)) for v in xy]
                    tl = kc = None
                    if mk is not None:
                        x0c, y0c, x1c, y1c = max(0, x0), max(0, y0), min(mk.shape[1], x1), min(mk.shape[0], y1)
                        tl = round(float(mk[y0c:y1c, x0c:x1c].mean()), 3) if x1c > x0c and y1c > y0c else 0.0
                        cy_, cx_ = int(round((xy[1] + xy[3]) / 2)), int(round((xy[0] + xy[2]) / 2))
                        if 0 <= cy_ < mk.shape[0] and 0 <= cx_ < mk.shape[1]:
                            kc = round(float(d[cy_, cx_]), 1)
                    dong_box.append({"tap": tap, "seed": s, "anh": m, "box_id": r["source_box_id"], "diem": r["raw_score"],
                                     "xyxy": [round(v, 1) for v in xy], "ly_do": r["drop_reason"] or "", "box_thang": r["matched_source_box"] or "",
                                     "gop_vao": r["after_long_merge"] or "", "ti_le_tren_cap_gian": tl, "kc_tam_toi_mask_px": kc,
                                     "ghep_vet_03": any(_iou([xy[0], xy[1], xy[2] - xy[0], xy[3] - xy[1]], g["box"]) >= 0.3 for g in refs[m]),
                                     "trang_thai": "ghep_vet" if any(_iou([xy[0], xy[1], xy[2] - xy[0], xy[3] - xy[1]], g["box"]) >= 0.3
                                                                     for g in refs[m]) else "can_xem"})
            vet = sum(len(refs[a["ma"]]) for a in anh)
            theo_seed.append({"seed": s, "vet": vet, "final_TP_cham082": k3["TP"], "final_R_cham082": round(k3["TP"] / vet, 4),
                              "A_recall": {str(thr): {st: A[thr][st] for st in BUOC} for thr in A},
                              "B_mat_dau_tien": {str(thr): dict(mat[thr]) for thr in mat}, "ly_do_03": dict(ly)})
            print(tap, "seed", s, "R cuối", theo_seed[-1]["final_R_cham082"], "| A@0,3", theo_seed[-1]["A_recall"]["0.3"],
                  "| B@0,3", theo_seed[-1]["B_mat_dau_tien"]["0.3"], flush=True)
        r_cu = k92[tap]["iou03"]["h_c_chi_RF"]["R"]
        r_moi = float(np.mean([x["final_R_cham082"] for x in theo_seed]))
        ket[tap] = {"theo_seed": theo_seed, "final_R_tb": round(r_moi, 4), "final_R_EXP092": r_cu, "chenh": round(r_moi - r_cu, 4),
                    "khop_001": abs(r_moi - r_cu) <= 0.01}
        print(tap, "đối chiếu EXP-092: mới", round(r_moi, 4), "cũ", r_cu, "khớp" if ket[tap]["khop_001"] else "LỆCH", flush=True)
    ket["loi_bat_bien"] = loi_bb
    _w(HERE / "ket_qua.json", ket)
    _w(HERE / "RUN_INFO_DU_LIEU.json", run)
    RUNS.mkdir(parents=True, exist_ok=True)
    for ten, dong in (("vet_mat.csv", dong_vet), ("box_lifecycle.csv", dong_box)):
        with open(HERE / ten, "w", encoding="utf-8-sig", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(dong[0]))
            w.writeheader()
            w.writerows(dong)
    print("lỗi bất biến:", len(loi_bb), loi_bb[:5])
    if not all(ket[t]["khop_001"] for t in ("pilot", "q4")):
        raise SystemExit("DỪNG: final recall lệch EXP-092 > 0,01 (README §3.6)")


if __name__ == "__main__":
    main()
