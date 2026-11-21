#!/usr/bin/env python3
"""Lô vận hành trên CVAT với KẾT LUẬN CẤP ẢNH máy điền sẵn (luật v0.3 — Andy Tin #2660 / #2661).

    python scripts/cvat_luat_anh.py tao OP02     # task: ảnh lô + box máy (xước gộp 0,5 sợi) + thẻ ket_luan = đề xuất luật + lý do
    -> Andy trên CVAT: sửa box như task 62 · xem kết luận máy → giữ / đổi · tích `da_xac_nhan` · Save
    python scripts/cvat_luat_anh.py cap_nhat OP02  # luật mới → sửa thẻ ket_luan / may_de_xuat của ảnh Andy CHƯA xác nhận + chưa đổi (giữ box)
    python scripts/cvat_luat_anh.py kiem OP02    # đọc lại → runs/STAGE1/lo_OP02/cvat_luat_anh.json + khớp luật ↔ Andy (ĐỘC LẬP: luật chưa thấy lô này)

Ảnh vẽ mù (`ve_mu`) không đưa lên (CA-061). CVAT localhost — ảnh khách không ra khỏi máy.
"""
import argparse
import json
import sys
from pathlib import Path

import cv2
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import luat_anh as LA  # noqa: E402
from cvat_xuoc_v0 import trong  # noqa: E402

RAW = ROOT / "data" / "raw" / "linevue"
LOP = ("LONG_SCRATCH", "ABRASION", "DEPOSIT", "UNCERTAIN")
MAU = {"LONG_SCRATCH": "#2a78d6", "ABRASION": "#eda100", "DEPOSIT": "#d03b3b", "UNCERTAIN": "#888888"}
LY_DO = ("cao_su_bam_ban", "xuoc", "xuoc_doc_dut_doan", "mai_mon", "deposit_xoan", "keo", "khac")
TAG = "ket_luan"


def labels():
    them = [{"name": "box_id", "mutable": True, "input_type": "text", "default_value": "", "values": [""]}]
    labs = [{"name": l, "type": "rectangle", "color": MAU[l], "attributes": [dict(a) for a in them]} for l in LOP]
    labs.append({"name": TAG, "type": "tag", "attributes":
                 [{"name": "ket_luan", "mutable": True, "input_type": "radio", "default_value": "chua_cham",
                   "values": ["chua_cham", "dat", "khong_dat", "nguoi_xem"]},
                  {"name": "da_xac_nhan", "mutable": True, "input_type": "checkbox", "default_value": "false", "values": ["false"]},
                  {"name": "may_de_xuat", "mutable": True, "input_type": "text", "default_value": "", "values": [""]}]
                 + [{"name": k, "mutable": True, "input_type": "checkbox", "default_value": "false", "values": ["false"]} for k in LY_DO]
                 + [{"name": "ghi_chu", "mutable": True, "input_type": "text", "default_value": "", "values": [""]}]})
    return labs


def de_xuat(lo: str):
    """Ảnh lô (không vẽ mù) + box máy sau gộp xước 0,5 sợi + kết luận luật."""
    from chan_doan_keo import chan_doan
    d = ROOT / "runs" / "STAGE1" / f"lo_{lo}"
    cfg = LA.nap()
    ds = json.loads((d / "danh_sach.json").read_text(encoding="utf-8"))["anh"]
    may = json.loads((d / "may.json").read_text(encoding="utf-8"))["box"]
    mu = {b["anh"] for b in may if b.get("ve_mu")}
    out = []
    for a in ds:
        if a["ma"] in mu:
            continue
        soi = cfg["soi_px_theo_cap"][a.get("cap") or "A"]
        bs = [b for b in may if b["anh"] == a["ma"] and b["lop_may"] in LOP]
        gray = cv2.cvtColor(cv2.imread(str(RAW / a["path"])), cv2.COLOR_BGR2GRAY).astype(np.float32)
        xuoc = [b for b in bs if b["lop_may"] == "LONG_SCRATCH"]
        gop = LA.gop_box([b["box_xyxy"] for b in xuoc], gray, soi, cfg)
        box = []
        for g in gop:  # box gộp giữ box_id của box máy lớn nhất bên trong (để đếm giữ / xoá)
            con = [b for b in xuoc if trong(b["box_xyxy"], g) >= 0.9]
            chu = max(con, key=lambda b: (b["box_xyxy"][2] - b["box_xyxy"][0]) * (b["box_xyxy"][3] - b["box_xyxy"][1])) if con else None
            box.append({"lop": "LONG_SCRATCH", "xyxy": [float(v) for v in g], "id": chu["id"] if chu else "", "goc": [b["id"] for b in con]})
        box += [{"lop": b["lop_may"], "xyxy": [float(v) for v in b["box_xyxy"]], "id": b["id"], "goc": [b["id"]]} for b in bs if b["lop_may"] != "LONG_SCRATCH"]
        keo = bool(chan_doan(RAW / a["path"]).get("nghi_keo"))
        kl = LA.ket_luan([{"lop": b["lop"], "xyxy": b["xyxy"]} for b in box], soi, cfg, keo, LA.co_be_mat(RAW / a["path"], a.get("cap") or "A"))
        out.append({"anh": a, "box": box, "luat": kl, "so_box_may": len(bs)})
    return out, cfg["phien_ban"]


def main(argv=None):
    from cvat_t8 import _client
    ap = argparse.ArgumentParser()
    ap.add_argument("lenh", choices=["tao", "kiem", "cap_nhat"])
    ap.add_argument("lo")
    a = ap.parse_args(argv)
    d = ROOT / "runs" / "STAGE1" / f"lo_{a.lo}"
    st = d / "cvat_luat_anh_tao.json"
    if a.lenh == "tao":
        if st.exists():
            raise SystemExit(f"[cvat_luat_anh] đã có {st} — chạy `kiem`")
        dx, pb = de_xuat(a.lo)
        from cvat_sdk.api_client import models
        with _client() as cl:
            p = cl.projects.create({"name": f"ALN lô {a.lo} — kết luận cấp ảnh máy điền sẵn (luật v{pb}, Tin #2661)", "labels": labels()})
            files = [RAW / x["anh"]["path"] for x in dx]
            t = cl.tasks.create_from_data(spec={"name": f"{a.lo} {len(files)} ảnh — xác nhận kết luận + sửa box", "project_id": p.id},
                                          resources=[str(f) for f in files], data_params={"sorting_method": "predefined", "image_quality": 100})
            labs = {x.to_dict()["name"]: x.to_dict() for x in p.get_labels()}
            fr = {Path(f.name).name: i for i, f in enumerate(t.get_frames_info())}
            shapes, tags = [], []
            T = labs[TAG]
            tid = {at["name"]: at["id"] for at in T["attributes"]}
            for x in dx:
                f = fr[Path(x["anh"]["path"]).name]
                for b in x["box"]:
                    L = labs[b["lop"]]
                    ids = {at["name"]: at["id"] for at in L["attributes"]}
                    shapes.append(models.LabeledShapeRequest(type="rectangle", label_id=L["id"], frame=f, points=b["xyxy"], rotation=0,
                                                             occluded=False, z_order=0, source="manual",
                                                             attributes=[models.AttributeValRequest(spec_id=ids["box_id"], value=b["id"])]))
                kl = x["luat"]
                txt = (f"MÁY: {kl['ket_luan']} — " + ("; ".join(kl["ly_do"]) or "không có lý do lỗi"))[:250]
                at = [models.AttributeValRequest(spec_id=tid["ket_luan"], value=kl["ket_luan"]),
                      models.AttributeValRequest(spec_id=tid["may_de_xuat"], value=txt)]
                tags.append(models.LabeledImageRequest(frame=f, label_id=T["id"], source="manual", attributes=at))
            t.set_annotations(models.LabeledDataRequest(shapes=shapes, tags=tags))
            ann = t.get_annotations()
            ok = len(ann.shapes) == len(shapes) and len(ann.tags) == len(tags)
            st.write_text(json.dumps({"project_id": p.id, "task_id": t.id, "jobs": [j.id for j in t.get_jobs()], "luat_phien_ban": pb,
                                      "anh": [{"ma": x["anh"]["ma"], "cap": x["anh"].get("cap"), "path": x["anh"]["path"], "luat": x["luat"],
                                               "so_box_may": x["so_box_may"], "box": x["box"]} for x in dx]},
                                     ensure_ascii=False, indent=1), encoding="utf-8")
            from collections import Counter
            c = Counter(x["luat"]["ket_luan"] for x in dx)
            print(f"[cvat_luat_anh] {a.lo}: project {p.id} · task {t.id} · job {[j.id for j in t.get_jobs()]} · {len(files)} ảnh · "
                  f"box máy {sum(x['so_box_may'] for x in dx)} → sau gộp {len(shapes)} · đọc lại {len(ann.shapes)} · đề xuất {dict(c)}"
                  + (" — KHỨ HỒI ĐẠT" if ok else " — KHỨ HỒI LỆCH"))
            return 0 if ok else 1
    if a.lenh == "cap_nhat":
        from cvat_sdk.api_client import models
        from chan_doan_keo import chan_doan
        cfg = LA.nap()
        s = json.loads(st.read_text(encoding="utf-8"))
        theo_ten = {Path(x["path"]).name: x for x in s["anh"]}
        doi, giu = 0, 0
        with _client() as cl:
            p, t = cl.projects.retrieve(s["project_id"]), cl.tasks.retrieve(s["task_id"])
            labs = [l.to_dict() for l in p.get_labels()]
            T = next(l for l in labs if l["name"] == TAG)
            tid = {x["name"]: x["id"] for x in T["attributes"]}
            ten_at = {v: k for k, v in tid.items()}
            frames = [Path(f.name).name for f in t.get_frames_info()]
            moi = []
            for tg in (x.to_dict() for x in t.get_annotations().tags):
                x = theo_ten[frames[tg["frame"]]]
                at = {ten_at.get(q["spec_id"]): q["value"] for q in tg["attributes"]}
                if at.get("da_xac_nhan") == "true" or at.get("ket_luan") != x["luat"]["ket_luan"]:
                    giu += 1
                    continue  # Andy đã xác nhận / đã đổi → không đụng
                soi = cfg["soi_px_theo_cap"][x["cap"] or "A"]
                keo = bool(chan_doan(RAW / x["path"]).get("nghi_keo"))
                kl = LA.ket_luan([{"lop": b["lop"], "xyxy": b["xyxy"]} for b in x["box"]], soi, cfg, keo, LA.co_be_mat(RAW / x["path"], x["cap"] or "A"))
                x["luat"] = kl
                txt = (f"MÁY v{cfg['phien_ban']}: {kl['ket_luan']} — " + ("; ".join(kl["ly_do"]) or "không có lý do lỗi"))[:250]
                attrs = [models.AttributeValRequest(spec_id=q["spec_id"], value=q["value"]) for q in tg["attributes"]
                         if q["spec_id"] not in (tid["ket_luan"], tid["may_de_xuat"])]
                attrs += [models.AttributeValRequest(spec_id=tid["ket_luan"], value=kl["ket_luan"]),
                          models.AttributeValRequest(spec_id=tid["may_de_xuat"], value=txt)]
                moi.append(models.LabeledImageRequest(id=tg["id"], frame=tg["frame"], label_id=tg["label_id"], source="manual", attributes=attrs))
                doi += 1
            if moi:
                from cvat_sdk.core.proxies.annotations import AnnotationUpdateAction
                t.update_annotations(models.PatchedLabeledDataRequest(tags=moi), action=AnnotationUpdateAction.UPDATE)
        s["luat_phien_ban"] = cfg["phien_ban"]
        st.write_text(json.dumps(s, ensure_ascii=False, indent=1), encoding="utf-8")
        from collections import Counter
        print(f"[cvat_luat_anh] {a.lo}: cập nhật thẻ {doi} ảnh lên luật v{cfg['phien_ban']} · giữ {giu} (Andy đã xác nhận / đổi) · "
              f"đề xuất {dict(Counter(x['luat']['ket_luan'] for x in s['anh']))}")
        return 0
    s = json.loads(st.read_text(encoding="utf-8"))
    with _client() as cl:
        p, t = cl.projects.retrieve(s["project_id"]), cl.tasks.retrieve(s["task_id"])
        labs = [l.to_dict() for l in p.get_labels()]
        ann = t.get_annotations()
        frames = [Path(f.name).name for f in t.get_frames_info()]
    ten_lab = {l["id"]: l["name"] for l in labs}
    ten_at = {x["id"]: x["name"] for l in labs for x in l["attributes"]}
    ma = {Path(x["path"]).name: x for x in s["anh"]}
    kq = {}
    for tg in (x.to_dict() for x in ann.tags):
        x = ma[frames[tg["frame"]]]
        at = {ten_at[q["spec_id"]]: q["value"] for q in tg["attributes"]}
        kq[x["ma"]] = {"cap": x["cap"], "may": x["luat"]["ket_luan"], "andy": at.get("ket_luan"), "da_xac_nhan": at.get("da_xac_nhan") == "true",
                       "ly_do": [k for k in LY_DO if at.get(k) == "true"], "ghi_chu": at.get("ghi_chu", ""), "box": []}
    for sh in (x.to_dict() for x in ann.shapes):
        x = ma[frames[sh["frame"]]]
        at = {ten_at[q["spec_id"]]: q["value"] for q in sh["attributes"]}
        kq[x["ma"]]["box"].append({"lop": ten_lab[sh["label_id"]], "xyxy": [round(v, 1) for v in sh["points"]], "box_id": at.get("box_id", "")})
    xn = [v for v in kq.values() if v["da_xac_nhan"]]
    khop = sum(v["may"] == v["andy"] for v in xn)
    gui = sum(len(x["box"]) for x in s["anh"])
    con = sum(1 for v in kq.values() for b in v["box"] if b["box_id"])
    moi = sum(1 for v in kq.values() for b in v["box"] if not b["box_id"])
    (st.parent / "cvat_luat_anh.json").write_text(json.dumps({"nguon": "Andy trên CVAT local", "task_id": s["task_id"], "luat_phien_ban": s["luat_phien_ban"],
                                                              "anh": kq}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"[cvat_luat_anh] {a.lo}: Andy xác nhận {len(xn)} / {len(kq)} ảnh · kết luận máy khớp {khop} / {len(xn)} · "
          f"box gửi {gui} → còn {con} · Andy thêm {moi}")
    for m, v in sorted(kq.items()):
        if v["da_xac_nhan"] and v["may"] != v["andy"]:
            print(f"   lệch {m} cáp {v['cap']}: máy {v['may']} ↔ Andy {v['andy']} {v['ly_do']} {v['ghi_chu'][:80]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
