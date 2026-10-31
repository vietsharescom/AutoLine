"""Du lieu cho do (ALN-FID-005 v1.3 §3.1, dot 3a-1): khung + gold + nhom + cum, noi TOAN PHAN voi tep chia khoa FID-001.
`rotated_aabb`, `_clip_polygon` chep tu LVL `lvl/data.py` (nguon + sha: docs/records/SO_KE_THUA.md); schema + `load_hydro` viet moi.
4 dinh danh doc tu du lieu / tep chia, khong tu suy: source_group_id · physical_unit_id · independence_cluster_id · image_content_id.
file_sha256 (byte tep) va image_content_id (pixel chuan hoa, leak_guard.canonical_pixels) khong dung thay nhau.
Moi sai lech → loi, khong bo qua. Box gold Hydro = rotation_correct (FID-000 Q1). `pass` la tu khoa Python nen truong ten `pass_id`.
@req SRS-P1-003 SRS-CS-006 SRS-DATA-015"""
import collections
import csv
import hashlib
import io
import json
import math
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from pathlib import Path, PurePosixPath

from PIL import Image

from . import leak_guard
from .score import EvalSet
from .split import hydro

BOX_METHODS = ("rotation_correct", "raw_bbox")     # raw_bbox chi de doi chieu; doi cach = gold_version khac (Q1)
DOMAIN = "hydro"
ANNOTATION_POLICY_UNSET = "CHUA_KHOA (cho ALN-043, FID-007 §3.4)"


DataError = hydro.GroupKeyError                    # "Du lieu / tep chia sai hop dong: dung, khong nap"; khoa nhom loi cung kieu


group_key = hydro.group_key                        # mot ham chung voi split (FID-005 §3.1)


@dataclass(frozen=True)
class Frame:
    frame_id: str                  # {domain}:{duong dan tuong doi trong nguon, khong duoi}; duy nhat toan Dataset
    filename: str
    domain: str
    path: str
    width: int
    height: int
    cable: int
    video: str
    side: str
    pass_id: str
    frame_no: int
    clean_status: str              # nguyen gia tri tep chia
    fold: int                      # None = khung UNKNOWN khong gan fold
    independence_cluster_id: str   # None = khung khong co gold
    file_sha256: str
    image_content_id: str          # None khi verify="manifest"


@dataclass(frozen=True)
class Gt:
    gt_id: str                     # {domain}:{tep nhan}:{id annotation}; duy nhat toan Dataset
    frame_id: str
    label: str
    box: tuple                     # xywh theo box_method
    box_method: str
    source_group_id: str
    physical_unit_id: str          # Hydro = source_group_id; khong gop vi trung sha
    muc: str
    rotation: float


@dataclass
class Dataset:
    frames: dict = field(default_factory=dict)      # frame_id -> Frame
    gts: list = field(default_factory=list)
    groups: dict = field(default_factory=dict)      # source_group_id -> independence_cluster_id
    clusters: dict = field(default_factory=dict)    # independence_cluster_id -> fold
    gold_version: dict = field(default_factory=dict)
    gold_version_id: str = ""
    taxonomy_version: str = ""
    annotation_policy_version: str = ""
    excluded: dict = field(default_factory=dict)    # frame_id -> ly do
    duplicates: list = field(default_factory=list)  # [[frame_id, ...]] cung image_content_id
    verify: str = "full"

    def subset(self, ids):
        """Khung ids + gold cua chung. Khung la -> KeyError. Don vi: khung."""
        ids = set(ids)
        missing = ids - set(self.frames)
        if missing:
            raise KeyError(f"{len(missing)} khung khong co trong du lieu, vd {sorted(missing)[:3]}")
        return Dataset({k: v for k, v in self.frames.items() if k in ids}, [g for g in self.gts if g.frame_id in ids], self.groups, self.clusters,
                       self.gold_version, self.gold_version_id, self.taxonomy_version, self.annotation_policy_version, self.excluded, self.duplicates, self.verify)


def _clip_polygon(P, W, H):
    """Sutherland-Hodgman: giao da giac loi P voi [0, W] x [0, H]."""
    def clip(P, inside, inter):
        out = []
        for i in range(len(P)):
            a, b = P[i - 1], P[i]
            if inside(b):
                if not inside(a):
                    out.append(inter(a, b))
                out.append(b)
            elif inside(a):
                out.append(inter(a, b))
        return out

    def at_x(x0):
        return lambda a, b: (x0, a[1] + (b[1] - a[1]) * (x0 - a[0]) / (b[0] - a[0]))

    def at_y(y0):
        return lambda a, b: (a[0] + (b[0] - a[0]) * (y0 - a[1]) / (b[1] - a[1]), y0)
    for inside, inter in ((lambda p: p[0] >= 0, at_x(0.0)), (lambda p: p[0] <= W, at_x(float(W))),
                          (lambda p: p[1] >= 0, at_y(0.0)), (lambda p: p[1] <= H, at_y(float(H)))):
        P = clip(P, inside, inter)
        if not P:
            return []
    return P


def rotated_aabb(x, y, w, h, angle_deg, img_w=None, img_h=None):
    """Khung thang bao hinh chu nhat [x, y, w, h] xoay quanh TAM, chieu kim dong ho trong toa do anh (y huong xuong).
    Co ca kich thuoc anh: cat DA GIAC da xoay theo khung anh TRUOC roi lay khung bao (khong bao roi moi cat). Phan trong anh rong -> (0, 0, 0, 0)."""
    cx, cy, t = x + w / 2, y + h / 2, math.radians(angle_deg or 0.0)
    c, s = math.cos(t), math.sin(t)
    pts = [(cx + dx * c - dy * s, cy + dx * s + dy * c) for dx, dy in ((-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2))]
    if not angle_deg:
        pts = [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]
    if img_w is not None and img_h is not None:
        pts = _clip_polygon(pts, img_w, img_h)
        if len(pts) < 3:
            return (0.0, 0.0, 0.0, 0.0)
    x1, y1 = min(p[0] for p in pts), min(p[1] for p in pts)
    x2, y2 = max(p[0] for p in pts), max(p[1] for p in pts)
    if img_w is not None:
        x1, x2 = max(0.0, x1), min(float(img_w), x2)
    if img_h is not None:
        y1, y2 = max(0.0, y1), min(float(img_h), y2)
    return (x1, y1, max(0.0, x2 - x1), max(0.0, y2 - y1))


def _sha(b):
    return hashlib.sha256(b).hexdigest()


def _load_lock(split_dir):
    lock = json.loads((Path(split_dir) / "split_hydro_lock.json").read_text(encoding="utf-8"))
    hydro.kiem_sha(lock)                            # tep khoa bi sua -> SplitError
    group_cluster, cluster_fold = {}, {}
    for c in lock["fold_cum"]:
        cid = f"{DOMAIN}:{min(c['nhom'])}"
        cluster_fold[cid] = c["fold"]
        for g in c["nhom"]:
            if g in group_cluster:
                raise DataError(f"nhom {g} o 2 cum trong tep khoa")
            group_cluster[g] = cid
    return lock, group_cluster, cluster_fold


def _load_rows(split_dir):
    rows = {}
    with open(Path(split_dir) / "hydro_split_v1.csv", encoding="utf-8", newline="") as fp:
        for r in csv.DictReader(fp):
            if r["tep"] in rows:
                raise DataError(f"khung co 2 dong trong tep chia: {r['tep']}")
            rows[r["tep"]] = r
    return rows


def _read_image(path, sha_manifest, full):
    """Bam dung bytes da doc; lech manifest -> loi. -> (file_sha256, image_content_id)."""
    if not full:
        return sha_manifest, None
    b = Path(path).read_bytes()
    s = _sha(b)
    if s != sha_manifest:
        raise DataError(f"anh bi sua sau khi lap manifest: {path}")
    with Image.open(io.BytesIO(b)) as im:
        return s, leak_guard.canonical_pixels(im)[1]


def _parse_name(fn, cap):
    m = hydro.NAME.search(fn)
    if not m:
        raise DataError(f"ten tep khong nhan dang: {fn}")
    v = m.group(1)
    if int(v[1:3]) != cap:
        raise DataError(f"{fn} khong thuoc cap {cap}")
    return v, int(m.group(2)), v[4], v[5:]


def load_hydro(raw, split_dir, box_method="rotation_correct", verify="full", workers=8):
    """Nap Hydro + noi toan phan tep chia khoa. Dieu kien truoc: sha tep khoa + sha nhan nguon khop; moi khung dung 1 dong; moi nhom gold thuoc dung
    1 cum, khong thua; moi khung trong cum cung fold; frame_id, gt_id duy nhat. verify="full" bam lai moi anh (bat buoc khi cham chinh thuc);
    "manifest" chi doc sha manifest, khong tinh image_content_id. Don vi: khung, box. Sai -> DataError / SplitError, khong bo qua."""
    if box_method not in BOX_METHODS:
        raise DataError(f"box_method {box_method}")
    if verify not in ("full", "manifest"):
        raise DataError(f"verify {verify}")
    raw = Path(raw)
    lock, group_cluster, cluster_fold = _load_lock(split_dir)
    rows = _load_rows(split_dir)
    manifest = {x["path"]: x["sha256"] for x in json.loads((raw / "manifest_sha256.json").read_text(encoding="utf-8"))["tep"]}
    meta, gts, seen_gt, cats = {}, [], set(), set()
    for cap in hydro.CAP:
        b = (raw / f"cable_{cap}.json").read_bytes()
        if _sha(b) != lock["sha_nhan_nguon"].get(f"cable_{cap}.json"):
            raise DataError(f"nhan nguon cable_{cap}.json lech tep khoa")
        d = json.loads(b.decode("utf-8"))
        cat = {c["id"]: c["name"] for c in d["categories"]}
        cats.add(json.dumps(sorted(cat.items()), ensure_ascii=False))
        img = {}
        for im in d["images"]:
            fid = f"{DOMAIN}:{PurePosixPath(im['file_name']).with_suffix('')}"
            if fid in meta:
                raise DataError(f"frame_id trung: {fid}")
            meta[fid] = (im, cap, _parse_name(im["file_name"], cap))
            img[im["id"]] = fid
        for a in d["annotations"]:
            gid = f"{DOMAIN}:cable_{cap}:{a['id']}"
            if gid in seen_gt:
                raise DataError(f"gt_id trung: {gid}")
            seen_gt.add(gid)
            at = a.get("attributes") or {}
            if any(k not in at for k in ("anomaly_id", "gradation", "rotation")) or not at["gradation"]:
                raise DataError(f"{gid}: thieu anomaly_id / gradation / rotation")
            fid = img[a["image_id"]]
            x, y, w, h = a["bbox"]
            im = meta[fid][0]
            box = tuple(float(v) for v in (a["bbox"] if box_method == "raw_bbox" else rotated_aabb(x, y, w, h, float(at["rotation"]), im["width"], im["height"])))
            g = group_key(cap, at["anomaly_id"])
            gts.append(Gt(gid, fid, cat[a["category_id"]], box, box_method, g, g, at["gradation"], float(at["rotation"])))
    if len(cats) != 1:
        raise DataError("categories khac nhau giua cac tep nhan")
    gts.sort(key=lambda g: g.gt_id)
    # noi toan phan voi tep chia
    tep = {m[0]["file_name"]: fid for fid, m in meta.items()}
    if set(tep) != set(rows):
        raise DataError(f"lech tep chia: thieu {len(set(tep) - set(rows))}, thua {len(set(rows) - set(tep))}")
    gold_g = {g.source_group_id for g in gts}
    if gold_g != set(group_cluster):
        raise DataError(f"lech tep khoa: thieu {sorted(gold_g - set(group_cluster))[:3]}, thua {sorted(set(group_cluster) - gold_g)[:3]}")
    fg = collections.defaultdict(set)
    for g in gts:
        fg[g.frame_id].add(g.source_group_id)
    thieu = [p for p in tep if p not in manifest]
    if thieu:
        raise DataError(f"{len(thieu)} anh khong co trong manifest, vd {thieu[:2]}")
    fids = sorted(meta)
    with ThreadPoolExecutor(workers) as ex:
        sha = dict(zip(fids, ex.map(lambda f: _read_image(raw / meta[f][0]["file_name"], manifest[meta[f][0]["file_name"]], verify == "full"), fids)))
    frames = {}
    for fid in fids:
        im, cap, (video, no, side, luot) = meta[fid]
        r = rows[im["file_name"]]
        if set(filter(None, r["nhom"].split("|"))) != fg[fid]:
            raise DataError(f"{fid}: nhom tep chia {r['nhom']!r} khac nhan {sorted(fg[fid])}")
        cl = {group_cluster[g] for g in fg[fid]}
        if len(cl) > 1:
            raise DataError(f"{fid}: mang nhom cua {len(cl)} cum")
        cid = next(iter(cl), None)
        fold = int(r["fold"]) if r["fold"] != "" else None
        if cid is not None and cluster_fold[cid] != fold:
            raise DataError(f"{fid}: fold {fold} khac fold cum {cluster_fold[cid]}")
        frames[fid] = Frame(fid, PurePosixPath(im["file_name"]).name, DOMAIN, str(raw / im["file_name"]), im["width"], im["height"], cap, video, side, luot, no,
                            r["clean_status"], fold, cid, *sha[fid])
    same = collections.defaultdict(list)
    for f in frames.values():
        if f.image_content_id:
            same[f.image_content_id].append(f.frame_id)
    gold_version = {"box_method": box_method, "sha_nhan_nguon": lock["sha_nhan_nguon"], "split_sha256": lock["sha256"]}
    return Dataset(frames, gts, group_cluster, cluster_fold, gold_version, _sha(json.dumps(gold_version, sort_keys=True).encode()),
                   "hydro7-categories:" + _sha(next(iter(cats)).encode())[:16], ANNOTATION_POLICY_UNSET, {}, [sorted(v) for v in same.values() if len(v) > 1], verify)


def eval_set(ds, frame_ids=None):
    """Dataset (hoac tap con) -> score.EvalSet. Chia vai tung luot do fold_view (FID-001 v1.3), khong tu suy o day."""
    d = ds if frame_ids is None else ds.subset(frame_ids)
    return EvalSet(DOMAIN, d.frames, d.gts)
