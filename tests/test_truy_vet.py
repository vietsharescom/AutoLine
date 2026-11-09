"""ALN-EXP-046 v0.6 §3 — test 046A truy vết (viết TRƯỚC code, QĐ 109 / 178 / 182).

(1) truy vết cho đúng đầu ra như pipeline hiện hành (S0.lay_nhap → S0.gop_u2 → lọc mask → be_rong_soi.gop_vet_dai)
(2) box RF to chứa mảnh GPT → drop_reason = u2_rf_bi_gpt_chua, matched_source_box = mảnh GPT
(3) 2 box gộp → merge_parent_ids đủ 2 id
(4) L_s: vết có box ở bước trước, mất ở bước sau → đếm mất đúng 1
(5) ghép 1–1: 1 box máy chứa tâm 2 vết → chỉ 1 vết được biểu diễn, ghi ca nhiều-1; không đổi khi đảo thứ tự box
(6) tái dựng box C (Q4 seed 0) trùng o.json ≤ 0,5 px (cần dữ liệu thật — bỏ qua nếu thiếu)
(7) hàm thuần không đọc tệp
"""
import importlib.util
import random
import sys
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))


def _mod(glob, ten):
    sp = importlib.util.spec_from_file_location(ten, next((ROOT / "experiments").glob(glob)))
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


G = _mod("ALN-EXP-046_*/g.py", "g046")
S0 = _mod("ALN-EXP-027_*/s0.py", "s0_t")
from autoline import be_rong_soi as BR  # noqa: E402

CF = {"gate": 0.3, "iom": 0.5, "top_k": 7}
NO = (5, 0.25)


def _ngau_nhien(rng, n, w=1000, h=800):
    out = []
    for _ in range(n):
        x, y = rng.uniform(0, w - 80), rng.uniform(0, h - 200)
        out.append([x, y, rng.uniform(5, 80), rng.uniform(20, 200)])
    return out


def _pipeline_cu(gpt, rf, mask, khe_px, cf=CF):
    """Đúng chuỗi stage1_lo.nhap: lay_nhap (gate · iom · top_k) → gop_u2 → tâm trong mask → gop_vet_dai."""
    R = S0.lay_nhap([{"box": b, "score": s} for b, s in rf], gate=cf["gate"], iom=cf["iom"], top_k=cf["top_k"])
    U = S0.gop_u2({"a": [tuple(b) for b in gpt]}, {"a": R})["a"]
    giu = []
    for b in U:
        y, x = int(round(b[1] + b[3] / 2)), int(round(b[0] + b[2] / 2))
        if mask is None or (0 <= y < mask.shape[0] and 0 <= x < mask.shape[1] and mask[y, x]):
            giu.append([b[0], b[1], b[0] + b[2], b[1] + b[3]])
    if khe_px is None or len(giu) < 2:
        return sorted(tuple(round(v, 6) for v in b) for b in giu)
    return sorted(tuple(round(v, 6) for v in b) for b in BR.gop_vet_dai(giu, khe_px))


@pytest.mark.parametrize("seed", range(40))
def test_1_cung_dau_ra_pipeline_hien_hanh(seed):
    rng = random.Random(seed)
    gpt = _ngau_nhien(rng, rng.randint(0, 6))
    rf = [(b, round(rng.uniform(0.05, 0.9), 3)) for b in _ngau_nhien(rng, rng.randint(0, 15))]
    mask = np.zeros((800, 1000), bool)
    mask[:, 200:800] = True
    khe = rng.choice([None, 20.0, 35.0])
    kq = G.truy_vet_anh([{"id": f"G{i}", "box": b} for i, b in enumerate(gpt)],
                        [{"id": f"R{i}", "box": b, "score": s} for i, (b, s) in enumerate(rf)], CF, mask=mask, khe_px=khe)
    moi = sorted(tuple(round(v, 6) for v in f["xyxy"]) for f in kq["final"])
    assert moi == _pipeline_cu(gpt, rf, mask, khe)


def test_2_rf_to_chua_manh_gpt():
    gpt = [{"id": "G0", "box": [110, 120, 10, 30]}]
    rf = [{"id": "R0", "box": [100, 100, 40, 200], "score": 0.537}]
    kq = G.truy_vet_anh(gpt, rf, CF)
    r = next(x for x in kq["box"] if x["source_box_id"] == "R0")
    assert r["drop_reason"] == "u2_rf_bi_gpt_chua"
    assert r["matched_source_box"] == "G0"
    assert r["after_gate_topk"] and not r["after_u2"]


def test_3_merge_parent_ids():
    gpt = [{"id": "G0", "box": [100, 100, 20, 100]}, {"id": "G1", "box": [102, 210, 20, 100]}]
    kq = G.truy_vet_anh(gpt, [], CF, khe_px=20.0)
    assert len(kq["final"]) == 1
    assert sorted(kq["final"][0]["merge_parent_ids"]) == ["G0", "G1"]
    assert all(x["after_long_merge"] == kq["final"][0]["id"] for x in kq["box"])


def test_4_ls_mat_dung_1():
    refs = [{"id": "v0", "box": [100, 100, 20, 100]}, {"id": "v1", "box": [500, 100, 20, 100]}]
    buoc = {"raw_input": [[100, 100, 20, 100], [500, 100, 20, 100]], "u2": [[100, 100, 20, 100]]}
    ls = G.mat_theo_buoc(buoc, refs, NO, thu_tu=("raw_input", "u2"))
    assert ls["iou"]["raw_input"]["bieu_dien"] == 2
    assert ls["iou"]["u2"]["bieu_dien"] == 1
    assert ls["iou"]["u2"]["mat"] == ["v1"]
    assert ls["tam"]["u2"]["mat"] == ["v1"]


def test_5_ghep_1_1_nhieu_1():
    refs = [{"id": "v0", "box": [100, 100, 20, 40]}, {"id": "v1", "box": [100, 150, 20, 40]}]
    may = [[95, 95, 30, 100]]
    a = G.bieu_dien(may, refs, NO)
    assert len(a["tam"]) <= 1 and len(a["iou"]) <= 1
    assert a["nhieu_1"] == 1
    may2 = [[95, 95, 30, 100], [300, 300, 10, 10]]
    b1, b2 = G.bieu_dien(may2, refs, NO), G.bieu_dien(list(reversed(may2)), refs, NO)
    assert (b1["iou"], b1["tam"], b1["nhieu_1"]) == (b2["iou"], b2["tam"], b2["nhieu_1"])


def test_6_tai_dung_c_trung_o_json():
    o = ROOT / "runs/ALN-EXP-045/o.json"
    if not o.exists() or not (ROOT / "runs/ALN-EXP-032/q4/preds/p23_hydro1_s0.json").exists():
        pytest.skip("thiếu dữ liệu thật (runs/ ngoài git)")
    kq = G.doi_chieu_c()
    assert kq["tong"] > 0
    assert kq["khop"] == kq["tong"], kq["khong_khop"][:5]


def test_7_ham_thuan_khong_doc_tep(monkeypatch):
    def cam(*a, **k):
        raise AssertionError("hàm thuần không được mở tệp")
    monkeypatch.setattr("builtins.open", cam)
    monkeypatch.setattr(Path, "read_text", cam)
    monkeypatch.setattr(Path, "read_bytes", cam)
    G.truy_vet_anh([{"id": "G0", "box": [1, 1, 5, 5]}], [{"id": "R0", "box": [0, 0, 9, 9], "score": 0.5}], CF, khe_px=10.0)
    G.bieu_dien([[0, 0, 5, 5]], [{"id": "v", "box": [0, 0, 5, 5]}], NO)
    G.mat_theo_buoc({"raw_input": [[0, 0, 5, 5]]}, [{"id": "v", "box": [0, 0, 5, 5]}], NO, thu_tu=("raw_input",))
