"""ALN-EXP-106 §5c (QĐ 273) — đặc trưng A không thiên cỡ · z hoá · kNN không thấy video chấm · precision@k · (X0, G1, 7) = Hạng 1.
Ảnh tổng hợp, không đọc tệp dữ liệu."""
import importlib.util
import random
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts"))


def _nap(glob, ten):
    p = next((ROOT / "experiments").glob(glob))
    sp = importlib.util.spec_from_file_location(ten, p)
    m = importlib.util.module_from_spec(sp)
    sys.path.insert(0, str(p.parent))
    sys.modules[ten] = m
    sp.loader.exec_module(m)
    return m


G = _nap("ALN-EXP-046_*/g.py", "g046_t106")
X8 = _nap("ALN-EXP-108_*/xh108.py", "xh108_t106")
T = _nap("ALN-EXP-106_*/xh106.py", "xh106_t")
import stage1_lo as SL  # noqa: E402


def test_x0_g1_la_hang1():
    rd = random.Random(273)
    for _ in range(80):
        rf = [{"id": f"R{i}", "box": [rd.uniform(0, 400), rd.uniform(0, 400), rd.uniform(5, 120), rd.uniform(5, 120)],
               "score": round(rd.uniform(0.01, 0.95), 3)} for i in range(rd.randint(0, 30))]
        moi = X8.ap_cau_hinh(G, rf, {b["id"]: b["score"] for b in rf}, "G1", 7)
        R = {"a": SL.lay_nhap_iou(rf, gate=0.3, nguong=0.5, top_k=7)}
        assert sorted(tuple(round(v, 6) for v in b) for b in moi) == sorted(tuple(round(v, 6) for v in b) for b in SL.gop_u2_iou({"a": []}, R)["a"])


def test_mat_do_khong_thien_co():
    # vết pixel rải đều mỗi 10 px → box nhỏ và box to cùng mật độ
    vet = [{"tam_xy": [x + 5, y + 5], "ti_le_tuong_phan": 0.3, "so_px": 20} for x in range(0, 400, 10) for y in range(0, 400, 10)]
    a = T.dac_trung_a([0, 0, 40, 40], 0.5, vet, 10.0)
    b = T.dac_trung_a([0, 0, 200, 200], 0.5, vet, 10.0)
    assert abs(a["mat_do_vet"] - b["mat_do_vet"]) < 1e-9 and abs(a["ti_le_dt_vet"] - b["ti_le_dt_vet"]) < 1e-9
    assert a["p1"] == b["p1"] == 0.3


def test_z_hoa():
    assert T.z_hoa(None, [1, 2, 3]) == 0.0 and T.z_hoa(5.0, []) == 0.0
    assert T.z_hoa(2.0, [1, 2, 3]) == 0.0 and T.z_hoa(4.0, [1, 2, 3]) > 0


def test_knn_va_khong_thay_video_cham():
    rd = np.random.default_rng(0)
    E = rd.normal(size=(60, 8))
    E /= np.linalg.norm(E, axis=1, keepdims=True)
    y = (E[:, 0] > 0).astype(int)
    s = T.knn_diem(E[:10], E[10:], y[10:])
    assert s.shape == (10,) and ((s >= 0) & (s <= 1)).all()
    # cham_diem: điểm box video chấm không đổi khi đổi nhãn của chính video đó (kho không chứa video chấm)
    H = []
    for i in range(60):
        H.append({"id": f"b{i}", "video": f"v{i % 3}", "y": int(y[i]), "hoc": True, "rf": float(rd.random()),
                  **{k: float(rd.random()) for k in T.DA if k != "rf"}, **{k: float(rd.normal()) for k in T.DB}})
    D = {"hang": H, "E": E}
    cham = [i for i in range(60) if H[i]["video"] == "v0"]
    hoc = [i for i in range(60) if H[i]["video"] != "v0"]
    a = T._cd(D, hoc, cham, "LABC")
    for i in cham:
        H[i]["y"] = 1 - H[i]["y"]
    assert T._cd(D, hoc, cham, "LABC") == a


def test_prec_at_k():
    rows = [{"seed": 0, "ma": "a", "id": f"x{i}", "y": int(i < 2), "co_vet": True} for i in range(10)]
    diem = {f"x{i}": 10 - i for i in range(10)}
    assert T.prec_at_k(rows, diem, k=2) == 1.0 and abs(T.prec_at_k(rows, diem, k=4) - 0.5) < 1e-9
