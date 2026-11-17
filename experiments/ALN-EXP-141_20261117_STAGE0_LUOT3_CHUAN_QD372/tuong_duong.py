"""EXP-141 B0b (QĐ 378): kiểm tương đương — module mới `autoline.ap_chuan` (đọc ngưỡng từ YAML) phải cho KẾT QUẢ TRÙNG TỪNG BOX / TỪNG VÙNG
với code cũ đã ra QĐ 372 (EXP-140 `ve_ap_chuan.py` · `vung_abrasion.py`, số viết cứng) trên lô 2 (X113V2, 118 box Andy chấm).

  1. Cờ "là lỗi" từng box: ô (giữ / bỏ × ≥ 88 / < 88) — chuẩn 27 / 5 / 23 / 63, 0 box lệch
  2. Lớp sau chặn ABRASION từng box (vung_abrasion.main.lop3 ↔ ap_chuan.lop_sau_chan)
  3. Vùng ABRASION từng ảnh (vung_abrasion.vung ↔ ap_chuan.vung_abrasion, px / sợi cũ 69,3) — trùng tuple
Sau đó (riêng, không trộn): vùng ABRASION với px / sợi THEO CÁP (đúng Sổ) → bảng chênh.
Ra: runs/ALN-EXP-141/tuong_duong.json · tuong_duong_soi_theo_cap.json. Thoát 1 nếu lệch. 0 USD, CPU.
    python experiments/ALN-EXP-141_20261117_STAGE0_LUOT3_CHUAN_QD372/tuong_duong.py
"""
import hashlib
import importlib.util
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

import cv2
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))
from autoline import ap_chuan as A  # noqa: E402

E140 = ROOT / "experiments/ALN-EXP-140_20261116_NGUONG_VET_THEO_GOOD_ANOMALY"
R = ROOT / "runs"
KHO = ROOT / "data/raw/linevue"
OUT = R / "ALN-EXP-141"
LO, VD = "X113V2", "verify_v2"
CHUAN_4O = {"giu|loi": 27, "giu|duoi": 5, "bo|loi": 23, "bo|duoi": 63}
DAU_VAO = {"vet": R / f"ALN-EXP-140/vet_{LO}.json", "verify": R / f"ALN-EXP-113/{VD}/verify_ket_qua.json",
           "nhap": R / f"STAGE1/lo_{LO}/nhap.json", "danh_sach": R / f"STAGE1/lo_{LO}/danh_sach.json"}


def _nap(ten):
    sp = importlib.util.spec_from_file_location(ten, E140 / f"{ten}.py")
    md = importlib.util.module_from_spec(sp)
    argv = sys.argv
    sys.argv = [argv[0]]                       # vung_abrasion đọc sys.argv lúc import
    try:
        sp.loader.exec_module(md)
    finally:
        sys.argv = argv
    return md


def _sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()[:12]


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    ck = A.doc_chuan()
    va, ve = _nap("vung_abrasion"), _nap("ve_ap_chuan")
    loi = []

    # 1 + 2: từng box — dựng lại đúng cách ghép của ve_ap_chuan.lay, giữ danh sách vết để áp module mới
    vet = json.loads(DAU_VAO["vet"].read_text(encoding="utf-8"))["vet"]
    B = defaultdict(list)
    for r in vet:
        B[r["box"]].append(r)
    nh = json.loads(DAU_VAO["nhap"].read_text(encoding="utf-8"))
    theo = defaultdict(list)
    for b in nh["box"]:
        theo[b["frame"]].append(b)
    vf = json.loads(DAU_VAO["verify"].read_text(encoding="utf-8"))["roi"]
    cu = {d["id"]: d for d in ve.lay(LO, VD)}
    hop, o_moi, lop_lech = [], Counter(), []
    for ma, v in vf.items():
        for dx in v["de_xuat"]:
            if dx.get("qd") not in ("giu", "bo"):
                continue
            x, y = dx["box_may"][:2]
            i = next((k for k, b in enumerate(theo.get(ma, [])) if abs(b["points"][0] - x) < 1 and abs(b["points"][1] - y) < 1), None)
            vs = B.get(f"{ma}#{i}", [])
            la, gt = A.la_loi(vs, ck)
            o = f"{dx['qd']}|{'loi' if la else 'duoi'}"
            o_moi[o] += 1
            c = cu[dx["id"]]
            o_cu = f"{'giu' if c['giu'] else 'bo'}|{'loi' if c['canh'] >= ve.T_CANH else 'duoi'}"
            hop.append({"id": dx["id"], "o_cu": o_cu, "o_moi": o, "canh": gt})
            if o != o_cu:
                loi.append(f"box {dx['id']}: cũ {o_cu} ≠ mới {o}")
            if vs:                                                       # lớp sau chặn ABRASION (vết lớn nhất theo dt)
                big = max(vs, key=lambda r: r["dt"])
                # lop3 nằm trong main() của vung_abrasion — chép điều kiện cũ để so (số cũ: 0,1 · 3 · 0,1 · −8)
                L, s = big.get("d_L_tb") or 0, big.get("d_ti_sang") or 0
                l_cu = big["lop"] if not (big["lop"] == "ABRASION" and not ((s >= 0.1 or L >= 3) and big["dt"] >= 0.1)) else ("DEPOSIT" if L <= -8 else "LONG_SCRATCH")
                l_moi = A.lop_sau_chan(big["lop"], big, ck)
                if l_cu != l_moi:
                    lop_lech.append(f"box {dx['id']}: {l_cu} ≠ {l_moi}")
    if dict(o_moi) != CHUAN_4O:
        loi.append(f"4 ô mới {dict(o_moi)} ≠ chuẩn {CHUAN_4O}")
    loi += lop_lech

    # 3: vùng ABRASION từng ảnh — px / sợi cũ (69,3 cố định) phải trùng tuple
    ds = json.loads(DAU_VAO["danh_sach"].read_text(encoding="utf-8"))["anh"]
    vung_lech, soi_cap = [], []
    cap_loai = {}
    for a in ds:
        im = cv2.imdecode(np.fromfile(str(KHO / a["path"]), np.uint8), 1)
        q = R / f"STAGE1/lo_{LO}/dai_cap/mask/{a['ma']}.png"
        cap0 = (cv2.imread(str(q), 0) > 0) if q.exists() else np.ones(im.shape[:2], bool)
        cap = A.co_mask(cap0, ck)
        cap_cu = cv2.erode(cap0.astype(np.uint8), np.ones((15, 15), np.uint8)) > 0
        v_cu = va.vung(im, cap_cu)
        v_moi = A.vung_abrasion(im, cap, ck, A.soi_px(None, ck, "code_cu"))
        if sorted(v_cu) != sorted(v_moi):
            vung_lech.append(f"{a['ma']}: cũ {len(v_cu)} ≠ mới {len(v_moi)}")
        # bản đúng Sổ: px / sợi theo cáp (bề rộng dải cáp → loại cáp, như stage1_nhap.yaml loai_cap)
        rong = int(cap0.any(0).sum()) if cap0.any() else 0
        import yaml
        lc = yaml.safe_load((ROOT / "configs/stage1_nhap.yaml").read_text(encoding="utf-8"))["gop_vet_dai"]["loai_cap"]
        loai = next((r["loai"] for r in lc if r["dai_min"] <= rong < r["dai_max"]), None)
        cap_loai[a["ma"]] = loai
        v_cap = A.vung_abrasion(im, cap, ck, A.soi_px(loai, ck, "theo_cap"))
        soi_cap.append({"anh": a["ma"], "video": a.get("video") or a.get("run"), "loai_cap": loai, "rong_dai_px": rong,
                        "vung_code_cu": len(v_moi), "vung_theo_cap": len(v_cap)})
    loi += vung_lech

    ket = {"exp": "ALN-EXP-141 B0b", "lo": LO, "chuan_sha256": ck["_sha256"][:12],
           "dau_vao_sha256": {k: _sha(p) for k, p in DAU_VAO.items()},
           "bon_o_chuan": CHUAN_4O, "bon_o_moi": dict(o_moi), "so_box": len(hop),
           "box_lech": [h for h in hop if h["o_cu"] != h["o_moi"]], "lop_lech": lop_lech, "vung_lech": vung_lech,
           "dat": not loi, "loi": loi}
    (OUT / "tuong_duong.json").write_text(json.dumps(ket, ensure_ascii=False, indent=1), encoding="utf-8")
    tong_cu, tong_cap = sum(r["vung_code_cu"] for r in soi_cap), sum(r["vung_theo_cap"] for r in soi_cap)
    (OUT / "tuong_duong_soi_theo_cap.json").write_text(json.dumps(
        {"ghi_chu": "bản ĐÚNG SỔ (px / sợi theo cáp) — lưu riêng, không trộn với kiểm tương đương", "tong_vung_code_cu": tong_cu,
         "tong_vung_theo_cap": tong_cap, "theo_anh": soi_cap}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"4 ô mới {dict(o_moi)} · box lệch {len(ket['box_lech'])} · lớp lệch {len(lop_lech)} · vùng lệch {len(vung_lech)} → {'ĐẠT' if ket['dat'] else 'KHÔNG ĐẠT'}")
    print(f"vùng ABRASION: px / sợi cũ {tong_cu} · theo cáp {tong_cap} · loại cáp {Counter(cap_loai.values())}")
    return 0 if ket["dat"] else 1


if __name__ == "__main__":
    sys.exit(main())
