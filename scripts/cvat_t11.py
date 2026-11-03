#!/usr/bin/env python3
"""T11 pilot LineVue trên CVAT local (ALN-FID-007 §3.7, ALN-044 · bước 2 / J01 · Andy #533–#535 "làm cvat" thay runs/ALN-044/pilot/ve.html).

  python scripts/cvat_t11.py tao [--vong 1]   # tạo project `ALN-T11 …` (7 lớp + `bat_dinh` + thẻ `ca_anh`) + task 25 ảnh pilot, thứ tự P01–P25
  -> Andy mở task trong CVAT: vẽ box lớp + chọn mức; vùng không chắc / ngoài 7 lớp → box `bat_dinh` + chọn `ly_do`;
     mỗi ảnh gắn thẻ `ca_anh` (không lỗi · mờ · vướng · ghi chú) khi cần; Save
  python scripts/cvat_t11.py kiem [--vong 1]  # đọc annotation → runs/ALN-044/cvat/vong<N>.json + báo ảnh / box còn thiếu

Ảnh: runs/ALN-044/pilot/danh_sach.json (seed 20261031, không video gold). CVAT ở localhost — ảnh khách không ra khỏi máy.
Task tạo ra KHÔNG có đề xuất GPT (vẽ mù). Đăng nhập: ALN_CVAT_HOST / USER / PASS / ORG (như cvat_t8.py). Không in mật khẩu.
Phần đọc (`cvat_labels_t11`, `doc_task`) là hàm thuần — tests/test_cvat_t11.py.
"""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts"))
from autoline import classes as C  # noqa: E402
from cvat_t8 import _client  # noqa: E402

PILOT = ROOT / "runs" / "ALN-044" / "pilot" / "danh_sach.json"
RAW = ROOT / "data" / "raw" / "linevue"
OUT = ROOT / "runs" / "ALN-044" / "cvat"
TIEN_TO = "ALN-T11"
BAT_DINH = "bat_dinh"
CA_ANH = "ca_anh"
# mã người được chọn (D1b): nguoi_duyet + ngoai_pham_vi; mã máy không cho người dùng (luật 1)
LY_DO = [(r, t) for t in ("nguoi_duyet", "ngoai_pham_vi") for r in C.UNCERTAINTY[t]]
# 6 chỗ vướng FID-007 §3.7 (giống tao_pilot.py VUONG) — tên thuộc tính ASCII
VUONG = {"vuong_lop": "không xác định được lớp", "vuong_muc": "không phân biệt được mức", "vuong_soi_tham_chieu": "không tìm được sợi tham chiếu",
         "vuong_hai_lop_chong": "hai lớp chồng nhau", "vuong_ranh_gioi_box": "không rõ ranh giới box", "vuong_ngoai_7_lop": "hiện tượng ngoài 7 lớp"}
CO = ("khong_loi", "mo") + tuple(VUONG)


def cvat_labels_t11(tax):
    """7 lớp (đúng cvat_labels — T8 đã ĐẠT) + rectangle `bat_dinh` (ly_do mã đóng) + tag `ca_anh` (cờ cả ảnh)."""
    bd = {"name": BAT_DINH, "type": "rectangle",
          "attributes": [{"name": "ly_do", "mutable": True, "input_type": "select", "default_value": C.CHUA_CHON,
                          "values": [C.CHUA_CHON] + [r for r, _ in LY_DO]}]}
    ca = {"name": CA_ANH, "type": "tag",
          "attributes": [{"name": k, "mutable": True, "input_type": "checkbox", "default_value": "false", "values": ["false"]} for k in CO]
          + [{"name": "ghi_chu", "mutable": True, "input_type": "text", "default_value": "", "values": [""]}]}
    return C.cvat_labels(tax) + [bd, ca]


def ten_project(tax, vong):
    v = C.version_info(tax)
    return f"{TIEN_TO} vòng {vong} | {v['taxonomy_id']} | tax {v['taxonomy_version']} | pol {v['annotation_policy_version']} | sha {v['manifest_sha256'][:12]}"


def doc_pilot(path=PILOT):
    d = json.loads(Path(path).read_text(encoding="utf-8"))
    return [{"ma": a["ma"], "path": a["path"], "ten": Path(a["path"]).name, "sha256": a["sha256"]} for a in d["anh"]]


def _attr(obj, label):
    names = {a["id"]: a["name"] for a in label.get("attributes", [])}
    return {names[a["spec_id"]]: a["value"] for a in obj.get("attributes", []) if a["spec_id"] in names}


def _hinh(s):
    """CA-024: CVAT lưu box xoay = `points` CHƯA xoay + `rotation` (độ, chiều kim đồng hồ quanh tâm, trục y hướng xuống).
    -> (bbox xywh = AABB bao box đã xoay, {} hoặc {rotation, obb: 4 đỉnh}). Không xoay → bbox như cũ, không thêm khoá."""
    import math
    x1, y1, x2, y2 = s["points"][:4]
    goc = float(s.get("rotation") or 0.0)
    if goc % 360 == 0:
        return [round(x1, 1), round(y1, 1), round(x2 - x1, 1), round(y2 - y1, 1)], {}
    cx, cy, hw, hh = (x1 + x2) / 2, (y1 + y2) / 2, (x2 - x1) / 2, (y2 - y1) / 2
    c, sn = math.cos(math.radians(goc)), math.sin(math.radians(goc))
    obb = [[round(cx + dx * c - dy * sn, 1), round(cy + dx * sn + dy * c, 1)] for dx, dy in ((-hw, -hh), (hw, -hh), (hw, hh), (-hw, hh))]
    ex, ey = abs(hw * c) + abs(hh * sn), abs(hw * sn) + abs(hh * c)
    return [round(cx - ex, 1), round(cy - ey, 1), round(2 * ex, 1), round(2 * ey, 1)], {"rotation": round(goc, 2), "obb": obb}


def doc_task(shapes, tags, labels, frames, anh, tax):
    """Annotation CVAT → bản ghi theo ảnh P01–P25 + danh sách còn thiếu. Ánh xạ THEO TÊN nhãn, khung → tên tệp → mã P."""
    by_id = {l["id"]: l for l in labels}
    ma_cua = {a["ten"]: a["ma"] for a in anh}
    fr = {i: ma_cua[Path(n).name] for i, n in enumerate(frames)}
    kq = {a["ma"]: {"box": [], "bat_dinh": [], "co": {k: False for k in CO}, "ghi_chu": ""} for a in anh}
    for t in tags:
        l = by_id[t["label_id"]]
        if l["name"] != CA_ANH:
            continue
        at, r = _attr(t, l), kq[fr[t["frame"]]]
        for k in CO:
            r["co"][k] = r["co"][k] or str(at.get(k, "false")).lower() == "true"
        r["ghi_chu"] = " | ".join(x for x in (r["ghi_chu"], at.get("ghi_chu", "")) if x)
    for s in shapes:
        l, r = by_id[s["label_id"]], kq[fr[s["frame"]]]
        bbox, xoay = _hinh(s)
        at = _attr(s, l)
        if l["name"] == BAT_DINH:
            r["bat_dinh"].append({"bbox": bbox, "ly_do": at.get("ly_do"), **xoay})
        else:
            r["box"].append({"lop": l["name"], "muc": at.get("muc"), "bbox": bbox, **xoay})
    thieu = []
    loai = dict(LY_DO)
    for ma, r in kq.items():
        if not (r["box"] or r["bat_dinh"] or r["co"]["khong_loi"] or r["co"]["mo"]):
            thieu.append(f"{ma}: chưa có box, chưa đánh 'không lỗi' / 'mờ'")
        for i, b in enumerate(r["box"], 1):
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
            "so_bat_dinh": sum(len(r["bat_dinh"]) for r in kq.values()), "version": C.version_info(tax)}


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("lenh", choices=["tao", "kiem"])
    ap.add_argument("--vong", type=int, default=1)
    a = ap.parse_args(argv)
    tax, anh = C.load(), doc_pilot()
    OUT.mkdir(parents=True, exist_ok=True)
    st = OUT / f"tao_vong{a.vong}.json"
    with _client() as cl:
        if a.lenh == "tao":
            if st.exists():
                raise SystemExit(f"[cvat_t11] đã có {st} — chạy `kiem`")
            files = [RAW / x["path"] for x in anh]
            miss = [str(f) for f in files if not f.exists()]
            if miss:
                raise SystemExit(f"[cvat_t11] thiếu ảnh: {miss}")
            p = cl.projects.create({"name": ten_project(tax, a.vong), "labels": cvat_labels_t11(tax)})
            t = cl.tasks.create_from_data(spec={"name": f"{TIEN_TO} vòng {a.vong} — 25 ảnh LineVue (mù, không đề xuất GPT)", "project_id": p.id},
                                          resources=[str(f) for f in files], data_params={"sorting_method": "predefined", "image_quality": 100})
            st.write_text(json.dumps({"project_id": p.id, "task_id": t.id, "ten": p.name, "vong": a.vong, "version": C.version_info(tax)},
                                     ensure_ascii=False, indent=1), encoding="utf-8")
            print(f"[cvat_t11] đã tạo project {p.id} · task {t.id} ({len(files)} ảnh). Mở CVAT → task '{TIEN_TO} vòng {a.vong}' → Job → vẽ → Save → `kiem`.")
            return 0
        s = json.loads(st.read_text(encoding="utf-8"))
        p, t = cl.projects.retrieve(s["project_id"]), cl.tasks.retrieve(s["task_id"])
        labels = [l.to_dict() for l in p.get_labels()]
        ann = t.get_annotations()
        frames = [f.name for f in t.get_frames_info()]
        r = doc_task([x.to_dict() for x in ann.shapes], [x.to_dict() for x in ann.tags], labels, frames, anh, tax)
        r |= {"vong": a.vong, "task_id": s["task_id"], "nguon": "Andy vẽ mù trên CVAT local"}
        (OUT / f"vong{a.vong}.json").write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
        da = sum(1 for x in r["anh"].values() if x["box"] or x["bat_dinh"] or x["co"]["khong_loi"] or x["co"]["mo"])
        print(f"[cvat_t11] vòng {a.vong}: đã làm {da} / {len(anh)} ảnh · {r['so_box']} box lớp · {r['so_bat_dinh']} bat_dinh · "
              f"còn thiếu {len(r['con_thieu'])}" + "".join(f"\n  - {x}" for x in r["con_thieu"]))
        return 0


if __name__ == "__main__":
    sys.exit(main())
