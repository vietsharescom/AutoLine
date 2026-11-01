"""ALN-FID-013 — bo chan ro: tu choi chay khi vi pham hoac thieu bang chung (dot A1).
  Nguyen tac: guard DOC bang chung (manifest / artifact theo duong dan, kiem sha + schema), KHONG tin danh sach do caller khai.
  Khong co co bo qua. Chua noi vao diem vao nao → trang thai RPT-007 = IMPLEMENTED_UNWIRED, chua phai ENFORCED (FID §3.10).
@req SRS-CS-011 SRS-CS-003 SRS-CS-009"""
import hashlib
import json
import re
import subprocess
from datetime import datetime, timezone
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
REGISTRY = ROOT / "configs" / "gold_registry.yaml"
SCHEMA = 1
KINDS = ("raw_inventory", "training_eligible", "gold_protected", "quarantined", "derived")
ENTRIES = ("vlm_call", "train", "pseudo_label", "score_eval", "score_gold", "official_compare", "diagnostic_analysis", "import_data", "gold_task")
LIMIT = "Leak Guard chi chan cac luat da code. Khong phu R24 (pretrain), R28 (thu nhieu lan tren k-fold), va tri nho nguoi."
MIME = "image/jpeg"
REQUEST_KEYS = {"system", "user", "mime", "opaque_image_id", "template_sha256", "params", "pixels", "images", "versions"}  # images / versions: FID-014 §3.10
PATH_RE = re.compile(r"[A-Za-z]:[\\/]|[\\/][\w.-]+[\\/]|\.(?:jpe?g|png)\b", re.I)
LABEL_RE = re.compile(r"\b(?:anomaly|good|normal)[\\/_]|\bval_|new_inspection|\bold_", re.I)
HYDRO_RE = re.compile(r"\bC0\d_[AB]\d|_frame_\d", re.I)


class LeakGuardError(RuntimeError):
    """Vi pham luat: dung. `code` = ma rui ro RPT-007 (R20…) hoac EVID (bang chung hong)."""
    status = "FAIL"

    def __init__(self, code, msg, violations=()):
        super().__init__(f"[{code}] {msg}")
        self.code, self.violations = code, list(violations)


class LeakGuardInconclusive(LeakGuardError):
    """Thieu bang chung de ket luan: cung dung, khong bao gio coi la PASS."""
    status = "INCONCLUSIVE"


def sha256_bytes(b):
    return hashlib.sha256(b).hexdigest()


def sha256_file(p):
    return sha256_bytes(Path(p).read_bytes())


def records_sha(records):
    return sha256_bytes(json.dumps(records, ensure_ascii=False, sort_keys=True).encode("utf-8"))


def load_registry(path=REGISTRY):
    reg = yaml.safe_load(Path(path).read_text(encoding="utf-8"))
    if not reg or reg.get("schema_version") != SCHEMA:
        raise LeakGuardInconclusive("EVID", f"so gold sai schema: {path}")
    return {"gold": {x["video"] for x in reg["gold_videos"]},
            "quarantined": {x["video"] for x in reg["quarantined_videos"]},
            "released": {(x["video"], x["muc_dich"]) for x in reg.get("releases") or []},
            "banned_labels": set(reg["banned_label_sources"]),
            "contaminated": {x["model_id"] for x in reg["contaminated_models"]},
            "sha256": sha256_file(path)}


def write_manifest(path, kind, records, parent=None):
    """Tao manifest dung schema (records_sha256 de phat hien sua tay). `parent` = manifest chua anh goc cua anh dan xuat."""
    path = Path(path)
    doc = {"schema_version": SCHEMA, "kind": kind, "records": records, "records_sha256": records_sha(records)}
    if parent is not None:
        doc["parent_manifest"] = Path(parent).name
        doc["parent_manifest_sha256"] = sha256_file(parent)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(doc, ensure_ascii=False), encoding="utf-8")
    return path


def load_manifest(path):
    path = Path(path)
    if not path.is_file():
        raise LeakGuardInconclusive("EVID", f"khong co manifest: {path}")
    doc = json.loads(path.read_text(encoding="utf-8"))
    if doc.get("schema_version") != SCHEMA or doc.get("kind") not in KINDS or "records" not in doc:
        raise LeakGuardInconclusive("EVID", f"manifest sai schema: {path.name}")
    if doc.get("records_sha256") != records_sha(doc["records"]):
        raise LeakGuardInconclusive("EVID", f"manifest bi sua (records_sha256 lech): {path.name}")
    parent = None
    if doc.get("parent_manifest"):
        pp = path.parent / doc["parent_manifest"]
        if not pp.is_file() or sha256_file(pp) != doc.get("parent_manifest_sha256"):
            raise LeakGuardInconclusive("EVID", f"manifest cha thieu / sai sha: {doc['parent_manifest']}")
        parent = load_manifest(pp)
    doc["_parent"], doc["_sha256"] = parent, sha256_file(path)
    return doc


def _index(doc):
    idx = {}
    while doc:
        for r in doc["records"]:
            idx.setdefault(r["image_id"], r)
        doc = doc["_parent"]
    return idx


def _root(rec, idx, code):
    """Di nguoc parent_image_id ve anh goc. `source_video` cua anh dan xuat KHONG duoc tin."""
    seen = set()
    while rec.get("parent_image_id"):
        i = rec["image_id"]
        if i in seen or rec["parent_image_id"] not in idx:
            raise LeakGuardInconclusive(code, f"dong doi dut / vong tai {i}")
        seen.add(i)
        rec = idx[rec["parent_image_id"]]
    if not rec.get("source_video"):
        raise LeakGuardInconclusive(code, f"anh goc khong co source_video: {rec.get('image_id')}")
    return rec


def source_videos(doc, code="R20"):
    """Tap video that cua manifest: guard TU TINH tu dong doi."""
    idx = _index(doc)
    return {_root(r, idx, code)["source_video"] for r in doc["records"]}


# ---------------------------------------------------------------- LG-2 + LG-3: manifest
def check_no_gold(doc, reg, entry):
    idx, bad = _index(doc), []
    for r in doc["records"]:
        if _root(r, idx, "R20")["source_video"] in reg["gold"]:
            bad.append(r)
    if not bad:
        return len(doc["records"])
    pseudo = [r["image_id"] for r in bad if r.get("label_source") == "pseudo"]
    if pseudo or entry == "pseudo_label":
        raise LeakGuardError("R31", "nhan gia tren anh video gold", pseudo or [r["image_id"] for r in bad])
    raise LeakGuardError("R20", "anh / dan xuat video gold trong manifest", [r["image_id"] for r in bad])


def check_labels(doc, reg):
    bad = [r["image_id"] for r in doc["records"] if r.get("label_source") in reg["banned_labels"]]
    if bad:
        raise LeakGuardError("R25", "nhan nguon bi cam", bad)


def check_quarantine(doc, reg, purpose):
    """Chi `releases` cua so gold cho ra khoi cach ly; truong `normalized` trong manifest khong co tac dung."""
    idx = _index(doc)
    bad = [r["image_id"] for r in doc["records"]
           if (v := _root(r, idx, "R18")["source_video"]) in reg["quarantined"] and (v, purpose) not in reg["released"]]
    if bad:
        raise LeakGuardError("R18", f"anh cach ly, chua duoc tha cho muc dich '{purpose}'", bad)


def check_cross_video(doc):
    """Cung noi dung (sha tep hoac sha pixel) o 2 video khac nhau. Chi anh goc."""
    seen, bad = {}, []
    for r in doc["records"]:
        if r.get("parent_image_id"):
            continue
        for key in ("source_file_sha256", "canonical_pixel_sha256"):
            h = r.get(key)
            if not h:
                raise LeakGuardInconclusive("R21", f"thieu {key}: {r.get('image_id')}")
            v = seen.setdefault((key, h), r["source_video"])
            if v != r["source_video"]:
                bad.append(r["image_id"])
    if bad:
        raise LeakGuardError("R21", "anh trung cat ngang video", sorted(set(bad)))


# ---------------------------------------------------------------- LG-2: nguon goc model
ORDER = ("CLEAN_PROVEN", "EXTERNAL_PRETRAIN_UNVERIFIED", "UNKNOWN_PROVENANCE", "CONTAMINATED")


def model_status(path, reg, _seen=None):
    """Tinh trang thai tu artifact + manifest train + model cha; truong `provenance_status` / `source_video_set` cua artifact bi bo qua."""
    path, seen = Path(path), _seen or set()
    if not path.is_file() or path.name in seen:
        return "UNKNOWN_PROVENANCE"
    seen = seen | {path.name}
    a = json.loads(path.read_text(encoding="utf-8"))
    if a.get("model_id") in reg["contaminated"]:
        return "CONTAMINATED"
    st = "EXTERNAL_PRETRAIN_UNVERIFIED" if a.get("pretrained_source") else "CLEAN_PROVEN"
    parents = a.get("parent_model_ids") or []
    if a.get("training_manifest"):
        try:
            doc = load_manifest(path.parent / a["training_manifest"])
            if doc["_sha256"] != a.get("training_manifest_sha256") or len(doc["records"]) != a.get("training_image_count"):
                return _worst("UNKNOWN_PROVENANCE", _parents(parents, path, reg, seen))
            if source_videos(doc) & reg["gold"]:
                return "CONTAMINATED"
        except LeakGuardInconclusive:
            return _worst("UNKNOWN_PROVENANCE", _parents(parents, path, reg, seen))
    elif not a.get("pretrained_source") and not parents:
        return "UNKNOWN_PROVENANCE"
    return _worst(st, _parents(parents, path, reg, seen))


def _parents(parents, path, reg, seen):
    return [model_status(path.parent / f"{p}.json", reg, seen) for p in parents]


def _worst(st, others):
    return max([st, *others], key=ORDER.index)


# ---------------------------------------------------------------- LG-1: dau vao sach
def canonical_pixels(img):
    """-> (bytes RGB, sha256). Sha gom ca kich thuoc: cung byte, khac co la anh khac."""
    im = img.convert("RGB")
    b = im.tobytes()
    return b, sha256_bytes(f"{im.size}".encode() + b)


def opaque_image_id(canonical_sha):
    return "img_" + canonical_sha[:16]


def check_collisions(records):
    """Hai pixel khac cung ma = va cham, dung. Hai tep cung pixel cung ma la dung."""
    seen, bad = {}, []
    for r in records:
        if seen.setdefault(r["image_id"], r["canonical_pixel_sha256"]) != r["canonical_pixel_sha256"]:
            bad.append(r["image_id"])
    if bad:
        raise LeakGuardError("R16", "va cham ma mo", bad)


def build_request(template, opaque_id, pixels, params=None):
    """Moi thu gui di di qua day. `template` = {system, user, sha256}; user chi co cho trong {image_id}."""
    if sha256_bytes((template["system"] + "\n" + template["user"]).encode("utf-8")) != template["sha256"]:
        raise LeakGuardError("R16", "mau prompt khong khop sha")
    return {"system": template["system"], "user": template["user"].replace("{image_id}", opaque_id), "mime": MIME,
            "opaque_image_id": opaque_id, "template_sha256": template["sha256"], "params": dict(params or {}), "pixels": pixels}


def _texts(x):
    if isinstance(x, dict):
        for k, v in x.items():
            yield str(k)
            yield from _texts(v)
    elif isinstance(x, (list, tuple)):
        for v in x:
            yield from _texts(v)
    elif not isinstance(x, (bytes, bytearray)):
        yield str(x)


def check_text(*items):
    """Quet log / cache key / truong request: lop phu sau bat bien."""
    for t in (s for it in items for s in _texts(it)):
        if HYDRO_RE.search(t):
            raise LeakGuardError("R17", f"ten anh Hydro lot vao: {t[:80]}")
        if PATH_RE.search(t) or LABEL_RE.search(t):
            raise LeakGuardError("R16", f"duong dan / nhan lot vao: {t[:80]}")


def check_request(req):
    extra = set(req) - REQUEST_KEYS
    if extra or req.get("mime") != MIME:
        raise LeakGuardError("R16", f"truong la / MIME la: {sorted(extra)} {req.get('mime')}")
    if ("images" in req or "versions" in req) and set(PHIEN_BAN_REQ) - set(req.get("versions") or {}):
        raise LeakGuardError("R16", f"request luot 2 thieu phien ban: {sorted(set(PHIEN_BAN_REQ) - set(req.get('versions') or {}))}")
    check_text({k: v for k, v in req.items() if k != "pixels"})


def _neutral(req):
    oid = req.get("opaque_image_id", "")
    return {k: (v.replace(oid, "<ID>") if isinstance(v, str) else v) for k, v in req.items() if k not in ("pixels", "opaque_image_id")}


def check_invariant(req_a, req_b):
    """Hai anh cung cau hinh chi duoc khac pixel + ma mo. So 2 lan render nen doi mau khong phai sua test."""
    a, b = _neutral(req_a), _neutral(req_b)
    if a != b:
        raise LeakGuardError("R16", f"request khac ngoai pixel / ma: {sorted(k for k in a if a.get(k) != b.get(k))}")


# ---------------------------------------------------------------- LG-5 (ham thuan), LG-7 (R29), bang chung luc chay
def read_usage(path):
    p = Path(path)
    return [json.loads(x) for x in p.read_text(encoding="utf-8").splitlines() if x.strip()] if p.is_file() else []


def check_gold_action(history, action, config_sha=None):
    """-> {changed_after_read}. holdout chay 1 lan; doc lan hai = bo da lo → dung bo moi (SRS-CS-009)."""
    done = [h for h in history if h.get("action") == "score_holdout"]
    if action == "rescore_holdout":
        raise LeakGuardError("R27", "cham lai holdout bi tu choi: doc lan hai = bo da lo, dung bo moi")
    if action == "score_holdout":
        if done:
            raise LeakGuardError("R27", "holdout da cham mot lan")
        return {"changed_after_read": False}
    if action == "view_existing_report":
        if not done:
            raise LeakGuardInconclusive("R27", "chua co bao cao holdout de xem lai")
        return {"changed_after_read": False}
    if action == "score_decision":
        return {"changed_after_read": any(h.get("config_sha256") not in (None, config_sha) for h in history)}
    raise LeakGuardInconclusive("R27", f"hanh dong la: {action}")


def check_gold_task(snapshot):
    """Snapshot luc tao task CVAT gold. Code chi kiem duoc phan nay; viec nguoi gan khong xem nhap la quy trinh (FID §3.8)."""
    need = ("annotation_count", "task_id", "image_manifest_sha256", "timestamp")
    if not snapshot or any(k not in snapshot for k in need):
        raise LeakGuardInconclusive("R29", "thieu snapshot task gold")
    if snapshot["annotation_count"] != 0:
        raise LeakGuardError("R29", f"task gold co san {snapshot['annotation_count']} annotation")


def check_run_evidence(report_path, manifest_path):
    """Bang chung luc chay: ket qua phai kem report PASS khop sha manifest (T16)."""
    p = Path(report_path)
    if not p.is_file():
        raise LeakGuardError("EVID", f"khong co guard_report: {p}")
    r = json.loads(p.read_text(encoding="utf-8"))
    if r.get("status") != "PASS" or r.get("input_manifest_sha256") != sha256_file(manifest_path):
        raise LeakGuardError("EVID", "guard_report khong PASS / lech sha manifest")
    return r


# ---------------------------------------------------------------- LG-4: chon + so
def _load_json(path, code, what):
    p = Path(path) if path else None
    if p is None or not p.is_file():
        raise LeakGuardInconclusive(code, f"thieu {what}: {path}")
    return json.loads(p.read_text(encoding="utf-8"))


def check_selection(selection, eval_fold, config_sha):
    """Doc selection.json: fold cham khong duoc nam trong tap da dung de chon; cau hinh phai dung cau hinh da khoa (QD 26 (2))."""
    s = _load_json(selection, "R26", "selection.json")
    if eval_fold is None or not s.get("config_sha256") or "fold_chon" not in s:
        raise LeakGuardInconclusive("R26", "thieu fold cham / cau hinh khoa / fold_chon")
    if eval_fold in s["fold_chon"]:
        raise LeakGuardError("R26", f"fold {eval_fold} da dung de chon checkpoint / nguong")
    if config_sha != s["config_sha256"]:
        raise LeakGuardError("R26", "cau hinh cham khac cau hinh da khoa khi chon")


def _result(path):
    r = _load_json(path, "EVID", "ket qua")
    if "diagnostic_only" not in r:
        raise LeakGuardInconclusive("R35", f"ket qua thieu diagnostic_only: {Path(path).name}")
    return r


def check_official(results):
    """So chinh thuc: moi ket qua khong phai chan doan + co report PASS khop sha manifest. Duong dan trong ket qua tinh tu tep ket qua."""
    if not results:
        raise LeakGuardInconclusive("EVID", "official_compare: khong co ket qua")
    for path in results:
        r = _result(path)
        if r["diagnostic_only"]:
            raise LeakGuardError("R35", f"ket qua chan doan vao so chinh thuc: {Path(path).name}")
        base = Path(path).parent
        if not r.get("guard_report") or not r.get("input_manifest"):
            raise LeakGuardError("EVID", f"ket qua khong tro report / manifest: {Path(path).name}")
        check_run_evidence(base / r["guard_report"], base / r["input_manifest"])
    return len(results)


def check_diagnostic(results, out_dir):
    """Phan tich chan doan: chi so ket qua chan doan voi nhau, ghi trong runs/diagnostic (FID §3.5, §3.9)."""
    if not results:
        raise LeakGuardInconclusive("EVID", "diagnostic_analysis: khong co ket qua")
    if not out_dir or "diagnostic" not in Path(out_dir).parts:
        raise LeakGuardError("R35", "phan tich chan doan phai ghi trong runs/diagnostic/")
    for path in results:
        if not _result(path)["diagnostic_only"]:
            raise LeakGuardError("R35", f"ket qua chinh thuc tron vao phan tich chan doan: {Path(path).name}")
    return len(results)


# ---------------------------------------------------------------- LG-6: so anchor
ANCHOR_KEYS = ("anchor_id", "source_image_id", "transformation", "sha256", "audience")


def write_anchors(path, anchors):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps({"schema_version": SCHEMA, "anchors": anchors, "records_sha256": records_sha(anchors)}, ensure_ascii=False), encoding="utf-8")
    return path


def check_anchors(anchors, inventory, reg, split=None, eval_fold=None):
    """Video + fold tra tu inventory / split, khong tin truong anchor tu ghi. Chua kiem hash cam nhan (FID §3.7: hoan sau EXP-012)."""
    d = _load_json(anchors, "R30", "so anchor")
    if d.get("schema_version") != SCHEMA or d.get("records_sha256") != records_sha(d.get("anchors", [])):
        raise LeakGuardInconclusive("R30", "so anchor sai schema / bi sua")
    if inventory is None:
        raise LeakGuardInconclusive("R30", "thieu inventory de tra dong doi anchor")
    idx = _index(load_manifest(inventory))
    if eval_fold is not None and split is None:
        raise LeakGuardInconclusive("R40", "cham fold ma thieu tep split")
    sp = _load_json(split, "R40", "tep split") if split is not None else None
    for a in d["anchors"]:
        if any(not a.get(k) for k in ANCHOR_KEYS) or a["source_image_id"] not in idx:
            raise LeakGuardInconclusive("R30", f"anchor khong ro nguon: {a.get('anchor_id')}")
        root = _root(idx[a["source_image_id"]], idx, "R30")
        if a["audience"] != "model":
            raise LeakGuardError("R40", f"anchor danh cho nguoi, khong dung cho VLM: {a['anchor_id']}")
        if root["source_video"] in reg["gold"]:
            raise LeakGuardError("R30", f"anchor tu video gold: {a['anchor_id']}")
        if root["source_video"] in reg["quarantined"] and (root["source_video"], "anchor") not in reg["released"]:
            raise LeakGuardError("R18", f"anchor tu anh cach ly: {a['anchor_id']}")
        if sp is not None and root["source_video"] in sp["videos"]:
            fold = sp["image_fold"].get(root["image_id"])
            if fold is None:
                raise LeakGuardInconclusive("R40", f"anh nguon anchor khong co trong split: {a['anchor_id']}")
            if fold == eval_fold:
                raise LeakGuardError("R40", f"anchor tu fold dang cham: {a['anchor_id']}")
    return len(d["anchors"])


# ---------------------------------------------------------------- mot cua kiem
def _code_version():
    try:
        return subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True, timeout=10).stdout.strip() or "unknown"
    except OSError:
        return "unknown"


def _report(out_dir, entry, status, checked, violations, code, manifest_sha, config_sha, extra):
    rep = {"entry": entry, "status": status, "code": code, "checked_count": checked, "violation_count": len(violations),
           "violations": violations[:50], "input_manifest_sha256": manifest_sha, "config_sha256": config_sha,
           "code_version": _code_version(), "timestamp": datetime.now(timezone.utc).isoformat(timespec="seconds"),
           "limitations": LIMIT, **extra}
    if out_dir:
        Path(out_dir).mkdir(parents=True, exist_ok=True)
        (Path(out_dir) / "guard_report.json").write_text(json.dumps(rep, ensure_ascii=False, indent=1), encoding="utf-8")
    return rep


def preflight(entry, *, manifest=None, model=None, inventory=None, request=None, snapshot=None, usage_log=None, action=None,
              config_sha=None, selection=None, eval_fold=None, results=None, anchors=None, split=None, out_dir=None, registry=REGISTRY):
    """Cua kiem duy nhat. Nhan DUONG DAN toi bang chung, khong nhan danh sach tu khai. Khong dat → nem loi + van ghi report."""
    if entry not in ENTRIES:
        raise LeakGuardInconclusive("EVID", f"diem vao la: {entry}")
    reg = load_registry(registry)
    doc, checked, extra, sha = None, 0, {}, None
    try:
        if manifest is not None:
            doc = load_manifest(manifest)
            sha, checked = doc["_sha256"], len(doc["records"])
        elif entry in ("train", "pseudo_label", "import_data", "gold_task"):
            raise LeakGuardInconclusive("EVID", f"{entry}: thieu manifest")
        if entry in ("train", "pseudo_label"):
            check_labels(doc, reg)
            check_no_gold(doc, reg, entry)
            check_quarantine(doc, reg, entry)
        elif entry == "import_data":
            check_labels(doc, reg)
            merged = dict(doc)
            if inventory is not None:
                merged["records"] = load_manifest(inventory)["records"] + doc["records"]
            check_cross_video(merged)
        elif entry == "gold_task":
            check_labels(doc, reg)
            check_quarantine(doc, reg, "gold")
            check_gold_task(snapshot)
        elif entry == "score_gold":
            if model is None:
                raise LeakGuardInconclusive("R23", "thieu artifact model")
            st = model_status(model, reg)
            extra["provenance_status"] = st
            if st == "CONTAMINATED":
                raise LeakGuardError("R23", f"model nhiem gold: {Path(model).name}")
            if st == "UNKNOWN_PROVENANCE":
                raise LeakGuardInconclusive("R23", f"model khong ro nguon: {Path(model).name}")
            if st == "EXTERNAL_PRETRAIN_UNVERIFIED":
                extra["limitations_them"] = "R24: pretrain ngoai chua kiem duoc; khong phai CLEAN_PROVEN"
            extra.update(check_gold_action(read_usage(usage_log) if usage_log else [], action, config_sha))
        elif entry == "vlm_call":
            if request is None:
                raise LeakGuardInconclusive("R16", "thieu request")
            check_request(request)
            checked = 1
            if anchors is not None:
                checked += check_anchors(anchors, inventory, reg, split, eval_fold)
            elif eval_fold is not None and split is not None:
                raise LeakGuardInconclusive("R40", "cham fold co split ma khong khai so anchor")
        elif entry == "score_eval":
            check_selection(selection, eval_fold, config_sha)
            checked = 1
        elif entry == "official_compare":
            checked = check_official(results)
        elif entry == "diagnostic_analysis":
            checked = check_diagnostic(results, out_dir)
    except LeakGuardError as e:
        _report(out_dir, entry, e.status, checked, e.violations, e.code, sha, reg["sha256"], extra)
        raise
    return _report(out_dir, entry, "PASS", checked, [], None, sha, reg["sha256"], extra)


# ---------------------------------------------------------------- ALN-FID-014 v1.3 §3.8, §3.10 (ALN-056 dot 2): 3 cho vuong
PHIEN_BAN_REQ = ("tu_dien_version", "prompt_version", "schema_sha256", "anchor_set_version")


def build_request_nhieu(template, anh, versions, params=None):
    """§3.10 (2)+(3): nhieu anh (anh thu nho co khung + crop + anchor), moi anh ma mo rieng, cung luat bat bien; kem phien ban."""
    if sha256_bytes((template["system"] + "\n" + template["user"]).encode("utf-8")) != template["sha256"]:
        raise LeakGuardError("R16", "mau prompt khong khop sha")
    ids = [i for i, _ in anh]
    return {"system": template["system"], "user": template["user"].replace("{image_id}", ", ".join(ids)), "mime": MIME,
            "template_sha256": template["sha256"], "params": dict(params or {}),
            "images": [{"opaque_image_id": i, "pixels": p} for i, p in anh],
            "versions": {k: versions.get(k) for k in PHIEN_BAN_REQ}}


def doc_tep_chia_khoa(split_dir):
    """§3.10 (1): doc tep chia khoa THAT (FID-001: hydro_split_v1.csv) -> {"videos", "image_fold"} cho kiem anchor."""
    import csv
    image_fold, videos = {}, set()
    with open(Path(split_dir) / "hydro_split_v1.csv", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            videos.add(r["video"])
            if r["fold"] != "":
                image_fold[Path(r["tep"]).stem] = int(r["fold"])
    return {"videos": videos, "image_fold": image_fold}


def check_anchor_fid014(anchors, tax, split, eval_fold):
    """§3.8 / T9: du truong + class_id trong manifest + permitted_use model_anchor + ma nhom vet + ly do; khong fold dang cham;
    moi lop toi da 1 anchor / nhom vet (3 anh / lop tu 3 nhom khac nhau). Fold tra tu tep chia, khong tin truong tu ghi."""
    ids = {c["class_id"] for c in tax["classes"]}
    da = {}
    for a in anchors:
        if any(not a.get(k) for k in ANCHOR_KEYS + ("class_id", "permitted_use", "nhom", "ly_do")):
            raise LeakGuardError("R30", f"anchor thieu truong: {a.get('anchor_id')}")
        if a["class_id"] not in ids or a["permitted_use"] != "model_anchor":
            raise LeakGuardError("R30", f"anchor class_id / permitted_use sai: {a['anchor_id']}")
        if a["audience"] != "model":
            raise LeakGuardError("R40", f"anchor danh cho nguoi: {a['anchor_id']}")
        fold = split["image_fold"].get(a["source_image_id"])
        if fold is None:
            raise LeakGuardInconclusive("R40", f"anh nguon anchor khong co trong tep chia: {a['anchor_id']}")
        if fold == eval_fold:
            raise LeakGuardError("R40", f"anchor tu fold dang cham: {a['anchor_id']}")
        k = (a["class_id"], a["nhom"])
        if k in da:
            raise LeakGuardError("R30", f"2 anchor cung lop cung nhom vet {a['nhom']}: {da[k]}, {a['anchor_id']}")
        da[k] = a["anchor_id"]
    return len(anchors)
