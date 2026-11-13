"""ALN-EXP-104 v0.1 (QĐ 270) — W5: lưới gate × ngưỡng điểm box × top-k trên chuỗi Hạng 1 (B3 chỉ RF). CPU, 0 USD, không GPT, không chạy model.

    python scripts/run_exp.py ALN-EXP-104 -- python experiments/ALN-EXP-104_20261113_SUA_TOP7_GATE_HANG1/tv104.py

Phần thuần (loc_diem · chi_so · chon · lovo) có test: tests/test_exp104.py.
Chuỗi box = EXP-046 g.truy_vet_anh(nms="iou", u2="iou", GPT rỗng) — tổ hợp (0,3 · không · 7) = Hạng 1 (khớp EXP-092 / EXP-102).
Chấm = EXP-082 cham (IoU 0,3 chính + 0,5): thao tác / ảnh = kéo + xoá + vẽ thêm; trọng số w = 2 cho vẽ thêm.
"""
import importlib.util
import itertools
import json
import sys
from collections import Counter
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
GATE = (None, 0.1, 0.2, 0.3)
NGUONG = (None, 0.05, 0.1, 0.15, 0.2)
TOPK = (7, 10, 15, 20, None)
GOC = (0.3, None, 7)                     # Hạng 1 hiện hành
W_VE = 2.0
FP_THAT = 0.78                           # EXP-045: ≈ 22 % box bị xoá là vết thật chưa vẽ → cận dưới công xoá


def ten(c):
    return f"g{c[0] if c[0] is not None else 'khong'}_t{c[1] if c[1] is not None else 'khong'}_k{c[2] if c[2] is not None else 'khong'}"


LUOI = [c for c in itertools.product(GATE, NGUONG, TOPK)]


# ============================================================ phần thuần
def loc_diem(rf, thr):
    """Bỏ box điểm < thr (thr None = giữ hết). Không bỏ cả ảnh."""
    return list(rf) if thr is None else [b for b in rf if b["score"] >= thr]


def chi_so(per_img, anh_chon, seeds):
    """per_img = {seed: {ảnh: Counter}} → chỉ số trung bình seed trên các ảnh chọn (như EXP-092 chi_so)."""
    L = []
    for s in seeds:
        c = Counter()
        for a in anh_chon:
            c += per_img[s][a]
        L.append(c)
    tb = lambda k: float(np.mean([x.get(k, 0) for x in L]))  # noqa: E731
    n = max(len(anh_chon), 1)
    tp, fp, vet = tb("TP"), tb("keo") + tb("xoa"), tb("vet")
    P, R = tp / max(tp + fp, 1e-9), tp / max(vet, 1e-9)
    return {"TP": round(tp, 2), "FP": round(fp, 2), "vet": round(vet, 2), "P": round(P, 4), "R": round(R, 4),
            "F1": round(2 * P * R / max(P + R, 1e-9), 4), "box_anh": round(tb("box") / n, 2), "xoa_anh": round(tb("xoa") / n, 3),
            "ve_them_anh": round(tb("ve_them") / n, 3), "thao_tac_anh": round((tb("keo") + tb("xoa") + tb("ve_them")) / n, 3),
            "thao_tac_w_anh": round((tb("keo") + tb("xoa") + W_VE * tb("ve_them")) / n, 3),
            "thao_tac_fp78_anh": round((tb("keo") + FP_THAT * tb("xoa") + tb("ve_them")) / n, 3)}


def chon(bang, goc):
    """Luật §3.3: thao tác / ảnh thấp nhất trong tổ hợp có R ≥ R gốc; trong ± 0,05 thao tác → R cao hơn; còn bằng → tên (ổn định)."""
    r0 = bang[goc]["R"]
    hop = [k for k, v in bang.items() if v["R"] >= r0 - 1e-9]
    tmin = min(bang[k]["thao_tac_anh"] for k in hop)
    gan = [k for k in hop if bang[k]["thao_tac_anh"] <= tmin + 0.05]
    return sorted(gan, key=lambda k: (-bang[k]["R"], bang[k]["thao_tac_anh"], k))[0]


def lovo(res, video_of, seeds, goc):
    """Bỏ-1-video: res = {tổ hợp: {seed: {ảnh: Counter}}}. Mỗi video giữ lại: chọn trên ảnh video khác, chấm ảnh video giữ.
    → (danh sách lượt, Counter ngoài mẫu theo seed của tổ hợp được chọn, cùng cho gốc)."""
    vids = sorted(set(video_of.values()))
    luot, ngoai = [], {s: Counter() for s in seeds}
    ngoai_goc = {s: Counter() for s in seeds}
    for v in vids:
        tr = [a for a, x in video_of.items() if x != v]
        te = [a for a, x in video_of.items() if x == v]
        bang = {k: chi_so(res[k], tr, seeds) for k in res}
        k = chon(bang, goc)
        luot.append({"video_giu": v, "chon": k, "anh_giu": len(te)})
        for s in seeds:
            for a in te:
                ngoai[s] += res[k][s][a]
                ngoai_goc[s] += res[goc][s][a]
    return luot, ngoai, ngoai_goc


def _sua_n(d, n, ct, seeds):
    """Chỉ số tính trên Counter cộng dồn (ngoài mẫu) → sửa các số / ảnh theo n ảnh thật."""
    tb = lambda k: float(np.mean([ct[s].get(k, 0) for s in seeds]))  # noqa: E731
    d["box_anh"] = round(tb("box") / n, 2)
    d["xoa_anh"] = round(tb("xoa") / n, 3)
    d["ve_them_anh"] = round(tb("ve_them") / n, 3)
    d["thao_tac_anh"] = round((tb("keo") + tb("xoa") + tb("ve_them")) / n, 3)
    d["thao_tac_w_anh"] = round((tb("keo") + tb("xoa") + W_VE * tb("ve_them")) / n, 3)
    d["thao_tac_fp78_anh"] = round((tb("keo") + FP_THAT * tb("xoa") + tb("ve_them")) / n, 3)
    return d


def ket_luan(goc, moi, q4_goc, q4_moi):
    """§4 trên số pilot ngoài mẫu + Q4."""
    dr, dt = moi["R"] - goc["R"], moi["thao_tac_anh"] - goc["thao_tac_anh"]
    q_ok = q4_moi["R"] >= q4_goc["R"] - 1e-9 and q4_moi["thao_tac_anh"] - q4_goc["thao_tac_anh"] <= 0.2 + 1e-9
    if dr >= 0.05 - 1e-9 and dt <= 0.1 + 1e-9 and q_ok:
        return "ĐẠT"
    if dr >= 0.05 - 1e-9 and dt <= 0.8 + 1e-9:
        return "MỘT PHẦN"
    return "KHÔNG ĐẠT"


# ============================================================ phần chạy
def _nap(p, ten_):
    sp = importlib.util.spec_from_file_location(ten_, p)
    m = importlib.util.module_from_spec(sp)
    sys.path.insert(0, str(Path(p).parent))
    sp.loader.exec_module(m)
    return m


def chay_tap(G6, X82, score, tv, cf, bang, tap):
    anh, refs, bd, _G, raw, mdir, seeds, no = G6.nap_tap(tap)
    masks = {a["ma"]: G6._mask_gian(mdir / f"{a['ma']}.png", cf["loc_dai_cap_k_px"]) for a in anh}
    khe = {a["ma"]: G6._khe(a, cf, bang, mdir)[0] for a in anh}
    res3 = {ten(c): {s: {} for s in seeds} for c in LUOI}
    res5 = {ten(c): {s: {} for s in seeds} for c in LUOI}
    for s in seeds:
        R = raw(s)
        for a in anh:
            m = a["ma"]
            rf0 = [{"id": f"R{i}", "box": list(b["box"]), "score": b["score"]} for i, b in enumerate(R.get(m, []))]
            for c in LUOI:
                rf = loc_diem(rf0, c[1])
                t = G6.truy_vet_anh([], rf, {"gate": c[0], "iom": cf["rf"]["iom"], "top_k": c[2]}, mask=masks[m], khe_px=khe[m],
                                    nms="iou", u2="iou")
                ub = [f["final_xywh"] for f in t["final"]]
                k3, _ = X82.cham(ub, refs[m], bd[m], no, score, tv, 0.3)
                k3["box"] = len(ub)
                k5, _ = X82.cham(ub, refs[m], bd[m], no, score, tv, 0.5)
                k5["box"] = len(ub)
                res3[ten(c)][s][m] = k3
                res5[ten(c)][s][m] = k5
        print(tap, "seed", s, "xong", flush=True)
    return anh, seeds, res3, res5


def main():
    X82 = _nap(next((ROOT / "experiments").glob("ALN-EXP-082_*/gop_moi.py")), "x082")
    G6 = X82._mod("ALN-EXP-046_*/g.py", "g046")
    from autoline import score
    from autoline import tim_vung as tv
    cf, cf_sha = G6._cau_hinh()
    assert cf["rf"]["nms"] == "iou" and cf["gpt"]["bat"] is False, "stage1_nhap.yaml không phải Hạng 1"
    bang = G6._bang_soi(cf)
    goc = ten(GOC)
    out = {"cau_hinh_sha": cf_sha, "luoi": [ten(c) for c in LUOI], "goc": goc, "w_ve": W_VE, "fp_that": FP_THAT}
    # pilot — nạp trước Q4 (g.nap_tap)
    anh, seeds, r3, r5 = chay_tap(G6, X82, score, tv, cf, bang, "pilot")
    tat = [a["ma"] for a in anh]
    out["pilot_trong_mau"] = {"iou03": {k: chi_so(r3[k], tat, seeds) for k in r3}, "iou05": {k: chi_so(r5[k], tat, seeds) for k in r5}}
    g0 = out["pilot_trong_mau"]["iou03"][goc]
    print("kiểm gốc pilot: R", g0["R"], "thao tác", g0["thao_tac_anh"], "(EXP-092: 0,421 · 3,39)", flush=True)
    assert abs(g0["R"] - 0.421) <= 0.01 and abs(g0["thao_tac_anh"] - 3.39) <= 0.02, "gốc lệch EXP-092 — dừng"
    video_of = {a["ma"]: a["video"] for a in anh}
    luot, ngoai, ngoai_goc = lovo(r3, video_of, seeds, goc)
    n = len(anh)
    out["lovo"] = {"luot": luot, "dem_chon": dict(Counter(x["chon"] for x in luot)),
                   "ngoai_mau_chon": _sua_n(chi_so({s: {"_": ngoai[s]} for s in seeds}, ["_"], seeds), n, ngoai, seeds),
                   "ngoai_mau_goc": _sua_n(chi_so({s: {"_": ngoai_goc[s]} for s in seeds}, ["_"], seeds), n, ngoai_goc, seeds)}
    k_vh = chon(out["pilot_trong_mau"]["iou03"], goc)
    out["chon_van_hanh"] = k_vh
    print("chọn mỗi lượt:", out["lovo"]["dem_chon"], "| chọn trên cả pilot:", k_vh, flush=True)
    # Q4 — chẩn đoán một lần
    anh_q, seeds_q, q3, q5 = chay_tap(G6, X82, score, tv, cf, bang, "q4")
    tq = [a["ma"] for a in anh_q]
    out["q4"] = {"iou03": {k: chi_so(q3[k], tq, seeds_q) for k in q3}, "iou05": {k: chi_so(q5[k], tq, seeds_q) for k in q5}}
    out["ket_luan"] = ket_luan(out["lovo"]["ngoai_mau_goc"], out["lovo"]["ngoai_mau_chon"], out["q4"]["iou03"][goc], out["q4"]["iou03"][k_vh])
    print("ngoài mẫu pilot gốc", {k: out["lovo"]["ngoai_mau_goc"][k] for k in ("R", "P", "F1", "thao_tac_anh")},
          "| chọn", {k: out["lovo"]["ngoai_mau_chon"][k] for k in ("R", "P", "F1", "thao_tac_anh")}, flush=True)
    print("Q4 gốc", {k: out["q4"]["iou03"][goc][k] for k in ("R", "P", "F1", "thao_tac_anh")},
          "| chọn", {k: out["q4"]["iou03"][k_vh][k] for k in ("R", "P", "F1", "thao_tac_anh")}, flush=True)
    print("KẾT LUẬN:", out["ket_luan"], flush=True)
    (HERE / "ket_qua.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
