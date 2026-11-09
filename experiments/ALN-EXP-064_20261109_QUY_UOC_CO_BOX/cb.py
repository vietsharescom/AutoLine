"""ALN-EXP-064 (QĐ 211) — Đ8: vì sao máy đúng chỗ mà trượt IoU 0,3 + trần lợi ích khi khớp cỡ box (CPU, dự đoán đã lưu).

    python scripts/run_exp.py ALN-EXP-064 -- python experiments/ALN-EXP-064_20261109_QUY_UOC_CO_BOX/cb.py --buoc do

Phần A: phân loại vết lệch hình L1–L5 ở đầu ra B0. Phần B: T0 B0 · T1 oracle thay box người · T2 oracle gộp mảnh · T3 phóng box × k
(k chọn trên OOF pilot, Q4 chấm một lần). KHÔNG đổi vận hành. Phần thuần có test: tests/test_quy_uoc_co_box.py.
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
K_T3 = (1.25, 1.5, 2.0)
MDE = {"pilot": 0.28, "q4": 0.18}          # EXP-062 D2, 15 video
KEYS = ("P03", "R03", "P05", "R05", "R_tam", "box_anh", "thao_tac_anh", "keo_anh", "xoa_anh", "ve_them_anh")


# ============================================================ phần thuần
def iou(a, b):
    ix = max(0.0, min(a[0] + a[2], b[0] + b[2]) - max(a[0], b[0]))
    iy = max(0.0, min(a[1] + a[3], b[1] + b[3]) - max(a[1], b[1]))
    i = ix * iy
    u = a[2] * a[3] + b[2] * b[3] - i
    return i / u if u > 0 else 0.0


def bao(bs):
    x0, y0 = min(b[0] for b in bs), min(b[1] for b in bs)
    x1, y1 = max(b[0] + b[2] for b in bs), max(b[1] + b[3] for b in bs)
    return (x0, y0, x1 - x0, y1 - y0)


def ly_do(ref, khac, may_tam, soi, chua):
    """Một lý do cho vết lệch hình, thứ tự cố định (README §2.2). ref xywh; khac = box các vết người khác cùng ảnh;
    may_tam = box máy có tâm trong ref (≥ 1); soi = bề rộng sợi px (None nếu không đo được); chua(b, r) = tâm b trong r."""
    if len(may_tam) >= 2 and iou(bao(may_tam), ref) >= 0.3:
        return "L1"
    if sum(bool(chua(k, ref)) for k in khac) >= 2 or (soi and min(ref[2], ref[3]) >= 2 * soi):
        return "L2"
    b = max(may_tam, key=lambda x: iou(x, ref))
    if max(b[2], b[3]) < 0.5 * max(ref[2], ref[3]):
        return "L3"
    if min(b[2], b[3]) < 0.5 * min(ref[2], ref[3]):
        return "L4"
    return "L5"


def phong(b, k, W, H):
    """T3: phóng cạnh dài × k quanh tâm (giữ hướng trục), cắt trong ảnh W × H. Không dùng GT."""
    x, y, w, h = b
    cx, cy = x + w / 2, y + h / 2
    if w >= h:
        w = w * k
    else:
        h = h * k
    x0, y0 = max(0.0, cx - w / 2), max(0.0, cy - h / 2)
    x1, y1 = min(float(W), cx + w / 2), min(float(H), cy + h / 2)
    return (x0, y0, x1 - x0, y1 - y0)


def t1(U, refs, lech_ids, chua):
    """T1 oracle: với mỗi vết lệch hình, box máy chứa tâm có IoU cao nhất (chưa dùng) → thay bằng box người."""
    out, dung = [tuple(b) for b in U], set()
    for r in refs:
        if r["id"] not in lech_ids:
            continue
        ung = [i for i, b in enumerate(out) if i not in dung and chua(b, tuple(r["box"]))]
        if ung:
            i = max(ung, key=lambda i: iou(out[i], tuple(r["box"])))
            out[i] = tuple(r["box"])
            dung.add(i)
    return out


def t2(U, refs, l1_ids, chua):
    """T2 oracle nhóm: với mỗi vết L1, các box máy (chưa dùng) có tâm trong vết → thay bằng bao ngoài (một box)."""
    out, bo, dung = [tuple(b) for b in U], set(), set()
    for r in refs:
        if r["id"] not in l1_ids:
            continue
        idx = [i for i, b in enumerate(out) if i not in dung and i not in bo and chua(b, tuple(r["box"]))]
        if len(idx) >= 2:
            out[idx[0]] = bao([out[i] for i in idx])
            dung.add(idx[0])
            bo.update(idx[1:])
    return [b for i, b in enumerate(out) if i not in bo]


# ============================================================ nạp + đo
def _mod(glob, ten):
    sp = importlib.util.spec_from_file_location(ten, next((ROOT / "experiments").glob(glob)))
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


def buoc_do():
    from PIL import Image
    G6 = _mod("ALN-EXP-046_*/g.py", "g046")
    RS = _mod("ALN-EXP-062_*/rs.py", "rs062")
    from autoline import tim_vung as tv
    cf, cf_sha = G6._cau_hinh()
    T, gv = G6._tp()
    bang = G6._bang_soi(cf)
    khe_soi = cf["gop_vet_dai"]["khe_soi"]
    rcf = {"gate": cf["rf"]["gate"], "iom": cf["rf"]["iom"], "top_k": cf["rf"]["top_k"]}
    ket = {"cau_hinh_sha": cf_sha, "luu_y": "Chẩn đoán + trần; T1 / T2 dùng GT (oracle) — không phải cấu hình; k T3 chọn trên OOF pilot"}

    def chay(tap, k_chon=None):
        anh, refs, bd, G, raw_f, mdir, seeds, no = G6.nap_tap(tap)
        if tap == "pilot":
            ds, ref, crops, _, _ = T.nap_pilot()
        else:
            ds, ref = T.nap_q4()
            crops = {r["ma"]: r["crop_xyxy"] for r in T._r(T.Q4 / "dai_cap" / "dai_cap.json")["anh"]}
        chua = lambda b, r: tv.tam_trong(tuple(b), tuple(r), *no)  # noqa: E731
        masks = {a["ma"]: G6._mask_gian(mdir / f"{a['ma']}.png", cf["loc_dai_cap_k_px"]) for a in anh}
        khe = {a["ma"]: G6._khe(a, cf, bang, mdir)[0] for a in anh}
        vid = {a["ma"]: a["video"] for a in anh}
        co_anh = {a["ma"]: Image.open(ROOT / "data/raw/linevue" / a["path"]).size for a in anh}
        lop = RS._lop138(tap, refs)
        ds_co = [a for a in ds if refs[a["ma"]]]
        ds_trong = [a for a in ds if not refs[a["ma"]]]
        bien = ["T0", "T1", "T2"] + [f"T3@{k}" for k in (K_T3 if k_chon is None else (k_chon,))]
        bang_kq, per_anh, ly, ty_le, chi_tiet = defaultdict(list), defaultdict(dict), Counter(), defaultdict(list), []
        ly_lop = defaultdict(Counter)
        for s in seeds:
            R = raw_f(s)
            U0 = {}
            for a in anh:
                m = a["ma"]
                gp = [{"id": f"G{i}", "box": list(b)} for i, b in enumerate(G.get(m, []))]
                rf = [{"id": f"R{i}", "box": list(b["box"]), "score": b["score"]} for i, b in enumerate(R.get(m, []))]
                U0[m] = [tuple(x["final_xywh"]) for x in G6.truy_vet_anh(gp, rf, rcf, mask=masks[m], khe_px=khe[m], u2="iomin")["final"]]
            # Phần A — phân loại
            lech, l1 = {}, {}
            for a in anh:
                m = a["ma"]
                khop = set(G6.bieu_dien(U0[m], refs[m], no)["iou"])
                tt = RS.trang_thai_vet(U0[m], refs[m], khop, no)
                lech[m], l1[m] = set(), set()
                for r in refs[m]:
                    if tt[r["id"]]["trang_thai"] != "lech_hinh":
                        continue
                    lech[m].add(r["id"])
                    rb = tuple(r["box"])
                    mt = [b for b in U0[m] if chua(b, rb)]
                    soi = khe[m] / khe_soi if khe[m] else None
                    L = ly_do(rb, [tuple(q["box"]) for q in refs[m] if q["id"] != r["id"]], mt, soi, chua)
                    ly[L] += 1
                    ly_lop[lop[(m, r["id"])]][L] += 1
                    if L == "L1":
                        l1[m].add(r["id"])
                    b = max(mt, key=lambda x: iou(x, rb))
                    ty_le["dai"].append(max(b[2], b[3]) / max(rb[2], rb[3]))
                    ty_le["ngan"].append(min(b[2], b[3]) / min(rb[2], rb[3]))
                    chi_tiet.append({"seed": s, "ma": m, "vet": r["id"], "lop": lop[(m, r["id"])], "ly_do": L, "box_nguoi": rb,
                                     "box_may": b, "iou": round(iou(b, rb), 3), "so_box_may_chua_tam": len(mt)})
            # Phần B — biến đổi
            for ten in bien:
                if ten == "T0":
                    U = U0
                elif ten == "T1":
                    U = {m: t1(U0[m], refs[m], lech[m], chua) for m in U0}
                elif ten == "T2":
                    U = {m: t2(U0[m], refs[m], l1[m], chua) for m in U0}
                else:
                    k = float(ten.split("@")[1])
                    U = {m: [phong(b, k, *co_anh[m]) for b in U0[m]] for m in U0}
                d = gv.danh_gia(T, ds, ref, crops, U)
                row = {"seed": s, **{x: d[x] for x in KEYS}}
                if ds_co:
                    dc = gv.danh_gia(T, ds_co, ref, crops, U)
                    row.update({"P03_anh_co_vet": dc["P03"], "box_anh_co_vet": dc["box_anh"]})
                if ds_trong:
                    row["box_anh_trong"] = round(sum(len(U[a["ma"]]) for a in ds_trong) / len(ds_trong), 3)
                bang_kq[ten].append(row)
                per_anh[ten][s] = {a["ma"]: gv.thao_tac(T, [a], ref, {a["ma"]: U[a["ma"]]})["thao_tac_anh"] for a in ds}
        # Δ ghép cặp vs T0, cụm video
        delta = {}
        for ten in bien[1:]:
            row = []
            for s in seeds:
                dv = defaultdict(lambda: [0.0, 0])
                for m, v in per_anh[ten][s].items():
                    dv[vid[m]][0] += v - per_anh["T0"][s][m]
                    dv[vid[m]][1] += 1
                tb, ktc = G6._bootstrap_video({x: tuple(y) for x, y in dv.items()})
                row.append({"seed": s, "tb": tb, "ktc95_video": ktc})
            delta[ten] = row
        tom = {k: {x: round(float(np.mean([r[x] for r in L if r.get(x) is not None])), 4) for x in L[0] if x != "seed"} for k, L in bang_kq.items()}
        tong_lech = sum(ly.values())
        return {"so_anh": len(anh), "so_vet": sum(len(v) for v in refs.values()), "seeds": list(seeds),
                "anh_co_vet": len(ds_co), "anh_trong": len(ds_trong),
                "ly_do": {"tong_vet_x_seed": tong_lech, **{L: ly[L] for L in ("L1", "L2", "L3", "L4", "L5")},
                          "ti_le": {L: round(ly[L] / tong_lech, 3) if tong_lech else None for L in ("L1", "L2", "L3", "L4", "L5")},
                          "theo_lop": {k: dict(v) for k, v in ly_lop.items()}},
                "ti_so_may_tren_nguoi": {k: {"trung_vi": round(float(np.median(v)), 3), "q1": round(float(np.percentile(v, 25)), 3),
                                             "q3": round(float(np.percentile(v, 75)), 3)} for k, v in ty_le.items() if v},
                "tom": tom, "delta_vs_T0": delta, "chi_tiet_lech_hinh": chi_tiet, "chi_tiet_bien": dict(bang_kq)}

    ket["pilot"] = chay("pilot")
    t3 = {k: v for k, v in ket["pilot"]["tom"].items() if k.startswith("T3@")}
    k_chon = min(t3, key=lambda k: (t3[k]["thao_tac_anh"], float(k.split("@")[1])))
    ket["k_chon_tren_pilot"] = {"k": float(k_chon.split("@")[1]), "luat": "min thao tác / ảnh TB seed trên OOF pilot; hoà → k nhỏ"}
    ket["q4"] = chay("q4", ket["k_chon_tren_pilot"]["k"])
    # Cờ kết luận (README §2.4) — số; đọc cùng KTC
    q, p = ket["q4"], ket["pilot"]
    tk = f"T3@{ket['k_chon_tren_pilot']['k']}"
    ket["co_ket_luan"] = {
        "L2_ti_le_pilot": p["ly_do"]["ti_le"]["L2"], "L2_ti_le_q4": q["ly_do"]["ti_le"]["L2"],
        "T1_giam_thao_tac": {t: round(ket[t]["tom"]["T0"]["thao_tac_anh"] - ket[t]["tom"]["T1"]["thao_tac_anh"], 3) for t in ("pilot", "q4")},
        "T3_q4_giam_thao_tac": round(q["tom"]["T0"]["thao_tac_anh"] - q["tom"][tk]["thao_tac_anh"], 3),
        "T3_q4_tang_P03": round(q["tom"][tk]["P03"] - q["tom"]["T0"]["P03"], 4),
        "T3_q4_doi_R_tam": round(q["tom"][tk]["R_tam"] - q["tom"]["T0"]["R_tam"], 4), "MDE": MDE}
    (HERE / "ket_qua.json").write_text(json.dumps(ket, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    print(json.dumps({t: {"ly_do": ket[t]["ly_do"], "ti_so": ket[t]["ti_so_may_tren_nguoi"],
                          "tom": {k: {x: v[x] for x in ("thao_tac_anh", "keo_anh", "P03", "R03", "R_tam")} for k, v in ket[t]["tom"].items()},
                          "delta": ket[t]["delta_vs_T0"]} for t in ("pilot", "q4")} | {"k": ket["k_chon_tren_pilot"], "co": ket["co_ket_luan"]},
                     ensure_ascii=False, indent=1, default=str))


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--buoc", required=True, choices=("do",))
    ap.parse_args(argv)
    buoc_do()


if __name__ == "__main__":
    main()
