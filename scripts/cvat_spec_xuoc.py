#!/usr/bin/env python3
"""Task CVAT: 12 ảnh Y143 của task 62 chạy theo TECHNICAL SPEC XƯỚC mới (defect_spec LONG_SCRATCH.nguong_chot_qd400, QĐ 400)
— Andy Tin #2722 / #2723 "lấy lại link task 62 nhưng chạy theo đặc tính kỹ thuật mới scratch".

    python scripts/cvat_spec_xuoc.py tao    # project + task mới (task 62 GIỮ NGUYÊN — Andy đã chấm)
    python scripts/cvat_spec_xuoc.py kiem   # đọc lại đánh giá Andy → runs/STAGE1/ap_spec_xuoc/cvat_spec_xuoc.json

Trên mỗi ảnh:
  • box Andy đã sửa ở task 62 (LONG_SCRATCH / ABRASION / DEPOSIT, nguon = andy_t62) — để đối chiếu
  • box máy theo spec (định vị bằng cửa sổ 1,5 × 4 sợi, bước 1/4, nối ô liền):
      SPEC_DAY_DAC  ô vạch sáng mảnh / sợi² ≥ o_vach_sang_min_soi2 (7,5)
      SPEC_XUOC_NANG ô % pixel vạch sáng ≥ o_pxs_min (16)
      SPEC_NOI_LOM  ô chấm tối nhỏ / sợi² ≥ cham_toi_min_soi2 (2,0)
  • thẻ `spec_xuoc`: số đo cả ảnh + cờ spec + kết luận Andy task 62 + ô Andy đánh giá (dung / sai) + ghi chú
Ngưỡng ĐỌC TỪ defect_spec (ap_spec_xuoc.nguong). CVAT localhost — ảnh khách không ra khỏi máy. Ảnh vẽ mù không đưa lên (CA-061).
"""
import argparse
import json
import sys
from pathlib import Path

import cv2
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import khao_sat_vung_day_dac as KS  # noqa: E402
from ap_spec_xuoc import co, nguong  # noqa: E402
from cvat_xuoc_v0 import du_lieu  # noqa: E402

RAW = ROOT / "data" / "raw" / "linevue"
X140F = ROOT / "runs" / "STAGE1" / "lo_X140F"
OUT = ROOT / "runs" / "STAGE1" / "ap_spec_xuoc"
ST = OUT / "cvat_spec_xuoc_tao.json"
SOI_CAP = {"A": 69.3, "B": 56.0, "C": 43.6}
LOP_ANDY = {"LONG_SCRATCH": "#2a78d6", "ABRASION": "#eda100", "DEPOSIT": "#d03b3b"}
LOP_SPEC = {"SPEC_DAY_DAC": "#00c8c8", "SPEC_XUOC_NANG": "#ff00ff", "SPEC_NOI_LOM": "#7cfc00"}
TAG = "spec_xuoc"
SO = ("vs", "o_vs", "o_pxs", "coh", "ct")
CO = ("co_day_dac", "co_o_day_dac", "co_nang", "co_noi_lom")


def labels():
    a_andy = [{"name": "nguon", "mutable": False, "input_type": "text", "default_value": "andy_t62", "values": ["andy_t62"]}]
    a_spec = [{"name": "gia_tri_o_max", "mutable": False, "input_type": "text", "default_value": "", "values": [""]},
              {"name": "danh_gia", "mutable": True, "input_type": "select", "default_value": "chua_xem", "values": ["chua_xem", "dung", "sai"]}]
    labs = [{"name": k, "type": "rectangle", "color": c, "attributes": [dict(x) for x in a_andy]} for k, c in LOP_ANDY.items()]
    labs += [{"name": k, "type": "rectangle", "color": c, "attributes": [dict(x) for x in a_spec]} for k, c in LOP_SPEC.items()]
    txt = lambda n: {"name": n, "mutable": False, "input_type": "text", "default_value": "", "values": [""]}
    labs.append({"name": TAG, "type": "tag", "attributes":
                 [txt("andy_task62"), txt("so_do"), txt("co_spec")]
                 + [{"name": "danh_gia_spec", "mutable": True, "input_type": "radio", "default_value": "chua_xem", "values": ["chua_xem", "dung", "sai"]},
                    {"name": "ghi_chu", "mutable": True, "input_type": "text", "default_value": "", "values": [""]}]})
    return labs


def vung(a: dict, n: dict, m: np.ndarray | None = None) -> tuple[dict, dict]:
    """Số đo cả ảnh (dac_trung) + box vùng theo 3 ngưỡng ô của spec. `m` = mask dải cáp (mặc định: SAM X140F theo ma_goc)."""
    soi = SOI_CAP.get(a.get("cap") or "A", 69.3)
    KS.SOI = soi
    p = RAW / a["path"]
    if m is None:
        m = cv2.imread(str(X140F / "dai_cap" / "mask" / f"{a['ma_goc']}.png"), 0) > 0
    r = KS.dac_trung(p, m)
    lab = cv2.cvtColor(cv2.imread(str(p)).astype(np.float32) / 255, cv2.COLOR_BGR2Lab)
    L = cv2.GaussianBlur(lab[:, :, 0], (0, 0), 0.8)
    me = cv2.erode(m.astype(np.uint8), np.ones((int(0.15 * soi) * 2 + 1,) * 2, np.uint8)).astype(bool)
    sang = ((L - cv2.morphologyEx(L, cv2.MORPH_OPEN, KS.K)) >= 8) & me
    vs = KS._thanh(sang, True)
    L8 = np.clip(L * 2.55, 0, 255).astype(np.uint8)
    nen = cv2.medianBlur(L8, 15).astype(np.float32) / 2.55
    ct = KS._thanh(((nen - L) >= 12) & me, False)
    I = lambda x: cv2.integral(x.astype(np.float64))
    iM, iV, iP, iC = I(me), I(vs), I(sang), I(ct)
    w, h = int(1.5 * soi), int(4 * soi)
    o = {k: np.zeros(me.shape, np.uint8) for k in LOP_SPEC}
    mx = {k: 0.0 for k in LOP_SPEC}
    for y in range(0, L.shape[0] - h + 1, h // 4):
        for x in range(0, L.shape[1] - w + 1, w // 4):
            s = lambda ii: ii[y + h, x + w] - ii[y, x + w] - ii[y + h, x] + ii[y, x]
            nn = s(iM)
            if nn < 0.8 * w * h:
                continue
            g = {"SPEC_DAY_DAC": s(iV) / (nn / soi ** 2), "SPEC_XUOC_NANG": s(iP) / nn * 100, "SPEC_NOI_LOM": s(iC) / (nn / soi ** 2)}
            t = {"SPEC_DAY_DAC": n["o_vs"], "SPEC_XUOC_NANG": n["o_pxs"], "SPEC_NOI_LOM": n["ct"]}
            for k in LOP_SPEC:
                if k == "SPEC_NOI_LOM" and (a.get("cap") or "A") in n.get("o_noi_lom_tat_cap", []):
                    continue                                  # QĐ 403: box ô nổi / lõm tắt trên cáp B / C
                if g[k] >= t[k]:
                    o[k][y:y + h, x:x + w] = 1
                    mx[k] = max(mx[k], g[k])
    box = {}
    for k in LOP_SPEC:
        nb, _, st, _ = cv2.connectedComponentsWithStats(o[k], 8)
        box[k] = [([float(st[i, 0]), float(st[i, 1]), float(st[i, 0] + st[i, 2]), float(st[i, 1] + st[i, 3])], round(mx[k], 2)) for i in range(1, nb)]
    return r, box


def main(argv=None):
    from cvat_t8 import _client
    ap = argparse.ArgumentParser()
    ap.add_argument("lenh", choices=["tao", "kiem"])
    a = ap.parse_args(argv)
    anh, _ = du_lieu()
    n = nguong()
    andy = json.loads((ROOT / "runs/STAGE1/khao_sat_xuoc/cvat_xuoc_v0.json").read_text(encoding="utf-8"))["anh"]
    OUT.mkdir(parents=True, exist_ok=True)
    with _client() as cl:
        if a.lenh == "tao":
            if ST.exists():
                raise SystemExit(f"[cvat_spec_xuoc] đã có {ST} — chạy `kiem`")
            from cvat_sdk.api_client import models
            files = [RAW / x["path"] for x in anh]
            p = cl.projects.create({"name": f"ALN xước — technical spec QĐ 400 (defect_spec v{n['phien_ban']}) · Tin #2722", "labels": labels()})
            t = cl.tasks.create_from_data(spec={"name": "Y143 12 ảnh (= task 62) — máy chạy technical spec xước · Andy đánh giá đúng / sai", "project_id": p.id},
                                          resources=[str(f) for f in files], data_params={"sorting_method": "predefined", "image_quality": 100})
            labs = {x.to_dict()["name"]: x.to_dict() for x in p.get_labels()}
            idl = lambda L: {at["name"]: at["id"] for at in L["attributes"]}
            fr = {Path(f.name).name: i for i, f in enumerate(t.get_frames_info())}
            shapes, tags, bang = [], [], {}
            for x in anh:
                i = fr[Path(x["path"]).name]
                for b in andy.get(x["ma"], {}).get("box", []):
                    if b["lop"] in LOP_ANDY:
                        L = labs[b["lop"]]
                        shapes.append(models.LabeledShapeRequest(type="rectangle", label_id=L["id"], frame=i, points=b["xyxy"], rotation=0,
                                                                 occluded=False, z_order=0, source="manual", attributes=[]))
                r, box = vung(x, n)
                c = co(r, n)
                for k, ds in box.items():
                    L = labs[k]
                    for xyxy, gmax in ds:
                        shapes.append(models.LabeledShapeRequest(type="rectangle", label_id=L["id"], frame=i, points=xyxy, rotation=0, occluded=False,
                                                                 z_order=1, source="auto",
                                                                 attributes=[models.AttributeValRequest(spec_id=idl(L)["gia_tri_o_max"], value=str(gmax))]))
                T = labs[TAG]
                so = " · ".join(f"{k} {r[k]}" for k in SO)
                cs = " · ".join(k for k in CO if c[k]) or "không cờ"
                kl = andy.get(x["ma"], {}).get("ket_luan", "chua_cham")
                tags.append(models.LabeledImageRequest(frame=i, label_id=T["id"], source="auto", attributes=[
                    models.AttributeValRequest(spec_id=idl(T)["andy_task62"], value=kl),
                    models.AttributeValRequest(spec_id=idl(T)["so_do"], value=so),
                    models.AttributeValRequest(spec_id=idl(T)["co_spec"], value=cs)]))
                bang[x["ma"]] = {"andy_task62": kl, **r, **{k: bool(v) for k, v in c.items()}, "box_spec": {k: len(v) for k, v in box.items()}}
            t.set_annotations(models.LabeledDataRequest(shapes=shapes, tags=tags))
            ann = t.get_annotations()
            ST.write_text(json.dumps({"project_id": p.id, "task_id": t.id, "jobs": [j.id for j in t.get_jobs()], "nguong": n,
                                      "so_box_gui": len(shapes), "so_box_doc_lai": len(ann.shapes), "anh": bang}, ensure_ascii=False, indent=1), encoding="utf-8")
            ok = len(ann.shapes) == len(shapes)
            print(f"[cvat_spec_xuoc] project {p.id} · task {t.id} · job {[j.id for j in t.get_jobs()]} · gửi {len(shapes)} / đọc lại {len(ann.shapes)} box"
                  + (" — KHỨ HỒI ĐẠT" if ok else " — KHỨ HỒI LỆCH"))
            return 0 if ok else 1
        s = json.loads(ST.read_text(encoding="utf-8"))
        t = cl.tasks.retrieve(s["task_id"])
        labs = [l.to_dict() for l in cl.projects.retrieve(s["project_id"]).get_labels()]
        ten_lab = {l["id"]: l["name"] for l in labs}
        ten_at = {x["id"]: x["name"] for l in labs for x in l["attributes"]}
        frames = [Path(f.name).name for f in t.get_frames_info()]
        ma = {Path(x["path"]).name: x["ma"] for x in anh}
        ann = t.get_annotations()
        kq = {ma[f]: {"the": {}, "box_spec": []} for f in frames}
        for tg in ann.tags:
            d = tg.to_dict()
            kq[ma[frames[d["frame"]]]]["the"] = {ten_at[x["spec_id"]]: x["value"] for x in d["attributes"]}
        for sh in ann.shapes:
            d = sh.to_dict()
            if ten_lab[d["label_id"]] in LOP_SPEC:
                kq[ma[frames[d["frame"]]]]["box_spec"].append({"lop": ten_lab[d["label_id"]], **{ten_at[x["spec_id"]]: x["value"] for x in d["attributes"]}})
        (OUT / "cvat_spec_xuoc.json").write_text(json.dumps({"task_id": s["task_id"], "anh": kq}, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"[cvat_spec_xuoc] đọc lại task {s['task_id']} → {OUT / 'cvat_spec_xuoc.json'}")
        return 0


if __name__ == "__main__":
    sys.exit(main())
