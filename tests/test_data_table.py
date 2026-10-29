"""Test scripts/data_table.py — bang kho du lieu luon moi (AIMS §13.2 D5). Canary: them / xoa / doi tep phai bi bat."""
import hashlib
import importlib.util
import json
from pathlib import Path

_spec = importlib.util.spec_from_file_location("data_table", Path(__file__).resolve().parent.parent / "scripts" / "data_table.py")
dt = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(dt)


def _make(root: Path):
    d = root / "data" / "raw" / "x"
    d.mkdir(parents=True)
    tep = []
    for name, data in (("a.jpg", b"aaa"), ("sub/b.json", b"{}")):
        p = d / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(data)
        tep.append({"path": name, "sha256": hashlib.sha256(data).hexdigest(), "bytes": len(data)})
    (d / "manifest_sha256.json").write_text(json.dumps({"usage": ["reference"], "tep": tep}), encoding="utf-8")
    (root / "configs").mkdir()
    (root / "configs" / "data_sources.yaml").write_text(
        "datasets:\n  - {id: ALN-DS-099, ten: x, path: data/raw/x, manifest: data/raw/x/manifest_sha256.json, so_tep: 2, usage: [reference]}\n"
        "  - {id: ALN-DS-098, ten: vang, path: data/raw/vang, manifest: data/raw/vang/manifest_sha256.json, so_tep: 5}\n"
        "chua_nhap:\n  - {ten: y, ly_do: tai mang}\nmodels: []\n", encoding="utf-8")
    return d


def test_khop_va_khong_co_tren_may(tmp_path):
    _make(tmp_path)
    res = dt.scan(tmp_path, deep=True)
    assert dt.issues(res) == []
    assert res["datasets"][1]["co_tren_may"] is False          # nguon khong co tren may: khong tinh la loi
    assert "ALN-DS-099" in dt.render(res) and "không có trên máy" in dt.render(res)


def test_bat_bien_dong(tmp_path):                                # canary D5: moi kieu bien dong deu bi bat
    d = _make(tmp_path)
    (d / "moi.jpg").write_bytes(b"x")
    assert any("thừa" in i for i in dt.issues(dt.scan(tmp_path)))
    (d / "moi.jpg").unlink()
    (d / "a.jpg").unlink()
    assert any("thiếu" in i for i in dt.issues(dt.scan(tmp_path)))
    (d / "a.jpg").write_bytes(b"aab")                            # cung co, khac noi dung -> chi --deep bat
    assert dt.issues(dt.scan(tmp_path)) == []
    assert any("sha256" in i for i in dt.issues(dt.scan(tmp_path, deep=True)))
    (d / "a.jpg").write_bytes(b"aaaa")
    assert any("đổi cỡ" in i for i in dt.issues(dt.scan(tmp_path)))


def test_usage_lech(tmp_path):
    d = _make(tmp_path)
    m = json.loads((d / "manifest_sha256.json").read_text(encoding="utf-8"))
    m["usage"] = ["train_candidate"]
    (d / "manifest_sha256.json").write_text(json.dumps(m), encoding="utf-8")
    assert any("usage" in i for i in dt.issues(dt.scan(tmp_path)))


def test_bang_cu_bo_qua_dong_thoi_gian():
    a = "x\nSinh lúc: 2026-10-29T10:00:00\ny\n"
    b = "x\nSinh lúc: 2026-10-30T11:00:00\ny\n"
    assert dt.body_without_stamp(a) == dt.body_without_stamp(b)
