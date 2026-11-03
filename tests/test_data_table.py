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


def test_excel_cu_bi_bat(tmp_path):                             # canary D5 (Andy tin #159): Excel thieu / lech sha kho -> bang cu
    from openpyxl import Workbook
    _make(tmp_path)
    body = dt.render(dt.scan(tmp_path))
    assert dt.xlsx_stale(tmp_path, body)                          # chua co Excel
    wb = Workbook(); ws = wb.active; ws.title = dt.XLSX_SHA_CELL[0]
    ws[dt.XLSX_SHA_CELL[1]] = dt.body_sha(body)
    wb.save(tmp_path / dt.XLSX_REL)
    assert not dt.xlsx_stale(tmp_path, body)                      # khop
    (tmp_path / "data" / "raw" / "x" / "moi.jpg").write_bytes(b"x")
    m = tmp_path / "data" / "raw" / "x" / "manifest_sha256.json"   # du lieu doi -> noi dung bang doi -> sha lech
    j = json.loads(m.read_text(encoding="utf-8")); j["tep"].append({"path": "moi.jpg", "sha256": "0", "bytes": 1})
    m.write_text(json.dumps(j), encoding="utf-8")
    assert dt.xlsx_stale(tmp_path, dt.render(dt.scan(tmp_path)))


def _anh(f, lab="anomaly"):
    return f"{lab}/val_{lab}_new_inspection_05_unspecified_f{f:08d}_{f:06d}.jpg"


def _make_bo_nhan(root: Path, loai=None):
    """Kho LineVue gia + 2 bo nhan (train / gold). Chuoi khung gold 100 -> kho 120 -> pilot 145: cung cum (gap 30) du 145 - 100 = 45 > 30."""
    kho = root / "data" / "raw" / "linevue"
    tep = []
    for f in (100, 120, 145, 500, 900):
        p = kho / _anh(f)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(str(f).encode())
        tep.append({"path": _anh(f), "sha256": hashlib.sha256(str(f).encode()).hexdigest(), "bytes": len(str(f))})
    (kho / "manifest_sha256.json").write_text(json.dumps({"usage": ["reference"], "tep": tep}), encoding="utf-8")
    sha = {t["path"]: t["sha256"] for t in tep}
    runs = root / "runs"
    (runs / "A" / "cvat").mkdir(parents=True)
    ds_t = {"anh": [{"ma": "P1", "path": _anh(145), "sha256": sha[_anh(145)], "video": "new_inspection_05"},
                    {"ma": "P2", "path": _anh(500), "sha256": sha[_anh(500)], "video": "new_inspection_05"}]}
    ds_g = {"e3": [{"ma": "G1", "path": _anh(100), "sha256": sha[_anh(100)], "video": "new_inspection_05", "frame": 100}]}
    nh_t = {"anh": {"P1": {"box": [{"lop": "crushed"}]}, "P2": {"box": [{"lop": "deposit"}, {"lop": "crushed"}]}}}
    nh_g = {"anh": {"G1": {"box": [{"lop": "long scratch"}]}}}
    out = {}
    for ten, obj in (("A/ds_t.json", ds_t), ("A/ds_g.json", ds_g), ("A/cvat/t_khoa_1.json", nh_t), ("A/cvat/g_khoa_1.json", nh_g)):
        b = json.dumps(obj).encode()
        (runs / ten).write_bytes(b)
        out[ten] = hashlib.sha256(b).hexdigest()
    lk = f", loai_khoi_train: [{', '.join(loai)}], ly_do_loai: thu" if loai else ""
    (root / "configs").mkdir(exist_ok=True)
    (root / "configs" / "data_sources.yaml").write_text(
        "datasets:\n  - {id: ALN-DS-003, ten: linevue, path: data/raw/linevue, manifest: data/raw/linevue/manifest_sha256.json, so_tep: 5, usage: [reference]}\n"
        "models: []\nbo_nhan:\n"
        f"  - {{id: t, ten: pilot, vai_tro: train, danh_sach: runs/A/ds_t.json, danh_sach_sha256: {out['A/ds_t.json']}, "
        f"nhan: runs/A/cvat/t_khoa_1.json, nhan_sha256: {out['A/cvat/t_khoa_1.json']}{lk}}}\n"
        f"  - {{id: g, ten: gold, vai_tro: gold, danh_sach: runs/A/ds_g.json, khoa_ds: e3, danh_sach_sha256: {out['A/ds_g.json']}, "
        f"nhan: runs/A/cvat/g_khoa_1.json, nhan_sha256: {out['A/cvat/g_khoa_1.json']}}}\n", encoding="utf-8")
    return out


def test_bo_nhan_dem_dung(tmp_path):                             # CA-028: bo nhan vao bang
    _make_bo_nhan(tmp_path, loai=["P1"])
    res = dt.scan(tmp_path)
    assert dt.issues(res) == []
    bn = {s["id"]: s for s in res["bo_nhan"]["bo"]}
    assert bn["t"]["so_anh"] == 2 and bn["t"]["so_box"] == 3 and bn["t"]["lop"] == {"crushed": 2, "deposit": 1}
    assert bn["g"]["so_anh"] == 1 and bn["g"]["so_box"] == 1
    md = dt.render(res)
    assert "## Bộ nhãn" in md and "## Kiểm rò theo cụm khung" in md


def test_ro_cum_bi_bat(tmp_path):                                # QĐ 114: anh train cung CUM gold (noi qua anh kho) -> bien dong
    _make_bo_nhan(tmp_path)
    res = dt.scan(tmp_path)
    assert any("RÒ" in i and "P1" in i for i in dt.issues(res))
    assert not any("P2" in i for i in dt.issues(res))             # P2 khac cum: khong chan nham
    ro = res["bo_nhan"]["ro"]
    assert [(r["gold"], r["anh"], r["delta_khung"]) for r in ro] == [("G1", "P1", 45)]


def test_ro_cum_da_loai_khong_loi(tmp_path):
    _make_bo_nhan(tmp_path, loai=["P1"])
    ro = dt.scan(tmp_path)["bo_nhan"]["ro"]
    assert ro and ro[0]["trang_thai"].startswith("loại khỏi train")


def test_bo_nhan_sha_doi_va_tep_khoa_chua_dang_ky(tmp_path):     # canary D5: doi nhan / them tep khoa moi -> bien dong
    _make_bo_nhan(tmp_path, loai=["P1"])
    p = tmp_path / "runs" / "A" / "cvat" / "t_khoa_1.json"
    p.write_text(p.read_text(encoding="utf-8") + " ", encoding="utf-8")
    assert any("sha256" in i for i in dt.issues(dt.scan(tmp_path)))
    _make_bo_nhan(tmp_path / "x", loai=["P1"])
    (tmp_path / "x" / "runs" / "A" / "cvat" / "moi_khoa_2.json").write_text("{}", encoding="utf-8")
    assert any("chưa đăng ký" in i for i in dt.issues(dt.scan(tmp_path / "x")))


def test_bang_cu_bo_qua_dong_thoi_gian():
    a = "x\nSinh lúc: 2026-10-29T10:00:00\ny\n"
    b = "x\nSinh lúc: 2026-10-30T11:00:00\ny\n"
    assert dt.body_without_stamp(a) == dt.body_without_stamp(b)
