"""Grok phản biện (Andy Tin #1811) — ưu tiên 2, 0 USD, phân tích lại tệp ĐÃ LƯU (AIMS E4: báo cáo, không phải EXP mới):
trên CÙNG box (RPT-030 ∩ EXP-118 ∩ EXP-095), nhãn Andy v5: GPT zero-shot cũ (tên tự do → DT04) · máy EXP-118 (DINOv2 logistic, bỏ-1-video)
· chữ ký đặc tính LOVO (feature_card_v2_lovo) — ai đúng lớp nào, và khi GPT sai thì nguồn kia đúng bao nhiêu (bổ sung nhau không).

    python scripts/so_nguon_goi_lop.py → in bảng + ghi experiments/ALN-EXP-134_…/so_nguon_goi_lop.json
"""
import csv
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from autoline.ten_lop import quy_doi  # noqa: E402

E = ROOT / "experiments/ALN-EXP-134_20261115_GPT_GOI_TEN_NHAP_B"
V5 = {"long scratch": "LONG_SCRATCH", "scratch": "LONG_SCRATCH", "deposit": "DEPOSIT", "abrasion": "ABRASION"}
M118 = {"scratch": "LONG_SCRATCH", "deposit": "DEPOSIT", "abrasion": "ABRASION"}


def main():
    gpt = {x["ID"]: quy_doi(x["ten_gpt_goc"]) for x in csv.DictReader(open(ROOT / "docs/records/reports/ALN-RPT-030_20261106_BANG_QUAN_SAT_TEN_GPT/danh_dau_andy_v3_20261107.csv", encoding="utf-8-sig"))}
    may = {b["id"]: (M118.get(b["du_doan"], b["du_doan"]), V5.get(b["lop"], b["lop"])) for b in json.loads((ROOT / "runs/ALN-EXP-118/ket_qua.json").read_text(encoding="utf-8"))["box"]}
    fc = json.loads((E / "feature_card_v2_lovo.json").read_text(encoding="utf-8"))["the"]
    sig = {}
    for k, t in fc.items():
        x = sorted(t["khop_lop"].items(), key=lambda kv: -(kv[1]["khop"] / max(kv[1]["tong"], 1)))
        sig[k] = x[0][0] if x and x[0][1]["khop"] else "KHONG_KHOP"
    ids = sorted(set(gpt) & set(may) & set(sig))
    lop = Counter(may[i][1] for i in ids)
    ra = {"n_box": len(ids), "lop": dict(lop), "theo_lop": {}, "bo_sung": {}}
    for L in ("LONG_SCRATCH", "DEPOSIT", "ABRASION"):
        s = [i for i in ids if may[i][1] == L]
        g = sum(gpt[i] == L for i in s); m = sum(may[i][0] == L for i in s); f = sum(sig[i] == L for i in s)
        gs = [i for i in s if gpt[i] != L]
        ra["theo_lop"][L] = {"n": len(s), "gpt_cu": g, "may_exp118": m, "chu_ky_lovo": f}
        ra["bo_sung"][L] = {"gpt_sai": len(gs), "trong_do_may_dung": sum(may[i][0] == L for i in gs), "trong_do_chu_ky_dung": sum(sig[i] == L for i in gs),
                            "gpt_dung_may_sai": sum(1 for i in s if gpt[i] == L and may[i][0] != L)}
    (E / "so_nguon_goi_lop.json").write_text(json.dumps(ra, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"box chung {len(ids)} · {dict(lop)}")
    print("lớp | n | GPT cũ đúng | máy EXP-118 đúng | chữ ký LOVO đúng | GPT sai → máy đúng | GPT sai → chữ ký đúng | GPT đúng mà máy sai")
    for L, v in ra["theo_lop"].items():
        b = ra["bo_sung"][L]
        print(f"{L} | {v['n']} | {v['gpt_cu']} | {v['may_exp118']} | {v['chu_ky_lovo']} | {b['trong_do_may_dung']} / {b['gpt_sai']} | {b['trong_do_chu_ky_dung']} / {b['gpt_sai']} | {b['gpt_dung_may_sai']}")


if __name__ == "__main__":
    main()
