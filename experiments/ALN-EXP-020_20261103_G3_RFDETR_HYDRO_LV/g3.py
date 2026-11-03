"""ALN-EXP-020 Gate 3 — RF-DETR Hydro 7 lớp (LVL-EXP-010 box_s0) trên 25 ảnh pilot LineVue (README v1.0 APPROVED, QĐ 101).

    python scripts/run_exp.py ALN-EXP-020 -- python experiments/ALN-EXP-020_20261103_G3_RFDETR_HYDRO_LV/g3.py --buoc thu_kho|chay|cham
Ba cấu hình (README §2): R0 khung nguyên · R1 dải xoay 90° ×1 · R2 dải xoay 90° ×0,5 — đặt giữa khung 1920 × 1080 nền xám.
Thước + hàm chấm = E1 (ALN-EXP-019 `nap_lv`, `_anh_lv`, `tim_vung.cham_anh`). Không train, không chọn model (CONS-040 X3).
"""
import argparse
import hashlib
import importlib.util
import json
import sys
from pathlib import Path

import numpy as np
import yaml

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
CFG = yaml.safe_load((HERE / "config.yaml").read_text(encoding="utf-8"))
RUNS = ROOT / "runs" / CFG["exp"]


def _mod(ten, tep):
    sp = importlib.util.spec_from_file_location(ten, tep)
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


E1 = _mod("e1", next((ROOT / "experiments").glob("ALN-EXP-019_*/e1.py")))


def sha_file(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


# ---------------------------------------------------------------- biến đổi hình học (xuôi / ngược)
class BienDoi:
    """Ảnh gốc → ảnh đưa model (khung 1920 × 1080). Dải: cắt crop → xoay 90° ngược chiều kim đồng hồ → nhân tỉ lệ → đặt giữa khung."""

    def __init__(self, crop, ch):
        self.ch = ch
        W, H = CFG["khung"]
        if not ch["cat_dai"]:
            self.crop, self.s, self.off = None, 1.0, (0.0, 0.0)
            return
        x1, y1, x2, y2 = crop
        self.crop, self.s = (x1, y1, x2, y2), ch["ti_le"]
        self.wd = x2 - x1                                   # bề rộng dải (trước xoay)
        hd = y2 - y1
        rw, rh = (hd, self.wd) if ch["xoay"] else (self.wd, hd)   # sau xoay: cáp nằm ngang
        self.kt = (int(round(rw * self.s)), int(round(rh * self.s)))
        self.off = ((W - self.kt[0]) / 2, (H - self.kt[1]) / 2)
        if self.off[0] < 0 or self.off[1] < 0:
            raise SystemExit(f"DỪNG: dải {self.kt} lớn hơn khung {W}×{H}")

    def anh(self, rgb):
        from PIL import Image
        W, H = CFG["khung"]
        if self.crop is None:
            return Image.fromarray(rgb)
        x1, y1, x2, y2 = self.crop
        im = Image.fromarray(np.ascontiguousarray(rgb[y1:y2, x1:x2]))
        if self.ch["xoay"]:
            im = im.transpose(Image.ROTATE_90)
        if self.s != 1:
            im = im.resize(self.kt, Image.LANCZOS)
        nen = Image.new("RGB", (W, H), (CFG["nen_xam"],) * 3)
        nen.paste(im, (int(round(self.off[0])), int(round(self.off[1]))))
        return nen

    def _diem_xuoi(self, x, y):
        x1, y1 = self.crop[0], self.crop[1]
        u, v = x - x1, y - y1
        if self.ch["xoay"]:                                 # PIL ROTATE_90 (ngược kim): (u, v) → (v, wd − u)
            u, v = v, self.wd - u
        return u * self.s + self.off[0], v * self.s + self.off[1]

    def _diem_nguoc(self, X, Y):
        u, v = (X - self.off[0]) / self.s, (Y - self.off[1]) / self.s
        if self.ch["xoay"]:
            u, v = self.wd - v, u
        return u + self.crop[0], v + self.crop[1]

    def _box(self, xywh, f):
        x, y, w, h = xywh
        pts = [f(x, y), f(x + w, y), f(x, y + h), f(x + w, y + h)]
        xs, ys = [p[0] for p in pts], [p[1] for p in pts]
        return (min(xs), min(ys), max(xs) - min(xs), max(ys) - min(ys))

    def xuoi(self, xywh):
        return tuple(xywh) if self.crop is None else self._box(xywh, self._diem_xuoi)

    def nguoc(self, xywh):
        return tuple(xywh) if self.crop is None else self._box(xywh, self._diem_nguoc)


def ngoai_dai(box, crop):
    cx, cy = box[0] + box[2] / 2, box[1] + box[3] / 2
    return not (crop[0] <= cx <= crop[2] and crop[1] <= cy <= crop[3])


# ---------------------------------------------------------------- nạp
def kiem_khoa():
    if sha_file(ROOT / CFG["model"]["ckpt"]) != CFG["model"]["ckpt_sha256"]:
        raise SystemExit("DỪNG: checkpoint lệch sha khoá")
    import importlib.metadata as md
    if md.version("rfdetr") != CFG["model"]["rfdetr"]:
        raise SystemExit(f"DỪNG: rfdetr {md.version('rfdetr')} ≠ {CFG['model']['rfdetr']}")
    E1.kiem_khoa()


def nap():
    ds, ref = E1.nap_lv()
    dc = json.loads((ROOT / CFG["dai_cap"]).read_text(encoding="utf-8"))
    crops = {r["ma"]: r["crop_xyxy"] for r in dc["anh"]}
    return ds, ref, crops


def doc_rgb(a):
    from PIL import Image
    return np.asarray(Image.open(ROOT / E1.CFG["lv"]["anh"] / a["path"]).convert("RGB"))


def nap_model():
    import rfdetr
    m = rfdetr.RFDETR.from_checkpoint(str(ROOT / CFG["model"]["ckpt"]))
    if list(m.class_names) != CFG["model"]["lop"]:
        raise SystemExit(f"DỪNG: class_names {list(m.class_names)} ≠ config")
    return m


def du_doan(m, im, nguong):
    """→ [(xywh trên ảnh đưa model, score, lớp)] sau NMS theo lớp (như LVL-EXP-010)."""
    from autoline import score
    d = m.predict(im, threshold=nguong)
    lop = CFG["model"]["lop"]                       # class_id 0-based vào class_names (rfdetr detr.py); ô ≥ 7 = logit thừa, không lớp
    raw = [((float(x1), float(y1), float(x2 - x1), float(y2 - y1)), float(s), lop[int(c)] if int(c) < len(lop) else f"slot{int(c)}_khong_lop")
           for (x1, y1, x2, y2), s, c in zip(d.xyxy, d.confidence, d.class_id)]
    out = []
    for lop in sorted({r[2] for r in raw}):
        nhom = sorted([r for r in raw if r[2] == lop], key=lambda r: -r[1])
        giu = []
        for r in nhom:
            if all(score.iou(r[0], g[0]) < CFG["nms_iou"] for g in giu):
                giu.append(r)
        out += giu
    return out


# ---------------------------------------------------------------- bước thu_kho
def buoc_thu_kho():
    kiem_khoa()
    ds, ref, crops = nap()
    m = nap_model()
    out = RUNS / "thu_kho"
    out.mkdir(parents=True, exist_ok=True)
    tom = []
    for ma in CFG["thu_kho"]:
        a = next(x for x in ds if x["ma"] == ma)
        rgb = doc_rgb(a)
        for ten, ch in CFG["cau_hinh"].items():
            bd = BienDoi(crops[ma], ch)
            lech = max((max(abs(p - q) for p, q in zip(bd.nguoc(bd.xuoi(b["bbox"])), b["bbox"])) for b in ref[ma]["box"]), default=0.0)
            im = bd.anh(rgb)
            pr = du_doan(m, im, CFG["nguong"])
            _ve_thu_kho(im, [bd.xuoi(b["bbox"]) for b in ref[ma]["box"]], pr, out / f"{ma}_{ten}.jpg")
            tom.append({"ma": ma, "cau_hinh": ten, "lech_xuoi_nguoc_px": round(lech, 4), "so_box_model": len(pr),
                        "so_box_andy": len(ref[ma]["box"]), "kich_thuoc_vao": list(im.size)})
            print(tom[-1], flush=True)
    (out / "thu_kho.json").write_text(json.dumps(tom, ensure_ascii=False, indent=1), encoding="utf-8")
    if any(t["lech_xuoi_nguoc_px"] > 1 for t in tom):
        raise SystemExit("DỪNG: quy ngược lệch > 1 px")


def _ve_thu_kho(im, andy, pr, path):
    from PIL import ImageDraw
    im = im.copy()
    d = ImageDraw.Draw(im)
    for x, y, w, h in andy:
        d.rectangle([x, y, x + w, y + h], outline=(0, 120, 255), width=2)
    for (x, y, w, h), s, lop in pr:
        d.rectangle([x, y, x + w, y + h], outline=(255, 40, 40), width=2)
        d.text((x, max(0, y - 11)), f"{lop[:6]} {s:.2f}", fill=(255, 40, 40))
    im.save(path, quality=90)


# ---------------------------------------------------------------- bước chay
def buoc_chay():
    kiem_khoa()
    ds, ref, crops = nap()
    m = nap_model()
    for ten, ch in CFG["cau_hinh"].items():
        tep = RUNS / f"du_doan_{ten}.jsonl"
        tep.parent.mkdir(parents=True, exist_ok=True)
        with tep.open("w", encoding="utf-8") as f:
            for a in ds:
                bd = BienDoi(crops[a["ma"]], ch)
                pr = du_doan(m, bd.anh(doc_rgb(a)), CFG["nguong_ghi"])
                boxes = [{"xywh": [round(v, 2) for v in bd.nguoc(b)], "score": round(s, 4), "lop": lop} for b, s, lop in pr]
                f.write(json.dumps({"ma": a["ma"], "video": a["video"], "boxes": boxes}, ensure_ascii=False) + "\n")
        print(f"{ten}: xong {len(ds)} ảnh → {tep.name}", flush=True)


# ---------------------------------------------------------------- bước cham
def _doc_du_doan(ten):
    return {r["ma"]: r for r in map(json.loads, (RUNS / f"du_doan_{ten}.jsonl").read_text(encoding="utf-8").splitlines()) if r}


def _cham(ds, ref, crops, preds_theo_anh, c):
    """preds_theo_anh: ma → [(id, xywh, lop|None)]. → kq từng ảnh (E1) + tổng."""
    from autoline import tim_vung as tv
    kq = []
    for a in ds:
        _, refs, bd, _ = E1._anh_lv(a, ref, None)
        pr = preds_theo_anh.get(a["ma"], [])
        k = tv.cham_anh([(i, b) for i, b, _ in pr], refs, bd, c, che_do="a")
        k.update(cum=a["video"], ma=a["ma"], so_ref=len(refs), so_pred=len(pr),
                 tp_ref=[r["id"] for r in refs if r["id"] not in k["fn_id"]],
                 ngoai_dai=sum(ngoai_dai(b, crops[a["ma"]]) for _, b, _ in pr))
        kq.append(k)
    return kq


def _tong(kq, ds, ref, c):
    from autoline import tim_vung as tv
    bs = c["bootstrap"]
    refs_all = [r for a in ds for r in E1._anh_lv(a, ref, None)[1]]
    tp, hit = {i for k in kq for i in k["tp_ref"]}, {i for k in kq for i in k["vet_tim_thay"]}
    lop, co = {}, {"<20": [0, 0, 0], "20-40": [0, 0, 0], ">40": [0, 0, 0]}
    for r in refs_all:
        lop.setdefault(r["lop"], [0, 0, 0])
        g = "<20" if r["canh"] < 20 else "20-40" if r["canh"] <= 40 else ">40"
        for t in (lop[r["lop"]], co[g]):
            t[0] += r["id"] in tp
            t[1] += r["id"] in hit
            t[2] += 1
    so_pred = sum(k["so_pred"] for k in kq)
    return {"iou": tv.tong_hop(kq, "iou"), "iou_ktc": tv.bootstrap(kq, "iou", bs["n"], bs["seed"]),
            "tam": tv.tong_hop(kq, "tam"), "tam_ktc": tv.bootstrap(kq, "tam", bs["n"], bs["seed"]),
            "defect_coverage_tam": len(hit) / len(refs_all), "box": so_pred, "box_moi_anh": so_pred / len(kq),
            "ngoai_dai": sum(k["ngoai_dai"] for k in kq), "ngoai_dai_ti_le": (sum(k["ngoai_dai"] for k in kq) / so_pred) if so_pred else None,
            "theo_lop": {k: {"tp_iou": v[0], "hit_tam": v[1], "n": v[2]} for k, v in sorted(lop.items())},
            "theo_canh_ngan": {k: {"tp_iou": v[0], "hit_tam": v[1], "n": v[2]} for k, v in co.items()},
            "tp_ref": sorted(tp), "hit_ref": sorted(hit),
            "theo_anh": [{"ma": k["ma"], "ref": k["so_ref"], "pred": k["so_pred"], "ngoai_dai": k["ngoai_dai"], **k["iou"]} for k in kq]}


def _gpt(ds, ref, ten_jsonl):
    _, _, rs = E1._du_lieu_lv(ten_jsonl)
    return {a["ma"]: [(i, b, None) for i, b in E1._anh_lv(a, ref, rs.get(f"lv|{a['ma']}|x1|0"))[0]] for a in ds}


def _nham_lop(ds, ref, pr):
    """Ma trận lớp Andy (hàng) × lớp model (cột) trên các cặp IoU ≥ 0,5 (1–1, bỏ lớp khi ghép)."""
    from autoline import score
    M = {}
    for a in ds:
        _, refs, _, _ = E1._anh_lv(a, ref, None)
        p = pr.get(a["ma"], [])
        m = score.match([score.Pred(i, "a", "x", tuple(b)) for i, b, _ in p],
                        [score.GoldBox(r["id"], "a", "x", tuple(r["box"])) for r in refs], iou=0.5, by_class=False)
        lp, lr = {i: l for i, _, l in p}, {r["id"]: r["lop"] for r in refs}
        for pid, gid, _ in m.pairs:
            M.setdefault(lr[gid], {}).setdefault(lp[pid], 0)
            M[lr[gid]][lp[pid]] += 1
    return M


def buoc_cham():
    kiem_khoa()
    ds, ref, crops = nap()
    c = dict(E1.CFG["cham"], fp_nho_px=10, phu_ti_le=0.5)
    out = {"loai": "Gate 3 diagnostic — 25 ảnh đã xem, chỉ mô tả, không chọn model (CONS-040 X3)",
           "ckpt_sha256": CFG["model"]["ckpt_sha256"], "tham_chieu_sha256": E1.CFG["lv"]["tham_chieu_sha256"],
           "nguong": CFG["nguong"], "cau_hinh": {}, "gpt": {}, "duong_nguong": {}}
    preds = {}
    for ten in CFG["cau_hinh"]:
        raw = _doc_du_doan(ten)
        for t in CFG["duong_nguong"]:
            p = {m: [(f"r{n:03d}", tuple(b["xywh"]), b["lop"]) for n, b in enumerate(r["boxes"]) if b["score"] >= t] for m, r in raw.items()}
            h = _tong(_cham(ds, ref, crops, p, c), ds, ref, c)
            out["duong_nguong"].setdefault(ten, []).append({"t": t, "p": h["iou"]["p"], "r": h["iou"]["r"], "r_tam": h["tam"]["r"],
                                                            "box_moi_anh": h["box_moi_anh"], "ngoai_dai_ti_le": h["ngoai_dai_ti_le"]})
            if t == CFG["nguong"]:
                preds[ten] = p
                out["cau_hinh"][ten] = h
                out["cau_hinh"][ten]["nham_lop"] = _nham_lop(ds, ref, p)
    for ten, tep in CFG["gpt"].items():
        p = _gpt(ds, ref, tep)
        preds[f"gpt_{ten}"] = p
        out["gpt"][ten] = _tong(_cham(ds, ref, crops, p, c), ds, ref, c)
    # bổ sung: vết R2 bắt (tâm) mà GPT v2.2 sót
    r2, g = set(out["cau_hinh"][CFG["chinh"]]["hit_ref"]), set(out["gpt"]["v22"]["hit_ref"])
    out["bo_sung_r2_vs_gpt_v22"] = {"chi_r2": sorted(r2 - g), "chi_gpt": sorted(g - r2), "ca_hai": sorted(r2 & g),
                                    "hop": len(r2 | g), "n": sum(len(ref[a["ma"]]["box"]) for a in ds)}
    # mức mô tả (README §2, ghi trước)
    h = out["cau_hinh"][CFG["chinh"]]
    mu = CFG["muc"]
    nd = h["ngoai_dai_ti_le"] if h["ngoai_dai_ti_le"] is not None else 0.0
    if h["tam"]["r"] < mu["khong_tin_hieu"]["r_tam_duoi"] or nd > mu["khong_tin_hieu"]["ngoai_dai_tren"]:
        muc = "KHÔNG TÍN HIỆU"
    elif h["tam"]["r"] >= mu["co_tin_hieu"]["r_tam_toi_thieu_gpt_v22"] and nd <= mu["co_tin_hieu"]["ngoai_dai_toi_da"]:
        muc = "CÓ TÍN HIỆU"
    else:
        muc = "KHÔNG RÕ"
    out["muc"] = muc
    (RUNS / "ket_qua.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    (HERE / "ket_qua.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    (RUNS / "preds_cham.json").write_text(json.dumps({k: {m: [[i, list(b), l] for i, b, l in v] for m, v in p.items()} for k, p in preds.items()},
                                                     ensure_ascii=False), encoding="utf-8")
    for ten, h in list(out["cau_hinh"].items()) + [(f"GPT {k}", v) for k, v in out["gpt"].items()]:
        print(f"{ten:8s} P {h['iou']['p']} R {h['iou']['r']} · R tâm {h['tam']['r']:.3f} · box/ảnh {h['box_moi_anh']:.2f} · "
              f"ngoài dải {h['ngoai_dai']} ({h['ngoai_dai_ti_le']}) · <20 px tâm {h['theo_canh_ngan']['<20']}")
    print("bổ sung R2 vs GPT v2.2:", {k: (len(v) if isinstance(v, list) else v) for k, v in out["bo_sung_r2_vs_gpt_v22"].items()})
    print("MỨC:", muc)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--buoc", required=True, choices=["thu_kho", "chay", "cham"])
    b = ap.parse_args().buoc
    {"thu_kho": buoc_thu_kho, "chay": buoc_chay, "cham": buoc_cham}[b]()
