"""run_exp (AIMS_MANUAL §13.1 E2–E3 + ALN-FID-005 v1.3 §3.3, canary 005.R1–R5, T6): tu choi khi chua APPROVED; luot nguyen tu, khong ghi de, chiu crash."""
import hashlib
import importlib.util
import json
import subprocess
import sys
from importlib import metadata
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
_spec = importlib.util.spec_from_file_location("run_exp", ROOT / "scripts" / "run_exp.py")
rx = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(rx)
CODE = "ALN-EXP-001"
OK = [sys.executable, "-c", "print('ok-run')"]


def _exp(tmp_path, status):
    d = tmp_path / "experiments" / "ALN-EXP-001_20261015_X"
    d.mkdir(parents=True)
    (d / "README.md").write_text(f"# t\nID: ALN-EXP-001 | Version: v1.0 | Status: {status} | Date: 2026-10-15\nTruy vết: SRS-P1-002\n", encoding="utf-8")
    return d


def _info(tmp_path, run_id):
    return json.loads((tmp_path / "runs" / CODE / f"run-{run_id}" / "RUN_INFO.json").read_text(encoding="utf-8"))


def _sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def test_refuses_when_not_approved(tmp_path):
    d = _exp(tmp_path, "DRAFT")
    assert rx.run(CODE, OK, tmp_path) == 3
    assert not (d / "RUN_INFO.json").exists() and not (tmp_path / "runs").exists()


def test_approved_runs_and_writes_run_info(tmp_path):
    d = _exp(tmp_path, "APPROVED")
    assert rx.run(CODE, OK, tmp_path, run_id="a") == 0
    info = json.loads((d / "RUN_INFO.json").read_text(encoding="utf-8"))
    assert info["exit_code"] == 0 and info["exp"] == CODE and info["started_utc"] and info["ended_utc"]
    assert info["status"] == "COMPLETED" and info["run_id"] == "a" and info["parent_run_id"] is None
    assert "ok-run" in (tmp_path / "runs" / CODE / "run-a" / "stdout.log").read_text(encoding="utf-8")
    assert info["log"] == f"runs/{CODE}/run-a/stdout.log"


def test_exit_khac_0_la_failed(tmp_path):
    _exp(tmp_path, "APPROVED")
    assert rx.run(CODE, [sys.executable, "-c", "raise SystemExit(7)"], tmp_path, run_id="a") == 7
    assert _info(tmp_path, "a")["status"] == "FAILED" and rx.run_state(tmp_path / "runs" / CODE / "run-a") == "FAILED"


def test_lenh_khong_chay_duoc_la_failed(tmp_path):
    _exp(tmp_path, "APPROVED")
    assert rx.run(CODE, ["khong_co_lenh_nay_xyz"], tmp_path, run_id="a") != 0
    assert _info(tmp_path, "a")["status"] == "FAILED"


def test_ma_luot_mac_dinh_khong_trung(tmp_path):
    a, b = rx.new_run_id(), rx.new_run_id()
    assert a != b and rx.RUN_ID.fullmatch(a)


@pytest.mark.parametrize("sai", ["../x", "a/b", "a\\b", "", "A B", "."])
def test_ma_luot_sai_dinh_dang(tmp_path, sai):
    _exp(tmp_path, "APPROVED")
    assert rx.run(CODE, OK, tmp_path, run_id=sai) == 2
    assert not (tmp_path / "runs").exists()


# ---------------------------------------------------------------- R1 khong ghi de
def test_t005_R1_chay_lai_tu_choi_tep_cu_khong_doi(tmp_path):
    d = _exp(tmp_path, "APPROVED")
    assert rx.run(CODE, OK, tmp_path, run_id="a") == 0
    r = tmp_path / "runs" / CODE / "run-a"
    cu = {p: _sha(p) for p in (r / "RUN_INFO.json", r / "stdout.log", d / "RUN_INFO.json")}
    assert rx.run(CODE, [sys.executable, "-c", "print('lan-2')"], tmp_path, run_id="a") == rx.REFUSED
    assert {p: _sha(p) for p in cu} == cu


def test_t005_R1_chay_lai_ma_luot_khac_khong_khai_cha(tmp_path):
    _exp(tmp_path, "APPROVED")
    assert rx.run(CODE, OK, tmp_path, run_id="a") == 0
    assert rx.run(CODE, OK, tmp_path, run_id="b") == rx.REFUSED
    assert not (tmp_path / "runs" / CODE / "run-b").exists()


def test_t005_R1_khong_co_co_ghi_de():
    for co in ("--force", "--overwrite", "--resume", "--ghi-de"):
        assert rx.main([CODE, co, "--", "x"]) == 2
    assert not {"force", "overwrite", "resume"} & set(rx.run.__code__.co_varnames)


def test_t005_R1_luot_con_khong_ghi_de_run_info_thi_nghiem(tmp_path):
    d = _exp(tmp_path, "APPROVED")
    rx.run(CODE, OK, tmp_path, run_id="a")
    cu = _sha(d / "RUN_INFO.json")
    assert rx.run(CODE, OK, tmp_path, run_id="b", parent_run_id="a") == 0
    assert _sha(d / "RUN_INFO.json") == cu and (d / "RUN_INFO_b.json").is_file()


# ---------------------------------------------------------------- R2 2 tien trinh
def test_t005_R2_hai_tien_trinh_mot_thanh_cong(tmp_path):
    _exp(tmp_path, "APPROVED")
    cmd = [sys.executable, str(ROOT / "scripts" / "run_exp.py"), CODE, "--root", str(tmp_path), "--run-id", "dua", "--", sys.executable, "-c", "import time; time.sleep(0.5)"]
    ps = [subprocess.Popen(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL) for _ in range(4)]
    codes = sorted(p.wait(60) for p in ps)
    assert codes.count(0) == 1 and codes.count(rx.REFUSED) == 3
    assert _info(tmp_path, "dua")["status"] == "COMPLETED"


# ---------------------------------------------------------------- R3 crash 3 diem
def _crash(tmp_path, chen):
    """Chay run() o tien trinh rieng, crash that (os._exit) tai diem chen."""
    code = "\n".join(["import importlib.util, os, pathlib, sys",
                      f"s = importlib.util.spec_from_file_location('run_exp', {str(ROOT / 'scripts' / 'run_exp.py')!r})",
                      "rx = importlib.util.module_from_spec(s); s.loader.exec_module(rx)",
                      chen,
                      f"rx.run('{CODE}', [sys.executable, '-c', 'print(1)'], pathlib.Path({str(tmp_path)!r}), run_id='c')"])
    assert subprocess.run([sys.executable, "-c", code]).returncode == 41


def test_t005_R3_crash_truoc_ghi_running(tmp_path):
    _exp(tmp_path, "APPROVED")
    _crash(tmp_path, "rx._write_atomic = lambda *a: os._exit(41)")
    d = tmp_path / "runs" / CODE / "run-c"
    assert d.is_dir() and not (d / "RUN_INFO.json").exists() and rx.run_state(d) == "INCOMPLETE"


def test_t005_R3_crash_trong_running(tmp_path):
    _exp(tmp_path, "APPROVED")
    _crash(tmp_path, "rx._spawn = lambda *a: os._exit(41)")
    d = tmp_path / "runs" / CODE / "run-c"
    assert _info(tmp_path, "c")["status"] == "RUNNING" and rx.run_state(d) == "INCOMPLETE"


def test_t005_R3_crash_luc_hoan_tat(tmp_path):
    _exp(tmp_path, "APPROVED")
    _crash(tmp_path, "goc = os.replace\nn = []\n"
                     "def r(a, b):\n    n.append(1)\n    os._exit(41) if len(n) == 2 else goc(a, b)\nrx.os.replace = r")
    d = tmp_path / "runs" / CODE / "run-c"
    assert _info(tmp_path, "c")["status"] == "RUNNING" and rx.run_state(d) == "INCOMPLETE"


@pytest.mark.parametrize("noi_dung", ['{"status": "COMPLETED"', "", "[]", '{"status": "LA"}'])
def test_t005_R3_run_info_hong_khong_la_completed(tmp_path, noi_dung):
    (tmp_path / "RUN_INFO.json").write_text(noi_dung, encoding="utf-8")
    assert rx.run_state(tmp_path) == "INCOMPLETE"


def test_t005_R3_exit_0_ma_chua_ghi_completed(tmp_path):
    (tmp_path / "RUN_INFO.json").write_text('{"status": "RUNNING", "exit_code": 0}', encoding="utf-8")
    assert rx.run_state(tmp_path) == "INCOMPLETE"


# ---------------------------------------------------------------- R4 khong tiep tuc
def test_t005_R4_vao_lai_thu_muc_incomplete(tmp_path):
    _exp(tmp_path, "APPROVED")
    d = tmp_path / "runs" / CODE / "run-c"
    d.mkdir(parents=True)
    assert rx.run(CODE, OK, tmp_path, run_id="c") == rx.REFUSED
    assert rx.run(CODE, OK, tmp_path, run_id="c", parent_run_id="c") == rx.REFUSED
    assert list(d.iterdir()) == []


def test_t005_R4_luot_moi_ghi_cha(tmp_path):
    _exp(tmp_path, "APPROVED")
    (tmp_path / "runs" / CODE / "run-c").mkdir(parents=True)
    assert rx.run(CODE, OK, tmp_path, run_id="d", parent_run_id="c") == 0
    assert _info(tmp_path, "d")["parent_run_id"] == "c"


def test_t005_R4_cha_khong_ton_tai(tmp_path):
    _exp(tmp_path, "APPROVED")
    assert rx.run(CODE, OK, tmp_path, run_id="d", parent_run_id="khong") == rx.REFUSED
    assert not (tmp_path / "runs" / CODE / "run-d").exists()


# ---------------------------------------------------------------- R5 moi truong
KHOA = "# chu thich\npython==3.11.9\nnumpy==2.4.4            07dad54450aea225\nopencv-python-headless==4.10.0.84  82299465936ed3b4\ncv2==4.10.0\n"


def test_t005_R5_doc_tep_khoa():
    assert rx.parse_lock(KHOA) == {"python": "3.11.9", "numpy": "2.4.4", "opencv-python-headless": "4.10.0.84", "cv2": "4.10.0"}


def test_t005_R5_run_info_ghi_phien_ban_that(tmp_path):
    _exp(tmp_path, "APPROVED")
    (tmp_path / "requirements.lock").write_text("numpy==0.0.1\n", encoding="utf-8")
    assert rx.run(CODE, OK, tmp_path, run_id="a") == 0
    i = _info(tmp_path, "a")
    assert i["packages"]["numpy"] == metadata.version("numpy") and i["env_lock_mismatch"] == {"numpy": {"khoa": "0.0.1", "that": metadata.version("numpy")}}


def test_t005_R5_luot_chinh_thuc_lech_khoa_tu_choi(tmp_path):
    _exp(tmp_path, "APPROVED")
    (tmp_path / "requirements.lock").write_text("numpy==0.0.1\n", encoding="utf-8")
    assert rx.run(CODE, OK, tmp_path, run_id="a", official=True) == rx.REFUSED
    assert not (tmp_path / "runs" / CODE / "run-a").exists()


def test_t005_R5_chinh_thuc_thieu_tep_khoa(tmp_path):
    _exp(tmp_path, "APPROVED")
    assert rx.run(CODE, OK, tmp_path, run_id="a", official=True) == rx.REFUSED


def test_t005_R5_chinh_thuc_khop_khoa(tmp_path):
    _exp(tmp_path, "APPROVED")
    (tmp_path / "requirements.lock").write_text(f"numpy=={metadata.version('numpy')}\n", encoding="utf-8")
    assert rx.run(CODE, OK, tmp_path, run_id="a", official=True) == 0
    assert _info(tmp_path, "a")["official"] is True and _info(tmp_path, "a")["env_lock_mismatch"] == {}


def test_t005_R5_goi_khong_cai_la_lech():
    lech = rx.lock_mismatch({"goi_khong_ton_tai_xyz": "1.0"}, {})
    assert lech == {"goi_khong_ton_tai_xyz": {"khoa": "1.0", "that": None}}


def test_t005_R5_tep_khoa_that_khop_may():
    if not (ROOT / "requirements.lock").is_file():
        pytest.skip("du an chua ghim moi truong (requirements.lock)")
    assert rx.lock_mismatch(rx.parse_lock((ROOT / "requirements.lock").read_text(encoding="utf-8")), rx.env_versions()) == {}


# ---- ALN-FID-007 §4 T12b (bước 2, J01): RUN_INFO mọi lượt ghi phiên bản bộ lớp + hash manifest ----
def _bo_lop(tmp_path):
    import shutil
    for rel in ("configs/taxonomy/hydro7_manifest.yaml", "configs/projects/autoline.project.yaml"):
        (tmp_path / rel).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(ROOT / rel, tmp_path / rel)


def test_T12b_run_info_ghi_bo_lop(tmp_path):
    from autoline import classes
    _exp(tmp_path, "APPROVED")
    _bo_lop(tmp_path)
    assert rx.run(CODE, OK, tmp_path, run_id="a") == 0
    assert _info(tmp_path, "a")["taxonomy"] == classes.version_info(classes.load())


def test_T12b_bo_lop_loi_van_ghi_ly_do(tmp_path):
    _exp(tmp_path, "APPROVED")                                            # không có manifest trong repo tạm
    assert rx.run(CODE, OK, tmp_path, run_id="a") == 0
    info = _info(tmp_path, "a")
    assert info["taxonomy"] is None and info["taxonomy_loi"]
