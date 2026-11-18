"""ALN-EXP-141 (QĐ 378) — chuỗi B1–B8 trên lô X141 + gói màn hình B10 + điều kiện GO (pin hash).

  go      — kiểm checklist GO (README §4) + ghim hash model / code / YAML / cấu hình → runs/ALN-EXP-141/go.json (thoát 1 nếu thiếu)
  nhap    — B1–B3: `stage1_lo.py nhap --lo X141` (Qwen box cáp → SAM 3 dải cáp → RF-DETR p23 → NMS IoU 0,5 → top 7; GPT tắt)
  do      — B4–B5: SAM 3 crop_zoom P1 trong từng box ∩ dải cáp → đo 17 chỉ tiêu / vết (`do_vet_v4.do_full_v5`, ra runs/ALN-EXP-141)
  goi     — B6–B8 + B10: gọi lớp 3 bản (i DINOv2 · ii DINOv2 + chỉ tiêu · iii ii + chặn ABRASION) · cờ `d_canh` (ap_chuan, quyền DT09)
            · vùng ABRASION (ap_chuan, px / sợi theo cáp) · gộp RF ↔ vùng IoU ≥ 0,5 → BOTH · lineage · mask từng đề xuất → trang duyệt
  chay    — go (phải ĐẠT) → nhap → do → goi → kiểm hash không đổi → chay.json
Mọi ngưỡng đọc từ configs/chuan_v02_khoa.yaml (ap_chuan). 0 USD. Không train trên X141.
    python scripts/run_exp.py ALN-EXP-141 -- python experiments/ALN-EXP-141_20261117_STAGE0_LUOT3_CHUAN_QD372/chay_x141.py chay
"""
import hashlib
import json
import os
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
E140 = ROOT / "experiments/ALN-EXP-140_20261116_NGUONG_VET_THEO_GOOD_ANOMALY"
E113 = ROOT / "experiments/ALN-EXP-113_20261113_EXP_A_QUY_CHUAN_VE_BOX"
E138 = ROOT / "experiments/ALN-EXP-138_20261115_GOI_LOP_KHOI_PIXEL_LV"
for p in (ROOT / "src", ROOT / "scripts", E140, E113, E138):
    sys.path.insert(0, str(p))
from autoline import ap_chuan as A  # noqa: E402

LO = "X141"
LO_DIR = ROOT / "runs/STAGE1" / f"lo_{LO}"
KHO = ROOT / "data/raw/linevue"
OUT = ROOT / "runs/ALN-EXP-141"
RV = OUT / "review"
FID_CO = "LONG_SCRATCH.d_canh"
BAN_CO = A.ban_dang_dung(A.doc_chuan())   # QĐ 379 / Andy Tin #2323: bản ngưỡng đọc từ YAML `buoc_2_dang_dung` (không đặt trong code); bản kia lưu song song để so
LOP_CHON = ["LONG_SCRATCH", "ABRASION", "DEPOSIT", "OTHER", "UNCERTAIN"]
IOU_GOP = 0.5
CODE = ["scripts/stage1_lo.py", "scripts/trang_duyet_b10.py", "src/autoline/ap_chuan.py", "src/autoline/mask_obb.py",
        "experiments/ALN-EXP-140_20261116_NGUONG_VET_THEO_GOOD_ANOMALY/do_vet_v4.py",
        "experiments/ALN-EXP-140_20261116_NGUONG_VET_THEO_GOOD_ANOMALY/goi_lop_full.py",
        "experiments/ALN-EXP-138_20261115_GOI_LOP_KHOI_PIXEL_LV/goi_lop_khoi.py",
        "experiments/ALN-EXP-113_20261113_EXP_A_QUY_CHUAN_VE_BOX/dung_goi_v1.py",
        "experiments/ALN-EXP-141_20261117_STAGE0_LUOT3_CHUAN_QD372/chay_x141.py"]
CAU_HINH = ["configs/chuan_v02_khoa.yaml", "configs/ref018_v3/decision_spec.yaml", "configs/ref018_v3/machine_spec.yaml",
            "configs/stage1_nhap.yaml", "configs/ref018_v3/defect_spec.yaml", "runs/ALN-EXP-140/goi_lop_full.joblib"]
CHUOI = ("vung_abrasion.py", "ap_chuan.py", "do_vet_v4.py", "stage1_lo.py", "goi_lop", "chay_x141.py")


def sha(p, n=None):
    h = hashlib.sha256(Path(p).read_bytes()).hexdigest()
    return h[:n] if n else h


def _yaml(p):
    import yaml
    return yaml.safe_load((ROOT / p).read_text(encoding="utf-8"))


def ghim():
    """Hash mọi thứ quyết định kết quả. SAM 3 / DINOv2 (thư mục trọng số lớn): tên + cỡ tệp."""
    cf = _yaml("configs/stage1_nhap.yaml")
    rf = _yaml(Path(cf["rf"]["model"]) / "train_info.json") if (ROOT / cf["rf"]["model"] / "train_info.json").exists() else {}
    h = {p: sha(ROOT / p) for p in CODE + CAU_HINH}
    if rf.get("last"):
        h[rf["last"]] = sha(ROOT / rf["last"])
    sam = ROOT / "models/sam3"
    h["models/sam3 (tên + cỡ)"] = hashlib.sha256(json.dumps(sorted((f.name, f.stat().st_size) for f in sam.rglob("*") if f.is_file())).encode()).hexdigest() if sam.exists() else None
    return h


def go():
    """Checklist GO README §4 — máy kiểm; điều kiện nào chưa đạt → thoát 1, không chạy."""
    import re
    from autoline import leak_guard as G
    ck = {}
    # B0a: bản đồ đặc tả không còn chỗ lệch nằm trong chuỗi EXP-141
    r = subprocess.run([sys.executable, "scripts/ban_do_dac_ta.py", "--check"], cwd=ROOT, capture_output=True, text=True,
                       encoding="utf-8", env={**os.environ, "PYTHONIOENCODING": "utf-8"})
    lech = [x.strip() for x in r.stdout.splitlines() if x.strip().startswith(("LỆCH", "ẨN", "CŨ", "ĐỌC"))]
    trong = [x for x in lech if any(c in x for c in CHUOI)]
    ck["B0a_so_dong_bo"] = {"dat": not trong, "lech_ngoai_chuoi": len(lech) - len(trong), "lech_trong_chuoi": trong}
    # B0b
    td = json.loads((OUT / "tuong_duong.json").read_text(encoding="utf-8"))
    ck["B0b_tuong_duong"] = {"dat": bool(td["dat"]) and td["bon_o_moi"] == td["bon_o_chuan"], "bon_o": td["bon_o_moi"]}
    # B0c: sha danh sách + registry + leak guard
    ds = json.loads((LO_DIR / "danh_sach.json").read_text(encoding="utf-8"))
    sha_ghi = (LO_DIR / "danh_sach.sha256").read_text(encoding="utf-8").split()[0]
    reg = (ROOT / "configs/data_sources.yaml").read_text(encoding="utf-8")
    R = G.load_registry()
    lock = G.gold_lock(R)
    cam = R["gold"]
    ro = [a["stem"] for a in ds["anh"] if G.gold_hit(lock, a["stem"], sha=a["sha256"]) or any(v in a["stem"] for v in cam)]
    anh_lech = [a["ma"] for a in ds["anh"] if sha(KHO / a["path"]) != a["sha256"]]
    ck["B0c_lo"] = {"dat": sha(LO_DIR / "danh_sach.json") == sha_ghi and "CA-LV-x141" in reg and "CA-LV-c140f" in reg and not ro and not anh_lech,
                    "danh_sach_sha256": sha_ghi[:12], "leak_guard_trung": ro, "anh_sha_lech": anh_lech, "n": len(ds["anh"])}
    # B10
    import trang_duyet_b10 as T
    ck["B10_man_hinh"] = {"dat": all(s in T.TPL for s in ("active_seconds", "ve_them", "cờ đỏ đúng", "s / ảnh", "_m.jpg")),
                          "trang": "scripts/trang_duyet_b10.py"}
    # §4 + Andy duyệt
    rd = (HERE / "README.md").read_text(encoding="utf-8")
    ck["muc4_dinh_nghia"] = {"dat": "Định nghĩa khoá" in rd and "Mẫu số box" in rd}
    ck["andy_duyet_readme"] = {"dat": bool(re.search(r"Status: APPROVED", rd)), "qd": "QĐ 378"}
    # GPT tắt · train tắt · quyền cờ
    cf = _yaml("configs/stage1_nhap.yaml")
    ck["gpt_tat"] = {"dat": cf["gpt"].get("bat") is False}
    ck["quyen_co"] = {"dat": A.hanh_dong_duoc_phep(FID_CO) == "gan_co", "feature_id": FID_CO, "hanh_dong": A.hanh_dong_duoc_phep(FID_CO)}
    ck["train_tat"] = {"dat": True, "ghi_chu": "không fit trên X141; bản (i) DINOv2 fit lại tất định trên registry exp118 (như lô 1 / 2), không chứa ảnh X141"}
    dat = all(v["dat"] for v in ck.values())
    out = {"exp": "ALN-EXP-141", "lo": LO, "dat": dat, "dieu_kien": ck, "hash": ghim()}
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "go.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    for k, v in ck.items():
        print(f"  {'☑' if v['dat'] else '☐'} {k}")
    print("GO:", "ĐẠT" if dat else "CHƯA ĐẠT", "→", OUT / "go.json")
    return dat


def nhap():
    r = subprocess.run([sys.executable, "scripts/stage1_lo.py", "nhap", "--lo", LO], cwd=ROOT)
    if r.returncode:
        raise SystemExit(f"[EXP-141] nhap lỗi {r.returncode}")


def do():
    import do_vet_v4 as D4
    D4.OUT = OUT                                   # ra runs/ALN-EXP-141/vet_X141.json + mask_v5_X141/
    D4.do_full_v5(LO)


def _iou(a, b):
    ax, ay, aw, ah = a
    bx, by, bw, bh = b
    iw, ih = max(0, min(ax + aw, bx + bw) - max(ax, bx)), max(0, min(ay + ah, by + bh) - max(ay, by))
    i = iw * ih
    return i / (aw * ah + bw * bh - i + 1e-9)


def _sang(im, cap, ck):
    """Pixel sáng (L* > trung vị cột + k·MAD) trên dải cáp — cùng quy tắc ap_chuan.vung_abrasion, để vẽ mask vùng."""
    import cv2
    L = cv2.cvtColor(im, cv2.COLOR_BGR2LAB)[:, :, 0].astype(np.float32)
    Lc = np.where(cap, L, np.nan)
    med = np.nanmedian(Lc, axis=0)
    mad = np.nanmedian(np.abs(Lc - med), axis=0) + 1e-3
    return (L > med + float(ck["buoc_4_abrasion_vung"]["k_mad"]) * mad) & cap


def goi():
    import cv2
    from PIL import Image
    import dung_goi_v1 as G1
    import goi_lop_full as GL
    import goi_lop_khoi as K
    ck = A.doc_chuan()
    quyen = A.hanh_dong_duoc_phep(FID_CO)
    if quyen != "gan_co":
        raise SystemExit(f"[EXP-141] quyền {FID_CO} = {quyen} — README chỉ cho gắn cờ")
    nguong = ck["buoc_2_la_loi_qd368"]["nguong_theo_lop"] if BAN_CO == "qd368" else float(ck["buoc_2_la_loi"]["nguong"])
    lc = _yaml("configs/stage1_nhap.yaml")["gop_vet_dai"]["loai_cap"]
    ds = json.loads((LO_DIR / "danh_sach.json").read_text(encoding="utf-8"))["anh"]
    nh = json.loads((LO_DIR / "nhap.json").read_text(encoding="utf-8"))
    theo = defaultdict(list)
    for b in nh["box"]:
        theo[b["frame"]].append(b)
    vj = json.loads((OUT / f"vet_{LO}.json").read_text(encoding="utf-8"))
    VET = defaultdict(list)
    for r in vj["vet"]:
        VET[r["box"]].append(r)
    m1, _, info1 = G1.bo_goi_lop()                                   # bản (i): DINOv2 chỉ ảnh
    (RV / "mask").mkdir(parents=True, exist_ok=True)
    roi, may = [], []
    for a in sorted(ds, key=lambda x: x["ma"]):
        p = KHO / a["path"]
        im = cv2.imdecode(np.fromfile(str(p), np.uint8), 1)
        H, W = im.shape[:2]
        q = LO_DIR / "dai_cap" / "mask" / f"{a['ma']}.png"
        cap0 = (cv2.imread(str(q), 0) > 0) if q.exists() else np.ones((H, W), bool)
        rong = int(cap0.any(0).sum()) if cap0.any() else 0
        loai = next((r["loai"] for r in lc if r["dai_min"] <= rong < r["dai_max"]), None)
        soi_do = K.soi_px(a["run"])                                   # px / sợi bước đo (như do_full_v5)
        soi_vung = A.soi_px(loai, ck, "theo_cap")                     # px / sợi vùng ABRASION (đúng Sổ, theo cáp)
        nhan = np.load(OUT / f"mask_v5_{LO}" / f"{a['ma']}.npz")["nhan"] if (OUT / f"mask_v5_{LO}" / f"{a['ma']}.npz").exists() else None
        bs = theo.get(a["ma"], [])
        boxes = [{"id": f"{a['ma']}#{i}", "bbox": [b["points"][0], b["points"][1], b["points"][2] - b["points"][0], b["points"][3] - b["points"][1]]}
                 for i, b in enumerate(bs)]
        l2 = GL.du_doan([(str(p), im, boxes, cap0 if q.exists() else None, soi_do)]) if boxes else {}
        l1 = m1.predict(K.nhung([(str(p), b["bbox"], soi_do) for b in boxes])) if boxes else []
        hang = {r["box"]: k for k, r in enumerate(vj["vet"])}
        dx = []
        for i, (b, bx) in enumerate(zip(bs, boxes)):
            vs = VET.get(bx["id"], [])
            big = max(vs, key=lambda r: r["dt"]) if vs else None
            c2 = l2.get(bx["id"])
            lop2 = (c2[0] if c2[0] != "CHUA_RO" else "UNCERTAIN") if c2 else "UNCERTAIN"
            lop3 = A.lop_sau_chan(lop2, big, ck)
            co88, canh = A.la_loi(vs, ck, "qd372")
            co368, _ = A.la_loi(vs, ck, "qd368", lop3)
            ng = A.nguong_la_loi(ck, BAN_CO, lop3)
            co_dat = co368 if BAN_CO == "qd368" else co88
            co = "chua_do" if not vs else ("do" if co_dat else "xam")
            mk_ten = None
            if nhan is not None and vs:
                idx = [k + 1 for k, r in enumerate(vj["vet"]) if r["box"] == bx["id"]]
                mm = np.isin(nhan, idx)
                if mm.any():
                    mk_ten = f"mask/{a['ma']}-p{i}.png"
                    Image.fromarray((mm * 255).astype(np.uint8)).save(RV / mk_ten)
            dac = {}
            if big:
                dac = {"d_canh": round(canh, 1), "n_vet": len(vs), "rong_p90": round(max(r["rong_p90"] for r in vs), 3),
                       "dt": round(sum(r["dt"] for r in vs), 3), "dai": round(big["dai"], 2)}
                dac.update({k: round(float(v), 3) for k, v in big.items() if k.startswith("d_") and k != "d_canh" and v is not None})
            x, y, w, h = bx["bbox"]
            dx.append({"id": f"{a['ma']}-p{i}", "box": [round(x, 1), round(y, 1), round(w, 1), round(h, 1)], "lop": lop3,
                       "xs": round(c2[1], 2) if c2 else None, "co": co, "nguon": "RF_DETR",
                       "nhan_co": f"cạnh {canh:.0f} / ngưỡng {ng:.0f}" if vs else "", "mask": mk_ten, "dac_tinh": dac,
                       "ly_do": "" if vs else "SAM 3 không ra vết ≥ 0,02 sợi² trong box ∩ dải cáp"})
            may.append({"anh": a["ma"], "video": a["run"], "thu_muc": a["thu_muc"], "loai_cap": loai, "id": dx[-1]["id"], "nguon": "RF_DETR",
                        "box_xyxy": b["points"], "nhap": {k: v for k, v in b.items() if k not in ("points", "frame")},
                        "mask_source": "SAM3 crop_zoom P1 ∩ dải cáp", "validity": "VALID" if vs else "NO_VALID_MASK",
                        "failure_reason": dx[-1]["ly_do"] or None, "n_vet": len(vs), "d_canh": canh, "co": co, "ban_co": BAN_CO,
                        "nguong_hien": ng, "co_qd372_88": bool(vs) and co88, "co_qd368": bool(vs) and co368,
                        "lop_i_dinov2": str(l1[i]), "lop_ii_dinov2_chi_tieu": lop2, "xs_ii": c2[1] if c2 else None,
                        "lop_iii_chan_abrasion": lop3, "hang_vet_dau": hang.get(bx["id"])})
        # B8: vùng ABRASION (nguồn PIXEL_REGION) — gộp với box RF trùng IoU ≥ 0,5 → BOTH
        cap = A.co_mask(cap0, ck)
        vung = A.vung_abrasion(im, cap, ck, soi_vung)
        sang = _sang(im, cap, ck) if vung else None
        for j, v in enumerate(vung):
            tr = [k for k, d in enumerate(dx) if d["nguon"] == "RF_DETR" and _iou(d["box"], v) >= IOU_GOP]
            if tr:
                k = max(tr, key=lambda k: _iou(dx[k]["box"], v))
                dx[k]["nguon"] = "BOTH"
                next(m for m in may if m["id"] == dx[k]["id"]).update({"nguon": "BOTH", "vung_abrasion": list(v)})
                continue
            x, y, w, h = v
            mm = np.zeros((H, W), bool)
            mm[y:y + h, x:x + w] = sang[y:y + h, x:x + w]
            mk_ten = f"mask/{a['ma']}-v{j}.png"
            Image.fromarray((mm * 255).astype(np.uint8)).save(RV / mk_ten)
            dx.append({"id": f"{a['ma']}-v{j}", "box": [x, y, w, h], "lop": "ABRASION", "xs": None, "co": "cam", "nguon": "PIXEL_REGION",
                       "nhan_co": f"khung {w * h / soi_vung ** 2:.1f} sợi² · pixel sáng {float(mm.sum()) / soi_vung ** 2:.1f} sợi²", "mask": mk_ten,
                       "dac_tinh": {"dt": round(float(mm.sum()) / soi_vung ** 2, 3), "px_sang_ti_le": round(float(mm.sum()) / max(w * h, 1), 3)}, "ly_do": ""})
            may.append({"anh": a["ma"], "video": a["run"], "thu_muc": a["thu_muc"], "loai_cap": loai, "id": dx[-1]["id"], "nguon": "PIXEL_REGION",
                        "box_xywh": [x, y, w, h], "mask_source": "pixel sáng ap_chuan.vung_abrasion", "validity": "VALID", "co": "cam",
                        "lop_iii_chan_abrasion": "ABRASION", "soi_px": soi_vung})
        dx.sort(key=lambda d: ({"do": 0, "cam": 1, "chua_do": 2, "xam": 3}[d["co"]], d["id"]))
        roi.append({"ma": a["ma"], "anh": Path(os.path.relpath(p, RV)).as_posix(), "w": W, "h": H, "video": a["run"], "cap": loai,
                    "de_xuat": dx, "n_ngoai_top7": len((nh.get("box_diem_thap") or {}).get(a["ma"], []))})
        print(f"  {a['ma']} {a['thu_muc']:7s} cáp {loai} · đề xuất {len(dx)} · cờ {dict(Counter(d['co'] for d in dx))}", flush=True)
    spec = _yaml("configs/ref018_v3/defect_spec.yaml")
    dn = {}
    for l in spec["lop"]:
        if l["node"] in LOP_CHON and l.get("dinh_nghia_linevue") and l["node"] not in dn:
            dn[l["node"]] = l["dinh_nghia_linevue"]
    goi_ = {"ten": f"EXP-141 X141 (QĐ 378) cờ {BAN_CO}", "lop_chon": LOP_CHON, "dinh_nghia": dn, "nguong_canh": nguong, "soi_px": ck["tham_so_an"]["soi_px_theo_cap"], "roi": roi}
    (RV / "goi_verify.json").write_text(json.dumps(goi_, ensure_ascii=False, indent=1), encoding="utf-8")
    import trang_duyet_b10 as T
    trang = T.sinh(RV)
    (OUT / f"may_{LO}.json").write_text(json.dumps({"exp": "ALN-EXP-141", "lo": LO, "chuan_sha256": ck["_sha256"][:12],
                                                     "vet_sha256": sha(OUT / f"vet_{LO}.json", 12), "nhap_sha256": sha(LO_DIR / "nhap.json", 12),
                                                     "bo_goi_lop_i": info1, "quyen_co": quyen, "nguong_canh": nguong, "box": may},
                                                    ensure_ascii=False, indent=1), encoding="utf-8")
    c = Counter(d["co"] for r in roi for d in r["de_xuat"])
    print(f"đề xuất {sum(c.values())} · cờ {dict(c)} · nguồn {dict(Counter(d['nguon'] for r in roi for d in r['de_xuat']))}")
    print("→", trang)


def goi_lai():
    """Andy Tin #2318: đổi ngưỡng cờ → chỉ dựng lại B6–B8 + trang (B1–B5 giữ nguyên: nhap.json + vet_X141.json không đổi)."""
    if not go():
        raise SystemExit(1)
    h0 = json.loads((OUT / "go.json").read_text(encoding="utf-8"))["hash"]
    v0, n0 = sha(OUT / f"vet_{LO}.json", 12), sha(LO_DIR / "nhap.json", 12)
    goi()
    h1 = ghim()
    doi = [k for k in h0 if h0[k] != h1.get(k)]
    ok = not doi and v0 == sha(OUT / f"vet_{LO}.json", 12) and n0 == sha(LO_DIR / "nhap.json", 12)
    (OUT / "goi_lai.json").write_text(json.dumps({"ban_co": BAN_CO, "hash_khong_doi": ok, "doi": doi, "vet_sha": v0, "nhap_sha": n0,
                                                  "ra": {p: sha(OUT / p, 12) for p in (f"may_{LO}.json", "review/goi_verify.json")}},
                                                 ensure_ascii=False, indent=1), encoding="utf-8")
    print("hash + đầu vào B1–B5 không đổi:", ok, doi)
    if not ok:
        raise SystemExit(1)


def chay():
    if not go():
        raise SystemExit(1)
    h0 = json.loads((OUT / "go.json").read_text(encoding="utf-8"))["hash"]
    nhap()
    do()
    goi()
    h1 = ghim()
    doi = [k for k in h0 if h0[k] != h1.get(k)]
    (OUT / "chay.json").write_text(json.dumps({"hash_khong_doi": not doi, "doi": doi,
                                               "ra": {p: sha(OUT / p, 12) for p in (f"vet_{LO}.json", f"may_{LO}.json", "review/goi_verify.json")}},
                                              ensure_ascii=False, indent=1), encoding="utf-8")
    print("hash không đổi trong lượt:", not doi, doi)
    if doi:
        raise SystemExit(1)


if __name__ == "__main__":
    r = {"go": go, "nhap": nhap, "do": do, "goi": goi, "goi_lai": goi_lai, "chay": chay}[sys.argv[1]]()
    sys.exit(0 if r is not False else 1)
