"""P2 (RPT-046 V2 · DOUBLE_CHECK_COPILOT §6 · Andy Tin #1494 "làm cho xong v2"): từ điển đặc tính REF-018 V3.

  python scripts/ref018_tu_dien.py        # sinh configs/ref018_v3/feature_dictionary.yaml + đóng dấu machine_spec.yaml

Không đo lại, không đổi số. Việc làm:
1. Truy nguồn phép đo từng dòng: V2 cột "Nguồn" có mã T2-… → tieu_chuan_ky_thuat.yaml `tai_lieu` (script .py / json) → `nguon_phep_do`.
2. Xếp mỗi dòng vào 1 HỌ CÔNG THỨC (cách tính khác nhau dù cùng tên) + mã khái niệm F-ID (bỏ tiền tố z_).
3. `cong_thuc_version` = "<họ>:<script>@<commit ngắn>" khi truy được script đã commit; không truy được → null + lý do.
4. `bat_dinh` = p10 / p50 / p90 + n tách cột khi chữ V2 ghi rõ "p10 / p50 / p90"; còn lại giữ chữ (`dai`), ghi `bat_dinh_dang: chu`.
5. Cảnh báo: cùng khái niệm nhiều họ công thức → không so / không dùng chung ngưỡng giữa họ (vd coh: z ↔ lần ↔ z MAD video).
"""
import re
import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from autoline import ref018_v3 as v3  # noqa: E402
from autoline import tieu_chuan  # noqa: E402

DICT = v3.DIR / "feature_dictionary.yaml"

# Họ công thức — cách tính số (định nghĩa 1 lần). Script chính = nơi sinh số.
HO = {
    "z6_nen_box": {"ten": "z so 6 cửa sổ nền cáp lành cùng khung (khảo sát đủ ALN-278)",
                   "cong_thuc": "z = (giá trị trong vùng vết − trung vị 6 cửa sổ nền) ÷ độ lệch nền; vùng = mask chuyên gia (Hydro) / box (LineVue)",
                   "script": ["scripts/do_lop_day_du.py", "scripts/thong_ke_chi_tieu.py", "scripts/so_cung_thuoc_box.py"]},
    "z_mad_video": {"ten": "z tương đối so nền cùng video (EXP-095)",
                    "cong_thuc": "z = (giá trị − trung vị nền cùng video) ÷ MAD nền cùng video (video < 10 cửa sổ nền → cả nguồn)",
                    "script": ["experiments/ALN-EXP-095_20261112_BAN_DO_DAC_TRUNG_DEPOSIT_HYDRO/thong_ke.py"]},
    "ti_so_nen": {"ten": "tỉ số vết ÷ nền (≈ 1 = như nền) — khối v3 / bề mặt",
                  "cong_thuc": "tỉ số = giá trị vùng vết ÷ giá trị nền cùng ảnh",
                  "script": ["docs/records/references/ALN-REF-018/dac_tinh_be_mat.py"]},
    "lab_tuyet_doi": {"ten": "Lab tuyệt đối / chênh Lab (ΔL*, C*)", "cong_thuc": "ΔL* = L* vết − L* nền (CIELAB); C* = √(a*² + b*²)",
                      "script": []},
    "hinh_hoc_soi": {"ten": "hình học theo đơn vị sợi (dài · rộng · góc · diện tích)",
                     "cong_thuc": "đo trên box / mask, chia bề rộng sợi tại chỗ (sợi, sợi², độ so trục sợi)", "script": []},
    "ti_le_vung": {"ten": "tỉ lệ pixel trong vùng (0–1)", "cong_thuc": "số pixel đạt điều kiện ÷ số pixel vùng", "script": []},
    "luat": {"ten": "luật gộp nhiều đặc tính", "cong_thuc": "xem README thí nghiệm", "script": []},
    "vet_tru_vanh": {"ten": "chênh vết − vành 1 sợi (chuỗi Stage 0 / QĐ 372, EXP-141 B0a)",
                     "cong_thuc": "giá trị trong mask vết SAM 3 (crop + zoom trong box ∩ dải cáp) − giá trị vành rộng 1 sợi quanh vết; đơn vị theo sợi; 16 chỉ tiêu d_* (do_full_v5)",
                     "script": ["experiments/ALN-EXP-140_20261116_NGUONG_VET_THEO_GOOD_ANOMALY/do_vet_v4.py"]},
    "muc": {"ten": "ngưỡng mức chuyên gia Hydro (Tin #1418 / QĐ 290)",
            "cong_thuc": "đặc tính đo trên box / mask chuyên gia, ngưỡng Youden giữa 2 mức, KTC theo video",
            "script": ["docs/records/reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/V1_CAY_LOP/khao_sat_muc_do.py"]},
}
# T2 → script riêng (tai_lieu .py trong tieu_chuan_ky_thuat.yaml) khi có
LY_DO_KHONG_SCRIPT = "chưa truy được script sinh số (số nằm trong tài liệu chuẩn / thẻ lớp) — đo lại có script ở V5 / V7"


def _commit(p):
    try:
        h = subprocess.run(["git", "log", "-1", "--format=%h", "--", p], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    except OSError:
        h = ""
    return h or None


def _ho(f, t2):
    fid, dv = f["feature_id"], str(f.get("don_vi") or "")
    ma = fid.split(".", 1)[1]
    if f.get("vai_tro") == "muc_do":
        return "muc"
    if ma == "luat_scratch":
        return "luat"
    if ma.startswith("d_"):                      # EXP-141 B0a (QĐ 378): họ vết − vành của chuỗi Stage 0
        return "vet_tru_vanh"
    if ma == "dai_rong_mask":
        return "hinh_hoc_soi"
    if "MAD nền cùng video" in dv:
        return "z_mad_video"
    if any("KHAO_SAT_SCRATCH_HYDRO" in p for p in (f.get("nguon_phep_do") or [])):
        return "z6_nen_box"
    if dv.startswith("lần") or "MAD" in dv:
        return "ti_so_nen"
    if dv == "Lab":
        return "lab_tuyet_doi"
    if dv.startswith("tỉ lệ"):
        return "ti_le_vung"
    return "hinh_hoc_soi"


def _khai_niem(fid):
    ma = fid.split(".", 1)[1]
    if ma.startswith("muc_"):
        ma = ma.split(".", 1)[1]
    return re.sub(r"^(z_|d_)", "", ma)               # z_ = họ z · d_ = họ vết − vành (cùng khái niệm)


def _bat_dinh(s):
    t = str(s.get("dai") or "")
    m = re.search(r"p10 / p50 / p90:?\s*([-\d.,]+)\s*/\s*([-\d.,]+)\s*/\s*([-\d.,]+)", t)
    out = {"n": s.get("n")}
    if m:
        out.update({k: float(v.replace(",", ".")) for k, v in zip(("p10", "p50", "p90"), m.groups())})
        out["dang"] = "so"
    else:
        out["dang"] = "chu" if t else "khong_co"
    return out


def giu_muc_tay(out: dict, p: Path) -> dict:
    """ALN-354: giữ các mục cấp ngoài cùng KHÔNG do bộ sinh tạo (vd `chuan_anh` QĐ 341, sheet DT02) khi ghi lại tệp."""
    if not p.exists():
        return out
    cu = yaml.safe_load(p.read_text(encoding="utf-8")) or {}
    return {**out, **{k: v for k, v in cu.items() if k not in out}}


def main():
    t2_rows = {r["id"]: r for r in yaml.safe_load(open(ROOT / "configs/tieu_chuan_ky_thuat.yaml", encoding="utf-8"))["dong"]}
    v2_nguon = {(r["Lớp"], r["Mã"]): str(r["Nguồn"] or "") for r in tieu_chuan.doc_bang_chinh()}
    m = yaml.safe_load(open(v3.MACHINE, encoding="utf-8"))
    commits = {}
    khai_niem = {}
    for f in m["features"]:
        v2 = f.get("v2") or {}
        goc = v2_nguon.get((v2.get("lop"), v2.get("ma")), "")
        t2 = (re.search(r"T2-(?!K1)[A-Z]*\d+", goc) or [None])[0]   # T2-K1 = mã khảo sát scratch, không phải dòng tieu_chuan
        ho = _ho(f, t2)
        # nguồn phép đo: thêm tài liệu / script của T2 (truy vết)
        npd = list(f.get("nguon_phep_do") or [])
        if t2 and t2 in t2_rows:
            for p in t2_rows[t2].get("tai_lieu") or []:
                if p not in npd:
                    npd.append(p)
        for p in list(npd):                      # json → script cùng tên (vd dac_tinh_be_mat.json → .py)
            if p.endswith(".json") and (ROOT / (p[:-5] + ".py")).exists() and p[:-5] + ".py" not in npd:
                npd.append(p[:-5] + ".py")
            if "ALN-EXP-096_" in p and p.endswith("README.md"):
                k = str(Path(p).parent / "kiem_luat.py").replace("\\", "/")
                if (ROOT / k).exists() and k not in npd:
                    npd.append(k)
        f["nguon_phep_do"] = npd
        f["ma_t2"] = t2
        scripts = [p for p in npd if p.endswith(".py")] or HO[ho]["script"]
        scripts = [p for p in scripts if (ROOT / p).exists()]
        for p in scripts:
            commits.setdefault(p, _commit(p))
        kn = _khai_niem(f["feature_id"])
        fid_kn = khai_niem.setdefault(kn, f"F{len(khai_niem) + 1:03d}")
        f["f_id"] = fid_kn
        f["ho_cong_thuc"] = ho
        if ho == "muc" and f.get("cong_thuc_version"):            # dòng mức đã có version từ khao_sat_muc_do.py
            pass
        elif scripts and all(commits[p] for p in scripts):
            f["cong_thuc_version"] = f"{ho}:" + " + ".join(f"{p.split('/')[-1]}@{commits[p]}" for p in scripts)
        else:
            f["cong_thuc_version"] = None
            f["ly_do_chua_version"] = LY_DO_KHONG_SCRIPT if not scripts else "script chưa commit"
        if f.get("cong_thuc_version"):
            f.pop("ly_do_chua_version", None)
        for k in v3.NGUON:
            f["theo_nguon"][k]["bat_dinh"] = _bat_dinh(f["theo_nguon"][k])
    # từ điển
    tu = {}
    for f in m["features"]:
        kn = _khai_niem(f["feature_id"])
        e = tu.setdefault(f["f_id"], {"f_id": f["f_id"], "khai_niem": kn, "ten": f["ten"], "bien_the": {}, "dong": []})
        e["dong"].append(f["feature_id"])
        b = e["bien_the"].setdefault(f["ho_cong_thuc"], {"don_vi": set(), "cong_thuc_version": set()})
        b["don_vi"].add(str(f.get("don_vi")))
        b["cong_thuc_version"].add(str(f.get("cong_thuc_version")))
    for e in tu.values():
        for b in e["bien_the"].values():
            b["don_vi"] = sorted(b["don_vi"])
            b["cong_thuc_version"] = sorted(b["cong_thuc_version"])
        e["canh_bao"] = (f"cùng khái niệm '{e['khai_niem']}' có {len(e['bien_the'])} họ công thức "
                         f"({', '.join(e['bien_the'])}) — không so / không dùng chung ngưỡng giữa họ; chọn 1 họ khi đo lại V5 / V7"
                         if len(e["bien_the"]) > 1 else None)
    out = {"ref": "ALN-REF-018 V3 — Từ điển đặc tính (Feature Dictionary)", "phien_ban": "0.1", "ngay": "2026-11-14",
           "trang_thai_tai_lieu": "Andy Tin #1494 'làm cho xong v2' — P2; máy sinh từ machine_spec, không đo lại",
           "muc_dich": ("Một khái niệm đo = một mã F; mỗi cách tính (họ công thức) ghi 1 lần + script + commit. "
                        "Cùng tên mà khác họ → không so được giữa lớp / nguồn (vd coh scratch z ↔ coh crushed lần)."),
           "ho_cong_thuc": {k: {"ten": v["ten"], "cong_thuc": v["cong_thuc"], "script": v["script"]} for k, v in HO.items()},
           "tu_dien": list(tu.values())}
    out = giu_muc_tay(out, DICT)
    DICT.write_text(yaml.safe_dump(out, allow_unicode=True, sort_keys=False, width=200), encoding="utf-8")
    m["phien_ban"] = "0.2"
    m["ngay"] = "2026-11-14"
    v3.MACHINE.write_text(yaml.safe_dump(m, allow_unicode=True, sort_keys=False, width=200), encoding="utf-8")
    nv = sum(1 for f in m["features"] if f.get("cong_thuc_version"))
    print(f"từ điển: {len(tu)} khái niệm F · {sum(1 for e in tu.values() if e['canh_bao'])} khái niệm nhiều họ công thức · "
          f"cong_thuc_version {nv} / {len(m['features'])}")
    for e in tu.values():
        if e["canh_bao"]:
            print(" ", e["f_id"], e["canh_bao"])


if __name__ == "__main__":
    main()
