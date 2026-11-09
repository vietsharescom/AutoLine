"""ALN-EXP-060 (QĐ 207) — vết chỉ GPT bắt (mất khi bỏ GPT độc quyền, G1): loại gì, cỡ nào, RF có thấy yếu không. OFFLINE CPU, 0 USD, không GPT.

    python scripts/run_exp.py ALN-EXP-060 -- python experiments/ALN-EXP-060_20261109_VET_CHI_GPT_BAT/vg.py --buoc tat_ca

OOF pilot (2 seed) + Q4 (3 seed), thước + audit. Vết "chỉ GPT bắt" = đại diện theo tâm ở B0 nhưng không còn ở G1.
Mỗi vết: lớp · cạnh ngắn / dài theo sợi · loại ảnh · video · RF thô gần nhất (IoU lớn nhất, điểm cao nhất có tâm trong vết). Phần thuần (muc_rf) có test.
"""
import argparse
import importlib.util
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))


def muc_rf(diem_max_tam, iou_max):
    """Phân mức RF thấy vết: 'khong_thay' (không box RF nào có tâm trong vết) · 'yeu' (điểm < 0,10) · 'trung_binh' (0,10–0,30) · 'manh' (≥ 0,30)."""
    if diem_max_tam is None:
        return "khong_thay"
    return "yeu" if diem_max_tam < 0.10 else ("trung_binh" if diem_max_tam < 0.30 else "manh")


def _mod(glob, ten):
    sp = importlib.util.spec_from_file_location(ten, next((ROOT / "experiments").glob(glob)))
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


def buoc_tat_ca():
    GQ = _mod("ALN-EXP-055_*/gq.py", "gq055")
    G6 = _mod("ALN-EXP-046_*/g.py", "g046")
    from autoline import tim_vung as tv
    cf, cf_sha = G6._cau_hinh()
    T, gv = G6._tp()
    bang = G6._bang_soi(cf)
    them = G6._them_audit()
    rcf = {"gate": cf["rf"]["gate"], "iom": cf["rf"]["iom"], "top_k": cf["rf"]["top_k"]}
    ket = {"cau_hinh_sha": cf_sha}
    for tap in ("pilot", "q4"):
        anh, refs, bd, G, raw_f, mdir, seeds, no = G6.nap_tap(tap)
        if tap == "pilot":
            ds, ref, crops, _, _ = T.nap_pilot()
        else:
            ds, ref = T.nap_q4()
        rf_ = G6.thuoc_audit(ref, them.get(tap, {}))
        masks = {a["ma"]: G6._mask_gian(mdir / f"{a['ma']}.png", cf["loc_dai_cap_k_px"]) for a in anh}
        khe = {a["ma"]: G6._khe(a, cf, bang, mdir)[0] for a in anh}
        soi = {m: (k or 0) / cf["gop_vet_dai"]["khe_soi"] for m, k in khe.items()}
        info = {a["ma"]: a for a in anh}
        vet = []
        for s in seeds:
            R = raw_f(s)
            G1 = GQ._loc_G(G, R, "G1", {}, lambda m, b: None)[0]
            for a in ds:
                m = a["ma"]
                _, rr, _, _ = T.E1._anh_lv(a, rf_, None)
                rr_full = rr
                rr = [{"id": r["id"], "box": list(r["box"])} for r in rr]
                out = {}
                for ten, Gx in (("B0", G), ("G1", G1)):
                    gp = [{"id": f"G{i}", "box": list(b)} for i, b in enumerate(Gx.get(m, []))]
                    rf = [{"id": f"R{i}", "box": list(b["box"]), "score": b["score"]} for i, b in enumerate(R.get(m, []))]
                    fin = [tuple(x["final_xywh"]) for x in G6.truy_vet_anh(gp, rf, rcf, mask=masks[m], khe_px=khe[m])["final"]]
                    out[ten] = set(G6.bieu_dien(fin, rr, no)["tam"])
                for vid_ in sorted(out["B0"] - out["G1"]):
                    r = next(x for x in rr_full if x["id"] == vid_)
                    b = list(r["box"])
                    trong = [x for x in R.get(m, []) if tv.tam_trong(x["box"], b, *no)]
                    d_max = max((x["score"] for x in trong), default=None)
                    iou_max = max((G6._iou(x["box"], b) for x in R.get(m, [])), default=0.0)
                    s_ = soi.get(m) or 0
                    vet.append({"tap": tap, "seed": s, "ma": m, "video": info[m]["video"], "loai_anh": "good" if info[m]["path"].startswith("good") else "anomaly",
                                "lop": r.get("lop") or "vet_chua_ve", "box": [round(v, 1) for v in b],
                                "ngan_soi": round(min(b[2], b[3]) / s_, 2) if s_ else None, "dai_soi": round(max(b[2], b[3]) / s_, 2) if s_ else None,
                                "ngan_px": round(min(b[2], b[3]), 1), "rf_diem_max_tam": round(d_max, 3) if d_max is not None else None,
                                "rf_iou_max": round(iou_max, 3), "muc_rf": muc_rf(d_max, iou_max)})
        ket[tap] = {"so_vet_chi_gpt_tong_seed": len(vet), "so_seed": len(seeds), "theo_lop": dict(Counter(v["lop"] for v in vet)),
                    "theo_muc_rf": dict(Counter(v["muc_rf"] for v in vet)), "theo_loai_anh": dict(Counter(v["loai_anh"] for v in vet)),
                    "theo_video": dict(Counter(v["video"] for v in vet)),
                    "ngan_soi_trung_vi": sorted(v["ngan_soi"] for v in vet if v["ngan_soi"] is not None)[len(vet) // 2] if vet else None,
                    "ngan_px_trung_vi": sorted(v["ngan_px"] for v in vet)[len(vet) // 2] if vet else None, "vet": vet}
    (HERE / "ket_qua.json").write_text(json.dumps(ket, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({t: {k: v for k, v in ket[t].items() if k != "vet"} for t in ("pilot", "q4")}, ensure_ascii=False, indent=1))


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--buoc", required=True, choices=("tat_ca",))
    ap.parse_args(argv)
    buoc_tat_ca()


if __name__ == "__main__":
    main()
