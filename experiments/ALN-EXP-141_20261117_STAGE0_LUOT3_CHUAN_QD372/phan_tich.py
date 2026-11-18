"""ALN-EXP-141 B11 (QĐ 378 / 379): bảng §4 từ nhãn Andy (runs/ALN-EXP-141/review/verify_ket_qua.json) × máy (may_X141.json).

Nhãn Andy (README §4 quy ước 1–7): giu = LỖI · chap_nhan = vết thật khách chấp nhận · bo = không có vết / máy nhầm · trung = box trùng · chua_chac · None = không xem.
Chỉ tiêu (định nghĩa khoá §4): công · cờ bắt lỗi · cờ gọn · cờ đúng · tìm vết · tên lớp được chấp nhận — cho cờ QĐ 368 (hiện) và QĐ 372 (≥ 88, lưu song song)
+ ngưỡng `d_canh` tốt nhất từ nhãn (giu ↔ chap_nhan + bo) theo lớp · KTC bootstrap theo video · N1–N4 README §8. 0 USD, CPU.
    python experiments/ALN-EXP-141_20261117_STAGE0_LUOT3_CHUAN_QD372/phan_tich.py
"""
import hashlib
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
from autoline import ap_chuan as A  # noqa: E402

OUT = ROOT / "runs/ALN-EXP-141"
SEED = 20261141
KHONG_LOI = ("chap_nhan", "bo")
MUC = {"cong_s_anh": 28.0, "co_bat_loi": 0.75, "co_gon": 0.50, "tim_vet": 0.65, "ten_lop": 0.70}


def sha(p, n=12):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()[:n]


def iou(a, b):
    ax, ay, aw, ah = a
    bx, by, bw, bh = b
    i = max(0, min(ax + aw, bx + bw) - max(ax, bx)) * max(0, min(ay + ah, by + bh) - max(ay, by))
    return i / (aw * ah + bw * bh - i + 1e-9)


def ti(a, b):
    return {"ti_le": round(a / b, 3) if b else None, "n": a, "N": b}


def boot(rows, f, B=2000):
    """KTC 95 % bootstrap theo VIDEO: rows = list dict có 'video'; f(rows) → (tử, mẫu)."""
    vids = sorted({r["video"] for r in rows})
    g = defaultdict(list)
    for r in rows:
        g[r["video"]].append(r)
    rng = np.random.default_rng(SEED)
    v = []
    for _ in range(B):
        s = [x for vv in rng.choice(vids, len(vids)) for x in g[vv]]
        a, b = f(s)
        if b:
            v.append(a / b)
    return [round(float(np.percentile(v, 2.5)), 3), round(float(np.percentile(v, 97.5)), 3)] if v else None


def ket_luan(gt, ktc, muc, lon_hon=True):
    if gt is None:
        return "CHƯA RÕ"
    if ktc and (ktc[0] <= muc <= ktc[1]):
        return "CHƯA RÕ"
    return "ĐẠT" if (gt >= muc if lon_hon else gt <= muc) else "KHÔNG ĐẠT"


def doc_nhan(OUT):
    """Nhãn Andy + HỎI LẠI (CA-055, Andy Tin #2372): box ✓ được hỏi lại → loi = giu · chap_nhan = chap_nhan; chưa trả lời giữ ✓ (đánh dấu)."""
    vf = json.loads((OUT / "review/verify_ket_qua.json").read_text(encoding="utf-8"))
    p = OUT / "review/hoi_lai_ket_qua.json"
    tl = json.loads(p.read_text(encoding="utf-8"))["tra_loi"] if p.exists() else {}
    for r in vf["roi"].values():
        for d in r["de_xuat"]:
            if d["qd"] == "giu":
                d["hoi_lai"] = tl.get(d["id"], "chua_tra_loi")
                if tl.get(d["id"]) == "chap_nhan":
                    d["qd"] = "chap_nhan"
    vf["_hoi_lai"] = {"co": bool(tl), "n_tra_loi": len(tl)}
    return vf

def main():
    ck = A.doc_chuan()
    vf = doc_nhan(OUT)
    may = {b["id"]: b for b in json.loads((OUT / "may_X141.json").read_text(encoding="utf-8"))["box"]}
    goi = json.loads((OUT / "review/goi_verify.json").read_text(encoding="utf-8"))
    anh = {r["ma"]: r for r in goi["roi"]}
    rows, them = [], []
    for ma, r in vf["roi"].items():
        for d in r["de_xuat"]:
            m = may[d["id"]]
            rows.append({"anh": ma, "video": anh[ma]["video"], "cap": anh[ma]["cap"], "id": d["id"], "nguon": d.get("nguon") or m["nguon"],
                         "qd": d["qd"], "nguon_qd": d.get("nguon_qd"), "lop_may": d["lop_may"], "lop_andy": d["lop"] or d["lop_may"],
                         "doi_lop": bool(d["lop"]) and d["lop"] != d["lop_may"], "box_may": d["box_may"], "box_andy": d["box"],
                         "co368": d["co"] in ("do", "cam"), "co88": bool(m.get("co_qd372_88")) or d["co"] == "cam",
                         "d_canh": m.get("d_canh"), "lop_i": m.get("lop_i_dinov2"), "lop_ii": m.get("lop_ii_dinov2_chi_tieu"),
                         "lop_iii": m.get("lop_iii_chan_abrasion")})
        for t in r["them"]:
            them.append({"anh": ma, "video": anh[ma]["video"], "box": t["box"], "lop": t["lop"]})
    xem = [r for r in rows if r["qd"] in ("giu", "chap_nhan", "bo")]
    loi = [r for r in xem if r["qd"] == "giu"]

    # ---- công
    giay = {ma: r["active_seconds"] for ma, r in vf["roi"].items()}
    cong = {"tong_giay": sum(giay.values()), "s_anh_tb": round(np.mean(list(giay.values())), 1),
            "s_anh_trung_vi": round(float(np.median(list(giay.values()))), 1),
            "s_anh_bo_anh_dau": round(np.mean([v for k, v in giay.items() if k != "X141-01"]), 1),
            "ghi_chu": "X141-01 = 693 s (ảnh đầu: học trang + trang được sửa trong lúc chấm, Tin #2328–#2354) → báo kèm số bỏ ảnh đầu",
            "thao_tac": sum(len(r["log"]) for r in vf["roi"].values()), "ve_them": len(them),
            "sua_box": sum(bool(r["box_andy"]) for r in rows), "doi_lop": sum(r["doi_lop"] for r in rows),
            "khong_xem": sum(r["qd"] is None for r in rows), "dong_y_may": sum(r["nguon_qd"] == "dong_y_may" for r in rows)}

    # ---- cờ (hai ngưỡng)
    def co(key):
        f_bat = lambda s: (sum(r[key] for r in s if r["qd"] == "giu"), sum(r["qd"] == "giu" for r in s))
        f_dung = lambda s: (sum(r["qd"] == "giu" for r in s if r[key]), sum(1 for r in s if r[key] and r["qd"] in ("giu",) + KHONG_LOI))
        bat, dung = f_bat(rows), f_dung(rows)
        gon = (sum(r[key] for r in rows), len(rows))
        return {"co_bat_loi": {**ti(*bat), "ktc_video": boot(rows, f_bat)}, "co_dung": {**ti(*dung), "ktc_video": boot(rows, f_dung)},
                "co_gon": ti(*gon), "muc_doan_bua_giu": ti(len(loi), len(xem))}
    co368, co88 = co("co368"), co("co88")

    # ---- tìm vết (đơn vị vết): vết thật = box Andy giữ (box Andy sửa nếu có) + vết vẽ thêm; máy tìm = box máy ghép IoU ≥ 0,3 với vết thật
    def tim(nguon_cho_phep, nguong):
        that, khop = 0, 0
        for r in loi:
            that += 1
            if r["nguon"] in nguon_cho_phep or (r["nguon"] == "BOTH"):
                b = r["box_andy"] or r["box_may"]
                if iou(b, r["box_may"]) >= nguong:
                    khop += 1
        that += len(them)
        return khop, that
    tim_vet = {f"iou_{n}": {"co_dac_tinh_RF_vung": ti(*tim(("RF_DETR", "PIXEL_REGION"), n)), "khong_dac_tinh_chi_RF": ti(*tim(("RF_DETR",), n))}
               for n in (0.3, 0.5)}
    tim_vet["phat_hien_dung"] = ti(sum(r["qd"] in ("giu", "chap_nhan") for r in xem), len(xem))

    # ---- tên lớp (box Andy giữ, lớp máy hợp lệ) — 3 bản
    def ten(k):
        s = [r for r in loi if r[k] not in (None, "UNCERTAIN", "CHUA_RO")]
        return ti(sum(r[k] == r["lop_andy"] for r in s), len(s))
    ten_lop = {"iii_hien_cho_Andy": ten("lop_iii"), "ii_dinov2_chi_tieu": ten("lop_ii"), "i_dinov2": ten("lop_i"),
               "ma_tran_iii": dict(Counter(f"{r['lop_iii']}→{r['lop_andy']}" for r in loi)),
               "lop_andy_giu": dict(Counter(r["lop_andy"] for r in loi)),
               "ghi_chu": "D5: lớp máy (iii) hiện khi chấm → số (iii) = tỉ lệ Andy chấp nhận, không phải độ đúng độc lập"}

    # ---- ngưỡng d_canh tốt nhất từ nhãn (giu ↔ chap_nhan + bo), theo lớp Andy
    nguong = {}
    for lop in sorted({r["lop_andy"] for r in xem}) + ["TAT_CA"]:
        s = [r for r in xem if r["d_canh"] is not None and (lop == "TAT_CA" or r["lop_andy"] == lop)]
        p = [r["d_canh"] for r in s if r["qd"] == "giu"]
        n = [r["d_canh"] for r in s if r["qd"] != "giu"]
        if not p or not n:
            nguong[lop] = {"n_loi": len(p), "n_khong_loi": len(n), "ghi_chu": "thiếu một phía"}
            continue
        P, N = np.array(p), np.array(n)
        auc = float(((P[:, None] > N[None, :]).sum() + 0.5 * (P[:, None] == N[None, :]).sum()) / (len(P) * len(N)))
        best = max(sorted(set(p + n)), key=lambda t: ((P >= t).mean() - (N >= t).mean(), -t))
        hien = {"qd372": 88.0, "qd368": A.nguong_la_loi(ck, "qd368", lop if lop != "TAT_CA" else "LONG_SCRATCH")}
        nguong[lop] = {"n_loi": len(p), "n_khong_loi": len(n), "auc": round(auc, 3), "youden": round(float(best), 1),
                       "youden_bat_nham": [f"{int((P >= best).sum())}/{len(P)}", f"{int((N >= best).sum())}/{len(N)}"],
                       **{f"{k}_bat_nham": [f"{int((P >= v).sum())}/{len(P)}", f"{int((N >= v).sum())}/{len(N)}"] for k, v in hien.items()},
                       "loi_trung_vi": round(float(np.median(P)), 1), "khong_loi_trung_vi": round(float(np.median(N)), 1)}

    # ---- N1–N4
    n_obs = {"N1_abrasion": {"vung_may": sum(r["nguon"] == "PIXEL_REGION" for r in rows),
                             "vung_andy": dict(Counter(r["qd"] for r in rows if r["nguon"] == "PIXEL_REGION")),
                             "ve_them_abrasion": sum(t["lop"] == "ABRASION" for t in them),
                             "box_RF_Andy_goi_ABRASION_giu": sum(r["lop_andy"] == "ABRASION" for r in loi)},
             "N4_trung": {"box_trung": sum(r["qd"] == "trung" for r in rows),
                          "trong_do_co_do_368": sum(r["qd"] == "trung" and r["co368"] for r in rows)}}

    # ---- theo cáp / thư mục
    theo = {}
    for k in ("cap",):
        for v in sorted({r[k] for r in rows}):
            s = [r for r in xem if r[k] == v]
            theo[f"cap_{v}"] = {"xem": len(s), "loi": sum(r["qd"] == "giu" for r in s), "chap_nhan": sum(r["qd"] == "chap_nhan" for r in s),
                                "bo": sum(r["qd"] == "bo" for r in s)}

    def kl(c):
        return {"co_bat_loi": ket_luan(c["co_bat_loi"]["ti_le"], c["co_bat_loi"]["ktc_video"], MUC["co_bat_loi"]),
                "co_gon": ket_luan(c["co_gon"]["ti_le"], None, MUC["co_gon"], lon_hon=False)}
    out = {"exp": "ALN-EXP-141 B11", "nhan": "PILOT_X141 · EXPLORATORY (20 ảnh, 1 người, model_video_exposed, không Gold)",
           "dau_vao": {"verify": sha(OUT / "review/verify_ket_qua.json"), "may": sha(OUT / "may_X141.json"), "chuan": ck["_sha256"][:12]},
           "dem_nhan": dict(Counter(str(r["qd"]) for r in rows)), "cong": cong,
           "co_qd368_hien": co368, "co_qd372_88": co88, "tim_vet": tim_vet, "ten_lop": ten_lop, "nguong_tu_nhan": nguong,
           "nhan_xet": n_obs, "theo": theo,
           "ket_luan": {"cong": ket_luan(cong["s_anh_tb"], None, MUC["cong_s_anh"], lon_hon=False),
                        "qd368": kl(co368), "qd372_88": kl(co88),
                        "tim_vet": ket_luan(tim_vet["iou_0.3"]["co_dac_tinh_RF_vung"]["ti_le"], None, MUC["tim_vet"]),
                        "ten_lop_iii": ket_luan(ten_lop["iii_hien_cho_Andy"]["ti_le"], None, MUC["ten_lop"])}}
    (OUT / "ket_qua.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    hinh(xem, nguong, ck)
    print(json.dumps({k: out[k] for k in ("dem_nhan", "cong", "ket_luan")}, ensure_ascii=False, indent=1))
    for k in ("co_qd368_hien", "co_qd372_88"):
        print(k, json.dumps(out[k], ensure_ascii=False))
    print("tim_vet", json.dumps(tim_vet, ensure_ascii=False))
    print("ten_lop", json.dumps(ten_lop, ensure_ascii=False))
    print("nguong", json.dumps(nguong, ensure_ascii=False, indent=1))
    print("nhan_xet", json.dumps(n_obs, ensure_ascii=False), "theo", json.dumps(theo, ensure_ascii=False))


def hinh(xem, nguong, ck):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    lops = [l for l in ("LONG_SCRATCH", "ABRASION", "DEPOSIT") if any(r["lop_andy"] == l for r in xem)]
    fig, axs = plt.subplots(1, len(lops), figsize=(5 * len(lops), 3.6), squeeze=False)
    for ax, lop in zip(axs[0], lops):
        s = [r for r in xem if r["lop_andy"] == lop and r["d_canh"] is not None]
        for k, mau, ten in (("giu", "#c62828", "✓ lỗi"), ("chap_nhan", "#2f7d8c", "◐ chấp nhận"), ("bo", "#999999", "✗ sai")):
            v = [r["d_canh"] for r in s if r["qd"] == k]
            ax.scatter(v, np.random.default_rng(1).uniform(-0.3, 0.3, len(v)) + {"giu": 2, "chap_nhan": 1, "bo": 0}[k], s=22, c=mau, label=f"{ten} ({len(v)})", alpha=.8)
        for x, ls, t in ((88, ":", "88 (QĐ 372)"), (A.nguong_la_loi(ck, "qd368", lop), "--", "QĐ 368")):
            ax.axvline(x, color="k", ls=ls, lw=1)
            ax.text(x, 2.55, t, fontsize=8, rotation=90, va="top")
        y = nguong.get(lop, {}).get("youden")
        if y:
            ax.axvline(y, color="#2e7d32", lw=1.5)
            ax.text(y, 2.55, f"từ nhãn {y:.0f}", fontsize=8, rotation=90, va="top", color="#2e7d32")
        ax.set_yticks([0, 1, 2], ["✗ sai", "◐ chấp nhận", "✓ lỗi"])
        ax.set_xlabel("cạnh vết − vành (d_canh)")
        ax.set_title(f"{lop} · AUC {nguong.get(lop, {}).get('auc', '—')}", fontsize=10)
        ax.legend(fontsize=7, loc="lower right")
    fig.suptitle("EXP-141 X141 — nhãn Andy theo d_canh: ngưỡng 88 · QĐ 368 · ngưỡng rút từ nhãn (Youden)", fontsize=10)
    fig.tight_layout()
    (HERE / "figs").mkdir(exist_ok=True)
    fig.savefig(HERE / "figs" / "nguong_tu_nhan_andy.png", dpi=120)


if __name__ == "__main__":
    main()
