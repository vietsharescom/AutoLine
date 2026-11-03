"""Chấm GPT tìm vùng (khâu A, bỏ lớp) — ALN-EXP-019 README §2.2–§2.5 + QĐ 94 (D6 4 trạng thái).

Box xywh pixel ảnh gốc. Thước chính = `autoline.score.match(by_class=False, iou=0,5)` (1–1 Hungarian). Thước tâm, hit theo vết,
`bat_dinh`, bootstrap theo cụm, D6 viết mới ở đây (không chép LVL).
Ghi chú toán học (V0): với box GPT A và vùng B, IoU(A, B) ≥ 0,5 ⇒ |A ∩ B| / |A| ≥ 0,5 — nên luật "IoU ≥ 0,5 nhưng < 50 % diện tích
trong vùng → FP + cờ bao trùm" (README §2.2 (3)) không bao giờ xảy ra; bộ đếm `bao_trum_bat_dinh` giữ để báo đúng hợp đồng (luôn 0).
@req SRS-CS-006"""
import random

import numpy as np
from scipy.optimize import linear_sum_assignment

from . import score

TRANG_THAI = ("DUNG", "TIEP", "TIEP_CANH_BAO", "INCONCLUSIVE")


def _tam(b):
    return b[0] + b[2] / 2, b[1] + b[3] / 2


def tam_trong(pred, ref, no_px, no_ti_le):
    """Tâm box GPT nằm trong box tham chiếu nới mỗi cạnh max(no_px, no_ti_le × cạnh ngắn) — `center_hit_v0`."""
    cx, cy = _tam(pred)
    d = max(no_px, no_ti_le * min(ref[2], ref[3]))
    return ref[0] - d <= cx <= ref[0] + ref[2] + d and ref[1] - d <= cy <= ref[1] + ref[3] + d


def ghep_tam(preds, refs, no_px, no_ti_le):
    """1–1 Hungarian trên cặp đủ điều kiện tâm: cực đại số cặp rồi cực tiểu tổng khoảng cách tâm. preds / refs = [(id, box)]."""
    if not preds or not refs:
        return []
    preds, refs = sorted(preds), sorted(refs)
    dist = np.array([[np.hypot(*np.subtract(_tam(p), _tam(r))) for _, r in refs] for _, p in preds])
    ok = np.array([[tam_trong(p, r, no_px, no_ti_le) for _, r in refs] for _, p in preds])
    big = float(dist.max()) + 1.0 if dist.size else 1.0
    n = min(ok.shape) + 1
    w = np.where(ok, n * big + (big - dist), 0.0)                      # nhiều cặp hơn luôn thắng; cùng số cặp → gần hơn thắng
    r, c = linear_sum_assignment(w, maximize=True)
    return [(preds[i][0], refs[j][0]) for i, j in zip(r, c) if ok[i, j]]


def _trong_vung(a, b):
    """Tỉ lệ diện tích box a nằm trong vùng b."""
    iw = min(a[0] + a[2], b[0] + b[2]) - max(a[0], b[0])
    ih = min(a[1] + a[3], b[1] + b[3]) - max(a[1], b[1])
    return (iw * ih) / (a[2] * a[3]) if iw > 0 and ih > 0 else 0.0


def _vung_ignore(bat_dinh, che_do):
    if che_do == "a":
        return [v["box"] for v in bat_dinh]
    if che_do == "b":
        return [v["box"] for v in bat_dinh if v.get("ly_do") == "ngoai_7_lop"]
    raise ValueError(f"che_do {che_do!r}")


def cham_anh(preds, refs, bat_dinh, cfg, che_do="a"):
    """Một ảnh. preds = [(pred_id, box)] (thứ tự id = thứ tự GPT trả); refs = [{id, box, defect_id}]; bat_dinh = [{box, ly_do}].
    -> {iou: {tp, fp, fn, ignore}, tam: {…}, vet_tim_thay, so_vet, box_moi_vet, box_hong, bao_trum_bat_dinh, fp_id, fn_id}."""
    hong = [p for p in preds if not (p[1][2] > 0 and p[1][3] > 0)]
    preds = [p for p in preds if p not in hong]
    vung = _vung_ignore(bat_dinh, che_do)
    out = {"box_hong": len(hong), "bao_trum_bat_dinh": 0}
    # thước chính: IoU 1–1 bỏ lớp
    m = score.match([score.Pred(pid, "a", "x", tuple(b)) for pid, b in preds],
                    [score.GoldBox(r["id"], "a", "x", tuple(r["box"])) for r in refs], iou=cfg["iou"], by_class=False)
    ign, fp = [], []
    for pid in m.fp:
        b = dict(preds)[pid]
        if any(_trong_vung(b, v) >= cfg["bat_dinh_dien_tich"] for v in vung):
            ign.append(pid)
        else:
            if any(score.iou(b, v) >= cfg["iou"] for v in vung):
                out["bao_trum_bat_dinh"] += 1                         # luôn 0 về toán (docstring) — giữ để báo theo hợp đồng
            fp.append(pid)
    out["iou"] = {"tp": len(m.pairs), "fp": len(fp), "fn": len(m.fn), "ignore": len(ign)}
    out["fp_id"], out["fn_id"] = fp, list(m.fn)
    # thước tâm (chẩn đoán): 1–1 theo khoảng cách tâm
    cap = ghep_tam(preds, [(r["id"], r["box"]) for r in refs], cfg["tam_no_px"], cfg["tam_no_ti_le"])
    hit_p = {p for p, _ in cap}
    con = [(pid, b) for pid, b in preds if pid not in hit_p]
    ign_t = [pid for pid, b in con if any(tam_trong(b, v, cfg["tam_no_px"], cfg["tam_no_ti_le"]) for v in vung)]
    out["tam"] = {"tp": len(cap), "fp": len(con) - len(ign_t), "fn": len(refs) - len(cap), "ignore": len(ign_t)}
    # hit theo vết (Defect Coverage — phụ): nhiều–một
    box_moi_vet = {}
    for r in refs:
        n = sum(tam_trong(b, r["box"], cfg["tam_no_px"], cfg["tam_no_ti_le"]) for _, b in preds)
        if n:
            box_moi_vet[r["defect_id"]] = box_moi_vet.get(r["defect_id"], 0) + n
    out["vet_tim_thay"] = sorted(box_moi_vet)
    out["so_vet"] = len({r["defect_id"] for r in refs})
    out["box_moi_vet"] = box_moi_vet
    # chẩn đoán README v1.1 (QĐ 96) — không vào D6: phủ (≥ ngưỡng diện tích vết nằm trong 1 box GPT), box gộp, FP theo cỡ
    nguong = cfg.get("phu_ti_le", 0.5)
    phu, gop = set(), []
    for _, b in preds:
        trong = [r["defect_id"] for r in refs if _trong_vung(r["box"], b) >= nguong]
        phu.update(trong)
        if len(set(trong)) >= 2:
            gop.append(len(set(trong)))
    out["phu"], out["box_gop"], out["vet_moi_box_gop"] = sorted(phu), len(gop), gop
    nho = cfg.get("fp_nho_px", 10)
    bp = dict(preds)
    out["fp_nho"] = sum(min(bp[i][2], bp[i][3]) < nho for i in fp)
    out["fp_lon"] = len(fp) - out["fp_nho"]
    out["dien_tich_box_gpt"] = [b[2] * b[3] for _, b in preds]
    return out


def _prf(tp, fp, fn):
    p = tp / (tp + fp) if tp + fp else None
    r = tp / (tp + fn) if tp + fn else None
    f1 = 2 * p * r / (p + r) if p is not None and r is not None and p + r else (0.0 if p is not None and r is not None else None)
    return p, r, f1


def tong_hop(kq, thuoc):
    """Cộng đếm qua các ảnh → P, R, F1, FP / ảnh (README §2.3)."""
    tp, fp, fn, ig = (sum(k[thuoc][x] for k in kq) for x in ("tp", "fp", "fn", "ignore"))
    p, r, f1 = _prf(tp, fp, fn)
    return {"tp": tp, "fp": fp, "fn": fn, "ignore": ig, "p": p, "r": r, "f1": f1, "fp_anh": fp / len(kq) if kq else None,
            "so_anh": len(kq)}


def bootstrap(kq, thuoc, n, seed):
    """KTC 95 % lấy mẫu lại CỤM (`cum`) có hoàn lại (README §2.5). Lượt có mẫu số P hoặc R = 0 → bỏ, đếm `bo_luot` (tỉ lệ)."""
    cum = {}
    for k in kq:
        cum.setdefault(k["cum"], []).append(k)
    ten = sorted(cum)
    rng = random.Random(seed)
    ps, rs, fs, fpa, bo = [], [], [], [], 0
    for _ in range(n):
        mau = [x for c in (rng.choice(ten) for _ in ten) for x in cum[c]]
        t = tong_hop(mau, thuoc)
        if t["p"] is None or t["r"] is None:
            bo += 1
            continue
        ps.append(t["p"])
        rs.append(t["r"])
        fs.append(t["f1"])
        fpa.append(t["fp_anh"])

    def ci(v):
        return (float(np.percentile(v, 2.5)), float(np.percentile(v, 97.5))) if v else (None, None)
    return {"p": ci(ps), "r": ci(rs), "f1": ci(fs), "fp_anh": ci(fpa), "bo_luot": bo / n, "n": n, "so_cum": len(ten)}


def d6(p_ci, r_ci, r_tam_ci, bo_luot, cfg):
    """QĐ 94 — 4 trạng thái trên KTC P, R @ IoU 0,5; ghép tâm chỉ đổi DỪNG → INCONCLUSIVE (bất đồng ghép)."""
    ps, rs = cfg["p_san"], cfg["r_san"]
    if bo_luot > cfg["bo_luot_toi_da"] or None in (*p_ci, *r_ci):
        return {"trang_thai": "INCONCLUSIVE", "ly_do": f"bootstrap bỏ {bo_luot:.0%} lượt / KTC thiếu"}
    if p_ci[1] < ps and r_ci[1] < rs:
        if r_tam_ci[0] is not None and r_tam_ci[0] >= rs:
            return {"trang_thai": "INCONCLUSIVE", "ly_do": "bất đồng ghép: IoU thoả DỪNG, ghép tâm cận dưới R ≥ sàn"}
        return {"trang_thai": "DUNG", "ly_do": "cận trên P và R dưới sàn"}
    p_ok, r_ok = p_ci[0] >= ps, r_ci[0] >= rs
    if p_ok and r_ok:
        return {"trang_thai": "TIEP", "ly_do": "cận dưới P và R đạt sàn"}
    if p_ok or r_ok:
        return {"trang_thai": "TIEP_CANH_BAO", "ly_do": f"chỉ số yếu: {'R' if p_ok else 'P'} (cận dưới dưới sàn) — không phải PASS"}
    return {"trang_thai": "INCONCLUSIVE", "ly_do": "KTC cắt qua sàn"}


def loo(kq, thuoc):
    """Leave-one-cluster-out: bỏ từng cụm → P, R, F1 (README §2.4)."""
    return {c: tong_hop([k for k in kq if k["cum"] != c], thuoc) for c in sorted({k["cum"] for k in kq})}
