"""ALN-EXP-134 v1.0 (QĐ 335) — GPT gọi tên 7 box nháp B: A0 (ảnh + box đánh số + class card) · A1 (A0 + Feature Card từng box).
Dùng lõi cổng T28a (`vlm_gateway.Cong`: schema khoá · gọi lại · trần USD · log) + adapter T28c (OpenAI).

    python experiments/ALN-EXP-134_…/chay.py --thu        # 2 ảnh pilot × A0 / A1 → token + USD thật → BÁO ANDY
    python experiments/ALN-EXP-134_…/chay.py --het        # mọi ảnh còn lại (khoá phải khớp lượt --thu)
    python experiments/ALN-EXP-134_…/chay.py --kho        # không gọi mạng: dựng ảnh + prompt + khoá, adapter giả
"""
import argparse
import hashlib
import json
import sys
from pathlib import Path

import cv2
import numpy as np
import yaml

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
from autoline import vlm_gateway as G  # noqa: E402

RAW = ROOT / "data/raw/linevue"
RUN = ROOT / "runs/ALN-EXP-134"
SOI = json.loads((ROOT / "experiments/ALN-EXP-044_20261107_BE_RONG_SOI_LUAT_GOP_VET_DAI/soi_px.json").read_text(encoding="utf-8"))
SPEC = yaml.safe_load((ROOT / "configs/ref018_v3/defect_spec.yaml").read_text(encoding="utf-8"))
ENUM = G.lop_enum() + ["NON_DEFECT"]          # NON_DEFECT chỉ cho EXP này (README §3) — gợi ý, không xoá
MAU_AM = "bóng (shadow) · lóa / phản xạ (glare) · đổi màu (discoloration) · bẩn / mốc · chấm đen · khe tối giữa sợi · kết cấu sợi bình thường · phụ kiện · ngoài cáp"


def _sha(x):
    return hashlib.sha256((x if isinstance(x, bytes) else json.dumps(x, sort_keys=True, ensure_ascii=False).encode())).hexdigest()


def soi_px(video):
    v = video.replace("new_", "")
    return float((SOI["video"].get(v) or {}).get("soi_px") or SOI.get("trung_vi_loai_A", 69.3))


# ------------------------------------------------------------------ class card (REF-018 V3 Phần A, cây lớp v1.1)
def class_card(co_so_do):
    dong = []
    for l in SPEC["lop"]:
        if l["node"] not in ENUM:
            continue
        s = f"- {l['node']} ({l.get('dinh_nghia', '')}): dấu hiệu: {l.get('dau_hieu_duong', '')}"
        if l.get("khong_nham_voi"):
            s += " · không nhầm với: " + "; ".join(str(x) for x in l["khong_nham_voi"])
        if co_so_do and l.get("tc_linevue"):
            s += f" · số đo tham khảo LineVue [MEASURED — mô tả, chưa là ngưỡng]: {l['tc_linevue']}"
        dong.append(s)
    dong.append(f"- NON_DEFECT: box không chứa lỗi cáp — ví dụ {MAU_AM}.")
    dong.append("- OTHER: lỗi cáp thật nhưng không thuộc các lớp trên. UNCERTAIN: không đủ rõ để chọn.")
    return "\n".join(dong)


def system_prompt(co_so_do):
    return ("Bạn kiểm ảnh cáp điện cao thế (robot quay dọc cáp, cáp chạy dọc ảnh). Ảnh 1 = toàn cảnh, các box máy đề xuất được vẽ viền và "
            "đánh số B1, B2, …; các ảnh sau = ô phóng to từng box theo đúng thứ tự. Với MỖI box, chọn đúng MỘT lớp trong danh sách, "
            "không vẽ lại box, không bỏ box nào. Trả JSON đúng schema: candidate_id = 'B<số>', lop, mo_ta (≤ 120 ký tự), do_tin 0–1, ly_do ngắn.\n"
            "Định nghĩa lớp (cây lớp AutoLine v1.1):\n" + class_card(co_so_do)
            + ("\nSố đo trong Feature Card ở trạng thái CANDIDATE / MEASURED (Sổ đặc tính REF-018 V3) — MÔ TẢ, CHƯA phải ngưỡng đã chứng minh — dùng làm thông tin thêm, "
               "kết luận theo những gì nhìn thấy." if co_so_do else ""))


# ------------------------------------------------------------------ Feature Card (bộ đo nhỏ tự chứa — README §8 ghi lệch so EXP-118)
def dac_tinh(gray, box, soi):
    x, y, w, h = [float(v) for v in box]
    H, W = gray.shape
    x0, y0, x1, y1 = max(0, int(x)), max(0, int(y)), min(W, int(x + w)), min(H, int(y + h))
    v = int(max(8, 0.5 * soi))
    X0, Y0, X1, Y1 = max(0, x0 - v), max(0, y0 - v), min(W, x1 + v), min(H, y1 + v)
    g = gray.astype(np.float32)
    trong = g[y0:y1, x0:x1]
    vung = g[Y0:Y1, X0:X1].copy()
    m = np.ones_like(vung, bool)
    m[y0 - Y0:y1 - Y0, x0 - X0:x1 - X0] = False
    vanh = vung[m]
    sx, sy = cv2.Sobel(g, cv2.CV_32F, 1, 0, ksize=3), cv2.Sobel(g, cv2.CV_32F, 0, 1, ksize=3)
    mag = np.hypot(sx, sy)
    mv = mag[Y0:Y1, X0:X1][m]
    f = {"rong_soi": round(min(w, h) / soi, 2), "dai_soi": round(max(w, h) / soi, 2), "dai_rong": round(max(w, h) / max(1.0, min(w, h)), 1)}
    if trong.size and vanh.size:
        f["sang_vs_nen_sd"] = round(float((trong.mean() - vanh.mean()) / (vanh.std() + 1e-6)), 2)
        f["canh_vs_nen"] = round(float(mag[y0:y1, x0:x1].mean() / (mv.mean() + 1e-6)), 2)
        jx, jy = sx[y0:y1, x0:x1], sy[y0:y1, x0:x1]
        a, b, c = float((jx * jx).sum()), float((jy * jy).sum()), float((jx * jy).sum())
        goc = 0.5 * np.degrees(np.arctan2(2 * c, a - b))        # hướng gradient trội; vân chạy vuông góc
        f["goc_van_vs_truc_cap"] = round(float(abs(((goc + 90) % 180) - 90)), 0)
    return f


def the_dac_tinh(f):
    return (f"rộng {f['rong_soi']} sợi · dài {f['dai_soi']} sợi · dài/rộng {f['dai_rong']}"
            + (f" · sáng so nền {f['sang_vs_nen_sd']:+} SD · cạnh/nền {f['canh_vs_nen']} · góc vân so trục cáp {f['goc_van_vs_truc_cap']:.0f}°"
               if "sang_vs_nen_sd" in f else "") + " [CANDIDATE — chưa có feature_id trong Sổ đặc tính]")


# ------------------------------------------------------------------ ảnh gửi
def anh_gui(row, cfg):
    im = cv2.imdecode(np.fromfile(str(RAW / row["path"]), np.uint8), cv2.IMREAD_COLOR)
    soi = soi_px(row["video"])
    ve = im.copy()
    for b in row["boxes"]:
        x, y, w, h = [int(round(v)) for v in b["box"]]
        cv2.rectangle(ve, (x, y), (x + w, y + h), (0, 255, 255), 3)
        ty = y - 8 if y - 8 >= 30 else min(ve.shape[0] - 6, y + h + 34)    # sát mép trên → ghi số dưới box
        cv2.putText(ve, f"B{b['so']}", (x, ty), cv2.FONT_HERSHEY_SIMPLEX, 1.1, (0, 255, 255), 3)
    k = cfg["anh_toan_canh_rong"] / ve.shape[1]
    imgs = [cv2.resize(ve, None, fx=k, fy=k, interpolation=cv2.INTER_AREA)]
    v = int(max(16, cfg["o_cat_vanh_soi"] * soi))
    for b in row["boxes"]:
        x, y, w, h = [int(round(t)) for t in b["box"]]
        c = im[max(0, y - v):y + h + v, max(0, x - v):x + w + v]
        s = cfg["o_cat_canh_dai"] / max(c.shape[:2])
        if s < 1:
            c = cv2.resize(c, None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
        imgs.append(c)
    enc = [cv2.imencode(".jpg", a, [cv2.IMWRITE_JPEG_QUALITY, cfg["jpeg_q"]])[1].tobytes() for a in imgs]
    gray = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
    feats = {b["so"]: dac_tinh(gray, b["box"], soi) for b in row["boxes"]}
    return enc, feats


def prompt(row, enc, feats, nhanh):
    user = f"Ảnh có {len(row['boxes'])} box: " + ", ".join(f"B{b['so']}" for b in row["boxes"]) + "."
    if nhanh == "A1":
        user += "\nFeature Card từng box:\n" + "\n".join(f"B{b['so']}: {the_dac_tinh(feats[b['so']])}" for b in row["boxes"])
    return {"system": system_prompt(nhanh == "A1"), "user": user, "images": enc}


# ------------------------------------------------------------------ chạy
def khoa(cfg, bo):
    return {"readme": "ALN-EXP-134 v1.0 (QĐ 335)", "cfg_sha": _sha({k: v for k, v in cfg.items() if k not in ("uoc_usd_moi_anh",)}),
            "system_A0_sha": _sha(system_prompt(False)), "system_A1_sha": _sha(system_prompt(True)),
            "bo_hoi_sha": _sha((HERE / "bo_hoi.json").read_bytes()), "enum": ENUM, "model_id": cfg["model_id"]}


def chay(che_do):
    cfg = yaml.safe_load((HERE / "config.yaml").read_text(encoding="utf-8"))
    bo = json.loads((HERE / "bo_hoi.json").read_text(encoding="utf-8"))
    RUN.mkdir(parents=True, exist_ok=True)
    k = khoa(cfg, bo)
    pk = RUN / "khoa.json"
    if che_do == "het":
        if not pk.exists() or json.loads(pk.read_text(encoding="utf-8")) != k:
            sys.exit("CHẶN: khoá khác lượt --thu (cấu hình / prompt / bộ hỏi đổi) — chạy lại --thu và báo Andy")
    else:
        pk.write_text(json.dumps(k, ensure_ascii=False, indent=1), encoding="utf-8")
    hang = [(tap, r) for tap in ("pilot", "q4") for r in bo["tap"][tap]["anh"]]
    if che_do in ("thu", "kho"):
        hang = hang[:2]
    if che_do == "kho":
        cfg = dict(cfg, adapter="gia", uoc_usd_moi_anh=0, ngan_sach_usd_anh=0, ngan_sach_usd_lo=0)
    cong = G.Cong(cfg=cfg, enum=ENUM)
    f_ket = RUN / f"ket_{che_do if che_do != 'het' else 'thu'}.jsonl" if che_do != "het" else RUN / "ket_thu.jsonl"
    xong = set()
    if f_ket.exists():
        xong = {(d["ma"], d["nhanh"]) for d in map(json.loads, f_ket.read_text(encoding="utf-8").splitlines()) if not d.get("schema_fail")}
    for tap, row in hang:
        enc, feats = anh_gui(row, cfg)
        if che_do == "kho":
            (RUN / "kho").mkdir(exist_ok=True)
            (RUN / "kho" / f"{row['ma']}_0.jpg").write_bytes(enc[0])
        for nhanh in ("A0", "A1"):
            if (row["ma"], nhanh) in xong:
                continue
            cong.cfg["cau_hinh"] = "A" if nhanh == "A0" else "B"
            c = [{"candidate_id": f"B{b['so']}", "diem": 8 - b["so"]} for b in row["boxes"]]
            try:
                kq = cong.goi_ten(f"{row['ma']}|{nhanh}", c, prompt(row, enc, feats, nhanh))
            except G.VuotNganSach as e:
                print("DỪNG:", e, flush=True)
                return cong
            rec = {"tap": tap, "ma": row["ma"], "nhanh": nhanh, "ket": kq, "usd": cong.log[-1]["usd"], "schema_fail": cong.log[-1]["schema_fail"],
                   "dac_tinh": feats if nhanh == "A1" else None, "box_map": {f"B{b['so']}": b["box_id"] for b in row["boxes"]}}
            with open(f_ket, "a", encoding="utf-8") as fh:
                fh.write(json.dumps(rec, ensure_ascii=False) + "\n")
    tho = getattr(cong.adapter, "tho", [])
    if tho:
        with open(RUN / "raw.jsonl", "a", encoding="utf-8") as fh:
            for t in tho:
                fh.write(json.dumps(t, ensure_ascii=False) + "\n")
        vao, ra = sum(t["tok_vao"] for t in tho), sum(t["tok_ra"] for t in tho)
        n_req = len({t["anh_id"] for t in tho})
        tong = sum(t["usd"] for t in tho)
        print(f"request {n_req} (gọi {len(tho)} lượt) · token vào {vao:,} · ra {ra:,} · USD {tong:.4f} · ước 106 request ≈ {tong / max(1, n_req) * 106:.2f} USD", flush=True)
    print("đã tiêu (lõi cổng):", round(cong.da_tieu_usd, 4), "USD", flush=True)
    return cong


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--thu", action="store_true")
    g.add_argument("--het", action="store_true")
    g.add_argument("--kho", action="store_true")
    a = ap.parse_args()
    chay("thu" if a.thu else "het" if a.het else "kho")
