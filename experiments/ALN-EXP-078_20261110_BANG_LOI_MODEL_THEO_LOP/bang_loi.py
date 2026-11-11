"""ALN-EXP-078 (QĐ 236) — K1 + K2: bảng lỗi model theo lớp trên đầu ra B0 (C2) / S3 (C3) đã lưu.

    python scripts/run_exp.py ALN-EXP-078 -- python experiments/ALN-EXP-078_20261110_BANG_LOI_MODEL_THEO_LOP/bang_loi.py

Dùng lại: pipeline B0 / S3 = EXP-046 g.truy_vet_anh (như EXP-062 rs.py cau_hinh "C2" / "C3"); công người = EXP-044 gv.thao_tac
(IoU 0,3: giữ · kéo · xoá · vẽ thêm; box trong vùng bất định = bỏ qua). Lớp vết = nhãn QĐ 138 (rs._lop138).
Mỗi box máy không khớp và mỗi vết không khớp được xếp đúng 1 nhóm (cộng lại = thao tác gv.thao_tac):
  vết:  bat_dung (khớp IoU 0,3) · lech_hinh (có box chứa tâm, KÉO sửa) · bo_sot (không box chứa tâm, VẼ THÊM)
  box xoá:  manh_thua (tâm nằm trong vết đã khớp / đã kéo — vỡ mảnh) · bao_nham theo CHỖ RƠI (luật đặt TRƯỚC khi chạy, đơn vị sợi):
        mep   — tâm cách mép mask dải cáp ≤ 0,5 sợi (hoặc ngoài mask)
        vach  — cạnh ngắn ≤ 0,35 sợi và dài / ngắn ≥ 4 (khe sợi / vệt mảnh)
        cham  — diện tích ≤ 0,36 sợi² (≤ 0,6 × 0,6 sợi)
        khac  — còn lại (mảng / vết lạ / có thể vết chưa vẽ / loá / bóng — không phân bằng hình học)
  Sai lớp: B0 KHÔNG gán lớp cho box cuối (pipeline không theo lớp, RPT-033 Q2) → không đo; ghi giới hạn.
K2: xếp hạng nhóm (lớp × loại cho vết; chỗ rơi cho box) theo thao tác / ảnh; lấy nhóm đầu tới khi cộng dồn ≥ 60 % (≤ 3), bỏ nhóm < 5.
Kiểm luật chỗ rơi bằng 147 ô EXP-045 (nhóm A pilot + C Q4, tầng 1 khong_vet có mã N): N01→cham · N03→vach · N09→mep · N02 / N04 / N10→khac.
Lượt này: pilot T11 OOF (2 seed) + Q4 (3 seed). E2 cần suy luận RF + box GPT E2 → lượt sau (ghi trong README). CPU, 0 USD.
"""
import csv
import importlib.util
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

import cv2
import numpy as np
from scipy import ndimage as ndi

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
OUT = ROOT / "runs" / "ALN-EXP-078"
LUAT = {"mep_soi": 0.5, "vach_ngan_soi": 0.35, "vach_ti_le": 4.0, "cham_dt_soi2": 0.36, "cong_don": 0.60, "toi_da": 3, "toi_thieu": 5}
N_SANG = {"N01": "cham", "N03": "vach", "N09": "mep", "N02": "khac", "N04": "khac", "N10": "khac", "N05": "mep"}


def _mod(glob, ten):
    sp = importlib.util.spec_from_file_location(ten, next((ROOT / "experiments").glob(glob)))
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


def cho_roi(b, soi, dmep, mk_shape):
    """Luật chỗ rơi (đặt trước) cho box xoá. b = xywh, dmep = khoảng cách tới mép mask (px) hoặc None."""
    x, y, w, h = b
    ngan, dai = min(w, h), max(w, h)
    cx, cy = int(round(x + w / 2)), int(round(y + h / 2))
    if dmep is not None:
        H, W = mk_shape
        if not (0 <= cy < H and 0 <= cx < W) or dmep[cy, cx] <= LUAT["mep_soi"] * soi:
            return "mep"
    if ngan <= LUAT["vach_ngan_soi"] * soi and dai / max(ngan, 1e-6) >= LUAT["vach_ti_le"]:
        return "vach"
    if w * h <= LUAT["cham_dt_soi2"] * soi ** 2:
        return "cham"
    return "khac"


def phan_anh(score, tv, ub, refs, bd, no, lop_vet, soi, dmep, mk_shape):
    """Xếp từng box / vết 1 ảnh theo đúng thứ tự gv.thao_tac → (Counter nhóm, chi tiết)."""
    mt = score.match([score.Pred(f"u{i}", "a", "x", tuple(b)) for i, b in enumerate(ub)],
                     [score.GoldBox(r["id"], "a", "x", tuple(r["box"])) for r in refs], iou=0.3, by_class=False)
    khop = {p for p, _, _ in mt.pairs}
    vet_khop = {g for _, g, _ in mt.pairs}
    vet_keo = set()
    c = Counter()
    for r in refs:
        if r["id"] in vet_khop:
            c[("vet", lop_vet.get(r["id"], "?"), "bat_dung")] += 0  # không tốn thao tác — đếm riêng
    con = [(i, b) for i, b in enumerate(ub) if f"u{i}" not in khop]
    con.sort(key=lambda x: -max((score.iou(x[1], r["box"]) for r in refs), default=0))
    chi = []
    for i, b in con:
        if any(tv.tam_trong(b, x["box"], *no) for x in bd):
            continue
        tam_vet = [r for r in refs if tv.tam_trong(b, r["box"], *no) and r["id"] not in vet_khop and r["id"] not in vet_keo]
        if tam_vet:
            v = max(tam_vet, key=lambda r: score.iou(b, r["box"]))
            vet_keo.add(v["id"])
            c[("keo", lop_vet.get(v["id"], "?"), "lech_hinh")] += 1
            chi.append(("keo", lop_vet.get(v["id"], "?")))
        else:
            trong = [r for r in refs if tv.tam_trong(b, r["box"], *no)]
            if trong:
                c[("xoa", lop_vet.get(trong[0]["id"], "?"), "manh_thua")] += 1
                chi.append(("xoa_manh", lop_vet.get(trong[0]["id"], "?")))
            else:
                k = cho_roi(b, soi, dmep, mk_shape)
                c[("xoa", "-", f"bao_nham_{k}")] += 1
                chi.append(("xoa_nham", k))
    for r in refs:
        if r["id"] not in vet_khop and r["id"] not in vet_keo:
            c[("ve_them", lop_vet.get(r["id"], "?"), "bo_sot")] += 1
    so_khop = Counter(lop_vet.get(g, "?") for g in vet_khop)
    return c, so_khop, Counter(lop_vet.get(r["id"], "?") for r in refs)


def main():
    G6 = _mod("ALN-EXP-046_*/g.py", "g046")
    RS = _mod("ALN-EXP-062_*/rs.py", "rs062")
    from autoline import score
    from autoline import tim_vung as tv
    cf, cf_sha = G6._cau_hinh()
    T, gv = G6._tp()
    bang = G6._bang_soi(cf)
    rcf = {"gate": cf["rf"]["gate"], "iom": cf["rf"]["iom"], "top_k": cf["rf"]["top_k"]}
    ket = {"cau_hinh_sha": cf_sha, "luat": LUAT, "tap": {}}
    for tap in ("pilot", "q4"):
        anh, refs, bd, G, raw, mdir, seeds, no = G6.nap_tap(tap)
        if tap == "pilot":
            ds, ref, _, _, _ = T.nap_pilot()
        else:
            ds, ref = T.nap_q4()
        masks = {a["ma"]: G6._mask_gian(mdir / f"{a['ma']}.png", cf["loc_dai_cap_k_px"]) for a in anh}
        khe = {a["ma"]: G6._khe(a, cf, bang, mdir)[0] for a in anh}
        lop = RS._lop138(tap, refs)
        mk0, dm, soi_anh = {}, {}, {}
        for a in anh:
            m = a["ma"]
            p = mdir / f"{m}.png"
            mk = cv2.imread(str(p), cv2.IMREAD_GRAYSCALE) if p.exists() else None
            dm[m] = ndi.distance_transform_edt(mk > 0) if mk is not None else None
            mk0[m] = mk.shape if mk is not None else (0, 0)
            soi_anh[m] = (khe[m] / cf["gop_vet_dai"]["khe_soi"]) if (khe[m] and "gop_vet_dai" in cf and cf["gop_vet_dai"].get("khe_soi")) else 69.3
        out_tap = {}
        for ten in ("B0", "S3"):
            theo_seed = []
            for s in seeds:
                R = raw(s)
                tong, khop, tong_vet = Counter(), Counter(), Counter()
                tt_goc = 0.0
                for a in anh:
                    m = a["ma"]
                    gp = [{"id": f"G{i}", "box": list(b)} for i, b in enumerate(G.get(m, []))]
                    rf = [{"id": f"R{i}", "box": list(b["box"]), "score": b["score"]} for i, b in enumerate(R.get(m, []))]
                    if ten == "S3":
                        rf = [b for b in rf if b["score"] >= 0.10]
                    tvr = G6.truy_vet_anh(gp, rf, rcf, mask=masks[m], khe_px=khe[m], u2=("u2r" if ten == "S3" else "iomin"))
                    ub = [tuple(x["final_xywh"]) for x in tvr["final"]]
                    lop_vet = {r["id"]: lop[(m, r["id"])] for r in refs[m]}
                    c, k, tv_ = phan_anh(score, tv, ub, refs[m], [{"box": b} for b in bd[m]], no, lop_vet, soi_anh[m], dm[m], mk0[m])
                    tong += c
                    khop += k
                    tong_vet += tv_
                    da = next(x for x in ds if x["ma"] == m)
                    tt_goc += gv.thao_tac(T, [da], ref, {m: ub})["thao_tac_anh"]
                n = len(anh)
                tt_moi = sum(v for (loai, _, _), v in tong.items() if loai in ("keo", "xoa", "ve_them")) / n
                theo_seed.append({"seed": s, "nhom": {"|".join(k): v for k, v in tong.items()}, "khop_theo_lop": dict(khop),
                                  "vet_theo_lop": dict(tong_vet), "thao_tac_anh_078": round(tt_moi, 3), "thao_tac_anh_gv": round(tt_goc / n, 3)})
            # gộp seed: trung bình thao tác / ảnh mỗi nhóm
            n = len(anh)
            nhom = defaultdict(list)
            for r in theo_seed:
                for k in set().union(*[set(x["nhom"]) for x in theo_seed]):
                    nhom[k].append(r["nhom"].get(k, 0))
            tb = {k: round(float(np.mean(v)) / n, 3) for k, v in nhom.items()}
            dem = {k: round(float(np.mean(v)), 1) for k, v in nhom.items()}
            tong_tt = sum(tb.values())
            xh = sorted(((k, v) for k, v in tb.items() if v > 0), key=lambda t: -t[1])
            chon, cd = [], 0.0
            for k, v in xh:
                if dem[k] < LUAT["toi_thieu"]:
                    continue
                chon.append(k)
                cd += v
                if cd >= LUAT["cong_don"] * tong_tt or len(chon) >= LUAT["toi_da"]:
                    break
            out_tap[ten] = {"so_anh": n, "so_seed": len(seeds), "thao_tac_anh_078": round(tong_tt, 3),
                            "thao_tac_anh_gv": round(float(np.mean([r["thao_tac_anh_gv"] for r in theo_seed])), 3),
                            "nhom_thao_tac_anh": dict(xh), "nhom_so_luong_tb": dem, "uu_tien_K2": chon,
                            "phan_tram_uu_tien": round(cd / max(tong_tt, 1e-9), 3), "theo_seed": theo_seed}
        ket["tap"][tap] = out_tap
    ket["kiem_cho_roi_exp045"] = kiem_045(T, G6)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "ket_qua.json").write_text(json.dumps(ket, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    (HERE / "ket_qua.json").write_text(json.dumps({k: v for k, v in ket.items()} | {"tap": {t: {c: {x: y for x, y in d.items() if x != "theo_seed"}
                                       for c, d in v.items()} for t, v in ket["tap"].items()}}, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    for t, v in ket["tap"].items():
        for c, d in v.items():
            print(t, c, "thao tác 078", d["thao_tac_anh_078"], "gv", d["thao_tac_anh_gv"], "ưu tiên", d["uu_tien_K2"], d["phan_tram_uu_tien"])
    print("kiểm chỗ rơi EXP-045:", ket["kiem_cho_roi_exp045"]["tong"])
    ve(ket)


def kiem_045(T, G6):
    o = json.loads((ROOT / "runs/ALN-EXP-045/o.json").read_text(encoding="utf-8"))["o_luot1"]
    theo = {x["id_noi"]: x for x in o}
    bang = json.loads((ROOT / "runs/ALN-EXP-045/trang/bang_ma.json").read_text(encoding="utf-8"))["bang"]
    nhan = {r["ma_o"]: r for r in csv.DictReader(open(ROOT / "runs/ALN-EXP-045/f1_andy_v1_20261108_sua1.csv", encoding="utf-8-sig"))}
    mdir = {"pilot": ROOT / "runs/ALN-EXP-019/dai_cap/mask", "q4": T.Q4 / "dai_cap" / "mask"}
    bang_kq, chi = Counter(), []
    for ma_o, v in bang.items():
        idn = v[1] if isinstance(v, list) else v.get("id_noi")
        x = theo.get(idn)
        r = nhan.get(ma_o)
        if not x or not r or x["nhom"] not in ("A", "C") or r["tang1"] != "khong_vet" or r["ma_n"] not in N_SANG:
            continue
        p = mdir.get(x["bo"], mdir["q4"]) / f"{x['ma']}.png"
        mk = cv2.imread(str(p), cv2.IMREAD_GRAYSCALE) if p.exists() else None
        dm = ndi.distance_transform_edt(mk > 0) if mk is not None else None
        k = cho_roi(x["box"], x["soi"], dm, mk.shape if mk is not None else (0, 0))
        dung = N_SANG[r["ma_n"]]
        bang_kq[(dung, k)] += 1
        chi.append({"ma_o": ma_o, "andy": r["ma_n"], "andy_nhom": dung, "may": k})
    n = sum(bang_kq.values())
    khop = sum(v for (a, b), v in bang_kq.items() if a == b)
    return {"tong": {"n": n, "khop": khop, "ti_le": round(khop / max(n, 1), 3)}, "bang": {f"{a}->{b}": v for (a, b), v in bang_kq.items()}, "chi_tiet": chi}


TEN = {"lech_hinh": "box lệch (kéo sửa)", "bo_sot": "bỏ sót (vẽ thêm)", "manh_thua": "vỡ mảnh (xoá mảnh)", "bao_nham_mep": "báo nhầm · mép cáp",
       "bao_nham_vach": "báo nhầm · vạch / khe", "bao_nham_cham": "báo nhầm · chấm nhỏ", "bao_nham_khac": "báo nhầm · mảng / vết lạ"}


def ve(ket):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    (HERE / "figs").mkdir(exist_ok=True)
    f, ax = plt.subplots(1, 2, figsize=(18, 6.5))
    for a, t in zip(ax, ("pilot", "q4")):
        d = ket["tap"][t]["B0"]
        xh = list(d["nhom_thao_tac_anh"].items())[:12]
        nhan = [f"{k.split('|')[1] if k.split('|')[1] not in ('-',) else ''} {TEN.get(k.split('|')[2], k)}".strip() for k, _ in xh]
        mau = ["tab:red" if k in d["uu_tien_K2"] else "tab:gray" for k, _ in xh]
        a.barh(range(len(xh))[::-1], [v for _, v in xh], color=mau)
        a.set_yticks(range(len(xh))[::-1])
        a.set_yticklabels(nhan, fontsize=9)
        a.set_xlabel("thao tác người / ảnh")
        a.set_title(f"{t} — B0: {d['thao_tac_anh_078']} thao tác / ảnh (gv {d['thao_tac_anh_gv']}) · đỏ = ưu tiên K2 ({int(d['phan_tram_uu_tien'] * 100)} %)", fontsize=10)
    f.suptitle("EXP-078 — Lỗi model B0 theo lớp × loại, quy ra thao tác người / ảnh (pilot OOF 2 seed · Q4 3 seed)", fontsize=12)
    f.tight_layout()
    f.savefig(HERE / "figs" / "bang_loi_b0.png", dpi=80)
    plt.close(f)


if __name__ == "__main__":
    main()
