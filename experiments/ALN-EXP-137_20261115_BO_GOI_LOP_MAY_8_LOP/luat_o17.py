"""ALN-EXP-137 §9 (Andy Tin #1844) — áp thử luật ô 17 "chọn nguồn theo lớp" lên 236 vết Hydro đã chấm (phân tích lại tệp đã lưu, 0 USD, QĐ 339).
Luật: máy gọi SPACED / BROKEN / WELDED / CRUSHED / DEPOSIT → điền lớp máy · còn lại: GPT M1 gọi SCRATCH → điền SCRATCH · còn lại → để trống, người chọn.
So với: không điền (người chọn hết) · điền theo GPT M1 · điền theo máy C3 · chỉ điền khi máy = GPT.
LƯU Ý: luật đặt SAU khi xem chính kết quả này → số lạc quan (hậu nghiệm); chỉ để hiểu ý nghĩa, không phải nghiệm thu.
    python experiments/ALN-EXP-137_…/luat_o17.py → runs/ALN-EXP-137/luat_o17.json
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
d = json.loads((ROOT / "runs/ALN-EXP-137/du_doan.json").read_text(encoding="utf-8"))
y, M, G = d["y"], d["C3_ca_hai"], d["GPT_M1"]
MAY = {"spaced strand", "broken strand", "welded strand", "crushed", "deposit"}


def o17(m, g):
    if m in MAY:
        return m
    if g == "long scratch":
        return g
    return None


LUAT = {"khong_dien": lambda m, g: None, "chi_GPT_M1": lambda m, g: g if g != "uncertain" else None, "chi_may_C3": lambda m, g: m,
        "chi_khi_may_bang_GPT": lambda m, g: m if m == g else None, "luat_o17": o17}
kq = {}
for ten, f in LUAT.items():
    p = [f(m, g) for m, g in zip(M, G)]
    n = len(y); dien = [i for i in range(n) if p[i]]; dung = [i for i in dien if p[i] == y[i]]
    kq[ten] = {"n": n, "dien_san": len(dien), "dien_dung": len(dung), "dien_sai": len(dien) - len(dung), "nguoi_chon": n - len(dien),
               "pct_dien": round(len(dien) / n, 3), "do_dung_khi_dien": round(len(dung) / len(dien), 3) if dien else None,
               "pct_chi_bam_xac_nhan": round(len(dung) / n, 3), "theo_lop": {}}
    for L in sorted(set(y)):
        js = [i for i in range(n) if y[i] == L]
        kq[ten]["theo_lop"][L] = {"n": len(js), "dien_dung": sum(p[i] == L for i in js), "dien_sai": sum(bool(p[i]) and p[i] != L for i in js),
                                  "nguoi_chon": sum(p[i] is None for i in js)}
(ROOT / "runs/ALN-EXP-137/luat_o17.json").write_text(json.dumps(kq, ensure_ascii=False, indent=1), encoding="utf-8")
for t, v in kq.items():
    print(f"{t:22s} điền {v['dien_san']:3d} ({v['pct_dien']:.0%}) · đúng {v['dien_dung']:3d} · sai {v['dien_sai']:3d} · người chọn {v['nguoi_chon']:3d} · chỉ bấm xác nhận {v['pct_chi_bam_xac_nhan']:.0%}")
print(json.dumps(kq["luat_o17"]["theo_lop"], ensure_ascii=False))
