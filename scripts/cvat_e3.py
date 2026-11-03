#!/usr/bin/env python3
"""Gold E3 trên CVAT local (QĐ 112 bước 1 · kế hoạch thử nghiệm §00b / §00e): Andy vẽ tay mù 20 ảnh E3 → gold LineVue (không bao giờ train).

  python scripts/cvat_e3.py tao     # tạo project `ALN-E3 gold …` (7 lớp + `bat_dinh` + thẻ `ca_anh`, như T11) + task 20 ảnh E3, thứ tự E3-01…E3-20
  python scripts/cvat_e3.py kiem    # đọc annotation → runs/ALN-135/cvat/e3.json + báo ảnh / box còn thiếu

Ảnh: runs/ALN-135/e2_e3_danh_sach.json (khoá sha 8489faa9…, seed 20261103) — kiểm sha danh sách + sha từng ảnh trước khi tạo.
Nhãn / cờ / đọc annotation dùng lại cvat_t11 (cvat_labels_t11, doc_task, _hinh). Không có đề xuất máy (vẽ mù). Ảnh không ra khỏi máy.
Bấm giờ song song: `python scripts/bam_gio.py --tap e3`.
"""
import argparse
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts"))
from autoline import classes as C  # noqa: E402
import cvat_t11 as T  # noqa: E402

DS = ROOT / "runs" / "ALN-135" / "e2_e3_danh_sach.json"
DS_SHA = ROOT / "runs" / "ALN-135" / "e2_e3_danh_sach.sha256"
RAW = ROOT / "data" / "raw" / "linevue"
OUT = ROOT / "runs" / "ALN-135" / "cvat"
TIEN_TO = "ALN-E3 gold"


def doc_e3(path=DS, sha_path=DS_SHA):
    """20 ảnh E3 theo thứ tự khoá; dừng nếu sha danh sách lệch tệp khoá."""
    b = Path(path).read_bytes()
    khoa = Path(sha_path).read_text(encoding="utf-8").split()[0]
    if hashlib.sha256(b).hexdigest() != khoa:
        raise SystemExit("[cvat_e3] sha danh sách E2 / E3 lệch tệp khoá — dừng")
    d = json.loads(b)
    return [{"ma": a["ma"], "path": a["path"], "ten": Path(a["path"]).name, "sha256": a["sha256"], "video": a["video"]} for a in d["e3"]]


def kiem_anh(anh, raw=RAW):
    loi = []
    for a in anh:
        f = raw / a["path"]
        if not f.exists():
            loi.append(f"thiếu {a['path']}")
        elif hashlib.sha256(f.read_bytes()).hexdigest() != a["sha256"]:
            loi.append(f"sha lệch {a['path']}")
    if len({a["ten"] for a in anh}) != len(anh):
        loi.append("trùng tên tệp — doc_task ánh xạ theo tên sẽ sai")
    return loi


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("lenh", choices=["tao", "kiem"])
    a = ap.parse_args(argv)
    tax, anh = C.load(), doc_e3()
    OUT.mkdir(parents=True, exist_ok=True)
    st = OUT / "tao_e3.json"
    if a.lenh == "tao":
        if st.exists():
            raise SystemExit(f"[cvat_e3] đã có {st} — chạy `kiem`")
        loi = kiem_anh(anh)
        if loi:
            raise SystemExit("[cvat_e3] " + "; ".join(loi))
    with T._client() as cl:
        if a.lenh == "tao":
            v = C.version_info(tax)
            ten = f"{TIEN_TO} | {v['taxonomy_id']} | tax {v['taxonomy_version']} | pol {v['annotation_policy_version']} | sha {v['manifest_sha256'][:12]}"
            p = cl.projects.create({"name": ten, "labels": T.cvat_labels_t11(tax)})
            t = cl.tasks.create_from_data(spec={"name": f"{TIEN_TO} — 20 ảnh E3 LineVue (vẽ mù, không đề xuất máy, không bao giờ train)",
                                                "project_id": p.id},
                                          resources=[str(RAW / x["path"]) for x in anh],
                                          data_params={"sorting_method": "predefined", "image_quality": 100})
            st.write_text(json.dumps({"project_id": p.id, "task_id": t.id, "ten": p.name, "anh": [x["ma"] for x in anh], "version": v},
                                     ensure_ascii=False, indent=1), encoding="utf-8")
            jobs = [j.id for j in t.get_jobs()]
            print(f"[cvat_e3] đã tạo project {p.id} · task {t.id} · job {jobs} ({len(anh)} ảnh)")
            return 0
        s = json.loads(st.read_text(encoding="utf-8"))
        p, t = cl.projects.retrieve(s["project_id"]), cl.tasks.retrieve(s["task_id"])
        labels = [x.to_dict() for x in p.get_labels()]
        ann = t.get_annotations()
        frames = [f.name for f in t.get_frames_info()]
        r = T.doc_task([x.to_dict() for x in ann.shapes], [x.to_dict() for x in ann.tags], labels, frames, anh, tax)
        r |= {"task_id": s["task_id"], "nguon": "Andy vẽ mù trên CVAT local — gold E3 (không bao giờ train)"}
        (OUT / "e3.json").write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
        da = sum(1 for x in r["anh"].values() if x["box"] or x["bat_dinh"] or x["co"]["khong_loi"] or x["co"]["mo"])
        print(f"[cvat_e3] đã làm {da} / {len(anh)} ảnh · {r['so_box']} box lớp · {r['so_bat_dinh']} bat_dinh · còn thiếu {len(r['con_thieu'])}"
              + "".join(f"\n  - {x}" for x in r["con_thieu"]))
        return 0


if __name__ == "__main__":
    sys.exit(main())
