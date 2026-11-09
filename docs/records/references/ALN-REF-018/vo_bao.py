"""ALN-REF-018 — VỎ BAO (MIN–MAX gộp Hydro + LineVue, ± dư) từng lớp + đo trên box máy B0 đã lưu: bao nhiêu box rơi NGOÀI vỏ bao,
trong đó bao nhiêu là rác (không chứa tâm vết người nào) / bao nhiêu chứa tâm vết thật. CHỈ ĐO — không đổi vận hành, 0 USD, CPU.
Box máy B0 không có lớp (GPT ∪ RF) → so với vỏ bao long scratch và vỏ bao HỢP mọi lớp.

    python docs/records/references/ALN-REF-018/vo_bao.py   → vo_bao.json
"""
import importlib.util
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "src"))
from autoline import be_rong_soi as BR  # noqa: E402
from autoline import tim_vung as tv  # noqa: E402

DU = 0.20


def _mod(glob, ten):
    sp = importlib.util.spec_from_file_location(ten, next((ROOT / "experiments").glob(glob)))
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


def vo_bao(theo_lop, du=DU):
    """{lop: {ngan: [lo, hi], dai: [lo, hi], ti_le: [lo, hi]}} từ min / max ± dư (đơn vị sợi)."""
    out = {}
    for l, x in theo_lop.items():
        out[l] = {k: [round(x[s]["min"] * (1 - du), 3), round(x[s]["max"] * (1 + du), 3)]
                  for k, s in (("ngan", "canh_ngan_soi"), ("dai", "canh_dai_soi"), ("ti_le", "dai_tren_rong"))}
    return out


def trong(vb, ngan, dai, ti_le):
    return vb["ngan"][0] <= ngan <= vb["ngan"][1] and vb["dai"][0] <= dai <= vb["dai"][1] and vb["ti_le"][0] <= ti_le <= vb["ti_le"][1]


def main():
    K = json.loads((Path(__file__).parent / "khao_sat_toan_bo.json").read_text(encoding="utf-8"))
    VB = vo_bao(K["HAI_BO"]["theo_lop"])
    hop = {k: [min(v[k][0] for v in VB.values()), max(v[k][1] for v in VB.values())] for k in ("ngan", "dai", "ti_le")}
    x = K["linevue"]["TONG"]["theo_lop"]["long scratch"]
    VB["long scratch LV p10-p90"] = {k: [x[s]["p10"], x[s]["p90"]] for k, s in (("ngan", "canh_ngan_soi"), ("dai", "canh_dai_soi"), ("ti_le", "dai_tren_rong"))}
    G6 = _mod("ALN-EXP-046_*/g.py", "g046")
    cf, _ = G6._cau_hinh()
    bang = G6._bang_soi(cf)
    rcf = {"gate": cf["rf"]["gate"], "iom": cf["rf"]["iom"], "top_k": cf["rf"]["top_k"]}
    ket = {"du": DU, "vo_bao": VB, "vo_bao_hop_moi_lop": hop, "tap": {}}
    for tap in ("pilot", "q4"):
        anh, refs, bd, G, raw_f, mdir, seeds, no = G6.nap_tap(tap)
        R = raw_f(seeds[0])
        dem = {"box": 0, "ngoai_ls": 0, "ngoai_ls_rac": 0, "ngoai_ls_vet": 0, "ngoai_hop": 0, "ngoai_hop_rac": 0, "ngoai_hop_vet": 0,
               "ngoai_lv1090": 0, "ngoai_lv1090_rac": 0, "ngoai_lv1090_vet": 0, "rac_tong": 0, "vi_du_ngoai": []}
        for a in anh:
            m = a["ma"]
            soi = bang.get(BR.khoa_video(a["path"]))
            if not soi:
                continue
            gp = [{"id": f"G{i}", "box": list(b)} for i, b in enumerate(G.get(m, []))]
            rf = [{"id": f"R{i}", "box": list(b["box"]), "score": b["score"]} for i, b in enumerate(R.get(m, []))]
            khe = G6._khe(a, cf, bang, mdir)[0]
            mask = G6._mask_gian(mdir / f"{m}.png", cf["loc_dai_cap_k_px"])
            U = [tuple(x["final_xywh"]) for x in G6.truy_vet_anh(gp, rf, rcf, mask=mask, khe_px=khe, u2="iomin")["final"]]
            for b in U:
                w, h = b[2], b[3]
                ngan, dai, tl = min(w, h) / soi, max(w, h) / soi, max(w, h) / max(1e-6, min(w, h))
                vet = any(tv.tam_trong(b, tuple(r["box"]), *no) for r in refs[m])
                dem["box"] += 1
                dem["rac_tong"] += int(not vet)
                for ten, vb in (("ls", VB["long scratch"]), ("hop", hop), ("lv1090", VB["long scratch LV p10-p90"])):
                    if not trong(vb, ngan, dai, tl):
                        dem[f"ngoai_{ten}"] += 1
                        dem[f"ngoai_{ten}_{'vet' if vet else 'rac'}"] += 1
                        if ten == "ls" and len(dem["vi_du_ngoai"]) < 8:
                            dem["vi_du_ngoai"].append({"ma": m, "ngan_soi": round(ngan, 2), "dai_soi": round(dai, 2), "ti_le": round(tl, 1), "chua_tam_vet": vet})
        ket["tap"][tap] = dem
        print(tap, {k: v for k, v in dem.items() if k != "vi_du_ngoai"})
    (Path(__file__).parent / "vo_bao.json").write_text(json.dumps(ket, ensure_ascii=False, indent=1), encoding="utf-8")
    print("vo_bao long scratch:", VB["long scratch"], "· hop:", hop)


if __name__ == "__main__":
    main()
