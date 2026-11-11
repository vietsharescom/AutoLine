"""QĐ 225 / 227 (Andy phiên 34: "code làm xong đã có so sánh với LineVue đã có chưa … tổng hợp lại thành chung scratch cho AutoLine"
→ "vậy thì viết vào cho đủ"): TỔNG HỢP THẺ LỚP AutoLine sau mỗi thử nghiệm.

Mỗi lớp 1 thẻ (Markdown + JSON) trong docs/records/references/ALN-REF-018/the_lop/<lop>.md:
  A. Số CŨ (cách đo cũ — box / pixel v2–v3, chưa chuẩn hoá bóng): trích nguyên các dòng tiêu chuẩn liên quan (chỉ đối chiếu).
  B. Số MỚI (vết pixel, cùng thước 2 bộ): mỗi đặc tính → Hydro trung vị [p10–p90] · LineVue trung vị [p10–p90] · AUC vết ↔ nền
     từng bộ · kết luận EXP (CHUẨN CHUNG / RIÊNG / KHÔNG DÙNG) · **kết luận AutoLine** (chung → dùng 1 chuẩn; riêng → ghi theo bộ;
     lệch lớn giữa 2 bộ (trung vị khác > 2 lần hoặc p10–p90 không chồng) → "lệch — xem cách vẽ / camera").
  C. Mức light / important (Hydro): AUC theo đặc tính (dùng số đã đo, không đo thêm).
  D. 4 số box ↔ pixel (nếu EXP có).
Nguồn kết quả: runs/ALN-EXP-067/<lop>/ket_qua.json (EXP-067 / 069) · runs/ALN-EXP-070/ket_qua.json (EXP-070, chỉ Hydro).
Chạy: python docs/records/references/ALN-REF-018/the_lop.py deposit ["long scratch" …]. CPU, giây, 0 USD.
"""
import json
import sys
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
OUT = HERE / "the_lop"
# dòng tiêu chuẩn cũ liên quan mỗi lớp (id trong configs/tieu_chuan_ky_thuat.yaml)
DONG_CU = {
    "deposit": ["T2-03", "T2-S10", "T2-S13", "T2-S16", "T2-S17"],
    "long scratch": ["T2-01", "T2-S7", "T2-S15", "T2-S14"],
    "welded strand": ["T2-04", "T2-S11", "T2-S17"],
    "abrasion": ["T2-08", "T2-S12"],
    "crushed": ["T2-02", "T2-S12"],
    "spaced strand": ["T2-07"],
    "bent strand": ["T2-06"],
    "broken strand": ["T2-05"],
}
TEN = {"dien_tich_toi_soi2": "diện tích tối (sợi²)", "rong_soi": "rộng (sợi)", "dai_soi": "dài (sợi)", "tl_tb": "tỉ lệ tương phản",
       "vet_tren_box": "vết / box", "dL": "ΔL* (âm = tối)", "C_vet": "C* độ màu", "da": "Δa*", "db": "Δb*", "coh": "coh (≤ 1 = phá vân)",
       "canh": "cạnh", "do_nham": "nhám", "khoi_toi": "khối tối", "chenh_sang": "chênh sáng", "do_toi_lom": "tối lõm",
       "do_sang_noi": "sáng nổi", "bao_hoa": "bão hoà", "bong_min": "bóng mịn"}


def _tk(m):
    return f"{m['trung_vi']} [{m['p10']}–{m['p90']}]" if m else "—"


def _auc(a):
    return f"{a['auc']} [{a['ktc95'][0]}–{a['ktc95'][1]}]" if a else "—"


def ket_luan_autoline(d, h, l, kl_exp):
    """chung / riêng / lệch — từ kết luận EXP + so phân bố 2 bộ."""
    if h and l:
        a, b = h["trung_vi"], l["trung_vi"]
        lech = (b != 0 and a != 0 and (max(abs(a), abs(b)) / max(1e-9, min(abs(a), abs(b))) > 2 or a * b < 0)) \
            or h["p90"] < l["p10"] or l["p90"] < h["p10"]
    else:
        lech = False
    if kl_exp == "CHUẨN CHUNG":
        return "CHUNG" + (" (tách được cả 2 bộ nhưng mức khác — ngưỡng theo bộ)" if lech else " — 1 chuẩn")
    if kl_exp and kl_exp.startswith("RIÊNG"):
        return kl_exp + (" · lệch 2 bộ" if lech else "")
    if kl_exp in ("KHÔNG DÙNG", "YẾU"):
        return kl_exp
    return "chỉ mô tả" + (" · lệch 2 bộ (xem cách vẽ / camera)" if lech else "")


def the(lop, nguon="runs/ALN-EXP-067", hau_to=""):
    tc = {r["id"]: r for r in yaml.safe_load((ROOT / "configs/tieu_chuan_ky_thuat.yaml").read_text(encoding="utf-8"))["dong"]}
    f = ROOT / nguon / lop.replace(" ", "_") / "ket_qua.json"
    if not f.exists():
        raise SystemExit(f"chưa có kết quả: {f}")
    k = json.loads(f.read_text(encoding="utf-8"))
    H, L = k.get("Hydro", {}), k.get("LineVue", {})
    dong = []
    for d in TEN:
        h, l = H.get("mo_ta", {}).get(d), L.get("mo_ta", {}).get(d)
        if not h and not l:
            continue
        kl = k.get("ket_luan", {}).get(d)
        dong.append({"dac_tinh": d, "ten": TEN[d], "hydro": h, "linevue": l, "auc_hydro": H.get("auc_vet_nen", {}).get(d),
                     "auc_linevue": L.get("auc_vet_nen", {}).get(d), "ket_luan_exp": kl, "ket_luan_autoline": ket_luan_autoline(d, h, l, kl)})
    out = {"lop": lop, "nguon": str(f.relative_to(ROOT)), "n_vet": {"Hydro": H.get("n_vet"), "LineVue": L.get("n_vet")},
           "cu": {i: {"ten": tc[i]["ten"], "thong_so": tc[i]["thong_so"], "nguong": tc[i]["nguong"]} for i in DONG_CU.get(lop, []) if i in tc},
           "moi": dong, "muc_hydro": H.get("auc_important_light", {}), "bon_so": k.get("bon_so", {})}
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"{lop.replace(' ', '_')}{hau_to}.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    md = [f"# Thẻ lớp AutoLine — {lop}", "",
          f"Nguồn số mới: `{out['nguon']}` · vết: Hydro {out['n_vet']['Hydro']} · LineVue {out['n_vet']['LineVue']} · sinh bởi `the_lop.py` (QĐ 225 / 227). "
          "Ngưỡng TẠM tới khi chia gold Hydro (ALN-025).", "",
          "## A. Số CŨ (cách đo cũ — chỉ đối chiếu, không phải chuẩn)", "", "| Dòng | Tên | Thông số cũ |", "|---|---|---|"]
    for i, c in out["cu"].items():
        md.append(f"| {i} | {c['ten']} | {str(c['thong_so'])[:400]} |")
    md += ["", "## B. Số MỚI — vết pixel, cùng thước 2 bộ", "",
           "| Đặc tính | Hydro trung vị [p10–p90] | LineVue trung vị [p10–p90] | AUC vết ↔ nền Hydro | AUC LineVue | Kết luận EXP | **Kết luận AutoLine** |",
           "|---|---|---|---|---|---|---|"]
    for r in dong:
        md.append(f"| {r['ten']} | {_tk(r['hydro'])} | {_tk(r['linevue'])} | {_auc(r['auc_hydro'])} | {_auc(r['auc_linevue'])} | "
                  f"{r['ket_luan_exp'] or '—'} | {r['ket_luan_autoline']} |")
    md += ["", "## C. Mức light ↔ important (Hydro, AUC — > 0,5: important cao hơn)", "", "| Đặc tính | AUC | n (important / light) |", "|---|---|---|"]
    for d, a in out["muc_hydro"].items():
        md.append(f"| {TEN.get(d, d)} | {a['auc']} | {a['n'][0]} / {a['n'][1]} |")
    md += ["", "## D. 4 số box ↔ pixel", "", "```", json.dumps(out["bon_so"], ensure_ascii=False, indent=1), "```", ""]
    (OUT / f"{lop.replace(' ', '_')}{hau_to}.md").write_text("\n".join(md), encoding="utf-8")
    print("thẻ:", OUT / f"{lop.replace(' ', '_')}.md", "·", len(dong), "đặc tính")
    return out


if __name__ == "__main__":
    v2 = "--khoiv2" in sys.argv   # phiên 34: số đo khối vùng pixel (EXP-068 §4c) → thẻ chính; bản khối cũ giữ hậu tố _khoi_cu
    v3 = "--khoiv3" in sys.argv   # phiên 35: khối v3 (lan viền + cắt đúng box, QĐ 231) → thẻ chính; bản v2 giữ hậu tố _khoi_v2
    for lop in ([a for a in sys.argv[1:] if not a.startswith("--")] or ["deposit"]):
        if v3:
            the(lop, "runs/ALN-EXP-067_khoiv2", "_khoi_v2")
            the(lop, "runs/ALN-EXP-067_khoiv3", "")
        else:
            the(lop, "runs/ALN-EXP-067_khoiv2" if v2 else "runs/ALN-EXP-067", "" if v2 else "_khoi_cu")
