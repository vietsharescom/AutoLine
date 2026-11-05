"""ALN-EXP-034 v0.1 (QĐ 132): vết dài trên Q4 — bao nhiêu "kéo sửa" / "sót @ 0,5" do quy ước vẽ box dài; so C1 / C2 / C3.
Chỉ dùng dự đoán ĐÃ LƯU của EXP-032 (RF-DETR p23_hydro1 s0–2 · GPT v2.3 3 lượt) — không train, không gọi API. Không đọc gold E3.
Đọc nhãn Q4 → ghi sổ runs/ALN-EXP-034/so_doc_q4.jsonl (README §7).

    python scripts/run_exp.py ALN-EXP-034 -- python experiments/ALN-EXP-034_20261104_VET_DAI_Q4/vd.py
"""
import importlib.util
import json
import math
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
from autoline import score as SC  # noqa: E402

sp = importlib.util.spec_from_file_location("tp", next((ROOT / "experiments").glob("ALN-EXP-032_*/tp.py")))
TP = importlib.util.module_from_spec(sp)
sp.loader.exec_module(TP)                              # nap_q4 (kiểm sha) · gop · _mask_gian · _trong_mask · _ho_tro · DIEM · S0 · E1
S0, E1 = TP.S0, TP.E1
OUT = ROOT / "runs" / "ALN-EXP-034"
NGUONG_DAI, NGUONG_PHU = 4.0, 3.0                      # README §3.1 (khoá trước) — tỉ lệ cạnh dài / ngắn
DOAN = 3.0                                             # README §3.3 C3: đoạn ≤ 3 × cạnh ngắn
PHU, IOMIN = 0.5, 0.5                                  # README §3.3 C2


def truc(g):
    """Gold → (tâm, vector đơn vị trục dài, nửa dài, cạnh ngắn, tỉ lệ) — trên OBB nếu có (box xoay, CA-024), không thì bbox."""
    if g.get("obb"):
        p = np.array(g["obb"], float)
        e1, e2 = p[1] - p[0], p[3] - p[0]
        l1, l2 = np.linalg.norm(e1), np.linalg.norm(e2)
        u, dai, ngan = (e1 / l1, l1, l2) if l1 >= l2 else (e2 / l2, l2, l1)
        c = p.mean(0)
    else:
        x, y, w, h = g["bbox"]
        c = np.array([x + w / 2, y + h / 2])
        u, dai, ngan = (np.array([1.0, 0.0]), w, h) if w >= h else (np.array([0.0, 1.0]), h, w)
    return c, u, float(dai) / 2, float(ngan), float(dai) / max(float(ngan), 1e-6)


def phu_doc(g, boxes):
    """Phần chiều dài vết (theo trục dài) được hợp các box phủ — chiếu 4 góc box lên trục, cắt trong [−L, L]."""
    c, u, L, _, _ = truc(g)
    iv = []
    for x, y, w, h in boxes:
        t = [float(np.dot(np.array(p) - c, u)) for p in ((x, y), (x + w, y), (x, y + h), (x + w, y + h))]
        a, b = max(min(t), -L), min(max(t), L)
        if b > a:
            iv.append((a, b))
    iv.sort()
    tong, cur = 0.0, None
    for a, b in iv:
        if cur is None or a > cur[1]:
            if cur:
                tong += cur[1] - cur[0]
            cur = [a, b]
        else:
            cur[1] = max(cur[1], b)
    if cur:
        tong += cur[1] - cur[0]
    return tong / (2 * L) if L > 0 else 0.0


def cat_doan(g):
    """C3: cắt vết dài thành n đoạn đều theo trục dài, mỗi đoạn ≤ DOAN × cạnh ngắn → AABB từng đoạn."""
    c, u, L, ngan, _ = truc(g)
    n = max(1, math.ceil(2 * L / (DOAN * ngan)))
    v = np.array([-u[1], u[0]]) * ngan / 2
    out = []
    for i in range(n):
        a, b = -L + 2 * L * i / n, -L + 2 * L * (i + 1) / n
        p = [c + u * a + v, c + u * b + v, c + u * b - v, c + u * a - v]
        xs, ys = [q[0] for q in p], [q[1] for q in p]
        out.append((min(xs), min(ys), max(xs) - min(xs), max(ys) - min(ys)))
    return out


def nguon(ds, ref):
    """{tên: {seed: {ma: [box xywh]}}} — đúng cách dựng ở EXP-032 q4_cham (U2 gốc · cấu hình khoá QĐ 125) + 2 thành phần."""
    from PIL import Image
    rs = {}
    for x in (TP.Q4 / "goi_q4_v23_3luot.jsonl").read_text(encoding="utf-8").splitlines():
        if x.strip():
            r = json.loads(x)
            if r["key"] not in rs or not r.get("error"):
                rs[r["key"]] = r
    GL = {a["ma"]: [[tuple(b) for _, b in E1._anh_lv(a, ref, rs.get(f"lv|{a['ma']}|x1|{l}"))[0]] for l in (0, 1, 2)] for a in ds}
    G = {m: v[0] for m, v in GL.items()}
    lap = {m: [b for b in G[m] if TP._ho_tro(b, GL[m]) >= 2] for m in G}
    MK = {a["ma"]: TP._mask_gian(np.asarray(Image.open(TP.Q4 / "dai_cap" / "mask" / f"{a['ma']}.png")) > 0, 8) for a in ds}
    out = {"GPT v2.3": {0: G}}
    for s in TP.SEEDS_Q4:
        raw = TP._r(TP.Q4 / "preds" / f"p23_hydro1_s{s}.json")
        RF = lambda k: {a["ma"]: S0.lay_nhap(raw[a["ma"]], gate=TP.DIEM["gate"], iom=0.5, top_k=k) for a in ds}  # noqa: E731
        R10, R7 = RF(10), RF(7)
        out.setdefault("Hydro 1", {})[s] = R10
        out.setdefault("U2 gốc", {})[s] = TP.gop(G, R10)
        out.setdefault("Cấu hình khoá QĐ 125", {})[s] = {m: [b for b in v if TP._trong_mask(b, MK[m])] for m, v in TP.gop(lap, R7).items()}
    return out


def cham(pr, ds, ref):
    frames = {a["ma"] for a in ds}
    gs, info = [], {}
    for m in sorted(frames):
        for i, b in enumerate(ref[m]["box"]):
            gid = f"{m}#g{i}"
            gs.append(SC.GoldBox(gid, m, "defect", tuple(b["bbox"])))
            ti = truc(b)[4]
            info[gid] = {"b": b, "ti_le": ti, "dai": ti > NGUONG_DAI, "dai3": ti > NGUONG_PHU, "lop": b["lop"]}
    bd = {m: [tuple(x["bbox"]) for x in ref[m]["bat_dinh"]] for m in frames}
    ps = [SC.Pred(f"{m}#p{i}", m, "defect", tuple(b)) for m in sorted(frames) for i, b in enumerate(pr.get(m, []))]
    pid = {p.pred_id: p for p in ps}
    khop = {}
    for r in SC.match_frames(ps, gs, frames, 0.5, by_class=False).values():
        for p, g, _ in r.pairs:
            khop[g] = p
    fp = SC.fp_ba_loai(ps, gs, frames, bat_dinh=bd)
    n_bd = fp["bat_dinh"]
    theo_g = {g.gt_id: [p for p in ps if p.frame_id == g.frame_id and SC._tam_trong(p.box, g.box)] for g in gs}
    # C1 tách dài / ngắn
    kq = {"n_pred": len(ps), "n_bat_dinh": n_bd, "fp": {k: fp[k] for k in ("tp", "fp_xoa", "fp_trung", "fp_keo", "bat_dinh")}}
    for nhom, f in (("dai", lambda i: i["dai"]), ("ngan", lambda i: not i["dai"]), ("dai_nguong3", lambda i: i["dai3"]), ("tat_ca", lambda i: True)):
        ids = [g for g in info if f(info[g])]
        kq[f"C1_{nhom}"] = {"n": len(ids), "R05": sum(g in khop for g in ids) / len(ids) if ids else None,
                            "R_tam": sum(bool(theo_g[g]) for g in ids) / len(ids) if ids else None}
    # box kéo sửa: tâm trong vết CHƯA khớp — vết đó dài hay ngắn
    keo = [p for p, l in fp["loai"].items() if l == "fp_keo"]
    keo_dai = 0
    for p in keo:
        gg = [g for g in gs if g.frame_id == pid[p].frame_id and g.gt_id not in khop and SC._tam_trong(pid[p].box, g.box)]
        keo_dai += int(any(info[g.gt_id]["dai"] for g in gg))
    kq["keo"] = {"n": len(keo), "trong_vet_dai": keo_dai, "ti_le": keo_dai / len(keo) if keo else None}
    # sót @ 0,5 nhưng phủ dọc ≥ 50 %
    sot_dai = [g for g in info if info[g]["dai"] and g not in khop]
    phu = {g: phu_doc(info[g]["b"], [p.box for p in theo_g[g]]) for g in sot_dai}
    kq["sot_dai_phu_ge_50"] = {"n_sot_dai": len(sot_dai), "phu_ge_50": sum(v >= PHU for v in phu.values())}
    # C2: vết dài tìm thấy khi phủ ≥ 50 % bởi box tâm trong vết có IoMin ≥ 0,5 với vết; vết ngắn giữ IoU 0,5
    tim, dung = set(), set(khop.values())
    for g in info:
        if g in khop:
            tim.add(g)
        elif info[g]["dai"]:
            bx = [p for p in theo_g[g] if S0._iomin(p.box, info[g]["b"]["bbox"]) >= IOMIN]
            if bx and phu_doc(info[g]["b"], [p.box for p in bx]) >= PHU:
                tim.add(g)
                dung |= {p.pred_id for p in bx}
    kq["C2"] = {"R": len(tim) / len(info), "R_dai": sum(g in tim for g in info if info[g]["dai"]) / max(1, sum(i["dai"] for i in info.values())),
                "P": len(dung) / (len(ps) - n_bd) if len(ps) > n_bd else None, "box_dung": len(dung)}
    # C3: vết dài cắt đoạn → chấm IoU 0,5 1–1 với đoạn (vết ngắn giữ nguyên)
    g3, me = [], {}
    for g in gs:
        if info[g.gt_id]["dai"]:
            for j, s in enumerate(cat_doan(info[g.gt_id]["b"])):
                g3.append(SC.GoldBox(f"{g.gt_id}#s{j}", g.frame_id, "defect", s))
                me[f"{g.gt_id}#s{j}"] = g.gt_id
        else:
            g3.append(g)
            me[g.gt_id] = g.gt_id
    r3 = SC.so_chinh_nhap(ps, g3, frames, co_ma_vet=False, bat_dinh=bd)
    khop3 = set()
    for r in SC.match_frames(ps, g3, frames, 0.5, by_class=False).values():
        khop3 |= {g for _, g, _ in r.pairs}
    doan_dai = [x for x in me if me[x] != x]
    kq["C3"] = {"R_doan": r3["R_box_05"]["value"], "P": r3["P_05"]["value"], "n_doan_dai": len(doan_dai),
                "R_doan_dai": sum(x in khop3 for x in doan_dai) / len(doan_dai) if doan_dai else None,
                "vet_dai_co_doan_khop": len({me[x] for x in doan_dai if x in khop3}),
                "box_gold_tang": len(g3) - len(gs)}
    kq["P05_C1"] = SC.so_chinh_nhap(ps, gs, frames, co_ma_vet=False, bat_dinh=bd)["P_05"]["value"]
    return kq


def main():
    ds, ref = TP.nap_q4()
    OUT.mkdir(parents=True, exist_ok=True)
    with open(OUT / "so_doc_q4.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps({"at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "buoc": "ALN-EXP-034 vd.py",
                            "q4_nhan_sha256": TP.Q4_NHAN_SHA}) + "\n")
    tl = [truc(b)[4] for v in ref.values() for b in v["box"]]
    src = nguon(ds, ref)
    out = {"loai": "ALN-EXP-034 — vết dài Q4, C1 / C2 / C3 (QĐ 132); dự đoán đã lưu EXP-032; CUNG_VIDEO_KHAC_KHUNG; không đọc gold E3",
           "q4": {"anh": len(ds), "vet": len(tl), "vet_dai_gt4": int(sum(t > NGUONG_DAI for t in tl)), "vet_dai_gt3": int(sum(t > NGUONG_PHU for t in tl)),
                  "ti_le_trung_vi": float(np.median(tl))},
           "nguong": {"dai": NGUONG_DAI, "phu": NGUONG_PHU, "doan": DOAN, "C2_phu": PHU, "C2_iomin": IOMIN}, "theo_nguon": {}}
    for ten, ss in src.items():
        rows = {str(s): cham(pr, ds, ref) for s, pr in ss.items()}
        out["theo_nguon"][ten] = {"theo_seed": rows}
        def tb(f):  # noqa: E306
            xs = [f(r) for r in rows.values()]
            xs = [x for x in xs if x is not None]
            return float(np.mean(xs)) if xs else None
        out["theo_nguon"][ten]["tb"] = {
            "R05_dai": tb(lambda r: r["C1_dai"]["R05"]), "R05_ngan": tb(lambda r: r["C1_ngan"]["R05"]), "R05_tat_ca": tb(lambda r: r["C1_tat_ca"]["R05"]),
            "R_tam_dai": tb(lambda r: r["C1_dai"]["R_tam"]), "R_tam_ngan": tb(lambda r: r["C1_ngan"]["R_tam"]),
            "R05_dai_nguong3": tb(lambda r: r["C1_dai_nguong3"]["R05"]),
            "keo_ti_le_vet_dai": tb(lambda r: r["keo"]["ti_le"]), "keo_n": tb(lambda r: r["keo"]["n"]),
            "sot_dai": tb(lambda r: r["sot_dai_phu_ge_50"]["n_sot_dai"]), "sot_dai_phu_ge_50": tb(lambda r: r["sot_dai_phu_ge_50"]["phu_ge_50"]),
            "P05_C1": tb(lambda r: r["P05_C1"]), "C2_R": tb(lambda r: r["C2"]["R"]), "C2_R_dai": tb(lambda r: r["C2"]["R_dai"]), "C2_P": tb(lambda r: r["C2"]["P"]),
            "C3_R_doan": tb(lambda r: r["C3"]["R_doan"]), "C3_R_doan_dai": tb(lambda r: r["C3"]["R_doan_dai"]), "C3_P": tb(lambda r: r["C3"]["P"]),
            "C3_box_gold_tang": tb(lambda r: r["C3"]["box_gold_tang"])}
    for base in (OUT, HERE):
        (base / "ket_qua.json").write_text(json.dumps(out, ensure_ascii=False, indent=1, default=lambda o: o.item()), encoding="utf-8")
    print(json.dumps(out["q4"], ensure_ascii=False))
    for ten, v in out["theo_nguon"].items():
        t = v["tb"]
        print(f"{ten:22s} R05 dài {t['R05_dai']:.2f} ngắn {t['R05_ngan']:.2f} | R tâm dài {t['R_tam_dai']:.2f} ngắn {t['R_tam_ngan']:.2f} | "
              f"kéo trong vết dài {t['keo_ti_le_vet_dai']:.0%} ({t['keo_n']:.1f}) | sót dài {t['sot_dai']:.1f} phủ≥50% {t['sot_dai_phu_ge_50']:.1f} | "
              f"C1 R {t['R05_tat_ca']:.2f} P {t['P05_C1']:.2f} · C2 R {t['C2_R']:.2f} P {t['C2_P']:.2f} · C3 R đoạn {t['C3_R_doan']:.2f} P {t['C3_P']:.2f} "
              f"(+{t['C3_box_gold_tang']:.0f} box gold)", flush=True)


if __name__ == "__main__":
    main()
