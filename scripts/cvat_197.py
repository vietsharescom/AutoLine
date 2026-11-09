#!/usr/bin/env python3
"""ALN-197 — vẽ lại MÙ thước pilot (23 ảnh = 25 − P17 / P19, QĐ 114) trên CVAT local theo REF-016 v1.4 + Class Card REF-017 v0.2
(QĐ 172 / 175 / 177 / 180 / 182). Không nháp máy, không box cũ.

  python scripts/cvat_197.py tao     # project `ALN-197 …` (7 lớp Hydro + abrasion + bat_dinh + thẻ ca_anh) + task 23 ảnh
  -> Andy vẽ theo REF-016 v1.4: mỗi box chọn lớp (+ mức với 7 lớp Hydro) · `loai_box` instance / region · `day_dac` cho vùng li ti
     · welded dọc dây → tick `welded_doc` · vùng không chắc → `bat_dinh` + ly_do · thẻ `ca_anh`: không lỗi / mờ / tình trạng bề mặt
     / vùng hỗn hợp / vết lớn trong vùng (QĐ 176 (6)); Save
  python scripts/cvat_197.py kiem    # đọc → runs/ALN-197/cvat/vong1.json (+ parent_region_id máy tự tính) + báo còn thiếu

`parent_region_id` = ID shape CVAT của box `region` CÙNG LỚP chứa ≥ 50 % box instance (REF-016 v1.4 V8b (7)(11)) — Andy không gõ tay.
CVAT ở localhost — ảnh khách không ra khỏi máy. Đăng nhập ALN_CVAT_* như cvat_t8.py. Phần thuần: tests/test_cvat_197.py.
"""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts"))
from autoline import classes as C  # noqa: E402
from cvat_t11 import BAT_DINH, LY_DO, _attr, _hinh, doc_pilot  # noqa: E402

RAW = ROOT / "data" / "raw" / "linevue"
OUT = ROOT / "runs" / "ALN-197" / "cvat"
TIEN_TO = "ALN-197"
CA_ANH = "ca_anh"
LOAI_TRU = ("P17", "P19")                     # QĐ 114 — cùng cụm khung gold E3
QUY_UOC, CLASS_CARD = "REF016_v1.4", "REF017_v0.2"
ABRASION = "abrasion"                         # lớp mới Class Card (QĐ 175) — Hydro không có, không có mức
TINH_TRANG = ("chua_chon", "binh_thuong", "tho", "discoloration", "oxy_hoa", "ro", "chua_xac_dinh")
NHAP = "nhap_may"                             # QĐ 191: box máy chưa lớp — Andy đổi lớp hoặc xoá
NGUON = ("nguoi_moi", "nguoi_cu", "may_u2", "may_audit")
IOU_TRUNG, IOU_GIU = 0.5, 0.95                # bỏ trùng khi điền sẵn · "giữ nguyên" khi đếm thao tác (như FID-009 §3.4)
CO = ("khong_loi", "mo", "vung_hon_hop", "vet_lon_trong_vung")


def _chk(ten):
    return {"name": ten, "mutable": True, "input_type": "checkbox", "default_value": "false", "values": ["false"]}


def cvat_labels_197(tax):
    """7 lớp Hydro (mức như T8 / T11) + abrasion; mọi lớp: loai_box (instance / region) · day_dac; welded: welded_doc;
    + bat_dinh (ly_do) + thẻ ca_anh (tình trạng bề mặt + cờ vùng hỗn hợp / vết lớn trong vùng)."""
    them = [{"name": "loai_box", "mutable": True, "input_type": "select", "default_value": "instance", "values": ["instance", "region"]},
            _chk("day_dac"),
            {"name": "nguon", "mutable": True, "input_type": "select", "default_value": "nguoi_moi", "values": list(NGUON)},
            {"name": "box_id", "mutable": True, "input_type": "text", "default_value": "", "values": [""]}]
    labs = []
    for l in C.cvat_labels(tax):
        l = dict(l, attributes=list(l["attributes"]) + [dict(a) for a in them])
        if l["name"] == "welded strand":
            l["attributes"].append(_chk("welded_doc"))
        labs.append(l)
    labs.append({"name": ABRASION, "type": "rectangle", "attributes": [dict(a) for a in them]})
    labs.append({"name": NHAP, "type": "rectangle", "attributes": [dict(a) for a in them]})
    labs.append({"name": BAT_DINH, "type": "rectangle",
                 "attributes": [{"name": "ly_do", "mutable": True, "input_type": "select", "default_value": C.CHUA_CHON,
                                 "values": [C.CHUA_CHON] + [r for r, _ in LY_DO]}]})
    labs.append({"name": CA_ANH, "type": "tag",
                 "attributes": [_chk(k) for k in CO]
                 + [{"name": "tinh_trang_be_mat", "mutable": True, "input_type": "select", "default_value": "chua_chon", "values": list(TINH_TRANG)},
                    {"name": "ghi_chu", "mutable": True, "input_type": "text", "default_value": "", "values": [""]}]})
    return labs


def doc_pilot_197():
    return [a for a in doc_pilot() if a["ma"] not in LOAI_TRU]


def dung_nhap(ma, nguoi, may, audit, iou_trung=IOU_TRUNG):
    """QĐ 191 — điền sẵn MỘT ảnh: box người cũ (giữ lớp / mức) → box máy U2 → box EXP-045 `vet_chua_ve`; box sau trùng box đã giữ
    (IoU ≥ iou_trung) thì bỏ. Box máy = nhãn `nhap_may`. box_id: <ma>-h / m / a<chỉ số trong nguồn>."""
    from autoline import score
    out = []
    for i, b in enumerate(nguoi):
        out.append({"box_id": f"{ma}-h{i}", "nguon": "nguoi_cu", "lop": b["lop"], "muc": b.get("muc"), "bbox": list(b["bbox"])})
    for tien, nguon, xs in (("m", "may_u2", may), ("a", "may_audit", audit)):
        for i, b in enumerate(xs):
            if any(score.iou(tuple(b), tuple(o["bbox"])) >= iou_trung for o in out):
                continue
            out.append({"box_id": f"{ma}-{tien}{i}", "nguon": nguon, "lop": NHAP, "muc": None, "bbox": [float(v) for v in b]})
    return out


def dem_thao_tac(nhap, cuoi):
    """Thao tác người so điền sẵn ↔ kết quả (theo box_id): giữ · đổi lớp · kéo sửa (IoU < 0,95) · xoá · thêm · còn nhap_may (chưa quyết)."""
    from autoline import score
    goc = {b["box_id"]: b for b in nhap}
    d = {"giu": 0, "doi_lop": 0, "keo": 0, "xoa": 0, "them": 0, "con_nhap_may": 0}
    thay = set()
    for b in cuoi:
        if b["lop"] == NHAP:
            d["con_nhap_may"] += 1
        g = goc.get(b.get("box_id") or "")
        if g is None:
            d["them"] += 1
            continue
        thay.add(g["box_id"])
        doi, keo = b["lop"] != g["lop"], score.iou(tuple(b["bbox"]), tuple(g["bbox"])) < IOU_GIU
        d["doi_lop"] += doi
        d["keo"] += keo
        d["giu"] += not doi and not keo
    d["xoa"] = sum(k not in thay for k in goc)
    return d


def _ioa(a, b):
    """Phần box a (xywh) nằm trong b."""
    ix = max(0.0, min(a[0] + a[2], b[0] + b[2]) - max(a[0], b[0]))
    iy = max(0.0, min(a[1] + a[3], b[1] + b[3]) - max(a[1], b[1]))
    return ix * iy / max(1e-9, a[2] * a[3])


def doc_task_197(shapes, tags, labels, frames, anh, tax):
    """Annotation CVAT → bản ghi theo ảnh + parent_region_id (máy tính) + danh sách còn thiếu. Ánh xạ THEO TÊN nhãn."""
    by_id = {l["id"]: l for l in labels}
    ma_cua = {a["ten"]: a["ma"] for a in anh}
    fr = {i: ma_cua[Path(n).name] for i, n in enumerate(frames)}
    kq = {a["ma"]: {"box": [], "bat_dinh": [], "co": {k: False for k in CO}, "tinh_trang_be_mat": None, "ghi_chu": ""} for a in anh}
    for t in tags:
        l = by_id[t["label_id"]]
        if l["name"] != CA_ANH:
            continue
        at, r = _attr(t, l), kq[fr[t["frame"]]]
        for k in CO:
            r["co"][k] = r["co"][k] or str(at.get(k, "false")).lower() == "true"
        tt = at.get("tinh_trang_be_mat")
        if tt and tt != "chua_chon":
            r["tinh_trang_be_mat"] = tt
        r["ghi_chu"] = " | ".join(x for x in (r["ghi_chu"], at.get("ghi_chu", "")) if x)
    for s in shapes:
        l, r = by_id[s["label_id"]], kq[fr[s["frame"]]]
        bbox, xoay = _hinh(s)
        at = _attr(s, l)
        if l["name"] == BAT_DINH:
            r["bat_dinh"].append({"cvat_id": s.get("id"), "bbox": bbox, "ly_do": at.get("ly_do"), **xoay})
            continue
        r["box"].append({"cvat_id": s.get("id"), "lop": l["name"], "muc": at.get("muc"), "bbox": bbox,
                         "loai_box": at.get("loai_box", "instance"), "day_dac": str(at.get("day_dac", "false")).lower() == "true",
                         "welded_doc": str(at.get("welded_doc", "false")).lower() == "true",
                         "nguon": at.get("nguon", "nguoi_moi"), "box_id": at.get("box_id", ""), **xoay})
    thieu, loai = [], dict(LY_DO)
    for ma, r in kq.items():
        vung = [b for b in r["box"] if b["loai_box"] == "region"]
        for b in r["box"]:
            b["parent_region_id"] = None
            if b["loai_box"] == "instance":
                cha = [(_ioa(b["bbox"], v["bbox"]), v["cvat_id"]) for v in vung if v["lop"] == b["lop"]]
                cha = [c for c in cha if c[0] >= 0.5]
                if cha:
                    b["parent_region_id"] = max(cha)[1]
        if not (r["box"] or r["bat_dinh"] or r["co"]["khong_loi"] or r["co"]["mo"]):
            thieu.append(f"{ma}: chưa có box, chưa đánh 'không lỗi' / 'mờ'")
        for i, b in enumerate(r["box"], 1):
            if b["lop"] == NHAP:
                thieu.append(f"{ma} box {i}: còn nhãn nhap_may — đổi lớp hoặc xoá")
                continue
            if b["lop"] == ABRASION:
                continue
            try:
                C.validate_annotation(b, tax)
            except C.ChuaHoanTat:
                thieu.append(f"{ma} box {i} {b['lop']}: chưa chọn mức")
        for i, b in enumerate(r["bat_dinh"], 1):
            if b["ly_do"] in (None, "", C.CHUA_CHON):
                thieu.append(f"{ma} bat_dinh {i}: chưa chọn ly_do")
            else:
                b["uncertainty_type"] = loai[b["ly_do"]]
    return {"anh": kq, "con_thieu": thieu, "so_box": sum(len(r["box"]) for r in kq.values()),
            "so_region": sum(b["loai_box"] == "region" for r in kq.values() for b in r["box"]),
            "so_bat_dinh": sum(len(r["bat_dinh"]) for r in kq.values()), "quy_uoc_ve": QUY_UOC, "class_card": CLASS_CARD,
            "version": C.version_info(tax)}


NHAN_CU = ROOT / "runs/ALN-176/cvat/pilot_t11_khoa_20261105_qd138.json"   # nhãn pilot hiện hành (data_sources.yaml)


def _mod(glob, ten):
    import importlib.util
    sp = importlib.util.spec_from_file_location(ten, next((ROOT / "experiments").glob(glob)))
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


def nhap_pilot(anh):
    """QĐ 191 — điền sẵn 23 ảnh: nhãn pilot cũ + nháp U2 (stage1_nhap.yaml, RF out-of-fold s0 + GPT lượt 0, qua lọc dải cáp + gộp 0,5 sợi
    — dùng đúng hàm truy vết EXP-046 đã kiểm bằng test) + box EXP-045 Andy gán `vet_chua_ve` trên pilot. Không chạy model."""
    import hashlib
    G6 = _mod("ALN-EXP-046_*/g.py", "g046")
    N7 = _mod("ALN-EXP-047_*/ng.py", "ng047")
    cu = json.loads(NHAN_CU.read_text(encoding="utf-8"))["anh"]
    cf, cf_sha = G6._cau_hinh()
    anh6, refs, bd, G, raw_f, mdir, seeds, no = G6.nap_tap("pilot")
    rcf = {"gate": cf["rf"]["gate"], "iom": cf["rf"]["iom"], "top_k": cf["rf"]["top_k"]}
    bang = G6._bang_soi(cf)
    raw = raw_f(0)
    may = {}
    for a in anh6:
        m = a["ma"]
        gp = [{"id": f"G{i}", "box": list(b)} for i, b in enumerate(G.get(m, []))]
        rf = [{"id": f"R{i}", "box": list(b["box"]), "score": b["score"]} for i, b in enumerate(raw.get(m, []))]
        t = G6.truy_vet_anh(gp, rf, rcf, mask=G6._mask_gian(mdir / f"{m}.png", cf["loc_dai_cap_k_px"]), khe_px=G6._khe(a, cf, bang, mdir)[0])
        may[m] = [f["final_xywh"] for f in t["final"]]
    o, _ = N7._o_gan()
    audit = {}
    for x in o:
        if x["bo"] == "pilot" and x["tang2"] == "vet_chua_ve" and x["loai"] == "may":
            audit.setdefault(x["ma"], []).append(x["box"])
    out = {}
    for a in anh:
        m = a["ma"]
        out[m] = {"box": dung_nhap(m, cu[m]["box"], may.get(m, []), audit.get(m, [])), "bat_dinh": cu[m].get("bat_dinh", [])}
    nguon = {"nhan_cu": str(NHAN_CU.relative_to(ROOT)), "nhan_cu_sha256": hashlib.sha256(NHAN_CU.read_bytes()).hexdigest(),
             "cau_hinh_nhap_sha": cf_sha, "rf": "out-of-fold seed 0 (EXP-022 / 026)", "gpt": "v2.3 lượt 0 (E1)", "audit": "EXP-045 vet_chua_ve"}
    return out, nguon


def main(argv=None):
    from cvat_t8 import _client
    ap = argparse.ArgumentParser()
    ap.add_argument("lenh", choices=["tao", "kiem"])
    a = ap.parse_args(argv)
    tax, anh = C.load(), doc_pilot_197()
    OUT.mkdir(parents=True, exist_ok=True)
    st = OUT / "tao_v2.json"
    with _client() as cl:
        if a.lenh == "tao":
            if st.exists():
                raise SystemExit(f"[cvat_197] đã có {st} — chạy `kiem`")
            files = [RAW / x["path"] for x in anh]
            miss = [str(f) for f in files if not f.exists()]
            if miss:
                raise SystemExit(f"[cvat_197] thiếu ảnh: {miss}")
            from cvat_sdk.api_client import models
            nhap, nguon = nhap_pilot(anh)
            (OUT / "nhap_v2.json").write_text(json.dumps({"nguon": nguon, "anh": nhap}, ensure_ascii=False, indent=1), encoding="utf-8")
            v = C.version_info(tax)
            p = cl.projects.create({"name": f"{TIEN_TO} pilot máy điền sẵn (QĐ 191) | {QUY_UOC} | {CLASS_CARD} | tax {v['taxonomy_version']}",
                                    "labels": cvat_labels_197(tax)})
            t = cl.tasks.create_from_data(spec={"name": f"{TIEN_TO} — 23 ảnh pilot: máy điền sẵn, Andy giữ / sửa / xoá / thêm / đổi lớp", "project_id": p.id},
                                          resources=[str(f) for f in files], data_params={"sorting_method": "predefined", "image_quality": 100})
            labs = {x.to_dict()["name"]: x.to_dict() for x in p.get_labels()}
            fr = {Path(f.name).name: i for i, f in enumerate(t.get_frames_info())}
            ten = {x["ma"]: x["ten"] for x in anh}
            shapes = []
            for m, r in nhap.items():
                for b in r["box"]:
                    L = labs[b["lop"]]
                    ids = {at["name"]: at["id"] for at in L["attributes"]}
                    at = [models.AttributeValRequest(spec_id=ids["nguon"], value=b["nguon"]),
                          models.AttributeValRequest(spec_id=ids["box_id"], value=b["box_id"])]
                    if "muc" in ids:
                        at.append(models.AttributeValRequest(spec_id=ids["muc"], value=b["muc"] or C.CHUA_CHON))
                    x, y, w, h = b["bbox"]
                    shapes.append(models.LabeledShapeRequest(type="rectangle", label_id=L["id"], frame=fr[ten[m]], points=[x, y, x + w, y + h],
                                                             rotation=0, occluded=False, z_order=0, source="manual", attributes=at))
                for b in r["bat_dinh"]:
                    L = labs[BAT_DINH]
                    ids = {at["name"]: at["id"] for at in L["attributes"]}
                    x, y, w, h = b["bbox"]
                    shapes.append(models.LabeledShapeRequest(type="rectangle", label_id=L["id"], frame=fr[ten[m]], points=[x, y, x + w, y + h],
                                                             rotation=float(b.get("rotation") or 0), occluded=False, z_order=0, source="manual",
                                                             attributes=[models.AttributeValRequest(spec_id=ids["ly_do"], value=b.get("ly_do") or C.CHUA_CHON)]))
            t.set_annotations(models.LabeledDataRequest(shapes=shapes))
            n_len = len(t.get_annotations().shapes)
            dem = {k: sum(b["nguon"] == k for r in nhap.values() for b in r["box"]) for k in ("nguoi_cu", "may_u2", "may_audit")}
            st.write_text(json.dumps({"project_id": p.id, "task_id": t.id, "jobs": [j.id for j in t.get_jobs()], "ten": p.name, "anh": [x["ma"] for x in anh],
                                      "quy_uoc_ve": QUY_UOC, "class_card": CLASS_CARD, "version": v, "nguon": nguon, "dien_san": dem,
                                      "so_shape_gui": len(shapes), "so_shape_doc_lai": n_len}, ensure_ascii=False, indent=1), encoding="utf-8")
            print(f"[cvat_197] project {p.id} · task {t.id} · {len(files)} ảnh · điền sẵn {dem} + {sum(len(r['bat_dinh']) for r in nhap.values())} bat_dinh"
                  f" · gửi {len(shapes)} / đọc lại {n_len} shape" + (" — KHỨ HỒI ĐẠT" if n_len == len(shapes) else " — KHỨ HỒI LỆCH"))
            return 0 if n_len == len(shapes) else 1
        s = json.loads(st.read_text(encoding="utf-8"))
        p, t = cl.projects.retrieve(s["project_id"]), cl.tasks.retrieve(s["task_id"])
        labels = [l.to_dict() for l in p.get_labels()]
        ann = t.get_annotations()
        frames = [f.name for f in t.get_frames_info()]
        r = doc_task_197([x.to_dict() for x in ann.shapes], [x.to_dict() for x in ann.tags], labels, frames, anh, tax)
        nhap = json.loads((OUT / "nhap_v2.json").read_text(encoding="utf-8"))["anh"]
        tt = {m: dem_thao_tac(nhap[m]["box"], r["anh"][m]["box"]) for m in nhap}
        r |= {"task_id": s["task_id"], "nguon": "máy điền sẵn + Andy xác minh trên CVAT local (ALN-197, QĐ 191)",
              "thao_tac": {k: sum(v[k] for v in tt.values()) for k in next(iter(tt.values()))}, "thao_tac_theo_anh": tt}
        (OUT / "vong1.json").write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
        da = sum(1 for x in r["anh"].values() if x["box"] or x["bat_dinh"] or x["co"]["khong_loi"] or x["co"]["mo"])
        print(f"[cvat_197] đã làm {da} / {len(anh)} ảnh · {r['so_box']} box ({r['so_region']} vùng) · {r['so_bat_dinh']} bat_dinh · "
              f"còn thiếu {len(r['con_thieu'])}" + "".join(f"\n  - {x}" for x in r["con_thieu"]))
        return 0


if __name__ == "__main__":
    sys.exit(main())
