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
    from . import ma_tap as MT
    # QD 359: video vai TG / EF (video_ma_tap) chan train toan bo nhu gold_videos cu (vd `_09` = EF-LV-p09)
    return {"gold": {x["video"] for x in reg["gold_videos"]} | MT.video_chan_toan_bo(reg),
            "_raw": reg,
            "quarantined": {x["video"] for x in reg["quarantined_videos"]},
            "released": {(x["video"], x["muc_dich"]) for x in reg.get("releases") or []},
            "banned_labels": set(reg["banned_label_sources"]),
            "contaminated": {x["model_id"] for x in reg["contaminated_models"]},
            "gold_images": reg.get("gold_images"),
            "chan_vai_tro": set(reg.get("chan_train_vai_tro") or []),
            "sha256": sha256_file(path)}


# ---------------------------------------------------------------- LG-2b: khoa gold theo TOAN cum khung (FID-013 v1.2 §3.3b, QĐ 114 / 115)
_LV_CACHE = {}
_RUN_NEW = re.compile(r"new_inspection_(\d+)")
_RUN_OLD = re.compile(r"old_old_video_(\d+)_.*?_win_(\d{8})")


def _abs(p):
    p = Path(p)
    return p if p.is_absolute() else ROOT / p


def lv_clusters(kho_manifest):
    """Toan kho LineVue -> {stem: dong (run, frame, linevue_cluster_id, sha256)}; gom cum gap 30 khung, GOP anomaly / good cung luot quay.
    Ham DUY NHAT gom cum cho khoa gold — scripts/data_table.py dung lai (mot luat, khong hai)."""
    from . import manifest as M
    p = Path(kho_manifest)
    key = (str(p.resolve()), p.stat().st_mtime_ns)
    if key not in _LV_CACHE:
        rows = []
        for t in json.loads(p.read_text(encoding="utf-8"))["tep"]:
            stem = Path(t["path"]).stem
            q = M.parse_name(stem)
            if q["source"] in ("unparsed", "old_defect_folder") or q["frame"] is None:
                continue
            rows.append({"stem": stem, "image_id": stem, "run": q["run"], "frame": q["frame"], "label": "anomaly",
                         "source": q["source"], "sha256": t["sha256"]})
        M.assign_linevue_clusters(rows, M.GAP_FRAMES)
        _LV_CACHE[key] = {r["stem"]: r for r in rows}
    return _LV_CACHE[key]


def _run_of(stem, video=None):
    """Luot quay cua anh (cung ten voi manifest.parse_name: inspection_NN / old_video_N_YYYYMMDD) tu ten tep, roi tu truong video."""
    for s in (stem or "", video or ""):
        m = _RUN_NEW.search(s)
        if m:
            return f"inspection_{m.group(1)}"
        m = _RUN_OLD.search(s)
        if m:
            return f"old_video_{m.group(1)}_{m.group(2)}"
    return None


def gold_lock(reg):
    """Doc khoi `gold_images` cua so gold: kiem sha danh sach khoa + khop tung anh, gom cum toan kho -> vung khoa theo luot quay
    [mep cum − gap, mep cum + gap]. Khong co khoi -> None (so cu khong doi hanh vi). Thieu / lech bang chung -> INCONCLUSIVE."""
    gi = reg.get("gold_images")
    if not gi:
        return None
    if "_lock" in reg:
        return reg["_lock"]
    dsp, kho = _abs(gi["danh_sach"]), _abs(gi["kho"])
    if not dsp.is_file() or sha256_file(dsp) != gi["danh_sach_sha256"]:
        raise LeakGuardInconclusive("EVID", f"danh sach gold thieu / sai sha: {gi['danh_sach']}")
    ds = {x["ma"]: x for x in json.loads(dsp.read_text(encoding="utf-8"))[gi.get("khoa_ds", "anh")]}
    anh = gi["anh"]
    if {a["ma"] for a in anh} != set(ds) or any(ds[a["ma"]]["sha256"] != a["sha256"] or Path(ds[a["ma"]]["path"]).stem != Path(a["path"]).stem
                                                for a in anh):
        raise LeakGuardInconclusive("EVID", "gold_images trong so gold lech danh sach khoa")
    if not kho.is_file():
        raise LeakGuardInconclusive("EVID", f"khong co kho LineVue de gom cum: {gi['kho']}")
    lv, gap = lv_clusters(kho), gi.get("gap_khung", 30)
    cum = {}
    for a in anh:
        r = lv.get(Path(a["path"]).stem)
        if r is None:
            raise LeakGuardInconclusive("EVID", f"anh gold {a['ma']} khong co trong kho")
        cum.setdefault(r["linevue_cluster_id"], []).append(a["ma"])
    mem = {}
    for r in lv.values():
        if r["linevue_cluster_id"] in cum:
            mem.setdefault(r["linevue_cluster_id"], []).append(r)
    spans, info = {}, []
    for c, rs in sorted(mem.items()):
        lo, hi = min(r["frame"] for r in rs), max(r["frame"] for r in rs)
        spans.setdefault(rs[0]["run"], []).append((lo - gap, hi + gap, c))
        info.append({"cum": c, "gold": cum[c], "so_anh_kho": len(rs), "khung": [lo, hi], "run": rs[0]["run"]})
    reg["_lock"] = {"anh": anh, "sha": {a["sha256"] for a in anh}, "stems": {Path(a["path"]).stem for a in anh}, "cum": cum,
                    "cum_info": info, "spans": spans, "gap": gap, "danh_sach_sha256": gi["danh_sach_sha256"]}
    return reg["_lock"]


def gold_hit(lock, stem, sha=None, video=None, code="R20", sha2=None):
    """-> ly do (anh / sha gold, thuoc cum khoa, sat mep cum) hoac None. Cung luot quay gold ma khong doc duoc so khung -> INCONCLUSIVE."""
    if not lock:
        return None
    if (sha and sha in lock["sha"]) or (sha2 and sha2 in lock["sha"]):
        return "trung sha anh gold"
    if stem in lock["stems"]:
        return "anh gold"
    from . import manifest as M
    q = M.parse_name(stem or "")
    run = q["run"] or _run_of(stem, video)
    if run not in lock["spans"]:
        return None
    if q["frame"] is None:
        raise LeakGuardInconclusive(code, f"cung luot quay voi anh gold ({run}) ma khong co so khung: {stem}")
    for lo, hi, c in lock["spans"][run]:
        if lo <= q["frame"] <= hi:
            return f"cum khoa {c}"
    return None


def lineage_bo_nhan(sources=None):
    """Ma anh -> {path, sha256, video} tu danh sach cac bo nhan DA DANG KY (configs/data_sources.yaml `bo_nhan`, kiem sha) — guard tu doc."""
    cfg = yaml.safe_load(_abs(sources or "configs/data_sources.yaml").read_text(encoding="utf-8"))
    out = {}
    for b in cfg.get("bo_nhan") or []:
        p = _abs(b["danh_sach"])
        if not p.is_file() or (b.get("danh_sach_sha256") and sha256_file(p) != b["danh_sach_sha256"]):
            raise LeakGuardInconclusive("EVID", f"danh sach bo nhan thieu / sai sha: {b['danh_sach']}")
        for a in json.loads(p.read_text(encoding="utf-8"))[b.get("khoa_ds", "anh")]:
            if out.get(a["ma"], a)["sha256"] != a["sha256"]:
                raise LeakGuardInconclusive("EVID", f"ma anh {a['ma']} trung o 2 bo nhan voi anh khac nhau")
            out[a["ma"]] = {**a, "bo": b["id"], "vai_tro": b.get("vai_tro"), "ma_tap": b.get("ma_tap")}
    return out


def _chan_ma_tap(reg, stem, src):
    """QD 359 (FID-002 v0.7 §3.7): luat ma tap — video CA moi / tap con chan train. reg khong co `_raw` (test cu) -> bo qua."""
    raw = reg.get("_raw")
    if not raw or not raw.get("video_ma_tap"):
        return None
    from . import ma_tap as MT
    bo = src.get("bo")
    return MT.anh_bi_chan(stem, [bo] if bo else [], raw, {bo: src.get("ma_tap")} if bo else {})


def check_train_images(mas, reg, lineage=None):
    """Truoc khi DUNG tap train: danh sach ma anh goc (bo nhan da dang ky) -> R20 neu co anh gold / cum khoa; ma khong ro -> INCONCLUSIVE."""
    from . import manifest as M
    lin, lock, bad = lineage if lineage is not None else lineage_bo_nhan(), gold_lock(reg), []
    for ma in mas:
        src = lin.get(ma)
        if src is None:
            raise LeakGuardInconclusive("R20", f"anh khong co trong bo nhan da dang ky: {ma}")
        stem = Path(src["path"]).stem
        if (M.source_video(stem) in reg["gold"] or src.get("vai_tro") in reg.get("chan_vai_tro", ())
                or gold_hit(lock, stem, src.get("sha256"), src.get("video")) or _chan_ma_tap(reg, stem, src)):
            bad.append(ma)
    if bad:
        raise LeakGuardError("R20", "anh gold / cum khung khoa trong danh sach train", bad)
    return len(mas)


def check_train_dir(dataset_dir, reg, lineage=None):
    """Duong train that (RF-DETR): thu muc COCO o anh ten `MA__…`. Do tung o ve anh goc qua bang dong doi (mac dinh: bo nhan da dang ky);
    o thuoc video gold / anh gold / cum khoa -> R20; o khong ro anh goc -> INCONCLUSIVE. Kiem ca valid (valid dung de chon checkpoint)."""
    d, files = Path(dataset_dir), []
    for sp in ("train", "valid", "test"):
        f = d / sp / "_annotations.coco.json"
        if f.is_file():
            files += [(sp, i["file_name"]) for i in json.loads(f.read_text(encoding="utf-8"))["images"]]
    if not files:
        raise LeakGuardInconclusive("EVID", f"thu muc train khong co _annotations.coco.json: {d}")
    from . import manifest as M
    lin, lock, bad = lineage if lineage is not None else lineage_bo_nhan(), gold_lock(reg), []
    for sp, fn in files:
        src = lin.get(Path(fn).name.split("__")[0])
        if src is None:
            raise LeakGuardInconclusive("R20", f"o khong ro anh goc: {sp}/{fn}")
        stem = Path(src["path"]).stem
        if (M.source_video(stem) in reg["gold"] or src.get("vai_tro") in reg.get("chan_vai_tro", ())
                or gold_hit(lock, stem, src.get("sha256"), src.get("video")) or _chan_ma_tap(reg, stem, src)):
            bad.append(f"{sp}/{fn}")
    if bad:
        raise LeakGuardError("R20", f"o tu anh gold / cum khung khoa trong thu muc train {d.name}", bad)
    return len(files)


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
    idx, bad, lock = _index(doc), [], gold_lock(reg)
    code = "R31" if entry == "pseudo_label" else "R20"
    for r in doc["records"]:
        root = _root(r, idx, "R20")
        if root["source_video"] in reg["gold"] or gold_hit(lock, root.get("stem") or root["image_id"], root.get("source_file_sha256"),
                                                           root["source_video"], code, root.get("canonical_pixel_sha256")):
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
        if gold_hit(gold_lock(reg), root.get("stem") or root["image_id"], root.get("source_file_sha256"), root["source_video"], "R30",
                    root.get("canonical_pixel_sha256")):
            raise LeakGuardError("R30", f"anchor tu anh gold / cum khung khoa: {a['anchor_id']}")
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
              config_sha=None, selection=None, eval_fold=None, results=None, anchors=None, split=None, out_dir=None, registry=REGISTRY,
              dataset_dir=None, lineage=None, images=None):
    """Cua kiem duy nhat. Nhan DUONG DAN toi bang chung, khong nhan danh sach tu khai. Khong dat → nem loi + van ghi report.
    `dataset_dir` (train): thu muc COCO o anh that cua RF-DETR — dong doi tra tu bo nhan da dang ky (`lineage` chi dung cho test)."""
    if entry not in ENTRIES:
        raise LeakGuardInconclusive("EVID", f"diem vao la: {entry}")
    reg = load_registry(registry)
    doc, checked, extra, sha = None, 0, {}, None
    try:
        if manifest is not None:
            doc = load_manifest(manifest)
            sha, checked = doc["_sha256"], len(doc["records"])
        elif entry in ("train", "pseudo_label", "import_data", "gold_task") and not (entry == "train" and (dataset_dir is not None or images is not None)):
            raise LeakGuardInconclusive("EVID", f"{entry}: thieu manifest")
        if entry == "train" and images is not None:
            checked += check_train_images(images, reg, lineage)
            extra["so_anh_goc"] = len(images)
        if entry == "train" and dataset_dir is not None:
            checked += check_train_dir(dataset_dir, reg, lineage)
            extra["dataset_dir"] = str(dataset_dir)
        if entry == "train" and (images is not None or dataset_dir is not None):
            lock = gold_lock(reg)
            if lock:
                extra["gold_lock"] = {"danh_sach_sha256": lock["danh_sach_sha256"], "so_cum": len(lock["cum"]), "gap_khung": lock["gap"]}
        if entry in ("train", "pseudo_label") and doc is not None:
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
        if not andy_chan(e, entry):
            # QĐ 275: lỗi không thuộc chỗ dừng Andy cho phép → cảnh báo, ghi report, làm tiếp
            import warnings
            warnings.warn(f"[leak_guard CẢNH BÁO — QĐ 275, không chặn] {e}", stacklevel=2)
            extra["canh_bao_qd275"] = {"code": e.code, "msg": str(e), "violations": e.violations}
            return _report(out_dir, entry, "WARN", checked, e.violations, e.code, sha, reg["sha256"], extra)
        _report(out_dir, entry, e.status, checked, e.violations, e.code, sha, reg["sha256"], extra)
        raise
    return _report(out_dir, entry, "PASS", checked, [], None, sha, reg["sha256"], extra)


# QĐ 275 (Andy Tin #1362): chỉ giữ chặn cho điều Andy tự đặt — gold không train / không nhiễm gold, nhãn LineVue v1.5 khoá (QĐ 92).
ANDY_CHAN_MA = {"R20", "R23", "R25", "R29", "R31"}


def andy_chan(e, entry=None):
    """True = vẫn dừng (Andy cho phép); False = chỉ cảnh báo."""
    if e.code in ANDY_CHAN_MA or "gold" in str(e).lower():
        return True
    # thiếu bằng chứng khi đưa dữ liệu vào train / nhãn giả: không kiểm được gold có lọt → vẫn dừng
    return e.code == "EVID" and entry in ("train", "pseudo_label")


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
