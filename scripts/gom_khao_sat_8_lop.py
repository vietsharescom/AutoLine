"""ALN-278 (Andy Tin #1177) — thư mục KHẢO SÁT ĐẶC TÍNH chuẩn cho 8 lớp, mỗi lớp tách HYDRO / LINEVUE (như scratch + deposit hôm nay).

Andy1011/KHAO_SAT_DAC_TINH/
  README.md                       cấu trúc · nguồn · quy tắc đặt tên · số lượng
  _TONG_HOP.csv                   lớp × nguồn: số vết · box · ảnh
  NN_<lop>/HYDRO/anh_cat/*.jpg    MỖI ẢNH 1 LẦN · mọi box lớp đó vẽ đỏ + mã vết · mask chuyên gia viền xanh lơ · lỗi lớp khác box vàng mảnh · cắt quanh vết
  NN_<lop>/HYDRO/chi_muc.csv      file_cat · anh_goc (đường dẫn đủ) · ma_vet · muc · n_box · bbox từng box · co_mask · vùng cắt
  NN_<lop>/LINEVUE/anh_cat/*.jpg  như trên (box nhóm Andy v2 — EXP-065, sửa QĐ 231; BỎ ảnh gold E3 / Q4)
  NN_<lop>/LINEVUE/chi_muc.csv
Tên ảnh cắt: <mã khung gốc>__<mã vết>[+<mã vết>…].jpg  (Hydro mã vết C<cáp>_<anomaly_id>; LineVue LV_<id nhóm Andy>).
Ảnh gốc KHÔNG chép (đã có ở data/raw/…, đường dẫn trong chi_muc) — chép không di chuyển; thư mục Andy tự gom giữ nguyên.
    python scripts/gom_khao_sat_8_lop.py
"""
import csv, sys
from collections import defaultdict
from pathlib import Path
import cv2

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts")); sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "experiments/ALN-EXP-067_20261110_DAC_TINH_VET_TRONG_BOX_CHUYEN_GIA"))
import gom_lop_hydro as GH

OUT = ROOT / "Andy1011/KHAO_SAT_DAC_TINH"
LOP = [("01_scratch", "long scratch"), ("02_deposit", "deposit"), ("03_crushed", "crushed"), ("04_welded_strand", "welded strand"),
       ("05_spaced_strand", "spaced strand"), ("06_bent_strand", "bent strand"), ("07_broken_strand", "broken strand"), ("08_abrasion", "abrasion")]


def cat_luu(img, dich, khac, ten_f, out_dir, day=3):
    """dich: [(xywh, nhan, mask|None)] — vẽ, cắt quanh mọi box đích, phóng ≥ 1000 px, ghi jpg 95. → vùng cắt."""
    H, W = img.shape[:2]; v = img.copy()
    for b in khac:
        x, y, w, h = map(int, b); cv2.rectangle(v, (x, y), (x + w, y + h), (0, 220, 255), 1)
    for b, nhan, m in dich:
        if m is not None:
            cs, _ = cv2.findContours(m.astype("uint8"), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); cv2.drawContours(v, cs, -1, (255, 255, 0), 2)
        x, y, w, h = map(int, b); cv2.rectangle(v, (x, y), (x + w, y + h), (0, 0, 255), day)
    xs = [b[0] for b, _, _ in dich] + [b[0] + b[2] for b, _, _ in dich]; ys = [b[1] for b, _, _ in dich] + [b[1] + b[3] for b, _, _ in dich]
    cx, cy = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
    bw, bh = max(max(xs) - min(xs) + 240, 500), max(max(ys) - min(ys) + 240, 380)
    x0, y0 = int(max(0, cx - bw / 2)), int(max(0, cy - bh / 2)); x1, y1 = int(min(W, cx + bw / 2)), int(min(H, cy + bh / 2))
    c = v[y0:y1, x0:x1].copy()
    for b, nhan, _ in dich:
        cv2.putText(c, nhan, (max(2, int(b[0] + b[2]) - x0 + 4), max(22, int(b[1]) - y0 + 22)), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)  # chữ bên PHẢI box, không đè vết
    if c.shape[1] < 1000:
        k = 1000 / c.shape[1]; c = cv2.resize(c, (1000, int(c.shape[0] * k)), interpolation=cv2.INTER_CUBIC)
    cv2.imwrite(str(out_dir / ten_f), c, [cv2.IMWRITE_JPEG_QUALITY, 95])
    return [x0, y0, x1, y1]


def ghi_csv(p, cols, rows):
    with open(p, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f); w.writerow(cols); w.writerows(rows)


def hydro(lop, d):
    vet, khac = GH.doc(lop)
    if not vet:
        return 0, 0, 0
    a = d / "anh_cat"; a.mkdir(parents=True, exist_ok=True)
    theo = defaultdict(list)
    for rs in vet.values():
        for r in rs:
            theo[r["src"]].append(r)
    rows = []
    for src, rs in sorted(theo.items()):
        img = cv2.imread(str(GH.HY / src))
        ids = "+".join(sorted({f"C{r['cap']}_{r['an']}" for r in rs})); ten_f = f"{Path(src).stem}__{ids}.jpg"
        vc = cat_luu(img, [(r["box"], f"C{r['cap']}_{r['an']}", r["mask"]) for r in rs], khac[src], ten_f, a)
        for r in rs:
            rows.append([ten_f, str(GH.HY / src), f"C{r['cap']}_{r['an']}", r["muc"], len(rs), *[round(v, 1) for v in r["box"]], int(r["mask"] is not None), *vc])
    ghi_csv(d / "chi_muc.csv", ["file_cat", "anh_goc", "ma_vet", "muc", "n_box_trong_anh", "x", "y", "w", "h", "co_mask", "cat_x0", "cat_y0", "cat_x1", "cat_y1"], rows)
    return len(vet), len(rows), len(theo)


def _lv_day_du(lop):
    """Andy Tin #1180: khảo sát đặc tính dùng MỌI ảnh (không lọc E3 / Q4 / video nghiệm thu) — chỉ đánh dấu cột `tap`."""
    import ast as _a
    import do_vet_box as E67
    import nhom_andy as N
    import quet_nau_do as Q
    kho = N._kho()
    rows = list(csv.DictReader(open(E67.E65 / "nhom_andy_v2_20261110.csv", encoding="utf-8")))
    sua = {x["id"]: x["nhom_moi"] for x in csv.DictReader(open(E67.HERE / "sua_nhom_lv_phien34.csv", encoding="utf-8"))}
    for x in rows:
        if x["id"] in sua:
            x["nhom_andy"] = sua[x["id"]]
    e3, q4 = Q.tap_cam()
    theo_anh = defaultdict(list)
    for x in rows:
        theo_anh[x["anh_goc"]].append(x)
    out = []
    for a, L in sorted(theo_anh.items()):
        p = (E67.LV / a) if E67.x_eq045(L[0]) else (kho / a)
        tat = [{"lop": x["nhom_andy"], "box": [float(v) for v in _a.literal_eval(x["box"])], "vet": f"LV:{x['id']}"} for x in L]
        tap = "E3" if a in e3 else ("Q4" if ("q4" in L[0]["nguon"].lower() or a in q4) else ("video_09" if "inspection_09_" in a else ""))
        for x in L:
            if x["nhom_andy"] in E67.LOP_LV.get(lop, (lop,)):
                out.append({"tep": a, "path": p, "vet": f"LV:{x['id']}", "box_tat_ca": tat, "tap": tap, "nguon_box": x["nguon"]})
    return out


def linevue(lop, d):
    L = _lv_day_du(lop)
    if not L:
        return 0, 0, 0
    a = d / "anh_cat"; a.mkdir(parents=True, exist_ok=True)
    theo = defaultdict(list)
    for k in L:
        theo[(str(k["path"]), k["tep"])].append(k)
    rows = []
    for (path, tep), ks in sorted(theo.items()):
        img = cv2.imread(path)
        if img is None:
            continue
        tat = ks[0]["box_tat_ca"]; dich_ids = {k["vet"] for k in ks}
        goc = [(b["box"], b["vet"].replace("LV:", "LV_")) for b in tat if b["vet"] in dich_ids]
        # box TRÙNG (IoU ≥ 0,5 — cùng vết ghi 2 mã ở 2 đợt nhóm Andy) → vẽ 1 lần, chi_muc ghi trung_voi
        nhom_trung, dai_dien = [], {}
        for b, n in goc:
            for g in nhom_trung:
                if _iou(b, g[0][0]) >= 0.5:
                    g.append((b, n)); dai_dien[n] = g[0][1]; break
            else:
                nhom_trung.append([(b, n)]); dai_dien[n] = n
        dich = [(g[0][0], g[0][1] + (f" (+{len(g) - 1})" if len(g) > 1 else ""), None) for g in nhom_trung]
        khac = [b["box"] for b in tat if b["vet"] not in dich_ids]
        ten_f = f"{Path(tep).stem}__{goc[0][1]}.jpg" if len(nhom_trung) == 1 else f"{Path(tep).stem}__{len(nhom_trung)}_vet.jpg"
        vc = cat_luu(img, dich, khac, ten_f, a, day=2)
        nhom = {b["vet"].replace("LV:", "LV_"): b["lop"] for b in tat}
        for b, n in goc:
            rows.append([ten_f, path, n, nhom.get(n), len(nhom_trung), *[round(v, 1) for v in b], 0, "" if dai_dien[n] == n else dai_dien[n], *vc,
                         ks[0]["tap"], ks[0]["nguon_box"]])
    ghi_csv(d / "chi_muc.csv", ["file_cat", "anh_goc", "ma_vet", "nhom_andy", "n_vet_trong_anh", "x", "y", "w", "h", "co_mask", "trung_voi",
                                "cat_x0", "cat_y0", "cat_x1", "cat_y1", "tap (E3 / Q4 / video_09 — chỉ đánh dấu)", "nguon_box"], rows)
    return len({r[2] for r in rows if not r[10]}), len(rows), len(theo)   # vết = box không trùng


def _iou(a, b):
    ax1, ay1, bx1, by1 = a[0] + a[2], a[1] + a[3], b[0] + b[2], b[1] + b[3]
    iw, ih = max(0, min(ax1, bx1) - max(a[0], b[0])), max(0, min(ay1, by1) - max(a[1], b[1]))
    i = iw * ih
    return i / (a[2] * a[3] + b[2] * b[3] - i) if i else 0.0


def main():
    OUT.mkdir(parents=True, exist_ok=True); tong = []
    chi_lv = "--chi-linevue" in sys.argv
    cu = {(r["thu_muc"], r["nguon"]): r for r in csv.DictReader(open(OUT / "_TONG_HOP.csv", encoding="utf-8-sig"))} if chi_lv and (OUT / "_TONG_HOP.csv").exists() else {}
    for thu_muc, lop in LOP:
        for nguon, f in (("HYDRO", hydro), ("LINEVUE", linevue)):
            if chi_lv and nguon == "HYDRO":
                r = cu[(thu_muc, nguon)]; tong.append([thu_muc, lop, nguon, r["so_vet"], r["so_box"], r["so_anh_cat"]]); continue
            if chi_lv:
                for p in (OUT / thu_muc / nguon / "anh_cat").glob("*.jpg"):   # ảnh cắt do chính script này sinh — sinh lại
                    p.unlink()
            d = OUT / thu_muc / nguon; d.mkdir(parents=True, exist_ok=True)
            n_vet, n_box, n_anh = f(lop, d)
            if n_box == 0:
                (d / "KHONG_CO_DU_LIEU.txt").write_text(f"{nguon} không có box lớp '{lop}' trong nguồn đã dùng "
                                                        f"({'cable_1–3.json' if nguon == 'HYDRO' else 'nhóm Andy v2 (bỏ E3 / Q4)'}).\n", encoding="utf-8")
            tong.append([thu_muc, lop, nguon, n_vet, n_box, n_anh]); print(thu_muc, nguon, n_vet, "vết ·", n_box, "box ·", n_anh, "ảnh", flush=True)
    ghi_csv(OUT / "_TONG_HOP.csv", ["thu_muc", "lop", "nguon", "so_vet", "so_box", "so_anh_cat"], tong)
    bang = "\n".join(f"| {t[0]} | {t[1]} | {t[2]} | {t[3]} | {t[4]} | {t[5]} |" for t in tong)
    (OUT / "README.md").write_text(f"""# KHẢO SÁT ĐẶC TÍNH — 8 lớp × HYDRO / LINEVUE (ALN-278, Andy Tin #1177)

Mục đích: dữ liệu cho Andy review TỪNG HÌNH và cho Claude đo pixel TỪNG BOX → thống kê → bảng đặc tính kỹ thuật (configs/tieu_chuan_ky_thuat.yaml).
Sinh bằng `python scripts/gom_khao_sat_8_lop.py` (chép, không di chuyển; ảnh gốc giữ ở data/raw). Không train.
Dùng MỌI ảnh có nhãn (Andy Tin #1180: khảo sát đặc tính không lọc theo tập nghiệm thu); LineVue cột `tap` đánh dấu E3 / Q4 / video_09 để khi KIỂM P / R sau này tách ra.
Nguồn LineVue: box = GPT zero-shot (RPT-026) + EXP-045; LỚP = Andy xếp ảnh (nhóm Andy v2, EXP-065, sửa QĐ 231) — KHÔNG phải box chuyên gia.

## Cấu trúc
```
NN_<lớp>/HYDRO/anh_cat/     mỗi ảnh 1 lần, mọi box lớp đó: box đỏ + mã vết · mask chuyên gia viền xanh lơ · lỗi lớp khác box vàng mảnh
NN_<lớp>/HYDRO/chi_muc.csv  1 dòng / box: file_cat · anh_goc · ma_vet · muc · bbox · co_mask · vùng cắt
NN_<lớp>/LINEVUE/…          như trên; nhãn = nhóm Andy v2 (EXP-065, sửa QĐ 231), LineVue không có mask chuyên gia
KHONG_CO_DU_LIEU.txt        nguồn đó không có lớp này
```
Tên ảnh cắt: `<mã khung gốc>__<mã vết>.jpg` — Hydro `C<cáp>_<anomaly_id>` · LineVue `LV_<id>`; nhiều vết trong 1 ảnh nối bằng `+`.

## Số lượng
| Thư mục | Lớp | Nguồn | Vết | Box | Ảnh cắt |
|---|---|---|---|---|---|
{bang}

## Liên quan
- Kết quả khảo sát scratch Hydro: docs/records/Andy_Note/KHAO_SAT_SCRATCH_HYDRO/ (link ảnh trỏ vào 01_scratch/HYDRO/anh_cat).
- `00_LINEVUE_CHUA_PHAN_NHOM/`: 1.408 ảnh LineVue không trùng, cắt dải cáp, tên `LV<stt>_<video>_f<khung>.jpg` — chờ Andy phân nhóm (scripts/loc_anh_lv_khong_trung.py + cat_anh_lv_track.py).
- `01_scratch/LINEVUE/thu_mask_30/`: thử 30 box mask SAM ↔ pixel (Tin #1155, scripts/mask_scratch_lv.py) — chờ Andy chấm mask.
- Thư mục Andy tự gom ở gốc Andy1011 (Deposit · Discloration · Shadow · space strand) GIỮ NGUYÊN chỗ — script EXP-065 / EXP-094 / CVAT task 61 đọc theo đường dẫn này.
- `02_deposit/HYDRO/theo_vet_danh_so/`: 39 tấm theo vết + tấm tổng đánh số 1–39 (phiên 40) — Andy chia nhóm keo / cháy / cạ theo số này (Tin #1118).
- `04_welded_strand/HYDRO/andy_gom/`: 9 ảnh welded Andy tự gom (chuyển từ cABLEhYDRO/wELDED, Tin #1188).
- `05_spaced_strand/LINEVUE/andy_gom/`: 2 ảnh spaced strand LineVue HIẾM Andy tự gom (chép từ Andy1011/space strand, Tin #1189; nguyên khung, chưa box).
""", encoding="utf-8")


if __name__ == "__main__":
    main()
