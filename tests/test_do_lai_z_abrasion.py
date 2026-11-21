"""Tin #2732: đo lại z_canh / z_nham mài mòn — z theo nền cùng video, AUC đúng chiều, ngưỡng đã ghi machine_spec (không GE20 vẽ mù)."""
import sys
from pathlib import Path

import numpy as np
import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import do_lai_z_abrasion as Z  # noqa: E402


def test_khong_dung_kho_ve_mu():
    assert "GE20" not in Z.LO


def test_auc_dung_chieu():
    assert Z.auc([3, 4, 5], [0, 1, 2]) == 1.0 and Z.auc([0, 1, 2], [3, 4, 5]) == 0.0


def test_zhoa_theo_video():
    r = [{"video": "v", "vung": {m: 10.0 for m in Z.CHI}, "nen": [{m: float(i) for m in Z.CHI} for i in range(11)]}]
    z = Z.zhoa(r)[0]["vung"]["z_canh"]
    assert np.isclose(z, (10 - 5) / (np.median(np.abs(np.arange(11) - 5)) * 1.4826))


def test_nguong_ghi_machine_spec():
    ms = yaml.safe_load((ROOT / "configs/ref018_v3/machine_spec.yaml").read_text(encoding="utf-8"))
    ds = ms if isinstance(ms, list) else next(v for v in ms.values() if isinstance(v, list))
    for fid in ("ABRASION.z_canh", "ABRASION.z_nham"):
        f = next(x for x in ds if isinstance(x, dict) and x.get("feature_id") == fid)
        assert f["chung"]["nguong_z"] == 1.0
