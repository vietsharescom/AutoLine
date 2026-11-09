"""ALN-EXP-046 v0.6 (QĐ 178 / 182) — 046A truy vết: vết thật mất ở bước nào của nháp. 0 USD, không GPU, không GPT, không ngưỡng mới.

    python scripts/run_exp.py ALN-EXP-046 -- python experiments/ALN-EXP-046_20261108_GOP_U2_VA_GOP_XIEN/g.py --buoc truy_vet

Phần thuần (truy_vet_anh · bieu_dien · mat_theo_buoc) có test: tests/test_truy_vet.py — không đọc tệp.
Phần nạp dữ liệu dùng lại tệp đã lưu EXP-032 / EXP-044 / EXP-045 + configs/stage1_nhap.yaml — không chạy model.

drop_reason (box bị loại ở U2 — luôn ghi box giữ lại gây loại trong matched_source_box):
  u2_rf_bi_gpt_chua  RF bị loại; mảnh GPT nằm TRỌN trong box RF (RF to chứa GPT — ca F060)
  u2_gpt_bi_rf_chua  RF bị loại; box RF nằm TRỌN trong box GPT (GPT chứa RF)
  u2_giao_khong_chua RF bị loại vì GPT, IoMin ≥ 0,5 nhưng không box nào nằm trọn trong box kia
  u2_cung_nguon      bị loại bởi box CÙNG nguồn (GPT–GPT hoặc RF–RF) — nhóm "khác"
  "nằm trọn" = sai số ≤ 0,5 px mỗi cạnh (cùng dung sai đối chiếu toạ độ README §2 bước 4) — chỉ để phân nhóm báo cáo, không phải luật pipeline.
Bước trước U2: gate (RF top-1 < gate → bỏ hết RF ảnh đó) · iom (NMS IoMin trong lay_nhap) · topk.
"""
import argparse
import hashlib
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
from autoline import be_rong_soi as BR  # noqa: E402

RUNS = ROOT / "runs" / "ALN-EXP-046"
FIG = HERE / "figs"
BUOC = ("raw_input", "gate", "iom", "iom_topk", "u2", "mask", "gop_dai")   # iom = sau NMS IoMin (trong lay_nhap) · iom_topk = sau top_k
DUNG_SAI_PX = 0.5


# ============================================================ phần thuần (có test, không đọc tệp)
def _iomin(a, b):
    """Như EXP-022 h.iomin (xywh)."""
    ix0, iy0 = max(a[0], b[0]), max(a[1], b[1])
    ix1, iy1 = min(a[0] + a[2], b[0] + b[2]), min(a[1] + a[3], b[1] + b[3])
    if ix1 <= ix0 or iy1 <= iy0:
        return 0.0
    return (ix1 - ix0) * (iy1 - iy0) / max(1e-6, min(a[2] * a[3], b[2] * b[3]))


def nam_tron(nho, lon, tol=DUNG_SAI_PX):
    """Box `nho` nằm trọn trong `lon` (xywh), sai số ≤ tol px mỗi cạnh."""
    return (nho[0] >= lon[0] - tol and nho[1] >= lon[1] - tol and nho[0] + nho[2] <= lon[0] + lon[2] + tol
            and nho[1] + nho[3] <= lon[1] + lon[3] + tol)


def _ly_do_u2(x, k):
    if x["nguon"] == k["nguon"]:
        return "u2_cung_nguon"
    if x["nguon"] == "rf" and nam_tron(k["box"], x["box"]):
        return "u2_rf_bi_gpt_chua"
    if x["nguon"] == "rf" and nam_tron(x["box"], k["box"]):
        return "u2_gpt_bi_rf_chua"
    return "u2_giao_khong_chua"


def _iou(a, b):
    ix = max(0.0, min(a[0] + a[2], b[0] + b[2]) - max(a[0], b[0]))
    iy = max(0.0, min(a[1] + a[3], b[1] + b[3]) - max(a[1], b[1]))
    u = a[2] * a[3] + b[2] * b[3] - ix * iy
    return ix * iy / u if u > 0 else 0.0


def thuoc_audit(ref, them):
    """QĐ 192 — 'thước + audit': thêm box Andy gán `vet_chua_ve` (EXP-045) vào thước; trả bản sao, không sửa đè thước gốc."""
    import copy
    out = copy.deepcopy(ref)
    for m, bs in them.items():
        for b in bs:
            out[m]["box"].append({"lop": "long scratch", "muc": "light", "bbox": list(b), "nguon": "audit_vet_chua_ve"})
    return out


def truy_vet_anh(gpt, rf, cf, mask=None, khe_px=None, nms="iomin", u2="iomin"):
    """Truy vết MỘT ảnh qua đúng chuỗi stage1_lo.nhap (QĐ 131 / 164): lay_nhap(gate · iom · top_k) → gop_u2 → tâm trong mask → gop_vet_dai.
    gpt = [{id, box}] · rf = [{id, box, score}] (sau NMS giữa ô cắt, đã lưu) · box xywh · mask = mảng bool ĐÃ giãn (hoặc None = không lọc)
    · khe_px = khe gộp dài (px) hoặc None = không gộp. Trả {"box": [bản ghi từng box nguồn], "final": [...], "buoc": {bước: [xywh]}}."""
    rec = {}
    for b in gpt:
        rec[b["id"]] = {"source": "gpt", "source_box_id": b["id"], "raw_score": None, "raw_xyxy": [b["box"][0], b["box"][1], b["box"][0] + b["box"][2], b["box"][1] + b["box"][3]],
                        "after_gate_topk": True, "after_u2": None, "drop_reason": None, "matched_source_box": None, "after_mask": None,
                        "after_long_merge": None, "_box": list(b["box"])}
    for b in rf:
        rec[b["id"]] = {"source": "rf", "source_box_id": b["id"], "raw_score": b["score"], "raw_xyxy": [b["box"][0], b["box"][1], b["box"][0] + b["box"][2], b["box"][1] + b["box"][3]],
                        "after_gate_topk": None, "after_u2": None, "drop_reason": None, "matched_source_box": None, "after_mask": None,
                        "after_long_merge": None, "_box": list(b["box"])}
    buoc = {"raw_input": [list(b["box"]) for b in gpt] + [list(b["box"]) for b in rf]}
    # --- lay_nhap (EXP-027 s0 / EXP-022 h): sắp điểm giảm (ổn định) → gate → NMS IoMin → top_k
    v = sorted(rf, key=lambda b: -b["score"])
    if cf.get("gate") is not None and (not v or v[0]["score"] < cf["gate"]):
        for b in v:
            rec[b["id"]].update(after_gate_topk=False, drop_reason="gate")
        sau_gate = []
    else:
        sau_gate = v
    buoc["gate"] = [list(b["box"]) for b in gpt] + [list(b["box"]) for b in sau_gate]
    keep = []
    do_nms, ly_nms = (_iou, "nms_iou") if nms == "iou" else (_iomin, "iom")     # §2B: B1 / B3 dùng IoU (chứa ≠ trùng)
    for b in sorted(sau_gate, key=lambda b: -b["score"]):
        if cf.get("iom") is None or all(do_nms(b["box"], k["box"]) < cf["iom"] for k in keep):
            keep.append(b)
        else:
            k = next(k for k in keep if do_nms(b["box"], k["box"]) >= cf["iom"])
            rec[b["id"]].update(after_gate_topk=False, drop_reason=ly_nms, matched_source_box=k["id"])
    buoc["iom"] = [list(b["box"]) for b in gpt] + [list(b["box"]) for b in keep]
    R = keep[:cf["top_k"]] if cf.get("top_k") else keep
    for b in keep[len(R):]:
        rec[b["id"]].update(after_gate_topk=False, drop_reason="topk")
    for b in R:
        rec[b["id"]]["after_gate_topk"] = True
    buoc["iom_topk"] = [list(b["box"]) for b in gpt] + [list(b["box"]) for b in R]
    # --- U2 (EXP-027 s0.gop_u2): GPT điểm 2,0 trước, RF 1 − i·1e-3 theo thứ tự lay_nhap; bỏ box IoMin ≥ 0,5 với box đã giữ
    gpt_vao = list(gpt)
    if u2 == "u2r":                                         # §2B B2: RF điểm ≥ 0,5 chứa mảnh GPT (IoMin ≥ 0,5, GPT nhỏ hơn) → bỏ mảnh GPT
        con = []
        for g in gpt_vao:
            r = next((r for r in R if r["score"] >= 0.5 and _iomin(g["box"], r["box"]) >= 0.5
                      and g["box"][2] * g["box"][3] <= r["box"][2] * r["box"][3]), None)
            if r is None:
                con.append(g)
            else:
                rec[g["id"]].update(after_u2=False, drop_reason="u2r_bo_manh_gpt", matched_source_box=r["id"])
        gpt_vao = con
    hang = sorted([({"id": b["id"], "box": b["box"], "nguon": "gpt"}, 2.0) for b in gpt_vao]
                  + [({"id": b["id"], "box": b["box"], "nguon": "rf"}, 1.0 - i * 1e-3) for i, b in enumerate(R)], key=lambda x: -x[1])
    giu = []
    do_u2 = _iou if u2 == "iou" else _iomin
    for x, _ in hang:
        chan = next((k for k in giu if do_u2(x["box"], k["box"]) >= 0.5), None)
        if chan is None:
            giu.append(x)
            rec[x["id"]]["after_u2"] = True
        else:
            rec[x["id"]].update(after_u2=False, drop_reason="u2_iou_trung" if u2 == "iou" else _ly_do_u2(x, chan), matched_source_box=chan["id"])
    buoc["u2"] = [list(x["box"]) for x in giu]
    # --- lọc dải cáp: tâm box trong mask đã giãn (stage1_lo.nhap)
    sau_mask = []
    for x in giu:
        b = x["box"]
        y, xx = int(round(b[1] + b[3] / 2)), int(round(b[0] + b[2] / 2))
        ok = mask is None or (0 <= y < mask.shape[0] and 0 <= xx < mask.shape[1] and bool(mask[y, xx]))
        rec[x["id"]]["after_mask"] = ok
        if ok:
            sau_mask.append(x)
        else:
            rec[x["id"]]["drop_reason"] = "mask"
    buoc["mask"] = [list(x["box"]) for x in sau_mask]
    # --- gộp vết dài (QĐ 164): be_rong_soi.gop_vet_dai; cha = box con nằm trong box gộp (như stage1_lo._gop_vet_dai)
    xy = [[x["box"][0], x["box"][1], x["box"][0] + x["box"][2], x["box"][1] + x["box"][3]] for x in sau_mask]
    gop = BR.gop_vet_dai(xy, khe_px) if (khe_px is not None and len(xy) >= 2) else [list(p) for p in xy]
    final = []
    for j, p in enumerate(gop):
        cha = [x["id"] for x, q in zip(sau_mask, xy) if q[0] >= p[0] - 1e-6 and q[1] >= p[1] - 1e-6 and q[2] <= p[2] + 1e-6 and q[3] <= p[3] + 1e-6]
        fid = f"F{j}"
        for c in cha:
            if rec[c]["after_long_merge"] is None:
                rec[c]["after_long_merge"] = fid
                if len(cha) > 1:
                    rec[c]["drop_reason"] = rec[c]["drop_reason"] or "gop_dai"
        final.append({"id": fid, "xyxy": list(p), "merge_parent_ids": sorted(cha)})
    for f in final:
        f["final_xywh"] = [f["xyxy"][0], f["xyxy"][1], f["xyxy"][2] - f["xyxy"][0], f["xyxy"][3] - f["xyxy"][1]]
    buoc["gop_dai"] = [f["final_xywh"] for f in final]
    out = []
    for k in sorted(rec):
        r = dict(rec[k])
        r.pop("_box")
        r["final_xyxy"] = next((f["xyxy"] for f in final if f["id"] == r["after_long_merge"]), None)
        out.append(r)
    return {"box": out, "final": final, "buoc": buoc}


def bieu_dien(may, refs, no):
    """Vết thước nào được biểu diễn bởi box máy — 2 phép ghép 1–1 ĐỘC LẬP (không lấy hợp):
    iou: autoline.score.match(by_class=False, iou=0,3) · tam: autoline.tim_vung.ghep_tam (như EXP-044 R tâm).
    nhieu_1 = số box máy thoả điều kiện tâm với ≥ 2 vết · mot_nhieu = số vết có ≥ 2 box máy thoả — ghi riêng, không cộng TP."""
    from autoline import score
    from autoline import tim_vung as tv
    pr = [(f"m{i:03d}", tuple(b)) for i, b in enumerate(may)]
    rf = [(r["id"], tuple(r["box"])) for r in refs]
    if not pr or not rf:
        return {"iou": [], "tam": [], "cap_iou": [], "cap_tam": [], "nhieu_1": 0, "mot_nhieu": 0}
    # khoá theo toạ độ (không theo vị trí trong danh sách) → đảo thứ tự box không đổi kết quả
    thu_tu = sorted(range(len(may)), key=lambda i: tuple(round(v, 6) for v in may[i]))
    pr = [(f"m{n:03d}", tuple(may[i])) for n, i in enumerate(thu_tu)]
    mt = score.match([score.Pred(i, "a", "x", b) for i, b in pr], [score.GoldBox(i, "a", "x", b) for i, b in rf], iou=0.3, by_class=False)
    ct = tv.ghep_tam(pr, rf, *no)
    ok = [[tv.tam_trong(b, r, *no) for _, r in rf] for _, b in pr]
    return {"iou": sorted(g for _, g, _ in mt.pairs), "tam": sorted(g for _, g in ct),
            "cap_iou": sorted([p, g] for p, g, _ in mt.pairs), "cap_tam": sorted([p, g] for p, g in ct),
            "nhieu_1": sum(sum(row) >= 2 for row in ok), "mot_nhieu": sum(sum(ok[i][j] for i in range(len(pr))) >= 2 for j in range(len(rf)))}


def mat_theo_buoc(buoc, refs, no, thu_tu=BUOC):
    """L_s — mỗi bước: số vết được biểu diễn + danh sách vết MẤT so bước liền trước (từng phép ghép riêng)."""
    out = {"iou": {}, "tam": {}, "nhieu_1": {}, "mot_nhieu": {}}
    truoc = {"iou": None, "tam": None}
    for s in thu_tu:
        if s not in buoc:
            continue
        b = bieu_dien(buoc[s], refs, no)
        for k in ("iou", "tam"):
            cur = set(b[k])
            out[k][s] = {"bieu_dien": len(cur), "mat": sorted(truoc[k] - cur) if truoc[k] is not None else [], "vet": sorted(cur)}
            truoc[k] = cur
        out["nhieu_1"][s], out["mot_nhieu"][s] = b["nhieu_1"], b["mot_nhieu"]
    return out


# ============================================================ phần nạp dữ liệu (tệp đã lưu — không chạy model)
def _mod(glob, ten):
    import importlib.util
    sp = importlib.util.spec_from_file_location(ten, next((ROOT / "experiments").glob(glob)))
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


def _j(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def _w(p, o):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(o, ensure_ascii=False, indent=1), encoding="utf-8")


def _sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def _cau_hinh():
    import yaml
    f = ROOT / "configs/stage1_nhap.yaml"
    cf = yaml.safe_load(f.read_text(encoding="utf-8"))
    return cf, _sha(f)


_T = {}


def _tp():
    if "T" not in _T:
        _T["gv"] = _mod("ALN-EXP-044_*/gv.py", "gv")
        _T["T"] = _T["gv"]._tp()
    return _T["T"], _T["gv"]


def _gpt_luot0(T, ds, ref, rs):
    return {a["ma"]: [tuple(b) for _, b in T.E1._anh_lv(a, ref, rs.get(f"lv|{a['ma']}|x1|0"))[0]] for a in ds}


def _rs(p):
    rs = {}
    for ln in Path(p).read_text(encoding="utf-8").splitlines():
        if ln.strip():
            r = json.loads(ln)
            if r["key"] not in rs or not r.get("error"):
                rs[r["key"]] = r
    return rs


def nap_tap(tap):
    """→ (danh sách ảnh [{ma, path, video}], refs theo ảnh, bd theo ảnh, G theo ảnh, hàm raw RF theo seed, thư mục mask, seeds).
    Pilot nạp TRƯỚC Q4 (T._va_e1_q4 đổi E1.CFG — như f1.gom)."""
    T, gv = _tp()
    if tap == "pilot":
        ds, ref, crops, G, _ = T.nap_pilot()
        path = {x["ma"]: x["path"] for x in _j(ROOT / "runs/ALN-044/pilot/danh_sach.json")["anh"]}
        anh = [{"ma": a["ma"], "path": path[a["ma"]], "video": BR.khoa_video(path[a["ma"]])} for a in ds]
        raw = lambda s: T.rf_cv(s)  # noqa: E731
        mdir, seeds = ROOT / "runs/ALN-EXP-019/dai_cap/mask", (0, 1)
    else:
        ds, ref = T.nap_q4()
        T._va_e1_q4(ds, ref)
        G = _gpt_luot0(T, ds, ref, _rs(T.Q4 / "goi_q4_v23_3luot.jsonl"))
        anh = [{"ma": a["ma"], "path": a["path"], "video": BR.khoa_video(a["path"])} for a in ds]
        raw = lambda s: T._r(T.Q4 / "preds" / f"p23_hydro1_s{s}.json")  # noqa: E731
        mdir, seeds = T.Q4 / "dai_cap" / "mask", T.SEEDS_Q4
    refs, bd = {}, {}
    for a in ds:
        _, r, b, _ = T.E1._anh_lv(a, ref, None)
        refs[a["ma"]], bd[a["ma"]] = [{"id": x["id"], "box": list(x["box"])} for x in r], [x["box"] for x in b]
    no = (T.E1.CFG["cham"]["tam_no_px"], T.E1.CFG["cham"]["tam_no_ti_le"])
    return anh, refs, bd, G, raw, mdir, seeds, no


def _mask_gian(p, k):
    import cv2
    from PIL import Image
    if not Path(p).exists():
        return None
    m = np.asarray(Image.open(p)) > 0
    return cv2.dilate(m.astype(np.uint8), np.ones((2 * k + 1, 2 * k + 1), np.uint8)) > 0


def _khe(a, cf, bang_soi, mdir):
    """Như stage1_lo._gop_vet_dai: sợi = bảng video → đo ảnh → loại cáp; khe = khe_soi × sợi."""
    from PIL import Image
    g = cf["gop_vet_dai"]
    v = BR.khoa_video(a["path"])
    if v in bang_soi:
        return g["khe_soi"] * bang_soi[v], "bang_video"
    xam = np.asarray(Image.open(ROOT / "data/raw/linevue" / a["path"]).convert("L"), dtype=np.float32)
    mk = np.asarray(Image.open(mdir / f"{a['ma']}.png")) > 0
    soi, nguon = BR.soi_cho_anh(xam, mk, v, bang_soi, g["loai_cap"])
    return (g["khe_soi"] * soi if soi else None), nguon


def _bang_soi(cf):
    g = cf["gop_vet_dai"]
    f = ROOT / g["bang_soi"]
    if _sha(f) != g["bang_soi_sha256"]:
        raise SystemExit("DỪNG: bảng sợi lệch sha khoá (QĐ 164)")
    return {k: v["soi_px"] for k, v in _j(f)["video"].items()}


def chay_tap(tap, cf):
    anh, refs, bd, G, raw_f, mdir, seeds, no = nap_tap(tap)
    rcf = {"gate": cf["rf"]["gate"], "iom": cf["rf"]["iom"], "top_k": cf["rf"]["top_k"]}
    bang_soi = _bang_soi(cf)
    masks = {a["ma"]: _mask_gian(mdir / f"{a['ma']}.png", cf["loc_dai_cap_k_px"]) for a in anh}
    khe = {a["ma"]: _khe(a, cf, bang_soi, mdir) for a in anh}
    kq = {}
    for s in seeds:
        raw = raw_f(s)
        dong, theo_anh = [], {}
        for a in anh:
            m = a["ma"]
            gp = [{"id": f"G{i}", "box": list(b)} for i, b in enumerate(G.get(m, []))]
            rf = [{"id": f"R{i}", "box": list(b["box"]), "score": b["score"]} for i, b in enumerate(raw.get(m, []))]
            t = truy_vet_anh(gp, rf, rcf, mask=masks[m], khe_px=khe[m][0])
            ls = mat_theo_buoc(t["buoc"], refs[m], no)
            for r in t["box"]:
                dong.append({"tap": tap, "seed": s, "ma": m, "video": a["video"], **r})
            theo_anh[m] = {"ls": ls, "final": t["final"], "box": t["box"], "buoc": t["buoc"], "khong_mask": masks[m] is None,
                           "khe_px": khe[m][0], "soi_nguon": khe[m][1]}
        p = RUNS / f"truy_vet_{tap}_s{s}.jsonl"
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text("\n".join(json.dumps(x, ensure_ascii=False) for x in dong) + "\n", encoding="utf-8")
        kq[s] = theo_anh
    return anh, refs, bd, no, kq


def tong_ls(anh, refs, kq):
    """Bảng L_s theo tập × seed: tử / mẫu số mỗi bước, số ảnh / video có mất vết."""
    out = {}
    for s, ta in kq.items():
        d = {"anh": len(anh), "vet": sum(len(refs[a["ma"]]) for a in anh), "anh_co_vet": sum(bool(refs[a["ma"]]) for a in anh)}
        for k in ("iou", "tam"):
            d[k] = {}
            for st in BUOC:
                bd_ = sum(ta[a["ma"]]["ls"][k][st]["bieu_dien"] for a in anh)
                mat = [(a["ma"], v) for a in anh for v in ta[a["ma"]]["ls"][k][st]["mat"]]
                d[k][st] = {"bieu_dien": bd_, "mat": len(mat), "anh_mat": len({m for m, _ in mat}),
                            "video_mat": len({next(x["video"] for x in anh if x["ma"] == m) for m, _ in mat}), "ds_mat": mat}
        d["nhieu_1"] = {st: sum(ta[a["ma"]]["ls"]["nhieu_1"].get(st, 0) for a in anh) for st in BUOC}
        d["mot_nhieu"] = {st: sum(ta[a["ma"]]["ls"]["mot_nhieu"].get(st, 0) for a in anh) for st in BUOC}
        out[str(s)] = d
    return out


def loi_u2(anh, refs, no, kq):
    """A1: box RF bị U2 bỏ mà (i) ở bước iom_topk ghép 1–1 được 1 vết (IoU 0,3 hoặc tâm) và (ii) sau U2 vết đó không còn (cùng phép)."""
    ca = []
    for s, ta in kq.items():
        for a in anh:
            m, t = a["ma"], ta[a["ma"]]
            b_truoc = bieu_dien(t["buoc"]["iom_topk"], refs[m], no)
            ls = t["ls"]
            # ánh xạ box RF → id m### trong bieu_dien (theo toạ độ đã sắp)
            may = t["buoc"]["iom_topk"]
            thu_tu = sorted(range(len(may)), key=lambda i: tuple(round(v, 6) for v in may[i]))
            ma_box = {f"m{n:03d}": tuple(round(v, 6) for v in may[i]) for n, i in enumerate(thu_tu)}
            for r in t["box"]:
                if r["source"] != "rf" or r["after_gate_topk"] is not True or r["after_u2"] is not False:
                    continue
                xy = r["raw_xyxy"]
                key = tuple(round(v, 6) for v in (xy[0], xy[1], xy[2] - xy[0], xy[3] - xy[1]))
                for phep in ("iou", "tam"):
                    vet = [g for p, g in b_truoc[f"cap_{phep}"] if ma_box.get(p) == key]
                    for v in vet:
                        if v not in ls[phep]["u2"]["vet"]:
                            ca.append({"seed": s, "ma": m, "video": a["video"], "rf": r["source_box_id"], "diem": r["raw_score"], "phep": phep,
                                       "vet": v, "drop_reason": r["drop_reason"], "gay_loai": r["matched_source_box"]})
    return ca


def _diem_rf(anh, refs, no, kq):
    """Box RF vào U2: 6 thuộc tính CHỒNG LẤN (bị bỏ · giữ · khớp vết · không khớp · chứa GPT · bị GPT chứa) + dùng cho bảng phân hoạch."""
    hang = []
    for s, ta in kq.items():
        for a in anh:
            m, t = a["ma"], ta[a["ma"]]
            may = t["buoc"]["iom_topk"]
            b = bieu_dien(may, refs[m], no)
            thu_tu = sorted(range(len(may)), key=lambda i: tuple(round(v, 6) for v in may[i]))
            khop = {tuple(round(v, 6) for v in may[thu_tu[int(p[1:])]]) for p, _ in b["cap_iou"] + b["cap_tam"]}
            gp = {r["source_box_id"]: r for r in t["box"] if r["source"] == "gpt"}
            for r in t["box"]:
                if r["source"] != "rf" or r["after_gate_topk"] is not True:
                    continue
                xy = r["raw_xyxy"]
                bx = (xy[0], xy[1], xy[2] - xy[0], xy[3] - xy[1])
                g_box = [(g["raw_xyxy"][0], g["raw_xyxy"][1], g["raw_xyxy"][2] - g["raw_xyxy"][0], g["raw_xyxy"][3] - g["raw_xyxy"][1]) for g in gp.values()]
                hang.append({"seed": s, "ma": m, "diem": r["raw_score"], "bi_bo": r["after_u2"] is False, "khop": tuple(round(v, 6) for v in bx) in khop,
                             "chua_gpt": any(nam_tron(g, bx) for g in g_box), "bi_gpt_chua": any(nam_tron(bx, g) for g in g_box), "ly_do": r["drop_reason"]})
    return hang


# ---------------------------------------------------------------- truy nguồn 85 box audit (README §2 bước 4)
def _dung_c():
    """Tái dựng box C đúng phiên bản sinh (f1.gom): Q4 seed 0 · lay_nhap theo T.DIEM (top 10) · U2 · gộp 0,5 sợi (bảng EXP-044, khoá video gv._video) · KHÔNG lọc dải cáp."""
    T, gv = _tp()
    anh, refs, bd, G, raw_f, mdir, seeds, no = nap_tap("q4")
    soi = gv._soi()
    raw = raw_f(0)
    rcf = {"gate": T.DIEM["gate"], "iom": T.DIEM["iom"], "top_k": T.DIEM["top_k"]}
    out = {}
    for a in anh:
        m = a["ma"]
        gp = [{"id": f"G{i}", "box": list(b)} for i, b in enumerate(G.get(m, []))]
        rf = [{"id": f"R{i}", "box": list(b["box"]), "score": b["score"]} for i, b in enumerate(raw.get(m, []))]
        out[m] = truy_vet_anh(gp, rf, rcf, mask=None, khe_px=0.5 * soi[gv._video(a["path"])])
    return out


def _khop_box(box, finals):
    xy = [box[0], box[1], box[0] + box[2], box[1] + box[3]]
    return [f for f in finals if all(abs(u - v) <= DUNG_SAI_PX for u, v in zip(xy, f["xyxy"]))]


def doi_chieu_c():
    o = _j(ROOT / "runs/ALN-EXP-045/o.json")
    C = [x for x in o["o_luot1"] + o["o_con_lai"] if x["nhom"] == "C"]
    dung = _dung_c()
    khong, khop = [], 0
    for x in C:
        k = _khop_box(x["box"], dung[x["ma"]]["final"])
        if len(k) == 1:
            khop += 1
        else:
            khong.append([x["id_noi"], len(k)])
    return {"tong": len(C), "khop": khop, "khong_khop": khong}


def _dung_a():
    """Box A đúng phiên bản sinh (EXP-032 audit): pilot seed 0, lay_nhap T.DIEM, U2, không mask, không gộp. Gọi TRƯỚC khi nạp Q4."""
    T, gv = _tp()
    ds_p, ref_p, crops_p, Gp, _ = T.nap_pilot()
    raw0 = T.rf_cv(0)
    rcf = {"gate": T.DIEM["gate"], "iom": T.DIEM["iom"], "top_k": T.DIEM["top_k"]}
    out = {}
    for a in ds_p:
        gp = [{"id": f"G{i}", "box": list(b)} for i, b in enumerate(Gp.get(a["ma"], []))]
        rf = [{"id": f"R{i}", "box": list(b["box"]), "score": b["score"]} for i, b in enumerate(raw0.get(a["ma"], []))]
        out[a["ma"]] = truy_vet_anh(gp, rf, rcf)
    return out


def nguon_audit(dung_a):
    """Nguồn từng box audit đã gán (lượt 1): A / B theo `nguon` đã lưu (A kiểm thêm theo phiên bản sinh) · C qua lineage merge_parent_ids."""
    f1 = _mod("ALN-EXP-045_*/f1.py", "f1")
    o = _j(ROOT / "runs/ALN-EXP-045/o.json")
    if _sha(ROOT / "runs/ALN-EXP-045/o.json") != (ROOT / "runs/ALN-EXP-045/o.sha256").read_text(encoding="utf-8").split()[0]:
        raise SystemExit("DỪNG: o.json lệch sha")
    bang = _j(ROOT / "runs/ALN-EXP-045/trang/bang_ma.json")["bang"]
    csv_p = ROOT / "runs/ALN-EXP-045/f1_andy_v1_20261108_sua1.csv"
    kq045 = _j(ROOT / "experiments" / next(p.name for p in (ROOT / "experiments").glob("ALN-EXP-045_*")) / "ket_qua.json")
    if kq045.get("csv", {}).get("goc_sha256") not in (None, _sha(csv_p)):
        raise SystemExit("DỪNG: CSV audit lệch sha ghi trong ket_qua.json EXP-045")
    nh, _ = f1.sua_theo_ghi_chu(f1.doc_csv(csv_p))
    theo = {x["id_noi"]: x for x in o["o_luot1"]}
    dung_c = _dung_c()
    hang = []
    for k, (nhom, idn) in bang.items():
        if nhom not in ("A", "B", "C"):
            continue
        x, n = theo[idn], nh.get(k, {})
        kiem = None
        if nhom == "A":
            nguon = x.get("nguon")
            kk = _khop_box(x["box"], dung_a[x["ma"]]["final"])
            kiem = "khop" if len(kk) == 1 else ("mo_ho" if kk else "unmatched")
        elif nhom == "B":
            nguon = x.get("nguon")
        else:
            kk = _khop_box(x["box"], dung_c[x["ma"]]["final"])
            if len(kk) == 1:
                cha = kk[0]["merge_parent_ids"]
                ng = sorted({"G" if c.startswith("G") else "R" for c in cha})
                nguon = (ng[0] if len(cha) == 1 else f"gop({'+'.join(ng)})")
                kiem = "khop"
            else:
                nguon, kiem = ("mo_ho" if kk else "unmatched"), ("mo_ho" if kk else "unmatched")
        nguon = {"gpt": "G", "gpt_v23": "G", "rf": "R", "hydro1": "R"}.get(nguon, nguon)
        t1, t2 = n.get("tang1", ""), n.get("tang2", "")
        nhan = ("bat_dinh" if t1 == "bat_dinh" else "rac_that" if t1 == "khong_vet" else
                "thuoc_thieu" if t2 == "vet_chua_ve" else "hinh_hoc" if t2 in ("vet_lech", "trung", "phu_nhieu", "manh_vo") else
                "vet_dung" if t2 == "vet_dung" else "co_vet_khac" if t1 == "co_vet" else "chua_gan")
        hang.append({"ma_o": k, "nhom": nhom, "id_noi": idn, "nguon": nguon, "kiem": kiem, "nhan": nhan, "N01": n.get("ma_n") == "N01"})
    return hang


# ---------------------------------------------------------------- bảng FN (README §2 bước 5)
def bang_fn(tap, anh, refs, bd, no, kq):
    from autoline import score
    T, gv = _tp()
    out = []
    for s, ta in kq.items():
        for a in anh:
            m, t = a["ma"], ta[a["ma"]]
            ls = t["ls"]
            soi = (t["khe_px"] or 0) / 0.5 if t["khe_px"] else None
            for r in refs[m]:
                if r["id"] in ls["iou"]["gop_dai"]["vet"]:
                    continue                                    # vết được biểu diễn ở đầu ra cuối (IoU 0,3) → không phải FN
                co_tho = r["id"] in ls["iou"]["raw_input"]["vet"] or r["id"] in ls["tam"]["raw_input"]["vet"]
                buoc_mat = next((st for st in BUOC[1:] if r["id"] in ls["iou"][st]["mat"] or r["id"] in ls["tam"][st]["mat"]), None)
                tam_cuoi = r["id"] in ls["tam"]["gop_dai"]["vet"]
                loai = ("khong_box_tho" if not co_tho else "mat_hau_xu_ly" if buoc_mat else "hinh_hoc" if tam_cuoi else "khac")
                fin = t["buoc"]["gop_dai"]
                gb = r["box"]
                gan = max(fin, key=lambda b: score.iou(tuple(b), tuple(gb)), default=None)
                ioa = None
                if gan is not None:
                    ix = max(0, min(gb[0] + gb[2], gan[0] + gan[2]) - max(gb[0], gan[0]))
                    iy = max(0, min(gb[1] + gb[3], gan[1] + gan[3]) - max(gb[1], gan[1]))
                    ioa = [round(ix * iy / max(1e-6, gb[2] * gb[3]), 3), round(ix * iy / max(1e-6, gan[2] * gan[3]), 3)]
                dt = None
                if gan is not None and soi:
                    dt = round(float(np.hypot(gb[0] + gb[2] / 2 - gan[0] - gan[2] / 2, gb[1] + gb[3] / 2 - gan[1] - gan[3] / 2)) / soi, 2)
                out.append({"tap": tap, "seed": s, "ma": m, "video": a["video"], "vet": r["id"], "loai": loai, "pipeline_loss_stage": buoc_mat,
                            "tam_cuoi": tam_cuoi, "ioa_thuoc_may": ioa, "kc_tam_soi": dt,
                            "final_ids": [f["id"] for f in t["final"] if gan is not None and f["final_xywh"] == gan]})
    return out


# ---------------------------------------------------------------- bước chính
def _ve(kq_ls, hang_rf, out_dir):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    out_dir.mkdir(parents=True, exist_ok=True)
    fig, axs = plt.subplots(1, len(kq_ls), figsize=(6 * len(kq_ls), 4), squeeze=False)
    for ax, (tap, d) in zip(axs[0], kq_ls.items()):
        for s, x in d.items():
            ax.plot(range(len(BUOC)), [x["iou"][st]["bieu_dien"] for st in BUOC], marker="o", label=f"seed {s} — IoU 0,3")
            ax.plot(range(len(BUOC)), [x["tam"][st]["bieu_dien"] for st in BUOC], marker="x", ls="--", label=f"seed {s} — tâm")
        v = next(iter(d.values()))["vet"]
        ax.axhline(v, color="grey", lw=0.8)
        ax.set_xticks(range(len(BUOC)), ["thô", "gate", "NMS IoMin", "top 7", "U2", "dải cáp", "gộp dài"], rotation=20)
        ax.set_title(f"{tap}: vết thước được biểu diễn qua từng bước (tổng {v} vết)")
        ax.set_ylabel("số vết")
        ax.legend(fontsize=7)
    fig.tight_layout()
    fig.savefig(out_dir / "046a_ls_theo_buoc.png", dpi=110)
    plt.close(fig)
    fig, ax = plt.subplots(figsize=(7, 4))
    nhom = {"bị U2 bỏ · khớp vết": [h["diem"] for h in hang_rf if h["bi_bo"] and h["khop"]],
            "bị U2 bỏ · không khớp": [h["diem"] for h in hang_rf if h["bi_bo"] and not h["khop"]],
            "giữ · khớp vết": [h["diem"] for h in hang_rf if not h["bi_bo"] and h["khop"]],
            "giữ · không khớp": [h["diem"] for h in hang_rf if not h["bi_bo"] and not h["khop"]]}
    ax.hist([v for v in nhom.values()], bins=np.linspace(0, 1, 21), label=[f"{k} (n={len(v)})" for k, v in nhom.items()], stacked=False)
    ax.set_xlabel("điểm RF-DETR")
    ax.set_ylabel("số box (gộp tập × seed)")
    ax.set_title("Box RF vào U2 — phân hoạch loại trừ (bỏ / giữ × khớp / không khớp)")
    ax.legend(fontsize=7)
    fig.tight_layout()
    fig.savefig(out_dir / "046a_diem_rf.png", dpi=110)
    plt.close(fig)


def buoc_truy_vet():
    cf, cf_sha = _cau_hinh()
    kq_ls, a1, hang_rf, fn, chi_tiet = {}, {}, [], [], {}
    dung_a = None
    for tap in ("pilot", "q4"):                          # pilot trước Q4 (E1.CFG)
        if tap == "q4":
            dung_a = _dung_a()                           # box A (pilot) phải dựng trước khi T._va_e1_q4 đổi E1
        anh, refs, bd, no, kq = chay_tap(tap, cf)
        kq_ls[tap] = tong_ls(anh, refs, kq)
        a1[tap] = loi_u2(anh, refs, no, kq)
        h = _diem_rf(anh, refs, no, kq)
        for x in h:
            x["tap"] = tap
        hang_rf += h
        fn += bang_fn(tap, anh, refs, bd, no, kq)
        chi_tiet[tap] = {"anh": len(anh), "video": len({a["video"] for a in anh}), "khong_mask": sum(kq[next(iter(kq))][a["ma"]]["khong_mask"] for a in anh),
                         "soi_nguon": dict(Counter(kq[next(iter(kq))][a["ma"]]["soi_nguon"] for a in anh))}
    f060 = [c for c in a1["q4"] if c["ma"] == "Q10" and c["seed"] == 0]
    tach = Counter(h["ly_do"] for h in hang_rf if h["bi_bo"])
    phan_hoach = Counter((("bo" if h["bi_bo"] else "giu"), ("khop" if h["khop"] else "khong_khop")) for h in hang_rf)
    thuoc_tinh = {"bi_U2_bo": sum(h["bi_bo"] for h in hang_rf), "duoc_giu": sum(not h["bi_bo"] for h in hang_rf), "khop_thuoc": sum(h["khop"] for h in hang_rf),
                  "khong_khop": sum(not h["khop"] for h in hang_rf), "chua_gpt": sum(h["chua_gpt"] for h in hang_rf), "bi_gpt_chua": sum(h["bi_gpt_chua"] for h in hang_rf)}
    c = doi_chieu_c()
    au = nguon_audit(dung_a)
    bang_au = defaultdict(Counter)
    for x in au:
        bang_au[f"{x['nhom']}|{x['nguon']}"][x["nhan"]] += 1
        if x["N01"]:
            bang_au[f"{x['nhom']}|{x['nguon']}"]["N01"] += 1
    fn_loai = Counter((x["tap"], x["seed"], x["loai"], x["pipeline_loss_stage"]) for x in fn)
    so_moi = [c_ for t in a1 for c_ in a1[t] if not (t == "q4" and c_["ma"] == "Q10" and c_["seed"] == 0)]
    tang1 = ("(3) CHƯA TÁI HIỆN ĐƯỢC F060" if not f060 else "(1) ĐÃ BIẾT + CÓ LỖI MỚI" if so_moi else "(2) ĐÃ BIẾT, CHƯA THẤY LỖI MỚI")
    out = {"loai": "ALN-EXP-046 v0.6 — 046A truy vết (QĐ 178 / 182); cấu hình = configs/stage1_nhap.yaml; không ngưỡng mới; dự đoán đã lưu",
           "cau_hinh_sha": cf_sha, "chi_tiet_tap": chi_tiet, "L_s": {t: {s: {k: v for k, v in d.items() if k not in ("iou", "tam")} | {
               ph: {st: {kk: vv for kk, vv in d[ph][st].items() if kk != "ds_mat"} for st in BUOC} for ph in ("iou", "tam")}
               for s, d in x.items()} for t, x in kq_ls.items()},
           "A1_loi_u2": a1, "A1_so_ca": {t: len(v) for t, v in a1.items()}, "F060": f060, "tang1_goi_y": tang1,
           "rf_vao_u2": {"thuoc_tinh_chong_lan": thuoc_tinh, "phan_hoach": {f"{a}|{b}": n for (a, b), n in phan_hoach.items()},
                         "ly_do_bi_bo_4_nhom": dict(tach)},
           "A3_doi_chieu_C": c, "A3_nguon_audit": {k: dict(v) for k, v in sorted(bang_au.items())},
           "A3_kiem": {f"{a}|{b}": n for (a, b), n in Counter((x["nhom"], x["kiem"]) for x in au if x["kiem"]).items()},
           "A4_fn_theo_loai": {"|".join(str(v) for v in k): n for k, n in sorted(fn_loai.items(), key=str)}, "A4_so_fn": len(fn)}
    _w(HERE / "ket_qua_046a.json", out)
    _w(RUNS / "fn_046a.json", fn)
    _w(RUNS / "audit_nguon_046a.json", au)
    _w(RUNS / "ls_chi_tiet_046a.json", kq_ls)
    _ve(kq_ls, hang_rf, FIG)
    print(json.dumps({k: out[k] for k in ("tang1_goi_y", "A1_so_ca", "F060", "rf_vao_u2", "A3_doi_chieu_C", "A3_nguon_audit", "A4_so_fn")}, ensure_ascii=False, indent=1))
    for t, x in kq_ls.items():
        for s, d in x.items():
            print(f"\n{t} seed {s} — {d['vet']} vết / {d['anh']} ảnh")
            for st in BUOC:
                print(f"  {st:9s} IoU0,3 {d['iou'][st]['bieu_dien']:3d} (mất {d['iou'][st]['mat']:2d}, ảnh {d['iou'][st]['anh_mat']}, video {d['iou'][st]['video_mat']})"
                      f" · tâm {d['tam'][st]['bieu_dien']:3d} (mất {d['tam'][st]['mat']:2d})")


# ---------------------------------------------------------------- 046B ma trận NMS × U2 (§2B, QĐ 183 / 184 / 192)
NHANH = {"B0": ("iomin", "iomin"), "B1": ("iou", "iomin"), "B2": ("iomin", "u2r"), "B3": ("iou", "iou"), "B4": ("iomin", "iou")}


def _bootstrap_video(theo_video, B=2000, seed=0):
    """theo_video = {video: (tổng chênh, số ảnh)} → (trung bình chênh / ảnh, KTC 95 % bootstrap theo video)."""
    rng = np.random.default_rng(seed)
    vs = sorted(theo_video)
    tong = np.array([theo_video[v][0] for v in vs], float)
    n = np.array([theo_video[v][1] for v in vs], float)
    if n.sum() == 0:
        return None, [None, None]
    mau = []
    for _ in range(B):
        i = rng.integers(0, len(vs), len(vs))
        mau.append(tong[i].sum() / max(1.0, n[i].sum()))
    return round(float(tong.sum() / n.sum()), 4), [round(float(np.percentile(mau, 2.5)), 4), round(float(np.percentile(mau, 97.5)), 4)]


def _them_audit():
    N7 = _mod("ALN-EXP-047_*/ng.py", "ng047")
    o, _ = N7._o_gan()
    them = defaultdict(lambda: defaultdict(list))
    for x in o:
        if x["tang1"] == "co_vet" and x["tang2"] == "vet_chua_ve" and x["loai"] == "may":
            them[x["bo"]][x["ma"]].append(x["box"])
    return {k: dict(v) for k, v in them.items()}


def buoc_nms_u2():
    cf, cf_sha = _cau_hinh()
    T, gv = _tp()
    rcf = {"gate": cf["rf"]["gate"], "iom": cf["rf"]["iom"], "top_k": cf["rf"]["top_k"]}
    bang = _bang_soi(cf)
    them = _them_audit()
    a046 = _j(HERE / "ket_qua_046a.json")["A1_loi_u2"]
    kq, chi_tiet = {}, {}
    for tap in ("pilot", "q4"):
        anh, refs, bd, G, raw_f, mdir, seeds, no = nap_tap(tap)
        if tap == "pilot":
            ds, ref, crops, _, _ = T.nap_pilot()
        else:
            ds, ref = T.nap_q4()
            crops = {r["ma"]: r["crop_xyxy"] for r in T._r(T.Q4 / "dai_cap" / "dai_cap.json")["anh"]}
        thuoc = {"cu": ref, "cu_audit": thuoc_audit(ref, them.get(tap, {}))}
        masks = {a["ma"]: _mask_gian(mdir / f"{a['ma']}.png", cf["loc_dai_cap_k_px"]) for a in anh}
        khe = {a["ma"]: _khe(a, cf, bang, mdir)[0] for a in anh}
        vid = {a["ma"]: a["video"] for a in anh}
        for s in seeds:
            raw = raw_f(s)
            U = {}
            for ten, (nms, u2) in NHANH.items():
                U[ten] = {}
                for a in anh:
                    m = a["ma"]
                    gp = [{"id": f"G{i}", "box": list(b)} for i, b in enumerate(G.get(m, []))]
                    rf = [{"id": f"R{i}", "box": list(b["box"]), "score": b["score"]} for i, b in enumerate(raw.get(m, []))]
                    U[ten][m] = [tuple(f["final_xywh"]) for f in truy_vet_anh(gp, rf, rcf, mask=masks[m], khe_px=khe[m], nms=nms, u2=u2)["final"]]
            for tt, rf_ in thuoc.items():
                anh_tt = {}
                for ten in NHANH:
                    d = gv.danh_gia(T, ds, rf_, crops, U[ten])
                    per = {a["ma"]: gv.thao_tac(T, [a], rf_, {a["ma"]: U[ten][a["ma"]]}) for a in ds}
                    vet_iou = vet_tam = 0
                    for a in ds:
                        _, rr, _, _ = T.E1._anh_lv(a, rf_, None)
                        b = bieu_dien(U[ten][a["ma"]], [{"id": x["id"], "box": list(x["box"])} for x in rr], no)
                        vet_iou += len(b["iou"])
                        vet_tam += len(b["tam"])
                    anh_tt[ten] = {"tong": {k: d[k] for k in ("P03", "R03", "P05", "R05", "R_tam", "box_anh", "thao_tac_anh", "keo_anh", "xoa_anh", "ve_them_anh")},
                                   "vet_iou": vet_iou, "vet_tam": vet_tam, "per": per}
                so_vet = sum(len(rf_[a["ma"]]["box"]) for a in ds)
                for ten in NHANH:
                    x = anh_tt[ten]
                    dv = defaultdict(lambda: [0.0, 0])
                    for a in ds:
                        m = a["ma"]
                        c = x["per"][m]["thao_tac_anh"] - anh_tt["B0"]["per"][m]["thao_tac_anh"]
                        dv[vid[m]][0] += c
                        dv[vid[m]][1] += 1
                    tb, ktc = _bootstrap_video({k: tuple(v) for k, v in dv.items()})
                    kq.setdefault(tap, {}).setdefault(tt, {}).setdefault(ten, []).append(
                        {"seed": s, **x["tong"], "vet_iou": x["vet_iou"], "vet_tam": x["vet_tam"], "so_vet": so_vet,
                         "chenh_thao_tac_vs_B0": tb, "ktc95_video": ktc})
            # lỗi đã biết 046A (thước cũ): vết mất ở U2 có được biểu diễn lại ở đầu ra mỗi nhánh?
            loi = [c for c in a046.get(tap, []) if c["seed"] == s]
            for ten in NHANH:
                cuu = 0
                for c in loi:
                    a = next(x for x in ds if x["ma"] == c["ma"])
                    _, rr, _, _ = T.E1._anh_lv(a, ref, None)
                    b = bieu_dien(U[ten][c["ma"]], [{"id": x["id"], "box": list(x["box"])} for x in rr], no)
                    cuu += c["vet"] in b[c["phep"]]
                chi_tiet.setdefault(tap, {}).setdefault(ten, []).append({"seed": s, "loi_046a": len(loi), "da_cuu": cuu})
    tom = {}
    for tap, d in kq.items():
        for tt, x in d.items():
            for ten, rows in x.items():
                tom[f"{tap}|{tt}|{ten}"] = {k: round(float(np.mean([r[k] for r in rows])), 4) for k in
                                            ("P03", "R03", "R_tam", "box_anh", "thao_tac_anh", "xoa_anh", "keo_anh", "ve_them_anh", "vet_iou", "vet_tam")} | {
                    "chenh_thao_tac_vs_B0_theo_seed": [r["chenh_thao_tac_vs_B0"] for r in rows], "ktc95_theo_seed": [r["ktc95_video"] for r in rows],
                    "so_vet": rows[0]["so_vet"]}
    out = {"loai": "ALN-EXP-046 §2B 046B — ma trận NMS × U2 trên dự đoán ĐÃ LƯU (RF out-of-fold pilot / p23 Q4 + GPT lượt 0), cấu hình stage1_nhap.yaml;"
                   " thước CŨ (+ bản thêm vết_chua_ve Andy EXP-045) → CHỈ HƯỚNG, chưa kết luận (§2B: kết luận sau ALN-197 / ALN-199)",
           "cau_hinh_sha": cf_sha, "nhanh": NHANH, "trung_binh_seed": tom, "loi_046a_cuu": chi_tiet, "theo_seed": kq}
    _w(HERE / "ket_qua_046b.json", out)
    for k, v in tom.items():
        print(k, {kk: v[kk] for kk in ("P03", "R03", "R_tam", "box_anh", "thao_tac_anh", "xoa_anh", "vet_iou", "vet_tam")}, "Δ", v["chenh_thao_tac_vs_B0_theo_seed"], v["ktc95_theo_seed"])
    print(json.dumps(chi_tiet, ensure_ascii=False))


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--buoc", required=True, choices=("truy_vet", "nms_u2"))
    a = ap.parse_args(argv)
    if a.buoc == "truy_vet":
        buoc_truy_vet()
    else:
        buoc_nms_u2()


if __name__ == "__main__":
    main()
