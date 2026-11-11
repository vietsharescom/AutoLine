"""ALN-REF-018 — điền 3 cột TIÊU CHUẨN HYDRO · TIÊU CHUẨN LINEVUE · TIÊU CHUẨN TỔNG HỢP (AutoLine) vào configs/tieu_chuan_ky_thuat.yaml
(Andy phiên 35: "bổ sung trong bảng đặc tính kỹ thuật cột tiêu chuẩn hydro, cột tiêu chuẩn linevue và cột tiêu chuẩn tổng hợp").

Dòng lớp có thẻ (the_lop/<lop>.json, khối v3) → sinh TỰ ĐỘNG; chạy lại sau mỗi lần sinh thẻ:
    python docs/records/references/ALN-REF-018/tc_3_cot.py && python scripts/tieu_chuan.py
Luật mỗi bộ (cùng luật EXP-067 §2): đặc tính là DẤU HIỆU NHẬN DẠNG khi vết ↔ nền AUC ≥ 0,70 (theo hướng) và cận dưới KTC 95 % > 0,60.
Cột tổng hợp = kết luận AutoLine của thẻ (CHUNG → 1 chuẩn · RIÊNG → ghi theo bộ · cỡ lệch 2 bộ → ghi riêng).
Dòng không có thẻ (hình dạng, bề mặt nền, cặp nhầm) → điền tay trong YAML; script KHÔNG đụng tới.
Mọi số TẠM tới khi chia gold Hydro (ALN-025).
"""
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
YAML = ROOT / "configs/tieu_chuan_ky_thuat.yaml"
THE = {"T2-03": "deposit", "T2-01": "long_scratch", "T2-04": "welded_strand", "T2-02": "crushed", "T2-08": "abrasion"}
CO = ("dien_tich_toi_soi2", "rong_soi", "dai_soi")
# Dòng không có thẻ — điền tay từ báo cáo EXP (nguồn ghi trong ô); sửa ở đây rồi chạy lại.
TAY = {
 "T2-06": {"hydro": "15 vết (EXP-070 / 071). Khe hở tối chạy DỌC sợi, lệch ≈ 3° (v4: bent 3,1° vs broken 13,4°, AUC 0,92 [0,76]); vs spaced: đáy khe tối G4 AUC 0,84 [0,72] + khe không đều G5 0,80. Mức light < 1 sợi / important > 1 sợi (Hydro S1) — CHƯA đo được (cần mask từng sợi)",
           "linevue": "— không có mẫu", "tong_hop": "Dùng chuẩn Hydro (chỉ Hydro, LineVue chưa kiểm) · 28 % vết chồng lấn spaced → cờ người xem · TẠM tới ALN-025"},
 "T2-05": {"hydro": "31 vết (EXP-070 §4d). Có khe tối (9 / 31): khe CẮT xiên / ngang sợi, lệch ≈ 13° (vs bent AUC 0,92). Không khe (22 / 31): lòi mép ~10 · đầu sợi sáng ~6 · lỗ tối nhỏ ~4 · mờ 2 — CHƯA có số (ALN-241)",
           "linevue": "— không có mẫu", "tong_hop": "Dùng chuẩn Hydro (chỉ Hydro) · broken không khe tối → cờ người xem · TẠM tới ALN-025"},
 "T2-07": {"hydro": "81 vết (EXP-071). Khe ĐỀU + không thấy đáy tối (vs bent: G4 0,84 [0,72] · G5 0,80 · logistic 0,87); khung một lớp G4 0,92",
           "linevue": "— (Andy1011 2 ảnh, không box)", "tong_hop": "Dùng chuẩn Hydro (chỉ Hydro) · spaced / bent chồng lấn → cờ người xem · TẠM tới ALN-025"},
 "T2-S0": {"hydro": "EXP-077: 600 cửa sổ / 120 khung — coh 1,02 (0,96–1,08) · cạnh 1,02 (0,95–1,10) · nhám 1,03 (0,95–1,10) · chênh sáng +0,5 (−3,6–+4,2) · bóng mịn 0,14 (0,09–0,21) · chấm 0,33 (0–1,32) / sợi² · chấm nền 8 px, đỏ / nâu hơn (Δa* +2,8)",
           "linevue": "139 cửa sổ / 25 ảnh pilot — coh 1,00 (0,99–1,02) · cạnh 1,01 (0,79–1,27) · nhám 1,06 (0,92–1,20) · chênh sáng +5,4 (−3,7–+21,8) · bóng mịn 0,12 (0,03–0,41) · chấm 0,17 (0–2,05) / sợi² · chấm nền 8 px, tối hơn (ΔL* −49)",
           "tong_hop": "Cùng bộ đặc tính + cùng cách đo; dải 'bình thường' RIÊNG từng bộ (nền Hydro đều hơn 2–5 lần) · chấm nền 2 bộ cùng cỡ 8 px → ngưỡng chấm đặt theo px · đếm chấm còn lẫn khe sợi (cần bỏ khe) · TẠM"},
 "T2-S16": {"hydro": "Chấm nền 8 px, đỏ / nâu hơn LineVue (Δa* +2,8, AUC 0,71); 30 % chấm nền qua 0,014 sợi² → ngưỡng cũ KHÔNG dùng cho Hydro · deposit ↔ chấm CHƯA khép (EXP-073)",
            "linevue": "Deposit vết tối lớn nhất 0,074 sợi² vs mốc 0,007 sợi² (18 vết, ngưỡng chọn trên chính mẫu) → deposit ≥ 0,014 sợi² và rộng ≥ 0,07 sợi; 9 % chấm nền qua",
            "tong_hop": "CHƯA — so deposit ↔ chấm nền cùng đơn vị (vết đơn, px) sau khi bỏ khe sợi, cả 2 bộ (EXP-073) · đang khép theo lớp deposit"},
 "T2-S17": {"hydro": "Phá vân coh welded 0,67 vs deposit 0,94 (AUC 0,90 [0,81]); coh + cạnh ≥ 1,35: welded 12 / 17 · deposit nhầm 2 / 39 (EXP-075 khối v3)",
            "linevue": "Welded 2 vết — chỉ mô tả (coh 0,71); deposit gốc / overheat 0 / 18 bị gọi welded; ca khối thô Andy1011 2 / 5 gọi welded (chờ Andy)",
            "tong_hop": "Dùng chuẩn Hydro (coh + cạnh), kiểm LineVue khi có thêm welded · ngưỡng chọn trên mẫu → lạc quan · TẠM tới ALN-025"},
}


def so(x, nd=2):
    return f"{x:.{nd}f}".replace(".", ",")


def dau_hieu(m, bo):
    a = m.get(f"auc_{bo}")
    if not a:
        return None
    v = a["auc"]
    lo, hi = a["ktc95"]
    manh, cd, huong = (v, lo, ">") if v >= 0.5 else (1 - v, 1 - hi, "<")
    if manh >= 0.70 and cd > 0.60:
        t = m[bo]
        return f"{m['ten']} vết {huong} nền: {so(t['trung_vi'])} [{so(t['p10'])}–{so(t['p90'])}] (AUC {so(manh)})"
    return None


def mo_ta_co(d, bo):
    p = []
    for m in d["moi"]:
        if m["dac_tinh"] in CO and m.get(bo):
            t = m[bo]
            p.append(f"{m['ten']} {so(t['trung_vi'])} [{so(t['p10'])}–{so(t['p90'])}]")
    return " · ".join(p)


def cot(lop):
    d = json.loads((HERE / "the_lop" / f"{lop}.json").read_text(encoding="utf-8"))
    out = {}
    for bo, ten in (("hydro", "Hydro"), ("linevue", "LineVue")):
        n = d["n_vet"].get(ten, 0)
        if not n:
            out[bo] = "— không có mẫu"
            continue
        dh = [x for x in (dau_hieu(m, bo) for m in d["moi"]) if x]
        out[bo] = (f"{n} vết (khối v3). Dấu hiệu: " + ("; ".join(dh) if dh else "CHƯA có đặc tính đạt (AUC ≥ 0,70)") +
                   f". Cỡ (sợi): {mo_ta_co(d, bo)}")
    chung = [m["ten"] for m in d["moi"] if str(m.get("ket_luan_autoline", "")).startswith("CHUNG")]
    rh = [m["ten"] for m in d["moi"] if str(m.get("ket_luan_autoline", "")).startswith("RIÊNG Hydro")]
    rl = [m["ten"] for m in d["moi"] if str(m.get("ket_luan_autoline", "")).startswith("RIÊNG LineVue")]
    lech = any("lệch 2 bộ" in str(m.get("ket_luan_autoline", "")) for m in d["moi"] if m["dac_tinh"] in CO)
    p = [("CHUNG 1 chuẩn: " + ", ".join(chung)) if chung else "CHƯA có đặc tính chung 2 bộ"]
    if rh:
        p.append("riêng Hydro: " + ", ".join(rh))
    if rl:
        p.append("riêng LineVue: " + ", ".join(rl))
    if lech:
        p.append("cỡ vết lệch 2 bộ → ghi riêng từng bộ (cách vẽ / độ phân giải)")
    out["tong_hop"] = " · ".join(p) + " · TẠM tới ALN-025"
    return out


def ghi(text, rid, c):
    """Chèn / thay 3 khoá tc_* ngay sau 'id: <rid>,' trên dòng mở của mục."""
    v = {k: c[k].replace('"', "'") for k in c}
    chen = f' tc_hydro: "{v["hydro"]}", tc_linevue: "{v["linevue"]}", tc_tong_hop: "{v["tong_hop"]}",'
    pat = re.compile(r"(\{id: " + re.escape(rid) + r",)( tc_hydro: \"[^\"]*\", tc_linevue: \"[^\"]*\", tc_tong_hop: \"[^\"]*\",)?")
    t, n = pat.subn(lambda m: m.group(1) + chen, text, count=1)
    assert n == 1, rid
    return t


def main():
    t = YAML.read_text(encoding="utf-8")
    for rid, lop in THE.items():
        t = ghi(t, rid, cot(lop))
        print(rid, lop, "ok")
    for rid, c in TAY.items():
        t = ghi(t, rid, c)
        print(rid, "tay ok")
    YAML.write_text(t, encoding="utf-8")


if __name__ == "__main__":
    main()
