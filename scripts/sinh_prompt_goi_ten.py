"""Andy Tin #1805 ("ok cấu trúc này"): sinh prompt GPT CLASSIFICATION v2 (ô 16 lưu đồ) TỪ Sổ đặc tính V3 — không viết tay.
Cấu trúc 6 phần (Tin #1801 / #1802, theo kết quả RPT-013 · RPT-027 · RPT-028 · EXP-017):
  1 vai trò + bối cảnh ảnh + hồ sơ cáp (bề rộng sợi)        ← DT01
  2 nhiệm vụ + luật (mỗi box đúng 1 lớp, không vẽ lại, không bỏ box)
  3 Class Card: danh sách lớp ĐÓNG + định nghĩa · dấu hiệu · không nhầm · định nghĩa âm · thang mức   ← DT03 / DT03b
  4 cặp lớp dễ nhầm + chỉ tiêu phân biệt                    ← DT08
  5 (chỉ biến thể B) cách đọc Feature Card — số do MÁY đo, không hỏi GPT tự đánh giá thuộc tính   ← DT07
  6 đầu ra: JSON schema strict — `lop` enum bắt buộc + `mo_ta` tự do (tiếng Anh) → máy quy đổi qua từ điển DT04, lệch lớp → cờ CONFLICT
Khoá: prompt_version + sha từng phần + sha Spec Pack nguồn.

    python scripts/sinh_prompt_goi_ten.py              → configs/prompts/goi_ten_v2.yaml + goi_ten_v2.schema.json
    python scripts/sinh_prompt_goi_ten.py --ban 2.1    → configs/prompts/goi_ten_v2_1.yaml (schema dùng chung v2)
v2.1 (Andy Tin #1835, sau EXP-134 v1.1 báo cáo §4.5): BỎ thang mức (Severity) khỏi Class Card — dòng "no-defect rộng < 0,25 sợi"
GPT đọc thành luật loại lỗi (93 / 126 lý do NON_DEFECT). Mức nặng không cần cho việc gọi lớp; giữ nguyên mọi phần khác (SRS-CS-004).
"""
import argparse
import hashlib
import json
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from autoline.spec_pack import build, view  # noqa: E402

OUT = ROOT / "configs/prompts/goi_ten_v2.yaml"
SCHEMA = ROOT / "configs/prompts/goi_ten_v2.schema.json"
VERSION = "2.0.0"
L0_KHAC = ["NON_DEFECT", "UNCERTAIN"]


def _sha(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


def main(ban="2.0"):
    global OUT, VERSION
    co_muc = ban == "2.0"
    if not co_muc:
        OUT, VERSION = ROOT / "configs/prompts/goi_ten_v2_1.yaml", "2.1.0"
    pack, _ = build()
    cc = yaml.safe_load((ROOT / "configs/taxonomy/canonical_classes_v0.1.yaml").read_text(encoding="utf-8"))
    enum = [n["id"] for n in cc["nodes"] if n["tang"] == "L2"]                  # 8 lớp lỗi + OTHER
    enum_full = enum + L0_KHAC
    lop = {L["node"]: L for L in pack["lop"]}

    p1 = ("You inspect close-up video frames of an overhead high-voltage power cable (a robot moves along the cable; the cable runs along the image). "
          "Image 1 = full view; machine-proposed boxes are drawn and numbered B1, B2, …; the following images are zoomed crops of each box in the same order. "
          "Sizes are given in STRANDS: one strand on this cable is about {soi_px} px wide (cable profile).")
    p2 = ("For EACH box choose exactly ONE label from the closed list below. Do not redraw boxes, do not skip boxes, do not invent new label names. "
          "If the box shows no cable defect choose NON_DEFECT; if the evidence is not enough choose UNCERTAIN.")
    dong = []
    for node in enum:
        L = lop.get(node) or {}
        t = L.get("thang_muc") or {}
        s = f"- {node}: {L.get('dinh_nghia') or ''}. Signs: {L.get('dau_hieu') or ''}"
        if L.get("khong_nham_voi"):
            kn = L["khong_nham_voi"]
            s += ". Not to confuse with: " + ("; ".join(map(str, kn)) if isinstance(kn, list) else str(kn))
        if L.get("dinh_nghia_am"):
            s += f". NOT this class when: {L['dinh_nghia_am']}"
        if co_muc and any(t.values()):
            s += f". Severity: no-defect {t.get('khong_loi') or '—'} | light {t.get('nhe') or '—'} | clear {t.get('ro') or '—'} | severe {t.get('nang') or '—'}"
        dong.append(s)
    dong.append("- NON_DEFECT: not a cable defect (dust / mold, glare with intact strand texture, shadow, normal gap between strands, accessory, outside cable).")
    dong.append("- UNCERTAIN: not enough evidence to choose.")
    p3 = "Closed label list (AutoLine class tree v" + str(cc["taxonomy_version"]) + "):\n" + "\n".join(dong)
    cap = [f"- {r['muc']}: {r['so']}" for r in view("V3_cap_lop_kho") if str(r.get("code") or "").startswith("cap_lop.LineVue")]
    cap += [f"- {r['muc']}: {r['so']}" for r in view("V3_cap_lop_kho")
            if r["muc"].startswith(("deposit ↔ welded", "crushed ↔ welded", "bent strand ↔ broken", "crushed ↔ deposit", "welded ↔ deposit"))]
    p4 = ("Easily confused pairs and the measured cue that separates them (AUC, direction; measured on past data, guidance only):\n" + "\n".join(cap[:14]))
    p5 = ("A Feature Card is given per box: values are MEASURED BY THE MACHINE (z = how many background spreads the defect differs from healthy cable in the same video; "
          "widths in strands). Each value lists its feature_id, threshold, evidence tier (1 = checked on this customer's images, 2 = checked on another cable, "
          "3 = severity only, 4 = provisional). No value is a proven decision rule: use them as supporting evidence, decide from what you SEE, and list the feature_id you relied on.")
    p6 = ("Answer JSON only, following the schema: candidate_id ('B<n>'), lop (one label from the list), mo_ta (free short description in ENGLISH, your own words, ≤ 120 chars), "
          "do_tin (0–1), feature_ids (feature_id you relied on, empty list if none), ly_do (short reason).")
    phan = {"1_vai_tro": p1, "2_nhiem_vu": p2, "3_class_card": p3, "4_cap_lop_kho": p4, "5_feature_card": p5, "6_dau_ra": p6}
    he_A = "\n\n".join(phan[k] for k in ("1_vai_tro", "2_nhiem_vu", "3_class_card", "4_cap_lop_kho", "6_dau_ra"))
    he_B = "\n\n".join(phan[k] for k in ("1_vai_tro", "2_nhiem_vu", "3_class_card", "4_cap_lop_kho", "5_feature_card", "6_dau_ra"))
    schema = {"type": "object", "additionalProperties": False, "required": ["ket_qua"], "properties": {"ket_qua": {"type": "array", "items": {
        "type": "object", "additionalProperties": False, "required": ["candidate_id", "lop", "mo_ta", "do_tin", "feature_ids", "ly_do"],
        "properties": {"candidate_id": {"type": "string"}, "lop": {"type": "string", "enum": enum_full}, "mo_ta": {"type": "string"},
                       "do_tin": {"type": "number"}, "feature_ids": {"type": "array", "items": {"type": "string"}}, "ly_do": {"type": "string"}}}}}}
    d = {"ten": "GPT CLASSIFICATION — gọi tên box (ô 16 lưu đồ)", "prompt_version": VERSION,
         "nguon": {"spec_pack_sha256": pack["sha256"], "cay_lop": cc["taxonomy_version"], "sinh_bang": "scripts/sinh_prompt_goi_ten.py",
                   "sheet": "DT01 · DT03 / DT03b · DT07 · DT08 · DT04 (Sổ đặc tính V3)"},
         "bien_the": {"A": "ảnh sạch: phần 1–4 + 6 (không Feature Card)", "B": "A + phần 5 + Feature Card từng box trong user (EXP-134 A1)"},
         "user_mau": "Image has {n} boxes: {B1, B2, …}.  [B: + 'Feature Card per box:' + 1 dòng / box]",
         "kiem_cheo": "mo_ta → autoline.ten_lop.kiem_cheo(lop, mo_ta): lớp suy từ mô tả ≠ lop đã chọn → cờ CONFLICT_REVIEW (Verification 4b)",
         "lop_enum": enum_full, "phan": phan, "phan_sha256": {k: _sha(v) for k, v in phan.items()},
         "system_A": he_A, "system_B": he_B, "sha256_A": _sha(he_A), "sha256_B": _sha(he_B), "schema": SCHEMA.name}
    OUT.write_text(yaml.safe_dump(d, allow_unicode=True, sort_keys=False, width=200), encoding="utf-8")
    if co_muc:
        SCHEMA.write_text(json.dumps(schema, ensure_ascii=False, indent=1), encoding="utf-8")
    elif json.loads(SCHEMA.read_text(encoding="utf-8")) != schema:
        raise SystemExit("schema v2.1 khác v2 — không dùng chung được")
    print(f"ghi {OUT.relative_to(ROOT)} v{VERSION} · A {len(he_A)} ký tự · B {len(he_B)} ký tự · {len(enum_full)} nhãn · sha A {d['sha256_A'][:12]}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--ban", choices=["2.0", "2.1"], default="2.0")
    main(ap.parse_args().ban)
