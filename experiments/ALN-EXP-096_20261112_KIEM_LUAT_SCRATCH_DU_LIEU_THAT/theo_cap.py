"""ALN-EXP-096 v1.1 (Andy Tin #1206): "mỗi cáp có size / vật liệu / độ sáng khác nhau … nhận dạng được cable 1, 2 hay 3 … bước 2 so sánh thông số của CÁP ĐÓ".
B1. Nhận dạng cáp từ đặc tính nền (EXP-095 dac_tinh_cap: L* nền · C* nền · nhám nền · coh toàn dải · bề rộng sợi px) — láng giềng gần nhất, bỏ-1-video.
B2. Luật scratch với ngưỡng + trọng số đặt TRÊN CHÍNH CÁP ĐÓ (vết khác cùng cáp), kiểm 3-phần theo VẾT trong cáp (vết kiểm không dùng đặt ngưỡng).
So với kết quả bỏ-1-cáp (cáp mới chưa biết). → ket_qua_theo_cap_dr<N>.json
    python …/theo_cap.py [--dr 6]
"""
import json, sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import kiem_luat as K


def nhan_dang_cap():
    cap = [c for c in json.loads((ROOT / "experiments/ALN-EXP-095_20261112_BAN_DO_DAC_TRUNG_DEPOSIT_HYDRO/thong_ke.json").read_text(encoding="utf-8"))["dac_tinh_cap"] if c["bo"] == "Hydro"]
    X = np.array([[c["L_med"], c["C_med"], c["nham_med"], c["coh_toan"], c["soi_px"]] for c in cap]); y = [c["video"][:2] for c in cap]
    mu, sd = X.mean(0), X.std(0) + 1e-9; Z = (X - mu) / sd
    dung = []
    for i in range(len(cap)):
        d = [np.linalg.norm(Z[i] - Z[j]) if j != i else 1e9 for j in range(len(cap))]
        dung.append(y[int(np.argmin(d))] == y[i])
    return {"n_video": len(cap), "dung": int(sum(dung)), "chi_tiet": [{"video": c["video"], "L": c["L_med"], "C": c["C_med"], "nham": c["nham_med"], "coh": c["coh_toan"], "soi_px": c["soi_px"], "doan_dung": bool(k)} for c, k in zip(cap, dung)]}


def main():
    DR = float(sys.argv[sys.argv.index("--dr") + 1]) if "--dr" in sys.argv else 2.0
    nd = nhan_dang_cap(); print("B1 nhận dạng cáp (bỏ-1-video):", nd["dung"], "/", nd["n_video"], flush=True)
    import json as _j
    D = _j.loads((ROOT / "runs/ALN-EXP-095/do.json").read_text(encoding="utf-8"))["vet"]
    S = _j.loads((ROOT / "runs/ALN-278/long_scratch_hydro_day_du.json").read_text(encoding="utf-8"))
    H = [r for r in D if r["bo"] == "Hydro" and r["lop"] != "long scratch"] + S
    for r in H:
        r["vet"] = r["vet"].replace(":", "_"); r["anh_ten"] = Path(r["anh"]).name
    goc = {(g["anh"], g["vet"], g["lop"]): g for g in K.tat_ca_goc()}
    for r in H:
        g = goc.get((r["anh_ten"], r["vet"], r["lop"])); r["goc"], r["dr"] = (g["lech"], g["dai_rong"]) if g else (None, 0)
    V, N = K.z_hoa(H, "seg")
    rng = np.random.default_rng(20261112); KQ = {"B1_nhan_dang_cap": nd, "dr_min": DR, "B2_theo_cap": {}}
    for cap in ("C1", "C2", "C3"):
        Vc = [v for v in V if v["vet"][:2] == cap]; Nc = [n for n in N if n["cap"] == cap]
        vets = sorted({v["vet"] for v in Vc}); rng.shuffle(vets); phan = [set(vets[i::3]) for i in range(3)]
        nen_idx = rng.permutation(len(Nc)); nphan = [set(nen_idx[i::3].tolist()) for i in range(3)]
        lan = []
        for i in range(3):
            te_v = [v for v in Vc if v["vet"] in phan[i]]; tr_v = [v for v in Vc if v["vet"] not in phan[i]]
            te_n = [n for j, n in enumerate(Nc) if j in nphan[i]]; tr_n = [n for j, n in enumerate(Nc) if j not in nphan[i]]
            if any(v["lop"] == "long scratch" for v in tr_v) and any(v["lop"] == "long scratch" for v in te_v):
                lan.append(K.chay_luat(tr_v, tr_n, te_v, te_n, DR))
        KQ["B2_theo_cap"][cap] = {l: {k: float(np.nanmean([x[l][k] for x in lan])) for k in ("P_tu_nhan", "R_tu_nhan", "R_tu_nhan_bao", "nen_be_mat_tu_nhan")}
                                  for l in ("a_hien_tai", "b_goc_thang_diem", "c_ca_3")}
        KQ["B2_theo_cap"][cap]["so_lan"] = len(lan)
    tb = {l: {k: float(np.nanmean([KQ["B2_theo_cap"][c][l][k] for c in ("C1", "C2", "C3")])) for k in ("P_tu_nhan", "R_tu_nhan", "R_tu_nhan_bao", "nen_be_mat_tu_nhan")}
          for l in ("a_hien_tai", "b_goc_thang_diem", "c_ca_3")}
    KQ["B2_trung_binh"] = tb
    (HERE / f"ket_qua_theo_cap_dr{int(DR)}.json").write_text(json.dumps(KQ, ensure_ascii=False, indent=1), encoding="utf-8")
    for c in ("C1", "C2", "C3"):
        print(c, {l: {k: round(v, 2) for k, v in x.items()} for l, x in KQ["B2_theo_cap"][c].items() if l != "so_lan"})
    print("TRUNG BÌNH theo cáp:", {l: {k: round(v, 2) for k, v in x.items()} for l, x in tb.items()})


if __name__ == "__main__":
    main()
