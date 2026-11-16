"""Andy Tin #1784: bảng chuẩn ĐỒNG NHẤT — cùng một bộ chỉ tiêu cho MỌI lớp (như tiêu chuẩn cáp: mỗi chỉ tiêu một hàng, mỗi lớp một cột).
Nguồn: EXP-095 thong_ke.json — đã đo CÙNG 17 chỉ tiêu (z so nền cùng video, MAD) cho 8 lớp × Hydro / LineVue (665 vết). Không đo mới.
Sổ V3 trước chỉ giữ chỉ tiêu `dac_trung` (tách được khỏi nền) của từng lớp → mỗi lớp một bộ khác nhau, khó so.

    python scripts/ma_tran_chuan.py     → configs/ref018_v3/ma_tran_chuan.yaml  (rồi python scripts/ref018_v3.py --excel → sheet 0_MA_TRAN_CHUAN)
"""
import json
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "experiments/ALN-EXP-095_20261112_BAN_DO_DAC_TRUNG_DEPOSIT_HYDRO/thong_ke.json"
OUT = ROOT / "configs/ref018_v3/ma_tran_chuan.yaml"
NODE = {"long scratch": "LONG_SCRATCH", "deposit": "DEPOSIT", "abrasion": "ABRASION", "welded strand": "WELDED_STRAND", "crushed": "CRUSHED",
        "bent strand": "BENT_STRAND", "broken strand": "BROKEN_STRAND", "spaced strand": "SPACED_STRAND"}
NHOM = [("1 Độ sáng", ["L_tb", "L_p10", "L_p90", "ti_sang", "ti_toi"]),
        ("2 Kết cấu (structure tensor · cạnh · nhám)", ["coh", "lech_huong", "canh", "nham", "cham"]),
        ("3 Màu (CIELAB)", ["a", "b", "C", "C_p90"]),
        ("4 Hình học / dạng sợi", ["rong_dai", "dai_toi", "vien"])]


def main():
    t = json.loads(SRC.read_text(encoding="utf-8"))
    cot, ten = [], {}
    for lop, v in t["lop"].items():
        for nguon, x in v["nguon"].items():
            cot.append({"node": NODE.get(lop, lop), "nguon": nguon, "n_vet": x["n_vet"],
                        "o": {c["ma"]: {"auc": c.get("auc"), "chieu": c.get("chieu"), "ktc": c.get("ktc"), "n": c.get("n"),
                                        "vet_p10_50_90": c.get("vet_p10_50_90"), "nen_p10_50_90": c.get("nen_p10_50_90"),
                                        "tach_nen": bool(c.get("dac_trung"))} for c in x["chi_tieu"]}})
            ten.update({c["ma"]: c.get("ten") for c in x["chi_tieu"]})
    thu_tu = ["LONG_SCRATCH", "DEPOSIT", "ABRASION", "WELDED_STRAND", "CRUSHED", "BENT_STRAND", "BROKEN_STRAND", "SPACED_STRAND"]
    cot.sort(key=lambda c: (thu_tu.index(c["node"]) if c["node"] in thu_tu else 99, c["nguon"] != "LineVue"))
    d = {"ref": "ALN-REF-018 V3 — ma trận chuẩn đồng nhất (Andy Tin #1784)",
         "nguon": "experiments/ALN-EXP-095_20261112_BAN_DO_DAC_TRUNG_DEPOSIT_HYDRO/thong_ke.json (QĐ 260) — không đo mới",
         "don_vi": "z = (giá trị vết − trung vị nền cùng video) ÷ MAD nền (họ z_mad_video); AUC vết ↔ nền cùng khung",
         "nhan_luc_do": "LineVue = nhóm Andy v2 (12/11, trước nhãn v5 QĐ 284) · Hydro = GT Hydro",
         "doc": "mỗi ô: AUC (chiều so nền) · trung vị z vết [p10–p90]; tach_nen = AUC đủ tách khỏi nền (EXP-095)",
         "nhom": [{"ten": n, "chi_tieu": [{"ma": m, "ten": ten.get(m)} for m in ms]} for n, ms in NHOM],
         "cot": cot}
    OUT.write_text(yaml.safe_dump(d, allow_unicode=True, sort_keys=False, width=200), encoding="utf-8")
    print("ghi", OUT.relative_to(ROOT), "·", len(cot), "cột lớp × nguồn ·", sum(len(x["chi_tieu"]) for x in d["nhom"]), "chỉ tiêu")


if __name__ == "__main__":
    main()
