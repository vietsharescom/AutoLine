"""ALN-EXP-046 v0.7 §2B (QĐ 183 / 184 / 192) — ma trận NMS × U2: test viết trước code.
(1) B0 = mặc định = pipeline hiện hành (đã có ở test_truy_vet.py test 1) · (2) NMS IoU giữ box lồng · (3) U2 IoU giữ cả RF to và mảnh GPT
· (4) U2r-0.5 · (5) thước + audit thêm box · (7) đảo thứ tự."""
import importlib.util
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sp = importlib.util.spec_from_file_location("g046b", next((ROOT / "experiments").glob("ALN-EXP-046_*/g.py")))
G = importlib.util.module_from_spec(sp)
sp.loader.exec_module(G)

CF = {"gate": 0.3, "iom": 0.5, "top_k": 7}


def _fin(kq):
    return sorted(tuple(round(v, 3) for v in f["xyxy"]) for f in kq["final"])


def test_2_nms_iou_giu_box_long():
    rf = [{"id": "R0", "box": [100, 100, 40, 200], "score": 0.9}, {"id": "R1", "box": [110, 120, 10, 30], "score": 0.6}]
    assert len(G.truy_vet_anh([], rf, CF)["final"]) == 1                       # B0: IoMin = 1 → bỏ box nhỏ
    kq = G.truy_vet_anh([], rf, CF, nms="iou")
    assert next(r for r in kq["box"] if r["source_box_id"] == "R1")["after_gate_topk"] is True   # NMS IoU giữ box lồng
    assert len(kq["final"]) == 1                     # nhưng U2 IoMin (B1) vẫn bỏ nó (RF–RF cùng nguồn) — phát hiện: B1 ≈ B0 với box lồng
    assert len(G.truy_vet_anh([], rf, CF, nms="iou", u2="iou")["final"]) == 2   # B3 giữ cả hai
    rf2 = [{"id": "R0", "box": [100, 100, 40, 200], "score": 0.9}, {"id": "R1", "box": [102, 104, 40, 196], "score": 0.6}]
    kq2 = G.truy_vet_anh([], rf2, CF, nms="iou")
    assert len(kq2["final"]) == 1
    assert next(r for r in kq2["box"] if r["source_box_id"] == "R1")["drop_reason"] == "nms_iou"


def test_3_u2_iou_giu_ca_hai_ca_f060():
    gpt = [{"id": "G0", "box": [110, 120, 10, 30]}]
    rf = [{"id": "R0", "box": [100, 100, 40, 200], "score": 0.537}]
    assert len(G.truy_vet_anh(gpt, rf, CF)["final"]) == 1                      # B0: RF bị bỏ (F060)
    assert len(G.truy_vet_anh(gpt, rf, CF, u2="iou")["final"]) == 2
    gpt2 = [{"id": "G0", "box": [101, 101, 40, 198]}]
    kq = G.truy_vet_anh(gpt2, rf, CF, u2="iou")
    assert len(kq["final"]) == 1
    r = next(x for x in kq["box"] if x["source_box_id"] == "R0")
    assert r["drop_reason"] == "u2_iou_trung" and r["matched_source_box"] == "G0"


def test_4_u2r():
    gpt = [{"id": "G0", "box": [110, 120, 10, 30]}]
    kq = G.truy_vet_anh(gpt, [{"id": "R0", "box": [100, 100, 40, 200], "score": 0.6}], CF, u2="u2r")
    f = kq["final"]
    assert len(f) == 1 and f[0]["merge_parent_ids"] == ["R0"]
    assert next(x for x in kq["box"] if x["source_box_id"] == "G0")["drop_reason"] == "u2r_bo_manh_gpt"
    kq2 = G.truy_vet_anh(gpt, [{"id": "R0", "box": [100, 100, 40, 200], "score": 0.4}], CF, u2="u2r")
    assert kq2["final"][0]["merge_parent_ids"] == ["G0"]                       # RF điểm < 0,5 → như U2


def test_5_thuoc_audit():
    ref = {"P01": {"box": [{"lop": "long scratch", "muc": "light", "bbox": [0, 0, 10, 10]}], "bat_dinh": []}}
    them = {"P01": [[50, 50, 10, 40]]}
    moi = G.thuoc_audit(ref, them)
    assert len(moi["P01"]["box"]) == 2 and len(ref["P01"]["box"]) == 1          # không sửa đè thước gốc
    assert moi["P01"]["box"][1]["nguon"] == "audit_vet_chua_ve"


def test_7_dao_thu_tu():
    rng = random.Random(3)
    for _ in range(20):
        gpt = [{"id": f"G{i}", "box": [rng.uniform(0, 500), rng.uniform(0, 500), rng.uniform(5, 60), rng.uniform(20, 200)]} for i in range(4)]
        rf = [{"id": f"R{i}", "box": [rng.uniform(0, 500), rng.uniform(0, 500), rng.uniform(5, 60), rng.uniform(20, 200)],
               "score": round(rng.uniform(0.31, 0.9), 4)} for i in range(8)]
        for nms, u2 in (("iou", "iou"), ("iomin", "u2r")):
            a = _fin(G.truy_vet_anh(gpt, rf, CF, nms=nms, u2=u2))
            b = _fin(G.truy_vet_anh(list(reversed(gpt)), list(reversed(rf)), CF, nms=nms, u2=u2))
            assert len(a) == len(b)
