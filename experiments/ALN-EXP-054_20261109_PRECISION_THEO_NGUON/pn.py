"""ALN-EXP-054 (QĐ 205) — Source-aware Precision Improvement, OFFLINE CPU, 0 USD, không train, không gọi GPT (đọc box GPT đã lưu).

    python scripts/run_exp.py ALN-EXP-054 -- python experiments/ALN-EXP-054_20261109_PRECISION_THEO_NGUON/pn.py --buoc tat_ca

054A khoá + tái lập B0 (pilot OOF · Q4 · _09) + kiểm OOF theo video · 054B ngưỡng RF theo box trên OOF pilot (chọn theo luật khoá) ·
054C phân tích box theo nguồn GPT / RF + danh sách audit (không sửa nhãn) · 054D Q4 một lần + _09 theo điểm (cham_diem, không P / R IoU).
Phần thuần (chon_nguong_box · nguon_box · xep_loai) có test: tests/test_precision_nguon.py.
"""
import argparse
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
sys.path.insert(0, str(ROOT / "scripts"))
NGUONG = (0.05, 0.10, 0.15, 0.20, 0.25, 0.30, 0.40)
GIOI_HAN_R = 0.02
LO09 = ROOT / "runs" / "ALN-030" / "lo_N09"


# ============================================================ phần thuần
def chon_nguong_box(b0, ung_vien, gioi_han=GIOI_HAN_R):
    """Luật khoá QĐ 205: trong các ngưỡng có R tâm và R@0,3 không giảm quá gioi_han so B0 VÀ P@0,3 tăng → chọn thao tác / ảnh thấp nhất.
    b0 / ung_vien[t] = {P03, R03, R_tam, thao_tac_anh}. Không ngưỡng nào đạt → None."""
    ok = [t for t, m in ung_vien.items() if m["R_tam"] >= b0["R_tam"] - gioi_han - 1e-9 and m["R03"] >= b0["R03"] - gioi_han - 1e-9
          and m["P03"] > b0["P03"]]
    return min(ok, key=lambda t: (ung_vien[t]["thao_tac_anh"], t)) if ok else None


def nguon_box(parent_ids):
    return "gpt" if parent_ids and parent_ids[0].startswith("G") else "rf"


def xep_loai(dat_tieu_chi, ktc):
    """ĐẠT = đạt tiêu chí trung bình VÀ KTC chênh thao tác < 0 ở mọi seed; CHƯA ĐỦ = đạt trung bình nhưng KTC chứa 0; KHÔNG ĐẠT = không đạt."""
    if not dat_tieu_chi:
        return "KHÔNG ĐẠT"
    return "ĐẠT" if all(k[1] is not None and k[1] < 0 for k in ktc) else "CHƯA ĐỦ BẰNG CHỨNG"


# ============================================================ chạy
def _mod(glob, ten):
    sp = importlib.util.spec_from_file_location(ten, next((ROOT / "experiments").glob(glob)))
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


def _sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def _pipe(G6, G, R, masks, khe, ma, rcf, nguong=None, dung_gpt=True, giu_t=False):
    out = {}
    for m in ma:
        gp = [{"id": f"G{i}", "box": list(b)} for i, b in enumerate(G.get(m, []))] if dung_gpt else []
        rf = [{"id": f"R{i}", "box": list(b["box"]), "score": b["score"]} for i, b in enumerate(R.get(m, []))]
        if nguong is not None:
            rf = [b for b in rf if b["score"] >= nguong]
        t = G6.truy_vet_anh(gp, rf, rcf, mask=masks[m], khe_px=khe[m])
        out[m] = t if giu_t else [tuple(x["final_xywh"]) for x in t["final"]]
    return out


def _dem(G6, T, ds, rf_, U, no):
    """TP / FP / FN theo IoU 0,3 (ghép 1–1) + vết theo tâm, cộng toàn tập."""
    tp = fp = fn = tam = 0
    for a in ds:
        _, rr, _, _ = T.E1._anh_lv(a, rf_, None)
        rr = [{"id": r["id"], "box": list(r["box"])} for r in rr]
        b = G6.bieu_dien(U[a["ma"]], rr, no)
        tp += len(b["iou"])
        fn += len(rr) - len(b["iou"])
        fp += len(U[a["ma"]]) - len(b["cap_iou"])
        tam += len(b["tam"])
    return {"TP": tp, "FP": fp, "FN": fn, "vet_tam": tam}


def _bang(G6, T, gv, ds, rf_, crops, U, no):
    d = gv.danh_gia(T, ds, rf_, crops, U)
    return {**{k: d[k] for k in ("P03", "R03", "F03", "P05", "R05", "R_tam", "box_anh", "thao_tac_anh", "xoa_anh", "ve_them_anh")}, **_dem(G6, T, ds, rf_, U, no)}


def _ktc(G6, T, gv, ds, rf_, U1, U0, vid):
    dv = defaultdict(lambda: [0.0, 0])
    for a in ds:
        m = a["ma"]
        dv[vid[m]][0] += gv.thao_tac(T, [a], rf_, {m: U1[m]})["thao_tac_anh"] - gv.thao_tac(T, [a], rf_, {m: U0[m]})["thao_tac_anh"]
        dv[vid[m]][1] += 1
    return G6._bootstrap_video({k: tuple(v) for k, v in dv.items()})


def _tb(L):
    return {k: round(float(np.mean([r[k] for r in L if r.get(k) is not None])), 4) for k in L[0] if k != "seed"}


def buoc_tat_ca():
    G6 = _mod("ALN-EXP-046_*/g.py", "g046")
    cf, cf_sha = G6._cau_hinh()
    T, gv = G6._tp()
    bang = G6._bang_soi(cf)
    them = G6._them_audit()
    rcf = {"gate": cf["rf"]["gate"], "iom": cf["rf"]["iom"], "top_k": cf["rf"]["top_k"]}
    ket = {"cau_hinh_sha": cf_sha, "cau_hinh_rf": rcf, "nguong_quet": NGUONG}

    # ---------------- 054A + 054B: pilot OOF (nạp TRƯỚC Q4 — T._va_e1_q4 đổi E1.CFG)
    anh, refs, bd, G, raw_f, mdir, seeds, no = G6.nap_tap("pilot")
    ds, ref, crops, _, _ = T.nap_pilot()
    thuoc = {"cu": ref, "cu_audit": G6.thuoc_audit(ref, them.get("pilot", {}))}
    masks = {a["ma"]: G6._mask_gian(mdir / f"{a['ma']}.png", cf["loc_dai_cap_k_px"]) for a in anh}
    khe = {a["ma"]: G6._khe(a, cf, bang, mdir)[0] for a in anh}
    vid = {a["ma"]: a["video"] for a in anh}
    ma = [a["ma"] for a in anh]
    # kiểm OOF theo video: mỗi seed, mỗi video chỉ ở MỘT fold; mỗi ảnh có dự đoán đúng 1 lần
    oof = {}
    for s in seeds:
        fold_video, anh_dem = defaultdict(set), Counter()
        for f in (1, 2, 3, 4, 5):
            p = (ROOT / "runs/ALN-EXP-022/preds" / f"hydro1_f{f}_last.json") if s == 0 and f <= 3 else (ROOT / "runs/ALN-EXP-026/preds" / f"hydro1_s{s}_f{f}_last.json")
            for m_ in json.loads(p.read_text(encoding="utf-8")):
                if m_ in vid:
                    fold_video[vid[m_]].add(f)
                    anh_dem[m_] += 1
        oof[s] = {"video_nhieu_fold": sorted(v for v, fs in fold_video.items() if len(fs) > 1), "anh_khong_1_lan": sorted(m_ for m_ in ma if anh_dem[m_] != 1),
                  "so_video": len(fold_video)}
    ket["054A_oof"] = {"hop_le": all(not v["video_nhieu_fold"] and not v["anh_khong_1_lan"] for v in oof.values()), "theo_seed": oof}
    quet = {tt: defaultdict(list) for tt in thuoc}
    U_by = {}
    for s in seeds:
        R = raw_f(s)
        U_by[(s, None)] = _pipe(G6, G, R, masks, khe, ma, rcf)
        for t in NGUONG:
            U_by[(s, t)] = _pipe(G6, G, R, masks, khe, ma, rcf, nguong=t)
        for tt, rf_ in thuoc.items():
            for t in (None,) + NGUONG:
                quet[tt]["B0" if t is None else f"box={t}"].append({"seed": s, **_bang(G6, T, gv, ds, rf_, crops, U_by[(s, t)], no)})
    tom_p = {tt: {k: _tb(L) for k, L in q.items()} for tt, q in quet.items()}
    t_chon = chon_nguong_box(tom_p["cu"]["B0"], {t: tom_p["cu"][f"box={t}"] for t in NGUONG})
    ktc_p = [_ktc(G6, T, gv, ds, ref, U_by[(s, t_chon)], U_by[(s, None)], vid)[1] for s in seeds] if t_chon is not None else []
    ket["054B_pilot"] = {"tom": tom_p, "nguong_chon": t_chon, "ktc_thao_tac_vs_B0_theo_seed": ktc_p,
                         "xep_loai": xep_loai(t_chon is not None, ktc_p) if t_chon is not None else "KHÔNG ĐẠT (không ngưỡng nào qua luật)",
                         "chi_tiet": {tt: dict(q) for tt, q in quet.items()}}

    # ---------------- 054C: nguồn box ở B0 (pilot OOF) + danh sách audit
    nguon = defaultdict(lambda: Counter())
    audit = []
    for s in seeds:
        R = raw_f(s)
        tt_ = _pipe(G6, G, R, masks, khe, ma, rcf, giu_t=True)
        for a in ds:
            m = a["ma"]
            _, rr, _, _ = T.E1._anh_lv(a, thuoc["cu_audit"], None)
            rr = [{"id": r["id"], "box": list(r["box"])} for r in rr]
            fin = tt_[m]["final"]
            bx = [tuple(x["final_xywh"]) for x in fin]
            b = G6.bieu_dien(bx, rr, no)
            thu_tu = sorted(range(len(bx)), key=lambda i: tuple(round(v, 6) for v in bx[i]))
            k_iou = {thu_tu[int(p[1:])] for p, _ in b["cap_iou"]}
            k_tam = {thu_tu[int(p[1:])] for p, _ in b["cap_tam"]}
            rf_raw = [x for x in R.get(m, []) if x["score"] >= 0.1]
            for i, x in enumerate(fin):
                src = nguon_box(x["merge_parent_ids"])
                ho_tro = any(G6._iou(list(bx[i]), r["box"]) >= 0.1 for r in rf_raw) if src == "gpt" else \
                    any(G6._iou(list(bx[i]), list(g)) >= 0.1 for g in G.get(m, []))
                nhom = f"{src}_{'co_ho_tro' if ho_tro else 'doc_quyen'}"
                kq = "trung_iou" if i in k_iou else ("trung_tam" if i in k_tam else "khong_trung")
                nguon[nhom][kq] += 1
                if kq == "khong_trung":
                    audit.append({"loai": f"FP_{nhom}", "seed": s, "ma": m, "video": vid[m], "box": [round(v, 1) for v in bx[i]]})
            # RF bị U2 loại nhưng trùng vết (thước + audit)
            for rc in (tt_[m]["box"].values() if isinstance(tt_[m]["box"], dict) else tt_[m]["box"]):
                if rc["source"] == "rf" and (rc.get("drop_reason") or "").startswith("u2"):
                    x1, y1, x2, y2 = rc["raw_xyxy"]
                    bb = [x1, y1, x2 - x1, y2 - y1]
                    if any(G6._iou(bb, r["box"]) >= 0.3 for r in rr):
                        audit.append({"loai": "RF_dung_bi_U2_loai", "seed": s, "ma": m, "video": vid[m], "box": [round(v, 1) for v in bb],
                                      "ly_do": rc["drop_reason"]})
    b12 = json.loads((ROOT / "experiments/ALN-EXP-053_20261109_CHAN_DOAN_GATE_12BOX/ket_qua_box12.json").read_text(encoding="utf-8"))
    audit += [{"loai": "box_may_lech_quy_uoc_053", "ma": x["ma"], "box": x["box"], "ngoai": x["ngoai"]} for x in b12["box_may"] if x["nhom"] == "can_xem"]
    ket["054C_nguon_B0_pilot"] = {k: dict(v) for k, v in nguon.items()}
    ket["054C_audit_dem"] = dict(Counter(x["loai"] for x in audit))
    (HERE / "danh_sach_audit.json").write_text(json.dumps({"loai": "ALN-EXP-054C — danh sách cần xem (KHÔNG sửa nhãn, không giao Andy)", "muc": audit},
                                                          ensure_ascii=False, indent=1), encoding="utf-8")

    # ---------------- 054D: Q4 một lần (p23, 3 seed) — chỉ khi có ngưỡng chọn
    if t_chon is not None:
        anh_q, refs_q, bd_q, G_q, raw_q, mdir_q, seeds_q, no_q = G6.nap_tap("q4")
        ds_q, ref_q = T.nap_q4()
        crops_q = {r["ma"]: r["crop_xyxy"] for r in T._r(T.Q4 / "dai_cap" / "dai_cap.json")["anh"]}
        masks_q = {a["ma"]: G6._mask_gian(mdir_q / f"{a['ma']}.png", cf["loc_dai_cap_k_px"]) for a in anh_q}
        khe_q = {a["ma"]: G6._khe(a, cf, bang, mdir_q)[0] for a in anh_q}
        vid_q = {a["ma"]: a["video"] for a in anh_q}
        ma_q = [a["ma"] for a in anh_q]
        qq = {tt: defaultdict(list) for tt in ("cu", "cu_audit")}
        ktc_q = {tt: [] for tt in qq}
        for s in seeds_q:
            R = raw_q(s)
            U0 = _pipe(G6, G_q, R, masks_q, khe_q, ma_q, rcf)
            U1 = _pipe(G6, G_q, R, masks_q, khe_q, ma_q, rcf, nguong=t_chon)
            for tt, rf_ in (("cu", ref_q), ("cu_audit", G6.thuoc_audit(ref_q, them.get("q4", {})))):
                qq[tt]["B0"].append({"seed": s, **_bang(G6, T, gv, ds_q, rf_, crops_q, U0, no_q)})
                qq[tt][f"box={t_chon}"].append({"seed": s, **_bang(G6, T, gv, ds_q, rf_, crops_q, U1, no_q)})
                ktc_q[tt].append(_ktc(G6, T, gv, ds_q, rf_, U1, U0, vid_q))
        ket["054D_q4"] = {"luu_y": "Q4 đã bị xem ở EXP-053 → xác nhận định hướng, không độc lập", "tom": {tt: {k: _tb(L) for k, L in q.items()} for tt, q in qq.items()},
                          "chenh_thao_tac_ktc": {tt: [[x[0], x[1]] for x in v] for tt, v in ktc_q.items()}}
        # ---------------- _09 theo điểm (cham_diem khoá — trúng = điểm lỗi trong ≥ 1 box; thừa = box không chứa điểm nào)
        from autoline.split import linevue as LV
        SL = importlib.util.spec_from_file_location("s1lo", ROOT / "scripts" / "stage1_lo.py")
        S1 = importlib.util.module_from_spec(SL)
        SL.loader.exec_module(S1)
        S0 = S1._s0()
        lo_ = json.loads((LO09 / "danh_sach.json").read_text(encoding="utf-8"))
        ds9 = [{"ma": a["ma"], "path": a["path"], "sha256": a["sha256"], "video": a["run"]} for a in lo_["anh"]]
        ref9 = {a["ma"]: {"box": [], "bat_dinh": []} for a in ds9}
        S1._va_e1(S0, LO09, ds9, ref9)                                   # chỉ vá cấu hình E1 về lô N09 — KHÔNG gọi GPT
        rs = {}
        for x in (LO09 / "goi_gpt_v23.jsonl").read_text(encoding="utf-8").splitlines():
            if x.strip():
                r = json.loads(x)
                if r["key"] not in rs or not r.get("error"):
                    rs[r["key"]] = r
        dc = {r["ma"]: r for r in json.loads((LO09 / "dai_cap" / "dai_cap.json").read_text(encoding="utf-8"))["anh"]}
        co = [a for a in ds9 if dc[a["ma"]].get("crop_xyxy")]
        G9 = {a["ma"]: [tuple(b) for _, b in S0.E1._anh_lv(a, ref9, rs.get(f"lv|{a['ma']}|x1|0"))[0]] for a in co}
        R9 = json.loads((LO09 / "preds_rf.json").read_text(encoding="utf-8"))["anh"]
        mdir9 = LO09 / "dai_cap" / "mask"
        masks9 = {a["ma"]: G6._mask_gian(mdir9 / f"{a['ma']}.png", cf["loc_dai_cap_k_px"]) for a in co}
        khe9 = {a["ma"]: G6._khe({**a, "path": a["path"]}, cf, bang, mdir9)[0] for a in co}
        cham = json.loads((ROOT / "projects/autoline/split/linevue/cham_diem_09_v1.json").read_text(encoding="utf-8"))
        diem = {x["path"]: x["diem"] for x in (cham["anh"].values() if isinstance(cham["anh"], dict) else cham["anh"])}
        LV.ghi_so_doc(ROOT / "projects/autoline/split/linevue/so_doc_09.jsonl", "nghiem_thu_09",
                      f"ALN-EXP-054D QĐ 205: chấm theo điểm B0 vs ngưỡng box {t_chon} (offline, dự đoán đã lưu, không gọi GPT)")
        k9 = {}
        for ten, nb in (("B0", None), (f"box={t_chon}", t_chon)):
            U = _pipe(G6, G9, R9, masks9, khe9, [a["ma"] for a in co], rcf, nguong=nb)
            tong = Counter()
            for a in ds9:
                bx = [[b[0], b[1], b[0] + b[2], b[1] + b[3]] for b in U.get(a["ma"], [])]
                tong.update(LV.cham_diem(diem[a["path"]], bx))
            k9[ten] = dict(tong)
        ket["054D_09_theo_diem"] = {"luu_y": "đánh giá theo ĐIỂM (cham_diem khoá) — không phải P / R IoU; seed 0 (preds_rf lượt QĐ 156)",
                                     "goc_QD156": {"trung": 17, "diem_loi": 23, "box": 65, "thua": 46}, "ket_qua": k9}
    (HERE / "ket_qua.json").write_text(json.dumps(ket, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({k: v for k, v in ket.items() if k not in ("054B_pilot",)} | {"054B": {k: ket["054B_pilot"][k] for k in ("nguong_chon", "ktc_thao_tac_vs_B0_theo_seed", "xep_loai")},
                      "054B_tom_cu": ket["054B_pilot"]["tom"]["cu"]}, ensure_ascii=False, indent=1, default=str))


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--buoc", required=True, choices=("tat_ca",))
    ap.parse_args(argv)
    buoc_tat_ca()


if __name__ == "__main__":
    main()
