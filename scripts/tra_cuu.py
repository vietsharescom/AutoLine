"""CA-053 (Andy Tin #1778: "claude không nhớ những gì đã làm — phải xem trong báo cáo trước khi phát biểu").
Tra MỌI hồ sơ đã làm theo từ khoá TRƯỚC khi trả lời / đề xuất: sổ cái (tiêu đề SC) · QĐ nguồn · README EXP (dòng Status + tiêu đề)
· báo cáo RPT · Sổ đặc tính V3 (YAML) · DATASET_TABLE (bộ nhãn + kết quả cũ).

    python scripts/tra_cuu.py deposit abrasion          # mọi từ khoá phải có (AND), không phân biệt hoa thường
    python scripts/tra_cuu.py "welded" --max 40
"""
import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SO_CAI = ROOT / "docs/records/Andy_Note/Main reports/SO_CAI_AUTOLINE.md"


def _co(t, kws):
    t = t.lower()
    return all(k in t for k in kws)


def tra(kws, mx=25):
    kws = [k.lower() for k in kws]
    out = []
    if SO_CAI.exists():                                   # 1. sổ cái — tiêu đề mục SC + 2 dòng đầu
        L = SO_CAI.read_text(encoding="utf-8").splitlines()
        for i, l in enumerate(L):
            if l.startswith("### SC-") and _co(" ".join(L[i:i + 3]), kws):
                out.append(("SỔ CÁI", l[4:200]))
    for p in sorted((ROOT / "docs/records/source").glob("*.md"), reverse=True):   # 2. QĐ / lời Andy
        t = p.read_text(encoding="utf-8", errors="ignore")
        if _co(t, kws):
            out.append(("QĐ / NGUỒN", f"{p.name} — {t.splitlines()[0][2:160] if t else ''}"))
    for d in sorted((ROOT / "experiments").glob("ALN-EXP-*"), reverse=True):     # 3. thử nghiệm
        r = d / "README.md"
        if r.exists():
            t = r.read_text(encoding="utf-8", errors="ignore")
            if _co(t, kws):
                st = next((l for l in t.splitlines() if "Status:" in l), "")
                m = re.search(r"Status:\s*([^|]+)", st)
                out.append(("THỬ NGHIỆM", f"{d.name} — {m.group(1).strip()[:90] if m else ''}"))
    for r in sorted((ROOT / "docs/records/reports").glob("ALN-RPT-*/**/*.md"), reverse=True):   # 4. báo cáo
        t = r.read_text(encoding="utf-8", errors="ignore")
        if _co(t, kws):
            out.append(("BÁO CÁO", r.relative_to(ROOT).as_posix()[:160]))
    for p in sorted((ROOT / "configs/ref018_v3").glob("*.yaml")):                # 5. sổ đặc tính
        n = sum(_co(l, kws) for l in p.read_text(encoding="utf-8").splitlines())
        if n:
            out.append(("SỔ ĐẶC TÍNH V3", f"{p.name}: {n} dòng"))
    ds = ROOT / "data/DATASET_TABLE.md"                                            # 6. dữ liệu
    if ds.exists():
        n = [l[:160] for l in ds.read_text(encoding="utf-8").splitlines() if l.startswith("|") and _co(l, kws)]
        out += [("DATASET_TABLE", x) for x in n[:5]]
    nhom = {}
    for k, v in out:
        nhom.setdefault(k, []).append(v)
    for k, vs in nhom.items():
        print(f"== {k} ({len(vs)})")
        for v in vs[:mx]:
            print("  ", v)
        if len(vs) > mx:
            print(f"   … +{len(vs) - mx}")
    if not out:
        print("không thấy — vẫn nói rõ 'chưa tìm thấy trong hồ sơ', không khẳng định chưa làm")
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("tu_khoa", nargs="+")
    ap.add_argument("--max", type=int, default=25)
    a = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    tra(a.tu_khoa, a.max)
