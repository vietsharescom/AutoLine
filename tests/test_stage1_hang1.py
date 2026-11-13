"""QĐ 268 — nháp Stage 1 Hạng 1 (B3 chỉ RF): stage1_lo.lay_nhap_iou + gop_u2_iou phải cho đúng box như chuỗi đã đo ở
EXP-092 (EXP-046 g.truy_vet_anh nms="iou", u2="iou", GPT rỗng) — và configs/stage1_nhap.yaml phải là Hạng 1."""
import importlib.util
import random
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts"))
import stage1_lo as SL  # noqa: E402


def _g046():
    p = next((ROOT / "experiments").glob("ALN-EXP-046_*/g.py"))
    sp = importlib.util.spec_from_file_location("g046_test", p)
    m = importlib.util.module_from_spec(sp)
    sys.path.insert(0, str(p.parent))
    sp.loader.exec_module(m)
    return m


def _rf_ngau_nhien(rd, n):
    out = []
    for i in range(n):
        x, y = rd.uniform(0, 400), rd.uniform(0, 400)
        w, h = rd.uniform(5, 200), rd.uniform(5, 200)
        if i % 4 == 0 and out:                                  # box nhỏ nằm trong box to (chỗ IoU ≠ IoMin)
            b = out[-1]["box"]
            x, y, w, h = b[0] + b[2] * 0.2, b[1] + b[3] * 0.2, b[2] * 0.3, b[3] * 0.3
        out.append({"id": f"R{i}", "box": [x, y, w, h], "score": round(rd.uniform(0.05, 0.95), 3)})
    return out


def test_hang1_khop_exp092():
    G = _g046()
    rd = random.Random(20261113)
    for k in range(200):
        rf = _rf_ngau_nhien(rd, rd.randint(0, 25))
        cf = {"gate": 0.3, "iom": 0.5, "top_k": 7}
        ref = [tuple(f["final_xywh"]) for f in G.truy_vet_anh([], rf, cf, mask=None, khe_px=None, nms="iou", u2="iou")["final"]]
        R = {"a": SL.lay_nhap_iou(rf, gate=0.3, nguong=0.5, top_k=7)}
        moi = [tuple(b) for b in SL.gop_u2_iou({"a": []}, R)["a"]]
        assert len(moi) == len(ref), f"lệch số box ở mẫu {k}"
        for a, b in zip(sorted(moi), sorted(ref)):              # final_xywh đổi qua xyxy → lệch làm tròn ~1e-13 px
            assert all(abs(u - v) < 1e-6 for u, v in zip(a, b)), f"lệch box ở mẫu {k}"


def test_cau_hinh_la_hang1():
    cf = yaml.safe_load((ROOT / "configs/stage1_nhap.yaml").read_text(encoding="utf-8"))
    assert cf["gpt"]["bat"] is False
    assert cf["rf"]["nms"] == "iou" and cf["rf"]["iom"] == 0.5 and cf["rf"]["gate"] == 0.3 and cf["rf"]["top_k"] == 7
    assert cf["gop"]["luat"] == "u2_iou"
    assert cf["loc_dai_cap_k_px"] == 8 and cf["gop_vet_dai"]["khe_soi"] == 0.5
