"""ALN-EXP-119 §6 — đường recall@k (bỏ gate, tắt gộp dài): k = 7 · 10 · 15 · 20 · 30 · 50 · không giới hạn.
Trả lời tư vấn GPT (Andy Tin #1580, GPT.md §4.2): defect đúng đứng ở thứ hạng nào — tầng "xem thêm" top-15 / 30 lấy lại bao nhiêu vết, tốn bao nhiêu xoá.

    python experiments/ALN-EXP-119_20261114_BO_LUAT_XOA_NHAP/tv119b.py
Ra: ket_qua_recall_k.json
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import tv119 as V  # noqa: E402

V.CAU_HINH = {f"k{k if k else 'khong'}": (None, k, False) for k in (7, 10, 15, 20, 30, 50, None)}


def main():
    T = V.T
    X82 = T._nap(next((V.ROOT / "experiments").glob("ALN-EXP-082_*/gop_moi.py")), "x082")
    G6 = X82._mod("ALN-EXP-046_*/g.py", "g046")
    from autoline import score
    from autoline import tim_vung as tv
    cf, cf_sha = G6._cau_hinh()
    bang = G6._bang_soi(cf)
    out = {"cau_hinh_sha": cf_sha, "cau_hinh": {k: {"gate": None, "top_k": v[1], "gop_dai": False} for k, v in V.CAU_HINH.items()}}
    out["pilot"] = V.chay_tap(G6, X82, score, tv, cf, bang, "pilot")
    b7 = out["pilot"]["iou03"]["k7"]
    assert abs(b7["R"] - 0.5263) <= 0.005, "k7 lệch cấu hình B của EXP-119 — dừng"
    out["q4"] = V.chay_tap(G6, X82, score, tv, cf, bang, "q4")
    for t in ("pilot", "q4"):
        for k in V.CAU_HINH:
            d = out[t]["iou03"][k]
            print(t, k, {x: d[x] for x in ("R", "P", "box_anh", "xoa_anh", "ve_them_anh", "thao_tac_anh")}, flush=True)
    (HERE / "ket_qua_recall_k.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
