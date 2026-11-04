"""Cham theo hop dong ALN-FID-000 v0.6 (ALN-FID-005 v1.3 §3.2, dot 3a-1). VIET MOI — khong mang mac dinh LVL
(IoU 0,3 · quet nguong tren tap cham · NMS khong theo lop truoc ghep · du doan diem = TP). Dung lai y tuong `iou`, `match`
(Hungarian, trong so N + IoU) cua LVL `lvl/score.py` (nguon + sha: docs/records/SO_KE_THUA.md).
Box xywh, pixel anh goc, so thuc (quy uoc: autoline.geometry). Don vi ghep: box tren TUNG khung.
@req SRS-CS-006 SRS-CS-010"""
import hashlib
import json
import math
from collections import defaultdict
from dataclasses import asdict, dataclass, field
from importlib import metadata

import numpy as np
from scipy.optimize import linear_sum_assignment

from . import leak_guard, stats

IOU_MAIN = 0.5         # FID-000 §3.5: so chinh khoa 0,5
EPS = 1e-9              # box so thuc: IoU >= 0,5 - 1e-9 la ghep (FID-005 §3.2)
K_MAIN = 10             # FID-000 §3.6: K = 10 khoa
FID000_VERSION = "v0.6"
DEFECT, CLEAN, UNKNOWN = "DEFECT_PRESENT", "CONFIRMED_CLEAN", "UNKNOWN_OR_UNOBSERVABLE"


class ScoreError(ValueError):
    """Dau vao / cau hinh cham sai hop dong: dung, khong cham."""


@dataclass(frozen=True)
class Pred:
    """Mot du doan. score = None khi nguon khong co diem (VLM) — khong bao gio tu dien 0,5."""
    pred_id: str
    frame_id: str
    label: str
    box: tuple
    score: float = None


@dataclass(frozen=True)
class GoldBox:
    """Box gold toi thieu de ghep; autoline.data.Gt cung dung duoc (cung truong). source_group_id can cho chi so theo nhom."""
    gt_id: str
    frame_id: str
    label: str
    box: tuple
    source_group_id: str = ""


@dataclass
class MatchResult:
    """Ket qua ghep MOT khung: pairs = [(pred_id, gt_id, iou)] sap theo pred_id; fp = pred_id khong ghep; fn = gt_id khong ghep."""
    frame_id: str
    pairs: list = field(default_factory=list)
    fp: list = field(default_factory=list)
    fn: list = field(default_factory=list)


def iou(a, b):
    """IoU hai box xywh. Box khong co dien tich (diem, canh 0) -> 0."""
    ax2, ay2, bx2, by2 = a[0] + a[2], a[1] + a[3], b[0] + b[2], b[1] + b[3]
    iw, ih = min(ax2, bx2) - max(a[0], b[0]), min(ay2, by2) - max(a[1], b[1])
    if iw <= 0 or ih <= 0:
        return 0.0
    inter = iw * ih
    return inter / (a[2] * a[3] + b[2] * b[3] - inter)


def _check_box(box, who):
    if not isinstance(box, (tuple, list)) or len(box) != 4:
        raise ScoreError(f"{who}: box phai co 4 so xywh: {box!r}")
    try:
        v = [float(x) for x in box]
    except (TypeError, ValueError):
        raise ScoreError(f"{who}: box khong phai so: {box!r}") from None
    if not all(math.isfinite(x) for x in v):
        raise ScoreError(f"{who}: box NaN / vo cuc: {box!r}")
    if v[2] < 0 or v[3] < 0:
        raise ScoreError(f"{who}: canh am: {box!r}")


def _check_ids(items, attr):
    ids = [getattr(x, attr) for x in items]
    if any(not i or not isinstance(i, str) for i in ids):
        raise ScoreError(f"{attr} thieu / rong")
    if len(set(ids)) != len(ids):
        raise ScoreError(f"{attr} trung: {sorted(i for i in set(ids) if ids.count(i) > 1)[:5]}")


def _is_box(box):
    return box[2] > 0 and box[3] > 0


def _assign(preds, golds, thr):
    """Hungarian tren dau vao DA SAP. W = N + IoU neu IoU >= thr - EPS, nguoc lai 0; N = min(P, G) + 1.
    k cap hop le cho tong trong (kN, k(N + 1)]; k + 1 cap >= (k + 1)N > k(N + 1) vi N > k -> nhieu cap hon luon thang;
    cung so cap thi tong IoU lon hon thang (FID-005 §3.2 muc 4). Cap W = 0 bi loai."""
    if not preds or not golds:
        return []
    m = np.array([[iou(p.box, g.box) if _is_box(p.box) and _is_box(g.box) else 0.0 for g in golds] for p in preds])
    if not np.isfinite(m).all():
        raise ScoreError("IoU khong huu han")
    valid = m >= thr - EPS
    n = min(m.shape) + 1
    r, c = linear_sum_assignment(np.where(valid, n + m, 0.0), maximize=True)
    return [(preds[i].pred_id, golds[j].gt_id, float(m[i, j])) for i, j in zip(r, c) if valid[i, j]]


def match(preds, golds, iou=IOU_MAIN, by_class=True):
    """Ghep MOT khung (FID-000 §3.4): theo lop (by_class), 1–1, chi cap IoU >= iou; cuc dai so cap roi tong IoU.
    Khong tu NMS, khong top-K, khong gop box. Du doan khong phai box (diem, canh 0) khong ghep -> FP.
    Dieu kien truoc: moi pred / gold cung frame_id; pred_id, gt_id co va duy nhat; box 4 so huu han, canh >= 0.
    Don vi dem: box. Tra MatchResult (TP = len(pairs))."""
    preds, golds = list(preds), list(golds)
    _check_ids(preds, "pred_id")
    _check_ids(golds, "gt_id")
    for p in preds:
        _check_box(p.box, p.pred_id)
    for g in golds:
        _check_box(g.box, g.gt_id)
    frames = {x.frame_id for x in preds} | {x.frame_id for x in golds}
    if len(frames) > 1:
        raise ScoreError(f"match() chi ghep trong mot khung, gap {sorted(frames)[:3]}")
    preds = sorted(preds, key=lambda x: x.pred_id)            # sap truoc -> khong phu thuoc thu tu dau vao (S7)
    golds = sorted(golds, key=lambda x: x.gt_id)
    if by_class:
        pairs = []
        for lab in sorted({x.label for x in preds} | {x.label for x in golds}):
            pairs += _assign([p for p in preds if p.label == lab], [g for g in golds if g.label == lab], iou)
    else:
        pairs = _assign(preds, golds, iou)
    pairs.sort()
    hit_p, hit_g = {p for p, _, _ in pairs}, {g for _, g, _ in pairs}
    return MatchResult(next(iter(frames), None), pairs, [p.pred_id for p in preds if p.pred_id not in hit_p],
                       [g.gt_id for g in golds if g.gt_id not in hit_g])


def match_frames(preds, golds, frames, iou=IOU_MAIN, by_class=True):
    """Ghep tung khung trong `frames` (tap frame_id cua tap cham). Pred / gold o khung ngoai tap -> ScoreError.
    Khung khong co pred lan gold van co MatchResult rong. -> {frame_id: MatchResult}."""
    frames = set(frames)
    pb, gb = defaultdict(list), defaultdict(list)
    for p in preds:
        pb[p.frame_id].append(p)
    for g in golds:
        gb[g.frame_id].append(g)
    lac = (set(pb) | set(gb)) - frames
    if lac:
        raise ScoreError(f"{len(lac)} khung co pred / gold nhung khong thuoc tap cham, vd {sorted(lac)[:3]}")
    out = {}
    for f in sorted(frames):
        r = match(pb.get(f, []), gb.get(f, []), iou, by_class)
        r.frame_id = f
        out[f] = r
    return out

# ================================================================ chi so (FID-000 §3.3, §3.6, §3.14)
@dataclass
class MetricResult:
    """Mot so da cham (FID-005 §3.2): luon co tu / mau so + don vi. Mau so 0 -> value None, value_status UNDEFINED.
    Diem DEFINED ma KTC INCONCLUSIVE la hop le, report in ca hai. KTC gan sau boi stats."""
    name: str
    domain: str
    role: str                       # primary / secondary / diagnostic
    numerator: float
    denominator: float
    value: float = None
    value_status: str = "UNDEFINED"
    ci_status: str = "UNDEFINED"
    ci_reason: str = "chua tinh KTC"
    ci_low: float = None
    ci_high: float = None
    unit: str = ""
    resample_unit: str = ""
    n_clusters: int = None
    bootstrap_n_attempted: int = 0
    bootstrap_n_valid: int = 0
    bootstrap_n_invalid: int = 0
    bootstrap_invalid_rate: float = None
    threshold_status: str = None
    fid000_version: str = FID000_VERSION
    scoring_config_sha256: str = None
    iou: float = IOU_MAIN
    bootstrap_seed: int = None
    components: dict = field(default_factory=dict)


@dataclass
class EvalSet:
    """Tap cham mot mien: frames {frame_id: khung co pass_id, clean_status, video, independence_cluster_id}, golds = box gold."""
    domain: str
    frames: dict
    golds: list


@dataclass
class Scored:
    """Ket qua ghep ca tap (dau ra score_set): dau vao moi ham chi so. hit = tap gt_id da ghep."""
    eval: EvalSet
    preds: list
    matches: dict
    hit: set
    iou: float
    by_class: bool


def _check_set(preds, e):
    _check_ids(preds, "pred_id")
    _check_ids(e.golds, "gt_id")
    co_gold = {g.frame_id for g in e.golds}
    for f, fr in e.frames.items():
        st = fr.clean_status
        if st not in (DEFECT, CLEAN, UNKNOWN):
            raise ScoreError(f"{f}: clean_status la {st!r} (good flag khach khong phai bang chung am, Q3)")
        if (st == DEFECT) != (f in co_gold):
            raise ScoreError(f"{f}: clean_status {st} mau thuan voi gold")
    if any(not g.source_group_id for g in e.golds):
        raise ScoreError("gold thieu source_group_id")


def score_set(preds, e, iou=IOU_MAIN, by_class=True):
    """Ghep ca tap cham, khung nao ghep khung do. KHONG NMS, khong top-K truoc ghep (Q2). Dieu kien truoc: clean_status mot
    trong 3 gia tri + khop gold; id duy nhat toan tap; moi pred / gold o khung thuoc tap. Don vi: box tren khung."""
    preds = list(preds)
    _check_set(preds, e)
    m = match_frames(preds, e.golds, e.frames, iou, by_class)
    return Scored(e, preds, m, {g for r in m.values() for _, g, _ in r.pairs}, iou, by_class)


def _metric(s, name, role, num, den, unit, resample="independence_cluster_id", **kw):
    if s.iou != IOU_MAIN or not s.by_class:                  # so khac IoU 0,5 / khong theo lop chi la chan doan (FID-000 §3.5)
        role = "diagnostic"
    m = MetricResult(name, s.eval.domain, role, num, den, unit=unit, resample_unit=resample, iou=s.iou, **kw)
    if den:
        m.value, m.value_status = num / den, "DEFINED"
    return m


def recall_detect_pair(s):
    """Recall phat hien: cap (nhom, lop) co >= 1 box gold duoc ghep / moi cap co trong tap (FID-000 §3.3). Khong phai ti le
    phat hien du vet. Don vi: cap (nhom, lop). Nhom khong du doan van o mau so."""
    pairs, found = set(), set()
    for g in s.eval.golds:
        k = (g.source_group_id, g.label)
        pairs.add(k)
        if g.gt_id in s.hit:
            found.add(k)
    return _metric(s, "recall_detect_pair", "primary", len(found), len(pairs), "cap (nhom, lop)")


def recall_detect_group(s):
    """Nhom co >= 1 lop duoc phat hien / moi nhom. Bao kem, khong thay cap. Don vi: nhom."""
    groups = {g.source_group_id for g in s.eval.golds}
    found = {g.source_group_id for g in s.eval.golds if g.gt_id in s.hit}
    return _metric(s, "recall_detect_group", "secondary", len(found), len(groups), "nhom")


def _kept(s, kept):
    kept = set(kept)
    if kept - set(s.eval.frames):
        raise ScoreError("kept co khung ngoai tap cham")
    return kept


def coverage(s, kind="raw", per="group_pass", kept=None):
    """kind raw: moi khung co gold · workflow: chi khung `kept` dua nguoi sua (bat buoc co kept). per group_pass: tinh theo
    (nhom, luot), trung binh trong nhom, roi trung binh theo nhom · per box: gop theo box (bao kem). Luot khong co box gold
    khong vao mau so (FID-000 §3.3). Don vi xem `unit`; components giu ti le thanh phan tung nhom."""
    if kind not in ("raw", "workflow") or per not in ("group_pass", "box"):
        raise ScoreError(f"coverage kind / per sai: {kind}, {per}")
    if (kind == "workflow") != (kept is not None):
        raise ScoreError("workflow phai co kept; raw khong nhan kept")
    gold = s.eval.golds if kept is None else [g for g in s.eval.golds if g.frame_id in _kept(s, kept)]
    name = f"coverage_{kind}"
    if per == "box":
        return _metric(s, name + "_box", "secondary", sum(g.gt_id in s.hit for g in gold), len(gold), "box")
    t = defaultdict(lambda: defaultdict(lambda: [0, 0]))
    for g in gold:
        c = t[g.source_group_id][s.eval.frames[g.frame_id].pass_id]
        c[0] += g.gt_id in s.hit
        c[1] += 1
    each = {g: sum(a / b for a, b in p.values()) / len(p) for g, p in t.items()}
    return _metric(s, name, "primary", sum(each.values()), len(each), "(nhom, luot) -> nhom", components=each)


def retention_coverage(s, kept):
    """B1: box gold nam trong khung duoc giu / moi box gold. Bao bat buoc canh Workflow Coverage. Don vi: box."""
    kept = _kept(s, kept)
    return _metric(s, "retention_coverage", "primary", sum(g.frame_id in kept for g in s.eval.golds), len(s.eval.golds), "box")


def _fp_by(s):
    out = {DEFECT: 0, CLEAN: 0, UNKNOWN: 0}
    for f, r in s.matches.items():
        out[s.eval.frames[f].clean_status] += len(r.fp)
    return out


def fp_groups(s):
    """Q3: FP theo 3 nhom. (c) tren UNKNOWN bao rieng, khong vao Precision, khong vao bao nham khung sach."""
    c = _fp_by(s)
    return {"a_frame_co_gold": c[DEFECT], "b_confirmed_clean": c[CLEAN], "c_unknown": c[UNKNOWN]}


def precision(s):
    """TP / (TP + FP nhom a + FP nhom b); khung UNKNOWN ngoai moi mau so (Q3). Don vi: box."""
    c = _fp_by(s)
    tp = sum(len(r.pairs) for r in s.matches.values())
    return _metric(s, "precision", "primary", tp, tp + c[DEFECT] + c[CLEAN], "box")


def fp_per_tp(p):
    """Precision -> so box sai / 1 box dung: (1 - P) / P. P = 0 -> None."""
    return (1 - p) / p if p else None


def clean_fp(s):
    """Bao nham tren khung CONFIRMED_CLEAN: FP / khung sach · % khung sach co >= 1 FP. Mau so chi khung sach da xac nhan.
    Hydro: chi bao, khong vao cong (Q3). Lay mau lai theo doan video sach, khong theo khung (stats)."""
    clean = [f for f, x in s.eval.frames.items() if x.clean_status == CLEAN]
    fp = [len(s.matches[f].fp) for f in clean]
    return {"fp_per_frame": _metric(s, "clean_fp_per_frame", "secondary", sum(fp), len(clean), "khung sach", "doan video sach"),
            "frames_with_fp": _metric(s, "clean_frames_with_fp", "secondary", sum(x > 0 for x in fp), len(clean), "khung sach", "doan video sach")}


def _nms_top_k(preds, k):
    """R@10 (FID-000 §3.6): NMS cung lop IoU 0,5 tung lop, roi xep TOAN anh theo diem, lay toi da k. Tra list moi, khong sua dau vao."""
    keep = []
    for lab in sorted({p.label for p in preds}):
        kept_lab = []
        for p in sorted((q for q in preds if q.label == lab), key=lambda q: (-q.score, q.pred_id)):
            if all(iou(p.box, q.box) <= IOU_MAIN for q in kept_lab):
                kept_lab.append(p)
        keep += kept_lab
    return sorted(keep, key=lambda q: (-q.score, q.pred_id))[:k]


def r_at_k(preds, e, k=K_MAIN):
    """So phu R@10: cap (nhom, lop) co box dung trong top k sau NMS, tren BAN SAO du doan; khong dung lai cho so chinh.
    Nguon khong co diem -> UNDEFINED, ghi ly do. Don vi: cap (nhom, lop)."""
    if k != K_MAIN:
        raise ScoreError(f"K = {K_MAIN} khoa (FID-000 §3.6), nhan {k}")
    preds = list(preds)
    pairs = {(g.source_group_id, g.label) for g in e.golds}
    tam = Scored(e, preds, {}, set(), IOU_MAIN, True)
    if any(p.score is None for p in preds):
        m = _metric(tam, "r_at_10", "secondary", 0, 0, "cap (nhom, lop)")
        m.denominator, m.ci_reason = len(pairs), "nguon khong co diem, khong tinh R@10"
        return m
    by = defaultdict(list)
    for p in preds:
        by[p.frame_id].append(p)
    top = [p for ds in by.values() for p in _nms_top_k(ds, k)]
    s = score_set(top, e)
    found = {(g.source_group_id, g.label) for g in e.golds if g.gt_id in s.hit}
    return _metric(s, "r_at_10", "secondary", len(found), len(pairs), "cap (nhom, lop)")


# ================================================================ KTC: don vi lay mau theo tung chi so (FID-000 §3.9, Hydro)
def _clean_segments(e):
    """Doan video sach (FID-000 §3.9, Hydro): cac khung CONFIRMED_CLEAN lien nhau trong cung video, xep theo frame_no tren tap cham; moi khung
    trang thai khac cat doan. CACH HIEU cua Claude, FID chua dinh nghia "doan" — xem FID-005 §6 cau 15. -> {frame_id: 'sach:{video}:{khung dau}'}."""
    by = defaultdict(list)
    for f, x in e.frames.items():
        by[x.video].append((x.frame_no, f, x.clean_status))
    out = {}
    for v, fr in by.items():
        cur = None
        for no, f, st in sorted(fr):
            cur = (cur or f"sach:{v}:{no}") if st == CLEAN else None
            if cur:
                out[f] = cur
    return out


def _frame_units(e):
    """{frame_id: don vi}: khung co gold -> independence_cluster_id; khung sach -> doan sach; UNKNOWN -> khong co don vi."""
    seg = _clean_segments(e)
    out = {}
    for f, x in e.frames.items():
        if x.clean_status == DEFECT:
            if not x.independence_cluster_id:
                raise ScoreError(f"{f}: khung co gold thieu independence_cluster_id")
            out[f] = x.independence_cluster_id
        elif x.clean_status == CLEAN:
            out[f] = seg[f]
    return out


def metric_units(s, name, kept=None):
    """Don vi (num, den) cua chi so `name`, Hydro; tong cac don vi = tu / mau cua chi so. Cum khong co du doan van co don vi (gold thanh FN).
    Gop cum co anh trung noi dung (QD 47). LineVue chua co: don vi vet + doan do FID-002 cap (B2, B4). -> (units, {n_clusters_truoc, n_clusters_sau})."""
    e = s.eval
    if e.domain != "hydro":
        raise ScoreError(f"chua co don vi lay mau cho mien {e.domain} (FID-000 B2, B4, cho FID-002)")
    fu = _frame_units(e)
    t = defaultdict(lambda: [0.0, 0.0])

    def cong(u, a, b):
        t[u][0] += a
        t[u][1] += b

    if name in ("recall_detect_pair", "recall_detect_group"):
        key = (lambda g: (g.source_group_id, g.label)) if name == "recall_detect_pair" else (lambda g: g.source_group_id)
        unit, found = {}, set()
        for g in e.golds:
            unit.setdefault(key(g), set()).add(fu[g.frame_id])
            if g.gt_id in s.hit:
                found.add(key(g))
        for k, us in unit.items():
            if len(us) != 1:
                raise ScoreError(f"{k} nam o {len(us)} cum")
            cong(next(iter(us)), k in found, 1)
    elif name in ("coverage_raw", "coverage_workflow"):
        each = coverage(s, name.split("_")[1], kept=kept).components
        unit = defaultdict(set)
        for g in e.golds:
            unit[g.source_group_id].add(fu[g.frame_id])
        if any(len(u) != 1 for u in unit.values()):
            raise ScoreError("nhom nam o nhieu cum")
        for g, v in each.items():
            cong(next(iter(unit[g])), v, 1)
    elif name == "precision":
        for f, r in s.matches.items():
            if f in fu:
                cong(fu[f], len(r.pairs), len(r.pairs) + len(r.fp))
        for f in fu:
            t[fu[f]]
    elif name in ("clean_fp_per_frame", "clean_frames_with_fp"):
        for f, x in e.frames.items():
            if x.clean_status == CLEAN:
                n = len(s.matches[f].fp)
                cong(fu[f], n if name == "clean_fp_per_frame" else n > 0, 1)
    else:
        raise ScoreError(f"chi so khong co don vi lay mau: {name}")
    units = [stats.Unit(k, a, b) for k, (a, b) in t.items()]
    content = {f: getattr(e.frames[f], "image_content_id", None) for f in fu}
    merged = stats.merge_units(units, stats.merge_clusters(fu, content))
    return merged, {"n_clusters_truoc": len(units), "n_clusters_sau": len(merged)}


def attach_ci(m, units, seed, n=stats.N_BOOT):
    """Gan KTC vao MetricResult. Tong don vi phai bang tu / mau cua chi so — lech la lay mau khac so dang bao -> ScoreError."""
    if abs(sum(u.num for u in units) - m.numerator) > EPS or abs(sum(u.den for u in units) - m.denominator) > EPS:
        raise ScoreError(f"{m.name}: tong don vi lech tu / mau")
    c = stats.bootstrap_ci(units, n=n, seed=seed)
    m.ci_status, m.ci_reason, m.ci_low, m.ci_high = c.ci_status, c.ci_reason, c.low, c.high
    m.n_clusters, m.bootstrap_n_attempted, m.bootstrap_n_valid = c.n_clusters, c.n_attempted, c.n_valid
    m.bootstrap_n_invalid, m.bootstrap_invalid_rate, m.bootstrap_seed = c.n_invalid, c.invalid_rate, c.seed
    m.threshold_status = c.threshold_status
    return m

# ================================================================ cong nghiem thu (FID-000 §3.7, §3.8, A4, A5)
@dataclass
class DomainStatus:
    """Trang thai mot mien, mot tang. official chi True khi moi nguong da khoa."""
    status: str
    tier: int
    threshold_status: str
    official: bool
    reasons: list = field(default_factory=list)
    not_gated: list = field(default_factory=list)


@dataclass
class DomainResult:
    """role: target (mien khach, vao cong) · source (Hydro: bao de phat trien / kiem tut, khong vao cong)."""
    domain: str
    role: str
    tier1: DomainStatus
    tier2: DomainStatus


@dataclass
class GateResult:
    status: str
    policy: str
    threshold_status: str
    official: bool
    n_ok: int
    n_total: int
    warnings: list = field(default_factory=list)


REQUIRED = {1: ("recall_detect_pair", "coverage", "precision"), 2: ("time_saving", "recall_diff")}


def _gate_key(name):
    return "coverage" if name in ("coverage_raw", "coverage_workflow") else "recall_diff" if name.startswith("recall_diff:") else name


def domain_status(metrics, thresholds, tier, sufficiency=None):
    """Mot mien, mot tang (FID-000 §3.8): YES = can duoi KTC 95 % moi chi so cong >= nguong VA du du lieu · NO = can tren mot chi so < nguong ·
    con lai INCONCLUSIVE. Chi so chua co nguong hieu luc khong vao cong (A4). Tang 2 thieu so -> INCONCLUSIVE, khong phai "khong ap dung".
    KHONG tu dat nguong du lieu (B3): sufficiency = {rule_id, min_units, source} tu luat Andy duyet; khong co -> khong bao gio YES.
    Don vi: chi so + nguong khai vao. thresholds = {khoa: {value, tam}}."""
    if sufficiency is not None and any(not sufficiency.get(k) for k in ("rule_id", "min_units", "source")):
        raise ScoreError("luat du du lieu phai co rule_id, min_units, source")
    if tier not in REQUIRED:
        raise ScoreError(f"tang {tier}")
    gated, skip = {}, []
    for name, m in metrics.items():
        t = thresholds.get(_gate_key(name)) or {}
        (gated.setdefault(_gate_key(name), []).append((m, t)) if t.get("value") is not None else skip.append(name))
    tam = any(t.get("tam") for ms in gated.values() for _, t in ms) or any(m.threshold_status == "PROVISIONAL" for ms in gated.values() for m, _ in ms) or not gated
    no, unsure = [], []
    for k in REQUIRED[tier]:
        if k not in gated:
            unsure.append(f"thieu chi so cong {k}")
    for k, ms in gated.items():
        for m, t in ms:
            if m.ci_status != "DEFINED" or m.ci_low is None or m.ci_high is None:
                unsure.append(f"{m.name}: KTC {m.ci_status}")
            elif m.ci_high < t["value"]:
                no.append(f"{m.name}: can tren {m.ci_high:.3f} < {t['value']}")
            elif m.ci_low < t["value"]:
                unsure.append(f"{m.name}: KTC cat nguong {t['value']}")
            if sufficiency and m.denominator < sufficiency["min_units"]:
                unsure.append(f"{m.name}: {m.denominator} don vi < {sufficiency['min_units']} ({sufficiency['rule_id']})")
    if not sufficiency:
        unsure.append("chua co luat du du lieu duoc duyet (FID-000 §3.7, B3)")
    st = "NO" if no else "INCONCLUSIVE" if unsure else "YES"
    return DomainStatus(st, tier, "PROVISIONAL" if tam else "LOCKED", not tam, no + unsure, skip)


def _both(a, b):
    return "NO" if "NO" in (a, b) else "YES" if a == b == "YES" else "INCONCLUSIVE"


def release_gate(domains, policy="A", required=None):
    """Cong giao hang: tang 1 YES va tang 2 YES. A: mien khach hien tai · D: moi mien da cam ket (required) deu YES; mot NO -> NO; thieu mien /
    mot INCONCLUSIVE -> INCONCLUSIVE. Hydro (source) khong vao cong, chi canh bao. Khong co so gop du lieu tho (B) hay trung binh mien (C)."""
    if policy not in ("A", "D"):
        raise ScoreError(f"policy {policy}: chi co A, D (FID-000 §3.8)")
    if policy == "D" and not required:
        raise ScoreError("policy D phai khai required")
    src = [d for d in domains if d.role == "source"]
    tgt = {d.domain: d for d in domains if d.role == "target"}
    names = required if required else sorted(tgt)
    warn = [f"{d.domain}: tang 1 {d.tier1.status}, theo doi tut (khong vao cong)" for d in src if d.tier1.status != "YES"]
    ky = {n: _both(tgt[n].tier1.status, tgt[n].tier2.status) if n in tgt else "INCONCLUSIVE" for n in names}
    st = "INCONCLUSIVE" if not ky else "NO" if "NO" in ky.values() else "YES" if set(ky.values()) == {"YES"} else "INCONCLUSIVE"
    ds = [x for d in tgt.values() for x in (d.tier1, d.tier2)]
    locked = bool(ds) and len(tgt) >= len(names) and all(x.official for x in ds)
    return GateResult(st, policy, "LOCKED" if locked else "PROVISIONAL", locked, sum(v == "YES" for v in ky.values()), len(ky), warn)


def class_status(m, n_groups, threshold, n_video=None):
    """Trang thai mot lop trong pham vi: < 30 nhom (QD 11) · LineVue chi o 1 / 2 video gold (B3) · KTC khong co -> INCONCLUSIVE."""
    if n_groups < 30 or n_video == 1 or m.ci_status != "DEFINED":
        return "INCONCLUSIVE"
    return "YES" if m.ci_low >= threshold else "NO" if m.ci_high < threshold else "INCONCLUSIVE"


def class_summary(statuses):
    """Cau bao cao theo lop (§3.7): khong bao gio "ho tro du 7 lop" khi con lop chua YES."""
    return f"du bang chung cho {sum(v == 'YES' for v in statuses.values())} / {len(statuses)} lop"


# ================================================================ so sanh hai ung vien (FID-000 §3.10)
@dataclass
class CompareResult:
    status: str
    delta_point: float
    ci_low: float
    ci_high: float
    threshold_status: str
    official: bool
    n_clusters: int


META_CUNG = ("gold_version", "split_sha256", "inference_config", "confidence_threshold", "scoring_config_sha256")


def compare(units_moc, units_moi, meta_moc, meta_moi, delta, seed, n=stats.N_BOOT):
    """Hieu ghep cap moi - moc, cung chi so cum. DAT = can duoi > 0 va uoc luong DIEM >= delta · KHONG_DAT = can tren <= 0 · con lai INCONCLUSIVE.
    Chi so tren cung gold, chia, suy luan, nguong, cau hinh cham; lech -> ScoreError. delta = {value, tam}. Don vi: cum."""
    for k in META_CUNG:
        if k not in meta_moc or meta_moc.get(k) != meta_moi.get(k):
            raise ScoreError(f"compare: khac {k}")
    c = stats.paired_ci(units_moc, units_moi, n=n, seed=seed)
    st = "INCONCLUSIVE"
    if c.ci_status == "DEFINED":
        st = "DAT" if c.low > 0 and c.point >= delta["value"] else "KHONG_DAT" if c.high <= 0 else "INCONCLUSIVE"
    tam = bool(delta.get("tam")) or c.threshold_status == "PROVISIONAL"
    return CompareResult(st, c.point, c.low, c.high, "PROVISIONAL" if tam else "LOCKED", not tam, c.n_clusters)


# ================================================================ nguong confidence + cau hinh cham + chong ro
NGUONG_KEYS = ("value", "calibration_manifest_sha256", "fold_chon", "criterion", "chosen_by", "config_version", "config_sha256", "locked_at")


def apply_confidence(preds, policy):
    """Mot nguong, doc tu cau hinh co nguon (FID-005 §3.2). KHONG co duong quet nguong tren tap cham: truyen danh sach -> ScoreError."""
    if not isinstance(policy, dict) or any(k not in policy or policy[k] in (None, "") for k in NGUONG_KEYS):
        raise ScoreError(f"nguong confidence thieu nguon, can {NGUONG_KEYS}")
    if isinstance(policy["value"], bool) or not isinstance(policy["value"], (int, float)):
        raise ScoreError("nguong confidence phai la MOT so")
    if any(p.score is None for p in preds):
        raise ScoreError("du doan khong co diem, khong ap nguong duoc")
    return [p for p in preds if p.score >= policy["value"]]


def official_preflight(selection, eval_fold, config_sha, out_dir=None):
    """Cua kiem leak_guard truoc cham chinh thuc k-fold. `selection` = tep nguong khoa (co fold_chon, config_sha256). Fold cham nam trong tap da
    chon -> LeakGuardError R26. Khong chung minh dong doi gold / fold khi H1–H3 chua va (FID-006)."""
    return leak_guard.preflight("score_eval", selection=selection, eval_fold=eval_fold, config_sha=config_sha, out_dir=out_dir)


def check_disjoint(e, other, holdout_videos=()):
    """FID-000 §3.12: tap cham e va tap train / hieu chinh `other` giao nhau theo (a) nhom, (b) khung, (c) video holdout -> LeakGuardError."""
    g = {x.source_group_id for x in e.golds} & {x.source_group_id for x in other.golds}
    if g:
        raise leak_guard.LeakGuardError("FID000-3.12", f"nhom o ca hai phia: {sorted(g)[:3]}", sorted(g))
    f = set(e.frames) & set(other.frames)
    if f:
        raise leak_guard.LeakGuardError("FID000-3.12", f"khung o ca hai phia: {sorted(f)[:3]}", sorted(f))
    v = {x.video for x in other.frames.values()} & set(holdout_videos)
    if v:
        raise leak_guard.LeakGuardError("FID000-3.12", f"video holdout trong train / hieu chinh: {sorted(v)}", sorted(v))


def scoring_config(iou=IOU_MAIN, official=True, by_class=True):
    """Cau hinh cham + phien ban goi (doc qua importlib.metadata). Chinh thuc khoa IoU 0,5, theo lop (FID-000 §3.5); doi phien ban goi = cau hinh khac."""
    if official and (iou != IOU_MAIN or not by_class):
        raise ScoreError(f"cham chinh thuc khoa iou = {IOU_MAIN}, theo lop")
    return {"iou": iou, "by_class": by_class, "nms_truoc_ghep": False, "r_at_k": {"k": K_MAIN, "nms_iou": IOU_MAIN}, "fid000_version": FID000_VERSION,
            "env": {p: metadata.version(p) for p in ("numpy", "scipy", "pillow", "pycocotools")}}


def scoring_config_sha(cfg):
    return hashlib.sha256(json.dumps(cfg, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")).hexdigest()


# ================================================================ khoi bao cao (FID-000 §3.11, FID-005 §3.2)
BAT_BUOC = {"gate": (), "metrics": (), "by_class": (), "by_strata": (), "kfold": (), "reference": (), "conclusion": (), "clean_status_counts": (),
            "leak_guard_status": (), "provenance_status": (),
            "diagnostics": ("iou_075", "ghep_tam", "iou_03", "gold_cung_lop_nhom_khung"),
            "versions": ("fid000_version", "gold_version", "confidence_threshold", "calibration_set", "class_scope"),
            "hashes": ("data_sha256", "split_sha256", "scoring_config_sha256"),
            "duplicates": ("n_khung", "n_nhom", "frame_ids", "near_duplicates"), "policy": ("nguong", "nms"), "bootstrap": ("seed", "n")}
GHI_CHU_A7 = "Recall phat hien (nhom, lop) != phat hien du vet: bao cung Raw-frame Coverage va Coverage theo box"


def report_block(**v):
    """Khoi bao cao bat buoc. Thieu mot truong -> status INCOMPLETE + danh sach `missing`. So chinh tinh voi IoU != 0,5 -> ScoreError.
    In ca value_status lan ci_status tung chi so. Workflow Coverage khong duoc bao mot minh (B1); Recall, Coverage, Coverage box bao cung nhau (A7)."""
    thieu = [k for k in BAT_BUOC if k not in v]
    thieu += [f"{k}.{x}" for k, xs in BAT_BUOC.items() if k in v for x in xs if x not in v[k]]
    m = v.get("metrics") or {}
    for k in ("recall_detect_pair", "precision"):
        if k not in m:
            thieu.append(f"metrics.{k}")
    if not {"coverage_raw", "coverage_workflow"} & set(m) or "coverage_raw_box" not in m:
        thieu.append("metrics.coverage + coverage_raw_box (A7)")
    if "coverage_workflow" in m and "retention_coverage" not in m:
        thieu.append("metrics.retention_coverage (B1)")
    for x in m.values():
        if x.role == "primary" and x.iou != IOU_MAIN:
            raise ScoreError(f"{x.name}: so chinh tinh voi IoU {x.iou}")
    if any(x.domain != "hydro" for x in m.values()) and "conclusion" in v and "tren tap video gold" not in v["conclusion"]:
        thieu.append("conclusion: phai ghi 'tren tap video gold vX'")
    if "ho tro du" in str((v.get("by_class") or {}).get("ket_luan", "")):
        thieu.append("by_class.ket_luan: khong duoc ghi 'ho tro du'")
    return {"status": "INCOMPLETE" if thieu else "COMPLETE", "missing": thieu, "ghi_chu_a7": GHI_CHU_A7,
            **{k: x for k, x in v.items() if k != "metrics"}, "metrics": {k: asdict(x) for k, x in m.items()}}


# ================================================================ FID-000 v0.8 §3.15 (QD 120 / 121): Stage 0 / 1 tu dong hoa
# Bo sung, khong doi §3.0–§3.14 (cac ham tren van mang FID000_VERSION v0.6). Box: khong theo lop tru khi ghi ro.
FID000_V08 = "v0.8"
FID000_V09 = "v0.9"                 # QD 129: so_chinh_nhap — box loai bat_dinh ra khoi mau so P @ 0,5
N_VET_DU = 30                      # QD 11: lop < 30 vet -> INCONCLUSIVE theo lop
LOVO_BAT_BUOC_DUOI = 20            # N10: so luot quay < 20 -> bat buoc bao leave-one-video-out
SO_CHINH_NHAP = "R / P @ IoU 0.5 (FID-000 §3.5, QD 94)"


def _frac(num, den):
    return {"num": num, "den": den, "value": num / den if den else None, "value_status": "DEFINED" if den else "UNDEFINED"}


def _tam(b):
    return b[0] + b[2] / 2, b[1] + b[3] / 2


def _tam_trong(b, g):
    """Tam box b nam trong box g (bien tinh la trong)."""
    x, y = _tam(b)
    return g[0] <= x <= g[0] + g[2] and g[1] <= y <= g[1] + g[3]


def _theo_khung(items):
    out = defaultdict(list)
    for x in items:
        out[x.frame_id].append(x)
    return out


def precision_ba_loai(preds, golds, frames, iou=IOU_MAIN):
    """N2: ghep box KHONG theo lop (1–1, IoU >= iou) roi xet lop tren cap da ghep.
    box_precision = TP box / box may · class_precision = cap dung lop / TP box · end_to_end_precision = cap dung lop / box may.
    Recall tuong ung: box_recall · class_recall_on_found (= class_precision voi ghep 1–1) · end_to_end_recall = cap dung lop / gold."""
    preds, golds = list(preds), list(golds)
    lp, lg = {p.pred_id: p.label for p in preds}, {g.gt_id: g.label for g in golds}
    pairs = [x for r in match_frames(preds, golds, frames, iou, by_class=False).values() for x in r.pairs]
    tp, dung = len(pairs), sum(lp[p] == lg[g] for p, g, _ in pairs)
    return {"box_precision": _frac(tp, len(preds)), "box_recall": _frac(tp, len(golds)),
            "class_precision": _frac(dung, tp), "class_recall_on_found": _frac(dung, tp),
            "end_to_end_precision": _frac(dung, len(preds)), "end_to_end_recall": _frac(dung, len(golds)),
            "iou": iou, "fid000_version": FID000_V08}


def fp_ba_loai(preds, golds, frames, bat_dinh=None, iou=IOU_MAIN):
    """N3 (v0.8): moi box may khong khop (ghep 1–1 khong theo lop @ iou) xep 1 loai, xet theo thu tu:
    fp_keo = tam trong vet CHUA khop -> nguoi keo sua · fp_trung = tam trong vet DA khop boi box khac -> xoa (duplicate_of) ·
    bat_dinh = tam trong vung bat_dinh -> bao rieng, khong vao loai FP nao · fp_xoa = con lai -> xoa.
    bat_dinh: {frame_id: [box xywh]}. p_tam = 1 - (fp_xoa + fp_trung) / box may."""
    bat_dinh = bat_dinh or {}
    pf, gf = _theo_khung(preds), _theo_khung(golds)
    loai, dup = {}, {}
    for f, r in match_frames(preds, golds, frames, iou, by_class=False).items():
        khop = {g for _, g, _ in r.pairs}
        for p, _, _ in r.pairs:
            loai[p] = "tp"
        gs = sorted(gf.get(f, []), key=lambda g: g.gt_id)
        for p in (x for x in pf.get(f, []) if x.pred_id in set(r.fp)):
            chua = [g for g in gs if g.gt_id not in khop and _tam_trong(p.box, g.box)]
            roi = [g for g in gs if g.gt_id in khop and _tam_trong(p.box, g.box)]
            if chua:
                loai[p.pred_id] = "fp_keo"
            elif roi:
                loai[p.pred_id], dup[p.pred_id] = "fp_trung", roi[0].gt_id
            elif any(_tam_trong(p.box, b) for b in bat_dinh.get(f, [])):
                loai[p.pred_id] = "bat_dinh"
            else:
                loai[p.pred_id] = "fp_xoa"
    dem = {k: sum(v == k for v in loai.values()) for k in ("tp", "fp_xoa", "fp_trung", "fp_keo", "bat_dinh")}
    n = len(loai)
    return {**dem, "n_pred": n, "loai": loai, "duplicate_of": dup, "p_tam": _frac(n - dem["fp_xoa"] - dem["fp_trung"], n),
            "iou": iou, "fid000_version": FID000_V08}


def box_anh_sach(preds, golds, frames):
    """N4: TONG box may tren anh khong co vet + SO anh do (khong ghi 'box / anh' mo ho)."""
    co_vet = {g.frame_id for g in golds}
    sach = set(frames) - co_vet
    return {"box_tong": sum(p.frame_id in sach for p in preds), "so_anh_sach": len(sach), "fid000_version": FID000_V08}


def class_metrics(y_true, y_pred, classes, uncertain="uncertain", conf=None, runs=None, n_bins=10):
    """N5: goi lop tren box gold (khau B). y_pred = uncertain -> tu choi (khong vao selective, tinh la truot o recall).
    conf: diem tin cay tung du doan (None cho uncertain) -> ECE (bin deu n_bins, tren phan khong tu choi).
    runs: [[nhan luot 1, 2, 3], ...] -> nhat quan 3 luot = ti le muc cung nhan moi luot."""
    if len(y_true) != len(y_pred) or (conf is not None and len(conf) != len(y_true)):
        raise ScoreError("class_metrics: do dai y_true / y_pred / conf lech")
    n = len(y_true)
    phu = [i for i in range(n) if y_pred[i] != uncertain]
    conf_m = {t: defaultdict(int) for t in classes}
    for t, p in zip(y_true, y_pred):
        if t not in conf_m:
            raise ScoreError(f"class_metrics: lop gold ngoai danh sach: {t!r}")
        conf_m[t][p] += 1
    theo_lop, f1s, recs = {}, [], []
    for c in classes:
        dung = conf_m[c][c]
        n_true, n_goi = sum(conf_m[c].values()), sum(conf_m[t][c] for t in classes)
        p_, r_ = (dung / n_goi if n_goi else None), (dung / n_true if n_true else None)
        f1 = 2 * p_ * r_ / (p_ + r_) if p_ and r_ else (0.0 if n_true else None)
        theo_lop[c] = {"n": n_true, "precision": p_, "recall": r_, "f1": f1}
        if n_true:
            f1s.append(f1)
            recs.append(r_)
    ece = None
    if conf is not None and phu:
        bins = defaultdict(list)
        for i in phu:
            bins[min(int(conf[i] * n_bins), n_bins - 1)].append(i)
        ece = sum(len(ix) / len(phu) * abs(np.mean([conf[i] for i in ix]) - np.mean([y_true[i] == y_pred[i] for i in ix]))
                  for ix in bins.values())
    return {"n": n, "coverage": len(phu) / n if n else None, "uncertain_rate": 1 - len(phu) / n if n else None,
            "selective_accuracy": sum(y_true[i] == y_pred[i] for i in phu) / len(phu) if phu else None,
            "macro_f1": float(np.mean(f1s)) if f1s else None, "balanced_accuracy": float(np.mean(recs)) if recs else None,
            "theo_lop": theo_lop, "confusion": {t: dict(v) for t, v in conf_m.items()}, "ece": ece,
            "nhat_quan_3_luot": sum(len(set(r)) == 1 for r in runs) / len(runs) if runs else None, "fid000_version": FID000_V08}


def verifier_metrics(hang, nguong):
    """N9: hang = [(diem, box_dung, gt_id | None)]; nhan khi diem >= nguong. AUROC (hoa tinh 0,5) · false acceptance =
    box sai duoc nhan / box sai · false rejection = box dung bi loai / box dung · vet_mat = vet co box dung nhung moi box dung bi loai."""
    pos, neg = [d for d, ok, _ in hang if ok], [d for d, ok, _ in hang if not ok]
    auroc = (sum(1.0 if a > b else 0.5 if a == b else 0.0 for a in pos for b in neg) / (len(pos) * len(neg))) if pos and neg else None
    con = defaultdict(bool)
    for d, ok, g in hang:
        if ok and g is not None:
            con[g] |= d >= nguong
    far = sum(d >= nguong for d in neg) / len(neg) if neg else None
    return {"auroc": auroc, "false_acceptance_rate": far, "ti_le_box_sai_bo_duoc": None if far is None else 1 - far,
            "false_rejection_rate": sum(d < nguong for d in pos) / len(pos) if pos else None,
            "vet_mat": sum(not v for v in con.values()), "nguong": nguong, "fid000_version": FID000_V08}


def lovo(video_of, fn):
    """N10: leave-one-video-out. video_of = {frame_id: luot quay}; fn(list frame_id) -> so. Bo lan luot tung luot quay,
    bao so con lai + min / max. bat_buoc = so luot quay < 20."""
    vids = sorted(set(video_of.values()))
    if len(vids) < 2:
        raise ScoreError("lovo: can >= 2 luot quay")
    theo = {v: fn(sorted(f for f, x in video_of.items() if x != v)) for v in vids}
    vals = [x for x in theo.values() if x is not None]
    return {"theo_video_bo": theo, "min": min(vals) if vals else None, "max": max(vals) if vals else None, "n_video": len(vids),
            "bat_buoc": len(vids) < LOVO_BAT_BUOC_DUOI, "fid000_version": FID000_V08}


def _o_box(box, shape):
    x0, y0 = max(0, int(math.floor(box[0]))), max(0, int(math.floor(box[1])))
    return y0, min(shape[0], int(math.ceil(box[1] + box[3]))), x0, min(shape[1], int(math.ceil(box[0] + box[2])))


def mask_metrics(mask, box):
    """N12 (chua co mask gold): mask_fill = px mask trong box / px box · mask_tran = px mask ngoai box / px mask · so_manh (lien thong 8)."""
    from scipy import ndimage
    m = np.asarray(mask, bool)
    y0, y1, x0, x1 = _o_box(box, m.shape)
    trong, tong, dt = int(m[y0:y1, x0:x1].sum()), int(m.sum()), max(0, y1 - y0) * max(0, x1 - x0)
    return {"mask_fill": trong / dt if dt else None, "mask_tran": (tong - trong) / tong if tong else None,
            "so_manh": int(ndimage.label(m, structure=np.ones((3, 3)))[1]), "fid000_version": FID000_V08}


def mask_iou(a, b):
    """N12: IoU hai mask cung co. Ca hai rong -> None."""
    a, b = np.asarray(a, bool), np.asarray(b, bool)
    u = int((a | b).sum())
    return int((a & b).sum()) / u if u else None


def boundary_iou(a, b, d=2):
    """N12 (chan doan vet manh / xien): IoU cua dai bien rong d px (mask tru phan an mon d lan)."""
    from scipy import ndimage

    def bien(m):
        m = np.asarray(m, bool)
        return m & ~ndimage.binary_erosion(m, iterations=d, border_value=0)
    return mask_iou(bien(a), bien(b))


def muc_tu_dong(n_vet, ci_low, coverage, nguong_l2, nguong_cov, n_lo_moi_dat=0, loi_lot=None, nguong_loi_lot=None,
                threshold_status="PROVISIONAL"):
    """N6 (QD 119) cho MOT lop: < 30 vet -> INCONCLUSIVE, giu L1 (QD 11) · L2 khi can duoi KTC class_precision >= nguong_l2
    va coverage >= nguong_cov · L3 khi dieu kien L2 giu qua >= 2 lo moi va loi_lot <= nguong. Nguong PROVISIONAL toi khi Andy duyet."""
    if n_vet < N_VET_DU:
        return {"muc": "L1", "status": "INCONCLUSIVE", "ly_do": f"{n_vet} vet < {N_VET_DU} (QD 11)", "threshold_status": threshold_status}
    if ci_low is None or coverage is None or ci_low < nguong_l2 or coverage < nguong_cov:
        return {"muc": "L1", "status": "DEFINED", "threshold_status": threshold_status}
    l3 = n_lo_moi_dat >= 2 and loi_lot is not None and nguong_loi_lot is not None and loi_lot <= nguong_loi_lot
    return {"muc": "L3" if l3 else "L2", "status": "DEFINED", "threshold_status": threshold_status}


def so_chinh_nhap(preds, golds, frames, co_ma_vet, by_class=False, bat_dinh=None):
    """N1: so chinh cong nhap = R / P @ IoU 0,5. R ghep tam + IoU 0,3 = chan doan, bao canh, khong lam dieu kien cong.
    LineVue chua co ma vet (co_ma_vet=False) -> goi 'R box' (don vi box gold), Recall (nhom, lop) INCONCLUSIVE (B4).
    v0.9 (QD 129): box loai `bat_dinh` cua N3 (khong khop, tam trong vung bat_dinh) ra khoi mau so P; P moi box = chan doan."""
    preds, golds = list(preds), list(golds)

    def tp(t):
        return sum(len(r.pairs) for r in match_frames(preds, golds, frames, t, by_class).values())
    t5, gf = tp(IOU_MAIN), _theo_khung(preds)
    n_bd = fp_ba_loai(preds, golds, frames, bat_dinh)["bat_dinh"] if bat_dinh else 0
    r_tam = sum(any(_tam_trong(p.box, g.box) for p in gf.get(g.frame_id, [])) for g in golds)
    rdp = ({"status": "CAN_TINH", "ghi_chu": "dung recall_detect_pair()"} if co_ma_vet else
           {"status": "INCONCLUSIVE", "ly_do": "chua co ma vet xuyen khung (FID-000 B4)"})
    return {"so_chinh": SO_CHINH_NHAP, "R_box_05": _frac(t5, len(golds)), "P_05": _frac(t5, len(preds) - n_bd), "n_bat_dinh": n_bd,
            "recall_detect_pair": rdp, "chan_doan": {"R_box_03": _frac(tp(0.3), len(golds)), "R_tam": _frac(r_tam, len(golds)),
                                                     "P_05_moi_box": _frac(t5, len(preds))},
            "fid000_version": FID000_V09}


def chi_phi(usd, gpu_giay, so_anh):
    """N11: USD API / anh · giay GPU / anh."""
    if so_anh <= 0:
        raise ScoreError("chi_phi: so_anh phai > 0")
    return {"usd_anh": usd / so_anh, "gpu_giay_anh": gpu_giay / so_anh, "so_anh": so_anh, "fid000_version": FID000_V08}