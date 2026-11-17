#!/usr/bin/env python3
"""ALN-FID-009 v0.2 phần A (QĐ 131) — một lô Stage 1 trên CVAT local: nháp máy → người kiểm → đếm thao tác + thời gian.

  python scripts/stage1_lo.py chon --lo L01 --n 10 [--seed 20261105]   # chọn lô ĐO (ngẫu nhiên phân tầng theo lượt quay) + khoá sha
  python scripts/stage1_lo.py nhap --lo L01      # dải cáp (Qwen + SAM 3) → GPT v2.3 1 lượt → RF-DETR Hydro 1 → U2 + top 7 + mask k = 8
  python scripts/stage1_lo.py tao --lo L01       # project + task CVAT, đẩy box nháp (box_id · nguon · tang · loai_bo)
  python scripts/stage1_lo.py khu_hoi --lo L01   # T1: kéo ngay sau khi đẩy, so 100 % — lệch → DỪNG, không giao lô
  python scripts/stage1_lo.py keo --lo L01       # sau khi người kiểm Save: đếm thao tác + nhật ký thời gian + báo cáo lô

Người kiểm (CVAT tiếng Anh): giữ · kéo sửa · đổi nhãn `draft` → lớp · thêm box · đổi nhãn → `uncertain`; KHÔNG xoá box — chọn `reject_reason` (1 / 6).
Loại khỏi lô: ảnh pilot / E2 / E3 / Q4 + cụm khung của chúng · video gold / cách ly (gold_registry) · cụm khoá gold (leak_guard) ·
ảnh gần trùng (dHash ≤ 20). Lô đầu KHÔNG có ảnh gold ẩn (QĐ 131) → N8 INCONCLUSIVE. Ảnh không ra khỏi máy trừ crop gửi GPT (như E1).
Đăng nhập CVAT: biến ALN_CVAT_* (nạp từ biến User nếu tiến trình chưa có). Không in mật khẩu. Hàm thuần: src/autoline/stage1.py.
"""
import argparse
import copy
import hashlib
import importlib.util
import json
import os
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts"))
from autoline import classes as C  # noqa: E402
from autoline import leak_guard as G  # noqa: E402
from autoline import stage1 as S  # noqa: E402

KHO = ROOT / "data" / "raw" / "linevue"
OUT = ROOT / "runs" / "STAGE1"
CAU_HINH = ROOT / "configs" / "stage1_nhap.yaml"
DA_DUNG = (("runs/ALN-044/pilot/danh_sach.json", ("anh",)), ("runs/ALN-135/e2_e3_danh_sach.json", ("e2", "e3")),
           ("runs/ALN-EXP-032/lo_quyet_dinh.json", ("anh",)))
DHASH_MIN = 20
TIEN_TO = "ALN-STAGE1"


def _w(p, o):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(o, ensure_ascii=False, indent=1), encoding="utf-8")


def _r(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def _sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def _lo_dir(lo):
    return OUT / f"lo_{lo}"


def _danh_sach(lo):
    d = _lo_dir(lo)
    p = d / "danh_sach.json"
    if _sha(p) != (d / "danh_sach.sha256").read_text(encoding="utf-8").split()[0]:
        raise SystemExit(f"[stage1] danh sách lô {lo} lệch sha khoá — dừng")
    return _r(p)


# ---------------------------------------------------------------- chọn lô (T3)
def _dhash(p, n=16):
    from PIL import Image
    a = np.asarray(Image.open(p).convert("L").resize((n + 1, n), Image.BILINEAR), dtype=np.int16)
    return (a[:, 1:] > a[:, :-1]).flatten()


def chon(lo, n, seed):
    import yaml
    d = _lo_dir(lo)
    if (d / "danh_sach.json").exists():
        raise SystemExit(f"[stage1] lô {lo} đã có danh sách — dùng mã lô mới")
    reg = yaml.safe_load((ROOT / "configs/gold_registry.yaml").read_text(encoding="utf-8"))
    cam = G.load_registry()["gold"] | {v["video"] for v in reg["quarantined_videos"]}   # QĐ 359: gồm video vai TG / EF (video_ma_tap)
    lock = G.gold_lock(G.load_registry())
    cl = G.lv_clusters(KHO / "manifest_sha256.json")
    man = {Path(t["path"]).stem: t for t in _r(KHO / "manifest_sha256.json")["tep"]}
    dung = {}
    for f, keys in DA_DUNG:
        for k in keys:
            for a in _r(ROOT / f)[k]:
                dung[Path(a["path"]).stem] = a["path"]
    for p in OUT.glob("lo_*/danh_sach.json"):                      # ảnh đã vào lô Stage 1 trước
        for a in _r(p)["anh"]:
            dung[a["stem"]] = a["path"]
    cum_dung = {cl[s]["linevue_cluster_id"] for s in dung if s in cl}
    ung = [{"stem": s, "path": man[s]["path"], "sha256": man[s]["sha256"], "run": r["run"], "frame": r["frame"],
            "cum": r["linevue_cluster_id"], "thu_muc": man[s]["path"].split("/")[0]} for s, r in cl.items()]

    def chan(x):
        if any(v in x["stem"] for v in cam):
            return "video gold / cách ly"
        if x["stem"] in dung:
            return "ảnh đã dùng (pilot / E2 / E3 / Q4 / lô trước)"
        if x["cum"] in cum_dung:
            return "cùng cụm khung ảnh đã dùng"
        return G.gold_hit(lock, x["stem"], sha=x["sha256"])

    H = np.stack([_dhash(KHO / p) for p in dung.values()])
    gan = {}
    while True:
        lo_ = S.chon_lo(ung, n, seed, lambda x: gan.get(x["stem"]) or chan(x))
        moi = {}
        for x in lo_["anh"]:
            h = int((H != _dhash(KHO / x["path"])).sum(1).min())
            x["hamming_min_toi_anh_da_dung"] = h
            if h <= DHASH_MIN:
                moi[x["stem"]] = f"gần trùng ảnh đã dùng (dHash {h})"
        if not moi:
            break
        gan |= moi
    for x in lo_["anh"]:
        if _sha(KHO / x["path"]) != x["sha256"]:
            raise SystemExit(f"[stage1] sha ảnh lệch {x['path']}")
    anh = sorted(lo_["anh"], key=lambda x: (x["run"], x["frame"]))
    for i, x in enumerate(anh):
        x["ma"] = f"{lo}-{i + 1:02d}"
    out = {"loai": "ALN-FID-009 phần A — lô ĐO Stage 1 (ngẫu nhiên phân tầng theo lượt quay, QĐ 131); không có ảnh gold ẩn",
           "lo": lo, "seed": seed, "n": len(anh), "theo_luot": lo_["theo_luot"], "so_ung_vien": len(ung),
           "so_bi_loai": len(lo_["bi_loai"]), "theo_thu_muc": {t: sum(x["thu_muc"] == t for x in anh) for t in ("anomaly", "good")}, "anh": anh}
    _w(d / "danh_sach.json", out)
    (d / "danh_sach.sha256").write_text(f"{_sha(d / 'danh_sach.json')}  danh_sach.json\n", encoding="utf-8")
    print(f"[stage1] lô {lo}: {len(anh)} ảnh · {len(lo_['theo_luot'])} lượt quay · bị loại {len(lo_['bi_loai'])} / {len(ung)} · "
          f"{out['theo_thu_muc']} · sha {_sha(d / 'danh_sach.json')[:12]}")


# ---------------------------------------------------------------- nháp máy (cấu hình khoá tạm)
def _s0():
    sp = importlib.util.spec_from_file_location("s0", next((ROOT / "experiments").glob("ALN-EXP-027_*/s0.py")))
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


def _va_e1(S0, d, ds, ref, gold_tg=False):
    f_ds, f_ref = d / "e1_ds.json", d / "e1_ref.json"
    _w(f_ds, {"anh": ds})
    _w(f_ref, {"anh": ref})
    c = copy.deepcopy(S0.E1_CFG)
    c["lv"].update(danh_sach=str(f_ds.relative_to(ROOT)), danh_sach_sha256=_sha(f_ds), tham_chieu=str(f_ref.relative_to(ROOT)),
                   tham_chieu_sha256=_sha(f_ref), so_anh=len(ds), so_box=0, so_bat_dinh=0, cho_phep_gold_tg=gold_tg)
    S0.E1.CFG, S0.E1.RUNS = c, d
    S0.E1.kiem_khoa = lambda: None                                   # sha danh sách lô đã kiểm ở _danh_sach()


def _bang_soi(cf):
    """QĐ 164: bảng bề rộng sợi theo video (EXP-044, khoá sha). Cấu hình cũ không có `gop_vet_dai` → None (không gộp)."""
    g = cf.get("gop_vet_dai")
    if not g or g.get("bat", True) is False:                        # QĐ 311: gop_vet_dai.bat false → không gộp
        return None
    f = ROOT / g["bang_soi"]
    if hashlib.sha256(f.read_bytes()).hexdigest() != g["bang_soi_sha256"]:
        raise SystemExit("DỪNG: bảng sợi lệch sha khoá (QĐ 164)")
    return {k: v["soi_px"] for k, v in _r(f)["video"].items()}


def _gop_vet_dai(giu, a, d, cf, bang_soi, nhat_ky):
    """QĐ 164 — gộp box nháp cùng trục, khe dọc trục cáp ≤ khe_soi × sợi (sợi: bảng video → đo ảnh → loại cáp)."""
    from PIL import Image
    from autoline import be_rong_soi as BR
    if bang_soi is None or len(giu) < 2:
        return giu
    g = cf["gop_vet_dai"]
    xam = np.asarray(Image.open(KHO / a["path"]).convert("L"), dtype=np.float32)
    mk = np.asarray(Image.open(d / "dai_cap" / "mask" / f"{a['ma']}.png")) > 0
    soi, nguon = BR.soi_cho_anh(xam, mk, BR.khoa_video(a["path"]), bang_soi, g["loai_cap"])
    nhat_ky[a["ma"]] = {"soi_px": soi, "nguon": nguon}
    if soi is None:
        return giu
    gop = BR.gop_vet_dai([b["points"] for b in giu], g["khe_soi"] * soi)
    out = []
    for p in gop:
        con = [b for b in giu if b["points"][0] >= p[0] - 1e-6 and b["points"][1] >= p[1] - 1e-6 and b["points"][2] <= p[2] + 1e-6 and b["points"][3] <= p[3] + 1e-6]
        nguon_b = "gpt_v23" if any(b["nguon"] == "gpt_v23" for b in con) else "hydro1"
        out.append({"points": list(p), "nguon": nguon_b, "tang": ""})
    return out


def _tam_trong_mask(b, mk):
    """Tâm box xywh nằm trong mask dải cáp (đã giãn) — như lọc box nháp trong nhap()."""
    y, x = int(round(b[1] + b[3] / 2)), int(round(b[0] + b[2] / 2))
    return 0 <= y < mk.shape[0] and 0 <= x < mk.shape[1] and bool(mk[y, x])


def _iou(a, b):
    """IoU 2 box xywh (như EXP-046 g._iou — chuỗi Hạng 1 đã đo ở EXP-092)."""
    ix = max(0.0, min(a[0] + a[2], b[0] + b[2]) - max(a[0], b[0]))
    iy = max(0.0, min(a[1] + a[3], b[1] + b[3]) - max(a[1], b[1]))
    u = a[2] * a[3] + b[2] * b[3] - ix * iy
    return ix * iy / u if u > 0 else 0.0


def lay_nhap_iou(v, gate=None, nguong=0.5, top_k=None):
    """QĐ 268 (Hạng 1 / B3): như EXP-027 s0.lay_nhap nhưng NMS bằng IoU (box nhỏ ôm vết nằm trong box to ≠ trùng)."""
    v = sorted(v, key=lambda b: -b["score"])
    if gate is not None and (not v or v[0]["score"] < gate):
        return []
    keep = []
    for b in v:
        if all(_iou(b["box"], k["box"]) < nguong for k in keep):
            keep.append(b)
    return [tuple(b["box"]) for b in (keep[:top_k] if top_k else keep)]


def ngoai_top_k_iou(v, gate=None, nguong=0.5, top_k=None):
    """QĐ 311: box SAU NMS IoU nằm ngoài top-k (cùng thứ tự lay_nhap_iou) → [{box, score, hang}] — tầng "xem thêm", không xoá.
    hang = thứ hạng 1-based sau NMS (box top-k có hạng 1…k). gate (nếu còn dùng) bỏ trắng ảnh → không có box nào."""
    v = sorted(v, key=lambda b: -b["score"])
    if gate is not None and (not v or v[0]["score"] < gate):
        return []
    keep = []
    for b in v:
        if all(_iou(b["box"], k["box"]) < nguong for k in keep):
            keep.append(b)
    if not top_k:
        return []
    return [{"box": tuple(b["box"]), "score": b["score"], "hang": i + 1} for i, b in enumerate(keep) if i >= top_k]


def gop_u2_iou(g, r, nguong=0.5):
    """QĐ 268 (Hạng 1 / B3): như EXP-027 s0.gop_u2 (G ∪ R, GPT ưu tiên) nhưng bỏ trùng bằng IoU ≥ nguong thay IoMin."""
    out = {}
    for m in g:
        bx = sorted([(b, 2.0) for b in g[m]] + [(b, 1.0 - i * 1e-3) for i, b in enumerate(r.get(m, []))], key=lambda x: -x[1])
        keep = []
        for b in bx:
            if all(_iou(b[0], k[0]) < nguong for k in keep):
                keep.append(b)
        out[m] = [b[0] for b in keep]
    return out


def nhap(lo, khong_gpt=False):
    """khong_gpt=True: bỏ bước GPT (0 USD, QĐ 201) — nháp chỉ RF-DETR + mask dải cáp + gộp vết dài (cấu hình C1-như EXP-062).
    QĐ 268: cấu hình `gpt.bat: false` cũng tắt GPT; `rf.nms` / `gop.luat` = iou → Hạng 1 (B3 chỉ RF, EXP-092 h_c_chi_RF)."""
    from PIL import Image
    cf, cf_sha = S.doc_cau_hinh(CAU_HINH)
    khong_gpt = khong_gpt or cf["gpt"].get("bat", True) is False
    nms_iou = cf["rf"].get("nms", "iomin") == "iou"
    u2_iou = cf["gop"]["luat"] == "u2_iou"
    d = _lo_dir(lo)
    lo_ = _danh_sach(lo)
    S0 = _s0()
    E1, A = S0.E1, S0.A
    ds = [{"ma": a["ma"], "path": a["path"], "sha256": a["sha256"], "video": a["run"]} for a in lo_["anh"]]
    ref = {a["ma"]: {"box": [], "bat_dinh": []} for a in ds}           # ảnh mới, không có nhãn
    # QĐ 370: lô Gold TG chỉ suy luận nháp B (không train / không chỉnh) — chỉ ảnh video _14, cờ khong_train bắt buộc
    gold_tg = lo_.get("vai_tro") == "GOLD_TG" and lo_.get("khong_train") is True and all("_14" in a["video"] for a in ds)
    if lo_.get("vai_tro") == "GOLD_TG" and not gold_tg:
        raise SystemExit(f"[stage1] lô {lo} GOLD_TG phải khong_train + chỉ ảnh _14 — dừng")
    _va_e1(S0, d, ds, ref, gold_tg=gold_tg)
    if not (d / "dai_cap" / "dai_cap.json").exists():
        S0._va_qwen()
        E1.buoc_dai_cap()
    dc = {r["ma"]: r for r in _r(d / "dai_cap" / "dai_cap.json")["anh"]}
    co_crop = [a for a in ds if dc[a["ma"]].get("crop_xyxy")]
    crops = {a["ma"]: dc[a["ma"]]["crop_xyxy"] for a in co_crop}
    if khong_gpt:
        usd = truoc = 0.0
        loi_gpt = []
        Gx = {a["ma"]: [] for a in co_crop}
    else:
        # GPT v2.3 × 1, 1 lượt — trần theo cấu hình
        k = S0.E1_CFG["kham_pha"][cf["gpt"]["prompt"]]
        goi = E1.Goi(d / "goi_gpt_v23.jsonl", k["prompt"], k["sha256"])
        truoc = goi.usd()
        E1.CFG["chi_phi"]["tran_usd"] = truoc + cf["gpt"]["tran_usd_lo"]
        E1.chay_song_song(goi, E1._viec_lv(co_crop, crops, [cf["gpt"]["zoom"]], cf["gpt"]["luot"]))
        usd = goi.usd()
        rs = {}
        for x in (d / "goi_gpt_v23.jsonl").read_text(encoding="utf-8").splitlines():
            if x.strip():
                r = json.loads(x)
                if r["key"] not in rs or not r.get("error"):
                    rs[r["key"]] = r
        loi_gpt = sorted(a["ma"] for a in co_crop if rs.get(f"lv|{a['ma']}|x1|0", {}).get("error") or f"lv|{a['ma']}|x1|0" not in rs)
        Gx = {a["ma"]: [tuple(b) for _, b in E1._anh_lv(a, ref, rs.get(f"lv|{a['ma']}|x1|0"))[0]] for a in co_crop}
    # RF-DETR Hydro 1 (seed 0) theo ô trên crop dải cáp
    p_rf = d / "preds_rf.json"
    if not p_rf.exists():
        import rfdetr
        info = _r(ROOT / cf["rf"]["model"] / "train_info.json")
        m = rfdetr.RFDETRSmall(pretrain_weights=str(ROOT / info["last"]))
        raw = {}
        t0 = time.time()
        for a in co_crop:
            im = Image.open(KHO / a["path"]).convert("RGB")
            got = []
            for t in A.square_tiles(crops[a["ma"]], *im.size, A.C["tile"]["size"], A.C["tile"]["overlap"]):
                dd = m.predict(im.crop(tuple(int(round(v)) for v in t)), threshold=A.C["predict"]["min_score"])
                for (x1, y1, x2, y2), sc in zip(dd.xyxy, dd.confidence):
                    got.append({"box": [float(x1) + t[0], float(y1) + t[1], float(x2 - x1), float(y2 - y1)], "score": float(sc)})
            raw[a["ma"]] = A.nms_keep(got, A.C["predict"]["nms_iou"])
        _w(p_rf, {"model": cf["rf"]["model"], "gpu_giay": round(time.time() - t0, 1), "anh": raw})
    rf = _r(p_rf)
    if nms_iou:
        Rx = {m: lay_nhap_iou(v, gate=cf["rf"]["gate"], nguong=cf["rf"]["iom"], top_k=cf["rf"]["top_k"]) for m, v in rf["anh"].items()}
    else:
        Rx = {m: S0.lay_nhap(v, gate=cf["rf"]["gate"], iom=cf["rf"]["iom"], top_k=cf["rf"]["top_k"]) for m, v in rf["anh"].items()}
    U = gop_u2_iou(Gx, Rx) if u2_iou else S0.gop_u2(Gx, Rx)
    luu_ngoai = bool(cf["rf"].get("luu_ngoai_top_k")) and nms_iou
    Nx = {m: ngoai_top_k_iou(v, gate=cf["rf"]["gate"], nguong=cf["rf"]["iom"], top_k=cf["rf"]["top_k"]) for m, v in rf["anh"].items()} if luu_ngoai else {}
    diem_thap = {}
    preds, k_px = {}, cf["loc_dai_cap_k_px"]
    bang_soi, nhat_ky_soi = _bang_soi(cf), {}
    import cv2
    for a in ds:
        mma = a["ma"]
        if mma not in crops:
            preds[mma] = []
            continue
        mk = np.asarray(Image.open(d / "dai_cap" / "mask" / f"{mma}.png")) > 0
        mk = cv2.dilate(mk.astype(np.uint8), np.ones((2 * k_px + 1, 2 * k_px + 1), np.uint8)) > 0
        giu = []
        for b in U[mma]:
            y, x = int(round(b[1] + b[3] / 2)), int(round(b[0] + b[2] / 2))
            if 0 <= y < mk.shape[0] and 0 <= x < mk.shape[1] and mk[y, x]:
                giu.append({"points": [b[0], b[1], b[0] + b[2], b[1] + b[3]], "nguon": "gpt_v23" if b in Gx[mma] else "hydro1",
                            "tang": ""})
        preds[mma] = _gop_vet_dai(giu, a, d, cf, bang_soi, nhat_ky_soi)
        if luu_ngoai:                                                # QĐ 311: box ngoài top-k, trong dải cáp — lưu, không xoá
            diem_thap[mma] = [{"points": [b["box"][0], b["box"][1], b["box"][0] + b["box"][2], b["box"][1] + b["box"][3]],
                               "score": b["score"], "hang": b["hang"], "nguon": "hydro1"}
                              for b in Nx.get(mma, []) if _tam_trong_mask(b["box"], mk)]
    bx = S.gan_nhap(preds, cf_sha, lo)
    out = {"loai": "ALN-FID-009 phần A — nháp máy (cấu hình khoá tạm QĐ 131; gộp vết dài QĐ 164)" + (" — CHỈ RF, không GPT" if khong_gpt else "")
           + (" — Hạng 1 / B3 lọc trùng IoU (QĐ 268)" if nms_iou or u2_iou else ""),
           "khong_gpt": khong_gpt, "nms": "iou" if nms_iou else "iomin", "u2": "iou" if u2_iou else "iomin", "soi_theo_anh": nhat_ky_soi, "lo": lo, "cau_hinh": str(CAU_HINH.relative_to(ROOT)),
           "cau_hinh_sha": cf_sha, "usd_gpt_lo": round(usd - truoc, 4), "gpu_giay_rf": rf["gpu_giay"], "anh_khong_crop": sorted(set(a["ma"] for a in ds) - set(crops)),
           "anh_loi_gpt": loi_gpt, "so_box": len(bx), "theo_nguon": {n: sum(b["nguon"] == n for b in bx) for n in ("gpt_v23", "hydro1")}, "box": bx,
           "box_diem_thap": diem_thap, "so_box_diem_thap": sum(len(v) for v in diem_thap.values()),
           "ghi_chu_diem_thap": "QĐ 311: box ngoài top-k sau NMS IoU + dải cáp — tầng 'xem thêm', không đẩy CVAT, không xoá"}
    _w(d / "nhap.json", out)
    print(f"[stage1] nháp lô {lo}: {len(bx)} box ({out['theo_nguon']}) · GPT {out['usd_gpt_lo']} USD · lỗi GPT {loi_gpt or 'không'} · "
          f"không crop {out['anh_khong_crop'] or 'không'}")


# ---------------------------------------------------------------- CVAT
def _client():
    from cvat_sdk import make_client
    for k in ("ALN_CVAT_HOST", "ALN_CVAT_USER", "ALN_CVAT_PASS", "ALN_CVAT_ORG"):
        if not os.environ.get(k) and sys.platform == "win32":
            import winreg
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment") as h:
                try:
                    os.environ[k] = winreg.QueryValueEx(h, k)[0]
                except FileNotFoundError:
                    pass
    miss = [k for k in ("ALN_CVAT_HOST", "ALN_CVAT_USER", "ALN_CVAT_PASS", "ALN_CVAT_ORG") if not os.environ.get(k)]
    if miss:
        raise SystemExit(f"[stage1] thiếu biến môi trường {miss}")
    cl = make_client(os.environ["ALN_CVAT_HOST"], credentials=(os.environ["ALN_CVAT_USER"], os.environ["ALN_CVAT_PASS"]))
    cl.organization_slug = os.environ["ALN_CVAT_ORG"].upper()   # biến User ghi "autoline", slug CVAT là "AUTOLINE" (phiên 20)
    return cl


def _lop(tax):
    return [c["name"] for c in sorted(tax["classes"], key=lambda c: c["class_id"])]


def _keo_box(cl, st, anh):
    from cvat_sdk.core.proxies.tasks import Task  # noqa: F401
    p, t = cl.projects.retrieve(st["project_id"]), cl.tasks.retrieve(st["task_id"])
    labels = [x.to_dict() for x in p.get_labels()]
    frames = [Path(f.name).name for f in t.get_frames_info()]
    ma_cua = {Path(a["path"]).name: a["ma"] for a in anh}
    ten = [ma_cua[f] for f in frames]
    ann = t.get_annotations()
    return [S.tu_cvat(s.to_dict(), labels, ten) for s in ann.shapes if s.to_dict()["type"] == "rectangle"], t


def tao(lo):
    from cvat_sdk.api_client import models
    d = _lo_dir(lo)
    st = d / "cvat.json"
    if st.exists():
        raise SystemExit(f"[stage1] lô {lo} đã có task CVAT ({st}) — chạy `khu_hoi` / `keo`")
    lo_, nh, tax = _danh_sach(lo), _r(d / "nhap.json"), C.load()
    if _sha(CAU_HINH) != nh["cau_hinh_sha"]:
        raise SystemExit("[stage1] cấu hình khoá đổi sau khi chạy nháp — chạy lại nháp với mã lô mới (T6)")
    if nh["box"]:
        S.kiem_mot_cau_hinh(nh["box"])
    anh = lo_["anh"]
    with _client() as cl:
        v = C.version_info(tax)
        p = cl.projects.create({"name": f"{TIEN_TO} batch {lo} | config {nh['cau_hinh_sha'][:12]} | tax {v['taxonomy_version']}",
                                "labels": S.labels_stage1(_lop(tax))})
        t = cl.tasks.create_from_data(spec={"name": f"{TIEN_TO} batch {lo} - {len(anh)} images, machine drafts (no class) - review / fix; to reject a box set reject_reason (do not delete)",
                                            "project_id": p.id},
                                      resources=[str(KHO / a["path"]) for a in anh], data_params={"sorting_method": "predefined", "image_quality": 100})
        labels = [x.to_dict() for x in p.get_labels()]
        frames = {}
        ma_cua = {Path(a["path"]).name: a["ma"] for a in anh}
        for i, f in enumerate(t.get_frames_info()):
            frames[ma_cua[Path(f.name).name]] = i
        shapes = []
        for b in nh["box"]:
            s = S.sang_cvat(b, labels, frames)
            shapes.append(models.LabeledShapeRequest(type="rectangle", label_id=s["label_id"], frame=s["frame"], points=s["points"],
                                                     rotation=s["rotation"], occluded=False, z_order=0, source="auto",
                                                     attributes=[models.AttributeValRequest(**a) for a in s["attributes"]]))
        t.set_annotations(models.LabeledDataRequest(shapes=shapes))
        jobs = [j.id for j in t.get_jobs()]
        _w(st, {"project_id": p.id, "task_id": t.id, "jobs": jobs, "tao_luc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                "so_box_day": len(shapes), "cau_hinh_sha": nh["cau_hinh_sha"]})
        print(f"[stage1] lô {lo}: project {p.id} · task {t.id} · job {jobs} · {len(shapes)} box nháp — chạy `khu_hoi` TRƯỚC khi giao")


def khu_hoi(lo):
    d = _lo_dir(lo)
    st, nh, anh = _r(d / "cvat.json"), _r(d / "nhap.json"), _danh_sach(lo)["anh"]
    with _client() as cl:
        keo, _ = _keo_box(cl, st, anh)
    loi = S.kiem_khu_hoi(nh["box"], keo)
    _w(d / "khu_hoi.json", {"T1": "DAT" if not loi else "KHONG_DAT", "so_box_goc": len(nh["box"]), "so_box_keo": len(keo), "loi": loi,
                            "luc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())})
    print(f"[stage1] khứ hồi lô {lo}: {'ĐẠT' if not loi else 'KHÔNG ĐẠT — DỪNG, không giao lô'} · {len(nh['box'])} → {len(keo)} box"
          + "".join(f"\n  - {x}" for x in loi[:20]))
    return 0 if not loi else 1


def _su_kien(cl, st):
    """Sự kiện CVAT (/api/events, cần thành phần analytics) → [{ts, frame}]; không lấy được → None (ghi rõ, không đoán)."""
    try:
        api = cl.api_client.events_api
        q = {"job_id": st["jobs"][0], "_parse_response": False, "_request_timeout": (5, 60)}   # tổ chức lấy từ client
        _, r = api.list(**q)
        qid = json.loads(r.data or b"{}").get("query_id") if r.status == 202 else None
        for _ in range(60):                                         # CVAT 2.x: 202 (đang dựng) → 201 (xong) → action=download → 200 CSV
            if r.status != 202:
                break
            time.sleep(2)
            _, r = api.list(**q, query_id=qid)
        if r.status == 201:
            _, r = api.list(**q, query_id=qid, action="download")
        if r.status != 200:
            return None, f"/api/events trả {r.status}"
        txt = r.data.decode("utf-8")
        (_lo_dir(st["lo"]) / "su_kien.csv").write_text(txt, encoding="utf-8")   # bản gốc để đối chiếu (runs/, ngoài git)
        return S.su_kien_tu_csv(txt), None
    except Exception as e:                                          # noqa: BLE001 — báo nguyên nhân, không giấu
        return None, f"lỗi đọc /api/events: {type(e).__name__}: {str(e)[:200]}"


def keo(lo):
    d = _lo_dir(lo)
    st, nh, lo_ = _r(d / "cvat.json"), _r(d / "nhap.json"), _danh_sach(lo)
    anh = lo_["anh"]
    if _r(d / "khu_hoi.json")["T1"] != "DAT":
        raise SystemExit("[stage1] khứ hồi chưa ĐẠT — không đếm")
    with _client() as cl:
        cuoi, t = _keo_box(cl, st, anh)
        sk, ly_do = _su_kien(cl, st | {"lo": lo})
        ev = None if sk is None or not sk["su_kien"] else sk["su_kien"]
        if sk is not None and ev is None:
            ly_do = "CSV sự kiện không có sự kiện người dùng (xem su_kien.csv)"
        jobs = [j.to_dict() if hasattr(j, "to_dict") else j for j in t.get_jobs()]
    tt = S.dem_thao_tac(nh["box"], cuoi)
    frames = [a["ma"] for a in anh]
    if ev is None:
        tg = {"theo_anh": {}, "active_s": 0, "idle_s": 0, "status": "INCONCLUSIVE", "ly_do": ly_do}
    else:
        tg = S.nhat_ky([{"ts": e["ts"], "frame": frames[e["frame"]]} for e in ev if 0 <= e["frame"] < len(frames)])
        wt = sk["working_time_s"]                                   # T5: active (luật idle 120 s) vs tổng working_time CVAT, ±10 %
        tg |= {"working_time_cvat_s": wt, "T5_lech": None if not wt else tg["active_s"] / wt - 1,
               "T5": None if not wt else ("DAT" if abs(tg["active_s"] / wt - 1) <= 0.10 else "KHONG_DAT"),
               "phut_dong_ho": (ev[-1]["ts"] - ev[0]["ts"]) / 60}
    bc = S.bao_cao_lo(tt, tg, frames)
    bc |= {"lo": lo, "task_id": st["task_id"], "cau_hinh_sha": nh["cau_hinh_sha"], "usd_gpt_lo": nh["usd_gpt_lo"],
           "thoi_gian": {k: v for k, v in tg.items() if k != "theo_anh"}, "dem": tt["dem"], "vi_pham": tt["vi_pham"], "con_thieu": tt["con_thieu"],
           "jobs": [{k: j.get(k) for k in ("id", "state", "stage", "updated_date")} for j in jobs if isinstance(j, dict)]}
    for k in ("mau_am", "vet_sot", "mau_kho_lop", "nhan_da_kiem"):
        _w(d / f"{k}.json", tt[k])
    _w(d / "thao_tac.json", {"dem": tt["dem"], "theo_anh": tt["theo_anh"]})
    _w(d / "thoi_gian.json", tg)
    _w(d / "bao_cao.json", bc)
    n7 = bc["n7"]
    print(f"[stage1] lô {lo}: chấp nhận nguyên {n7['ty_le_chap_nhan_nguyen']:.0%} · thao tác {tt['dem']} · phút active / ảnh "
          f"{n7['phut_active_anh']:.2f} ({tg.get('status', 'đo từ sự kiện CVAT')}) · vi phạm xoá {len(tt['vi_pham'])} · còn thiếu {len(tt['con_thieu'])}")


def khoa(lo):
    """Nhãn đã kiểm → tệp nhãn KHOÁ định dạng chung (như e3 / q4: {anh: {ma: {box: [{lop, bbox, rotation?, obb?}], bat_dinh}}}) + sha.
    Box xoay: bbox = AABB bao box đã xoay + obb 4 đỉnh (cùng hàm cvat_t11._hinh, CA-024). Đăng ký ở configs/data_sources.yaml (người làm)."""
    import cvat_t11 as T
    d = _lo_dir(lo)
    anh = _danh_sach(lo)["anh"]
    nk = _r(d / "nhan_da_kiem.json")
    if not (d / "bao_cao.json").exists():
        raise SystemExit("[stage1] chưa `keo` — chưa có nhãn đã kiểm")
    out = {a["ma"]: {"box": [], "bat_dinh": []} for a in anh}
    for b in nk:
        x1, y1, x2, y2 = b["points"]
        bbox, xoay = T._hinh({"points": [x1, y1, x2, y2], "rotation": b.get("rotation", 0.0)})
        out[b["frame"]]["box"].append({"lop": b["lop"], "bbox": bbox, **xoay, "box_id": b.get("box_id") or None})
    p = d / f"nhan_khoa_{lo}.json"
    _w(p, {"loai": f"ALN-FID-009 Stage 1 lô {lo} — nhãn người đã kiểm nháp máy (CVAT task {_r(d / 'cvat.json')['task_id']}); QĐ 132: dùng train",
           "anh": out})
    print(f"[stage1] {p.relative_to(ROOT).as_posix()} · {sum(len(v['box']) for v in out.values())} box · sha {_sha(p)}")


def ve(lo):
    """Hình nháp lô: mỗi ảnh cắt theo dải cáp, box tô theo nguồn (xanh dương GPT · cam Hydro 1) → runs/STAGE1/lo_<id>/nhap.jpg."""
    from PIL import Image, ImageDraw, ImageFont
    d = _lo_dir(lo)
    nh, anh = _r(d / "nhap.json"), _danh_sach(lo)["anh"]
    dc = {r["ma"]: r for r in _r(d / "dai_cap" / "dai_cap.json")["anh"]}
    mau = {"gpt_v23": (30, 90, 230), "hydro1": (240, 140, 0)}
    try:
        f = ImageFont.truetype("arial.ttf", 18)
    except OSError:
        f = ImageFont.load_default()
    o_w, o_h = 260, 640
    out = Image.new("RGB", (o_w * len(anh), o_h + 70), "white")
    dr0 = ImageDraw.Draw(out)
    for j, a in enumerate(anh):
        im = Image.open(KHO / a["path"]).convert("RGB")
        dr = ImageDraw.Draw(im)
        bx = [b for b in nh["box"] if b["frame"] == a["ma"]]
        for b in bx:
            dr.rectangle(b["points"], outline=mau[b["nguon"]], width=4)
        x0, y0, x1, y1 = dc[a["ma"]]["crop_xyxy"]
        c = im.crop((int(x0), int(y0), int(x1), int(y1)))
        c.thumbnail((o_w - 10, o_h - 10))
        out.paste(c, (j * o_w + 5, 5))
        dr0.text((j * o_w + 5, o_h), f"{a['ma']} · {a['thu_muc']}", fill="black", font=f)
        dr0.text((j * o_w + 5, o_h + 24), f"GPT {sum(b['nguon'] == 'gpt_v23' for b in bx)} · Hydro 1 {sum(b['nguon'] == 'hydro1' for b in bx)}",
                 fill="#444", font=f)
    out.save(d / "nhap.jpg", quality=88)
    print(f"[stage1] {d / 'nhap.jpg'}")


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("lenh", choices=["chon", "nhap", "tao", "khu_hoi", "keo", "khoa", "ve"])
    ap.add_argument("--lo", required=True)
    ap.add_argument("--n", type=int, default=10)
    ap.add_argument("--seed", type=int, default=20261105)
    a = ap.parse_args(argv)
    if a.lenh == "chon":
        return chon(a.lo, a.n, a.seed)
    return {"nhap": nhap, "tao": tao, "khu_hoi": khu_hoi, "keo": keo, "khoa": khoa, "ve": ve}[a.lenh](a.lo)


if __name__ == "__main__":
    sys.exit(main())
