#!/usr/bin/env python3
"""Chay mot thi nghiem va TU GHI RUN_INFO.json (docs/iso/AIMS_MANUAL.md §13.1 E3, ALN-FID-005 v1.3 §3.3).
  python scripts/run_exp.py ALN-EXP-001 [--run-id MA] [--parent-run-id MA_CHA] [--official] -- python src/bench.py --config ...
- Tu choi neu README.md cua thu muc chua Status APPROVED (ke hoach + tieu chi chua duyet).
- Moi luot mot thu muc runs/<ma>/run-<run_id>/ tao nguyen tu (mkdir khong cho ton tai): RUN_INFO.json + stdout.log (ngoai git).
- RUN_INFO.json: RUNNING -> COMPLETED (ma thoat 0) / FAILED, ghi tam roi doi ten. Thu muc luot khong co RUN_INFO COMPLETED / FAILED = INCOMPLETE.
- Khong co co ghi de, khong tu tiep tuc, khong dung lai thu muc cu. Da co luot -> chay lai phai la luot moi + --parent-run-id.
- --official: lech requirements.lock -> tu choi. Luot nao cung ghi phien ban that.
- Luot ket thuc chep sang experiments/<thu muc>/: RUN_INFO.json luot dau, RUN_INFO_<run_id>.json cac luot sau (khong ghi de)."""
import json
import os
import platform
import re
import subprocess
import sys
import uuid
from datetime import datetime, timezone
from importlib import metadata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REFUSED = 4
RUN_ID = re.compile(r"[a-z0-9][a-z0-9_-]*")
PACKAGES = ("numpy", "scipy", "pillow", "pycocotools", "opencv-python-headless")


def find_dir(code: str, root: Path = ROOT) -> Path:
    hits = sorted((root / "experiments").glob(f"{code}_*"))
    if len(hits) != 1 or not hits[0].is_dir():
        raise SystemExit(f"[run_exp] can dung 1 thu muc experiments/{code}_*, tim thay {len(hits)}")
    return hits[0]


def taxonomy_info(root: Path):
    """ALN-FID-007 §4 T12b: phien ban bo lop + hash manifest cho RUN_INFO. Loi / thieu -> (None, ly do), khong chan luot."""
    try:
        sys.path.insert(0, str(ROOT / "src"))
        from autoline import classes
        tax = classes.load(root / "configs" / "taxonomy" / "hydro7_manifest.yaml", root / "configs" / "projects" / "autoline.project.yaml")
        info = classes.version_info(tax)
        td_path = root / "configs" / "class_cards" / "hydro7_tu_dien.yaml"
        if td_path.exists():                      # FID-014 v1.3 T10: phien ban tu dien vao RUN_INFO
            from autoline import declare
            v = declare.load_tu_dien(td_path, tax)["versions"]
            info.update(tu_dien_version=v["tu_dien_version"], tu_dien_sha256=v["tu_dien_sha256"])
        return info, None
    except Exception as ex:                       # ghi ly do vao RUN_INFO thay vi dung luot
        return None, f"{type(ex).__name__}: {ex}"


def status_of(exp_dir: Path) -> str:
    lines = (exp_dir / "README.md").read_text(encoding="utf-8").splitlines() if (exp_dir / "README.md").exists() else []
    m = re.search(r"Status: (\w+)", lines[1]) if len(lines) > 1 else None
    return m.group(1) if m else ""


def _git(args, root: Path) -> str:
    try:
        return subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True, encoding="utf-8", check=True).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return ""


def _gpu() -> str:
    try:
        return subprocess.run(["nvidia-smi", "--query-gpu=name,memory.total", "--format=csv,noheader"], capture_output=True,
                              text=True, encoding="utf-8", timeout=10).stdout.strip()
    except (OSError, subprocess.SubprocessError):
        return ""


def new_run_id() -> str:
    return f"{datetime.now(timezone.utc):%Y%m%dt%H%M%Sz}-{uuid.uuid4().hex[:6]}"


def parse_lock(text: str) -> dict:
    """requirements.lock -> {ten: phien ban}; cot hash sau phien ban bo qua."""
    out = {}
    for line in text.splitlines():
        m = re.match(r"([A-Za-z0-9_.-]+)==(\S+)", line.strip())
        if m:
            out[m.group(1)] = m.group(2)
    return out


def env_versions() -> dict:
    """Phien ban that: goi doc qua importlib.metadata (khong dua __version__), cv2 theo ban nap thuc."""
    out = {"python": platform.python_version()}
    for p in PACKAGES:
        try:
            out[p] = metadata.version(p)
        except metadata.PackageNotFoundError:
            out[p] = None
    try:
        import cv2
        out["cv2"] = cv2.__version__
    except ImportError:
        out["cv2"] = None
    return out


def lock_mismatch(lock: dict, versions: dict) -> dict:
    out = {}
    for k, v in lock.items():
        that = versions.get(k)
        if that is None:
            try:
                that = metadata.version(k)
            except metadata.PackageNotFoundError:
                that = None
        if that != v:
            out[k] = {"khoa": v, "that": that}
    return out


def run_state(run_dir: Path) -> str:
    """COMPLETED / FAILED chi khi RUN_INFO ghi xong dung trang thai do; moi truong hop khac = INCOMPLETE."""
    try:
        st = json.loads((Path(run_dir) / "RUN_INFO.json").read_text(encoding="utf-8")).get("status")
    except (OSError, ValueError, AttributeError):
        return "INCOMPLETE"
    return st if st in ("COMPLETED", "FAILED") else "INCOMPLETE"


def _write_atomic(path: Path, info: dict) -> None:
    tmp = path.with_name(f"{path.name}.tmp{os.getpid()}")
    tmp.write_text(json.dumps(info, ensure_ascii=False, indent=1), encoding="utf-8")
    os.replace(tmp, path)


def _spawn(cmd: list, root: Path, log_path: Path) -> int:
    with open(log_path, "x", encoding="utf-8") as log:
        try:
            return subprocess.run(cmd, cwd=root, stdout=log, stderr=subprocess.STDOUT).returncode
        except OSError as e:
            log.write(f"[run_exp] khong chay duoc lenh: {e}\n")
            return 127


def _publish(exp: Path, run_id: str, info: dict) -> Path:
    """Chep ket qua luot vao thu muc thi nghiem, khong ghi de ban co san."""
    for p in (exp / "RUN_INFO.json", exp / f"RUN_INFO_{run_id}.json"):
        try:
            with open(p, "x", encoding="utf-8") as f:
                f.write(json.dumps(info, ensure_ascii=False, indent=1))
            return p
        except FileExistsError:
            continue
    raise SystemExit(f"[run_exp] da co RUN_INFO cua luot {run_id}")


def _refuse(msg: str) -> int:
    print(f"[run_exp] TU CHOI: {msg}", file=sys.stderr)
    return REFUSED


def run(code: str, cmd: list, root: Path = ROOT, run_id: str = None, parent_run_id: str = None, official: bool = False) -> int:
    exp = find_dir(code, root)
    st = status_of(exp)
    if st not in ("APPROVED",):
        print(f"[run_exp] TU CHOI: {exp.name}/README.md Status = {st or '?'} — can APPROVED (Andy duyet ke hoach + tieu chi) truoc khi chay "
              "(AIMS_MANUAL §13.1 E2). Chay lai sau DONE -> mo ma moi (E4).", file=sys.stderr)
        return 3
    if not cmd:
        print("[run_exp] thieu lenh sau '--'", file=sys.stderr)
        return 2
    run_id = new_run_id() if run_id is None else run_id
    if not RUN_ID.fullmatch(run_id):
        print(f"[run_exp] ma luot sai dinh dang: {run_id!r}", file=sys.stderr)
        return 2
    base = root / "runs" / code
    if parent_run_id is None:
        co = sorted(d.name for d in base.glob("run-*") if d.is_dir())
        if co:
            return _refuse(f"da co luot {co}; chay lai phai la luot moi kem --parent-run-id")
    elif not (base / f"run-{parent_run_id}").is_dir():
        return _refuse(f"luot cha {parent_run_id} khong ton tai")
    versions = env_versions()
    lock_file = root / "requirements.lock"
    if official and not lock_file.is_file():
        return _refuse("luot chinh thuc can requirements.lock")
    lech = lock_mismatch(parse_lock(lock_file.read_text(encoding="utf-8")), versions) if lock_file.is_file() else {}
    if official and lech:
        return _refuse(f"moi truong lech requirements.lock: {lech}")
    base.mkdir(parents=True, exist_ok=True)
    run_dir = base / f"run-{run_id}"
    try:
        run_dir.mkdir(exist_ok=False)
    except FileExistsError:
        return _refuse(f"thu muc luot {run_dir.name} da ton tai, khong ghi de, khong tiep tuc")
    log = f"runs/{code}/{run_dir.name}/stdout.log"
    tax, tax_loi = taxonomy_info(root)
    info = {"taxonomy": tax, **({"taxonomy_loi": tax_loi} if tax_loi else {}),"exp": code, "run_id": run_id, "parent_run_id": parent_run_id, "official": official, "status": "RUNNING", "command": cmd,
            "git_commit": _git(["rev-parse", "HEAD"], root), "git_dirty": bool(_git(["status", "--porcelain"], root)), "python": sys.version.split()[0],
            "packages": versions, "env_lock_mismatch": lech, "platform": platform.platform(), "gpu": _gpu(),
            "started_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"), "log": log}
    _write_atomic(run_dir / "RUN_INFO.json", info)
    try:
        rc = _spawn(cmd, root, root / log)
    except BaseException:
        _write_atomic(run_dir / "RUN_INFO.json", {**info, "status": "FAILED", "exit_code": None, "ended_utc": datetime.now(timezone.utc).isoformat(timespec="seconds")})
        raise
    info.update({"status": "COMPLETED" if rc == 0 else "FAILED", "exit_code": rc, "ended_utc": datetime.now(timezone.utc).isoformat(timespec="seconds")})
    _write_atomic(run_dir / "RUN_INFO.json", info)
    p = _publish(exp, run_id, info)
    print(f"[run_exp] {code}: exit {rc} — {info['status']}; {p.relative_to(root)}; log {log}")
    return rc


def main(argv) -> int:
    if not argv or "--" not in argv:
        print(__doc__)
        return 2
    k = argv.index("--")
    head, opts = argv[:k], {}
    i = 1
    while i < len(head):
        if head[i] == "--official":
            opts["official"] = True
            i += 1
        elif head[i] in ("--run-id", "--parent-run-id", "--root") and i + 1 < len(head):
            opts[head[i][2:].replace("-", "_")] = head[i + 1]
            i += 2
        else:
            print(f"[run_exp] tuy chon la: {head[i]} (khong co co ghi de / tiep tuc)", file=sys.stderr)
            return 2
    root = Path(opts.pop("root", ROOT))
    return run(head[0], argv[k + 1:], root, **opts)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
