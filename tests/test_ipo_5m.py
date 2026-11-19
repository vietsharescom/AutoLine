"""QĐ 388 · AIMS §16 (Andy Tin #2537): mọi notebook phân tích trong notebooks/ (trừ mẫu `_…`) phải có ma trận IPO × 5M
đủ 15 ô (không "…", không trống) + ô kiểm kê + ô kiểm đầu vào. Ép bằng test để không dựa vào trí nhớ AI."""
import json
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
NB = sorted(p for p in (ROOT / "notebooks").glob("*.ipynb") if not p.name.startswith("_"))
M5 = ("Material", "Method", "Machine", "Money", "Man")
HANG = ("A Input", "B Process", "C Output")


def _o(nb, id_):
    return next((c for c in nb["cells"] if c.get("id") == id_), None)


def _kiem(nb: dict) -> list[str]:
    loi = []
    c = _o(nb, "ipo-5m")
    if c is None:
        return ["thiếu ô id 'ipo-5m'"]
    t = "".join(c["source"])
    hdr = next((l for l in t.splitlines() if l.startswith("|") and "Material" in l), "")
    loi += [f"thiếu cột {m}" for m in M5 if m not in hdr]
    for h in HANG:
        dong = next((l for l in t.splitlines() if l.startswith("|") and h in l), None)
        if dong is None:
            loi.append(f"thiếu hàng {h}")
            continue
        o = [x.strip() for x in dong.strip().strip("|").split("|")][1:]
        if len(o) != 5:
            loi.append(f"{h}: {len(o)} ô, cần 5")
        loi += [f"{h} · {M5[i]}: ô trống / '…'" for i, x in enumerate(o[:5]) if not x or re.fullmatch(r"[.…\s]*", x)]
    if _o(nb, "kiem-ke") is None:
        loi.append("thiếu ô 'kiem-ke' (kiểm kê tự động)")
    if not any((x.get("id") or "").startswith("kiem-") and x.get("id") != "kiem-ke" for x in nb["cells"]):
        loi.append("thiếu ô kiểm đầu vào (id 'kiem-…')")
    return loi


def test_mau_co_khung():
    nb = json.loads((ROOT / "notebooks/_mau_ipo_5m.ipynb").read_text(encoding="utf-8"))
    loi = _kiem(nb)
    assert all("'…'" in x for x in loi), loi                 # mẫu chỉ được thiếu NỘI DUNG ô, đủ khung


def test_kiem_bat_o_trong():
    nb = json.loads((ROOT / "notebooks/_mau_ipo_5m.ipynb").read_text(encoding="utf-8"))
    assert len([x for x in _kiem(nb) if "'…'" in x]) == 15


def test_tu_khoa_mo_rong_tu_cay_lop():
    """Andy Tin #2538: từ khoá chính lấy từ cây lớp, không đoán tay — xước phải gồm tên Hydro, LineVue, GPT, tiếng Việt."""
    import sys
    sys.path.insert(0, str(ROOT / "scripts"))
    import kiem_ke
    mr = kiem_ke.tu_khoa_mo_rong("LONG_SCRATCH")
    for t in ("long scratch", "gouge_nick", "scratch", "xước"):
        assert t in mr["chinh"], (t, mr["chinh"])
    assert not any("[" in x for x in mr["chinh"]), "danh sách gốc từ GPT chưa được tách"
    assert mr["phu_chi_tieu"], "thiếu chỉ tiêu đo của lớp (machine_spec)"


@pytest.mark.parametrize("p", NB, ids=[p.name for p in NB])
def test_notebook_du_ipo_5m(p):
    loi = _kiem(json.loads(p.read_text(encoding="utf-8")))
    assert not loi, f"{p.name}: " + " · ".join(loi)
