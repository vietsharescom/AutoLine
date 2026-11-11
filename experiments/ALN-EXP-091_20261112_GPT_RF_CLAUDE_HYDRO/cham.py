"""EXP-091 bước 2 — chấm quyết định Claude (khoá sha) trên ứng viên Hydro đã lưu (runs/ALN-EXP-091/xem/ung_vien.json) với nhãn chuyên gia Hydro.
IoU 0,5 số chính (Hydro, QĐ 161) + 0,3. Không có vùng bất định ở Hydro. So B0 (GPT ∪ RF) · chỉ RF · GPT + RF + Claude.
⚠️ RF có thể đã học khung Hydro (khởi tạo Auto_Label).
"""
import hashlib
import importlib.util
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "experiments/ALN-EXP-019_20261102_E1_GPT_TIM_VUNG"))


def _mod(p, ten):
    sp = importlib.util.spec_from_file_location(ten, p)
    m = importlib.util.module_from_spec(sp)
    sys.path.insert(0, str(Path(p).parent))
    sp.loader.exec_module(m)
    return m


def main():
    import cv2
    from autoline import score
    from autoline import tim_vung as tv
    X82 = _mod(next((ROOT / "experiments").glob("ALN-EXP-082_*/gop_moi.py")), "x082")
    E = _mod(ROOT / "experiments/ALN-EXP-019_20261102_E1_GPT_TIM_VUNG/e1.py", "e1")
    _, D, khung, theo, nhom, _ = (lambda r: (r[0], r[1], r[2], r[3], r[5], None))(E.nap_hy())
    no = (E.CFG["cham"]["tam_no_px"], E.CFG["cham"]["tam_no_ti_le"])
    UV = json.loads((ROOT / "runs/ALN-EXP-091/xem/ung_vien.json").read_text(encoding="utf-8"))
    p = HERE / "quyet_dinh_claude.json"
    sha = hashlib.sha256(p.read_bytes()).hexdigest()
    QD = json.loads(p.read_text(encoding="utf-8"))["anh"]
    BIEN = ["B0", "chi_RF", "GPT_RF_Claude"]
    C = {(v, i): Counter() for v in BIEN for i in (0.5, 0.3)}
    nhom_qd, hang, lop = Counter(), [], Counter()
    for k, d in UV.items():
        refs = [{"id": f"{k}:{i}", "box": tuple(b["bbox"]), "lop": b["lop"]} for i, b in enumerate(theo.get(k, []))]
        q = {x["c"]: x for x in QD[k]}
        uv = d["ung_vien"]
        assert len(q) == len(uv)
        for i, u in enumerate(uv):
            u["quyet"] = q[f"C{i}"]["quyet"]
            b = tuple(u["box"])
            tt = "TP05" if any(score.iou(b, r["box"]) >= 0.5 for r in refs) else "TP03" if any(score.iou(b, r["box"]) >= 0.3 for r in refs) \
                else "tam" if any(tv.tam_trong(b, r["box"], *no) for r in refs) else "rac"
            nhom_qd[f"{u['quyet']}|{tt}"] += 1
            hang.append(dict(u, k=k, c=f"C{i}", that=tt))
        for r in refs:
            lop[r["lop"]] += 1
        tap = {"B0": [u["box"] for u in uv if u["nguon"] in "gb"], "chi_RF": [u["box"] for u in uv if u["nguon"] in "rb"],
               "GPT_RF_Claude": [u["box"] for u in uv if u["quyet"] != "gach"]}
        for v in BIEN:
            for iou in (0.5, 0.3):
                c, _ = X82.cham(tap[v], refs, [], no, score, tv, iou)
                C[(v, iou)] += c
                C[(v, iou)]["box"] += len(tap[v])
    out = {"sha_quyet_dinh": sha, "khung": list(UV), "vet": sum(len(theo.get(k, [])) for k in UV), "lop_vet": dict(lop), "quyet_dinh": dict(nhom_qd),
           "canh_bao": "RF p23_hydro1 khởi tạo từ model Auto_Label đã train trên Hydro — có thể đã học các khung này"}
    for (v, iou), c in C.items():
        tp, fp, vet = c["TP"], c["keo"] + c["xoa"], c["vet"]
        P, Rr = tp / max(tp + fp, 1e-9), tp / max(vet, 1e-9)
        out.setdefault(f"iou{str(iou).replace('.', '')}", {})[v] = {"box": c["box"], "TP": tp, "FP": fp, "FN": vet - tp, "P": round(P, 3), "R": round(Rr, 3),
                                                                   "F1": round(2 * P * Rr / max(P + Rr, 1e-9), 3), "thao_tac_anh": round((c["keo"] + c["xoa"] + c["ve_them"]) / len(UV), 2)}
    (HERE / "ket_qua.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(out, ensure_ascii=False))
    ve(hang, theo, D, UV, out, cv2)


def ve(hang, theo, D, UV, out, cv2):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    (HERE / "figs").mkdir(exist_ok=True)
    f, axs = plt.subplots(len(UV), 1, figsize=(14, 3.2 * len(UV)))
    for ax, k in zip(axs, UV):
        im = cv2.cvtColor(cv2.imread(str(ROOT / "data/raw/cableinspect_ad" / D["khung"][k]["tep"])), cv2.COLOR_BGR2RGB)
        for b in theo.get(k, []):
            x, y, w, h = [int(t) for t in b["bbox"]]
            cv2.rectangle(im, (x, y), (x + w, y + h), (255, 255, 255), 4)
            cv2.putText(im, b["lop"], (x, y + h + 28), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (255, 255, 255), 2)
        for h in [h for h in hang if h["k"] == k]:
            x, y, w, hh = [int(t) for t in h["box"]]
            c = (0, 200, 0) if h["quyet"] != "gach" else (230, 0, 0)
            cv2.rectangle(im, (x, y), (x + w, y + hh), c, 3)
            cv2.putText(im, f"{h['c']}{h['nguon']}", (x, max(25, y - 8)), cv2.FONT_HERSHEY_SIMPLEX, 0.9, c, 2)
        ax.imshow(im[200:880])
        ax.set_title(f"{k}: chuyên gia {len(theo.get(k, []))} vết · ứng viên {sum(h['k'] == k for h in hang)}", fontsize=10)
        ax.axis("off")
    a, b, c = (out["iou05"][v] for v in ("B0", "chi_RF", "GPT_RF_Claude"))
    f.suptitle(f"EXP-091 Hydro — GPT + RF tìm box, Claude áp luật duyệt: XANH = giữ · ĐỎ = gạch · TRẮNG = chuyên gia\n"
               f"F1 @IoU 0,5: B0 {a['F1']} · chỉ RF {b['F1']} · GPT + RF + Claude {c['F1']}  (⚠️ RF có thể đã học Hydro)", fontsize=11)
    f.tight_layout()
    f.savefig(HERE / "figs" / "so_sanh.png", dpi=65)
    plt.close(f)


if __name__ == "__main__":
    main()
