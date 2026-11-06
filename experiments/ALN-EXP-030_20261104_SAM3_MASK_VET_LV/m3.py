"""ALN-EXP-030 v0.5 (QĐ 144; v0.4 QĐ 143) — box → mask → OBB thăm dò trên pilot OOF + Q4 (README §3). Không train, không gọi API, KHÔNG đọc gold E3.
  python scripts/run_exp.py ALN-EXP-030 -- python experiments/ALN-EXP-030_20261104_SAM3_MASK_VET_LV/m3.py --buoc thu   # T7: 4 box pilot × A / B / C
  … --buoc b1        # 76 box pilot (box người vẽ làm prompt) × A + lưới crop B / C → runs/ALN-EXP-030/b1/ket_qua.json (CHƯA khoá)
  … --buoc b1e       # v0.5: nhánh E loang cục bộ (FID-008 v0.4 §3.6) trên cùng 76 box, không GPU → runs/ALN-EXP-030/b1e/ket_qua.json
  … --buoc kiem_nhap # đếm box nháp Stage 1 pilot + Q4 (KHÔNG đọc nhãn Q4, không SAM) — ước chi phí GPU
  … --buoc b2        # README §3.3 – §3.4 v0.6: pilot chọn g → chọn D (12 ô) → khoá khoa_b2.json → nhánh A–E pilot → Q4 MỘT lượt (ghi sổ)
  (kiem_loi · cham: viết sau b2)
Mask / OBB: `autoline.mask_obb` (FID-008 v0.3); SAM 3 = `mask_obb.Sam3Seg` (models/sam3). Nhãn pilot = bản ALN-176 (kiểm sha theo data_sources.yaml).
Số chính box thẳng (QĐ 142): IoU AABB(OBB) ↔ AABB box người vẽ (`bbox`)."""
import argparse
import datetime
import hashlib
import importlib.util
import json
import sys
import time
from pathlib import Path

import numpy as np
import yaml
from PIL import Image

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
from autoline import mask_obb as M  # noqa: E402
from autoline import score  # noqa: E402
from autoline import stats  # noqa: E402

RUNS = ROOT / "runs" / "ALN-EXP-030"
KHO = ROOT / "data" / "raw" / "linevue"
LOAI = ("P17", "P19")                                   # QĐ 114 — cùng cụm gold E3
CHE_DO = {"A": "full", "B": "crop", "C": "crop_zoom"}
LUOI = [(s, k) for s in (128, 256, 512) for k in (1.2, 2.0)]   # README §3.2 — S_min × k_le
SEED = 20261105


def _sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def _r(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def _w(p, o):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(o, ensure_ascii=False, indent=1), encoding="utf-8")


def _bo(bo_id):
    reg = {b["id"]: b for b in yaml.safe_load((ROOT / "configs/data_sources.yaml").read_text(encoding="utf-8"))["bo_nhan"]}[bo_id]
    for k, ks in (("danh_sach", "danh_sach_sha256"), ("nhan", "nhan_sha256")):
        if _sha(ROOT / reg[k]) != reg[ks]:
            raise SystemExit(f"DỪNG: {bo_id} {k} lệch sha data_sources.yaml")
    return _r(ROOT / reg["danh_sach"])[reg.get("khoa_ds", "anh")], _r(ROOT / reg["nhan"])["anh"], reg["nhan_sha256"]


def nap_pilot():
    """→ [{id, ma, path, video, xyxy (AABB box người vẽ), xoay}] 76 vết pilot (bỏ P17 / P19)."""
    ds, nhan, sha = _bo("pilot_t11")
    anh = {a["ma"]: a for a in ds}
    out = []
    for m in sorted(nhan):
        if m in LOAI:
            continue
        for i, b in enumerate(nhan[m]["box"]):
            x, y, w, h = b["bbox"]
            out.append({"id": f"{m}:b{i}", "ma": m, "path": anh[m]["path"], "video": anh[m]["video"],
                        "xyxy": (x, y, x + w, y + h), "xoay": bool(b.get("obb"))})
    if len(out) != 76:
        raise SystemExit(f"DỪNG: pilot {len(out)} vết ≠ 76 (README §3.1)")
    return out, sha


def _iou(a, b):
    return score.iou((a[0], a[1], a[2] - a[0], a[3] - a[1]), (b[0], b[1], b[2] - b[0], b[3] - b[1]))


def _do(r, m, it):
    """Số đo b1 cho 1 box × 1 cấu hình (README §3.2)."""
    x0, y0, x1, y1 = (int(round(v)) for v in it["xyxy"])
    bw, bh = max(1, x1 - x0), max(1, y1 - y0)
    tong = int(m.sum())
    trong = int(m[max(0, y0):y1, max(0, x0):x1].sum())
    phu = trong / (bw * bh)
    bm = r["box_moi"]
    return {"trang_thai": r["trang_thai"], "ly_do": r["ly_do"], "n_px": tong, "n_manh": r["n_manh"], "rong_px": r["rong_px"], "dai_px": r["dai_px"],
            "ngoai_box": round((tong - trong) / tong, 4) if tong else None, "phu_box": round(phu, 4),
            "to_ca_soi": bool(r["rong_px"] is not None and r["rong_px"] > 0.5 * min(bw, bh) and phu > 0.6),
            "iou_aabb": round(_iou(tuple(bm), it["xyxy"]), 4), "diem_sam": r["diem_sam"], "S": r["S"], "he_so": r["he_so"],
            "tensor_hw": r["tensor_hw"], "mask_lowres_hw": r["mask_lowres_hw"], "mask_hw": r["mask_hw"], "t_ms": round(r["t_ms"], 1)}


def _chay(seg, items, cau_hinh, mask_dir=None):
    """items × cấu hình [(ten, che_do, s_min, k_le)] → {ten: {id: số đo}}. Mỗi ảnh mở 1 lần."""
    out = {c[0]: {} for c in cau_hinh}
    theo_anh = {}
    for it in items:
        theo_anh.setdefault(it["path"], []).append(it)
    for path, its in theo_anh.items():
        img = np.asarray(Image.open(KHO / path).convert("RGB"))
        bx = [{"id": it["id"], "xyxy": it["xyxy"]} for it in its]
        for ten, cd, s_min, k_le in cau_hinh:
            kq, masks = M.xu_ly(img, bx, cd, "P1", {"s_min": s_min, "k_le": k_le}, seg)
            for r, it in zip(kq, its):
                out[ten][it["id"]] = _do(r, masks[it["id"]], it)
                if mask_dir is not None:
                    mask_dir.mkdir(parents=True, exist_ok=True)
                    np.savez_compressed(mask_dir / f"{ten}__{it['id'].replace(':', '_')}.npz", m=masks[it["id"]])
        print(f"  {path}: {len(its)} box × {len(cau_hinh)} cấu hình", flush=True)
    return out


def _manifest_sam():
    p = ROOT / "models/sam3/manifest_sha256.json"
    return _sha(p) if p.exists() else None


def buoc_thu():
    """T7 FID-008: 4 box pilot × A / B / C (S_min 256, k_le 1,2) — kiểm tensor 1.008², mask_hw = ảnh gốc, metadata đủ."""
    items, sha = nap_pilot()
    items = items[:4]
    seg = M.Sam3Seg(ROOT / "models" / "sam3")
    t = time.time()
    ch = [(k, cd, 256, 1.2) for k, cd in CHE_DO.items()]
    kq = _chay(seg, items, ch, RUNS / "thu" / "mask")
    loi = []
    for ten, v in kq.items():
        for i, d in v.items():
            if d["tensor_hw"] != [1008, 1008]:
                loi.append(f"{ten} {i}: tensor {d['tensor_hw']}")
            if d["mask_hw"] != [1080, 1920] and d["mask_hw"][::-1] != [1080, 1920]:
                loi.append(f"{ten} {i}: mask_hw {d['mask_hw']}")
            if ten == "B" and d["he_so"] != 1.0:
                loi.append(f"B {i}: he_so {d['he_so']} ≠ 1 (S {d['S']})")
    _w(RUNS / "thu" / "thu.json", {"nhan_sha256": sha, "sam3_manifest_sha256": _manifest_sam(), "giay": round(time.time() - t, 1),
                                   "vram_mb": seg._b.vram_mb(), "T7": "DAT" if not loi else "KHONG_DAT", "loi": loi, "ket_qua": kq})
    seg.close()
    for ten, v in kq.items():
        for i, d in v.items():
            print(f"{ten} {i}: {d['trang_thai']:<22} rộng {d['rong_px']} dài {d['dai_px']} IoU {d['iou_aabb']} S {d['S']} hệ số {d['he_so']} "
                  f"tensor {d['tensor_hw']} lowres {d['mask_lowres_hw']} {d['t_ms']} ms", flush=True)
    print("T7", "ĐẠT" if not loi else f"KHÔNG ĐẠT: {loi}", flush=True)


def buoc_b1():
    """76 box pilot × A + B / C trên lưới S_min × k_le (P1). Ghi số đo; CHƯA khoá cấu hình (luật chọn chờ Andy — README §5)."""
    items, sha = nap_pilot()
    ch = [("A", "full", 256, 1.2)] + [(f"{k}_s{s}_k{kl}", CHE_DO[k], s, kl) for k in ("B", "C") for s, kl in LUOI]
    seg = M.Sam3Seg(ROOT / "models" / "sam3")
    t = time.time()
    kq = _chay(seg, items, ch, RUNS / "b1" / "mask")
    tom = {}
    for ten, v in kq.items():
        d = list(v.values())
        tt = [x["trang_thai"] for x in d]
        gen = [x["iou_aabb"] for x in d if x["trang_thai"] == "obb_generated"]
        tom[ten] = {"n": len(d), "generated": tt.count("obb_generated"), "uncertain": tt.count("obb_uncertain"),
                    "fallback": tt.count("fallback_original_box"),
                    "iou_trung_vi_luat_readme": float(np.median([x["iou_aabb"] for x in d])),     # fallback = box gốc = prompt → IoU 1
                    "iou_trung_vi_fallback_0": float(np.median([x["iou_aabb"] if x["trang_thai"] == "obb_generated" else 0.0 for x in d])),
                    "iou_trung_vi_chi_generated": float(np.median(gen)) if gen else None,
                    "rong_trung_vi": float(np.median([x["rong_px"] for x in d if x["rong_px"] is not None] or [np.nan])),
                    "to_ca_soi": sum(x["to_ca_soi"] for x in d), "ngoai_box_trung_vi": float(np.nanmedian([x["ngoai_box"] or np.nan for x in d]))}
    _w(RUNS / "b1" / "ket_qua.json", {"nhan_sha256": sha, "sam3_manifest_sha256": _manifest_sam(), "giay": round(time.time() - t, 1),
                                      "vram_mb": seg._b.vram_mb(), "tom_tat": tom, "chi_tiet": kq})
    seg.close()
    for ten, x in tom.items():
        print(f"{ten:<14} gen {x['generated']:2d} unc {x['uncertain']:2d} fb {x['fallback']:2d} · IoU tv (README) {x['iou_trung_vi_luat_readme']:.3f}"
              f" · (fb=0) {x['iou_trung_vi_fallback_0']:.3f} · rộng tv {x['rong_trung_vi']:.1f} · tô cả sợi {x['to_ca_soi']}", flush=True)


def _tom(v):
    d = list(v.values())
    tt = [x["trang_thai"] for x in d]
    rong = [x["rong_px"] for x in d if x["rong_px"] is not None]
    return {"n": len(d), "generated": tt.count("obb_generated"), "uncertain": tt.count("obb_uncertain"),
            "fallback": tt.count("fallback_original_box"),
            "rong_trung_vi": float(np.median(rong)) if rong else None,
            "rong_trung_vi_generated": float(np.median([x["rong_px"] for x in d if x["trang_thai"] == "obb_generated"] or [np.nan])),
            "to_ca_soi": sum(x["to_ca_soi"] for x in d), "ngoai_box_trung_vi": float(np.nanmedian([x["ngoai_box"] or np.nan for x in d])),
            "iou_trung_vi_fallback_0": float(np.median([x["iou_aabb"] if x["trang_thai"] == "obb_generated" else 0.0 for x in d]))}


def buoc_b1e():
    """v0.5 (QĐ 144): nhánh E loang cục bộ trên 76 box pilot (box người vẽ làm vùng loang) — mô tả, không khoá, không GPU."""
    items, sha = nap_pilot()
    t = time.time()
    kq = _chay(None, items, [("E", "loang", None, None)], RUNS / "b1e" / "mask")
    for i, d in kq["E"].items():
        d.pop("diem_sam", None)
    tom = {"E": _tom(kq["E"])}
    b1 = RUNS / "b1" / "ket_qua.json"
    _w(RUNS / "b1e" / "ket_qua.json", {"nhan_sha256": sha, "nguong": {k: v for k, v in M.NGUONG.items() if k.startswith("lg_")},
                                       "giay": round(time.time() - t, 1), "b1_sha256": _sha(b1) if b1.exists() else None,
                                       "tom_tat": tom, "chi_tiet": kq})
    x = tom["E"]
    print(f"E gen {x['generated']} unc {x['uncertain']} fb {x['fallback']} · rộng tv {x['rong_trung_vi']} (generated {x['rong_trung_vi_generated']:.1f})"
          f" · tô cả sợi {x['to_ca_soi']} · ngoài box tv {x['ngoai_box_trung_vi']:.3f}", flush=True)

# ================================================================ b2 (README §3.3 – §3.4, v0.6)
STAGE1 = ROOT / "configs" / "stage1_nhap.yaml"
G_LUOI = (0.5, 1.0, 1.5)
HOA = 0.005                                             # README §3.3: chênh < 0,005 = hoà
B2 = RUNS / "b2"
_TP = {}


def _tp():
    """EXP-032 tp.py (đã chạy thật): gop U2, _trong_mask, _mask_gian, rf_cv, nap_pilot; S0 (EXP-027) lay_nhap; E1 quy_ve_goc."""
    if not _TP:
        sp = importlib.util.spec_from_file_location("tp", next((ROOT / "experiments").glob("ALN-EXP-032_*/tp.py")))
        tp = importlib.util.module_from_spec(sp)
        sp.loader.exec_module(tp)
        _TP["tp"] = tp
    return _TP["tp"]


def _ds(bo_id):
    """Danh sách ảnh (kiểm sha) — KHÔNG mở tệp nhãn."""
    reg = {b["id"]: b for b in yaml.safe_load((ROOT / "configs/data_sources.yaml").read_text(encoding="utf-8"))["bo_nhan"]}[bo_id]
    if _sha(ROOT / reg["danh_sach"]) != reg["danh_sach_sha256"]:
        raise SystemExit(f"DỪNG: {bo_id} danh_sach lệch sha")
    return [{"ma": a["ma"], "path": a["path"], "video": a.get("video") or a["run"]}
            for a in _r(ROOT / reg["danh_sach"])[reg.get("khoa_ds", "anh")] if a["ma"] not in LOAI]


def _gpt_luot0(jsonl, mas):
    """GPT v2.3 ×1 lượt 0 → {ma: [xywh]} (như tp.q4_cham: bản ghi đầu không lỗi theo khoá)."""
    E1 = _tp().E1
    rs = {}
    for x in Path(jsonl).read_text(encoding="utf-8").splitlines():
        if x.strip():
            r = json.loads(x)
            if r["key"] not in rs or not r.get("error"):
                rs[r["key"]] = r
    out = {}
    for m in mas:
        rec, bx = rs.get(f"lv|{m}|x1|0"), []
        for bb in ((rec or {}).get("parsed") or {}).get("boxes", []):
            g = E1.quy_ve_goc(bb.get("bbox_2d"), rec["crop_xyxy"], rec["wh_gui"][0], rec["wh_gui"][1], rec["zoom"])
            if g is not None:
                bx.append(tuple(g))
        out[m] = bx
    return out


def nap_nhap(thuoc):
    """Box nháp Stage 1 (configs/stage1_nhap.yaml: GPT lượt 0 ∪ RF-DETR gate / IoMin / top k, U2, tâm trong dải cáp giãn k px).
    thuoc: pilot (RF kiểm chéo 5 fold seed 0) · q4 (RF p23_hydro1_s0). → (ds, {ma: [xywh]}, đếm thành phần)."""
    tp = _tp()
    c = yaml.safe_load(STAGE1.read_text(encoding="utf-8"))
    if thuoc == "pilot":
        ds = _ds("pilot_t11")
        G = _gpt_luot0(ROOT / "runs/ALN-EXP-019/goi_lv_v23.jsonl", [a["ma"] for a in ds])
        raw, mdir = tp.rf_cv(0), ROOT / "runs/ALN-EXP-019/dai_cap/mask"
    else:
        ds = _ds("q4_exp032")
        G = _gpt_luot0(ROOT / "runs/ALN-EXP-032/q4/goi_q4_v23_3luot.jsonl", [a["ma"] for a in ds])
        raw, mdir = _r(ROOT / "runs/ALN-EXP-032/q4/preds/p23_hydro1_s0.json"), ROOT / "runs/ALN-EXP-032/q4/dai_cap/mask"
    R = {a["ma"]: tp.S0.lay_nhap(raw[a["ma"]], gate=c["rf"]["gate"], iom=c["rf"]["iom"], top_k=c["rf"]["top_k"]) for a in ds}
    U = tp.gop(G, R, 0.5)
    nhap = {}
    for a in ds:
        mk = tp._mask_gian(np.asarray(Image.open(mdir / f"{a['ma']}.png")) > 0, c["loc_dai_cap_k_px"])
        nhap[a["ma"]] = [tuple(map(float, b)) for b in U[a["ma"]] if tp._trong_mask(b, mk)]
    dem = {"gpt": sum(map(len, G.values())), "rf": sum(map(len, R.values())), "u2": sum(map(len, U.values())),
           "nhap": sum(map(len, nhap.values())), "anh": len(ds)}
    return ds, nhap, dem


def buoc_kiem_nhap():
    """Đếm box nháp + box sau gộp (g 0,5 / 1 / 1,5) — không SAM, không mở nhãn Q4."""
    for th in ("pilot", "q4"):
        ds, nhap, dem = nap_nhap(th)
        gop = {g: sum(len(M.gop_cung_truc(_vao(nhap[a["ma"]]), g)) for a in ds) for g in G_LUOI}
        print(th, dem, "sau gộp", gop, flush=True)


def _vao(xywh):
    return [{"id": f"n{i:03d}", "xyxy": (b[0], b[1], b[0] + b[2], b[1] + b[3]), "diem": 1.0, "nguon": ["nhap"]} for i, b in enumerate(xywh)]


def _anh(path):
    return np.asarray(Image.open(KHO / path).convert("RGB"))


def chay_nhanh(ds, nhap, nhanh, g, cd=None, s_min=256, k_le=1.2, prompt="P1", seg=None, mask_dir=None):
    """1 nhánh trên 1 thước → {ma: [bản ghi {moi, gop, trang_thai, ly_do, rong_px, obb, loang, t_ms}]} (moi / gop = xyxy)."""
    out = {}
    for a in ds:
        m = a["ma"]
        vao = _vao(nhap[m])
        if nhanh == "A":
            out[m] = [{"moi": b["xyxy"], "gop": b["xyxy"], "trang_thai": None, "t_ms": 0.0} for b in vao]
            continue
        gp = [{"id": f"{m}:g{i:03d}", "xyxy": tuple(map(float, x["xyxy"]))} for i, x in enumerate(M.gop_cung_truc(vao, g))]
        if not gp:
            out[m] = []
            continue
        img = _anh(a["path"])
        if nhanh == "B":
            rec = []
            for b in gp:
                t0 = time.perf_counter()
                c = M.co_be_ngang(img, b["xyxy"])
                rec.append({"moi": tuple(c["xyxy"]), "gop": b["xyxy"], "trang_thai": "co" if c["co"] else "giu", "ly_do": c.get("ly_do"),
                            "t_ms": (time.perf_counter() - t0) * 1000})
            out[m] = rec
            continue
        kq, masks = M.xu_ly(img, gp, cd, prompt, {"s_min": s_min, "k_le": k_le}, seg)
        out[m] = [{"id": r["id"], "moi": tuple(r["box_moi"]), "gop": b["xyxy"], "trang_thai": r["trang_thai"], "ly_do": r["ly_do"],
                   "rong_px": r["rong_px"], "obb": r["obb_moi"], "loang": r.get("loang"), "t_ms": r["t_ms"]} for r, b in zip(kq, gp)]
        if mask_dir is not None:
            mask_dir.mkdir(parents=True, exist_ok=True)
            for r in kq:
                np.savez_compressed(mask_dir / f"{r['id'].replace(':', '_')}.npz", m=masks[r["id"]])
    return out


def _xywh(b):
    return (b[0], b[1], b[2] - b[0], b[3] - b[1])


def nap_gold(bo_id):
    """Nhãn người vẽ (bản ALN-176) → {ma: [{id, box xywh (AABB), xoay}]}. Q4: gọi một lần, ghi sổ trước khi gọi."""
    _, nhan, sha = _bo(bo_id)
    return {m: [{"id": f"{m}:b{i}", "box": tuple(b["bbox"]), "xoay": bool(b.get("obb"))} for i, b in enumerate(v["box"])]
            for m, v in nhan.items() if m not in LOAI}, sha


def _units(mf, ds, gold, n_pred):
    """Đơn vị bootstrap = lượt quay: R (TP / vết) · P (TP / box)."""
    uR, uP = {}, {}
    for a in ds:
        v, m = a["video"], a["ma"]
        tp_ = len(mf[m].pairs)
        r, p = uR.setdefault(v, [0, 0]), uP.setdefault(v, [0, 0])
        r[0] += tp_
        r[1] += len(gold.get(m, []))
        p[0] += tp_
        p[1] += n_pred[m]
    return ([stats.Unit(k, a, b) for k, (a, b) in sorted(uR.items())], [stats.Unit(k, a, b) for k, (a, b) in sorted(uP.items())])


def cham(ds, gold, kq):
    """Số chính (QĐ 142, box thẳng) + IoU tốt nhất theo vết (sau / trước = box gộp) cho số phụ."""
    frames = [a["ma"] for a in ds]
    preds = [score.Pred(f"{m}:p{i:03d}", m, "x", _xywh(r["moi"])) for m in frames for i, r in enumerate(kq[m])]
    golds = [score.GoldBox(g["id"], m, "x", g["box"]) for m in frames for g in gold.get(m, [])]
    s = score.so_chinh_nhap(preds, golds, frames, co_ma_vet=False)
    mf = score.match_frames(preds, golds, frames, score.IOU_MAIN, by_class=False)
    uR, uP = _units(mf, ds, gold, {m: len(kq[m]) for m in frames})
    vet = {}
    for m in frames:
        for g in gold.get(m, []):
            vet[g["id"]] = {"sau": max([score.iou(_xywh(r["moi"]), g["box"]) for r in kq[m]] or [0.0]),
                            "truoc": max([score.iou(_xywh(r["gop"]), g["box"]) for r in kq[m]] or [0.0])}
    return {"R05": s["R_box_05"]["value"], "P05": s["P_05"]["value"], "R03": s["chan_doan"]["R_box_03"]["value"],
            "R_tam": s["chan_doan"]["R_tam"]["value"], "box": len(preds), "box_anh": len(preds) / len(frames), "uR": uR, "uP": uP, "vet": vet}


def _ci(u):
    c = stats.bootstrap_ci(u, seed=SEED)
    return [c.low, c.high]


def _hieu(uA, uB):
    c = stats.paired_ci(uA, uB, seed=SEED)
    return {"diem": c.point, "ktc": [c.low, c.high], "trang_thai": c.ci_status}


def _phu(kq, ch):
    """Số phụ v0.6 mục 1–2 (+ thời gian)."""
    rec = [r for v in kq.values() for r in v]
    tt = {}
    for r in rec:
        tt[r["trang_thai"]] = tt.get(r["trang_thai"], 0) + 1
    gen = [r for r in rec if r["trang_thai"] == "obb_generated"]
    v = ch["vet"].values()
    return {"trang_thai": tt, "n_box": len(rec), "t_ms_tb": float(np.mean([r["t_ms"] for r in rec])) if rec else None,
            "co_dieu_kien": {"n_generated": len(gen)},
            "vet": {"len_nguong": sum(x["truoc"] < 0.5 <= x["sau"] for x in v), "rot_nguong": sum(x["sau"] < 0.5 <= x["truoc"] for x in v),
                    "tang_005": sum(x["sau"] - x["truoc"] > 0.05 for x in v), "giam_005": sum(x["sau"] - x["truoc"] < -0.05 for x in v), "n": len(v)}}


def _dieu_kien(kq, gold):
    """Mục 1: box generated — IoU tốt nhất với box người vẽ trước (gộp) / sau (AABB OBB), trung vị."""
    tr, sa = [], []
    for m, v in kq.items():
        gs = [g["box"] for g in gold.get(m, [])]
        for r in v:
            if r["trang_thai"] == "obb_generated":
                tr.append(max([score.iou(_xywh(r["gop"]), g) for g in gs] or [0.0]))
                sa.append(max([score.iou(_xywh(r["moi"]), g) for g in gs] or [0.0]))
    return {"iou_tv_truoc": float(np.median(tr)) if tr else None, "iou_tv_sau": float(np.median(sa)) if sa else None, "n": len(tr)}


def _tang_E(kq, gold):
    """Mục 3: phân tầng box gộp nhánh E theo σₙ và d_max / σₙ."""
    def nh_s(s):
        return "<15" if s < 15 else ("15-40" if s < 40 else ">=40")

    def nh_t(t):
        return "<3" if t < 3 else ("3-6" if t < 6 else ">=6")
    out = {}
    for m, v in kq.items():
        gs = [g["box"] for g in gold.get(m, [])]
        for r in v:
            lg = r.get("loang") or {}
            if lg.get("sigma_n") is None:
                continue
            tr = max([score.iou(_xywh(r["gop"]), g) for g in gs] or [0.0])
            sa = max([score.iou(_xywh(r["moi"]), g) for g in gs] or [0.0])
            for k in (f"sigma {nh_s(lg['sigma_n'])}", f"ti_so {nh_t(lg['d_max'] / lg['sigma_n'])}"):
                o = out.setdefault(k, {"n": 0, "generated": 0, "d": [], "len": 0, "rot": 0})
                o["n"] += 1
                o["generated"] += r["trang_thai"] == "obb_generated"
                o["d"].append(sa - tr)
                o["len"] += tr < 0.5 <= sa
                o["rot"] += sa < 0.5 <= tr
    return {k: {"n": o["n"], "generated": o["generated"], "delta_iou_tv": float(np.median(o["d"])), "len_nguong": o["len"], "rot_nguong": o["rot"]}
            for k, o in sorted(out.items())}


def _nhom_vet(gold, ch):
    """R @ 0,5 theo nhóm hình vết (độ dài · tỉ lệ cạnh · xoay)."""
    out = {}
    for m, gs in gold.items():
        for g in gs:
            if g["id"] not in ch["vet"]:
                continue
            w, h = g["box"][2], g["box"][3]
            d, n = max(w, h), max(1e-9, min(w, h))
            khop = ch["vet"][g["id"]]["sau"] >= 0.5
            for k in ("dai " + ("<100" if d < 100 else ("100-300" if d <= 300 else ">300")),
                      "ti_le " + ("<3" if d / n < 3 else ("3-8" if d / n < 8 else ">=8")), "xoay" if g["xoay"] else "thang"):
                o = out.setdefault(k, [0, 0])
                o[0] += khop
                o[1] += 1
    return {k: f"{a}/{b}" for k, (a, b) in sorted(out.items())}

def _gon(ch):
    return {k: v for k, v in ch.items() if k not in ("uR", "uP", "vet")}


def _bao(ten, ds, gold, kq, ch_moc=None):
    """Bản báo 1 nhánh: số chính + KTC theo lượt quay + số phụ (+ hiệu với B)."""
    ch = cham(ds, gold, kq)
    o = _gon(ch) | {"R05_ktc": _ci(ch["uR"]), "P05_ktc": _ci(ch["uP"]), "phu": _phu(kq, ch), "nhom_vet": _nhom_vet(gold, ch)}
    o["phu"]["co_dieu_kien"] |= _dieu_kien(kq, gold)
    if ten == "E":
        o["phu"]["tang_E"] = _tang_E(kq, gold)
    if ch_moc is not None:
        o["hieu_vs_B"] = {"R05": _hieu(ch_moc["uR"], ch["uR"]), "P05": _hieu(ch_moc["uP"], ch["uP"])}
    return o, ch


def _khoa_sha():
    return {"mask_obb_py": _sha(ROOT / "src/autoline/mask_obb.py"), "nguong": M.NGUONG, "stage1_nhap_yaml": _sha(STAGE1),
            "nhan_pilot": _bo("pilot_t11")[2]}


def buoc_b2():
    """README §3.3: (1) pilot chọn g theo R @ 0,5 nhánh B · (2) chọn D trong 12 ô theo R @ 0,5 nhánh D · khoá khoa_b2.json
    · (3) nhánh A–E + D-P2 pilot · (4) Q4 MỘT lượt (kiểm sha khoá, ghi sổ so_doc_q4.jsonl)."""
    t = time.time()
    seg = M.Sam3Seg(ROOT / "models" / "sam3")
    ds, nhap, dem = nap_nhap("pilot")
    gold, _ = nap_gold("pilot_t11")
    # (1) g
    chon_g = {}
    for g in G_LUOI:
        chon_g[g] = cham(ds, gold, chay_nhanh(ds, nhap, "B", g))["R05"]
        print(f"  g {g}: R@0,5 B {chon_g[g]:.4f}", flush=True)
    g = min(x for x in G_LUOI if chon_g[x] >= max(chon_g.values()) - HOA)
    # (2) D: 12 ô
    o_d, kq_d = {}, {}
    for cd in ("B", "C"):
        for s, kl in LUOI:
            ten = f"{cd}_s{s}_k{kl}"
            kq_d[ten] = chay_nhanh(ds, nhap, "D", g, CHE_DO[cd], s, kl, seg=seg)
            n_unc = sum(r["trang_thai"] == "obb_uncertain" for v in kq_d[ten].values() for r in v)
            o_d[ten] = {"che_do": CHE_DO[cd], "s_min": s, "k_le": kl, "R05": cham(ds, gold, kq_d[ten])["R05"], "uncertain": n_unc}
            print(f"  D {ten}: R@0,5 {o_d[ten]['R05']:.4f} uncertain {n_unc}", flush=True)
    best = max(x["R05"] for x in o_d.values())
    d_ten = sorted((k for k, x in o_d.items() if x["R05"] >= best - HOA), key=lambda k: (o_d[k]["uncertain"], o_d[k]["s_min"]))[0]
    D = o_d[d_ten]
    khoa = {"thoi_gian": datetime.datetime.now(datetime.timezone.utc).isoformat(), "g": g, "chon_g_R05_B_pilot": chon_g,
            "D": {"ten": d_ten, "che_do": D["che_do"], "s_min": D["s_min"], "k_le": D["k_le"]}, "chon_D_pilot": o_d,
            "luat": "README v0.6 §3.3 — g: R@0,5 B cao nhất, hoà < 0,005 → g nhỏ; D: R@0,5 D cao nhất, hoà → ít uncertain → S nhỏ",
            "sha": _khoa_sha(), "nhap_pilot": dem}
    _w(RUNS / "khoa_b2.json", khoa)
    khoa_sha = _sha(RUNS / "khoa_b2.json")
    print(f"KHOÁ g {g} · D {d_ten} · khoa_b2.json {khoa_sha[:12]}", flush=True)

    def mot_thuoc(th, ds, nhap, gold):
        kq = {"A": chay_nhanh(ds, nhap, "A", g), "B": chay_nhanh(ds, nhap, "B", g),
              "C": chay_nhanh(ds, nhap, "C", g, "full", seg=seg),
              "D": chay_nhanh(ds, nhap, "D", g, D["che_do"], D["s_min"], D["k_le"], seg=seg, mask_dir=B2 / "mask" / th / "D"),
              "E": chay_nhanh(ds, nhap, "E", g, "loang", mask_dir=B2 / "mask" / th / "E")}
        if th == "pilot":   # D chạy lại để lưu mask (kiểm lỗi) — phải ra đúng R lúc chọn (SAM xác định)
            r_lai = cham(ds, gold, kq["D"])["R05"]
            if abs(r_lai - D["R05"]) > 1e-9:
                print(f"  CẢNH BÁO: D chạy lại R {r_lai:.4f} ≠ lúc chọn {D['R05']:.4f}", flush=True)
        kq["D_P2"] = chay_nhanh(ds, nhap, "D", g, D["che_do"], D["s_min"], D["k_le"], prompt="P2", seg=seg)
        _, chB = _bao("B", ds, gold, kq["B"])
        bao = {}
        for ten in ("A", "B", "C", "D", "E"):
            bao[ten], _ = _bao(ten, ds, gold, kq[ten], None if ten in ("A", "B") else chB)
        bao["T8_P1_P2"] = _t8(kq["D"], kq["D_P2"])
        _w(B2 / f"{th}_chi_tiet.json", {m: {k: v[m] for k, v in kq.items()} for m in nhap})
        for ten in ("A", "B", "C", "D", "E"):
            x = bao[ten]
            h = x.get("hieu_vs_B", {}).get("R05")
            print(f"{th} {ten}: R@0,5 {x['R05']:.3f} {np.round(x['R05_ktc'], 3).tolist()} P {x['P05']:.3f} box/ảnh {x['box_anh']:.1f} "
                  f"vết lên / rớt {x['phu']['vet']['len_nguong']} / {x['phu']['vet']['rot_nguong']}"
                  + (f" · −B {h['diem']:+.3f} {np.round(h['ktc'], 3).tolist()}" if h else ""), flush=True)
        return bao

    out = {"khoa_b2_sha256": khoa_sha, "pilot": mot_thuoc("pilot", ds, nhap, gold)}
    # (4) Q4 — kiểm khoá rồi đọc nhãn MỘT lượt
    if _khoa_sha() != khoa["sha"] or _sha(RUNS / "khoa_b2.json") != khoa_sha:
        raise SystemExit("DỪNG: sha khoá lệch trước Q4")
    ds4, nhap4, dem4 = nap_nhap("q4")
    with open(RUNS / "so_doc_q4.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps({"thoi_gian": datetime.datetime.now(datetime.timezone.utc).isoformat(), "buoc": "b2",
                            "khoa_b2_sha256": khoa_sha, "ly_do": "README v0.6 §3.3 bước Q4 — một lượt"}, ensure_ascii=False) + "\n")
    gold4, sha4 = nap_gold("q4_exp032")
    out["q4"] = mot_thuoc("q4", ds4, nhap4, gold4)
    out |= {"nhap": {"pilot": dem, "q4": dem4}, "nhan_q4_sha256": sha4, "sam3_manifest_sha256": _manifest_sam(),
            "vram_mb": seg._b.vram_mb(), "giay": round(time.time() - t, 1)}
    _w(B2 / "ket_qua.json", out)
    seg.close()


def _poly_iou(a, b):
    """IoU đa giác 2 OBB bằng raster 0,25 px (T8 — mô tả)."""
    import cv2
    P = np.array(a + b, float)
    x0, y0 = P.min(0) - 1
    s = 4.0
    W_, H_ = (int(v) + 1 for v in np.ceil((P.max(0) - P.min(0) + 2) * s))
    ma, mb = np.zeros((H_, W_), np.uint8), np.zeros((H_, W_), np.uint8)
    cv2.fillPoly(ma, [np.round((np.array(a) - (x0, y0)) * s).astype(np.int32)], 1)
    cv2.fillPoly(mb, [np.round((np.array(b) - (x0, y0)) * s).astype(np.int32)], 1)
    u = (ma | mb).sum()
    return float((ma & mb).sum() / u) if u else 0.0


def _t8(k1, k2):
    """T8: IoU đa giác OBB(P1) ↔ OBB(P2) trên box cả hai đều generated (cùng box gộp)."""
    v = [_poly_iou(r1["obb"], r2["obb"]) for m in k1 for r1, r2 in zip(k1[m], k2[m])
         if r1["obb"] is not None and r2["obb"] is not None]
    return {"n": len(v), "pct_10_50_90": np.percentile(v, [10, 50, 90]).round(3).tolist() if v else None}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--buoc", required=True, choices=["thu", "b1", "b1e", "kiem_nhap", "b2"])
    a = ap.parse_args()
    {"thu": buoc_thu, "b1": buoc_b1, "b1e": buoc_b1e, "kiem_nhap": buoc_kiem_nhap, "b2": buoc_b2}[a.buoc]()


if __name__ == "__main__":
    main()
