"""ALN-EXP-029 v0.7 APPROVED (QĐ 139): chọn engine điền sẵn lớp — chuỗi 029A → E (README §2–§3).
Không gọi API. Gold E3 đọc MỘT lượt ở bước chấm (ghi sổ); Q4 ghi sổ mỗi lần đọc.

    python scripts/run_exp.py ALN-EXP-029 -- python experiments/ALN-EXP-029_20261104_GOI_TEN_LOP_GOLD_E3/gt.py --buoc a
"""
import argparse
import hashlib
import json
import random
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
from autoline import leak_guard as G  # noqa: E402

RUNS = ROOT / "runs" / "ALN-EXP-029"
KHO = ROOT / "data" / "raw" / "linevue"
SO_NHOM, SEED = 5, 20261104
NGUON = {
    "pilot": {"ds": "runs/ALN-044/pilot/danh_sach.json", "khoa": "anh", "nhan": "runs/ALN-044/cvat/vong1_khoa_20261103_b3.json",
              "vai": "hoc", "loai": ["P17", "P19"]},                       # QĐ 114: cùng cụm khung gold E3
    "L01": {"ds": "runs/STAGE1/lo_L01/danh_sach.json", "khoa": "anh", "nhan": "runs/STAGE1/lo_L01/nhan_khoa_L01.json", "vai": "hoc_phu"},
    "E3": {"ds": "runs/ALN-135/e2_e3_danh_sach.json", "khoa": "e3", "nhan": None, "vai": "thuoc"},     # nhãn E3 KHÔNG đọc ở bước a
    "Q4": {"ds": "runs/ALN-EXP-032/lo_quyet_dinh.json", "khoa": "anh", "nhan": "runs/ALN-135/cvat/q4_khoa_20261104.json", "vai": "thuoc"},
}
LOVO = ROOT / "experiments" / "ALN-EXP-033_20261104_LOVO_EXP027_FID000_V08" / "lovo.json"   # số vết E3 / lượt (đã tính, không đọc gold)


def _r(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def _w(p, o):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(o, ensure_ascii=False, indent=1), encoding="utf-8")


def _sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def dung(msg):
    raise SystemExit(f"DỪNG (029A): {msg}")


def _ghi_q4():
    with open(RUNS / "so_doc_q4.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps({"at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "buoc": "ALN-EXP-029 a (đếm vết / lượt)",
                            "q4_nhan_sha256": _sha(ROOT / NGUON["Q4"]["nhan"])}) + "\n")


def buoc_a():
    """Lineage + 5 nhóm lượt quay (README §2.2). Dừng nếu: trùng sha giữa bộ · ảnh học cùng cụm khung ảnh thước · thiếu run / khung."""
    RUNS.mkdir(parents=True, exist_ok=True)
    cl = G.lv_clusters(KHO / "manifest_sha256.json")
    anh = []
    for bo, cf in NGUON.items():
        for a in _r(ROOT / cf["ds"])[cf["khoa"]]:
            stem = Path(a["path"]).stem
            if a.get("ma") in cf.get("loai", []):
                continue
            r = cl.get(stem)
            run = a.get("run") or G._run_of(stem, a.get("video"))
            if r is None or not run:
                dung(f"{bo} {a.get('ma')}: không có trong kho / thiếu lượt quay ({stem})")
            if r["run"] != run:
                dung(f"{bo} {a.get('ma')}: lượt quay danh sách {run} ≠ kho {r['run']}")
            anh.append({"bo": bo, "vai": cf["vai"], "ma": a["ma"], "stem": stem, "sha256": a["sha256"], "run": run, "frame": r["frame"],
                        "cum": r["linevue_cluster_id"]})
    # (a) trùng sha giữa các bộ
    by_sha = defaultdict(set)
    for x in anh:
        by_sha[x["sha256"]].add(x["bo"])
    trung = {s: sorted(b) for s, b in by_sha.items() if len(b) > 1}
    if trung:
        dung(f"ảnh trùng sha giữa các bộ: {list(trung.items())[:3]}")
    # (b) ảnh học cùng cụm khung ảnh thước
    cum_thuoc = {x["cum"] for x in anh if x["vai"] == "thuoc"}
    ro = [f"{x['bo']}/{x['ma']}" for x in anh if x["vai"] != "thuoc" and x["cum"] in cum_thuoc]
    if ro:
        dung(f"ảnh học cùng cụm khung ảnh thước: {ro}")
    # số vết thước / lượt quay: E3 từ EXP-033 (không đọc gold) · Q4 đọc nhãn (ghi sổ)
    rows = _r(LOVO)["theo_seed"]["u2_gpt_hydro1"][0]["do_nhay"]["bang_14_luot"]
    vet_e3 = {r["luot_bo"]: 60 - r["gold_con"] for r in rows}
    _ghi_q4()
    q4 = _r(ROOT / NGUON["Q4"]["nhan"])["anh"]
    run_q4 = {x["ma"]: x["run"] for x in anh if x["bo"] == "Q4"}
    vet_q4 = Counter()
    for ma, v in q4.items():
        vet_q4[run_q4[ma]] += len(v["box"])
    runs_thuoc = sorted({x["run"] for x in anh if x["vai"] == "thuoc"})
    if set(vet_e3) - set(runs_thuoc):
        dung(f"lượt quay E3 ở EXP-033 không khớp danh sách: {set(vet_e3) - set(runs_thuoc)}")
    vet = {r: vet_e3.get(r, 0) + vet_q4.get(r, 0) for r in runs_thuoc}
    # (c) gom 5 nhóm: tham lam theo số vết giảm dần (hoà → thứ tự trộn theo seed), mỗi lượt đúng 1 nhóm
    rd = random.Random(SEED)
    thu_tu = sorted(runs_thuoc, key=lambda r: (-vet[r], rd.random()))
    nhom = [[] for _ in range(SO_NHOM)]
    tong = [0] * SO_NHOM
    for r in thu_tu:
        k = min(range(SO_NHOM), key=lambda i: (tong[i], len(nhom[i])))
        nhom[k].append(r)
        tong[k] += vet[r]
    run_nhom = {r: k for k, rs in enumerate(nhom) for r in rs}
    if len(run_nhom) != len(runs_thuoc):
        dung("một lượt quay rơi vào ≠ 1 nhóm")
    for x in anh:
        x["nhom"] = run_nhom.get(x["run"])                     # None = lượt quay chỉ có ảnh học → luôn dùng để học
    fold = {"loai": "ALN-EXP-029 029A — 5 nhóm lượt quay (grouped CV nội bộ, không phải video mới)", "seed": SEED,
            "nhom": [{"k": k, "luot": rs, "vet_thuoc": tong[k], "vet_E3": sum(vet_e3.get(r, 0) for r in rs),
                      "vet_Q4": sum(vet_q4.get(r, 0) for r in rs),
                      "anh_hoc_bi_loai": sum(1 for x in anh if x["vai"] != "thuoc" and x["run"] in rs)} for k, rs in enumerate(nhom)],
            "luot_chi_hoc": sorted({x["run"] for x in anh if x["nhom"] is None}),
            "kiem": {"trung_sha": 0, "anh_hoc_cung_cum_thuoc": 0, "moi_luot_1_nhom": True},
            "so_anh": dict(Counter(x["bo"] for x in anh)), "anh": anh}
    _w(RUNS / "fold.json", fold)
    sha = _sha(RUNS / "fold.json")
    (RUNS / "fold.sha256").write_text(f"{sha}  fold.json\n", encoding="utf-8")
    _w(HERE / "fold_tom_tat.json", {k: v for k, v in fold.items() if k != "anh"} | {"sha256": sha})
    for n in fold["nhom"]:
        print(f"nhóm {n['k']}: {len(n['luot'])} lượt · vết thước {n['vet_thuoc']} (E3 {n['vet_E3']} · Q4 {n['vet_Q4']}) · ảnh học bị loại {n['anh_hoc_bi_loai']}")
    print(f"lượt chỉ có ảnh học: {fold['luot_chi_hoc']} · ảnh {fold['so_anh']} · fold.json sha {sha[:12]}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--buoc", required=True, choices=["a"])
    a = ap.parse_args()
    {"a": buoc_a}[a.buoc]()


if __name__ == "__main__":
    main()
