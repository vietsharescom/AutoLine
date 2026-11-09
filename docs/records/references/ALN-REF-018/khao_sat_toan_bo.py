"""ALN-REF-018 — khảo sát TOÀN BỘ nhãn Hydro + LineVue (Andy phiên 31: "lấy tất cả train val test gold") theo ĐƠN VỊ SỢI.
LineVue: pilot T11 (25) · E2 (10) · gold E3 (20, CHỈ thống kê mô tả — ghi sổ đọc gold) · Q4 (30) · L01 (10) — nhãn khoá QĐ 138.
Hydro: cable_1 / 2 / 3.json (mọi khung, mọi fold) — bề rộng sợi Hydro = 33 px (EXP-000, V0 tạm: đo được 64 % ảnh).
KHÔNG dùng nhãn LineVue v1.5 LVL (QĐ 92). Chỉ đọc — không train, 0 USD.

    python docs/records/references/ALN-REF-018/khao_sat_toan_bo.py   → khao_sat_toan_bo.json
"""
import hashlib
import json
import sys
import time
from collections import defaultdict
from pathlib import Path

import numpy as np
import yaml

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "src"))
from autoline import be_rong_soi as BR  # noqa: E402

LV = [("pilot", "runs/ALN-176/cvat/pilot_t11_khoa_20261105_qd138.json", "runs/ALN-044/pilot/danh_sach.json", "anh"),
      ("E2", "runs/ALN-176/cvat/e2_khoa_20261105_qd138.json", "runs/ALN-135/e2_e3_danh_sach.json", "e2"),
      ("E3_gold", "runs/ALN-176/cvat/gold_e3_khoa_20261105_qd138.json", "runs/ALN-135/e2_e3_danh_sach.json", "e3"),
      ("Q4", "runs/ALN-176/cvat/q4_exp032_khoa_20261105_qd138.json", "runs/ALN-EXP-032/lo_quyet_dinh.json", "anh"),
      ("L01", "runs/ALN-176/cvat/stage1_L01_khoa_20261105_qd138.json", "runs/STAGE1/lo_L01/danh_sach.json", "anh")]
HY_SOI = 33.0
SO_DOC_GOLD = ROOT / "runs/ALN-EXP-027/so_doc_gold.jsonl"


def _r(p):
    return json.loads((ROOT / p).read_text(encoding="utf-8"))


def _sha(p):
    return hashlib.sha256((ROOT / p).read_bytes()).hexdigest()


def _pct(v):
    v = np.asarray(v, float)
    if not len(v):
        return {"n": 0}
    return {"n": int(len(v)), "p10": round(float(np.percentile(v, 10)), 2), "trung_vi": round(float(np.median(v)), 2),
            "p90": round(float(np.percentile(v, 90)), 2), "min": round(float(v.min()), 2), "max": round(float(v.max()), 2)}


def khe(a, b):
    """Khe giữa 2 box xywh (px) — max theo 2 trục; 0 = chạm / chồng."""
    dx = max(0.0, max(a[0], b[0]) - min(a[0] + a[2], b[0] + b[2]))
    dy = max(0.0, max(a[1], b[1]) - min(a[1] + a[3], b[1] + b[3]))
    return max(dx, dy)


def vung_day(boxes, khe_px, k=3):
    """Số vùng ≥ k box CÙNG lớp liền nhau (khe ≤ khe_px) — boxes = [(lop, xywh)]."""
    n = len(boxes)
    cha = list(range(n))

    def tim(i):
        while cha[i] != i:
            cha[i] = cha[cha[i]]
            i = cha[i]
        return i
    for i in range(n):
        for j in range(i + 1, n):
            if boxes[i][0] == boxes[j][0] and khe(boxes[i][1], boxes[j][1]) <= khe_px:
                cha[tim(i)] = tim(j)
    nhom = defaultdict(list)
    for i in range(n):
        nhom[tim(i)].append(i)
    return [len(v) for v in nhom.values() if len(v) >= k]


class Gom:
    def __init__(self):
        self.lop = defaultdict(lambda: defaultdict(list))
        self.anh = []
        self.khe = []
        self.vung = []

    def them_anh(self, boxes, soi, nguon=""):
        """boxes = [(lop, xywh, muc)] trong 1 ảnh; soi = px / sợi; nguon = 'bộ:mã ảnh' (để biết min / max từ đâu)."""
        self.anh.append(len(boxes))
        for lop, (x, y, w, h), muc in boxes:
            d = self.lop[lop]
            d["ngan"].append(min(w, h) / soi)
            d["dai"].append(max(w, h) / soi)
            d["ti_le"].append(max(w, h) / max(1e-6, min(w, h)))
            d["dien_tich"].append(w * h / soi ** 2)
            d["ngan_px"].append(min(w, h))
            d["dai_px"].append(max(w, h))
            d["nguon"].append(nguon)
            d["muc"].append(muc or "-")
        for i, (l1, b1, _) in enumerate(boxes):
            g = [khe(b1, b2) / soi for j, (l2, b2, _) in enumerate(boxes) if j != i and l1 == l2]
            if g:
                self.khe.append(min(g))
        self.vung += vung_day([(l, b) for l, b, _ in boxes], 0.5 * soi)

    def tom(self):
        kh = np.asarray(self.khe)
        return {"so_anh": len(self.anh), "anh_trong": int(sum(1 for x in self.anh if x == 0)), "box_moi_anh": _pct(self.anh),
                "khe_cung_lop_soi": _pct(self.khe), "ti_le_khe_le_0_5": round(float((kh <= 0.5).mean()), 3) if len(kh) else None,
                "ti_le_khe_le_1": round(float((kh <= 1).mean()), 3) if len(kh) else None,
                "vung_day_dac": {"so_vung": len(self.vung), "so_vet_trong_vung": int(sum(self.vung)), "vet_moi_vung": _pct(self.vung)},
                "theo_lop": {l: {"so_box": len(d["ngan"]), "canh_ngan_soi": _pct(d["ngan"]), "canh_dai_soi": _pct(d["dai"]),
                                 "dai_tren_rong": _pct(d["ti_le"]), "dien_tich_soi2": _pct(d["dien_tich"]),
                                 "canh_ngan_px": _pct(d["ngan_px"]), "canh_dai_px": _pct(d["dai_px"]),
                                 "min_max_tu": {k: {"min": d["nguon"][int(np.argmin(d[k]))], "max": d["nguon"][int(np.argmax(d[k]))]}
                                                for k in ("ngan", "dai", "ti_le")},
                                 "theo_bo": {b: sum(1 for x in d["nguon"] if x.startswith(b + ":")) for b in sorted({x.split(":")[0] for x in d["nguon"]})},
                                 "theo_muc": {m: d["muc"].count(m) for m in sorted(set(d["muc"]))}} for l, d in sorted(self.lop.items())}}


def main():
    cf = yaml.safe_load((ROOT / "configs/stage1_nhap.yaml").read_text(encoding="utf-8"))["gop_vet_dai"]
    assert _sha(cf["bang_soi"]) == cf["bang_soi_sha256"], "bảng sợi lệch sha"
    soi = {k: v["soi_px"] for k, v in _r(cf["bang_soi"])["video"].items()}
    out = {"don_vi": "sợi (LineVue: bảng video EXP-044 · Hydro: 33 px EXP-000)", "linevue": {}, "hydro": {}}
    tat_ca_lv, hai_bo = Gom(), Gom()
    for ten, f_nhan, f_ds, k in LV:
        if ten == "E3_gold":
            with SO_DOC_GOLD.open("a", encoding="utf-8") as f:
                f.write(json.dumps({"at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                                    "buoc": "REF-018 khảo sát thống kê mô tả cỡ box theo sợi (Andy phiên 31 — không chấm, không train)",
                                    "gold_sha256": _sha(f_nhan), "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}) + "\n")
        path = {a["ma"]: a["path"] for a in _r(f_ds)[k]}
        g, bo_qua = Gom(), 0
        for ma, v in _r(f_nhan)["anh"].items():
            s = soi.get(BR.khoa_video(path[ma]))
            if not s:
                bo_qua += 1
                continue
            bx = [(b["lop"], b["bbox"], b.get("muc", "")) for b in v["box"]]
            g.them_anh(bx, s, f"LineVue-{ten}:{ma}")
            tat_ca_lv.them_anh(bx, s, f"LineVue:{ten}/{ma}")
            hai_bo.them_anh(bx, s, f"LineVue:{ten}/{ma}")
        out["linevue"][ten] = g.tom() | {"anh_bo_qua_khong_co_soi": bo_qua}
    out["linevue"]["TONG"] = tat_ca_lv.tom()
    tat_ca_hy = Gom()
    for cap in (1, 2, 3):
        d = json.loads((ROOT / f"data/raw/cableinspect_ad/cable_{cap}.json").read_text(encoding="utf-8"))
        cat = {c["id"]: c["name"] for c in d["categories"]}
        theo_anh = defaultdict(list)
        for a in d["annotations"]:
            theo_anh[a["image_id"]].append((cat[a["category_id"]], a["bbox"], (a.get("attributes") or {}).get("gradation", "")))
        g = Gom()
        for im in d["images"]:
            ten_anh = Path(im["file_name"]).stem
            g.them_anh(theo_anh.get(im["id"], []), HY_SOI, f"Hydro:{ten_anh}")
            tat_ca_hy.them_anh(theo_anh.get(im["id"], []), HY_SOI, f"Hydro:{ten_anh}")
            hai_bo.them_anh(theo_anh.get(im["id"], []), HY_SOI, f"Hydro:{ten_anh}")
        out["hydro"][f"cable_{cap}"] = g.tom()
    out["hydro"]["TONG"] = tat_ca_hy.tom()
    out["HAI_BO"] = hai_bo.tom()
    (Path(__file__).parent / "khao_sat_toan_bo.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    for bo in ("linevue", "hydro"):
        t = out[bo]["TONG"]
        print(f"== {bo}: {t['so_anh']} ảnh · trống {t['anh_trong']} · khe ≤ 0,5 sợi {t['ti_le_khe_le_0_5']} · vùng dày {t['vung_day_dac']['so_vung']}")
        for l, x in t["theo_lop"].items():
            print(f"   {l:14s} {x['so_box']:5d} box · ngang {x['canh_ngan_soi']['trung_vi']} ({x['canh_ngan_soi']['p10']}–{x['canh_ngan_soi']['p90']}) · "
                  f"dài {x['canh_dai_soi']['trung_vi']} ({x['canh_dai_soi']['p10']}–{x['canh_dai_soi']['p90']}) · dài/rộng {x['dai_tren_rong']['trung_vi']} · mức {x['theo_muc']}")


if __name__ == "__main__":
    main()
