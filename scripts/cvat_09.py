#!/usr/bin/env python3
"""ALN-FID-002 v0.6 §3.3 (QĐ 154 / 155): Andy CHẤM ĐIỂM MÙ ~10 ảnh `_09` trên CVAT local — chỉ điểm, không box, không lớp, không đề xuất máy.

  python scripts/cvat_09.py tao     # project `ALN-FID002 chấm điểm _09` (điểm `loi` · điểm `bat_dinh` · thẻ `khong_loi`) + task 10 ảnh theo chon_09_v1.json
  python scripts/cvat_09.py kiem    # đọc annotation → runs/ALN-FID-002/cvat/n09.json + báo ảnh còn thiếu
  python scripts/cvat_09.py khoa    # đủ 10 / 10 ảnh → projects/autoline/split/linevue/cham_diem_09_v1.json (sha) + ghi sổ đọc `_09`

Ảnh: projects/autoline/split/linevue/chon_09_v1.json (kiểm sha từng ảnh trước khi tạo). Đăng nhập ALN_CVAT_HOST / USER / PASS / ORG (cvat_t8). Ảnh không ra khỏi máy.
Phần đọc (`doc_diem`) là hàm thuần — tests/test_split_linevue.py.
"""
import argparse
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts"))
from autoline.split import linevue as L  # noqa: E402

CHON = L.OUT / "chon_09_v1.json"
RAW = ROOT / "data" / "raw" / "linevue"
OUT = ROOT / "runs" / "ALN-FID-002" / "cvat"
LOI, BAT_DINH, KHONG_LOI = "loi", "bat_dinh", "khong_loi"
LABELS = [{"name": LOI, "type": "points"}, {"name": BAT_DINH, "type": "points"}, {"name": KHONG_LOI, "type": "tag"},
          {"name": LOI + "_box", "type": "rectangle"}, {"name": BAT_DINH + "_box", "type": "rectangle"}]   # box khoanh nhanh: chỉ lấy TÂM làm điểm


def doc_anh(path=CHON):
    d = json.loads(Path(path).read_text(encoding="utf-8"))
    return [{"ma": f"N09-{i + 1:02d}", "path": a["path"], "ten": Path(a["path"]).name, "sha256": a["sha256"]} for i, a in enumerate(d["anh"])]


def doc_diem(shapes, tags, labels, frames, anh):
    """Annotation CVAT -> {ma: {diem: [{x, y, loai}], khong_loi}} + con_thieu. Một shape `points` có thể nhiều điểm (x1, y1, x2, y2…);
    box `loi_box` / `bat_dinh_box` (Andy 06/11: CVAT không hiện tool điểm) -> một điểm = TÂM box (không dùng cỡ box, không lớp).
    Ảnh xong = có >= 1 điểm hoặc thẻ khong_loi; có cả hai -> báo mâu thuẫn."""
    ten = {l["id"]: l["name"] for l in labels}
    by_ten = {a["ten"]: a["ma"] for a in anh}
    ma_frame = [by_ten[Path(f).name] for f in frames]
    out = {a["ma"]: {"path": a["path"], "sha256": a["sha256"], "diem": [], "khong_loi": False} for a in anh}
    for s in shapes:
        loai, p = ten.get(s["label_id"]), s["points"]
        if s.get("type") == "points" and loai in (LOI, BAT_DINH):
            xy = [(p[k], p[k + 1]) for k in range(0, len(p), 2)]
        elif s.get("type") == "rectangle" and loai in (LOI + "_box", BAT_DINH + "_box"):
            loai, xy = loai[:-4], [((p[0] + p[2]) / 2, (p[1] + p[3]) / 2)]
        else:
            raise ValueError(f"shape lạ (chỉ chấm điểm): {s.get('type')} {loai}")
        out[ma_frame[s["frame"]]]["diem"] += [{"x": round(x, 1), "y": round(y, 1), "loai": loai} for x, y in xy]
    for t in tags:
        if ten.get(t["label_id"]) == KHONG_LOI:
            out[ma_frame[t["frame"]]]["khong_loi"] = True
    thieu = [m for m, v in out.items() if not v["diem"] and not v["khong_loi"]]
    mau_thuan = [m for m, v in out.items() if v["khong_loi"] and any(d["loai"] == LOI for d in v["diem"])]
    return {"anh": out, "con_thieu": thieu, "mau_thuan": mau_thuan,
            "so_diem_loi": sum(d["loai"] == LOI for v in out.values() for d in v["diem"]),
            "so_bat_dinh": sum(d["loai"] == BAT_DINH for v in out.values() for d in v["diem"])}


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("lenh", choices=["tao", "kiem", "khoa"])
    a = ap.parse_args(argv)
    anh = doc_anh()
    OUT.mkdir(parents=True, exist_ok=True)
    st, kq = OUT / "tao_n09.json", OUT / "n09.json"
    if a.lenh == "khoa":
        r = json.loads(kq.read_text(encoding="utf-8"))
        if r["con_thieu"] or r["mau_thuan"]:
            raise SystemExit(f"[cvat_09] chưa khoá được: thiếu {r['con_thieu']} · mâu thuẫn {r['mau_thuan']}")
        out = L.OUT / "cham_diem_09_v1.json"
        if out.exists():
            raise SystemExit(f"[cvat_09] đã khoá {out} — sửa sau khoá = v2, không ghi đè")
        doc = {"fid": "ALN-FID-002 v0.6 §3.3", "qd": "QĐ 154 / 155", "chon_09_sha256": hashlib.sha256(CHON.read_bytes()).hexdigest(),
               "nguoi": "Andy (chấm điểm mù, không đề xuất máy)", "task_id": r["task_id"], **{k: r[k] for k in ("so_diem_loi", "so_bat_dinh", "anh")}}
        sha = L._ghi(out, doc)
        L.ghi_so_doc(L.OUT / "so_doc_09.jsonl", "nghiem_thu_09", f"khoá điểm Andy (sha {sha[:12]})")
        print(f"[cvat_09] đã khoá {out.name} sha {sha}")
        return 0
    from cvat_t8 import _client
    if a.lenh == "tao":
        if st.exists():
            raise SystemExit(f"[cvat_09] đã có {st} — chạy `kiem`")
        for x in anh:
            f = RAW / x["path"]
            if not f.is_file() or hashlib.sha256(f.read_bytes()).hexdigest() != x["sha256"]:
                raise SystemExit(f"[cvat_09] thiếu / sha lệch {x['path']}")
    with _client() as cl:
        if a.lenh == "tao":
            p = cl.projects.create({"name": "ALN-FID002 chấm điểm _09 (nghiệm thu, QĐ 154)", "labels": LABELS})
            t = cl.tasks.create_from_data(spec={"name": "ALN-FID002 — 10 ảnh _09: đặt ĐIỂM vào mỗi chỗ có lỗi (không box, không lớp, không đề xuất máy)",
                                                "project_id": p.id},
                                          resources=[str(RAW / x["path"]) for x in anh],
                                          data_params={"sorting_method": "predefined", "image_quality": 100})
            st.write_text(json.dumps({"project_id": p.id, "task_id": t.id, "anh": [x["ma"] for x in anh]}, ensure_ascii=False, indent=1), encoding="utf-8")
            print(f"[cvat_09] đã tạo project {p.id} · task {t.id} · job {[j.id for j in t.get_jobs()]} ({len(anh)} ảnh)")
            return 0
        s = json.loads(st.read_text(encoding="utf-8"))
        p, t = cl.projects.retrieve(s["project_id"]), cl.tasks.retrieve(s["task_id"])
        ann = t.get_annotations()
        r = doc_diem([x.to_dict() for x in ann.shapes], [x.to_dict() for x in ann.tags], [x.to_dict() for x in p.get_labels()],
                     [f.name for f in t.get_frames_info()], anh)
        r["task_id"] = s["task_id"]
        kq.write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"[cvat_09] {len(anh) - len(r['con_thieu'])} / {len(anh)} ảnh · {r['so_diem_loi']} điểm lỗi · {r['so_bat_dinh']} bat_dinh"
              f" · thiếu {r['con_thieu']} · mâu thuẫn {r['mau_thuan']}")
        return 0


if __name__ == "__main__":
    sys.exit(main())
