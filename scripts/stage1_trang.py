"""Stage 1 vận hành (T53 · QĐ 380 · Andy Tin #2386 "đi tiếp"): dựng trang người xác nhận cho MỘT lô từ số đo đã có — nhãn ra = dữ liệu train.
Mọi ảnh có box máy (nháp B) · màu theo LUẬT 3 VÙNG (ap_chuan.vung_ba, YAML `buoc_2_ba_vung_tam`):
  🔴 máy chắc lỗi (`do`, nút "Máy đúng cả ảnh" → ✓) · 🔵 máy không chắc — người quyết (`chua_do`, nút KHÔNG tự điền) ·
  ⚪ máy chắc chấp nhận (`xam`, gom mục đóng, nút → ◐) · lớp máy điền sẵn (v0.5 + chặn ABRASION) · vùng ABRASION giữ màu cam.
Số đo lấy từ lô nguồn đã đo (`--nguon X140F`: nháp + vet_full + mask_v5) — không chạy GPU. Câu hỏi chấm in đầu trang.
Ra: runs/STAGE1/lo_<LO>/review/duyet.html + may.json. Andy chấm → ⬇ verify_ket_qua.json vào cùng thư mục.
    python scripts/stage1_trang.py --lo Y143 --nguon X140F --ten "Stage 1 lô 1"
"""
import argparse
import json
import os
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "scripts")]
from autoline import ap_chuan as A  # noqa: E402

KHO = ROOT / "data/raw/linevue"
CO = {"chac_loi": "do", "co_nguoi_quyet": "chua_do", "chac_chap_nhan": "xam"}
TEN_CO = {"do": "🔴 MÁY CHẮC LỖI", "chua_do": "🔵 MÁY KHÔNG CHẮC — bạn quyết", "cam": "🟠 MÁY ĐỀ NGHỊ vùng ABRASION — bạn quyết", "xam": "⚪ MÁY CHẮC CHẤP NHẬN"}
CHUAN = ("<b>BỘ CHUẨN REVIEW (QĐ 410 · ALN-RPT-059, Andy duyệt Tin #2858):</b> so mỗi box với hàng <span style='color:green'>GOOD</span> / "
         "<span style='color:red'>ANOMALY</span> của lớp — <a href='chuan/1_XUOC.jpg' target='_blank'>Xước</a> · <a href='chuan/2_MAI_MON.jpg' target='_blank'>Mài mòn</a> · "
         "<a href='chuan/3_DEPOSIT.jpg' target='_blank'>Deposit</a> · <a href='chuan/4_WELDED.jpg' target='_blank'>Welded</a>. "
         "Giống GOOD (khách chấp nhận) → ◐ / ✗ · giống ANOMALY → ✓ Lỗi. Ảnh nằm sai thư mục khách → ghi chú 'thu_muc_lan'. "
         "Dòng 'gợi ý tầng 2' (nghi WELDED · băng keo) chỉ là gợi ý máy — bạn quyết.<br>")
CAU_HOI = CHUAN + ("Theo chuẩn KHÁCH: <b>✓ Lỗi</b> (khách để anomaly) · <b>◐ Chấp nhận</b> (vết thật, khách để good) · <b>✗ Sai</b> (không có vết: mép cáp, ánh sáng, bụi rời, vật lạ) · "
           "<b>⧉ Trùng</b>. Sửa lớp nếu sai · sửa box nếu lệch · máy sót vết lỗi → vẽ thêm. "
           "Chấm hết box 🔵 + 🟠 + box 🔴 sai, rồi bấm <b>✓ Máy đúng cả ảnh</b> cho phần còn lại (🔴 → Lỗi · ⚪ → Chấp nhận). "
           "<b>⚪ trong mục đóng mà bạn KHÔNG mở = máy quyết, KHÔNG thành nhãn</b> (vùng bỏ qua khi train / đánh giá); "
           "muốn ⚪ thành nhãn chấp nhận thì mở mục ⚪ và xem trước khi bấm.")
CAU_HOI_MU = ("<b>VẼ MÙ — máy KHÔNG hiện box</b> (box máy giấu để chấm sau). Mỗi ảnh: bấm <b>🔍 Ảnh to</b> → <b>kéo chuột quanh MỌI vết THẬT</b> "
              "(lỗi lẫn vết khách chấp nhận) → chọn lớp → Lưu → bấm <b>✓ Xong ảnh này</b> (không có vết cũng bấm Xong). "
              "Không vẽ: mép cáp, ánh sáng, bụi rời, vật lạ. Làm dở được — <b>⬇ Tải kết quả</b> lúc nào cũng được, máy chấm trên ảnh đã Xong. "
              "Nhãn chỉ để ĐÁNH GIÁ máy (Good enough cổng 1), không vào train.")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--lo", required=True)
    ap.add_argument("--nguon", required=True)
    ap.add_argument("--ten", default="")
    a_ = ap.parse_args()
    from PIL import Image
    import yaml
    ck = A.doc_chuan()
    lo_dir, ng_dir = ROOT / "runs/STAGE1" / f"lo_{a_.lo}", ROOT / "runs/STAGE1" / f"lo_{a_.nguon}"
    RV = lo_dir / "review"
    ds = json.loads((lo_dir / "danh_sach.json").read_text(encoding="utf-8"))["anh"]
    nh = json.loads((ng_dir / "nhap.json").read_text(encoding="utf-8"))
    vfull = ROOT / "runs/ALN-EXP-140" / ("vet_full.json" if a_.nguon == "X140F" else f"vet_{a_.nguon}.json")
    vj = json.loads(vfull.read_text(encoding="utf-8"))["vet"] if vfull.exists() else []   # Tin #2447: lô vẽ mù Gold (G14V1) chưa đo vết → box máy "chưa đo", vẫn ẩn
    mdir = ROOT / "runs/ALN-EXP-140" / ("mask_v5" if a_.nguon == "X140F" else f"mask_v5_{a_.nguon}")
    theo = defaultdict(list)
    for b in nh["box"]:
        theo[b["frame"]].append(b)
    VET, IDX = defaultdict(list), defaultdict(list)
    for k, r in enumerate(vj):
        VET[r["box"]].append(r)
        IDX[r["box"]].append(k + 1)
    lc = yaml.safe_load((ROOT / "configs/stage1_nhap.yaml").read_text(encoding="utf-8"))["gop_vet_dai"]["loai_cap"]
    from goi_ten_tang2 import Tang2                                    # ALN-393 · QĐ 408: gợi ý tầng 2 (không lọc box)
    T2 = Tang2()
    (RV / "mask").mkdir(parents=True, exist_ok=True)
    roi, may = [], []
    import cv2
    for a in ds:
        g = a.get("ma_goc", a["ma"])
        p = KHO / a["path"]
        im = np.asarray(Image.open(p).convert("RGB"))[:, :, ::-1].copy()
        H, W = im.shape[:2]
        npz = mdir / f"{g}.npz"
        nhan = np.load(npz)["nhan"] if npz.exists() else None
        q = ng_dir / "dai_cap" / "mask" / f"{g}.png"                  # loại cáp đo TRƯỚC → luật 3 vùng dùng ngưỡng theo cáp (QĐ 382)
        cap0 = (cv2.imread(str(q), 0) > 0) if q.exists() else np.ones((H, W), bool)
        rong = int(cap0.any(0).sum()) if cap0.any() else 0
        loai = next((r["loai"] for r in lc if r["dai_min"] <= rong < r["dai_max"]), None)
        cot = np.where(cap0.mean(0) > 0.5)[0]
        g2 = T2.anh(p, (int(cot.min()), int(cot.max()))) if len(cot) > 150 else {"welded_o": [], "bang_keo": []}
        dx = []
        for i, b in enumerate(theo.get(g, [])):
            bid, pid = f"{g}#{i}", f"{a['ma']}-p{i}"
            vs = VET.get(bid, [])
            big = max(vs, key=lambda r: r["dt"]) if vs else None
            lop = A.lop_sau_chan(big["lop"], big, ck) if big else "UNCERTAIN"
            lop = "UNCERTAIN" if lop == "CHUA_RO" else lop
            vung, sang = A.vung_ba(vs, ck, cap=loai)
            mk = None
            if nhan is not None and vs:
                mm = np.isin(nhan, IDX[bid])
                if mm.any():
                    mk = f"mask/{pid}.png"
                    Image.fromarray((mm * 255).astype(np.uint8)).save(RV / mk)
            x0, y0, x1, y1 = b["points"]
            t2 = T2.box(g2, b["points"])
            if t2 and t2["lop"] == "WELDED_STRAND":
                lop = "WELDED_STRAND"                                      # QĐ 408: điền sẵn "nghi welded" — người xác nhận
            dx.append({"id": pid, "box": [round(x0, 1), round(y0, 1), round(x1 - x0, 1), round(y1 - y0, 1)], "lop": lop, "co": CO[vung],
                       "nguon": "RF_DETR", "mask": mk, "nhan_co": (f"độ sáng {sang:.1f}" if vs else "chưa đo") + (f" · gợi ý tầng 2: {t2['goi_y']}" if t2 else ""),
                       "dac_tinh": {"sang": round(sang, 2)} if vs else {}, "ly_do": "" if vs else "không có mask"})
            may.append({"id": pid, "anh": a["ma"], "ma_goc": g, "video": a["run"], "thu_muc": a["thu_muc"], "box_xyxy": b["points"],
                        "cap": loai, "lop_may": lop, "vung_ba": vung, "sang": sang, "n_vet": len(vs), "tang2": t2["goi_y"] if t2 else None})
        soi = A.soi_px(loai, ck, "theo_cap")
        for j, (x, y, w, h) in enumerate(A.vung_abrasion(im, A.co_mask(cap0, ck), ck, soi)):
            dx.append({"id": f"{a['ma']}-v{j}", "box": [x, y, w, h], "lop": "ABRASION", "co": "cam", "nguon": "PIXEL_REGION", "mask": None,
                       "nhan_co": f"vùng sáng {w * h / soi ** 2:.1f} sợi²", "dac_tinh": {}, "ly_do": ""})
        dx.sort(key=lambda d: ({"do": 0, "cam": 1, "chua_do": 2, "xam": 3}[d["co"]], d["id"]))
        mu = a.get("che_do") == "ve_mu"                                    # Tin #2409: VẼ MÙ — không hiện box máy; box máy vẫn lưu may.json (hien: false)
        for m in may:
            if m["anh"] == a["ma"]:
                m["hien"], m["ve_mu"] = not mu, mu
        roi.append({"ma": a["ma"], "anh": Path(os.path.relpath(p, RV)).as_posix(), "w": W, "h": H, "video": a["run"], "cap": loai,
                    "ve_mu": mu, "de_xuat": [] if mu else dx})
    spec = yaml.safe_load((ROOT / "configs/ref018_v3/defect_spec.yaml").read_text(encoding="utf-8"))
    lop_chon = ["LONG_SCRATCH", "ABRASION", "DEPOSIT", "WELDED_STRAND", "OTHER", "UNCERTAIN"]   # QĐ 408: WELDED vào lớp v1
    dn = {}
    for l in spec["lop"]:
        d_ = l.get("dinh_nghia_linevue") or (l.get("dinh_nghia") if l["node"] == "WELDED_STRAND" else None)
        if l["node"] in lop_chon and d_ and l["node"] not in dn:
            dn[l["node"]] = d_
    toan_mu = bool(roi) and all(r["ve_mu"] for r in roi)                 # Tin #2450: lô toàn vẽ mù → tiêu đề + hướng dẫn riêng (không chép lô thường)
    tieu_de = (f"{a_.ten or 'VẼ MÙ'} — lô {a_.lo} ({len(roi)} ảnh): bạn vẽ mọi vết → chỉ ĐÁNH GIÁ máy, không train" if toan_mu
               else f"{a_.ten or 'Stage 1'} — lô {a_.lo} ({len(roi)} ảnh): máy nháp → bạn xác nhận → nhãn train")
    goi = {"ten": f"STAGE1 {a_.lo}", "tieu_de": tieu_de,
           "cau_hoi": CAU_HOI_MU if toan_mu else CAU_HOI,"ten_co": TEN_CO, "lop_chon": lop_chon, "dinh_nghia": dn,
           "soi_px": ck["tham_so_an"]["soi_px_theo_cap"], "nguong_canh": {}, "roi": roi}
    import shutil                                                       # hình bộ chuẩn (RPT-059) cạnh trang
    (RV / "chuan").mkdir(exist_ok=True)
    for f in (ROOT / "docs/records/reports/ALN-RPT-059_20261121_BO_CHUAN_REVIEW_LINEVUE_V1/figs").glob("*.jpg"):
        shutil.copy2(f, RV / "chuan" / f.name)
    (RV / "goi_verify.json").write_text(json.dumps(goi, ensure_ascii=False, indent=1), encoding="utf-8")
    bv = ck["buoc_2_ba_vung_tam"]
    (lo_dir / "may.json").write_text(json.dumps({"lo": a_.lo, "nguon": a_.nguon, "chuan_sha256": ck["_sha256"][:12],
                                                 "ba_vung": {"phien_ban": bv.get("phien_ban", "tam-qd380"), "chung": A.nguong_ba_vung(ck),
                                                             "theo_cap": bv.get("theo_cap") or {}}, "box": may},
                                                ensure_ascii=False, indent=1), encoding="utf-8")
    import trang_duyet_b10 as T
    from collections import Counter
    print("→", T.sinh(RV), "·", len(roi), "ảnh ·", dict(Counter(d["co"] for r in roi for d in r["de_xuat"])))


if __name__ == "__main__":
    main()
