"""ALN-135 — test chọn tập E2 / E3 (scripts/chon_e2_e3.py) trên kho giả."""
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import chon_e2_e3 as c  # noqa: E402

REG = {"gold": {"new_inspection_09", "new_inspection_14"}, "quarantined": {"old_old_defect_folder"}, "released": set()}


def _ten(run, frame, nhan="anomaly"):
    return f"val_{nhan}_new_inspection_{run:02d}_unspecified_f{frame:08d}_000001"


def _kho(so_run=14, moi_run=8, buoc=100):
    tep = []
    for run in range(20, 20 + so_run):
        for i in range(moi_run):
            nhan = "anomaly" if i % 2 else "normal"
            tep.append({"path": f"{'anomaly' if i % 2 else 'good'}/{_ten(run, 1000 + i * buoc, nhan)}.jpg", "sha256": f"{run}{i}"})
    tep.append({"path": f"anomaly/{_ten(9, 5000)}.jpg", "sha256": "gold"})                 # video gold
    return c.dong_kho(tep, REG)


def test_bo_video_gold_va_cach_ly():
    kho = _kho()
    assert all(r["video"] not in REG["gold"] for r in kho)
    assert len(kho) == 14 * 8


def test_loai_anh_gan_tham_chieu():
    kho = _kho()
    ref = {_ten(20, 1000, "normal")}
    kho.append({**kho[0], "stem": "x", "image_id": "x", "frame": 1025})              # cùng run, cách 25 khung → loại
    con, bi = c.loai_gan(kho, ref)
    assert all(not (r["run"] == "inspection_20" and abs(r["frame"] - 1000) <= 30) for r in con)
    assert bi == 2


def test_chon_dung_luat():
    kho = _kho()
    e2, e3 = c.chon([dict(r) for r in kho])
    assert len(e2) == 10 and len(e3) == 20
    tom = c.kiem(e2, e3, {r["stem"] for r in kho}, set(), REG)
    assert tom["e3_video"] >= 8 and tom["e2_video"] == 10


def test_tat_dinh_theo_seed():
    kho = _kho()
    a = c.chon([dict(r) for r in kho], seed=1)
    b = c.chon([dict(r) for r in kho], seed=1)
    assert [r["stem"] for r in a[0] + a[1]] == [r["stem"] for r in b[0] + b[1]]


def test_kiem_bat_cung_cum_va_gan():
    kho = _kho()
    e2, e3 = c.chon([dict(r) for r in kho])
    gan = dict(e3[0], stem="gan", frame=e3[0]["frame"] + 10)
    with pytest.raises(SystemExit):
        c.kiem(e2, e3 + [gan], {r["stem"] for r in kho} | {"gan"}, set(), REG)


def test_kiem_bat_cung_cum_toan_kho():                           # CA-027: cum gom tren TOAN kho — anh cach pilot > 30 khung van cung cum qua chuoi
    kho = _kho()
    e2, e3 = c.chon([dict(r) for r in kho])
    cum = {r["stem"]: f"rieng_{i}" for i, r in enumerate(e2 + e3)}
    cum[e3[0]["stem"]] = cum["P_ref"] = "chung"
    with pytest.raises(SystemExit, match="cùng cụm \\(toàn kho\\)"):
        c.kiem(e2, e3, {r["stem"] for r in kho}, {"P_ref"}, REG, cum_toan_kho=cum)
    del cum["P_ref"]
    assert c.kiem(e2, e3, {r["stem"] for r in kho}, {"P_ref"}, REG, cum_toan_kho=cum)["e3_anh"] == 20


@pytest.mark.skipif(not (ROOT / "data/raw/linevue/manifest_sha256.json").exists(), reason="khong co kho LineVue")
def test_ca027_danh_sach_that_bi_bat():                          # danh sach E3 da khoa (8489faa9) vi pham luat moi dung 2 anh
    import json
    from autoline import leak_guard
    cum = {s: r["linevue_cluster_id"] for s, r in leak_guard.lv_clusters(ROOT / "data/raw/linevue/manifest_sha256.json").items()}
    pl = {Path(x["path"]).stem for x in json.loads((ROOT / "runs/ALN-044/pilot/danh_sach.json").read_text(encoding="utf-8"))["anh"]}
    e3 = json.loads((ROOT / "runs/ALN-135/e2_e3_danh_sach.json").read_text(encoding="utf-8"))["e3"]
    dinh = sorted(x["ma"] for x in e3 if cum.get(Path(x["path"]).stem) in {cum.get(s) for s in pl})
    assert dinh == ["E3-02", "E3-07"]


def test_thieu_anh_thi_dung():
    with pytest.raises(SystemExit):
        c.chon([dict(r) for r in _kho(so_run=3, moi_run=2)])
