"""ALN-EXP-000 bo sung (Andy tin #92): bang Excel khao sat tung anh / cum / video (LineVue) va tung box / khung / vet (Hydro).
Chi doc data/raw (khong sua). Cum LineVue = cung luat eda0.py (anh co 'anomaly', cach <= 30 so khung trong 1 video).
Chay: python experiments/ALN-EXP-000_20261029_EDA_0/bo_sung/bang_khao_sat.py
"""
import json
import re
import statistics as st
import sys
from collections import Counter, defaultdict
from pathlib import Path

import cv2
import numpy as np
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

EXP = Path(__file__).resolve().parents[1]
ROOT = EXP.parents[1]
sys.path.insert(0, str(EXP))
from eda0 import HY_NAME, LV_FR, LV_VID, clusters, dhash  # noqa: E402  cung dinh nghia voi EDA-0

GAP = 30          # nguong cum chot o EXP-000 T2
NEAR = 6          # dHash <= 6 = gan trung (EXP-000 T4)
SKIP = {"old_defect_folder"}  # khong phai video (EXP-000 config bo_qua_nhom)
OUT = EXP / "bo_sung" / "ALN-EXP-000_KHAO_SAT_BOX_VET.xlsx"


def lv_rows():
    root = ROOT / "data/raw/linevue"
    man = json.loads((root / "manifest_sha256.json").read_text(encoding="utf-8"))
    sha = {t["path"]: t["sha256"] for t in man["tep"]}
    dup = Counter(sha.values())
    rows = []
    for p in sorted(root.rglob("*.jpg")):
        rel = p.relative_to(root).as_posix()
        v, f = LV_VID.search(p.name), LV_FR.search(p.name)
        img = cv2.imdecode(np.frombuffer(p.read_bytes(), np.uint8), cv2.IMREAD_GRAYSCALE)
        rows.append({"tep": rel, "video": v.group(1), "khung": int(f.group(1)), "co": p.parent.name,
                     "dh": dhash(img) if img is not None else None, "sha_trung": dup[sha[rel]] - 1})
    return rows


def lv_tables(rows):
    by_vid = defaultdict(list)
    for r in rows:
        by_vid[r["video"]].append(r)
    cum_rows, vid_rows = [], []
    for v in sorted(by_vid):
        rs = sorted(by_vid[v], key=lambda r: (r["khung"], r["co"]))
        prev = None
        for r in rs:  # so voi anh lien truoc trong cung video (moi co)
            r["cach_khung_truoc"] = None if prev is None else r["khung"] - prev["khung"]
            r["hamming_truoc"] = None if prev is None or r["dh"] is None or prev["dh"] is None else bin(r["dh"] ^ prev["dh"]).count("1")
            prev = r
        an = [r for r in rs if r["co"] == "anomaly"]
        good_fr = sorted(r["khung"] for r in rs if r["co"] == "good")
        ids = clusters([r["khung"] for r in an], GAP)
        for r, c in zip(an, ids):
            r["cum"] = f"{v}#{c}"
        groups = defaultdict(list)
        for r, c in zip(an, ids):
            groups[c].append(r)
        last_end = None
        for c in sorted(groups):
            g = groups[c]
            a, b = g[0]["khung"], g[-1]["khung"]
            good_in = sum(a <= x <= b for x in good_fr)
            good_between = None if last_end is None else sum(last_end < x < a for x in good_fr)
            near = sum(1 for r in g[1:] if r["hamming_truoc"] is not None and r["hamming_truoc"] <= NEAR)
            if last_end is None:
                tach = "cụm đầu video"
            elif good_between:
                tach = "có ảnh good chen giữa"
            else:
                tach = "không có ảnh good giữa — chưa biết cùng hay khác vết"
            cum_rows.append([v, f"{v}#{c}", c, a, b, b - a, len(g), good_in, None if last_end is None else a - last_end,
                             good_between, tach, near, g[len(g) // 2]["tep"], "không" if v not in SKIP else "loại khỏi 107 (không phải video)"])
            last_end = b
        n_cl = max(ids, default=0)
        khe = sum(1 for x in cum_rows if x[0] == v and x[10].startswith("không có ảnh good"))
        fr = [r["khung"] for r in rs]
        hm = [r["hamming_truoc"] for r in rs if r["hamming_truoc"] is not None]
        vid_rows.append([v, len(rs), len(an), len(good_fr), 0, min(fr), max(fr), n_cl, khe,
                         sum(h <= NEAR for h in hm), round(sum(h <= NEAR for h in hm) / len(hm), 3) if hm else None,
                         sum(1 for r in rs if r["sha_trung"]),
                         "không phải video — không tính 107" if v in SKIP else ("chỉ có anomaly → cụm không tin được" if not good_fr else
                                                                                 ("chỉ có good" if not an else ""))])
    return cum_rows, vid_rows


def hy_tables():
    root = ROOT / "data/raw/cableinspect_ad"
    imgs, boxes = {}, []
    for n in (1, 2, 3):
        d = json.loads((root / f"cable_{n}.json").read_text(encoding="utf-8"))
        cats = {c["id"]: c["name"] for c in d["categories"]}
        for im in d["images"]:
            m = HY_NAME.search(im["file_name"])
            imgs[(n, im["id"])] = {"tep": im["file_name"], "video": f"C{m.group(1)}_{m.group(2)}{m.group(3)}",
                                   "mat": m.group(2), "khung": int(m.group(4)), "box": 0, "vet": set()}
        for a in d["annotations"]:
            at = a.get("attributes", {})
            k = (n, a["image_id"])
            vet = f"C{n}:{at.get('anomaly_id')}"
            im = imgs[k]
            im["box"] += 1
            im["vet"].add(vet)
            x, y, w, h = a["bbox"]
            boxes.append([n, im["video"], im["khung"], im["tep"], vet, at.get("anomaly_id"), cats[a["category_id"]],
                          at.get("gradation"), round(x, 1), round(y, 1), round(w, 1), round(h, 1), round(min(w, h), 1)])
    vet = defaultdict(lambda: {"lop": set(), "box": 0, "khung": set(), "vv": defaultdict(list), "muc": set()})
    for b in boxes:
        v = vet[b[4]]
        v["lop"].add(b[6]); v["box"] += 1; v["muc"].add(str(b[7]))
        v["khung"].add((b[1], b[2])); v["vv"][b[1]].append(b[2])
    vet_rows, vv_rows = [], []
    for key in sorted(vet, key=lambda s: (s.split(":")[0], s)):
        v = vet[key]
        per = {vid: sorted(set(fs)) for vid, fs in v["vv"].items()}
        vet_rows.append([key, ", ".join(sorted(v["lop"])), ", ".join(sorted(v["muc"])), v["box"], len(v["khung"]), len(per),
                         ", ".join(sorted({vid.split("_")[1][0] for vid in per})), ", ".join(sorted(per)),
                         st.median([len(f) for f in per.values()])])
        for vid in sorted(per):
            fs = per[vid]
            steps = Counter(b - a for a, b in zip(fs, fs[1:]))
            vv_rows.append([key, vid, fs[0], fs[-1], len(fs), len(v["vv"][vid]),
                            ", ".join(f"{s}×{c}" for s, c in steps.most_common()) or "-",
                            ", ".join(map(str, fs))])
    khung_rows = [[i["video"], i["khung"], i["tep"], i["box"], len(i["vet"]), "; ".join(sorted(i["vet"])) or "sạch"]
                  for i in sorted(imgs.values(), key=lambda i: (i["video"], i["khung"]))]
    vid = defaultdict(lambda: [0, 0, 0, set()])
    for i in imgs.values():
        r = vid[i["video"]]
        r[0] += 1; r[1] += bool(i["box"]); r[2] += i["box"]; r[3] |= i["vet"]
    vid_rows = [[k, r[0], r[1], r[0] - r[1], r[2], len(r[3])] for k, r in sorted(vid.items())]
    return boxes, khung_rows, vet_rows, vv_rows, vid_rows, imgs


def dist(values):
    c = Counter(values)
    tot = sum(c.values())
    acc = 0
    out = []
    for k in sorted(c):
        acc += c[k]
        out.append([k, c[k], round(c[k] / tot, 3), round(acc / tot, 3)])
    return out


HEAD = Font(bold=True, color="FFFFFF")
FILL = PatternFill("solid", fgColor="2F6F5E")
WARN = PatternFill("solid", fgColor="FCE4D6")


def sheet(wb, name, header, rows, note=None, widths=None, warn_col=None, warn_prefix=None):
    ws = wb.create_sheet(name)
    r0 = 1
    if note:
        ws.cell(1, 1, note).font = Font(italic=True)
        r0 = 3
    for j, h in enumerate(header, 1):
        c = ws.cell(r0, j, h)
        c.font, c.fill = HEAD, FILL
        c.alignment = Alignment(wrap_text=True, vertical="top")
    for i, row in enumerate(rows, r0 + 1):
        for j, val in enumerate(row, 1):
            ws.cell(i, j, val)
        if warn_col is not None and isinstance(row[warn_col], str) and row[warn_col].startswith(warn_prefix):
            for j in range(1, len(header) + 1):
                ws.cell(i, j).fill = WARN
    ws.freeze_panes = ws.cell(r0 + 1, 2)
    ws.auto_filter.ref = f"A{r0}:{get_column_letter(len(header))}{r0 + len(rows)}"
    for j, h in enumerate(header, 1):
        ws.column_dimensions[get_column_letter(j)].width = (widths or {}).get(j, max(10, min(40, len(h) + 2)))
    return ws


def main():
    lv = lv_rows()
    cum_rows, lv_vid = lv_tables(lv)
    boxes, hy_khung, hy_vet, hy_vv, hy_vid, imgs = hy_tables()

    vids = [r for r in lv_vid if r[0] not in SKIP]
    n_cum = sum(r[7] for r in vids)
    n_khe = sum(r[8] for r in vids)
    hm = [r["hamming_truoc"] for r in lv if r["hamming_truoc"] is not None]
    assert n_cum == 107, n_cum                     # khop EXP-000 T2
    assert len(lv) == 2241 and len(boxes) == 3864  # khop thẻ DS / EXP-000

    wb = Workbook()
    ws = wb.active
    ws.title = "DOC_TRUOC"
    lines = [
        ("ALN-EXP-000 bổ sung — bảng khảo sát LineVue + Hydro (Andy tin #92, 2026-10-29). Số đo V0 từ data/raw; script: bo_sung/bang_khao_sat.py", True),
        ("", False),
        ("TỔNG LINEVUE (ALN-DS-003)", True),
        (f"Ảnh: {len(lv)} — thư mục anomaly {sum(r['co'] == 'anomaly' for r in lv)} · good {sum(r['co'] == 'good' for r in lv)}", False),
        (f"Nhóm: {len(lv_vid)} (17 video + old_defect_folder không phải video)", False),
        ("Box: 0 — LineVue trong AutoLine CHƯA CÓ NHÃN BOX (nhãn v1.5 của LVL không nhập, QĐ 10). Không đếm được box / vết LineVue cho tới khi vẽ mới (FID-002).", False),
        (f"Cụm anomaly @ {GAP} khung: {n_cum} (+{sum(r[7] for r in lv_vid if r[0] in SKIP)} ở old_defect_folder, không tính)", False),
        (f"  trong đó {n_khe} cụm tách khỏi cụm trước mà KHÔNG có ảnh good nằm giữa (khách không trích khung đoạn đó) → chưa biết là vết khác hay cùng vết; khe nhỏ (vd 50 khung) dễ là cùng vết", False),
        (f"Cặp ảnh liền kề (cùng video) gần trùng dHash ≤ {NEAR}: {sum(h <= NEAR for h in hm)} / {len(hm)} = {sum(h <= NEAR for h in hm) / len(hm):.1%}", False),
        (f"Ảnh trùng byte (sha256) với ảnh khác: {sum(1 for r in lv if r['sha_trung'])}", False),
        ("", False),
        ("CỤM LÀ GÌ — ĐỌC KỸ", True),
        ("Cụm = các ảnh khách để trong thư mục 'anomaly', cùng video, số khung cách nhau ≤ 30. Cụm KHÔNG phải vết đã xác nhận:", False),
        ("  • thư mục anomaly / good là cờ của khách, không phải đáp án (SRS-DATA-014; LVL: 103 / 114 ảnh good đã vẽ có vết)", False),
        ("  • một cụm có thể chứa nhiều vết; một vết có thể bị tách thành 2 cụm nếu khách bỏ trống khung (cột 'Lý do tách' ở LV_cum)", False),
        ("  • video chỉ có anomaly (ni_20/22/46/47/49): không có ảnh good nào để biết chỗ nào là cáp sạch", False),
        ("", False),
        ("TỔNG HYDRO (ALN-DS-002, CableInspect-AD)", True),
        (f"Khung: {len(imgs)} · khung có box {sum(1 for i in imgs.values() if i['box'])} · khung sạch {sum(1 for i in imgs.values() if not i['box'])}", False),
        (f"Box: {len(boxes)} · vết (cáp, anomaly_id): {len(hy_vet)} · lượt vết–video: {len(hy_vv)} · video: {len(hy_vid)}", False),
        (f"Vết có mặt ở ≥ 3 video (cùng vết quay lại nhiều lượt): {sum(1 for r in hy_vet if r[5] >= 3)} / {len(hy_vet)} → chia tập theo VẾT, không theo video / lượt", False),
        (f"Khung / (vết, video): trung vị {st.median([r[4] for r in hy_vv])} — số khung một vết hiện trong MỘT lượt quay", False),
        ("", False),
        ("CÁC SHEET", True),
        ("LV_video — mỗi video 1 dòng · LV_cum — mỗi cụm 1 dòng (tô cam = không có ảnh good giữa hai cụm) · LV_anh — mỗi ảnh 1 dòng", False),
        ("HY_video · HY_vet — mỗi vết 1 dòng · HY_vet_video — mỗi (vết, video) · HY_khung — mỗi khung · HY_box — mỗi box", False),
        ("PHAN_BO — bảng phân bố số nguyên (thay cho histogram EXP-000)", False),
    ]
    for i, (t, b) in enumerate(lines, 1):
        ws.cell(i, 1, t).font = Font(bold=b)
    ws.column_dimensions["A"].width = 150

    sheet(wb, "LV_video", ["Video", "Ảnh", "Ảnh anomaly", "Ảnh good", "Box (chưa có nhãn)", "Khung đầu", "Khung cuối",
                           f"Cụm @{GAP}", "Cụm tách không có ảnh good giữa", f"Cặp liền kề gần trùng (≤{NEAR})", "Tỉ lệ gần trùng",
                           "Ảnh trùng sha", "Ghi chú"], lv_vid, widths={1: 20, 13: 36}, warn_col=12, warn_prefix="chỉ có anomaly")
    sheet(wb, "LV_cum", ["Video", "Mã cụm", "Cụm số", "Khung đầu", "Khung cuối", "Độ dài (khung)", "Ảnh anomaly",
                         "Ảnh good nằm trong cụm", "Cách cụm trước (khung)", "Ảnh good giữa cụm trước và cụm này", "Lý do tách",
                         f"Ảnh gần trùng ảnh trước (≤{NEAR})", "Ảnh giữa cụm (để mở xem)", "Tính vào 107?"], cum_rows,
          note="Cụm = ảnh thư mục anomaly cùng video cách nhau ≤ 30 số khung. KHÔNG phải vết đã xác nhận. Tô cam = tách khỏi cụm trước mà không có ảnh good nằm giữa (chưa biết cùng hay khác vết).",
          widths={1: 20, 2: 24, 11: 40, 13: 70}, warn_col=10, warn_prefix="không có ảnh good")
    sheet(wb, "LV_anh", ["Tệp", "Video", "Khung", "Thư mục (cờ khách)", "Cụm", "Cách ảnh trước (khung)",
                         "Hamming dHash với ảnh trước", f"Gần trùng ảnh trước (≤{NEAR})", "Số bản trùng sha", "Box"],
          [[r["tep"], r["video"], r["khung"], r["co"], r.get("cum", ""), r["cach_khung_truoc"], r["hamming_truoc"],
            "có" if r["hamming_truoc"] is not None and r["hamming_truoc"] <= NEAR else "", r["sha_trung"], "chưa có nhãn"]
           for r in sorted(lv, key=lambda r: (r["video"], r["khung"]))], widths={1: 70, 2: 20, 5: 24})
    sheet(wb, "HY_video", ["Video (cáp_mặt+lượt)", "Khung", "Khung có box", "Khung sạch", "Box", "Vết"], hy_vid)
    sheet(wb, "HY_vet", ["Vết (cáp:anomaly_id)", "Lớp", "Mức (gradation)", "Box", "Khung (cộng mọi video)", "Số video",
                         "Mặt", "Các video", "Khung / video (trung vị)"], hy_vet, widths={2: 30, 8: 40})
    sheet(wb, "HY_vet_video", ["Vết", "Video", "Khung đầu", "Khung cuối", "Số khung", "Số box", "Bước khung × lần",
                               "Danh sách khung"], hy_vv, widths={7: 22, 8: 80})
    sheet(wb, "HY_khung", ["Video", "Khung", "Tệp", "Số box", "Số vết", "Vết"], hy_khung, widths={3: 50, 6: 40})
    sheet(wb, "HY_box", ["Cáp", "Video", "Khung", "Tệp", "Vết", "anomaly_id", "Lớp", "Mức", "x", "y", "w", "h",
                         "Cạnh ngắn (px)"], boxes, widths={4: 50, 7: 22})

    ws = wb.create_sheet("PHAN_BO")
    blocks = [
        ("Hydro: khung / vết (cộng mọi video)", [r[4] for r in hy_vet]),
        ("Hydro: số video / vết", [r[5] for r in hy_vet]),
        ("Hydro: khung / (vết, video) — trong 1 lượt quay", [r[4] for r in hy_vv]),
        ("Hydro: box / khung có vết", [r[3] for r in hy_khung if r[3]]),
        ("Hydro: vết / khung có vết", [r[4] for r in hy_khung if r[4]]),
        ("LineVue: ảnh anomaly / cụm (107 cụm, không gồm old_defect_folder)", [r[6] for r in cum_rows if r[0] not in SKIP]),
        ("LineVue: cụm / video", [r[7] for r in vids if r[2]]),
    ]
    col = 1
    for title, vals in blocks:
        ws.cell(1, col, title).font = Font(bold=True)
        for j, h in enumerate(["Giá trị", "Số lượng", "Tỉ lệ", "Cộng dồn"]):
            c = ws.cell(2, col + j, h)
            c.font, c.fill = HEAD, FILL
        for i, row in enumerate(dist(vals), 3):
            for j, v in enumerate(row):
                ws.cell(i, col + j, v)
        ws.column_dimensions[get_column_letter(col)].width = 12
        col += 5
    OUT.parent.mkdir(parents=True, exist_ok=True)
    wb.save(OUT)
    print(json.dumps({"xlsx": str(OUT.relative_to(ROOT)), "lv_anh": len(lv), "cum": n_cum, "cum_khe": n_khe,
                      "hy_box": len(boxes), "hy_vet": len(hy_vet), "hy_vet_video": len(hy_vv)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
