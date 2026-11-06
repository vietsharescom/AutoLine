#!/usr/bin/env python3
"""Gold E3 trên CVAT local (QĐ 112 bước 1 · kế hoạch thử nghiệm §00b / §00e): Andy vẽ tay mù 20 ảnh E3 → gold LineVue (không bao giờ train).

  python scripts/cvat_e3.py tao     # tạo project `ALN-E3 gold …` (7 lớp + `bat_dinh` + thẻ `ca_anh`, như T11) + task 20 ảnh E3, thứ tự E3-01…E3-20
  python scripts/cvat_e3.py kiem    # đọc annotation → runs/ALN-135/cvat/e3.json + báo ảnh / box còn thiếu
  python scripts/cvat_e3.py tao --tap e2 / kiem --tap e2   # E2: 10 ảnh vẽ tay bấm giờ → T_manual (bước 2b, Andy phiên 19 #933) → runs/ALN-135/cvat/e2.json
  python scripts/cvat_e3.py tao --tap q4 / kiem --tap q4   # lô quyết định EXP-032 bước 4: 30 ảnh kho chưa xem (QĐ 126) → runs/ALN-135/cvat/q4.json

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
TAP = {"e3": {"tien_to": "ALN-E3 gold", "ten_task": "20 ảnh E3 LineVue (vẽ mù, không đề xuất máy, không bao giờ train)",
              "nguon": "Andy vẽ mù trên CVAT local — gold E3 (không bao giờ train)"},
       "e2": {"tien_to": "ALN-E2 vẽ tay", "ten_task": "10 ảnh E2 LineVue (vẽ tay từ đầu, bấm giờ bam_gio.py --tap e2, không đề xuất máy)",
              "nguon": "Andy vẽ tay trên CVAT local — E2 đo giờ vẽ tay T_manual (bước 2b; không phải gold)"},
       "q4": {"tien_to": "ALN-EXP032 lô quyết định", "ten_task": "30 ảnh kho chưa xem (vẽ mù, không đề xuất máy; thước bước 4 EXP-032, QĐ 126)",
              "nguon": "Andy vẽ mù trên CVAT local — lô quyết định EXP-032 bước 4 (không train trước khi chấm xong)",
              "ds": ROOT / "runs" / "ALN-EXP-032" / "lo_quyet_dinh.json", "sha": ROOT / "runs" / "ALN-EXP-032" / "lo_quyet_dinh.sha256", "khoa": "anh"},
       "c39": {"tien_to": "ALN-189 ảnh cách ly (học)", "ten_task": "36 ảnh old_defect_folder — welded / bent (vẽ mù, không đề xuất máy; chỉ học — QĐ 152)",
               "nguon": "Andy vẽ mù trên CVAT local — 36 ảnh old_defect_folder thả cách ly mục đích train (QĐ 152; không gold / thước)",
               "ds": ROOT / "runs" / "ALN-189" / "danh_sach_khoa.json", "sha": ROOT / "runs" / "ALN-189" / "danh_sach_khoa.sha256", "khoa": "anh"}}


def doc_e3(path=DS, sha_path=DS_SHA, tap="e3"):
    """Ảnh tập `tap` (e3: 20 · e2: 10 · q4: 30) theo thứ tự khoá; dừng nếu sha danh sách lệch tệp khoá."""
    cf = TAP.get(tap, {})
    path, sha_path = cf.get("ds", path), cf.get("sha", sha_path)
    b = Path(path).read_bytes()
    khoa = Path(sha_path).read_text(encoding="utf-8").split()[0]
    if hashlib.sha256(b).hexdigest() != khoa:
        raise SystemExit(f"[cvat_e3] sha danh sách {tap} lệch tệp khoá — dừng")
    d = json.loads(b)
    return [{"ma": a["ma"], "path": a["path"], "ten": Path(a["path"]).name, "sha256": a["sha256"], "video": a.get("video", a.get("run"))}
            for a in d[cf.get("khoa", tap)]]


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
    ap.add_argument("--tap", choices=sorted(TAP), default="e3")
    a = ap.parse_args(argv)
    tax, anh, cf = C.load(), doc_e3(tap=a.tap), TAP[a.tap]
    OUT.mkdir(parents=True, exist_ok=True)
    st = OUT / f"tao_{a.tap}.json"
    if a.lenh == "tao":
        if st.exists():
            raise SystemExit(f"[cvat_e3] đã có {st} — chạy `kiem`")
        loi = kiem_anh(anh)
        if loi:
            raise SystemExit("[cvat_e3] " + "; ".join(loi))
    with T._client() as cl:
        if a.lenh == "tao":
            v = C.version_info(tax)
            ten = f"{cf['tien_to']} | {v['taxonomy_id']} | tax {v['taxonomy_version']} | pol {v['annotation_policy_version']} | sha {v['manifest_sha256'][:12]}"
            p = cl.projects.create({"name": ten, "labels": T.cvat_labels_t11(tax)})
            t = cl.tasks.create_from_data(spec={"name": f"{cf['tien_to']} — {cf['ten_task']}",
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
        r |= {"task_id": s["task_id"], "nguon": cf["nguon"]}
        (OUT / f"{a.tap}.json").write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
        da = sum(1 for x in r["anh"].values() if x["box"] or x["bat_dinh"] or x["co"]["khong_loi"] or x["co"]["mo"])
        print(f"[cvat_e3] đã làm {da} / {len(anh)} ảnh · {r['so_box']} box lớp · {r['so_bat_dinh']} bat_dinh · còn thiếu {len(r['con_thieu'])}"
              + "".join(f"\n  - {x}" for x in r["con_thieu"]))
        return 0


if __name__ == "__main__":
    sys.exit(main())
