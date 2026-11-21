#!/usr/bin/env python3
"""T8 round-trip CVAT thật cho bộ lớp (ALN-FID-007 v1.1 §3.3, §4 T8 + T12a · bước 2 / J01 · QĐ 55 — một project thử, xoá sau).

  python scripts/cvat_t8.py tao     # tạo project `ALN-T8 …` (nhãn sinh từ classes.cvat_labels) + 1 task 1 ảnh Hydro
  -> Andy mở task trong CVAT: vẽ 7 box, MỖI LỚP 1 box, chọn mức bất kỳ hợp lệ; vẽ thêm 1 box `deposit` để NGUYÊN mức "__chua_chon__"; Save
  python scripts/cvat_t8.py kiem    # đọc lại nhãn + annotation, kiểm, ghi runs/ALN-043/t8/ket_qua.json
  python scripts/cvat_t8.py xoa --chac   # xoá project thử

Đăng nhập: biến môi trường ALN_CVAT_HOST / ALN_CVAT_USER / ALN_CVAT_PASS / ALN_CVAT_ORG (QĐ 13; không dự phòng LVL_CVAT_*). Không in mật khẩu.
Phần kiểm (`doc_shapes`, `kiem_t8`) là hàm thuần — tests/test_cvat_t8.py.
"""
import argparse
import json
import os
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
from autoline import classes as C  # noqa: E402

OUT = ROOT / "runs" / "ALN-043" / "t8"
ANH = ROOT / "data" / "raw" / "cableinspect_ad" / "Cable_1" / "images" / "01" / "C01_A01_frame_000000.png"   # Hydro công khai, không phải LineVue
TIEN_TO = "ALN-T8"


def ten_project(tax):
    """Phiên bản bộ lớp ghi vào metadata project (T12a cấp 1): tên project."""
    v = C.version_info(tax)
    return f"{TIEN_TO} | {v['taxonomy_id']} | tax {v['taxonomy_version']} | pol {v['annotation_policy_version']} | sha {v['manifest_sha256'][:12]}"


def doc_ten_project(ten):
    p = [x.strip() for x in ten.split("|")]
    if len(p) != 5 or p[0] != TIEN_TO:
        raise ValueError(f"tên project lạ: {ten!r}")
    return {"taxonomy_id": p[1], "taxonomy_version": p[2].removeprefix("tax "), "annotation_policy_version": p[3].removeprefix("pol "),
            "manifest_sha256_12": p[4].removeprefix("sha ")}


def doc_shapes(shapes, labels):
    """Shape CVAT -> annotation chuẩn. Ánh xạ THEO TÊN nhãn (id CVAT không phải id chuẩn — FID-007 §3.1)."""
    by_id = {l["id"]: l for l in labels}
    out = []
    for s in shapes:
        l = by_id[s["label_id"]]
        muc_id = {a["id"] for a in l.get("attributes", []) if a["name"] == "muc"}
        muc = next((a["value"] for a in s.get("attributes", []) if a["spec_id"] in muc_id), None)
        x1, y1, x2, y2 = s["points"][:4]
        out.append({"lop": l["name"], "muc": muc, "bbox": [x1, y1, x2 - x1, y2 - y1]})
    return out


def _cau_hinh(labels):
    keep = ("name", "input_type", "default_value", "values", "mutable")
    return sorted((l["name"], l.get("type"), tuple(tuple(sorted((k, tuple(v) if isinstance(v, list) else v) for k, v in a.items() if k in keep))
                                                   for a in l.get("attributes", []))) for l in labels)


def kiem_t8(shapes, labels, ten, tax):
    loi = []
    if _cau_hinh(labels) != _cau_hinh(C.cvat_labels(tax)):
        loi.append("cấu hình nhãn CVAT đọc lại lệch cấu hình sinh từ manifest (mất / đổi lớp, mức, mặc định)")
    try:
        v = doc_ten_project(ten)
        want = C.version_info(tax)
        if v != {k: x for k, x in want.items() if k != "manifest_sha256"} | {"manifest_sha256_12": want["manifest_sha256"][:12]}:
            loi.append(f"phiên bản trên project lệch manifest hiện tại: {v}")
    except ValueError as ex:
        loi.append(str(ex))
    chac, chan = Counter(), 0
    for a in doc_shapes(shapes, labels):
        try:
            if C.validate_annotation(a, tax) == "box_chac":
                chac[a["lop"]] += 1
        except C.ChuaHoanTat:
            chan += 1
        except C.TaxonomyError as ex:
            loi.append(f"box sai: {ex}")
    thieu = [c["name"] for c in tax["classes"] if not chac[c["name"]]]
    if thieu:
        loi.append(f"thiếu box chắc cho lớp: {thieu}")
    if not chan:
        loi.append("không có box để trống mức — chưa kiểm được validator chặn 'vẽ xong'")
    return {"ket_luan": "KHÔNG ĐẠT" if loi else "ĐẠT", "lop_du": 7 - len(thieu), "box_chac": dict(chac), "chan_dung": chan, "loi": loi,
            "version": C.version_info(tax)}


def _client():
    from cvat_sdk import make_client
    miss = [k for k in ("ALN_CVAT_HOST", "ALN_CVAT_USER", "ALN_CVAT_PASS", "ALN_CVAT_ORG") if not os.environ.get(k)]
    if miss:
        raise SystemExit(f"[cvat_t8] thiếu biến môi trường {miss}")
    cl = make_client(os.environ["ALN_CVAT_HOST"], credentials=(os.environ["ALN_CVAT_USER"], os.environ["ALN_CVAT_PASS"]))
    muon = os.environ["ALN_CVAT_ORG"]
    # CVAT phân biệt hoa thường slug (org thật = "AUTOLINE", biến = "autoline" → 404, phiên 68 Tin #2650)
    co = [o.slug for o in cl.organizations.list()]
    cl.organization_slug = next((s for s in co if s == muon), None) or next((s for s in co if s.lower() == muon.lower()), muon)
    return cl


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("lenh", choices=["tao", "kiem", "xoa"])
    ap.add_argument("--chac", action="store_true")
    a = ap.parse_args(argv)
    tax = C.load()
    OUT.mkdir(parents=True, exist_ok=True)
    st = OUT / "tao.json"
    with _client() as cl:
        if a.lenh == "tao":
            if st.exists():
                raise SystemExit(f"[cvat_t8] đã có {st} — chạy `kiem` hoặc `xoa --chac` trước")
            p = cl.projects.create({"name": ten_project(tax), "labels": C.cvat_labels(tax)})
            t = cl.tasks.create_from_data(spec={"name": f"{TIEN_TO} task", "project_id": p.id}, resources=[str(ANH)])
            st.write_text(json.dumps({"project_id": p.id, "task_id": t.id, "ten": p.name, "version": C.version_info(tax)}, ensure_ascii=False, indent=1),
                          encoding="utf-8")
            print(f"[cvat_t8] đã tạo project {p.id} · task {t.id}. Mở CVAT → task '{TIEN_TO} task': vẽ 7 box (mỗi lớp 1, chọn mức) + 1 box deposit để "
                  f"nguyên mức '{C.CHUA_CHON}' → Save → chạy `kiem`.")
            return 0
        s = json.loads(st.read_text(encoding="utf-8"))
        p = cl.projects.retrieve(s["project_id"])
        if a.lenh == "xoa":
            if not a.chac:
                raise SystemExit("[cvat_t8] thêm --chac để xoá project thử")
            p.remove()
            st.rename(OUT / "tao_da_xoa.json")
            print(f"[cvat_t8] đã xoá project {s['project_id']}")
            return 0
        labels = [l.to_dict() for l in p.get_labels()]
        shapes = [x.to_dict() for x in cl.tasks.retrieve(s["task_id"]).get_annotations().shapes]
        r = kiem_t8(shapes, labels, p.name, tax)
        (OUT / "ket_qua.json").write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"[cvat_t8] T8: {r['ket_luan']} · lớp đủ {r['lop_du']} / 7 · box chặn {r['chan_dung']} · lỗi {r['loi'] or 'không'}")
        return 0 if r["ket_luan"] == "ĐẠT" else 1


if __name__ == "__main__":
    sys.exit(main())
