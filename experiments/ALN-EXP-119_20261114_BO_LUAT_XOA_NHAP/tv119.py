"""ALN-EXP-119 (QĐ 310, Andy Tin #1574 "làm thử ngay báo cáo") — bỏ luật xoá trong nháp Hạng 1: gate cả ảnh · top-7 · gộp vết dài.
CPU, 0 USD, không GPT, không chạy model (dùng dự đoán RF đã lưu như EXP-102 / 104). Chấm = EXP-082 cham (IoU 0,3 chính + 0,5).

    python experiments/ALN-EXP-119_20261114_BO_LUAT_XOA_NHAP/tv119.py

Cấu hình (gate · top_k · gộp dài):
  H1 = 0,3 · 7 · bật (Hạng 1 hiện hành — phải khớp EXP-092: pilot R 0,421 · thao tác 3,39)
  D  = 0,3 · 7 · tắt      (tách riêng tác dụng gộp dài)
  A  = không · 7 · bật    (bỏ gate)
  B  = không · 7 · tắt    (QĐ 310 — tầng HIỆN TRƯỚC: 7 box điểm cao)
  C  = không · không · tắt (QĐ 310 — mọi box, gồm box cờ "điểm thấp" — trần khi người mở "xem thêm")
B ⊂ C (cùng NMS + lọc dải cáp, không gộp) → C − B = box cờ điểm thấp.
"""
import json
import sys
from collections import Counter
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(next((ROOT / "experiments").glob("ALN-EXP-104_*"))))
import tv104 as T  # noqa: E402

CAU_HINH = {"H1": (0.3, 7, True), "D": (0.3, 7, False), "A": (None, 7, True), "B": (None, 7, False), "C": (None, None, False)}


def chay_tap(G6, X82, score, tv, cf, bang, tap):
    anh, refs, bd, _G, raw, mdir, seeds, no = G6.nap_tap(tap)
    masks = {a["ma"]: G6._mask_gian(mdir / f"{a['ma']}.png", cf["loc_dai_cap_k_px"]) for a in anh}
    khe = {a["ma"]: G6._khe(a, cf, bang, mdir)[0] for a in anh}
    res3 = {k: {s: {} for s in seeds} for k in CAU_HINH}
    res5 = {k: {s: {} for s in seeds} for k in CAU_HINH}
    anh_trang = {k: {s: 0 for s in seeds} for k in CAU_HINH}
    for s in seeds:
        R = raw(s)
        for a in anh:
            m = a["ma"]
            rf0 = [{"id": f"R{i}", "box": list(b["box"]), "score": b["score"]} for i, b in enumerate(R.get(m, []))]
            for k, (g, tk, gop) in CAU_HINH.items():
                t = G6.truy_vet_anh([], rf0, {"gate": g, "iom": cf["rf"]["iom"], "top_k": tk}, mask=masks[m],
                                    khe_px=khe[m] if gop else None, nms="iou", u2="iou")
                ub = [f["final_xywh"] for f in t["final"]]
                anh_trang[k][s] += int(len(ub) == 0)
                k3, _ = X82.cham(ub, refs[m], bd[m], no, score, tv, 0.3)
                k3["box"] = len(ub)
                k5, _ = X82.cham(ub, refs[m], bd[m], no, score, tv, 0.5)
                k5["box"] = len(ub)
                res3[k][s][m] = k3
                res5[k][s][m] = k5
        print(tap, "seed", s, "xong", flush=True)
    tat = [a["ma"] for a in anh]
    return {"n_anh": len(anh), "seeds": list(seeds),
            "iou03": {k: T.chi_so(res3[k], tat, seeds) for k in CAU_HINH},
            "iou05": {k: T.chi_so(res5[k], tat, seeds) for k in CAU_HINH},
            "anh_trang_tb": {k: float(np.mean(list(anh_trang[k].values()))) for k in CAU_HINH}}


def main():
    X82 = T._nap(next((ROOT / "experiments").glob("ALN-EXP-082_*/gop_moi.py")), "x082")
    G6 = X82._mod("ALN-EXP-046_*/g.py", "g046")
    from autoline import score
    from autoline import tim_vung as tv
    cf, cf_sha = G6._cau_hinh()
    assert cf["rf"]["nms"] == "iou" and cf["gpt"]["bat"] is False, "stage1_nhap.yaml không phải Hạng 1"
    bang = G6._bang_soi(cf)
    out = {"cau_hinh_sha": cf_sha, "cau_hinh": {k: {"gate": v[0], "top_k": v[1], "gop_dai": v[2]} for k, v in CAU_HINH.items()}}
    out["pilot"] = chay_tap(G6, X82, score, tv, cf, bang, "pilot")
    h = out["pilot"]["iou03"]["H1"]
    print("kiểm gốc pilot H1: R", h["R"], "thao tác", h["thao_tac_anh"], "(EXP-092: 0,421 · 3,39)", flush=True)
    assert abs(h["R"] - 0.421) <= 0.01 and abs(h["thao_tac_anh"] - 3.39) <= 0.02, "gốc lệch EXP-092 — dừng"
    out["q4"] = chay_tap(G6, X82, score, tv, cf, bang, "q4")
    for tap in ("pilot", "q4"):
        for k in CAU_HINH:
            d = out[tap]["iou03"][k]
            print(tap, k, {x: d[x] for x in ("R", "P", "F1", "box_anh", "xoa_anh", "ve_them_anh", "thao_tac_anh")},
                  "ảnh trắng", out[tap]["anh_trang_tb"][k], flush=True)
    (HERE / "ket_qua.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
