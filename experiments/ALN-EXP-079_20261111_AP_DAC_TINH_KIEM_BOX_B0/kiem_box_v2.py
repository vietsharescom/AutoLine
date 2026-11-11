"""ALN-EXP-079 v2 (QĐ 237; Andy phiên 35: "viết cập nhật sửa ngay tăng hiệu quả đặc tính kỹ thuật và chạy lại ngay").

Sửa lỗi v1 (§2b README): ngưỡng không gõ cứng nữa — ĐO đặc trưng box máy ĐÚNG (TP = khớp IoU 0,3 hoặc nằm trên vết, cần kéo) ↔ SAI (xoá)
trên đầu ra B0 **pilot OOF** → chọn ngưỡng lọc → GHI vào `configs/tieu_chuan_ky_thuat.yaml` dòng **T2-L1** → đọc lại từ YAML → áp lên
pilot + **Q4 một lần**. Đặc trưng mỗi box cuối (không cần nhãn): diện tích / cạnh ngắn / dài-ngắn (sợi) · cách mép mask (sợi) ·
thành phần lệch ≥ 0,30 lớn nhất (sợi², T2-S15) · tương phản p95 · nguồn (GPT / RF / cả hai) · điểm RF lớn nhất của box gốc · số box gốc gộp.
Chọn ngưỡng (đặt trước): mỗi đặc trưng 1 chiều, ngưỡng loại nhiều box SAI nhất mà loại ≤ 5 % box ĐÚNG trên pilot; giữ đặc trưng có
AUC ≥ 0,65; áp riêng box KHÔNG phải "GPT + RF cùng chỉ". K6 gộp vùng (T2-G4) đo riêng. CPU, 0 USD.
"""
import json
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np
import yaml
from scipy import ndimage as ndi

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "src"))
import kiem_box as K1  # noqa: E402

YAML = ROOT / "configs/tieu_chuan_ky_thuat.yaml"
DTS = ["dt", "ngan", "ti_le", "mep", "vet30", "tp95", "diem_rf", "so_cha", "la_gpt"]
TEN = {"dt": "diện tích box (sợi²)", "ngan": "cạnh ngắn (sợi)", "ti_le": "dài / ngắn", "mep": "cách mép cáp (sợi)",
       "vet30": "vết lệch ≥ 0,30 lớn nhất (sợi²)", "tp95": "tương phản p95", "diem_rf": "điểm RF lớn nhất", "so_cha": "số box gốc gộp",
       "la_gpt": "chỉ GPT (1 / 0)"}


def dac_trung(g, mk, dmep, b, so, q, rfd):
    x, y, w, h = b
    H, W = g.shape
    cx, cy = int(round(x + w / 2)), int(round(y + h / 2))
    mep = float(dmep[cy, cx]) / so if (dmep is not None and 0 <= cy < H and 0 <= cx < W) else 0.0
    p = int(0.5 * so)
    X0, Y0, X1, Y1 = max(0, int(x) - p), max(0, int(y) - p), min(W, int(x + w) + p), min(H, int(y + h) + p)
    c = g[Y0:Y1, X0:X1]
    inb = np.zeros(c.shape, bool)
    inb[max(0, int(y) - Y0):max(0, int(y) - Y0) + int(h), max(0, int(x) - X0):max(0, int(x) - X0) + int(w)] = True
    mc = mk[Y0:Y1, X0:X1] if mk is not None else np.ones(c.shape, bool)
    vanh = (~inb) & mc
    if vanh.sum() >= 30 and (inb & mc).sum() >= 10:
        med = float(np.median(c[vanh]))
        lech = np.abs(c - med) / max(med, 1.0)
        lab, n = ndi.label((lech >= 0.30) & inb & mc)
        vet30 = float(np.bincount(lab.ravel())[1:].max() / so ** 2) if n else 0.0
        tp95 = float(np.percentile(lech[inb & mc], 95))
    else:
        vet30, tp95 = np.nan, np.nan
    cha = q["merge_parent_ids"]
    diem = [rfd[c] for c in cha if c in rfd]
    return {"dt": w * h / so ** 2, "ngan": min(w, h) / so, "ti_le": max(w, h) / max(min(w, h), 1e-6), "mep": mep, "vet30": vet30, "tp95": tp95,
            "diem_rf": max(diem) if diem else 0.0, "so_cha": len(cha),
            "la_gpt": float(all(c.startswith("G") for c in cha))}


def thu_thap(G6, T, gv, cf, bang, rcf, NA, tap, cv2, score, tv):
    anh, refs, bd, G, raw, mdir, seeds, no = G6.nap_tap(tap)
    if tap == "pilot":                       # nạp chấm NGAY (nap_q4 đổi cấu hình E1 — pilot phải trước Q4)
        ds, ref, crops, _, _ = T.nap_pilot()
    else:
        ds, ref = T.nap_q4()
        crops = {r["ma"]: r["crop_xyxy"] for r in T._r(T.Q4 / "dai_cap" / "dai_cap.json")["anh"]}
    masks = {a["ma"]: G6._mask_gian(mdir / f"{a['ma']}.png", cf["loc_dai_cap_k_px"]) for a in anh}
    khe = {a["ma"]: G6._khe(a, cf, bang, mdir)[0] for a in anh}
    hang = []
    for s in seeds:
        R = raw(s)
        for a in anh:
            m = a["ma"]
            p = ROOT / "data/raw/linevue" / a["path"]
            if not p.exists():
                p = Path(NA._kho()) / a["path"]
            g = cv2.cvtColor(cv2.imread(str(p)), cv2.COLOR_BGR2GRAY).astype(np.float32)
            q_ = mdir / f"{m}.png"
            mk = (cv2.imread(str(q_), cv2.IMREAD_GRAYSCALE) > 0) if q_.exists() else None
            dmep = ndi.distance_transform_edt(mk) if mk is not None else None
            so = (khe[m] / cf["gop_vet_dai"]["khe_soi"]) if khe[m] else 69.3
            gp = [{"id": f"G{i}", "box": list(b)} for i, b in enumerate(G.get(m, []))]
            rf = [{"id": f"R{i}", "box": list(b["box"]), "score": b["score"]} for i, b in enumerate(R.get(m, []))]
            rfd = {r["id"]: r["score"] for r in rf}
            t = G6.truy_vet_anh(gp, rf, rcf, mask=masks[m], khe_px=khe[m], u2="iomin")
            ub = [tuple(q["final_xywh"]) for q in t["final"]]
            mt = score.match([score.Pred(f"u{i}", "a", "x", b) for i, b in enumerate(ub)],
                             [score.GoldBox(r["id"], "a", "x", tuple(r["box"])) for r in refs[m]], iou=0.3, by_class=False)
            khop = {p_ for p_, _, _ in mt.pairs}
            for i, q in enumerate(t["final"]):
                b = ub[i]
                dung = f"u{i}" in khop or any(tv.tam_trong(b, r["box"], *no) for r in refs[m])
                hai = any(c.startswith("G") for c in q["merge_parent_ids"]) and any(c.startswith("R") for c in q["merge_parent_ids"])
                hang.append({"seed": s, "ma": m, "dung": dung, "hai": hai, "box": b, "so": so, **dac_trung(g, mk, dmep, b, so, q, rfd)})
    return hang, (anh, refs, bd, G, raw, mdir, seeds, no, masks, khe, ds, ref, crops)


def auc(p, n):
    p, n = np.asarray(p, float), np.asarray(n, float)
    p, n = p[np.isfinite(p)], n[np.isfinite(n)]
    if len(p) < 5 or len(n) < 5:
        return None
    return float((p[:, None] > n[None, :]).mean() + 0.5 * (p[:, None] == n[None, :]).mean())


def chon_nguong(hang, mat_toi_da=0.05):
    """Mỗi đặc trưng: chiều (box SAI nhỏ hơn / lớn hơn) + ngưỡng loại nhiều SAI nhất mà loại ≤ 5 % ĐÚNG. Chỉ box không 'GPT+RF'."""
    H = [h for h in hang if not h["hai"]]
    out = {}
    for d in DTS:
        D = [h[d] for h in H if h["dung"]]
        S = [h[d] for h in H if not h["dung"]]
        a = auc(D, S)
        if a is None:
            continue
        chieu = "nho" if a >= 0.5 else "lon"            # SAI có giá trị nhỏ hơn → loại khi < ngưỡng
        v = np.asarray([x for x in D if np.isfinite(x)])
        nguong = float(np.percentile(v, 100 * mat_toi_da)) if chieu == "nho" else float(np.percentile(v, 100 * (1 - mat_toi_da)))
        sai = np.asarray([x for x in S if np.isfinite(x)])
        bo_sai = float(np.mean(sai < nguong)) if chieu == "nho" else float(np.mean(sai > nguong))
        out[d] = {"auc": round(max(a, 1 - a), 3), "chieu_loai": "<" if chieu == "nho" else ">", "nguong": round(nguong, 4),
                  "bo_sai": round(bo_sai, 3), "bo_dung": mat_toi_da, "n_dung": len(D), "n_sai": len(S)}
    return out


def ghi_yaml(nguong, dung_cho):
    """Thêm / thay dòng T2-L1 (ngưỡng lọc box máy, đo TP ↔ FP B0 pilot) — code đọc lại từ đây."""
    t = YAML.read_text(encoding="utf-8")
    loc = {d: nguong[d] for d in dung_cho}
    so = " · ".join(f"{TEN[d]} {v['chieu_loai']} {str(v['nguong']).replace('.', ',')} (AUC {str(v['auc']).replace('.', ',')}, loại {int(v['bo_sai'] * 100)} % box sai / 5 % box đúng)"
                    for d, v in loc.items())
    dong = ('  - {id: T2-L1, tang: "2 Hình học", nhom: Lọc box, ten: "NGƯỠNG LỌC BOX MÁY (đo box ĐÚNG ↔ SAI trên đầu ra B0) — EXP-079 v2, QĐ 237", '
            'don_vi: "sợi · tỉ lệ", thong_so: "' + so.replace('"', "'") + '", nguong: "TẠM — chọn trên pilot OOF (loại ≤ 5 % box đúng), kiểm Q4 một lần; box GPT + RF cùng chỉ: miễn", '
            'mo_ta: "Dùng để gắn cờ / đưa xuống cuối box máy (không xoá)", dac_trung: "", anh: [experiments/ALN-EXP-079_20261111_AP_DAC_TINH_KIEM_BOX_B0/figs/v2_so_sanh.png], '
            'tai_lieu: [experiments/ALN-EXP-079_20261111_AP_DAC_TINH_KIEM_BOX_B0/README.md], nguon: V0, trang_thai: TAM, viec: "EXP-079 v2 ' + "loc_box" + '", '
            'loc_box: ' + json.dumps(loc, ensure_ascii=False) + '}')
    L = t.split("\n")
    L = [x for x in L if not x.startswith("  - {id: T2-L1,")]
    i = next(i for i, x in enumerate(L) if x.startswith("  - {id: T2-G4,"))
    L.insert(i, dong)
    YAML.write_text("\n".join(L), encoding="utf-8")


def doc_yaml():
    d = yaml.safe_load(YAML.read_text(encoding="utf-8"))
    return next(r for r in d["dong"] if r["id"] == "T2-L1")["loc_box"]


def main():
    import cv2
    from autoline import score
    from autoline import tim_vung as tv
    G6 = K1._mod("ALN-EXP-046_*/g.py", "g046")
    NA = K1._mod("ALN-EXP-065_*/nhom_andy.py", "nhom_andy")
    cf, cf_sha = G6._cau_hinh()
    T, gv = G6._tp()
    bang = G6._bang_soi(cf)
    rcf = {"gate": cf["rf"]["gate"], "iom": cf["rf"]["iom"], "top_k": cf["rf"]["top_k"]}
    data = {"pilot": thu_thap(G6, T, gv, cf, bang, rcf, NA, "pilot", cv2, score, tv)}   # Q4 nạp SAU khi chấm xong pilot
    ng = chon_nguong(data["pilot"][0])
    dung_cho = [d for d, v in sorted(ng.items(), key=lambda kv: -kv[1]["bo_sai"]) if v["auc"] >= 0.65][:3]
    ghi_yaml(ng, dung_cho)
    loc = doc_yaml()                                                     # đọc lại từ YAML (không gõ cứng)
    ket = {"cau_hinh_sha": cf_sha, "nguong_tat_ca": ng, "dung_tu_yaml_T2-L1": loc, "tap": {}}
    for tap in ("pilot", "q4"):
        if tap not in data:
            data[tap] = thu_thap(G6, T, gv, cf, bang, rcf, NA, tap, cv2, score, tv)
        hang, (anh, refs, bd, G, raw, mdir, seeds, no, masks, khe, ds, ref, crops) = data[tap]
        bien = {"B0": [], **{f"L:{d}": [d] for d in loc}, "L:tat_ca": list(loc), "K6": "K6", "L:tat_ca+K6": list(loc) + ["K6"]}
        theo = defaultdict(list)
        for s in seeds:
            H = [h for h in hang if h["seed"] == s]
            for ten, ks in bien.items():
                U = defaultdict(list)
                for h in H:
                    bi = (not h["hai"]) and any(k != "K6" and np.isfinite(h[k]) and ((h[k] < loc[k]["nguong"]) if loc[k]["chieu_loai"] == "<" else (h[k] > loc[k]["nguong"]))
                                                for k in (ks if isinstance(ks, list) else []))
                    if not bi:
                        U[h["ma"]].append(h["box"])
                if "K6" in (ks if isinstance(ks, list) else [ks]):
                    so_m = {h["ma"]: h["so"] for h in H}
                    U = {m: K1.gop_vung(v, K1.KHE_VUNG * so_m[m]) for m, v in U.items()}
                U = {a["ma"]: U.get(a["ma"], []) for a in anh}
                d = gv.danh_gia(T, ds, ref, crops, U)
                F1 = 2 * d["P03"] * d["R03"] / max(d["P03"] + d["R03"], 1e-9)
                theo[ten].append({"P03": d["P03"], "R03": d["R03"], "F1": F1, "R_tam": d["R_tam"], "thao_tac_anh": d["thao_tac_anh"], "box_anh": d["box_anh"]})
        tb = {t_: {k: round(float(np.mean([r[k] for r in L])), 4) for k in L[0]} for t_, L in theo.items()}
        for t_ in tb:
            tb[t_]["dR_tam"] = round(tb[t_]["R_tam"] - tb["B0"]["R_tam"], 4)
            tb[t_]["dThao_tac"] = round(tb[t_]["thao_tac_anh"] - tb["B0"]["thao_tac_anh"], 4)
        ket["tap"][tap] = tb
    (ROOT / "runs/ALN-EXP-079").mkdir(parents=True, exist_ok=True)
    (ROOT / "runs/ALN-EXP-079/ket_qua_v2.json").write_text(json.dumps(ket, ensure_ascii=False, indent=1), encoding="utf-8")
    (HERE / "ket_qua_v2.json").write_text(json.dumps(ket, ensure_ascii=False, indent=1), encoding="utf-8")
    print("ngưỡng (pilot):", json.dumps(ng, ensure_ascii=False))
    print("dùng (đọc YAML T2-L1):", list(loc))
    for tap, tb in ket["tap"].items():
        for t_, x in tb.items():
            print(f"{tap:5s} {t_:14s} P {x['P03']:.3f} R {x['R03']:.3f} F1 {x['F1']:.3f} Rtâm {x['R_tam']:.3f} ({x['dR_tam']:+.3f}) thao tác {x['thao_tac_anh']:.2f} ({x['dThao_tac']:+.2f})")
    ve(ket)


def ve(ket):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    ten = list(ket["tap"]["pilot"])
    f, ax = plt.subplots(1, 3, figsize=(20, 5.5))
    for a, (chi, nhan) in zip(ax, (("F1", "F1 @0,3"), ("R_tam", "Recall theo tâm"), ("thao_tac_anh", "Thao tác người / ảnh"))):
        x = np.arange(len(ten))
        for k, (t, c) in enumerate((("pilot", "tab:blue"), ("q4", "tab:orange"))):
            a.bar(x + (k - 0.5) * 0.38, [ket["tap"][t][n][chi] for n in ten], 0.38, color=c, label=t)
        a.set_xticks(x)
        a.set_xticklabels(ten, rotation=30, fontsize=8)
        a.set_title(nhan)
        a.legend(fontsize=8)
    f.suptitle("EXP-079 v2 — ngưỡng lọc ĐO trên box đúng ↔ sai (pilot), đọc từ YAML T2-L1, kiểm Q4 một lần", fontsize=12)
    f.tight_layout()
    f.savefig(HERE / "figs" / "v2_so_sanh.png", dpi=75)
    plt.close(f)


if __name__ == "__main__":
    main()
