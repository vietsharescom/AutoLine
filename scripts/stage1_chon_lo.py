"""Stage 1 OPERATE bước ① (AIMS §15.4 · QĐ 382 / 383): chọn lô vận hành kế tiếp — không README EXP.
Luật loại như X141 / Y143 (chon_lo3 / chon_lo_y): ảnh đã dùng ở mọi lô · cùng cụm khung · Gold · video cách ly · sha khoá.
Lấy: anomaly còn hợp lệ (hết thì 0 — cần video mới T45) → good ưu tiên cáp B / C (để chỉnh ngưỡng theo cáp, QĐ 383 mục 6),
phần còn lại ngẫu nhiên theo seed; tối đa 2 ảnh / video, 1 ảnh / cụm. Ra runs/STAGE1/lo_<LO>/danh_sach.json + sha. Không ghi đè.
    python scripts/stage1_chon_lo.py --lo OP02 --n 24
rồi: python scripts/stage1_trang.py --lo OP02 --nguon X140F --ten "Stage 1 lô 2"
"""
import argparse
import importlib.util
import json
import random
import sys
from collections import Counter
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "scripts")]
sp = importlib.util.spec_from_file_location("stage1_lo", ROOT / "scripts/stage1_lo.py")
SL = importlib.util.module_from_spec(sp)
sp.loader.exec_module(SL)
G, KHO, OUT = SL.G, SL.KHO, SL.OUT
COHORT = ROOT / "runs/ALN-EXP-141/cohort/ket_qua_cohort.json"
EXP118 = ROOT / "runs/ALN-EXP-118/cvat/exp118_danh_sach_20261115.json"


def chon(lo: str, nguon: str, n: int, seed: int, n_cap_bc: int, n_ve_mu: int = 0) -> dict:
    pool = SL._danh_sach(nguon)["anh"]
    reg = yaml.safe_load((ROOT / "configs/gold_registry.yaml").read_text(encoding="utf-8"))
    cam = G.load_registry()["gold"] | {v["video"] for v in reg["quarantined_videos"]}
    lock = G.gold_lock(G.load_registry())
    cl = G.lv_clusters(KHO / "manifest_sha256.json")
    dung = set()
    for f, keys in SL.DA_DUNG:
        for k in keys:
            for a in SL._r(ROOT / f)[k]:
                dung.add(Path(a["path"]).stem)
    dung |= {Path(a["path"]).stem for a in json.loads(EXP118.read_text(encoding="utf-8"))["anh"]}
    for p in OUT.glob("lo_*/danh_sach.json"):
        if p.parent.name not in (f"lo_{nguon}", f"lo_{lo}"):
            dung |= {a["stem"] if "stem" in a else Path(a["path"]).stem for a in SL._r(p)["anh"]}
    cum_dung = {cl[s]["linevue_cluster_id"] for s in dung if s in cl}
    coh = {r["ma"]: r for r in json.loads(COHORT.read_text(encoding="utf-8"))["anh"]}
    hop = []
    for x in pool:
        c = cl.get(x["stem"], {}).get("linevue_cluster_id")
        if any(v in x["stem"] for v in cam) or x["stem"] in dung or c in cum_dung or G.gold_hit(lock, x["stem"], sha=x["sha256"]):
            continue
        hop.append({**x, "cum": c if c is not None else x["stem"], "cap": coh.get(x["ma"], {}).get("cap")})
    rng = random.Random(seed)
    rng.shuffle(hop)
    chon_, cum_chon, theo_vd = [], set(), Counter()

    def lay(dk, can):
        for x in hop:
            if can <= 0 or len(chon_) >= n:
                return
            if x["cum"] in cum_chon or theo_vd[x["run"]] >= 2 or not dk(x):
                continue
            chon_.append(x)
            cum_chon.add(x["cum"])
            theo_vd[x["run"]] += 1
            can -= 1
    lay(lambda x: x["thu_muc"] == "anomaly", n)                          # anomaly còn bao nhiêu lấy hết
    lay(lambda x: x["thu_muc"] == "good" and x["cap"] in ("B", "C"), n_cap_bc)
    lay(lambda x: True, n - len(chon_))
    for x in chon_:
        x["che_do"] = "xac_nhan"
    # Tin #2409: thêm n_ve_mu ảnh VẼ MÙ (cùng luật loại, cùng seed — tái lập) → GT độc lập với đề xuất máy, chỉ để ĐÁNH GIÁ
    da = len(chon_)
    n = da + n_ve_mu                                                      # `lay` đọc n lúc gọi → nới trần cho phần vẽ mù
    theo_vd.clear()                                                       # Tin #2409: bộ đếm video RIÊNG cho vẽ mù — bản trước bị trần
                                                                          # 2 ảnh / video của phần xác nhận chặn hết (OP04: 0 ảnh vẽ mù)
    lay(lambda x: x["thu_muc"] == "anomaly", n_ve_mu)
    lay(lambda x: True, n - len(chon_))
    for x in chon_[da:]:
        x["che_do"] = "ve_mu"
    for x in chon_:
        if SL._sha(KHO / x["path"]) != x["sha256"]:
            raise SystemExit(f"sha lệch {x['path']}")
    anh = sorted(chon_, key=lambda x: (x["thu_muc"], x["run"], x["frame"]))
    for i, x in enumerate(anh):
        x["ma_goc"], x["ma"] = x["ma"], f"{lo}-{i + 1:02d}"
    return {"loai": f"Stage 1 OPERATE lô {lo} (AIMS §15.4 · QĐ 382 / 383) — nhãn Andy xác nhận → kho train / đánh giá theo video",
            "lo": lo, "nguon": nguon, "seed": seed, "n": len(anh), "con_hop_le": len(hop),
            "theo_thu_muc": dict(Counter(x["thu_muc"] for x in anh)), "theo_cap": dict(Counter(x["cap"] for x in anh)),
            "theo_video": dict(Counter(x["run"] for x in anh)), "theo_che_do": dict(Counter(x["che_do"] for x in anh)),
            "ve_mu": "ảnh che_do = ve_mu: trang KHÔNG hiện box máy; người vẽ mọi vết thật → GT độc lập với đề xuất máy · vai trò danh_gia_mu: "
                     "chỉ đánh giá, không train, không hiệu chỉnh ngưỡng (Tin #2409) · video model đã thấy (model_video_exposed) → không phải tổng quát hoá",
            "ghi_chu": "anomaly = phần còn hợp lệ (kho cạn → cần video mới T45); good ưu tiên cáp B / C để chỉnh ngưỡng theo cáp; model_video_exposed",
            "anh": anh}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--lo", required=True)
    ap.add_argument("--nguon", default="X140F")
    ap.add_argument("--n", type=int, default=24)
    ap.add_argument("--seed", type=int, default=20261182)
    ap.add_argument("--n-cap-bc", type=int, default=12)
    ap.add_argument("--ve-mu", type=int, default=4, help="số ảnh VẼ MÙ chèn thêm (GT độc lập, chỉ đánh giá) — Tin #2409")
    a = ap.parse_args(argv)
    d = OUT / f"lo_{a.lo}"
    if (d / "danh_sach.json").exists():
        print(f"lô {a.lo} đã có — không ghi đè")
        return 1
    out = chon(a.lo, a.nguon, a.n, a.seed, a.n_cap_bc, a.ve_mu)
    d.mkdir(parents=True, exist_ok=True)
    (d / "danh_sach.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    (d / "danh_sach.sha256").write_text(f"{SL._sha(d / 'danh_sach.json')}  danh_sach.json\n", encoding="utf-8")
    print(f"lô {a.lo}: {out['n']} ảnh (còn hợp lệ {out['con_hop_le']}) · {out['theo_thu_muc']} · cáp {out['theo_cap']} · "
          f"video {len(out['theo_video'])} · sha {SL._sha(d / 'danh_sach.json')[:12]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
