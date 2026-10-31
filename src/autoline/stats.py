"""Bootstrap KTC (ALN-FID-005 v1.3 §3.2 hop dong bootstrap, FID-000 §3.9, QD 45, 47). VIET MOI, khong biet gi ve box / nhom:
moi chi so dua vao danh sach don vi (num, den) cua TUNG cum — gold + du doan cua cum di cung nhau; gia tri = tong num / tong den.
Phan vi 95 %, co hoan lai, rut dung so cum goc (trong tung tang neu co), n = 2.000, seed bat buoc, numpy.default_rng.
Lan lap mau so 0: bo + dem, KHONG rut bu. Wilson chi de lap ke hoach, khong bao lam KTC ket qua.
@req SRS-CS-006 SRS-CS-010"""
import math
from dataclasses import dataclass, field

import numpy as np

N_BOOT = 2000
INVALID_MAX = 0.05          # QD 45
INVALID_MAX_TAM = True      # chua co phan tich do nhay -> moi KTC mang PROVISIONAL
METHOD = "percentile"


class StatsError(ValueError):
    """Dau vao bootstrap sai hop dong: dung, khong tinh."""


@dataclass(frozen=True)
class Unit:
    """Mot don vi lay mau lai (cum): id · tu · mau · tang (None = khong phan tang)."""
    id: str
    num: float
    den: float
    stratum: str = None


@dataclass
class CIResult:
    """Dau ra FID-005: diem + trang thai · can · so cum · so lan thu / hop le / bo · seed · phuong phap."""
    point: float
    point_status: str
    low: float
    high: float
    ci_status: str
    ci_reason: str
    n_clusters: int
    n_attempted: int
    n_valid: int
    n_invalid: int
    invalid_rate: float
    seed: int
    method: str = METHOD
    threshold_status: str = "PROVISIONAL" if INVALID_MAX_TAM else None
    values: np.ndarray = field(default=None, repr=False)


def ci_status_from_counts(n_attempted, n_invalid):
    """So lan bo / so lan thu > 5 % -> INCONCLUSIVE; dung 5 % chua vuot. -> (trang thai, ly do)."""
    if n_attempted - n_invalid <= 0:
        return "INCONCLUSIVE", "khong co lan lap hop le"
    if n_invalid / n_attempted > INVALID_MAX:
        return "INCONCLUSIVE", f"{n_invalid} / {n_attempted} lan lap mau so 0, vuot {INVALID_MAX:.0%}"
    return "DEFINED", ""


def _sorted_units(units):
    units = sorted(units, key=lambda u: (u.stratum or "", u.id))     # khong phu thuoc thu tu dau vao
    ids = [u.id for u in units]
    if len(set(ids)) != len(ids):
        raise StatsError(f"cum trung / xuyen tang: {sorted(i for i in set(ids) if ids.count(i) > 1)[:5]}")
    if len({u.stratum is None for u in units}) > 1:
        raise StatsError("tron don vi co tang va khong tang")
    return units


def _draws(units, n, seed):
    """Ma tran n x so cum: chi so cum rut moi lan; rut TRONG tung tang, giu so cum moi tang."""
    if seed is None:
        raise StatsError("seed bat buoc")
    rng = np.random.default_rng(seed)
    cols = []
    for st in sorted({u.stratum or "" for u in units}):
        pos = np.array([i for i, u in enumerate(units) if (u.stratum or "") == st])
        cols.append(pos[rng.integers(0, len(pos), size=(n, len(pos)))])
    return np.hstack(cols)


def _ratio(num, den):
    with np.errstate(divide="ignore", invalid="ignore"):
        return num / den


def _finish(point, point_ok, vals, n, n_units, seed, return_values):
    n_invalid = n - len(vals)
    st, why = ci_status_from_counts(n, n_invalid)
    low, high = None, None
    if st == "DEFINED" and n_units < 2:
        st, why = "INCONCLUSIVE", "chi 1 cum, khong co bien thien de lay mau"
    if st == "DEFINED":
        low, high = (float(x) for x in np.percentile(vals, [2.5, 97.5]))
    return CIResult(point if point_ok else None, "DEFINED" if point_ok else "UNDEFINED", low, high, st, why, n_units, n, len(vals), n_invalid,
                    n_invalid / n, seed, values=vals if return_values else None)


def _empty(n, seed):
    return CIResult(None, "UNDEFINED", None, None, "UNDEFINED", "0 cum", 0, 0, 0, 0, None, seed)


def bootstrap_ci(units, n=N_BOOT, seed=None, return_values=False):
    """KTC 95 % cua tong num / tong den. Don vi lay mau: cum (Unit). Dieu kien truoc: id duy nhat (cum thuoc dung 1 tang), seed co."""
    units = _sorted_units(units)
    if seed is None:
        raise StatsError("seed bat buoc")
    if not units:
        return _empty(n, seed)
    num, den = np.array([u.num for u in units], float), np.array([u.den for u in units], float)
    d = _draws(units, n, seed)
    a, b = num[d].sum(1), den[d].sum(1)
    ok = b > 0
    return _finish(float(num.sum() / den.sum()) if den.sum() else None, bool(den.sum()), _ratio(a[ok], b[ok]), n, len(units), seed, return_values)


def paired_ci(units_moc, units_moi, n=N_BOOT, seed=None, return_values=False):
    """KTC 95 % cua hieu moi - moc (FID-000 §3.10): CUNG chi so cum rut cho 2 model. Hai ben phai cung tap cum — model thieu du doan o
    mot cum van co don vi cua cum do (gold thanh FN), khong bo rieng. Lan lap mot ben mau so 0 -> bo + dem."""
    a, b = _sorted_units(units_moc), _sorted_units(units_moi)
    if [(u.id, u.stratum) for u in a] != [(u.id, u.stratum) for u in b]:
        raise StatsError("hai model khac tap cum")
    if seed is None:
        raise StatsError("seed bat buoc")
    if not a:
        return _empty(n, seed)
    na, da = np.array([u.num for u in a], float), np.array([u.den for u in a], float)
    nb, db = np.array([u.num for u in b], float), np.array([u.den for u in b], float)
    d = _draws(a, n, seed)
    x, y, p, q = na[d].sum(1), da[d].sum(1), nb[d].sum(1), db[d].sum(1)
    ok = (y > 0) & (q > 0)
    good = bool(da.sum() and db.sum())
    return _finish(float(nb.sum() / db.sum() - na.sum() / da.sum()) if good else None, good, _ratio(p[ok], q[ok]) - _ratio(x[ok], y[ok]), n, len(a), seed, return_values)


def merge_clusters(cluster_of, content_of, stratum_of=None):
    """QD 47: anh cung image_content_id o 2 cum -> gop cac cum do khi LAY MAU (hop bac cau). Khong doi physical_unit_id, tep chia, so chinh.
    cluster_of = {frame: cum}, content_of = {frame: image_content_id hoac None}. Gop xuyen tang -> StatsError. -> {cum: cum dai dien}."""
    par = {c: c for c in cluster_of.values()}

    def find(x):
        while par[x] != x:
            par[x] = par[par[x]]
            x = par[x]
        return x
    first = {}
    for f, c in sorted(cluster_of.items()):
        k = content_of.get(f)
        if k is None:
            continue
        if k in first:
            a, b = sorted((find(first[k]), find(c)))
            par[b] = a
        first.setdefault(k, c)
    out = {c: find(c) for c in par}
    if stratum_of:
        for c, r in out.items():
            if stratum_of.get(c) != stratum_of.get(r):
                raise StatsError(f"anh trung noi 2 tang: {c}, {r}")
    return out


def merge_units(units, mapping):
    """Cong num, den cua cac cum gop lai."""
    t = {}
    for u in units:
        k = mapping.get(u.id, u.id)
        o = t.get(k)
        t[k] = Unit(k, u.num + (o.num if o else 0), u.den + (o.den if o else 0), u.stratum)
    return list(t.values())


def wilson_halfwidth(p, n, z=1.959964):
    """Nua do rong Wilson du kien: CHI de lap ke hoach (FID-000 §3.9), khong bao lam KTC ket qua."""
    return z / (1 + z * z / n) * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
