"""Stage 2 — ĐƯỜNG TRAIN RF-DETR 1 lớp `defect` từ nhãn Stage 1 NGƯỜI XÁC NHẬN (QĐ 382 / 383, Andy Tin #2405). CHUẨN BỊ, KHÔNG TỰ TRAIN.
  python scripts/stage2_train.py kiem                       # ① provenance + ② lọc nhãn + ⑤ chia video + ⑦⑧⑨ kiểm / phân bố → in báo cáo (không ghi)
  python scripts/stage2_train.py chuan_bi --ghi             # + ④ dựng ô COCO 1 lớp + ⑩⑪ MANIFEST (hash · cấu hình · lệnh train) → runs/STAGE2/ds_<hash>/
  python scripts/stage2_train.py train --ds <thư mục> --andy "Tin #NNNN"   # ⑪ CHỈ chạy khi san_sang_train = true VÀ có Tin Andy duyệt (QĐ 382 quy tắc 3)
  python scripts/stage2_train.py du_doan --model <thư mục> --ds <thư mục>  # ⑫ dự đoán tập test (đánh giá độc lập) bằng đúng cách cắt ô của nháp B
  python scripts/stage2_train.py danh_gia --ds <thư mục> [--pred <json>]   # ⑫⑬⑭ P / R / F1 @IoU 0,3 / 0,5 · theo video / cáp · FP / ảnh good · so p23
Quy tắc dữ liệu: chỉ quyết định người (giu · chap_nhan · NGUOI_VE) trong ảnh `du` · lô `duoc_train` · vai trò `train_hieu_chinh`; `danh_gia` = test,
không bao giờ vào train / valid; chia valid THEO VIDEO; box máy chưa chấm / ✗ Sai không thành dương (✗ → ô âm khó). Không sửa dữ liệu gốc.
Mục tiêu detector = "vết thật" (lỗi + chấp nhận) — đúng kiến trúc tìm → đo → luật 3 vùng quyết (QĐ 319 / 380); `--chi-loi` để chỉ lấy lỗi.
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import random
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
S1 = ROOT / "runs/STAGE1"
TICH = S1 / "nhan_tich_luy"
OUT = ROOT / "runs/STAGE2"
KHO = ROOT / "data/raw/linevue"
LC_P = ROOT / "configs/lifecycle.yaml"
DS_P = ROOT / "configs/data_sources.yaml"
NHAP_P = ROOT / "configs/stage1_nhap.yaml"
PRETRAIN = ROOT / "models/pretrain/rf-detr-small.pth"
HAT = "aln-stage2-valid"
CAU_HINH_TRAIN = {"model": "RFDETRSmall", "lop": ["defect"], "epochs": 30, "patience": 5, "batch": 2, "accum": 8, "lr": 1e-4,
                  "seed": 20261183, "ti_le_valid_video": 0.2, "ti_le_o_am": 1.0, "khoi_tao": "coco"}


def _j(p: Path):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def _sha(p: Path) -> str:
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def _A():
    """Cùng hàm cắt ô / NMS / cấu hình ô mà nháp B dùng khi dự đoán (stage1_lo.nhap → EXP-021 a.py)."""
    p = next((ROOT / "experiments").glob("ALN-EXP-021_*/a.py"))
    sp = importlib.util.spec_from_file_location("a021", p)
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


def _lo_nhan(thu_muc: Path = TICH):
    for p in sorted(Path(thu_muc).glob("*.json")):
        if not p.name.startswith(("tong", "coco")):
            yield _j(p)


# ---------------------------------------------------------------- ① provenance
def kiem_provenance(L: dict, s1: Path = S1, ds_p: Path = DS_P) -> list[str]:
    loi, lo = [], L["lo"]
    rv = s1 / f"lo_{lo}" / "review"
    if not any(_sha(p) == L.get("verify_sha256") for p in rv.glob("verify_ket_qua*.json")):
        loi.append(f"{lo}: không thấy tệp chấm có sha {str(L.get('verify_sha256'))[:12]} trong {rv.relative_to(ROOT) if rv.is_relative_to(ROOT) else rv}")
    reg = yaml.safe_load(Path(ds_p).read_text(encoding="utf-8"))
    r = next((x for v in reg.values() if isinstance(v, list) for x in v
              if isinstance(x, dict) and (str(x.get("ma_tap", "")).lower() == f"ca-lv-{lo.lower()}"
                                          or x.get("danh_sach") == f"runs/STAGE1/lo_{lo}/danh_sach.json")), None)   # Tin #2463: X113V1 / V2 chung mã CA-LV-x113 → tra theo danh sách
    if r is None:
        loi.append(f"{lo}: chưa đăng ký registry CA-LV-{lo.lower()}")
    elif L.get("danh_sach_sha256") and r.get("danh_sach_sha256") != L["danh_sach_sha256"]:
        loi.append(f"{lo}: sha danh sách lệch registry")
    return loi


def chon_checkpoint(model_dir: Path) -> Path:
    """LUẬT CỐ ĐỊNH chọn model (Tin #2467) — không chọn theo tập đánh giá: dùng model CUỐI `last.ckpt`.
    Lý do: `checkpoint_best_ema*.pth` của rfdetr kẹt ở epoch 0 khi fine-tune từ p23 (= p23, SC-20261118-24 / 26) trong khi valid mAP
    tăng tới epoch cuối. Không có last.ckpt → checkpoint_best_regular → checkpoint_best_*."""
    d = Path(model_dir)
    for ten in ("last.ckpt", "checkpoint_best_regular.pth"):
        if (d / ten).exists():
            return d / ten
    return next(d.glob("checkpoint_best*.pth"))


# ---------------------------------------------------------------- ② ③ lọc nhãn người xác nhận
def _video_chan(path: str | None) -> bool:
    """Luật mã tập theo VIDEO (autoline.ma_tap, cùng luật leak guard): video CA / VA / RP / LG → ảnh không vào train."""
    if not path:
        return False
    sys.path.insert(0, str(ROOT / "src"))
    from autoline import ma_tap as MT
    return bool(MT.anh_bi_chan(Path(path).stem, [], MT.doc_registry(), {}))


def gom_mau(chi_loi: bool = False, thu_muc: Path = TICH) -> dict:
    """→ {train_hieu_chinh: [ảnh], danh_gia: [ảnh], bo: Counter(lý do)}. Ảnh = ma · path · sha · video · cap · lo · duong[xywh] · am[xywh]."""
    muc = {"loi"} if chi_loi else {"loi", "chap_nhan", "vet_that"}       # vet_that = GT vẽ mù (không tách lỗi / chấp nhận → không dùng ở --chi-loi)
    out, bo = {"train_hieu_chinh": [], "danh_gia": [], "danh_gia_mu": []}, Counter()   # danh_gia_mu = GT vẽ mù (Tin #2409)
    for L in _lo_nhan(thu_muc):
        for a in L["anh"]:
            vai = a.get("vai_tro", "train_hieu_chinh")
            if not a.get("du"):
                bo["anh_chua_cham_du"] += 1
                continue
            if vai == "train_hieu_chinh" and not L.get("duoc_train"):
                bo["lo_chan_train"] += 1
                continue
            if vai == "train_hieu_chinh" and _video_chan(a.get("path")):   # Tin #2463: video mã CA / VA / … bị chặn train theo video (QĐ 359) → loại, không mở chặn
                bo["video_chan_train"] += 1
                continue
            ok = [n for n in a["nhan"] if n["muc"] in muc and (n.get("nguon_qd") or n.get("nguon") in ("NGUOI_VE", "BLIND_HUMAN"))]
            bo["box_khong_phai_quyet_dinh_nguoi"] += sum(1 for n in a["nhan"] if n["muc"] in muc) - len(ok)
            out[vai].append({"ma": a["ma"], "path": a["path"], "sha256": a.get("sha256"), "video": a.get("video"), "cap": a.get("cap"),
                             "thu_muc": a.get("thu_muc"), "lo": L["lo"], "duong": [n["box"] for n in ok],
                             "duong_nguon": [n.get("nguon") or "?" for n in ok],          # RF_DETR = đề xuất p23 được xác nhận (GT phụ thuộc p23)
                             "am": [m["box"] for m in a.get("am", [])],
                             "bo_qua": a.get("bo_qua", [])})              # ⚪ chấp nhận hàng loạt chưa xem (Tin #2406)
    out["bo"] = bo
    return out


# ---------------------------------------------------------------- ⑤ chia theo video
def chia_valid(videos, ti_le: float = 0.2, hat: str = HAT) -> set:
    """Tập video valid (ổn định theo hash, ≥ 1 video khi có ≥ 2 video). Không video nào vừa train vừa valid."""
    vs = sorted(set(videos))
    if len(vs) < 2:
        return set()
    xep = sorted(vs, key=lambda v: hashlib.sha256(f"{hat}:{v}".encode()).hexdigest())
    return set(xep[:max(1, round(len(vs) * ti_le))])


# ---------------------------------------------------------------- ⑦ ⑧ ⑨ kiểm + phân bố
def kiem_mau(anh: list[dict], kho: Path = KHO, kiem_sha: bool = True) -> dict:
    from PIL import Image
    loi, cat_mep = [], []
    for a in anh:
        p = kho / a["path"]
        if not p.exists():
            loi.append(f"{a['ma']}: thiếu ảnh {a['path']}")
            continue
        if kiem_sha and a.get("sha256") and _sha(p) != a["sha256"]:
            loi.append(f"{a['ma']}: sha ảnh lệch")
        W, H = Image.open(p).size
        for b in a["duong"]:
            x, y, w, h = b
            iw, ih = max(0, min(x + w, W) - max(x, 0)), max(0, min(y + h, H) - max(y, 0))
            if w <= 0 or h <= 0 or iw * ih < 0.5 * w * h:              # < 50 % trong ảnh = box hỏng thật
                loi.append(f"{a['ma']}: box lỗi {b} (ảnh {W}×{H})")
            elif x < 0 or y < 0 or x + w > W or y + h > H:
                cat_mep.append(a["ma"])                                  # vượt mép ít (Tin #2407: X141-07 y = −2,6) → cắt theo ô, chỉ cảnh báo
    pb = {k: dict(Counter(a[k] for a in anh)) for k in ("video", "cap", "lo", "thu_muc")}
    box_video = Counter()
    for a in anh:
        box_video[a["video"]] += len(a["duong"])
    canh_bao = []
    tong = sum(box_video.values())
    if tong and max(box_video.values()) / tong > 0.4:
        canh_bao.append(f"một video chiếm {max(box_video.values()) / tong:.0%} box dương")
    if anh and sum(1 for a in anh if a["duong"]) / len(anh) < 0.3:
        canh_bao.append("< 30 % ảnh có vết dương — mất cân bằng âm / dương")
    if cat_mep:
        canh_bao.append(f"{len(cat_mep)} box vượt mép ảnh ít — cắt theo ô khi dựng COCO ({', '.join(sorted(set(cat_mep))[:5])})")
    nguon = Counter(s for a in anh for s in a.get("duong_nguon", []))
    if nguon and nguon.get("RF_DETR", 0) / sum(nguon.values()) > 0.5:
        canh_bao.append(f"GT dương từ đề xuất p23: {nguon['RF_DETR']} / {sum(nguon.values())} — so với p23 trên tập này là VÒNG TRÒN, xem R theo nguồn GT")
    return {"loi": loi, "phan_bo": pb, "box_duong": tong, "box_theo_video": dict(box_video), "canh_bao": canh_bao}


# ---------------------------------------------------------------- ④ dựng ô COCO 1 lớp
def _nguon_do(a: dict, tep: str) -> tuple[Path, str] | None:
    """(tệp đo, khoá ảnh): lô tự chạy nháp (có `tep` riêng + ảnh theo `ma`, vd X141) → chính lô; lô mượn số đo (Y143 / OP0x) → lô nguồn
    `danh_sach.nguon` theo `ma_goc`. Tin #2407: bản trước luôn tra lô nguồn bằng ma_goc → lô tự nháp mất dải cáp + dự đoán p23."""
    d = S1 / f"lo_{a['lo']}"
    ds = _j(d / "danh_sach.json")
    x = next((r for r in ds["anh"] if r["ma"] == a["ma"]), {})
    if x.get("ma_goc"):
        p = S1 / f"lo_{ds.get('nguon')}" / tep
        return (p, x["ma_goc"]) if p.exists() else None
    return (d / tep, a["ma"]) if (d / tep).exists() else None


def _crop_cua(a: dict) -> list | None:
    """Khung dải cáp của ảnh (dai_cap.json) — cùng khung nháp B đã dùng khi dự đoán."""
    nd = _nguon_do(a, "dai_cap/dai_cap.json")
    if nd is None:
        return None
    r = next((r for r in _j(nd[0])["anh"] if r["ma"] == nd[1]), {})
    return r.get("crop_xyxy")


def dung_coco(anh: list[dict], thu_muc: Path, A, crop_cua=_crop_cua, ti_le_am: float = 1.0, seed: int = 0) -> dict:
    """Ô = A.square_tiles(dải cáp) như lúc dự đoán · box giữ khi ≥ 50 % trong ô (A.boxes_in_tile) · ô âm ưu tiên ô có box ✗ Sai (âm khó)."""
    from PIL import Image
    thu_muc.mkdir(parents=True, exist_ok=True)
    coco = {"images": [], "annotations": [], "categories": [{"id": 1, "name": "defect", "supercategory": "none"}]}
    duong, am = [], []
    for a in anh:
        im = Image.open(KHO / a["path"]).convert("RGB")
        crop = crop_cua(a) or [0, 0, *im.size]
        for k, t in enumerate(A.square_tiles(crop, *im.size, A.C["tile"]["size"], A.C["tile"]["overlap"])):
            if A.boxes_in_tile([{"bbox": list(b)} for b in a.get("bo_qua", [])], t, 0.01):
                continue                                                 # ô chạm vùng bỏ qua (⚪ chưa người xem) → không dùng làm dương lẫn âm
            bs = [b["bbox"] for b in A.boxes_in_tile([{"bbox": list(b)} for b in a["duong"]], t, A.C["tile"].get("min_box_frac", 0.5))]
            muc = (a, k, t, bs)
            if bs:
                duong.append(muc)
            else:
                kho_am = bool(A.boxes_in_tile([{"bbox": list(b)} for b in a["am"]], t))
                am.append((kho_am, muc))
    rng = random.Random(seed)
    rng.shuffle(am)
    am.sort(key=lambda z: not z[0])
    chon = duong + [m for _, m in am[:int(round(ti_le_am * len(duong))) if duong else len(am)]]
    for a, k, t, bs in chon:
        ten = f"{a['ma']}__o{k}.jpg"   # Tin #2461: leak_guard đọc ảnh gốc theo `MÃ__…` (trước `_o` → INCONCLUSIVE, chặn train)
        p = thu_muc / ten
        if not p.exists():
            Image.open(KHO / a["path"]).convert("RGB").crop(tuple(int(round(v)) for v in t)).save(p, quality=95)
        iid = len(coco["images"]) + 1
        s = int(round(t[2] - t[0]))
        coco["images"].append({"id": iid, "file_name": ten, "width": s, "height": s, "ma": a["ma"], "video": a["video"]})
        for b in bs:                                                   # boxes_in_tile đã trả toạ độ trong ô (xywh)
            bb = [round(v, 2) for v in b]
            coco["annotations"].append({"id": len(coco["annotations"]) + 1, "image_id": iid, "category_id": 1, "bbox": bb,
                                        "area": round(bb[2] * bb[3], 2), "iscrowd": 0})
    (thu_muc / "_annotations.coco.json").write_text(json.dumps(coco, ensure_ascii=False), encoding="utf-8")
    return {"o": len(coco["images"]), "o_duong": len(duong), "o_am": len(chon) - len(duong), "box": len(coco["annotations"])}


# ---------------------------------------------------------------- ⑫ ⑬ ⑭ đánh giá
def _iou(a, b):
    ax1, ay1, bx1, by1 = a[0] + a[2], a[1] + a[3], b[0] + b[2], b[1] + b[3]
    iw, ih = max(0, min(ax1, bx1) - max(a[0], b[0])), max(0, min(ay1, by1) - max(a[1], b[1]))
    u = a[2] * a[3] + b[2] * b[3] - iw * ih
    return iw * ih / u if u > 0 else 0.0


def ghep(gt: list, pred: list, nguong: float) -> tuple[int, int, int]:
    """Ghép 1–1 tham lam theo IoU giảm dần → (TP, FP, FN). pred = [{box, score}] hoặc [xywh]."""
    pb = [p["box"] if isinstance(p, dict) else p for p in pred]
    cap = sorted(((_iou(g, p), i, j) for i, g in enumerate(gt) for j, p in enumerate(pb)), reverse=True)
    dg, dp, tp = set(), set(), 0
    for v, i, j in cap:
        if v < nguong:
            break
        if i not in dg and j not in dp:
            dg.add(i), dp.add(j)
            tp += 1
    return tp, len(pb) - tp, len(gt) - tp


def danh_gia(test: list[dict], pred: dict, nguong_diem: float = 0.0) -> dict:
    """test = ảnh danh_gia (duong = GT người) · pred = {ma: [{box, score}]}. P / R / F1 @0,3 / 0,5 · theo video / cáp · FP / ảnh good."""
    def f(tp, fp, fn):
        p = tp / (tp + fp) if tp + fp else None
        r = tp / (tp + fn) if tp + fn else None
        return {"tp": tp, "fp": fp, "fn": fn, "P": None if p is None else round(p, 3), "R": None if r is None else round(r, 3),
                "F1": round(2 * p * r / (p + r), 3) if p and r else None}
    out = {"diem_loc": nguong_diem}
    for ng in (0.3, 0.5):
        tong, theo_v, theo_c, fp_good, n_good = [0, 0, 0], defaultdict(lambda: [0, 0, 0]), defaultdict(lambda: [0, 0, 0]), 0, 0
        tp_dl, n_dl = 0, 0
        for a in test:
            pd = [p for p in pred.get(a["ma"], []) if (p.get("score", 1) if isinstance(p, dict) else 1) >= nguong_diem]
            bq = a.get("bo_qua", [])                                     # dự đoán trúng vùng bỏ qua: không TP, không FP
            pd = [p for p in pd if not any(_iou(p["box"] if isinstance(p, dict) else p, b) >= ng for b in bq)]
            k = ghep(a["duong"], pd, ng)
            dl = [b for b, s in zip(a["duong"], a.get("duong_nguon", ["?"] * len(a["duong"]))) if s != "RF_DETR"]
            tp_dl += ghep(dl, pd, ng)[0]                                 # Tin #2407: R trên GT KHÔNG sinh từ đề xuất p23
            n_dl += len(dl)
            for acc in (tong, theo_v[a["video"]], theo_c[a.get("cap") or "?"]):
                for i in range(3):
                    acc[i] += k[i]
            if a.get("thu_muc") == "good":
                n_good += 1
                fp_good += k[1]
        out[f"iou_{ng}"] = {"tong": f(*tong), "theo_video": {v: f(*x) for v, x in theo_v.items()},
                            "theo_cap": {c: f(*x) for c, x in theo_c.items()},
                            "fp_moi_anh_good": round(fp_good / n_good, 2) if n_good else None,
                            "R_gt_khong_tu_p23": {"tp": tp_dl, "n": n_dl, "R": round(tp_dl / n_dl, 3) if n_dl else None}}
    out["n_anh"], out["n_gt"] = len(test), sum(len(a["duong"]) for a in test)
    return out


def pred_nhap_b(test: list[dict]) -> dict:
    """Đường cơ sở VẬN HÀNH: box nháp B (p23 + gate + top 7, đúng thứ người thấy trên trang) từ nhap.json — điểm vận hành, không phải điểm lọc thô."""
    out = {}
    for a in test:
        nd = _nguon_do(a, "nhap.json")
        if nd is not None:
            out[a["ma"]] = [{"box": [x0, y0, x1 - x0, y1 - y0], "score": 1.0} for b in _j(nd[0])["box"] if b["frame"] == nd[1]
                            for x0, y0, x1, y1 in [b["points"]]]
    return out


def pred_p23(test: list[dict]) -> dict:
    """Đường cơ sở p23: dự đoán RF đã lưu của lô nguồn (preds_rf.json, nháp B trước gate) — không chạy GPU."""
    out = {}
    for a in test:
        nd = _nguon_do(a, "preds_rf.json")
        if nd is not None:
            out[a["ma"]] = _j(nd[0])["anh"].get(nd[1], [])
    return out


# ---------------------------------------------------------------- lệnh
def _san_sang() -> dict:
    sp = importlib.util.spec_from_file_location("xl", ROOT / "scripts/stage1_xu_ly_lo.py")
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m.san_sang_train()


def kiem(chi_loi=False, kiem_sha=True) -> dict:
    loi = [e for L in _lo_nhan() for e in kiem_provenance(L)]
    g = gom_mau(chi_loi)
    tr = g["train_hieu_chinh"]
    va = chia_valid([a["video"] for a in tr], CAU_HINH_TRAIN["ti_le_valid_video"])
    tach = {"train": [a for a in tr if a["video"] not in va], "valid": [a for a in tr if a["video"] in va], "test": g["danh_gia"],
            "test_mu": g["danh_gia_mu"]}                                 # Tin #2409: GT vẽ mù — đánh giá riêng
    vt = {k: {a["video"] for a in v} for k, v in tach.items()}
    giao = (vt["train"] & vt["valid"]) | (vt["train"] & vt["test"]) | (vt["valid"] & vt["test"])
    if giao:
        loi.append(f"video giao nhau giữa các tập: {sorted(giao)}")
    ro_mu = {a["ma"] for a in tach["test_mu"]} & {a["ma"] for k in ("train", "valid") for a in tach[k]}
    if ro_mu:
        loi.append(f"ảnh vẽ mù lọt vào train / valid: {sorted(ro_mu)}")
    canh_mu = sorted(vt["test_mu"] & (vt["train"] | vt["valid"]))       # vẽ mù độc lập NHÃN; cùng video với train → không độc lập VIDEO
    km = {k: kiem_mau(v, kiem_sha=kiem_sha) for k, v in tach.items()}
    return {"provenance_loi": loi, "bo": dict(g["bo"]), "n": {k: len(v) for k, v in tach.items()},
            "video": {k: sorted(v) for k, v in vt.items()}, "kiem": km, "san_sang_train": _san_sang(),
            "doc_lap": {"test": "nhãn = xác nhận đề xuất máy (phụ thuộc p23) · video khác train",
                        "test_mu": "nhãn VẼ MÙ (độc lập đề xuất máy)" + (f" · cùng video với train: {canh_mu}" if canh_mu else " · video khác train"),
                        "video_model_da_thay": "p23 đã thấy các video LineVue DEV (model_video_exposed) → chưa phải tổng quát hoá; cần T45"},
            "_tach": tach}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("lenh", choices=["kiem", "chuan_bi", "train", "du_doan", "danh_gia"])
    ap.add_argument("--ghi", action="store_true")
    ap.add_argument("--chi-loi", action="store_true")
    ap.add_argument("--ds")
    ap.add_argument("--model")
    ap.add_argument("--pred")
    ap.add_argument("--andy", help='Tin Andy duyệt train, vd "Tin #2450"')
    ap.add_argument("--thu-luong", action="store_true", help="Andy duyệt train THỬ LUỒNG khi san_sang_train = false (Tin #2461): fine-tune p23, ra model_thu_luong/")
    ap.add_argument("--diem", type=float, default=0.3, help="điểm lọc dự đoán thô khi so p23 / model mới (ghi vào báo cáo)")
    a = ap.parse_args(argv)
    if a.lenh in ("kiem", "chuan_bi"):
        r = kiem(a.chi_loi)
        tach = r.pop("_tach")
        print(json.dumps(r, ensure_ascii=False, indent=1))
        if a.lenh == "chuan_bi" and a.ghi:
            if r["provenance_loi"] or any(k["loi"] for k in r["kiem"].values()):
                print("CÓ LỖI provenance / dữ liệu — không dựng")
                return 1
            if not tach["train"]:
                print("0 ảnh train — chưa có nhãn người xác nhận được train; không dựng")
                return 0
            A = _A()
            h = hashlib.sha256(json.dumps({k: [(x["ma"], x["duong"]) for x in v] for k, v in tach.items()}, sort_keys=True).encode()).hexdigest()[:10]
            d = OUT / f"ds_{h}"
            thong = {k: dung_coco(tach[k], d / k, A, ti_le_am=CAU_HINH_TRAIN["ti_le_o_am"], seed=CAU_HINH_TRAIN["seed"])
                     for k in ("train", "valid") if tach[k]}
            (d / "test_anh.json").write_text(json.dumps(tach["test"], ensure_ascii=False, indent=1), encoding="utf-8")
            (d / "test_mu_anh.json").write_text(json.dumps(tach["test_mu"], ensure_ascii=False, indent=1), encoding="utf-8")
            git = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
            man = {"ds": d.name, "hash_mau": h, "git": git, "cau_hinh": CAU_HINH_TRAIN, "o_tile": _A().C["tile"],
                   "sha_coco": {k: _sha(d / k / "_annotations.coco.json") for k in thong}, "thong_ke": thong, "kiem": r,
                   "lenh_train": f'python scripts/stage2_train.py train --ds {d.relative_to(ROOT).as_posix()} --andy "Tin #…"',
                   "lenh_danh_gia": f"python scripts/stage2_train.py danh_gia --ds {d.relative_to(ROOT).as_posix()} --pred <pred.json>",
                   "gioi_han": ["RF p23 đã thấy các video (model_video_exposed) → so p23 lạc quan cho p23",
                                "GT dương phần lớn = đề xuất p23 được người xác nhận → R của p23 cao do cách dựng nhãn (vòng tròn); dùng R_gt_khong_tu_p23",
                                "tập test = video vai trò danh_gia (QĐ 383), không phải Gold v2 (T45)",
                                "so p23 / model mới: ghi điểm lọc (--diem) + đường cơ sở nháp B vận hành"],
                   "phan_cung": "GPU ≥ 6 GB (RTX 2060: p23 train 15 epoch ≈ 6 phút, VRAM đỉnh 4,6 GB — train_info p23)",
                   "khi_loi": "train dừng giữa chừng → chạy lại cùng lệnh (dataset khoá hash, seed cố định); MANIFEST không đổi thì kết quả tái lập"}
            (d / "MANIFEST.json").write_text(json.dumps(man, ensure_ascii=False, indent=1), encoding="utf-8")
            print("→", d)
        return 0
    if a.lenh == "train":
        ss = _san_sang()
        thu = a.thu_luong and a.andy and a.andy.strip().startswith("Tin #")   # Tin #2461: Andy duyệt train THỬ LUỒNG khi chưa đủ điều kiện
        if thu:
            print(f"TRAIN THỬ LUỒNG (Andy {a.andy}) — san_sang_train = {ss['san_sang']}; model chỉ để kiểm luồng Stage 2, KHÔNG dùng vận hành")
        elif not ss["san_sang"] or not (a.andy and a.andy.strip().startswith("Tin #")):
            print(f"KHÔNG TRAIN — san_sang_train = {ss['san_sang']} (thiếu: {ss['thieu']}) · Andy duyệt: {a.andy or 'chưa'} (QĐ 382 quy tắc 3)")
            return 2
        import rfdetr
        sys.path.insert(0, str(ROOT / "src"))                           # Tin #2461: lần chạy thật đầu — thiếu src trong path
        from autoline import leak_guard as G
        d = ROOT / a.ds
        G.preflight("train", dataset_dir=d)                             # Tin #2461: guard tự tìm d/train · d/valid (trước truyền d/train → không thấy COCO)                   # chặn rò Gold / nhãn khoá trước khi train (test T5i)
        out = d / ("model_thu_luong" if thu else "model")
        c = dict(CAU_HINH_TRAIN, khoi_tao="p23") if thu else CAU_HINH_TRAIN   # thử luồng: fine-tune từ p23 (ít nhãn — khởi tạo coco vô nghĩa)
        w = PRETRAIN if c["khoi_tao"] == "coco" else ROOT / _j(ROOT / yaml.safe_load(NHAP_P.read_text(encoding="utf-8"))["rf"]["model"] / "train_info.json")["last"]
        m = rfdetr.RFDETRSmall(pretrain_weights=str(w))
        m.train(dataset_dir=str(d), output_dir=str(out), epochs=c["epochs"], batch_size=c["batch"], grad_accum_steps=c["accum"], lr=c["lr"],
                num_workers=0, tensorboard=False, seed=c["seed"], early_stopping=True, early_stopping_patience=c["patience"])
        (out / "INFO.json").write_text(json.dumps({"andy": a.andy, "manifest": _sha(d / "MANIFEST.json"), "khoi_tao": str(w), "cau_hinh": c,
                                                   "thu_luong": bool(thu), "san_sang_train": ss}, ensure_ascii=False), encoding="utf-8")
        return 0
    if a.lenh == "du_doan":
        import rfdetr
        from PIL import Image
        A, d = _A(), ROOT / a.ds
        test = _j(d / "test_anh.json") + (_j(d / "test_mu_anh.json") if (d / "test_mu_anh.json").exists() else [])
        m = rfdetr.RFDETRSmall(pretrain_weights=str(chon_checkpoint(ROOT / a.model)))
        out = {}
        for x in test:
            im = Image.open(KHO / x["path"]).convert("RGB")
            got = []
            for t in A.square_tiles(_crop_cua(x) or [0, 0, *im.size], *im.size, A.C["tile"]["size"], A.C["tile"]["overlap"]):
                dd = m.predict(im.crop(tuple(int(round(v)) for v in t)), threshold=A.C["predict"]["min_score"])
                got += [{"box": [float(x1) + t[0], float(y1) + t[1], float(x2 - x1), float(y2 - y1)], "score": float(s)}
                        for (x1, y1, x2, y2), s in zip(dd.xyxy, dd.confidence)]
            out[x["ma"]] = A.nms_keep(got, A.C["predict"]["nms_iou"])
        p = d / f"pred_{Path(a.model).name}.json"
        p.write_text(json.dumps(out), encoding="utf-8")
        print("→", p)
        return 0
    if a.lenh == "danh_gia":
        d = ROOT / a.ds
        test = _j(d / "test_anh.json")
        p_mu = d / "test_mu_anh.json"
        tap = {"test": test, "test_mu": _j(p_mu) if p_mu.exists() else []}       # Tin #2409: báo riêng tập VẼ MÙ
        kq = {}
        for ten, tt in tap.items():
            if not tt:
                continue
            kq[ten] = {"nhap_b_van_hanh": danh_gia(tt, pred_nhap_b(tt)),                # điểm vận hành thật
                       f"p23_tho_diem_{a.diem}": danh_gia(tt, pred_p23(tt), nguong_diem=a.diem)}
            if a.pred:
                kq[ten][f"moi_diem_{a.diem}"] = danh_gia(tt, _j(ROOT / a.pred), nguong_diem=a.diem)
        kq["gioi_han"] = ["p23 đã thấy các video (model_video_exposed) — kể cả tập vẽ mù: độc lập NHÃN, chưa độc lập VIDEO",
                          "test: GT phần lớn = đề xuất p23 được xác nhận → xem R_gt_khong_tu_p23",
                          "không tập nào là Gold v2 (T45) — không phải nghiệm thu"]
        (d / "danh_gia.json").write_text(json.dumps(kq, ensure_ascii=False, indent=1), encoding="utf-8")
        print(json.dumps({t: {k: v["iou_0.5"]["tong"] for k, v in m.items()} for t, m in kq.items() if isinstance(m, dict)}, ensure_ascii=False))
        return 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
