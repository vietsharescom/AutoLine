"""ALN-EXP-134 v1.1 — chấm A / B (QĐ 346) theo README §10.3 / §10.4d (ghi trước khi chạy):
- theo lớp (LONG_SCRATCH · DEPOSIT · ABRASION, nhãn Andy v5): recall · precision · F1 · ma trận nhầm · macro-F1 3 lớp
- KTC 95 % bootstrap theo VIDEO (2.000 lần, seed cố định) cho macro-F1 A, B và B − A (ghép cặp cùng box)
- % lỗi thật bị gọi NON_DEFECT · % UNCERTAIN · USD / ảnh · Verification 4b: mo_ta → ten_lop.kiem_cheo (CONFLICT có bắt được sai thật?)
- bị neo: box có Feature Card gợi sai (khớp chữ ký nhiều nhất ≠ nhãn) — B sai nhiều hơn A không
- tham khảo: A0_cũ (218 box tên GPT cũ) · máy EXP-118 (so_nguon_goi_lop.json)
Quyết định (§10.4d): B − A ≥ 0,05 macro-F1 và KTC không chồng → tín hiệu · KTC rộng → INCONCLUSIVE. Nhãn EXPLORATORY.

    python experiments/ALN-EXP-134_…/cham_v11.py → runs/ALN-EXP-134/v11/cham.json + in bảng
"""
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
from autoline.ten_lop import kiem_cheo  # noqa: E402

V11 = ROOT / "runs/ALN-EXP-134/v11"
LOP = ["LONG_SCRATCH", "DEPOSIT", "ABRASION"]
V5 = {"long scratch": "LONG_SCRATCH", "scratch": "LONG_SCRATCH", "deposit": "DEPOSIT", "abrasion": "ABRASION"}


def f1s(y, p):
    out = {}
    for L in LOP:
        tp = sum(a == L and b == L for a, b in zip(y, p)); fn = sum(a == L and b != L for a, b in zip(y, p)); fp = sum(a != L and b == L for a, b in zip(y, p))
        r = tp / (tp + fn) if tp + fn else 0.0; pr = tp / (tp + fp) if tp + fp else 0.0
        out[L] = {"n": tp + fn, "recall": round(r, 3), "precision": round(pr, 3), "f1": round(2 * pr * r / (pr + r), 3) if pr + r else 0.0}
    out["macro_f1"] = round(float(np.mean([out[L]["f1"] for L in LOP])), 3)
    return out


def main():
    nhan = {x["id"]: V5[x["lop"]] for a in json.loads((ROOT / "runs/ALN-EXP-118/cvat/exp118_cong_lop_khoa_20261115.json").read_text(encoding="utf-8"))["anh"].values()
            for x in a["box"] if x["vong"] == "goc"}
    fc = json.loads((HERE / "feature_card_v2_lovo.json").read_text(encoding="utf-8"))["the"]
    rec = [json.loads(l) for l in (V11 / "ket.jsonl").read_text(encoding="utf-8").splitlines()]
    du = defaultdict(dict)          # nhanh → box_id → {lop, mo_ta, video}
    usd = Counter(); anh = defaultdict(set); fail = Counter()
    for r in rec:
        usd[r["nhanh"]] += r["usd"]; anh[r["nhanh"]].add(r["anh"]); fail[r["nhanh"]] += r["schema_fail"]
        for cid, v in r["ket"].items():
            du[r["nhanh"]][r["box_map"][cid]] = {"lop": v["lop"], "mo_ta": v.get("mo_ta", ""), "video": r["video"], "fail": v.get("schema_fail", False)}
    ids = sorted(set(du["A"]) & set(du["B"]) & set(nhan))
    y = [nhan[i] for i in ids]
    kq = {"n_box": len(ids), "lop": dict(Counter(y)), "nhanh": {}}
    for nh in ("A", "B"):
        p = [du[nh][i]["lop"] for i in ids]
        m = f1s(y, p)
        nham = Counter((a, b) for a, b in zip(y, p))
        kc = [kiem_cheo(du[nh][i]["lop"], du[nh][i]["mo_ta"])["trang_thai"] for i in ids]
        conf = [i for i, k in zip(ids, kc) if k == "CONFLICT_REVIEW"]
        m |= {"non_defect_tren_loi_that": round(sum(x == "NON_DEFECT" for x in p) / len(p), 3), "uncertain": round(sum(x == "UNCERTAIN" for x in p) / len(p), 3),
              "other": round(sum(x == "OTHER" for x in p) / len(p), 3), "schema_fail_request": fail[nh],
              "usd": round(usd[nh], 4), "usd_moi_anh": round(usd[nh] / max(1, len(anh[nh])), 4),
              "ma_tran_nham": {f"{a}→{b}": n for (a, b), n in sorted(nham.items())},
              "kiem_cheo_4b": {"CONFLICT": len(conf), "trong_do_sai_that": sum(du[nh][i]["lop"] != nhan[i] for i in conf),
                               "KHOP": kc.count("KHOP"), "KHONG_RO": kc.count("KHONG_RO")}}
        kq["nhanh"][nh] = m
    # KTC bootstrap theo video (ghép cặp)
    vid = defaultdict(list)
    for k, i in enumerate(ids):
        vid[du["A"][i]["video"]].append(k)
    V = list(vid); rng = np.random.default_rng(20261116); bs = {"A": [], "B": [], "B-A": []}
    pa = [du["A"][i]["lop"] for i in ids]; pb = [du["B"][i]["lop"] for i in ids]
    for _ in range(2000):
        ks = [k for v in rng.choice(V, len(V)) for k in vid[v]]
        yy = [y[k] for k in ks]; a = f1s(yy, [pa[k] for k in ks])["macro_f1"]; b = f1s(yy, [pb[k] for k in ks])["macro_f1"]
        bs["A"].append(a); bs["B"].append(b); bs["B-A"].append(b - a)
    kq["ktc95_video"] = {k: [round(float(np.percentile(v, 2.5)), 3), round(float(np.percentile(v, 97.5)), 3)] for k, v in bs.items()}
    kq["so_video"] = len(V)
    # bị neo: thẻ gợi sai
    def top(i):
        x = sorted(fc[i]["khop_lop"].items(), key=lambda kv: -(kv[1]["khop"] / max(kv[1]["tong"], 1)))
        return x[0][0] if x and x[0][1]["khop"] else None
    goi_sai = [i for i in ids if top(i) and top(i) != nhan[i]]
    kq["the_goi_sai"] = {"n": len(goi_sai), "A_dung": sum(du["A"][i]["lop"] == nhan[i] for i in goi_sai), "B_dung": sum(du["B"][i]["lop"] == nhan[i] for i in goi_sai),
                         "B_theo_goi_y_sai": sum(du["B"][i]["lop"] == top(i) for i in goi_sai)}
    goi_dung = [i for i in ids if top(i) == nhan[i]]
    kq["the_goi_dung"] = {"n": len(goi_dung), "A_dung": sum(du["A"][i]["lop"] == nhan[i] for i in goi_dung), "B_dung": sum(du["B"][i]["lop"] == nhan[i] for i in goi_dung)}
    # tham khảo
    sn = json.loads((HERE / "so_nguon_goi_lop.json").read_text(encoding="utf-8"))
    kq["tham_khao"] = {"A0_cu_va_may_EXP118_218_box": sn["theo_lop"]}
    d = kq["nhanh"]["B"]["macro_f1"] - kq["nhanh"]["A"]["macro_f1"]
    lo, hi = kq["ktc95_video"]["B-A"]
    kq["ket_luan"] = ("TÍN HIỆU — Feature Card giúp" if d >= 0.05 and lo > 0 else "B KÉM HƠN A" if hi < 0 else
                      "INCONCLUSIVE / không hơn đủ mức") + " (EXPLORATORY)"
    (V11 / "cham.json").write_text(json.dumps(kq, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({k: kq[k] for k in ("n_box", "lop", "so_video", "ktc95_video", "the_goi_sai", "the_goi_dung", "ket_luan")}, ensure_ascii=False, indent=1))
    for nh in ("A", "B"):
        m = kq["nhanh"][nh]
        print(nh, "macro", m["macro_f1"], {L: (m[L]["recall"], m[L]["precision"], m[L]["f1"]) for L in LOP},
              "ND", m["non_defect_tren_loi_that"], "UNC", m["uncertain"], "OTHER", m["other"], "USD", m["usd"], "4b", m["kiem_cheo_4b"])
        print("   nhầm:", m["ma_tran_nham"])


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=None, help="thư mục lượt chạy (mặc định runs/ALN-EXP-134/v11; v1.3: runs/ALN-EXP-134/v21)")
    a = ap.parse_args()
    if a.out:
        V11 = ROOT / a.out
    main()
