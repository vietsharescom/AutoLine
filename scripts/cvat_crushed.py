#!/usr/bin/env python3
"""ALN-176 — Andy xem lại 139 box crushed LineVue trên CVAT local (QĐ 138, FID-014 §3.14 Q5, ALN-RPT-021 §4).

  python scripts/cvat_crushed.py dem     # đếm box crushed theo bộ (đọc 5 tệp nhãn khoá; E3 ghi sổ gold)
  python scripts/cvat_crushed.py tao     # project `ALN-176 crushed` (2 nhãn: crushed · long scratch) + 1 task các ảnh có crushed,
                                         # đẩy CHỈ box crushed (giữ hình + góc xoay + mức); khứ hồi ngay → runs/ALN-176/khu_hoi.json
  -> Andy: mỗi box — vết dập / lõm thật → giữ crushed · vệt xước dọc sợi → đổi nhãn `long scratch` + chọn lại mức (thang khác:
     long scratch light = bề rộng < 1/3 sợi). KHÔNG di chuyển / xoá / thêm box. Save.
  python scripts/cvat_crushed.py kiem    # kéo về → runs/ALN-176/ket_qua.json (đổi / giữ theo box, còn thiếu, lỗi)
  python scripts/cvat_crushed.py khoa    # ghi 5 tệp nhãn bản mới runs/ALN-176/cvat/<bo>_khoa_<ngày>_qd138.json + sha (bản cũ giữ nguyên)

Nguồn tệp nhãn + sha: configs/data_sources.yaml `bo_nhan` (dừng nếu sha lệch). Khớp box bằng HÌNH (cùng ảnh, toạ độ ≤ 0,5 px, góc ≤ 0,01°)
vì CVAT đặt lại thuộc tính khi đổi nhãn; box_id chỉ là phụ. Đọc gold E3 → ghi runs/ALN-EXP-027/so_doc_gold.jsonl (sổ chung; không chấm).
Phần thuần (gom · diem_cvat · khop · nhan_moi) — tests/test_cvat_crushed.py.
"""
import argparse
import hashlib
import json
import math
import sys
import time
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts"))
from autoline import classes as C  # noqa: E402

KHO = ROOT / "data" / "raw" / "linevue"
OUT = ROOT / "runs" / "ALN-176"
SO_DOC_GOLD = ROOT / "runs" / "ALN-EXP-027" / "so_doc_gold.jsonl"
BO = ("pilot_t11", "e2", "q4_exp032", "stage1_L01", "gold_e3")      # thứ tự ảnh trong task
TEN = {"pilot_t11": "P", "e2": "E2", "q4_exp032": "Q4", "stage1_L01": "L01", "gold_e3": "E3"}
CU, MOI = "crushed", "long scratch"
SAI_PX, SAI_GOC = 0.5, 0.01
TIEN_TO = "ALN-176 crushed"


def _sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def _r(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def _w(p, d):
    Path(p).parent.mkdir(parents=True, exist_ok=True)
    Path(p).write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")


def _ghi_gold(buoc, sha):
    with open(SO_DOC_GOLD, "a", encoding="utf-8") as f:
        f.write(json.dumps({"at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "buoc": buoc, "gold_sha256": sha,
                            "script_sha256": _sha(__file__)}) + "\n")


def doc_bo(buoc):
    """5 bộ nhãn từ data_sources.yaml → {bo: {"anh": [...], "nhan": {...}, "tep": path, "sha": sha}}; kiểm sha danh sách + nhãn."""
    reg = {b["id"]: b for b in yaml.safe_load((ROOT / "configs" / "data_sources.yaml").read_text(encoding="utf-8"))["bo_nhan"]}
    out = {}
    for bo in BO:
        r = reg[bo]
        for k, ks in (("danh_sach", "danh_sach_sha256"), ("nhan", "nhan_sha256")):
            if _sha(ROOT / r[k]) != r[ks]:
                raise SystemExit(f"[cvat_crushed] {bo}: sha {k} lệch data_sources.yaml — dừng")
        if bo == "gold_e3":
            _ghi_gold(buoc, r["nhan_sha256"])
        ds = _r(ROOT / r["danh_sach"])
        out[bo] = {"anh": ds[r.get("khoa_ds", "anh")], "nhan": _r(ROOT / r["nhan"]), "tep": r["nhan"], "sha": r["nhan_sha256"]}
    return out


def diem_cvat(b):
    """box khoá (bbox AABB + rotation / obb tuỳ chọn, CA-024) → (points CVAT chưa xoay [x1, y1, x2, y2], rotation)."""
    if b.get("obb"):
        o = b["obb"]
        cx, cy = sum(p[0] for p in o) / 4, sum(p[1] for p in o) / 4
        w, h = math.dist(o[0], o[1]), math.dist(o[1], o[2])
        return [cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], float(b.get("rotation", 0.0))
    x, y, w, h = b["bbox"]
    return [x, y, x + w, y + h], 0.0


def gom(bo_nhan):
    """→ (ảnh: [{bo, ma, path, sha256, ten}], box: [{box_id, bo, ma, i, muc, points, rotation}]) — chỉ ảnh có ≥ 1 box crushed."""
    anh, box = [], []
    for bo in BO:
        d = bo_nhan[bo]
        path = {a["ma"]: a for a in d["anh"]}
        for ma in sorted(d["nhan"]["anh"]):
            bx = [(i, b) for i, b in enumerate(d["nhan"]["anh"][ma]["box"]) if b["lop"] == CU]
            if not bx:
                continue
            a = path[ma]
            anh.append({"bo": bo, "ma": ma, "path": a["path"], "sha256": a["sha256"], "ten": Path(a["path"]).name})
            for i, b in bx:
                pts, rot = diem_cvat(b)
                box.append({"box_id": f"{bo}|{ma}|{i}", "bo": bo, "ma": ma, "i": i, "muc": b.get("muc"), "points": pts, "rotation": rot})
    if len({a["ten"] for a in anh}) != len(anh):
        raise SystemExit("[cvat_crushed] trùng tên tệp ảnh giữa các bộ — CVAT ánh xạ khung theo tên sẽ sai")
    return anh, box


def _lech_goc(a, b):
    d = abs(a - b) % 360
    return min(d, 360 - d)


def khop(goc, keo):
    """goc: box đã đẩy · keo: [{khung: (bo, ma), lop, muc, points, rotation}] → (kết quả theo box_id, lỗi).
    Khớp theo hình (cùng ảnh, toạ độ ≤ 0,5 px, góc ≤ 0,01°). Box gốc không khớp = bị dời / xoá; box kéo thừa = thêm / dời."""
    con = list(range(len(keo)))
    kq, loi = {}, []
    for g in goc:
        j = next((j for j in con if keo[j]["khung"] == (g["bo"], g["ma"])
                  and max(abs(a - b) for a, b in zip(keo[j]["points"], g["points"])) <= SAI_PX
                  and _lech_goc(keo[j]["rotation"], g["rotation"]) <= SAI_GOC), None)
        if j is None:
            loi.append(f"{g['box_id']}: không tìm thấy (box bị dời hoặc xoá)")
            continue
        con.remove(j)
        k = keo[j]
        kq[g["box_id"]] = {"lop": k["lop"], "muc": k["muc"], "muc_cu": g["muc"], "doi": k["lop"] != CU}
    loi += [f"{keo[j]['khung'][0]} {keo[j]['khung'][1]}: box thừa ({keo[j]['lop']}) — đã dời hoặc thêm" for j in con]
    thieu = [f"{i}: đổi sang {v['lop']} nhưng chưa chọn mức" for i, v in kq.items()
             if v["doi"] and v["muc_cu"] is not None and v["muc"] in (None, "", C.CHUA_CHON)]
    return kq, loi, thieu


def nhan_moi(nhan, bo, kq):
    """Tệp nhãn khoá cũ + kết quả → bản mới (chỉ đổi lop / muc của box crushed theo box_id; box khác giữ nguyên)."""
    d = json.loads(json.dumps(nhan))
    so = 0
    for ma, v in d["anh"].items():
        for i, b in enumerate(v["box"]):
            r = kq.get(f"{bo}|{ma}|{i}")
            if r is None:
                if b["lop"] == CU:
                    raise SystemExit(f"[cvat_crushed] {bo}|{ma}|{i}: box crushed chưa có kết quả — dừng")
                continue
            if r["doi"]:
                b["lop"] = r["lop"]
                if "muc" in b:
                    b["muc"] = r["muc"]
                so += 1
            elif "muc" in b and r["muc"] not in (None, "", C.CHUA_CHON):
                b["muc"] = r["muc"]
    return d, so


def _labels(tax):
    """2 nhãn rectangle: crushed · long scratch, thuộc tính `muc` (light / important) + `box_id` (văn bản, phụ)."""
    lop = {c["name"]: c for c in tax["classes"]}
    return [{"name": n, "type": "rectangle",
             "attributes": [{"name": "muc", "mutable": True, "input_type": "select", "default_value": C.CHUA_CHON,
                             "values": [C.CHUA_CHON] + list(lop[n]["muc"])},
                            {"name": "box_id", "mutable": True, "input_type": "text", "default_value": "", "values": [""]}]}
            for n in (CU, MOI)]


def _client():
    from stage1_lo import _client as c
    return c()


def _keo(cl, st, anh):
    p, t = cl.projects.retrieve(st["project_id"]), cl.tasks.retrieve(st["task_id"])
    labels = {x.to_dict()["id"]: x.to_dict() for x in p.get_labels()}
    khung = {a["ten"]: (a["bo"], a["ma"]) for a in anh}
    frames = [khung[Path(f.name).name] for f in t.get_frames_info()]
    out = []
    for s in t.get_annotations().shapes:
        s = s.to_dict()
        l = labels[s["label_id"]]
        names = {a["id"]: a["name"] for a in l["attributes"]}
        at = {names[a["spec_id"]]: a["value"] for a in s.get("attributes", []) if a["spec_id"] in names}
        out.append({"khung": frames[s["frame"]], "lop": l["name"], "muc": at.get("muc"), "box_id": at.get("box_id", ""),
                    "points": [float(x) for x in s["points"][:4]], "rotation": float(s.get("rotation") or 0.0)})
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("lenh", choices=["dem", "tao", "kiem", "khoa"])
    a = ap.parse_args(argv)
    bo_nhan = doc_bo(f"ALN-176 {a.lenh} (xem lại nhãn crushed theo QĐ 138 — không chấm)")
    anh, box = gom(bo_nhan)
    if a.lenh == "dem":
        for bo in BO:
            print(f"  {TEN[bo]:>3}: {sum(b['bo'] == bo for b in box):3d} box crushed · {sum(x['bo'] == bo for x in anh):2d} ảnh")
        print(f"  tổng {len(box)} box · {len(anh)} ảnh")
        return 0
    st_p = OUT / "cvat.json"
    if a.lenh == "tao":
        if st_p.exists():
            raise SystemExit(f"[cvat_crushed] đã có {st_p} — chạy `kiem`")
        loi = [f"thiếu / sha lệch {x['path']}" for x in anh if not (KHO / x["path"]).exists() or _sha(KHO / x["path"]) != x["sha256"]]
        if loi:
            raise SystemExit("[cvat_crushed] " + "; ".join(loi))
        from cvat_sdk.api_client import models
        tax = C.load()
        with _client() as cl:
            v = C.version_info(tax)
            p = cl.projects.create({"name": f"{TIEN_TO} | QĐ 138 | tax {v['taxonomy_version']} | {len(box)} box", "labels": _labels(tax)})
            t = cl.tasks.create_from_data(
                spec={"name": f"{TIEN_TO} — {len(anh)} ảnh, {len(box)} box crushed: giữ (dập thật) hay đổi long scratch + chọn lại mức; "
                              "không dời / xoá / thêm box", "project_id": p.id},
                resources=[str(KHO / x["path"]) for x in anh], data_params={"sorting_method": "predefined", "image_quality": 100})
            labels = {x.to_dict()["name"]: x.to_dict() for x in p.get_labels()}
            ids = {at["name"]: at["id"] for at in labels[CU]["attributes"]}
            fr = {Path(f.name).name: i for i, f in enumerate(t.get_frames_info())}
            ten = {(x["bo"], x["ma"]): x["ten"] for x in anh}
            shapes = [models.LabeledShapeRequest(
                type="rectangle", label_id=labels[CU]["id"], frame=fr[ten[(b["bo"], b["ma"])]], points=b["points"], rotation=b["rotation"],
                occluded=False, z_order=0, source="manual",
                attributes=[models.AttributeValRequest(spec_id=ids["muc"], value=b["muc"] or C.CHUA_CHON),
                            models.AttributeValRequest(spec_id=ids["box_id"], value=b["box_id"])]) for b in box]
            t.set_annotations(models.LabeledDataRequest(shapes=shapes))
            jobs = [j.id for j in t.get_jobs()]
            _w(st_p, {"project_id": p.id, "task_id": t.id, "jobs": jobs, "tao_luc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                      "so_anh": len(anh), "so_box": len(box), "nguon": {bo: bo_nhan[bo]["sha"] for bo in BO}})
            kq, loi, _ = khop(box, _keo(cl, json.loads(st_p.read_text(encoding="utf-8")), anh))
        _w(OUT / "khu_hoi.json", {"DAT": not loi and len(kq) == len(box), "so_box": len(box), "khop": len(kq), "loi": loi})
        print(f"[cvat_crushed] project {p.id} · task {t.id} · job {jobs} · {len(anh)} ảnh · {len(box)} box · khứ hồi "
              + ("ĐẠT" if not loi and len(kq) == len(box) else f"KHÔNG ĐẠT ({len(loi)} lỗi) — không giao") )
        return 0 if not loi else 1
    st = _r(st_p)
    if st["nguon"] != {bo: bo_nhan[bo]["sha"] for bo in BO}:
        raise SystemExit("[cvat_crushed] data_sources.yaml đã trỏ sang nhãn khác lúc `tao` (đã khoá bản mới?) — task 55 xong, không chạy lại")
    if a.lenh == "kiem":
        with _client() as cl:
            keo = _keo(cl, st, anh)
        kq, loi, thieu = khop(box, keo)
        tk = {bo: {"doi": sum(v["doi"] for k, v in kq.items() if k.startswith(bo + "|")),
                   "giu": sum(not v["doi"] for k, v in kq.items() if k.startswith(bo + "|"))} for bo in BO}
        _w(OUT / "ket_qua.json", {"luc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "task_id": st["task_id"],
                                  "theo_bo": tk, "loi": loi, "con_thieu": thieu, "box": kq})
        print(f"[cvat_crushed] {len(kq)} / {len(box)} box khớp · đổi {sum(v['doi'] for v in kq.values())} · "
              f"giữ {sum(not v['doi'] for v in kq.values())} · lỗi {len(loi)} · còn thiếu {len(thieu)}"
              + "".join(f"\n  {TEN[bo]}: đổi {v['doi']} · giữ {v['giu']}" for bo, v in tk.items())
              + "".join(f"\n  - {x}" for x in (loi + thieu)[:30]))
        return 0 if not (loi or thieu) else 1
    kq = _r(OUT / "ket_qua.json")
    if kq["loi"] or kq["con_thieu"] or len(kq["box"]) != len(box):
        raise SystemExit("[cvat_crushed] ket_qua.json còn lỗi / thiếu — chạy `kiem` lại sau khi Andy sửa")
    ngay = time.strftime("%Y%m%d", time.gmtime())
    for bo in BO:
        d, so = nhan_moi(bo_nhan[bo]["nhan"], bo, kq["box"])
        d["ALN_176"] = {"tu": bo_nhan[bo]["tep"], "tu_sha256": bo_nhan[bo]["sha"], "doi_crushed_sang_long_scratch": so,
                        "ly_do": "QĐ 138 · ALN-RPT-021 — Andy xem lại từng box crushed trên CVAT task " + str(st["task_id"])}
        p = OUT / "cvat" / f"{bo}_khoa_{ngay}_qd138.json"
        _w(p, d)
        print(f"  {TEN[bo]:>3}: đổi {so} · {p.relative_to(ROOT).as_posix()} · sha {_sha(p)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
