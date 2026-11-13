"""ALN-EXP-109 v0.1 (QĐ 274) — sửa luật gộp vết dài (QĐ 164). CPU, 0 USD, không GPT, không train RF.

    python scripts/run_exp.py ALN-EXP-109 -- python experiments/ALN-EXP-109_20261113_SUA_LUAT_GOP_VET_DAI/gd109.py

Phần thuần (gop · các biến thể V0–V6) có test: tests/test_exp109.py. Box xyxy, cáp dọc (trục = y).
Chuỗi: gate 0,3 theo RF → NMS IoU 0,5 + top-k theo điểm xếp hạng (EXP-046 truy_vet_anh, không gộp) → dải cáp 8 px → GỘP (biến thể) → chấm.
V0 = `be_rong_soi.gop_vet_dai` (đúng chuỗi Hạng 1). Điểm A = logistic nhóm A của EXP-106 (`xh106.cham_diem(..., "LA")`).
"""
import importlib.util
import json
import sys
from collections import Counter
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
from autoline import be_rong_soi as BR  # noqa: E402

BIEN_THE = ("V0", "V1", "V2a", "V2b", "V3a", "V3b", "V4", "V5", "V6")
BIEN_THE_CHINH = ("V0", "V1", "V2a", "V2b", "V3a", "V3b", "V4", "V5", "V6")
BO = ("X0", "LA")
KS = (7, 10)
NHOM_DAI = ((0, 3, "< 3 sợi"), (3, 10, "3–10 sợi"), (10, 1e9, "≥ 10 sợi"))


# ============================================================ phần thuần
def _chong_ngang(a, b):
    return min(a[2], b[2]) - max(a[0], b[0]) >= 0.5 * min(a[2] - a[0], b[2] - b[0])


def _khe(a, b):
    return max(b[1] - a[3], a[1] - b[3])


def _bao(a, b):
    return [min(a[0], b[0]), min(a[1], b[1]), max(a[2], b[2]), max(a[3], b[3])]


def _gop_lap(boxes, duoc, mot_luot=False):
    """Gộp lặp (như be_rong_soi.gop_vet_dai) với điều kiện duoc(a, b, na, nb) — na / nb = số box con. → [(xyxy, [chỉ số con])]."""
    bs = [(list(b), [i]) for i, b in enumerate(boxes)]
    if mot_luot:
        dung, out = set(), []
        thu_tu = sorted(range(len(bs)), key=lambda i: (bs[i][0][1], bs[i][0][0]))
        for i in thu_tu:
            if i in dung:
                continue
            j = next((j for j in thu_tu if j != i and j not in dung and duoc(bs[i][0], bs[j][0], 1, 1)), None)
            if j is None:
                out.append(bs[i])
                dung.add(i)
            else:
                out.append((_bao(bs[i][0], bs[j][0]), sorted(bs[i][1] + bs[j][1])))
                dung |= {i, j}
        return out
    doi = True
    while doi:
        doi = False
        for i in range(len(bs)):
            for j in range(i + 1, len(bs)):
                if duoc(bs[i][0], bs[j][0], len(bs[i][1]), len(bs[j][1])):
                    bs[i] = (_bao(bs[i][0], bs[j][0]), sorted(bs[i][1] + bs[j][1]))
                    del bs[j]
                    doi = True
                    break
            if doi:
                break
    return bs


def gop(boxes, bien_the, soi, khe_soi=0.5):
    """boxes xyxy → [(xyxy, [con])] theo biến thể. soi None (không đo được sợi) → không gộp (như Hạng 1)."""
    if soi is None or bien_the == "V1" or len(boxes) < 2:
        return [(list(b), [i]) for i, b in enumerate(boxes)]
    khe = khe_soi * soi
    co_ban = lambda a, b: _chong_ngang(a, b) and _khe(a, b) <= khe  # noqa: E731
    if bien_the == "V0":
        return _gop_lap(boxes, lambda a, b, na, nb: co_ban(a, b))
    if bien_the in ("V2a", "V2b"):
        L = (10 if bien_the == "V2a" else 20) * soi
        return _gop_lap(boxes, lambda a, b, na, nb: co_ban(a, b) and max(a[3], b[3]) - min(a[1], b[1]) <= L)
    if bien_the in ("V3a", "V3b"):
        n = 2 if bien_the == "V3a" else 3
        return _gop_lap(boxes, lambda a, b, na, nb: co_ban(a, b) and na + nb <= n)
    if bien_the in ("V4", "V6"):
        L = 20 * soi if bien_the == "V6" else float("inf")

        def manh(a, b, na, nb):
            if a[2] - a[0] > soi or b[2] - b[0] > soi:
                return False
            if abs((a[0] + a[2]) / 2 - (b[0] + b[2]) / 2) > 0.5 * soi:
                return False
            k = _khe(a, b)
            return 0 <= k <= khe and max(a[3], b[3]) - min(a[1], b[1]) <= L
        return _gop_lap(boxes, manh)
    if bien_the == "V5":
        return _gop_lap(boxes, lambda a, b, na, nb: co_ban(a, b), mot_luot=True)
    raise ValueError(bien_the)


# ============================================================ phần chạy
def _nap(p, ten):
    sp = importlib.util.spec_from_file_location(ten, p)
    m = importlib.util.module_from_spec(sp)
    sys.path.insert(0, str(Path(p).parent))
    sys.modules[ten] = m
    sp.loader.exec_module(m)
    return m


def chay_anh(G6, rf, diem, k, mask):
    """gate 0,3 theo RF → NMS + top-k theo điểm xếp hạng → dải cáp; KHÔNG gộp. → box xyxy."""
    if not rf or max(b["score"] for b in rf) < 0.3:
        return []
    rf2 = [{"id": b["id"], "box": list(b["box"]), "score": float(diem[b["id"]])} for b in rf]
    t = G6.truy_vet_anh([], rf2, {"gate": None, "iom": 0.5, "top_k": k}, mask=mask, khe_px=None, nms="iou", u2="iou")
    return [list(f["xyxy"]) for f in t["final"]]


def danh_gia(G6, X82, score, tv, D, diem_bo, cau_hinh, anh_chon, soi, cache):
    """→ {seed: {ảnh: Counter}} (+ TP theo nhóm dài vết · box dài > 20 sợi · box con)."""
    v, bo, k = cau_hinh
    out = {s: {} for s in D["seeds"]}
    for s in D["seeds"]:
        for m in anh_chon:
            key = (id(diem_bo), bo, k, s, m)
            if key not in cache:
                cache[key] = chay_anh(G6, D["rfs"][(s, m)], diem_bo[bo], k, D["masks"][m])
            g = gop(cache[key], v, soi[m])
            ub = [[b[0], b[1], b[2] - b[0], b[3] - b[1]] for b, _ in g]
            c, vk = X82.cham(ub, D["refs"][m], D["bd"][m], D["no"], score, tv, 0.3)
            c["box"] = len(ub)
            c["box_dai_20"] = sum((b[3] - b[1]) > 20 * soi[m] for b, _ in g) if soi[m] else 0
            c["box_con_max"] = max((len(x) for _, x in g), default=0)
            for r in D["refs"][m]:
                L = max(r["box"][2], r["box"][3]) / soi[m] if soi[m] else 0
                nh = next(n for lo, hi, n in NHOM_DAI if lo <= L < hi)
                c[f"vet_{nh}"] += 1
                c[f"tp_{nh}"] += r["id"] in vk
            out[s][m] = c
    return out


def chi_so(X8, per, anh_chon, seeds):
    d = X8.chi_so(per, anh_chon, seeds)
    L = [sum((per[s][a] for a in anh_chon), Counter()) for s in seeds]
    tb = lambda kk: float(np.mean([x.get(kk, 0) for x in L]))  # noqa: E731
    for lo, hi, n in NHOM_DAI:
        d[f"R_{n}"] = round(tb(f"tp_{n}") / max(tb(f"vet_{n}"), 1e-9), 4)
        d[f"vet_{n}"] = round(tb(f"vet_{n}"), 1)
    d["R_dai_ge3"] = round((tb("tp_3–10 sợi") + tb("tp_≥ 10 sợi")) / max(tb("vet_3–10 sợi") + tb("vet_≥ 10 sợi"), 1e-9), 4)
    d["ti_le_box_dai_20"] = round(tb("box_dai_20") / max(tb("box"), 1e-9), 4)
    return d


def ten(c):
    return f"{c[0]}_{c[1]}_k{c[2]}"


def main():
    X82 = _nap(next((ROOT / "experiments").glob("ALN-EXP-082_*/gop_moi.py")), "x082")
    G6 = X82._mod("ALN-EXP-046_*/g.py", "g046")
    X8 = _nap(next((ROOT / "experiments").glob("ALN-EXP-108_*/xh108.py")), "xh108")
    X6 = _nap(next((ROOT / "experiments").glob("ALN-EXP-106_*/xh106.py")), "xh106")
    from autoline import score
    from autoline import tim_vung as tv
    cf, cf_sha = G6._cau_hinh()
    assert cf["rf"]["nms"] == "iou" and cf["gpt"]["bat"] is False, "stage1_nhap.yaml không phải Hạng 1"
    bang = G6._bang_soi(cf)
    CH = [(v, b, k) for v in BIEN_THE for b in BO for k in KS]
    goc = ("V0", "X0", 7)
    out = {"cau_hinh_sha": cf_sha, "cau_hinh": [ten(c) for c in CH]}
    P = X6.nap_bo(G6, X8, tv, cf, bang, "pilot")
    H = P["hang"]
    soiP = {m: (k / cf["gop_vet_dai"]["khe_soi"] if k else None) for m, k in P["khe"].items()}
    vids = sorted({a["video"] for a in P["anh"]})
    anh_v = {v: [a["ma"] for a in P["anh"] if a["video"] == v] for v in vids}
    idx_v = {v: [i for i, r in enumerate(H) if r["video"] == v] for v in vids}
    tat = [a["ma"] for a in P["anh"]]
    oof = {"X0": {r["id"]: r["rf"] for r in H}, "LA": {}}
    for v in vids:
        oof["LA"].update(X6._cd(P, [i for u in vids if u != v for i in idx_v[u]], idx_v[v], "LA"))
    cache = {}
    per_oof = {ten(c): danh_gia(G6, X82, score, tv, P, oof, c, tat, soiP, cache) for c in CH}
    out["pilot_oof_mot_tang"] = {k: chi_so(X8, v, tat, P["seeds"]) for k, v in per_oof.items()}
    g0 = out["pilot_oof_mot_tang"][ten(goc)]
    print("kiểm gốc pilot R", g0["R"], "thao tác", g0["thao_tac_anh"], flush=True)
    assert abs(g0["R"] - 0.421) <= 0.01 and abs(g0["thao_tac_anh"] - 3.39) <= 0.02, "gốc lệch EXP-092 — dừng"
    luot, ngoai, ngoai_goc = [], {s: Counter() for s in P["seeds"]}, {s: Counter() for s in P["seeds"]}
    for v in vids:
        trv = [u for u in vids if u != v]
        trong = {"X0": oof["X0"], "LA": {}}
        for u in trv:
            trong["LA"].update(X6._cd(P, [i for w in trv if w != u for i in idx_v[w]], idx_v[u], "LA"))
        anh_tr = [m for u in trv for m in anh_v[u]]
        c_tr = {}
        bangv = {ten(c): chi_so(X8, danh_gia(G6, X82, score, tv, P, trong, c, anh_tr, soiP, c_tr), anh_tr, P["seeds"]) for c in CH}
        k = X8.chon(bangv, ten(goc))
        c = next(x for x in CH if ten(x) == k)
        per = danh_gia(G6, X82, score, tv, P, oof, c, anh_v[v], soiP, cache)
        for s in P["seeds"]:
            for m in anh_v[v]:
                ngoai[s] += per[s][m]
                ngoai_goc[s] += per_oof[ten(goc)][s][m]
        luot.append({"video_giu": v, "chon": k})
        print("lượt", v, "chọn", k, flush=True)
    out["lovo"] = {"luot": luot, "dem_chon": dict(Counter(x["chon"] for x in luot)),
                   "ngoai_mau_chon": chi_so(X8, {s: {"_": ngoai[s]} for s in P["seeds"]}, ["_"], P["seeds"]),
                   "ngoai_mau_goc": chi_so(X8, {s: {"_": ngoai_goc[s]} for s in P["seeds"]}, ["_"], P["seeds"])}
    n = len(tat)
    for kk in ("ngoai_mau_chon", "ngoai_mau_goc"):
        ct = ngoai if kk == "ngoai_mau_chon" else ngoai_goc
        tb = lambda x: float(np.mean([ct[s].get(x, 0) for s in P["seeds"]]))  # noqa: E731
        out["lovo"][kk]["box_anh"] = round(tb("box") / n, 2)
        out["lovo"][kk]["thao_tac_anh"] = round((tb("keo") + tb("xoa") + tb("ve_them")) / n, 3)
    k_vh = X8.chon({ten(c): out["pilot_oof_mot_tang"][ten(c)] for c in CH}, ten(goc))
    out["chon_van_hanh"] = k_vh
    print("ngoài mẫu: chọn", out["lovo"]["ngoai_mau_chon"], "| gốc", out["lovo"]["ngoai_mau_goc"], flush=True)
    # Q4 — chẩn đoán: A học trên cả pilot
    Q = X6.nap_bo(G6, X8, tv, cf, bang, "q4")
    soiQ = {m: (k / cf["gop_vet_dai"]["khe_soi"] if k else None) for m, k in Q["khe"].items()}
    PQ = {"hang": H + Q["hang"], "E": np.vstack([P["E"], Q["E"]])}
    dq = {"X0": {r["id"]: r["rf"] for r in Q["hang"]},
          "LA": X6._cd(PQ, list(range(len(H))), list(range(len(H), len(H) + len(Q["hang"]))), "LA")}
    tq = [a["ma"] for a in Q["anh"]]
    cq = {}
    out["q4"] = {ten(c): chi_so(X8, danh_gia(G6, X82, score, tv, Q, dq, c, tq, soiQ, cq), tq, Q["seeds"]) for c in CH}
    # nghiệm thu §4
    gm, mm = out["lovo"]["ngoai_mau_goc"], out["lovo"]["ngoai_mau_chon"]
    gq, mq = out["q4"][ten(goc)], out["q4"][k_vh]
    d1 = mm["R"] - gm["R"] >= 0.05 - 1e-9
    d2 = mm["thao_tac_anh"] - gm["thao_tac_anh"] <= 0.1 + 1e-9
    d3 = mm["R_dai_ge3"] >= gm["R_dai_ge3"] - 0.02 - 1e-9
    d4 = mq["R"] >= gq["R"] - 1e-9 and mq["thao_tac_anh"] - gq["thao_tac_anh"] <= 0.2 + 1e-9
    an_toan = mm["ti_le_box_dai_20"] <= 0.02 + 1e-9
    out["nghiem_thu"] = {"1_R_tang_005": d1, "2_thao_tac_le_01": d2, "3_vet_dai_khong_mat": d3, "4_Q4_cung_huong": d4, "an_toan_box_dai_20": an_toan}
    if d1 and d2 and d3 and d4:
        kl = "ĐẠT"
    elif d1 and mm["thao_tac_anh"] - gm["thao_tac_anh"] <= 0.8 + 1e-9:
        kl = "MỘT PHẦN"
    else:
        kl = "KHÔNG ĐẠT"
    out["ket_luan"] = kl
    print("Q4 gốc", gq, "| chọn", k_vh, mq, flush=True)
    print("nghiệm thu", out["nghiem_thu"], "KẾT LUẬN:", kl, flush=True)
    (HERE / "ket_qua.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
