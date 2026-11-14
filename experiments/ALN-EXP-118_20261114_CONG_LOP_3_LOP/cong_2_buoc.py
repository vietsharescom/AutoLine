"""Cổng 2 bước (Andy Tin #1535 "1 trước", QĐ 304): box máy gọi scratch với độ tin ≥ ngưỡng P 0,90 (EXP-118 C3) → cây gom QĐ 302;
còn lại → người chọn lớp. Tính lại trên dự đoán OOF bỏ-1-video đã có (runs/ALN-EXP-118/ket_qua.json) — không học lại, không đo mới.

  python experiments/ALN-EXP-118_20261114_CONG_LOP_3_LOP/cong_2_buoc.py
Ra: runs/ALN-EXP-118/cong_2_buoc.json
"""
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import cong_lop as C  # noqa: E402


def cay_gom(f):
    if f["rong"] >= 0.8 and f.get("n_toi", 0) <= 1:
        return "vung_li_ti"
    if f["rong"] <= 0.52 and f["dai"] >= 1.5 and f.get("tp_toi", 0) <= 0.67:
        return "1_vet_tu_gan"
    if f["dai"] < 1.5:
        return "ngan_nguoi_xem"
    return "nghi_nho_nguoi_xem"


def main():
    d = json.loads((ROOT / "runs/ALN-EXP-118/ket_qua.json").read_text(encoding="utf-8"))
    B = [b for b in d["box"] if b.get("du_doan") not in (None, "None")]
    T = d["ket"]["bo"]["C3_logistic_dac_tinh"]["phu_P90"]["nguong_tin"]
    qua = [b for b in B if b["du_doan"] == "scratch" and b["tin"] >= T]
    con = [b for b in B if b not in qua]
    dung = sum(b["lop"] == "scratch" for b in qua)
    gom = Counter()
    for b in qua:
        f = C.dac_tinh(b)
        b["gom"] = cay_gom(f)
        gom[(b["gom"], b["lop"])] += 1
    ket = {"nguong_tin": T, "tong_box": len(B),
           "buoc1_tu_qua_scratch": {"n": len(qua), "phu_%": round(len(qua) / len(B) * 100, 1), "dung_scratch": dung, "P": round(dung / max(len(qua), 1), 3),
                                    "lot_lop_khac": dict(Counter(b["lop"] for b in qua if b["lop"] != "scratch"))},
           "buoc2_nguoi_chon_lop": {"n": len(con), "theo_lop_andy": dict(Counter(b["lop"] for b in con))},
           "sau_cay_gom": {f"{k[0]} | Andy {k[1]}": v for k, v in sorted(gom.items())},
           "scratch_bi_day_sang_nguoi": sum(b["lop"] == "scratch" for b in con)}
    tu_gan = [b for b in qua if b["gom"] == "1_vet_tu_gan"]
    ket["tu_gan_hoan_toan"] = {"n": len(tu_gan), "%_tong": round(len(tu_gan) / len(B) * 100, 1), "dung_lop_scratch": sum(b["lop"] == "scratch" for b in tu_gan)}
    (ROOT / "runs/ALN-EXP-118/cong_2_buoc.json").write_text(json.dumps(ket, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(ket, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
