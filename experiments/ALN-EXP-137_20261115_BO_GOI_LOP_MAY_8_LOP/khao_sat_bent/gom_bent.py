"""Andy Tin #1851 — gom TOÀN BỘ mẫu BENT Hydro để xem chi tiết (0 USD, chỉ đọc ảnh + nhãn chuyên gia, không train, không GPT).
Mỗi vết (anomaly_id) 1 hàng: mọi box BENT của vết (≤ 12 ô / hàng, rải đều theo khung), ghi cáp · khung · mức (light / important) · cỡ box theo sợi.
Kèm: máy C3 / C5 / GPT M1 gọi vết đó là gì (EXP-137 v1.2, cáp quen) · bảng xlsx từng box.
    python experiments/ALN-EXP-137_…/khao_sat_bent/gom_bent.py → tam_bent_*.jpg + bent_tung_box.xlsx
"""
import ast
import json
from collections import defaultdict
from pathlib import Path

import cv2
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
HY = ROOT / "data/raw/cableinspect_ad"
SOI_HY = 33.0                       # sợi Hydro TẠM (EXP-070 / 071) — chỉ để quy cỡ box ra "sợi", mô tả
O = 220                             # cạnh ô
MAX_O = 12
NG = {"spaced strand": "SPACED", "deposit": "DEPOSIT", "broken strand": "BROKEN", "crushed": "CRUSHED", "long scratch": "SCRATCH",
      "welded strand": "WELDED", "bent strand": "BENT", "uncertain": "UNC"}


def main():
    box = []
    for cap in (1, 2, 3):
        d = json.loads((HY / f"cable_{cap}.json").read_text(encoding="utf-8"))
        cat = {c["id"]: c["name"] for c in d["categories"]}
        im = {i["id"]: i["file_name"] for i in d["images"]}
        for a in d["annotations"]:
            if cat[a["category_id"]] != "bent strand":
                continue
            at = a["attributes"] if isinstance(a["attributes"], dict) else ast.literal_eval(a["attributes"])
            b = a["bbox"] if isinstance(a["bbox"], list) else ast.literal_eval(a["bbox"])
            box.append({"cap": cap, "vet": f"C{cap}:{at.get('anomaly_id')}", "tep": im[a["image_id"]], "box": [float(v) for v in b],
                        "muc": at.get("gradation"), "xoay": at.get("rotation")})
    dd = json.loads((ROOT / "runs/ALN-EXP-137/du_doan_v12.json").read_text(encoding="utf-8"))
    j = {i: k for k, i in enumerate(dd["ids"])}
    goi = {}
    for i in dd["ids"]:
        if i.endswith("|bent strand"):
            k = j[i]
            goi[i.split("|")[0]] = {"C3": dd["cum:C3_ca_hai"][k], "C5": dd["cum:C5_hai_tang"][k], "GPT": dd["GPT_M1"][k],
                                    "C3_cap_la": dd["bo1cap:C3_ca_hai"][k]}
    theo = defaultdict(list)
    for b in box:
        theo[b["vet"]].append(b)
    V = sorted(theo, key=lambda v: (goi.get(v, {}).get("C3") == "bent strand", v))     # vết máy gọi SAI lên trước
    print(f"BENT: {len(box)} box · {len(V)} vết")
    # tấm ảnh: 1 hàng / vết
    hang = []
    for v in V:
        L = sorted(theo[v], key=lambda b: b["tep"])
        chon = [L[i] for i in np.linspace(0, len(L) - 1, min(MAX_O, len(L))).astype(int)]
        o_list = []
        for b in chon:
            img = cv2.imdecode(np.fromfile(str(HY / b["tep"]), np.uint8), cv2.IMREAD_COLOR)
            x, y, w, h = map(int, b["box"]); m = int(max(w, h) * 0.25) + 8
            c = img[max(0, y - m):y + h + m, max(0, x - m):x + w + m].copy()
            cv2.rectangle(c, (x - max(0, x - m), y - max(0, y - m)), (x - max(0, x - m) + w, y - max(0, y - m) + h), (52, 104, 235), 2)
            s = O / max(c.shape[:2]); c = cv2.resize(c, None, fx=s, fy=s)
            t = np.full((O, O, 3), 255, np.uint8); t[:c.shape[0], :c.shape[1]] = c
            cv2.putText(t, Path(b["tep"]).stem[-6:] + (" I" if b["muc"] == "important" else ""), (4, O - 6), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (0, 0, 200), 1)
            o_list.append(t)
        while len(o_list) < MAX_O:
            o_list.append(np.full((O, O, 3), 255, np.uint8))
        g = goi.get(v, {})
        nhan = np.full((O, 260, 3), 255, np.uint8)
        dong = [v, f"{len(theo[v])} box · cap {theo[v][0]['cap']}", f"may C3: {NG.get(g.get('C3'), '?')}", f"may C5: {NG.get(g.get('C5'), '?')}",
                f"GPT M1: {NG.get(g.get('GPT'), '?')}", f"cap la C3: {NG.get(g.get('C3_cap_la'), '?')}"]
        for k, s_ in enumerate(dong):
            mau = (0, 120, 0) if "BENT" in s_ else ((0, 0, 200) if k >= 2 else (0, 0, 0))
            cv2.putText(nhan, s_, (6, 28 + 30 * k), cv2.FONT_HERSHEY_SIMPLEX, 0.55, mau, 1)
        hang.append(np.hstack([nhan] + o_list))
    for p in range(0, len(hang), 8):
        cv2.imencode(".jpg", np.vstack(hang[p:p + 8]), [cv2.IMWRITE_JPEG_QUALITY, 85])[1].tofile(str(HERE / f"tam_bent_{p // 8 + 1}.jpg"))
    # xlsx
    import openpyxl
    wb = openpyxl.Workbook(); ws = wb.active; ws.title = "bent_tung_box"
    ws.append(["vet", "cap", "khung", "x", "y", "w_px", "h_px", "w_soi", "h_soi", "dai_rong", "muc", "xoay",
               "may_C3", "may_C5", "GPT_M1", "C3_cap_la", "kieu_Andy (bung / lech khe / uon cong / khac)", "ghi_chu"])
    for v in V:
        g = goi.get(v, {})
        for b in sorted(theo[v], key=lambda b: b["tep"]):
            x, y, w, h = b["box"]
            ws.append([v, b["cap"], Path(b["tep"]).stem, round(x), round(y), round(w), round(h), round(w / SOI_HY, 2), round(h / SOI_HY, 2),
                       round(max(w, h) / max(1, min(w, h)), 2), b["muc"], b["xoay"], NG.get(g.get("C3")), NG.get(g.get("C5")), NG.get(g.get("GPT")),
                       NG.get(g.get("C3_cap_la")), "", ""])
    ws2 = wb.create_sheet("theo_vet")
    ws2.append(["vet", "cap", "so_box", "muc_important", "w_soi_tv", "h_soi_tv", "may_C3", "may_C5", "GPT_M1", "C3_cap_la", "kieu_Andy", "ghi_chu"])
    for v in V:
        L = theo[v]; g = goi.get(v, {})
        ws2.append([v, L[0]["cap"], len(L), sum(b["muc"] == "important" for b in L), round(float(np.median([b["box"][2] for b in L])) / SOI_HY, 2),
                    round(float(np.median([b["box"][3] for b in L])) / SOI_HY, 2), NG.get(g.get("C3")), NG.get(g.get("C5")), NG.get(g.get("GPT")),
                    NG.get(g.get("C3_cap_la")), "", ""])
    wb.save(HERE / "bent_tung_box.xlsx")
    print("ghi", [p.name for p in HERE.glob("tam_bent_*.jpg")], "bent_tung_box.xlsx")


if __name__ == "__main__":
    main()
