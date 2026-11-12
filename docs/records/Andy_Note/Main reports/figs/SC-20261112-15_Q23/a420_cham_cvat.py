"""Tin #1040 — đáp án 420andy.jpg chốt (Andy Tin #1033 / #1035 / #1040): T1 / T2 / T3 scratch + U1 abrasion nhẹ; U2 / U3 không lỗi.
Chấm 1 lớp (box có / không, bỏ qua lớp) P / R / F1 @IoU 0,3 + 0,5 (ghép 1–1 tham lam) + R tâm, cho: Claude lần 1 (mù) · GPT · RF thô (≥ 0,1) · Hạng 1
· Claude lần 2 (áp tiêu chuẩn, KHÔNG mù — chỉ tham khảo)."""
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
HERE = Path(__file__).parent
J2 = json.loads((HERE / "a420_claude_theo_tieu_chuan.json").read_text(encoding="utf-8"))
DA = [{"id": b["id"], "lop": b["lop"], "box": b["box"]} for b in J2["box"] if b["loai_box"] == "instance_box"]
(HERE / "_khong_ghi.json").write_text(json.dumps({"nguon": "Andy Tin #1033 / #1035 / #1040 (U2, U3 không lỗi)", "box": DA}, ensure_ascii=False, indent=1), encoding="utf-8")
DA = [{"id": f"A{i}", "lop": s["lop"], "box": s["box"]} for i, s in enumerate(json.loads((HERE / "a420_cvat_andy.json").read_text(encoding="utf-8"))["shapes"]) if i != 1]   # CVAT task 60; bỏ CVAT1 trùng CVAT4 (IoU 0,86)
GT = [d["box"] for d in DA]
nguon = {
    "Claude lần 1 (mù)": [c["box"] for c in json.loads((HERE / "a420_claude_box.json").read_text(encoding="utf-8"))["box"]],
    "GPT": [g["box"] for g in json.loads((HERE / "a420_gpt.json").read_text(encoding="utf-8"))["box"]],
    "RF thô ≥ 0,1": [r["box"] for r in json.loads((HERE / "a420_rf_tho.json").read_text(encoding="utf-8"))["box"] if r["score"] >= 0.1],
    "Hạng 1": json.loads((HERE / "a420_ket_qua.json").read_text(encoding="utf-8"))["hang1_box"],
    "Claude lần 2 (không mù)": GT and [b["box"] for b in J2["box"] if b["loai_box"] == "instance_box"],
}
def iou(a, b):
    iw = max(0, min(a[0]+a[2], b[0]+b[2])-max(a[0], b[0])); ih = max(0, min(a[1]+a[3], b[1]+b[3])-max(a[1], b[1]))
    i = iw*ih; return i / (a[2]*a[3]+b[2]*b[3]-i+1e-9)
def tam(b, r):
    cx, cy = b[0]+b[2]/2, b[1]+b[3]/2; return r[0] <= cx <= r[0]+r[2] and r[1] <= cy <= r[1]+r[3]
def cham(P, t):
    cap = sorted([(iou(p, g), i, j) for i, p in enumerate(P) for j, g in enumerate(GT)], reverse=True)
    dp, dg, tp = set(), set(), 0
    for v, i, j in cap:
        if v < t: break
        if i in dp or j in dg: continue
        dp.add(i); dg.add(j); tp += 1
    fp, fn = len(P) - tp, len(GT) - tp
    p = tp / max(len(P), 1); r = tp / len(GT); f = 2*p*r/max(p+r, 1e-9)
    return {"TP": tp, "FP": fp, "FN": fn, "P": round(p, 2), "R": round(r, 2), "F1": round(f, 2)}
ket = {}
for k, P in nguon.items():
    ket[k] = {"box": len(P), "@0,3": cham(P, 0.3), "@0,5": cham(P, 0.5),
              "R_tam": f"{sum(any(tam(p, g) for p in P) for g in GT)}/{len(GT)}",
              "vet_trung_03": [DA[j]["id"] for j in range(len(GT)) if any(iou(p, GT[j]) >= 0.3 for p in P)]}
    print(k, ket[k])
(HERE / "a420_cham_cvat.json").write_text(json.dumps(ket, ensure_ascii=False, indent=1), encoding="utf-8")
im = Image.open(r"D:\Auto_Lable_temp\Test\420andy.jpg").convert("RGB"); H = im.size[1]; x0, x1 = 800, 1180
try: F = ImageFont.truetype("arial.ttf", 20)
except Exception: F = ImageFont.load_default()
mau = {"Claude lần 1 (mù)": (255, 140, 0), "GPT": (255, 0, 255), "RF thô ≥ 0,1": (255, 200, 0), "Hạng 1": (0, 160, 255)}
P = []
for k, col in mau.items():
    c = im.copy(); dr = ImageDraw.Draw(c)
    for g in GT: dr.rectangle([g[0], g[1], g[0]+g[2], g[1]+g[3]], outline=(255, 255, 255), width=5)
    for b in nguon[k]: dr.rectangle([b[0], b[1], b[0]+b[2], b[1]+b[3]], outline=col, width=2 if "RF" in k else 4)
    c = c.crop((x0, 0, x1, H)); hd = Image.new("RGB", (c.width, 80), (20, 20, 20)); d = ket[k]["@0,3"]
    t = k.replace("ầ", "a").replace("ạ", "a").replace("ô", "o").replace("ù", "u").replace("ữ", "u").replace("≥", ">=").replace("ố", "o").replace("ẩ", "a").replace("õ", "o")
    ImageDraw.Draw(hd).text((6, 6), t, fill=(255, 255, 255), font=F)
    ImageDraw.Draw(hd).text((6, 40), f"{len(nguon[k])} box  P {d['P']}  R {d['R']}  F1 {d['F1']}", fill=(255, 255, 255), font=F)
    o = Image.new("RGB", (c.width, c.height+80)); o.paste(hd, (0, 0)); o.paste(c, (0, 80)); P.append(o)
g = Image.new("RGB", (sum(p.width for p in P)+30, P[0].height), (255, 255, 255)); x = 0
for p in P: g.paste(p, (x, 0)); x += p.width + 10
g.save(HERE / "a420_cham_cvat.png"); print("ok")
