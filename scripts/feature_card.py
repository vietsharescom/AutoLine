"""DT14 Feature Card (Andy Tin #1806 / #1807): số đo TỪNG BOX + khớp chữ ký lớp nào — cho GPT CLASSIFICATION biến thể B (EXP-134).
Không đo mới: số đo từng box = runs/ALN-EXP-095/do.json (EXP-095, cùng 17 chỉ tiêu cho mọi lớp); z = (giá trị − trung vị nền cùng video) ÷ MAD
nền cùng video — đúng cách thong_ke.py EXP-095. Chữ ký lớp = chỉ tiêu `tach_nen` ở DT05 ma trận chuẩn (ma_tran_chuan.yaml), ưu tiên cột LineVue,
không có thì Hydro. "Khớp" = z vết nằm phía lỗi, ngoài 80 % nền (chiều > : z > nền p90 · chiều < : z < nền p10) của cùng cột đó.
Box: 222 box gốc RPT-030 / EXP-118 có nhãn Andy v5 (registry `exp118_cong_lop`) — nhãn chỉ để chấm, KHÔNG đưa vào thẻ.

    python scripts/feature_card.py → experiments/ALN-EXP-134_…/feature_card_v1.json (+ in khớp-lớp-nhiều-nhất ↔ nhãn Andy, mô tả)
"""
import hashlib
import json
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
import yaml

ROOT = Path(__file__).resolve().parents[1]
DO = ROOT / "runs/ALN-EXP-095/do.json"
MT = ROOT / "configs/ref018_v3/ma_tran_chuan.yaml"
NHAN = ROOT / "runs/ALN-EXP-118/cvat/exp118_cong_lop_khoa_20261115.json"
OUT = ROOT / "experiments/ALN-EXP-134_20261115_GPT_GOI_TEN_NHAP_B/feature_card_v2_lovo.json"   # v1 (chữ ký cùng dữ liệu) giữ để so
NODE = {"long scratch": "LONG_SCRATCH", "deposit": "DEPOSIT", "abrasion": "ABRASION"}


def chuan(vet):
    nen = defaultdict(lambda: defaultdict(list))
    for r in vet:
        for w in r["nen"]:
            for m, x in w.items():
                if isinstance(x, (int, float)):
                    nen[(r["bo"], r["video"])][m].append(x)
                    nen[(r["bo"], "*")][m].append(x)
    C = {k: {m: (float(np.median(v)), max(float(np.median(np.abs(np.asarray(v) - np.median(v)))), 0.5 * float(np.std(v)), 1e-6), len(v))
             for m, v in dd.items()} for k, dd in nen.items()}

    def zf(bo, video, m, x):
        if x is None:
            return None
        c = C.get((bo, video), {}).get(m)
        if not c or c[2] < 10:
            c = C[(bo, "*")].get(m)
        return None if not c else (x - c[0]) / c[1]
    return zf


def chu_ky(chi_hydro=False):
    md = yaml.safe_load(MT.read_text(encoding="utf-8"))
    ck = {}
    for c in md["cot"]:
        if chi_hydro and c["nguon"] != "Hydro":
            continue
        if c["node"] in ck and ck[c["node"]]["nguon"] == "LineVue":
            continue
        ds = [(m, o) for m, o in c["o"].items() if o.get("tach_nen") and o.get("nen_p10_50_90")]
        if c["nguon"] == "LineVue" or c["node"] not in ck:
            ck[c["node"]] = {"nguon": c["nguon"], "n_vet": c["n_vet"], "ct": {m: {"chieu": o["chieu"], "auc": o["auc"],
                             "nguong": o["nen_p10_50_90"][2] if o["chieu"] == ">" else o["nen_p10_50_90"][0]} for m, o in ds}}
    return ck


def _auc(p, n):
    p, n = np.asarray(p, float), np.asarray(n, float)
    return float((p[:, None] > n[None]).mean() + 0.5 * (p[:, None] == n[None]).mean()) if len(p) and len(n) else float("nan")


def chu_ky_lovo(vet, zf, nhan5):
    """COPILOT phản biện (Tin #1810) — chữ ký lớp LineVue tính BỎ-1-VIDEO: với video V, chữ ký = chỉ tiêu tách nền (AUC ≥ 0,70 · nhất quán ≥ 0,70,
    đúng luật EXP-095) học từ vết các video KHÁC; nhãn = v5 nếu có, còn lại v2 (do.json). Lớp chỉ có ở Hydro: giữ chữ ký Hydro (không trùng box)."""
    V = defaultdict(lambda: {"P": defaultdict(list), "N": defaultdict(list)})
    meta = {}
    for r in vet:
        if r["bo"] != "LineVue":
            continue
        bid = str(r["vet"]).split(":", 1)[1]
        lop = NODE.get(nhan5.get(bid) or r["lop"], (nhan5.get(bid) or r["lop"]).upper().replace(" ", "_"))
        meta[bid] = (r["video"], lop)
        for m, x in r["vung"].items():
            if m in ("rong_box", "dai_box", "dai_rong_box"):
                continue
            z = zf(r["bo"], r["video"], m, x)
            if z is not None:
                V[bid]["P"][m].append(z)
            for w in r["nen"]:
                zn = zf(r["bo"], r["video"], m, w.get(m))
                if zn is not None:
                    V[bid]["N"][m].append(zn)
    pv = {b: ({m: float(np.median(v)) for m, v in d["P"].items()}, {m: float(np.median(v)) for m, v in d["N"].items()}) for b, d in V.items()}

    def ky(video_bo):
        out = {}
        for lop in {l for _, l in meta.values()}:
            ids = [b for b, (v, l) in meta.items() if l == lop and v != video_bo and b in pv]
            if len(ids) < 15:                     # lớp LineVue < 15 vết (vd welded 3) → không dựng chữ ký LineVue
                continue
            ct = {}
            for m in pv[ids[0]][0]:
                P = [pv[b][0][m] for b in ids if m in pv[b][0] and m in pv[b][1]]
                N = [pv[b][1][m] for b in ids if m in pv[b][0] and m in pv[b][1]]
                if len(P) < 3:
                    continue
                a = _auc(P, N); ch = ">" if a >= 0.5 else "<"; a2 = max(a, 1 - a)
                nq = float(np.mean(np.array(P) > np.array(N)) if ch == ">" else np.mean(np.array(P) < np.array(N)))
                if a2 >= 0.70 and nq >= 0.70:
                    ct[m] = {"chieu": ch, "auc": round(a2, 3), "nguong": float(np.percentile(N, 90 if ch == ">" else 10))}
            out[lop] = {"nguon": "LineVue LOVO", "n_vet": len(ids), "ct": ct, "bo_video": video_bo, "ids": ids}
        return out
    return ky


def main():
    vet = json.loads(DO.read_text(encoding="utf-8"))["vet"]
    zf = chuan(vet)
    ck_tat_ca = chu_ky()
    ck_hydro = chu_ky(chi_hydro=True)
    nhan5_full = {x["id"]: x["lop"] for a in json.loads(NHAN.read_text(encoding="utf-8"))["anh"].values() for x in a["box"]}
    ky_lovo = chu_ky_lovo(vet, zf, nhan5_full)
    _cache = {}
    ms = {f["feature_id"]: f for f in yaml.safe_load((ROOT / "configs/ref018_v3/machine_spec.yaml").read_text(encoding="utf-8"))["features"]}
    fdict = {e["khai_niem"]: e["f_id"] for e in yaml.safe_load((ROOT / "configs/ref018_v3/feature_dictionary.yaml").read_text(encoding="utf-8"))["tu_dien"]}

    def fid(node, m):                                         # GPT P0 (Tin #1812): mỗi số có feature_id + trạng thái + quyền; không thay công thức gần giống
        k = f"{node}.z_{m}"
        if k in ms:
            return {"feature_id": k, "trang_thai": ms[k]["trang_thai"], "quyen": ms[k]["quyen_dung"], "ho": "z_mad_video"}
        return {"feature_id": f"{node}.z_{m} (CHƯA CÓ DÒNG — đề xuất thêm sổ)", "f_id": fdict.get(m), "trang_thai": "CANDIDATE", "quyen": "chi_tham_khao", "ho": "z_mad_video"}
    kiem_ro = {"so_box": 0, "box_nam_trong_chu_ky_cua_chinh_no": 0, "fold": {}}
    nhan = {x["id"]: x["lop"] for a in json.loads(NHAN.read_text(encoding="utf-8"))["anh"].values() for x in a["box"] if x["vong"] == "goc"}
    gom = defaultdict(lambda: defaultdict(list))
    meta = {}
    for r in vet:
        if r["bo"] != "LineVue":
            continue
        bid = str(r["vet"]).split(":", 1)[1]
        if bid not in nhan:
            continue
        meta[bid] = {"video": r["video"], "soi_px": r.get("soi")}
        for m, x in r["vung"].items():
            z = zf(r["bo"], r["video"], m, x) if m not in ("rong_box", "dai_box", "dai_rong_box") else x
            if z is not None:
                gom[bid][m].append(z)
    the, dem = {}, Counter()
    for bid, d in gom.items():
        z = {m: round(float(np.median(v)), 2) for m, v in d.items()}
        vd = meta[bid]["video"]
        if vd not in _cache:                                    # chữ ký: lớp LineVue = bỏ-1-video · lớp chỉ Hydro = cột Hydro
            lv = ky_lovo(vd)
            _cache[vd] = lv                       # XẾP HẠNG chỉ bằng chữ ký LineVue LOVO (EXP-095: đặc tính riêng nguồn 8 / 8 — Hydro không chuyển sang LineVue)
        ck = _cache[vd]
        kiem_ro["so_box"] += 1
        kiem_ro["box_nam_trong_chu_ky_cua_chinh_no"] += sum(bid in c["ids"] for c in ck.values())
        kiem_ro["fold"].setdefault(vd, {L: {"n_vet_hoc": c["n_vet"], "chi_tieu": sorted(c["ct"]), "bo_video": c["bo_video"]} for L, c in ck.items()})
        khop = {}
        for node, c in ck.items():
            ok = [m for m, s in c["ct"].items() if m in z and ((z[m] > s["nguong"]) if s["chieu"] == ">" else (z[m] < s["nguong"]))]
            khop[node] = {"khop": len(ok), "tong": len(c["ct"]), "chi_tieu": ok, "nguon_chu_ky": c["nguon"],
                          "chi_tiet": {m: fid(node, m) | {"auc_fold": c["ct"][m]["auc"], "chieu": c["ct"][m]["chieu"]} for m in c["ct"]}}
        khop_hy = {}
        for node, c in ck_hydro.items():
            if node in khop:
                continue
            ok = [m for m, s in c["ct"].items() if m in z and ((z[m] > s["nguong"]) if s["chieu"] == ">" else (z[m] < s["nguong"]))]
            khop_hy[node] = {"khop": len(ok), "tong": len(c["ct"]), "chi_tieu": ok, "nguon_chu_ky": "Hydro — chưa kiểm LineVue, KHÔNG xếp hạng"}
        xep = sorted(khop.items(), key=lambda kv: -(kv[1]["khop"] / max(kv[1]["tong"], 1)))
        dong = " · ".join(f"{k} {v['khop']}/{v['tong']} [" + ", ".join(f"{v['chi_tiet'][m]['feature_id'].split(' ')[0]} {v['chi_tiet'][m]['trang_thai']}" for m in v["chi_tieu"]) + "]" for k, v in xep[:4])
        the[bid] = {"video": meta[bid]["video"], "z": z, "khop_lop": khop, "khop_hydro_tham_khao": khop_hy,
                    "dong_gpt": f"measured z (vs healthy cable, same video): " + ", ".join(f"{m} {z[m]:+.1f}" for m in ("nham", "canh", "coh", "L_tb", "L_p10", "L_p90", "C", "ti_sang", "ti_toi", "rong_dai") if m in z)
                                + f" · box {z.get('rong_box', 0):.1f}×{z.get('dai_box', 0):.1f} strands · signature match (LineVue, other videos): {dong} · other classes: no LineVue evidence"}
        tot = xep[0][0] if xep and xep[0][1]["khop"] else "KHONG_KHOP"
        dem[(NODE.get(nhan[bid], nhan[bid]), tot)] += 1
    body = {"ten": "DT14 Feature Card v2 (LOVO) — EXP-134 biến thể B", "nguon_so_do": "runs/ALN-EXP-095/do.json (EXP-095)", "chu_ky": "configs/ref018_v3/ma_tran_chuan.yaml",
            "luat_khop": "z phía lỗi ngoài 80 % nền (> p90 / < p10 nền cùng cột) · chữ ký lớp LineVue tính BỎ-1-VIDEO (video của box không tham gia) — Copilot Tin #1810", "so_box": len(the), "kiem_ro_ri": kiem_ro, "luu_y": "mọi số chỉ là gợi ý — trạng thái tối đa MEASURED, quyền chi_gan_co / chi_tham_khao, không số nào được quyết lớp (QĐ 337)", "the": the}
    body["sha256"] = hashlib.sha256(json.dumps(body, ensure_ascii=False, sort_keys=True).encode()).hexdigest()
    OUT.write_text(json.dumps(body, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"ghi {OUT.relative_to(ROOT)} · {len(the)} box · sha {body['sha256'][:12]} · kiểm rò: box nằm trong chữ ký của chính nó = {kiem_ro['box_nam_trong_chu_ky_cua_chinh_no']} / {kiem_ro['so_box']} · {len(kiem_ro['fold'])} fold video")
    print("MÔ TẢ (không phải kết quả EXP): nhãn Andy v5 × lớp khớp chữ ký nhiều nhất")
    for (a, b), n in sorted(dem.items(), key=lambda x: (x[0][0], -x[1])):
        print(f"  {a:14s} → {b:16s} {n}")


if __name__ == "__main__":
    main()
