#!/usr/bin/env python3
"""Gom box RF điểm thấp (ngoài top-k) thành BOX VÙNG (Andy Tin #2675 — QĐ 397) · cấu hình configs/gom_vung_v0.yaml.

    python scripts/gom_vung.py thu OP03          # đếm vùng / ảnh → runs/STAGE1/lo_OP03/gom_vung.json (không đụng CVAT)
    python scripts/gom_vung.py them OP03         # thêm box vùng (UNCERTAIN, box_id vung-…) vào task CVAT lô — chỉ ảnh Andy CHƯA xác nhận
"""
import argparse
import json
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
CFG = ROOT / "configs" / "gom_vung_v0.yaml"
NHAP = ROOT / "runs" / "STAGE1" / "lo_X140F" / "nhap.json"


def io_min(a, b) -> float:
    w = max(0.0, min(a[2], b[2]) - max(a[0], b[0]))
    h = max(0.0, min(a[3], b[3]) - max(a[1], b[1]))
    s = min((a[2] - a[0]) * (a[3] - a[1]), (b[2] - b[0]) * (b[3] - b[1]))
    return w * h / s if s > 0 else 0.0


def gom(thap: list[dict], hien: list[list], cfg: dict) -> list[dict]:
    """thap: [{points, score}] · hien: box đang hiện (xyxy) → [{xyxy, so_box, diem_max}]"""
    ung = [b for b in thap if b["score"] >= cfg["diem_min"]
           and not any(io_min(b["points"], h) >= cfg["trung_hien_iomin"] for h in hien)]
    cha = list(range(len(ung)))

    def goc(i):
        while cha[i] != i:
            cha[i] = cha[cha[i]]
            i = cha[i]
        return i
    for i in range(len(ung)):
        for j in range(i + 1, len(ung)):
            if io_min(ung[i]["points"], ung[j]["points"]) >= cfg["lien_ket_iomin"]:
                cha[goc(i)] = goc(j)
    cum = {}
    for i, b in enumerate(ung):
        cum.setdefault(goc(i), []).append(b)
    out = []
    for bs in cum.values():
        if len(bs) >= cfg["so_box_min"]:
            p = [b["points"] for b in bs]
            out.append({"xyxy": [round(min(q[0] for q in p), 1), round(min(q[1] for q in p), 1), round(max(q[2] for q in p), 1), round(max(q[3] for q in p), 1)],
                        "so_box": len(bs), "diem_max": round(max(b["score"] for b in bs), 3)})
    return sorted(out, key=lambda r: -r["diem_max"])


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("lenh", choices=["thu", "them"])
    ap.add_argument("lo")
    a = ap.parse_args(argv)
    cfg = yaml.safe_load(CFG.read_text(encoding="utf-8"))
    d = ROOT / "runs" / "STAGE1" / f"lo_{a.lo}"
    st = json.loads((d / "cvat_luat_anh_tao.json").read_text(encoding="utf-8"))
    ds = {x["ma"]: x for x in json.loads((d / "danh_sach.json").read_text(encoding="utf-8"))["anh"]}
    thap_all = json.loads(NHAP.read_text(encoding="utf-8"))["box_diem_thap"]
    kq = {}
    for x in st["anh"]:
        thap = thap_all.get(ds[x["ma"]]["ma_goc"], [])
        kq[x["ma"]] = gom(thap, [b["xyxy"] for b in x["box"]], cfg)
    (d / "gom_vung.json").write_text(json.dumps({"cau_hinh": str(CFG.relative_to(ROOT)), "phien_ban": cfg["phien_ban"], "vung": kq},
                                                ensure_ascii=False, indent=1), encoding="utf-8")
    n = sum(len(v) for v in kq.values())
    print(f"[gom_vung v{cfg['phien_ban']}] {a.lo}: {n} box vùng / {len(kq)} ảnh · ảnh có vùng {sum(1 for v in kq.values() if v)} · "
          f"box hiện {sum(len(x['box']) for x in st['anh'])} → +{n}")
    for m, v in kq.items():
        if v:
            print(f"   {m}: " + " · ".join(f"{r['xyxy']} ({r['so_box']} box, {r['diem_max']})" for r in v))
    if a.lenh == "thu":
        return 0
    from cvat_sdk.api_client import models
    from cvat_t8 import _client
    with _client() as cl:
        p, t = cl.projects.retrieve(st["project_id"]), cl.tasks.retrieve(st["task_id"])
        labs = {l.to_dict()["name"]: l.to_dict() for l in p.get_labels()}
        L = labs[cfg["lop_vung"]]
        bid = {q["name"]: q["id"] for q in L["attributes"]}["box_id"]
        T = labs["ket_luan"]
        tid = {q["id"]: q["name"] for q in T["attributes"]}
        frames = [Path(f.name).name for f in t.get_frames_info()]
        ma = {Path(x["path"]).name: x["ma"] for x in st["anh"]}
        ann = t.get_annotations()
        xac_nhan = {ma[frames[tg.frame]] for tg in ann.tags if any(tid.get(q.spec_id) == "da_xac_nhan" and q.value == "true" for q in tg.attributes)}
        da_co = {q.value for s in ann.shapes for q in s.attributes if str(q.value).startswith("vung-")}
        fr = {m: i for i, m in enumerate(ma[f] for f in frames)}
        shapes = []
        for m, v in kq.items():
            if m in xac_nhan:
                continue
            for k, r in enumerate(v):
                ten = f"vung-{m}-{k}"
                if ten in da_co:
                    continue
                shapes.append(models.LabeledShapeRequest(type="rectangle", label_id=L["id"], frame=fr[m], points=r["xyxy"], rotation=0,
                                                         occluded=False, z_order=0, source="manual",
                                                         attributes=[models.AttributeValRequest(spec_id=bid, value=ten)]))
        if shapes:
            from cvat_sdk.core.proxies.annotations import AnnotationUpdateAction
            t.update_annotations(models.PatchedLabeledDataRequest(shapes=shapes), action=AnnotationUpdateAction.CREATE)
        print(f"[gom_vung] {a.lo}: thêm {len(shapes)} box vùng lên CVAT task {st['task_id']} · bỏ qua ảnh đã xác nhận {len(xac_nhan)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
