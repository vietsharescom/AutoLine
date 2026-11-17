"""ALN-RPT-052 · T09 (TASK v0.2 §8 bước 3, QĐ 375 / 376, Andy Tin #2226) — chuẩn đo v1.0: luật "là lỗi" có GIỮ khi sang video khác không?

Phân tích lại 0 USD (QĐ 339) — không chạy model, không đo mới:
  vào  runs/ALN-EXP-140/vet_full.json (917 ảnh X140F · 6.852 vết · đặc tính Sổ V3 cột LineVue · lớp máy v0.5)
       nhãn = thư mục khách theo ẢNH (good / anomaly — James chia cả ảnh)
  luật đang khoá tạm (QĐ 372, configs/chuan_v02_khoa.yaml): vết là lỗi khi d_canh (cạnh vết − vành) ≥ 88 → ảnh "có lỗi" khi ≥ 1 vết lỗi
  kiểm
   A  luật cố định 88 trên TỪNG video: % ảnh good bị gọi có lỗi (nhầm) · % ảnh anomaly được gọi có lỗi (bắt)
   B  bỏ-1-video: chọn ngưỡng trên 14 video còn lại (Youden mức ảnh) → áp video bỏ ra → so ngưỡng chọn với 88 (ngưỡng có ổn định?)
   C  so ứng viên điểm ảnh (vết lớn nhất / ảnh): d_canh thô · z theo nền VIDEO (trung vị / MAD mọi vết của video, không dùng nhãn)
      · theo lớp (lớp máy v0.5): SCRATCH d_canh · DEPOSIT dt (diện tích) · ABRASION d_ti_sang — AUC mức ảnh gộp + từng video có cả 2 loại
  ra   ket_qua.json · figs/theo_video.png · figs/bo_1_video.png
    python docs/records/reports/ALN-RPT-052_20261117_CHUAN_DO_V10_KIEM_THEO_VIDEO/kiem_theo_video.py
"""
import json
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
VET = ROOT / "runs/ALN-EXP-140/vet_full.json"
NGUONG_KHOA = 88.0
FIGS = HERE / "figs"


def auc(pos, neg):
    pos, neg = np.asarray(pos, float), np.asarray(neg, float)
    if len(pos) == 0 or len(neg) == 0:
        return None
    s = np.concatenate([pos, neg])
    r = s.argsort().argsort() + 1.0
    # hạng trung bình cho giá trị bằng nhau
    _, inv, cnt = np.unique(s, return_inverse=True, return_counts=True)
    tong = np.zeros(len(cnt)); np.add.at(tong, inv, r)
    r = (tong / cnt)[inv]
    return float((r[:len(pos)].sum() - len(pos) * (len(pos) + 1) / 2) / (len(pos) * len(neg)))


def youden(score, y):
    best, tb = -1, None
    for t in np.unique(score):
        tpr = np.mean(score[y == 1] >= t) if (y == 1).any() else 0
        fpr = np.mean(score[y == 0] >= t) if (y == 0).any() else 0
        if tpr - fpr > best:
            best, tb = tpr - fpr, float(t)
    return tb


def main():
    d = json.loads(VET.read_text(encoding="utf-8"))
    anh = {a["ma"]: a for a in d["anh"]}
    vet = [e for e in d["vet"] if e.get("d_canh") is not None]
    # nền theo VIDEO (không dùng nhãn): trung vị / MAD mọi vết của video
    theo_vid = defaultdict(list)
    for e in vet:
        theo_vid[e["video"]].append(e)
    nen = {}
    for vid, L in theo_vid.items():
        x = np.array([e["d_canh"] for e in L])
        med = float(np.median(x)); mad = float(np.median(np.abs(x - med))) * 1.4826 or 1.0
        nen[vid] = (med, mad)
    # điểm ẢNH = vết lớn nhất
    diem = defaultdict(lambda: defaultdict(lambda: -1e9))
    for e in vet:
        m = e["ma"]
        med, mad = nen[e["video"]]
        diem[m]["canh"] = max(diem[m]["canh"], e["d_canh"])
        diem[m]["z_video"] = max(diem[m]["z_video"], (e["d_canh"] - med) / mad)
        if e["lop"] == "LONG_SCRATCH":
            diem[m]["scratch_canh"] = max(diem[m]["scratch_canh"], e["d_canh"])
        if e["lop"] == "DEPOSIT":
            diem[m]["deposit_dt"] = max(diem[m]["deposit_dt"], e.get("dt") or 0)
        if e["lop"] == "ABRASION":
            diem[m]["abrasion_sang"] = max(diem[m]["abrasion_sang"], e.get("d_ti_sang") or 0)
    ma = sorted(anh)
    y = np.array([anh[m]["thu_muc"] == "anomaly" for m in ma], int)
    vids = np.array([anh[m]["video"] for m in ma])
    UV = ["canh", "z_video", "scratch_canh", "deposit_dt", "abrasion_sang"]
    S = {u: np.array([diem[m][u] if diem[m][u] > -1e8 else -1e9 for m in ma]) for u in UV}

    # A — luật khoá 88 theo video
    A = []
    for vid in sorted(set(vids)):
        k = vids == vid
        g, an = k & (y == 0), k & (y == 1)
        A.append({"video": vid, "n_good": int(g.sum()), "n_anomaly": int(an.sum()),
                  "nham_good": round(float(np.mean(S["canh"][g] >= NGUONG_KHOA)), 3) if g.any() else None,
                  "bat_anomaly": round(float(np.mean(S["canh"][an] >= NGUONG_KHOA)), 3) if an.any() else None})
    tong = {"nham_good": round(float(np.mean(S["canh"][y == 0] >= NGUONG_KHOA)), 3),
            "bat_anomaly": round(float(np.mean(S["canh"][y == 1] >= NGUONG_KHOA)), 3)}

    # B — bỏ-1-video: ngưỡng chọn trên phần còn lại
    B = []
    for vid in sorted(set(vids)):
        k = vids == vid
        t = youden(S["canh"][~k], y[~k])
        g, an = k & (y == 0), k & (y == 1)
        B.append({"video": vid, "nguong_chon": round(t, 1),
                  "nham_good": round(float(np.mean(S["canh"][g] >= t)), 3) if g.any() else None,
                  "bat_anomaly": round(float(np.mean(S["canh"][an] >= t)), 3) if an.any() else None})

    # C — AUC mức ảnh: gộp + từng video có cả 2 loại
    tron = [v for v in sorted(set(vids)) if ((vids == v) & (y == 0)).sum() >= 5 and ((vids == v) & (y == 1)).sum() >= 5]
    C = {}
    for u in UV:
        co = S[u] > -1e8
        C[u] = {"auc_gop": round(auc(S[u][co & (y == 1)], S[u][co & (y == 0)]) or float("nan"), 3), "n_anh": int(co.sum()),
                "auc_theo_video": {v: (round(a, 3) if (a := auc(S[u][co & (vids == v) & (y == 1)], S[u][co & (vids == v) & (y == 0)])) is not None else None)
                                   for v in tron}}
    kq = {"t09": "ALN-RPT-052", "vao": str(VET.relative_to(ROOT)), "n_anh": len(ma), "n_vet": len(vet),
          "luat_khoa": f"d_canh >= {NGUONG_KHOA} (QĐ 372)", "A_luat_88_theo_video": A, "A_tong": tong,
          "B_bo_1_video": B, "C_auc_ung_vien": C, "video_tron": tron, "nen_video": nen}
    (HERE / "ket_qua.json").write_text(json.dumps(kq, ensure_ascii=False, indent=1), encoding="utf-8")
    ve(A, B, tong)
    print("A tổng:", tong)
    for r in A:
        print(f"  {r['video']:18s} good {r['n_good']:3d} nhầm {r['nham_good']} · anomaly {r['n_anomaly']:3d} bắt {r['bat_anomaly']}")
    print("B ngưỡng bỏ-1-video:", [r["nguong_chon"] for r in B])
    for r in B:
        print(f"  {r['video']:18s} t {r['nguong_chon']:6.1f} nhầm {r['nham_good']} bắt {r['bat_anomaly']}")
    print("C:", {u: C[u]["auc_gop"] for u in UV})
    for u in UV:
        print(f"  {u:14s} theo video {C[u]['auc_theo_video']}")
    return 0


def ve(A, B, tong):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    FIGS.mkdir(exist_ok=True)
    fig, ax = plt.subplots(figsize=(11, 4.5))
    x = np.arange(len(A))
    ax.bar(x - 0.2, [r["nham_good"] if r["nham_good"] is not None else 0 for r in A], 0.4, color="#7f8c8d", label="ảnh good bị gọi có lỗi (nhầm)")
    ax.bar(x + 0.2, [r["bat_anomaly"] if r["bat_anomaly"] is not None else 0 for r in A], 0.4, color="#c0392b", label="ảnh anomaly được bắt")
    for i, r in enumerate(A):
        ax.text(i, -0.08, f"g{r['n_good']}\na{r['n_anomaly']}", ha="center", fontsize=7)
    ax.set_xticks(x); ax.set_xticklabels([r["video"].replace("inspection_", "i").replace("old_old_video_", "old") for r in A], fontsize=8)
    ax.set_ylim(-0.15, 1.05)
    ax.set_title(f"T09 — luật khoá tạm 'cạnh ≥ 88' (QĐ 372) theo từng video · tổng: nhầm good {tong['nham_good']:.0%} · bắt anomaly {tong['bat_anomaly']:.0%}")
    ax.legend(fontsize=8)
    fig.tight_layout(); fig.savefig(FIGS / "theo_video.png", dpi=130)
    fig, ax = plt.subplots(figsize=(11, 3.5))
    ax.plot(x, [r["nguong_chon"] for r in B], "o-")
    ax.axhline(NGUONG_KHOA, ls="--", color="red"); ax.text(0, NGUONG_KHOA + 1, "88 (khoá tạm)", color="red", fontsize=8)
    ax.set_xticks(x); ax.set_xticklabels([r["video"].replace("inspection_", "i").replace("old_old_video_", "old") for r in B], fontsize=8)
    ax.set_ylabel("ngưỡng chọn khi BỎ video này")
    ax.set_title("T09 — bỏ-1-video: ngưỡng cạnh tối ưu (Youden mức ảnh) chọn trên 14 video còn lại")
    fig.tight_layout(); fig.savefig(FIGS / "bo_1_video.png", dpi=130)


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
