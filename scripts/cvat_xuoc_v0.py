#!/usr/bin/env python3
"""Review tiêu chuẩn xước v0 trên CVAT local (Andy "làm cvat", Tin #2645 — thay trang HTML tự dựng).

  python scripts/cvat_xuoc_v0.py tao    # project + task 12 ảnh Y143 (KHÔNG ảnh vẽ mù, CA-061), box máy điền sẵn
  -> Andy trên CVAT: sửa / dời / xoá / đổi lớp box · vẽ box mới cho chỗ máy bỏ sót · thẻ ảnh `ket_luan` (dat / khong_dat + lý do) · Save
  python scripts/cvat_xuoc_v0.py kiem   # đọc lại → runs/STAGE1/khao_sat_xuoc/cvat_xuoc_v0.json + đếm thao tác

Tiêu chí Andy: docs/records/source/20261120_andy_aln_tieu_chi_review_xuoc_v0.md. CVAT ở localhost — ảnh khách không ra khỏi máy.
Đăng nhập ALN_CVAT_* qua cvat_t8._client (không đọc .env ở đây).
"""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
RAW = ROOT / "data" / "raw" / "linevue"
LO = ROOT / "runs" / "STAGE1" / "lo_Y143"
OUT = ROOT / "runs" / "STAGE1" / "khao_sat_xuoc"
ST = OUT / "cvat_xuoc_v0_tao.json"
LOP = ("LONG_SCRATCH", "ABRASION", "DEPOSIT")
MAU = {"LONG_SCRATCH": "#2a78d6", "ABRASION": "#eda100", "DEPOSIT": "#d03b3b"}
LY_DO = ("cao_su_bam_ban", "xuoc", "xuoc_doc_dut_doan", "mai_mon", "khac")
TAG = "ket_luan"


def labels():
    them = [{"name": "box_id", "mutable": True, "input_type": "text", "default_value": "", "values": [""]},
            {"name": "danh_gia", "mutable": True, "input_type": "select", "default_value": "chua_xem",
             "values": ["chua_xem", "loi", "khong_phai_loi"]}]
    labs = [{"name": l, "type": "rectangle", "color": MAU[l], "attributes": [dict(a) for a in them]} for l in LOP]
    labs.append({"name": TAG, "type": "tag", "attributes":
                 [{"name": "ket_luan", "mutable": True, "input_type": "radio", "default_value": "chua_cham",
                   "values": ["chua_cham", "dat", "khong_dat"]}]
                 + [{"name": k, "mutable": True, "input_type": "checkbox", "default_value": "false", "values": ["false"]} for k in LY_DO]
                 + [{"name": "ghi_chu", "mutable": True, "input_type": "text", "default_value": "", "values": [""]}]})
    return labs


def du_lieu():
    """12 ảnh không vẽ mù + box máy (lop_may ∈ LOP)."""
    ds = {a["ma"]: a for a in json.loads((LO / "danh_sach.json").read_text(encoding="utf-8"))["anh"]}
    may = json.loads((LO / "may.json").read_text(encoding="utf-8"))["box"]
    mu = {b["anh"] for b in may if b.get("ve_mu")}
    box = [b for b in may if b["anh"] not in mu and b["lop_may"] in LOP]
    anh = sorted({b["anh"] for b in box})
    return [ds[m] for m in anh], box


def trong(a, b):
    """Tỉ lệ diện tích box a nằm trong box b (xyxy)."""
    w = max(0.0, min(a[2], b[2]) - max(a[0], b[0]))
    h = max(0.0, min(a[3], b[3]) - max(a[1], b[1]))
    s = (a[2] - a[0]) * (a[3] - a[1])
    return w * h / s if s > 0 else 0.0


def doc_lai(shapes, tags, labs, frames, ma_theo_ten):
    """shapes / tags CVAT → {anh: {ket_luan, ly_do, ghi_chu, box:[{box_id, lop, xyxy, danh_gia, moi}]}}."""
    ten_lab = {l["id"]: l["name"] for l in labs}
    ten_at = {a["id"]: a["name"] for l in labs for a in l["attributes"]}
    kq = {ma_theo_ten[Path(f).name]: {"ket_luan": "chua_cham", "ly_do": [], "ghi_chu": "", "box": []} for f in frames}
    for s in shapes:
        ma = ma_theo_ten[Path(frames[s["frame"]]).name]
        at = {ten_at[a["spec_id"]]: a["value"] for a in s["attributes"]}
        kq[ma]["box"].append({"box_id": at.get("box_id", ""), "lop": ten_lab[s["label_id"]], "xyxy": [round(v, 1) for v in s["points"]],
                              "danh_gia": at.get("danh_gia", "chua_xem"), "moi": not at.get("box_id")})
    for t in tags:
        ma = ma_theo_ten[Path(frames[t["frame"]]).name]
        at = {ten_at[a["spec_id"]]: a["value"] for a in t["attributes"]}
        kq[ma] |= {"ket_luan": at.get("ket_luan", "chua_cham"), "ghi_chu": at.get("ghi_chu", ""),
                   "ly_do": [k for k in LY_DO if at.get(k) == "true"]}
    return kq


def main(argv=None):
    from cvat_t8 import _client
    ap = argparse.ArgumentParser()
    ap.add_argument("lenh", choices=["tao", "kiem"])
    a = ap.parse_args(argv)
    anh, box = du_lieu()
    ma_theo_ten = {Path(x["path"]).name: x["ma"] for x in anh}
    with _client() as cl:
        if a.lenh == "tao":
            if ST.exists():
                raise SystemExit(f"[cvat_xuoc_v0] đã có {ST} — chạy `kiem`")
            from cvat_sdk.api_client import models
            files = [RAW / x["path"] for x in anh]
            thieu = [str(f) for f in files if not f.exists()]
            if thieu:
                raise SystemExit(f"[cvat_xuoc_v0] thiếu ảnh: {thieu}")
            p = cl.projects.create({"name": "ALN xước v0 — review cả ảnh Y143 (Tin #2645)", "labels": labels()})
            t = cl.tasks.create_from_data(spec={"name": "Y143 12 ảnh — máy điền sẵn, Andy sửa box + kết luận ĐẠT / KHÔNG ĐẠT", "project_id": p.id},
                                          resources=[str(f) for f in files], data_params={"sorting_method": "predefined", "image_quality": 100})
            labs = {x.to_dict()["name"]: x.to_dict() for x in p.get_labels()}
            fr = {Path(f.name).name: i for i, f in enumerate(t.get_frames_info())}
            ten = {x["ma"]: Path(x["path"]).name for x in anh}
            shapes = []
            for b in box:
                L = labs[b["lop_may"]]
                ids = {at["name"]: at["id"] for at in L["attributes"]}
                shapes.append(models.LabeledShapeRequest(
                    type="rectangle", label_id=L["id"], frame=fr[ten[b["anh"]]], points=[float(v) for v in b["box_xyxy"]],
                    rotation=0, occluded=False, z_order=0, source="manual",
                    attributes=[models.AttributeValRequest(spec_id=ids["box_id"], value=b["id"])]))
            T = labs[TAG]
            tags = [models.LabeledImageRequest(frame=i, label_id=T["id"], source="manual", attributes=[]) for i in range(len(files))]
            t.set_annotations(models.LabeledDataRequest(shapes=shapes, tags=tags))
            ann = t.get_annotations()
            ST.write_text(json.dumps({"project_id": p.id, "task_id": t.id, "jobs": [j.id for j in t.get_jobs()], "anh": [x["ma"] for x in anh],
                                      "so_box_gui": len(shapes), "so_box_doc_lai": len(ann.shapes), "so_the": len(ann.tags)},
                                     ensure_ascii=False, indent=1), encoding="utf-8")
            ok = len(ann.shapes) == len(shapes)
            print(f"[cvat_xuoc_v0] project {p.id} · task {t.id} · job {[j.id for j in t.get_jobs()]} · {len(files)} ảnh · gửi {len(shapes)} / đọc lại "
                  f"{len(ann.shapes)} box · {len(ann.tags)} thẻ" + (" — KHỨ HỒI ĐẠT" if ok else " — KHỨ HỒI LỆCH"))
            return 0 if ok else 1
        s = json.loads(ST.read_text(encoding="utf-8"))
        p, t = cl.projects.retrieve(s["project_id"]), cl.tasks.retrieve(s["task_id"])
        labs = [l.to_dict() for l in p.get_labels()]
        ann = t.get_annotations()
        frames = [f.name for f in t.get_frames_info()]
        kq = doc_lai([x.to_dict() for x in ann.shapes], [x.to_dict() for x in ann.tags], labs, frames, ma_theo_ten)
        goc = {b["id"]: b for b in box}
        con = {x["box_id"] for v in kq.values() for x in v["box"] if x["box_id"]}
        dem = {"giu": 0, "doi_lop": 0, "moi": 0, "xoa": len(set(goc) - con), "xoa_trung": 0}
        # box máy bị xoá mà ≥ 90 % nằm trong box còn lại cùng ảnh = xoá vì trùng (Andy Tin #2651), không phải "không phải lỗi"
        for bid in set(goc) - con:
            g = goc[bid]
            if any(trong(g["box_xyxy"], x["xyxy"]) >= 0.9 for x in kq.get(g["anh"], {}).get("box", [])):
                dem["xoa_trung"] += 1
        for v in kq.values():
            for x in v["box"]:
                if x["moi"]:
                    dem["moi"] += 1
                elif x["lop"] != goc[x["box_id"]]["lop_may"]:
                    dem["doi_lop"] += 1
                else:
                    dem["giu"] += 1
        da = sum(v["ket_luan"] != "chua_cham" for v in kq.values())
        (OUT / "cvat_xuoc_v0.json").write_text(json.dumps({"nguon": "Andy trên CVAT local (Tin #2645)", "task_id": s["task_id"], "thao_tac": dem, "anh": kq},
                                                          ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"[cvat_xuoc_v0] đã kết luận {da} / {len(kq)} ảnh · box {dem}")
        return 0


if __name__ == "__main__":
    sys.exit(main())
