#!/usr/bin/env python3
"""ALN-030 · QĐ 156 (sửa QĐ 154 mục 2) · FID-002 v0.6 §3.3 – §3.4 — nghiệm thu LineVue MỘT lần trên 10 ảnh `_09` Andy đã chấm điểm mù.

  python scripts/nghiem_thu_09.py chay     # khoá cấu hình (sha) → nháp pipeline v0 (stage1_lo.nhap) → chấm điểm → runs/ALN-030/
  python scripts/nghiem_thu_09.py ve       # hình: box máy + điểm Andy trên 10 ảnh

Nháp = đúng pipeline Stage 1 hiện hành `configs/stage1_nhap.yaml` (dải cáp Qwen → SAM 3 · GPT v2.3 1 lượt · RF-DETR Hydro 1
`p23_hydro1_s0` cổng 0,3 · IoMin 0,5 · top 7 · gộp U2 · lọc tâm trong dải cáp giãn 8 px). Không chạy lại E3 / Q4 (QĐ 156).
Chạy một lần: đã có `khoa_nghiem_thu.json` + `ket_qua.json` → từ chối. Mỗi lần đọc điểm `_09` ghi sổ đọc."""
import argparse
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts"))
import stage1_lo as SL  # noqa: E402
from autoline.split import linevue as L  # noqa: E402

OUT = ROOT / "runs" / "ALN-030"
LO = "N09"
SPLIT = ROOT / "projects/autoline/split/linevue"
CHAM = SPLIT / "cham_diem_09_v1.json"
CHAM_SHA = "377a930d"                       # khoá phiên 24 (PROJECT_STATUS hàng đợi phiên 24 #10)
CHON_SHA = "8ade79f9778216a7604be7e3edc2c1c668701bcad9f429a570e9e020dad36af6"
CODE = ("scripts/stage1_lo.py", "scripts/nghiem_thu_09.py", "src/autoline/split/linevue.py", "src/autoline/stage1.py",
        "src/autoline/tim_vung.py")


def _sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def _nap_diem():
    if not _sha(CHAM).startswith(CHAM_SHA):
        raise SystemExit("DỪNG: cham_diem_09_v1.json lệch sha khoá")
    d = json.loads(CHAM.read_text(encoding="utf-8"))
    if d["chon_09_sha256"] != CHON_SHA or _sha(SPLIT / "chon_09_v1.json") != CHON_SHA:
        raise SystemExit("DỪNG: chon_09_v1.json lệch sha khoá")
    return d


def khoa(d):
    """Danh sách lô N09 + khoá cấu hình / model / prompt / code TRƯỚC khi chạy máy."""
    S0 = SL._s0()
    cf, cf_sha = SL.S.doc_cau_hinh(SL.CAU_HINH)
    info = json.loads((ROOT / cf["rf"]["model"] / "train_info.json").read_text(encoding="utf-8"))
    k = S0.E1_CFG["kham_pha"][cf["gpt"]["prompt"]]
    anh = []
    for ma, a in sorted(d["anh"].items()):
        if _sha(SL.KHO / a["path"]) != a["sha256"]:
            raise SystemExit(f"DỪNG: sha ảnh lệch {a['path']}")
        anh.append({"ma": ma, "path": a["path"], "sha256": a["sha256"], "run": "new_inspection_09"})
    lo_dir = SL._lo_dir(LO)
    SL._w(lo_dir / "danh_sach.json", {"loai": "ALN-030 nghiệm thu `_09` (QĐ 156)", "lo": LO, "anh": anh})
    (lo_dir / "danh_sach.sha256").write_text(f"{_sha(lo_dir / 'danh_sach.json')}  danh_sach.json\n", encoding="utf-8")
    kh = {"loai": "ALN-030 khoá nghiệm thu `_09` — QĐ 156 · FID-002 v0.6 §3.4", "cau_hinh": str(SL.CAU_HINH.relative_to(ROOT)),
          "cau_hinh_sha": cf_sha, "rf_checkpoint": info["last"], "rf_checkpoint_sha": _sha(ROOT / info["last"]),
          "gpt_prompt": cf["gpt"]["prompt"], "gpt_prompt_sha": k["sha256"], "cham_diem_sha": _sha(CHAM), "chon_09_sha": CHON_SHA,
          "danh_sach_sha": _sha(lo_dir / "danh_sach.json"), "code": {c: _sha(ROOT / c) for c in CODE}}
    SL._w(OUT / "khoa_nghiem_thu.json", kh)
    print(f"[ALN-030] khoá: cấu hình {cf_sha[:12]} · checkpoint {kh['rf_checkpoint_sha'][:12]} · prompt {k['sha256'][:12]}")
    return kh


def cham(d):
    nh = json.loads((SL._lo_dir(LO) / "nhap.json").read_text(encoding="utf-8"))
    box = {}
    for b in nh["box"]:
        box.setdefault(b["frame"], []).append(b)
    theo_anh, tong = {}, {"diem_loi": 0, "trung": 0, "sot": 0, "box": 0, "thua": 0}
    for ma, a in sorted(d["anh"].items()):
        bx = [b["points"] for b in box.get(ma, [])]
        k = L.cham_diem(a["diem"], bx)
        k.update(khong_loi=a["khong_loi"], bat_dinh=sum(p["loai"] == "bat_dinh" for p in a["diem"]),
                 theo_nguon={n: sum(x["nguon"] == n for x in box.get(ma, [])) for n in ("gpt_v23", "hydro1")})
        theo_anh[ma] = k
        for x in tong:
            tong[x] += k[x]
    tong["ty_le_trung"] = round(tong["trung"] / tong["diem_loi"], 3) if tong["diem_loi"] else None
    tong["box_moi_anh"] = round(tong["box"] / len(theo_anh), 2)
    tong["box_anh_khong_loi"] = sum(theo_anh[m]["box"] for m in theo_anh if theo_anh[m]["khong_loi"])
    return {"loai": "ALN-030 kết quả nghiệm thu `_09` (QĐ 156) — chấm điểm: trúng = điểm lỗi trong ≥ 1 box máy",
            "usd_gpt": nh["usd_gpt_lo"], "anh_loi_gpt": nh["anh_loi_gpt"], "anh_khong_crop": nh["anh_khong_crop"],
            "tong": tong, "theo_anh": theo_anh}


def _mo_09(S0):
    """E1.nap_lv chặn mọi ảnh `_09` / `_14` (EXP-019). QĐ 156 cho phép MỘT lượt trên đúng 10 ảnh `_09` đã khoá → thay hàm nạp:
    chỉ cho qua ảnh có (path, sha) trong chon_09_v1.json; `_14` vẫn chặn; kiểm sha ảnh như bản gốc. Không sửa e1.py."""
    E1 = S0.E1
    cho = {(a["path"], a["sha256"]) for a in json.loads((SPLIT / "chon_09_v1.json").read_text(encoding="utf-8"))["anh"]}

    def nap_lv():
        lv = E1.CFG["lv"]
        ds = json.loads((ROOT / lv["danh_sach"]).read_text(encoding="utf-8"))["anh"]
        ref = json.loads((ROOT / lv["tham_chieu"]).read_text(encoding="utf-8"))["anh"]
        if len(ds) != lv["so_anh"]:
            raise SystemExit("DỪNG: số ảnh lệch danh sách")
        for a in ds:
            if "_14" in a["video"] or ("_09" in a["video"] and (a["path"], a["sha256"]) not in cho):
                raise SystemExit(f"DỪNG: ảnh niêm phong ngoài 10 khung `_09` đã khoá: {a['path']}")
            if _sha(ROOT / lv["anh"] / a["path"]) != a["sha256"]:
                raise SystemExit(f"DỪNG: ảnh {a['ma']} lệch sha danh sách")
        return ds, ref
    E1.nap_lv = nap_lv
    return S0


def chay():
    SL.OUT = OUT                                                     # lô N09 ở runs/ALN-030/lo_N09 — không lẫn lô Stage 1
    goc = SL._s0
    SL._s0 = lambda: _mo_09(goc())
    if (OUT / "ket_qua.json").exists():
        raise SystemExit("DỪNG: nghiệm thu `_09` đã chạy (ket_qua.json có) — chỉ chạy một lần (QĐ 154 / 156)")
    d = _nap_diem()
    L.ghi_so_doc(SPLIT / "so_doc_09.jsonl", "nghiem_thu_09", "ALN-030 QĐ 156: chạy nháp pipeline v0 + chấm điểm (một lần)")
    if not (SL._lo_dir(LO) / "nhap.json").exists():                # chưa có nháp máy → khoá (lại) ngay trước lượt máy
        khoa(d)
    SL.nhap(LO)
    kq = cham(d)
    kq["khoa_sha"] = _sha(OUT / "khoa_nghiem_thu.json")
    SL._w(OUT / "ket_qua.json", kq)
    t = kq["tong"]
    print(f"[ALN-030] trúng {t['trung']} / {t['diem_loi']} điểm lỗi ({t['ty_le_trung']}) · sót {t['sot']} · box {t['box']} "
          f"({t['box_moi_anh']} / ảnh) · thừa {t['thua']} · box trên 2 ảnh không lỗi {t['box_anh_khong_loi']} · GPT {kq['usd_gpt']} USD")
    for ma, k in kq["theo_anh"].items():
        print(f"  {ma}: điểm lỗi {k['diem_loi']} · trúng {k['trung']} · box {k['box']} {k['theo_nguon']} · thừa {k['thua']}")


def ve():
    from PIL import Image, ImageDraw
    SL.OUT = OUT
    d = _nap_diem()
    nh = json.loads((SL._lo_dir(LO) / "nhap.json").read_text(encoding="utf-8"))
    kq = json.loads((OUT / "ket_qua.json").read_text(encoding="utf-8"))
    fig = OUT / "figs"
    fig.mkdir(parents=True, exist_ok=True)
    mau = {"gpt_v23": (255, 140, 0), "hydro1": (0, 160, 255)}
    for ma, a in sorted(d["anh"].items()):
        im = Image.open(SL.KHO / a["path"]).convert("RGB")
        dr = ImageDraw.Draw(im)
        for b in nh["box"]:
            if b["frame"] == ma:
                dr.rectangle(b["points"], outline=mau.get(b["nguon"], (255, 255, 0)), width=4)
        for p in a["diem"]:
            c = (0, 220, 0) if p["loai"] == "loi" else (220, 0, 220)
            dr.ellipse([p["x"] - 12, p["y"] - 12, p["x"] + 12, p["y"] + 12], outline=c, width=5)
        k = kq["theo_anh"][ma]
        dr.rectangle([0, 0, 900, 44], fill=(0, 0, 0))
        dr.text((10, 10), f"{ma}  trung {k['trung']}/{k['diem_loi']}  box {k['box']}  thua {k['thua']}", fill=(255, 255, 255))
        im.thumbnail((1200, 1200))
        im.save(fig / f"{ma}.jpg", quality=88)
    print(f"[ALN-030] hình: {fig}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("buoc", choices=["chay", "ve"])
    a = ap.parse_args()
    {"chay": chay, "ve": ve}[a.buoc]()
