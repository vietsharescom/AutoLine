"""ALN-FID-009 v0.2 phần A (QĐ 131) — test viết TRƯỚC code (AIMS §9).
T1 khứ hồi (phá thử bỏ rotation phải đỏ, CA-024) · T2 đếm thao tác trên lô dựng sẵn · T3 guard gold · T4 mẫu âm chỉ từ người xoá ·
T6 một cấu hình khoá / lô · lý do xoá bắt buộc (QĐ 131 câu 5) · nhật ký thời gian active / idle · báo cáo lô N7 (N8 INCONCLUSIVE khi chưa có gold ẩn)."""
import copy

import pytest

from autoline import stage1 as S

SHA = "a" * 64


def _box(i, frame="A01", lop=S.NHAP, pts=(10, 10, 60, 30), rot=0.0, **kw):
    return {"box_id": f"L1-{frame}-{i:03d}", "frame": frame, "lop": lop, "points": list(pts), "rotation": rot,
            "nguon": kw.pop("nguon", "u2"), "tang": kw.pop("tang", "chac"), "loai_bo": S.CHUA_CHON, "cau_hinh_sha": SHA, **kw}


# ---------- T6: cấu hình khoá ----------
def test_t6_mot_cau_hinh_moi_lo():
    S.kiem_mot_cau_hinh([_box(1), _box(2)])
    lech = _box(3)
    lech["cau_hinh_sha"] = "b" * 64
    with pytest.raises(S.Stage1Error, match="cấu hình"):
        S.kiem_mot_cau_hinh([_box(1), lech])


def test_t6_doc_cau_hinh_sha(tmp_path):
    p = tmp_path / "cf.yaml"
    p.write_text("nguon: u2\ntop_k: 7\n", encoding="utf-8")
    cf, sha = S.doc_cau_hinh(p)
    assert cf["top_k"] == 7 and len(sha) == 64
    p.write_text("nguon: u2\ntop_k: 8\n", encoding="utf-8")
    assert S.doc_cau_hinh(p)[1] != sha


def test_gan_nhap_box_id_duy_nhat_va_mang_sha():
    preds = {"A01": [{"points": [0, 0, 5, 5], "nguon": "gpt"}, {"points": [9, 9, 20, 20], "nguon": "hydro1"}], "A02": []}
    bx = S.gan_nhap(preds, SHA, "L1")
    assert [b["box_id"] for b in bx] == ["L1-A01-000", "L1-A01-001"]
    assert all(b["cau_hinh_sha"] == SHA and b["lop"] == S.NHAP and b["loai_bo"] == S.CHUA_CHON for b in bx)


# ---------- T1: khứ hồi ----------
def test_t1_khu_hoi_khop():
    goc = [_box(1, rot=17.5), _box(2)]
    keo = copy.deepcopy(goc)
    keo[0]["points"] = [p + 0.4 for p in keo[0]["points"]]          # sai ≤ 0,5 px vẫn khớp
    assert S.kiem_khu_hoi(goc, keo) == []


@pytest.mark.parametrize("hong, mau", [
    (lambda b: b.update(rotation=0.0), "rotation"),                    # phá thử CA-024: mất góc xoay
    (lambda b: b.update(points=[p + 1.0 for p in b["points"]]), "toạ độ"),
    (lambda b: b.update(lop="crushed"), "lớp"),
    (lambda b: b.update(nguon="gpt"), "nguon"),
])
def test_t1_khu_hoi_bat_lech(hong, mau):
    goc = [_box(1, rot=17.5)]
    keo = copy.deepcopy(goc)
    hong(keo[0])
    loi = S.kiem_khu_hoi(goc, keo)
    assert loi and mau in loi[0]


def test_t1_khu_hoi_thieu_thua_box():
    goc = [_box(1), _box(2)]
    assert any("thiếu" in x for x in S.kiem_khu_hoi(goc, goc[:1]))
    them = copy.deepcopy(goc) + [dict(_box(3), box_id="")]
    assert any("thừa" in x for x in S.kiem_khu_hoi(goc, them))


def test_t1_cvat_qua_lai():
    """Chuyển box nội bộ → shape CVAT → box nội bộ: không mất rotation / box_id / nguon."""
    labels = S.labels_stage1(["crushed", "long_scratch"])
    labels = [dict(l, id=i + 1, attributes=[dict(a, id=100 * (i + 1) + j) for j, a in enumerate(l.get("attributes", []))])
              for i, l in enumerate(labels)]
    goc = [_box(1, rot=33.0), _box(2, lop="crushed")]
    frames = {"A01": 0}
    shapes = [S.sang_cvat(b, labels, frames) for b in goc]
    ve = [S.tu_cvat(s, labels, ["A01"]) for s in shapes]
    for b in ve:
        b["cau_hinh_sha"] = SHA
    assert S.kiem_khu_hoi(goc, ve) == []


# ---------- T2: đếm thao tác trên lô dựng sẵn ----------
def _lo_dung_san():
    goc = [_box(i, frame="A01" if i < 5 else "A02", pts=(10 * i, 10, 10 * i + 40, 30)) for i in range(8)]
    goc.append(_box(8, frame="A03"))                                   # ảnh A03: người giữ nguyên → chấp nhận nguyên
    cuoi = copy.deepcopy(goc)
    by = {b["box_id"]: b for b in cuoi}
    by["L1-A01-000"]["loai_bo"] = "shadow"                               # xoá có lý do (giữ box, chọn lý do)
    del_id = "L1-A01-001"
    cuoi = [b for b in cuoi if b["box_id"] != del_id]                  # xoá thẳng, không lý do → vi phạm
    by["L1-A01-002"]["points"] = [20, 10, 120, 60]                     # sửa hình
    by["L1-A01-003"]["lop"] = "crushed"                                # gán lớp (nhap → lớp)
    by["L1-A01-004"]["lop"] = "crushed"
    by["L1-A01-004"]["points"] = [40, 10, 200, 90]                     # gán lớp + sửa hình
    by["L1-A02-005"]["lop"] = S.BAT_DINH                               # người đánh bất định
    cuoi.append({"box_id": "", "frame": "A02", "lop": "deposit", "points": [300, 300, 340, 330], "rotation": 0.0,
                 "nguon": "", "tang": "", "loai_bo": S.CHUA_CHON})     # thêm (vết máy sót)
    cuoi.append(dict(copy.deepcopy(by["L1-A02-006"]), points=[500, 500, 520, 520]))   # copy box → trùng box_id → thêm
    return goc, cuoi, del_id


def test_t2_dem_dung_tung_loai():
    goc, cuoi, del_id = _lo_dung_san()
    r = S.dem_thao_tac(goc, cuoi)
    d = r["dem"]
    assert d["xoa"] == 2 and d["sua_hinh"] == 2 and d["gan_lop"] == 2 and d["doi_lop"] == 0
    assert d["them"] == 2 and d["danh_bat_dinh"] == 1 and d["giu_nguyen"] == 3
    assert {x["box_id"]: x["ly_do"] for x in r["mau_am"]} == {"L1-A01-000": "shadow", del_id: S.KHONG_GHI}
    assert any(del_id in x for x in r["vi_pham"])                      # QĐ 131: xoá phải có lý do
    assert len(r["vet_sot"]) == 2
    assert r["theo_anh"]["A03"]["chap_nhan_nguyen"] is True
    assert r["theo_anh"]["A01"]["chap_nhan_nguyen"] is False


def test_t2_doi_lop_khi_may_da_dien_lop():
    goc = [_box(1, lop="crushed")]
    cuoi = copy.deepcopy(goc)
    cuoi[0]["lop"] = "long_scratch"
    r = S.dem_thao_tac(goc, cuoi)
    assert r["dem"]["doi_lop"] == 1 and r["dem"]["gan_lop"] == 0
    assert r["mau_kho_lop"] == [{"box_id": "L1-A01-001", "frame": "A01", "ai_class": "crushed", "lop_cuoi": "long_scratch"}]


def test_t2_ly_do_xoa_ngoai_danh_sach_bi_bat():
    goc = [_box(1)]
    cuoi = copy.deepcopy(goc)
    cuoi[0]["loai_bo"] = "no_idea"
    with pytest.raises(S.Stage1Error, match="lý do"):
        S.dem_thao_tac(goc, cuoi)


def test_t2_nhan_da_kiem_chi_box_con_lai_co_lop():
    goc, cuoi, _ = _lo_dung_san()
    r = S.dem_thao_tac(goc, cuoi)
    ids = {b["box_id"] for b in r["nhan_da_kiem"]}
    assert "L1-A01-000" not in ids and "L1-A01-003" in ids
    assert all(b["lop"] not in (S.NHAP, S.BAT_DINH) for b in r["nhan_da_kiem"])
    assert any("chưa gán lớp" in x for x in r["con_thieu"])            # box nhap người giữ mà chưa chọn lớp


# ---------- T4: mẫu âm chỉ từ người ----------
def test_t4_not_defect_cua_may_khong_vao_mau_am():
    goc = [_box(1, xac_minh={"ket_qua": "not_defect", "diem": 0.1}), _box(2)]
    cuoi = copy.deepcopy(goc)
    cuoi[1]["loai_bo"] = "texture"
    r = S.dem_thao_tac(goc, cuoi)
    assert [x["box_id"] for x in r["mau_am"]] == ["L1-A01-002"]


# ---------- T3: guard gold ----------
def test_t3_chon_lo_tu_choi_anh_gold():
    ung = [{"stem": f"s{i}", "run": f"r{i % 3}", "cum": i, "sha256": f"{i:064d}"} for i in range(30)]
    chan = lambda x: "anh gold" if x["stem"] in ("s1", "s2") else None   # noqa: E731
    lo = S.chon_lo(ung, 10, seed=1, chan=chan)
    assert len(lo["anh"]) == 10 and not {"s1", "s2"} & {a["stem"] for a in lo["anh"]}
    assert lo["bi_loai"] == {"s1": "anh gold", "s2": "anh gold"}
    assert max(lo["theo_luot"].values()) - min(lo["theo_luot"].values()) <= 1      # phân tầng đều theo lượt quay


def test_t3_chon_lo_moi_cum_mot_anh_va_tai_lap():
    ung = [{"stem": f"s{i}", "run": "r0", "cum": i // 2, "sha256": f"{i:064d}"} for i in range(20)]
    a = S.chon_lo(ung, 10, seed=7, chan=lambda x: None)
    assert len({x["cum"] for x in a["anh"]}) == len(a["anh"])
    assert a == S.chon_lo(ung, 10, seed=7, chan=lambda x: None)


def test_t3_kiem_lo_bat_gold_lot():
    with pytest.raises(S.Stage1Error, match="gold"):
        S.kiem_lo([{"stem": "x"}, {"stem": "y"}], chan=lambda x: "cum khoa 3" if x["stem"] == "y" else None)


# ---------- nhật ký thời gian (T5 đo trên lô thật) ----------
def test_nhat_ky_tach_active_idle():
    ev = [{"ts": 0, "frame": "A01"}, {"ts": 30, "frame": "A01"}, {"ts": 60, "frame": "A02"},
          {"ts": 400, "frame": "A02"}, {"ts": 410, "frame": "A02"}]
    r = S.nhat_ky(ev, nguong_idle=120)
    assert r["theo_anh"]["A01"] == {"active_s": 60, "idle_s": 0}
    assert r["theo_anh"]["A02"] == {"active_s": 10, "idle_s": 340}
    assert r["active_s"] == 70 and r["idle_s"] == 340


CSV_SU_KIEN = (
    "scope,obj_name,obj_id,obj_val,source,timestamp,count,duration,payload\r\n"
    'create:job,,54,,server,2026-11-04 23:53:48.000000+00:00,,0,"{""task_id"":54}"\r\n'
    'load:job,,,,client,2026-11-04 23:55:00.000000+00:00,,760,"{""client_id"": ""c1"", ""is_active"": true}"\r\n'
    'zoom:image,,,,client,2026-11-04 23:55:30.000000+00:00,,235,"{""client_id"": ""c1""}"\r\n'
    'send:working_time,,,,client,2026-11-04 23:55:40.000000+00:00,,0,"{""working_time"":40000}"\r\n'
    'change:frame,,,,client,2026-11-04 23:56:00.000000+00:00,,97,"{""from"": 0, ""to"": 1, ""client_id"": ""c1""}"\r\n'
    'resize:object,,,,client,2026-11-04 23:56:20.000000+00:00,,700,"{""client_id"": ""c1""}"\r\n'
    'resize:object,,,,client,2026-11-04 23:59:30.000000+00:00,,700,"{""client_id"": ""c1""}"\r\n'
    'send:working_time,,,,client,2026-11-04 23:59:40.000000+00:00,,0,"{""working_time"":30000}"\r\n')


def test_su_kien_csv_theo_doi_anh_dang_mo():
    """Lỗi L01 (ALN-RPT-020 §2.1): sự kiện người dùng không mang số ảnh → phải gán theo ảnh đang mở, không bỏ."""
    sk = S.su_kien_tu_csv(CSV_SU_KIEN)
    assert sk["working_time_s"] == 70.0
    assert all(e["scope"] != "create:job" for e in sk["su_kien"])                 # sự kiện máy chủ bỏ
    assert [e["frame"] for e in sk["su_kien"] if e["scope"] == "resize:object"] == [1, 1]
    r = S.nhat_ky(sk["su_kien"], nguong_idle=120)
    assert r["theo_anh"][0]["active_s"] == 60                                        # 23:55:00 → 23:56:00 trên ảnh 0
    assert r["theo_anh"][1] == {"active_s": 30, "idle_s": 190}                      # 20 s + 10 s active · 190 s lặng = idle


# ---------- báo cáo lô N7 / N8 ----------
def test_bao_cao_lo_n7_va_n8_inconclusive():
    goc, cuoi, _ = _lo_dung_san()
    tt = S.dem_thao_tac(goc, cuoi)
    tg = S.nhat_ky([{"ts": 0, "frame": "A01"}, {"ts": 60, "frame": "A02"}, {"ts": 120, "frame": "A03"}, {"ts": 130, "frame": "A03"}])
    bc = S.bao_cao_lo(tt, tg, ["A01", "A02", "A03"])
    assert bc["n7"]["ty_le_chap_nhan_nguyen"] == pytest.approx(1 / 3)
    assert bc["n7"]["thao_tac_anh"]["xoa"] == pytest.approx(2 / 3)
    assert bc["n7"]["phut_active_anh"] == pytest.approx(130 / 60 / 3)
    assert bc["n8"]["status"] == "INCONCLUSIVE"
