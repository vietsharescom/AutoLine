"""QĐ 342 (Andy Tin #1779 "làm ngay"): nhập số ĐÃ ĐO (EXP-095 · 069 · 070 · 075 …) đang nằm trong CHỮ (cột `nguong` / `dai`)
lên cột `auc` · `n` · `chieu` · `vung_do` của Sổ đặc tính V3 (`configs/ref018_v3/machine_spec.yaml`). KHÔNG đo mới, KHÔNG đổi số.

Luật:
- auc: số sau chữ "AUC" trong `nguong` / `dai` của đúng nguồn (hydro / linevue); n: "(N vết)" hoặc "N vết".
- vung_do chỉ điền khi biết chắc từ README: họ `z_mad_video` = EXP-095 §3.1 → Hydro `mask_nguoi` (mask seg; thiếu mask → lõi box)
  · LineVue `pixel_lech_nen` (khối pixel trong box). Dòng khác thiếu vùng đo → giữ trống (vẫn CANDIDATE), ghi lý do.
- `nhan_luc_do`: EXP-095 LineVue = nhóm Andy v2 (12/11, TRƯỚC nhãn v5 QĐ 284) → cờ "đo lại box đổi lớp v3 → v5".
- trạng thái: CANDIDATE → MEASURED khi đủ n + vùng đo + nguồn phép đo (src/autoline/ref018_v3.trang_thai_toi_da); quyền theo QUYEN_TOI_DA.
- Đánh dấu `nhap_tu_chu: QĐ 342` để truy vết.

    python scripts/nhap_so_cu_vao_so.py [--thu]      # --thu: chỉ in, không ghi
"""
import argparse
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from autoline import ref018_v3 as v3  # noqa: E402

P = ROOT / "configs/ref018_v3/machine_spec.yaml"
COMMENT = "# QĐ 337 / AIMS §13.2 D7 (15/11): kết quả EXP đo đặc tính — bằng chứng vào sổ, kể cả KHÔNG ĐẠT (sheet F_ket_qua_exp)"
R_AUC = re.compile(r"AUC\s*([0-9]+(?:[.,][0-9]+)?)")
R_N = re.compile(r"\((\d+)\s*vết\)|(\d+)\s*vết")
R_CHIEU = re.compile(r"chiều\s*([<>])\s*nền")
NHAN_LV_095 = "nhóm Andy v2 (EXP-095, 12/11 — trước nhãn v5 QĐ 284; box đổi lớp v3 → v5 cần đo lại)"


def main(thu=False):
    m = yaml.safe_load(P.read_text(encoding="utf-8"))
    log = []
    for f in m["features"]:
        z = str(f.get("cong_thuc_version") or "").startswith("z_mad_video")
        for k in ("hydro", "linevue"):
            s = f["theo_nguon"].get(k) or {}
            t = " ".join(str(s.get(x) or "") for x in ("nguong", "dai"))
            ma = R_AUC.search(t)
            if s.get("auc") in (None, "") and ma:
                s["auc"] = float(ma.group(1).replace(",", "."))
                mn = R_N.search(t)
                if s.get("n") in (None, "") and mn:
                    s["n"] = int(mn.group(1) or mn.group(2))
                if not f.get("chieu"):
                    mc = R_CHIEU.search(t)
                    if mc:
                        f["chieu"] = mc.group(1)
                if not s.get("vung_do") and z:
                    s["vung_do"] = "mask_nguoi" if k == "hydro" else "pixel_lech_nen"
                    s["vung_do_suy"] = False
                if z and k == "linevue":
                    s["nhan_luc_do"] = NHAN_LV_095
                s["nhap_tu_chu"] = "QĐ 342 (15/11) — số chép từ chữ cùng ô, không đo mới"
                log.append((f["feature_id"], k, s.get("auc"), s.get("n"), s.get("vung_do")))
        cu = f["trang_thai"]
        if cu == "CANDIDATE" and v3.trang_thai_toi_da(f) == "MEASURED":
            f["trang_thai"] = "MEASURED"
            f["quyen_dung"] = v3.QUYEN_TOI_DA["MEASURED"]
            log.append((f["feature_id"], "→ MEASURED", "", "", ""))
    for x in log:
        print(" | ".join(map(str, x)))
    up = sum(1 for x in log if x[1] == "→ MEASURED")
    print(f"nhập {len(log) - up} ô nguồn · lên MEASURED {up} dòng")
    if not thu:
        txt = yaml.safe_dump(m, allow_unicode=True, sort_keys=False, width=200)
        txt = txt.replace("\nket_qua_exp:", f"\n{COMMENT}\nket_qua_exp:", 1)
        P.write_text(txt, encoding="utf-8")
        print(f"ghi {P.relative_to(ROOT)} → chạy: python scripts/ref018_v3.py --excel")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--thu", action="store_true")
    main(ap.parse_args().thu)
