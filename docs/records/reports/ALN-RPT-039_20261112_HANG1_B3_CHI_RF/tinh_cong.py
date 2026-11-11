"""ALN-RPT-039 §2c — tính công người theo loại thao tác: kéo sửa · xoá · vẽ thêm (mỗi ảnh), B0 (đỏ) ↔ Hạng 1 (xanh), so vẽ tay từ đầu.
Cùng cách chấm EXP-078 / 082 (gop_moi.cham, IoU 0,3; vùng bất định bỏ qua). pilot OOF 2 seed · Q4 3 seed, trung bình. → cong.json · figs/cong_nguoi.png
Vẽ tay từ đầu = số vết người vẽ / ảnh (mọi vết đều là "vẽ thêm"). Hoà vốn: trọng số w (vẽ 1 box = w lần xoá; kéo = xoá = 1) để nháp ít công bằng vẽ tay.
"""
import importlib.util
import json
import sys
from collections import Counter
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(ROOT / "src"))


def _mod(p, t):
    sp = importlib.util.spec_from_file_location(t, p)
    m = importlib.util.module_from_spec(sp)
    sys.path.insert(0, str(Path(p).parent))
    sp.loader.exec_module(m)
    return m


def tinh():
    X82 = _mod(next((ROOT / "experiments").glob("ALN-EXP-082_*/gop_moi.py")), "x82")
    G6 = X82._mod("ALN-EXP-046_*/g.py", "g046")
    from autoline import score
    from autoline import tim_vung as tv
    cf, _ = G6._cau_hinh()
    bang = G6._bang_soi(cf)
    rcf = {"gate": cf["rf"]["gate"], "iom": cf["rf"]["iom"], "top_k": cf["rf"]["top_k"]}
    out = {}
    for tap in ("pilot", "q4"):
        anh, refs, bd, G, raw, mdir, seeds, no = G6.nap_tap(tap)
        S = {"do": [], "xanh": []}
        for s in seeds:
            R0 = raw(s)
            C = {"do": Counter(), "xanh": Counter()}
            for a in anh:
                m = a["ma"]
                gp = [{"id": f"G{i}", "box": list(b)} for i, b in enumerate(G.get(m, []))]
                rf = [{"id": f"R{i}", "box": list(b["box"]), "score": b["score"]} for i, b in enumerate(R0.get(m, []))]
                kw = dict(mask=G6._mask_gian(mdir / f"{m}.png", cf["loc_dai_cap_k_px"]), khe_px=G6._khe(a, cf, bang, mdir)[0])
                for k, ub in (("do", [f["final_xywh"] for f in G6.truy_vet_anh(gp, rf, rcf, nms="iomin", u2="iomin", **kw)["final"]]),
                              ("xanh", [f["final_xywh"] for f in G6.truy_vet_anh([], rf, rcf, nms="iou", u2="iou", **kw)["final"]])):
                    c, _ = X82.cham(ub, refs[m], bd[m], no, score, tv, 0.3)
                    C[k] += c
            for k in C:
                S[k].append(C[k])
        n = len(anh)
        vet = sum(len(refs[a["ma"]]) for a in anh)
        o = {"anh": n, "vet": vet, "ve_tay_tu_dau": round(vet / n, 2)}
        for k in S:
            t = {x: round(float(np.mean([c.get(x, 0) for c in S[k]])) / n, 2) for x in ("TP", "keo", "xoa", "ve_them")}
            t["tong"] = round(t["keo"] + t["xoa"] + t["ve_them"], 2)
            o[k] = t
        for k in ("do", "xanh"):
            a_ = o[k]["keo"] + o[k]["xoa"]
            b_ = o["ve_tay_tu_dau"] - o[k]["ve_them"]
            o[k]["w_hoa_von_ve_tay"] = round(a_ / b_, 2) if b_ > 0 else None
        o["w_hoa_von_xanh_do"] = round(((o["do"]["keo"] + o["do"]["xoa"]) - (o["xanh"]["keo"] + o["xanh"]["xoa"])) / (o["xanh"]["ve_them"] - o["do"]["ve_them"]), 2)
        out[tap] = o
    (HERE / "cong.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    return out


def ve(out):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    f, axs = plt.subplots(1, 2, figsize=(14, 5.5))
    for ax, tap in zip(axs, ("pilot", "q4")):
        o = out[tap]
        ten = ["Đỏ: B0\n(GPT + RF)", "Xanh: Hạng 1\n(chỉ RF)", "Vẽ tay từ đầu\n(không nháp)"]
        keo = [o["do"]["keo"], o["xanh"]["keo"], 0]
        xoa = [o["do"]["xoa"], o["xanh"]["xoa"], 0]
        ve_ = [o["do"]["ve_them"], o["xanh"]["ve_them"], o["ve_tay_tu_dau"]]
        x = np.arange(3)
        ax.bar(x, keo, color="#f2c94c", label="kéo sửa (box lệch)")
        ax.bar(x, xoa, bottom=keo, color="#e15759", label="xoá (box rác)")
        bb = ax.bar(x, ve_, bottom=np.array(keo) + np.array(xoa), color="#4e79a7", label="vẽ thêm (vết máy sót)")
        ax.bar_label(bb, labels=[f"{a + b + c:.2f}" for a, b, c in zip(keo, xoa, ve_)], fontsize=10)
        ax.set_xticks(x)
        ax.set_xticklabels(ten)
        ax.set_ylabel("số thao tác / ảnh")
        ax.set_title(f"{tap} ({o['anh']} ảnh, {o['vet']} vết)", fontsize=11)
        ax.legend(fontsize=8)
    f.suptitle("Công người / ảnh theo loại thao tác (IoU 0,3, trung bình seed) — đếm số lần, mỗi lần tính 1", fontsize=12)
    f.tight_layout()
    f.savefig(HERE / "figs" / "cong_nguoi.png", dpi=80)
    plt.close(f)


if __name__ == "__main__":
    o = tinh()
    print(json.dumps(o, ensure_ascii=False))
    ve(o)
