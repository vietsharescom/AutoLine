"""ALN-EXP-033 v0.3 (QĐ 129, đóng CA-029): chấm LẠI dự đoán ĐÃ LƯU của EXP-027 trên gold E3 bằng `autoline.score` FID-000 v0.9 —
số chính R box / P @ IoU 0,5 (box không theo lớp; box loại `bat_dinh` ra khỏi mẫu số P, QĐ 129) + độ nhạy theo lượt quay (bỏ lần lượt
1 lượt khỏi phép chấm — KHÔNG phải cross-validation, README §1.1). Không train, không gọi API, không sinh / lọc lại dự đoán,
không đổi điểm làm việc (chọn trên pilot). Không sửa ket_qua.json EXP-027.

    python scripts/run_exp.py ALN-EXP-033 -- python experiments/ALN-EXP-033_20261104_LOVO_EXP027_FID000_V08/lovo.py
"""
import importlib.util
import json
import platform
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sp = importlib.util.spec_from_file_location("s0", next((ROOT / "experiments").glob("ALN-EXP-027_*/s0.py")))
S0 = importlib.util.module_from_spec(sp)
sp.loader.exec_module(S0)
from autoline import score as SC  # noqa: E402

OUT = ROOT / "runs" / "ALN-EXP-033"
NGUON_RF = ("p23_hydro1", "p23_hydro7", "p23_coco")
CONG = ("p23_hydro1", "gpt_v23", "u2_gpt_hydro1")           # README §2.1: nguồn cổng; còn lại = chẩn đoán
CO_LECH = 0.10                                              # README §6: cờ mô tả, không phải ngưỡng đạt


def dung(msg):
    raise SystemExit(f"DỪNG: {msg}")


def main():
    d = S0.nap()                                                                           # §3.2-1: sha gold + danh sách + ảnh
    e3, ref = d["e3"], d["ref_e3"]
    frames = sorted(ref)
    video = {a["ma"]: a["run"] for a in e3}
    if sorted(video) != frames or any(not v for v in video.values()):
        dung("ảnh gold ↔ danh sách lệch hoặc thiếu `run`")                                 # §3.2-2
    if len(set(video.values())) != 14:
        dung(f"số lượt quay {len(set(video.values()))} ≠ 14")
    cf_p = S0.RUNS / "diem_lam_viec.json"
    cf = S0._r(cf_p)["chon"]
    vao = {"gold": S0.ROOT / S0.C["gold"]["tep"], "danh_sach": S0.ROOT / S0.C["danh_sach"]["tep"], "diem_lam_viec": cf_p,
           "gpt_jsonl": S0.RUNS / S0.C["gpt"]["jsonl"], "score_py": ROOT / "src" / "autoline" / "score.py",
           "s0_py": Path(S0.__file__), "lovo_py": Path(__file__)}
    with open(S0.RUNS / "so_doc_gold.jsonl", "a", encoding="utf-8") as f:                 # LG-5: mọi lần đọc gold ghi sổ
        f.write(json.dumps({"at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "buoc": "ALN-EXP-033 lovo (CA-029, FID-000 v0.9)",
                            "gold_sha256": S0.C["gold"]["sha256"], "lovo_sha256": S0._sha(Path(__file__))}) + "\n")

    golds = [SC.GoldBox(f"{m}#g{i}", m, "defect", tuple(b["bbox"])) for m in frames for i, b in enumerate(ref[m]["box"])]
    bat_dinh = {m: [tuple(b["bbox"]) for b in ref[m]["bat_dinh"]] for m in frames}
    # GPT v2.3 lượt 0 — xử lý lỗi API như EXP-027 (bản ghi lỗi → 0 box), nhưng ĐẾM và báo (§3.2-4)
    rs, n_dong = {}, 0
    for x in vao["gpt_jsonl"].read_text(encoding="utf-8").splitlines():
        if x.strip():
            n_dong += 1
            r = json.loads(x)
            if r["key"] not in rs or not r.get("error"):
                rs[r["key"]] = r
    thieu_gpt = [m for m in frames if f"lv|{m}|x1|0" not in rs]
    if thieu_gpt:
        dung(f"GPT thiếu bản ghi lượt 0 cho {thieu_gpt}")
    loi_gpt = sorted(m for m in frames if rs[f"lv|{m}|x1|0"].get("error"))
    gb = {a["ma"]: [tuple(b) for _, b in S0.E1._anh_lv(a, ref, rs[f"lv|{a['ma']}|x1|0"])[0]] for a in e3}

    nguon, tep_pred = {}, {}                                                               # (tên, seed) -> {ma: [box]}
    for nh in NGUON_RF:
        for s in S0.C["seeds"]:
            p = S0.RUNS / "preds" / f"{nh}_s{s}.json"
            raw = S0._r(p)
            thieu = sorted(set(frames) - set(raw))
            if thieu:
                dung(f"{p.name} thiếu khoá ảnh {thieu} — không coi là 0 box (§3.2-3)")
            tep_pred[p.name] = S0._sha(p)
            nguon[(nh, s)] = {m: S0.lay_nhap(raw[m], **cf) for m in frames}
    nguon[("gpt_v23", 0)] = gb
    for s in S0.C["seeds"]:
        nguon[("u2_gpt_hydro1", s)] = S0.gop_u2(gb, nguon[("p23_hydro1", s)])
    goc = S0._r(S0.RUNS / "ket_qua.json")["theo_seed"]

    def cham(preds, fs):
        fs = set(fs)
        return SC.so_chinh_nhap([p for p in preds if p.frame_id in fs], [g for g in golds if g.frame_id in fs], fs, co_ma_vet=False,
                                bat_dinh={m: v for m, v in bat_dinh.items() if m in fs})

    out = {"loai": "ALN-EXP-033 — chấm lại dự đoán đã lưu EXP-027 bằng score.py FID-000 v0.9 + độ nhạy theo lượt quay (không phải CV)",
           "fid000_version": SC.FID000_V09, "so_chinh": SC.SO_CHINH_NHAP, "nhan": "CUNG_VIDEO_KHAC_KHUNG",
           "don_vi": {"box_gold": len(golds), "anh": len(frames), "luot_quay": len(set(video.values())), "bat_dinh": sum(map(len, bat_dinh.values()))},
           "diem_lam_viec": cf, "gpt": {"dong_jsonl": n_dong, "anh_loi_api": loi_gpt}, "theo_seed": {}}
    vids = sorted(set(video.values()))
    for (ten, s), bx in nguon.items():
        preds = [SC.Pred(f"{m}#p{i}", m, "defect", tuple(b)) for m in frames for i, b in enumerate(bx.get(m, []))]
        tong = cham(preds, frames)
        fp = SC.fp_ba_loai(preds, golds, set(frames), bat_dinh=bat_dinh)
        R0, P0 = tong["R_box_05"]["value"], tong["P_05"]["value"]
        bang = []
        for v in vids:                                                                     # §4-4: đủ 14 dòng
            fs = [m for m in frames if video[m] != v]
            r = cham(preds, fs)
            R, P = r["R_box_05"]["value"], r["P_05"]["value"]
            bang.append({"luot_bo": v, "anh_bo": sorted(set(frames) - set(fs)), "anh_con": len(fs),
                         "gold_con": r["R_box_05"]["den"], "box_may_con": sum(p.frame_id in set(fs) for p in preds),
                         "R_box_05": R, "P_05": P, "R_status": r["R_box_05"]["value_status"], "P_status": r["P_05"]["value_status"],
                         "dR": None if R is None else R - R0, "dP": None if P is None or P0 is None else P - P0})
        lo_r = SC.lovo(video, lambda fs: cham(preds, fs)["R_box_05"]["value"])
        lo_p = SC.lovo(video, lambda fs: cham(preds, fs)["P_05"]["value"])
        dau = lambda lo: {"min": lo["min"], "max": lo["max"],  # noqa: E731
                          "luot_min": [k for k, x in lo["theo_video_bo"].items() if x == lo["min"]],
                          "luot_max": [k for k, x in lo["theo_video_bo"].items() if x == lo["max"]]}
        co = [b["luot_bo"] for b in bang if (b["dR"] is not None and abs(b["dR"]) > CO_LECH) or (b["dP"] is not None and abs(b["dP"]) > CO_LECH)]
        cu = goc[ten][min(s, len(goc[ten]) - 1)]
        out["theo_seed"].setdefault(ten, []).append({
            "seed": s, "vai_tro": "cong" if ten in CONG else "chan_doan", "R_box_05": tong["R_box_05"], "P_05": tong["P_05"],
            "n_bat_dinh": tong["n_bat_dinh"], "chan_doan": tong["chan_doan"],
            "tp": fp["tp"], "fn": len(golds) - fp["tp"], "n_pred": fp["n_pred"],
            "fp": {k: fp[k] for k in ("fp_xoa", "fp_trung", "fp_keo", "bat_dinh")}, "p_tam": fp["p_tam"]["value"],
            "box_anh_sach": SC.box_anh_sach(preds, golds, set(frames)),
            "do_nhay": {"R": dau(lo_r), "P": dau(lo_p), "bang_14_luot": bang, "co_lech_gt_0_10": co},
            "doi_chieu_ket_qua_json": {k: cu.get(k) for k in ("r05", "r03", "r_tam")}})
    out["tom_tat"] = {}
    for ten, ss in out["theo_seed"].items():
        tb = lambda f: sum(f(x) for x in ss) / len(ss)  # noqa: E731
        out["tom_tat"][ten] = {
            "vai_tro": ss[0]["vai_tro"], "so_seed": len(ss),
            "R_box_05": tb(lambda x: x["R_box_05"]["value"]), "P_05": tb(lambda x: x["P_05"]["value"]),
            "P_05_moi_box": tb(lambda x: x["chan_doan"]["P_05_moi_box"]["value"]),
            "R_box_03": tb(lambda x: x["chan_doan"]["R_box_03"]["value"]), "R_tam": tb(lambda x: x["chan_doan"]["R_tam"]["value"]),
            "do_nhay_R": [min(x["do_nhay"]["R"]["min"] for x in ss), max(x["do_nhay"]["R"]["max"] for x in ss)],
            "do_nhay_P": [min(x["do_nhay"]["P"]["min"] for x in ss), max(x["do_nhay"]["P"]["max"] for x in ss)],
            "co_lech": sorted({v for x in ss for v in x["do_nhay"]["co_lech_gt_0_10"]}),
            "tp": tb(lambda x: x["tp"]), "n_pred": tb(lambda x: x["n_pred"]), "n_bat_dinh": tb(lambda x: x["n_bat_dinh"]),
            "fp_xoa": tb(lambda x: x["fp"]["fp_xoa"]), "fp_trung": tb(lambda x: x["fp"]["fp_trung"]), "fp_keo": tb(lambda x: x["fp"]["fp_keo"]),
            "p_tam": tb(lambda x: x["p_tam"]), "box_anh_sach": tb(lambda x: x["box_anh_sach"]["box_tong"]),
            "so_anh_sach": ss[0]["box_anh_sach"]["so_anh_sach"],
            "cu_r05": tb(lambda x: x["doi_chieu_ket_qua_json"]["r05"]), "cu_r_tam": tb(lambda x: x["doi_chieu_ket_qua_json"]["r_tam"])}

    commit = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    sua = subprocess.run(["git", "status", "--porcelain", "--", "src/autoline/score.py"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    manifest = {"exp": "ALN-EXP-033", "readme": "v0.3 APPROVED (QĐ 129)", "at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                "lenh": " ".join([Path(sys.executable).name] + sys.argv), "commit_head": commit,
                "score_py_chua_commit": bool(sua), "fid000_version": SC.FID000_V09, "python": sys.version.split()[0], "os": platform.platform(),
                "sha256": {k: S0._sha(p) for k, p in vao.items()} | {f"preds/{k}": v for k, v in tep_pred.items()},
                "so_ban_ghi": {"anh": len(frames), "box_gold": len(golds), "bat_dinh": out["don_vi"]["bat_dinh"], "dong_gpt_jsonl": n_dong,
                               "tep_preds_rf": len(tep_pred), "nguon_x_seed": len(nguon)},
                "dau_ra": ["runs/ALN-EXP-033/lovo.json", "experiments/ALN-EXP-033_20261104_LOVO_EXP027_FID000_V08/lovo.json"]}
    for base in (OUT, HERE):
        S0._w(base / "lovo.json", out)
        S0._w(base / "manifest.json", manifest)
    print(f"GPT ảnh lỗi API: {loi_gpt or 'không'} · score.py chưa commit: {bool(sua)}")
    for ten, v in out["tom_tat"].items():
        print(f"{ten:15s} [{v['vai_tro']:9s}] R@0,5 {v['R_box_05']:.3f} (cũ {v['cu_r05']:.3f}) nhạy {v['do_nhay_R'][0]:.3f}–{v['do_nhay_R'][1]:.3f} · "
              f"P@0,5 {v['P_05']:.3f} (mọi box {v['P_05_moi_box']:.3f}) nhạy {v['do_nhay_P'][0]:.3f}–{v['do_nhay_P'][1]:.3f} · "
              f"R@0,3 {v['R_box_03']:.3f} · R tâm {v['R_tam']:.3f} (cũ {v['cu_r_tam']:.3f}) · box {v['n_pred']:.1f} "
              f"xoá {v['fp_xoa']:.1f} trùng {v['fp_trung']:.1f} kéo {v['fp_keo']:.1f} bđ {v['n_bat_dinh']:.1f} · cờ {v['co_lech']}", flush=True)


if __name__ == "__main__":
    main()
