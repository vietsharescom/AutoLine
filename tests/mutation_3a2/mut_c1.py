"""T3 dot 3a-2: pha tung luat tren BAN CHEP repo (argv[1]); canary ghi ben canh phai do dung ten, khong phai loi dung test.
  python tests/mutation_3a2/mut_c1.py <ban chep>"""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(sys.argv[1])
MA = ROOT / "src/autoline/manifest.py"
PV = ROOT / "src/autoline/provenance.py"
PR = ROOT / "src/autoline/prep.py"
RX = ROOT / "scripts/run_exp.py"
g = {f: f.read_bytes().decode("utf-8").replace("\r\n", "\n") for f in (MA, PV, PR, RX)}
TEST = {MA: "tests/test_manifest.py", PV: "tests/test_provenance.py", PR: "tests/test_prep.py", RX: "tests/test_run_exp.py"}
DB = [
    # manifest
    (MA, "unparsed gan cum im lang (MF1)", 'if r["source"] == "unparsed":\n            r["no_run_frame"], r["linevue_cluster_id"], r["independence_status"] = True, None, "unparsed"\n        elif r["run"]', 'if r["run"]', ["MF1_ten_la"]),
    (MA, "bo bao changed (MF2)", 'if leak_guard.sha256_bytes(_read_once(*disk[p])) != rows[p]["file_sha256"]]', "if False]", ["MF2"]),
    (MA, "require_disk khong chan (MF2)", 'if d["missing"] or d["extra"] or d["changed"]:', "if False:", ["MF2"]),
    (MA, "bo bao thua (MF3)", "sorted(disk.keys() - rows.keys())", "[]", ["MF3_thua"]),
    (MA, "bo bao thieu (MF3)", "missing, extra = sorted(rows.keys() - disk.keys())", "missing, extra = []", ["MF3_thua"]),
    (MA, "cho gold kem train (MF4)", 'if "gold" in usage and "train_candidate" in usage:', "if False:", ["MF4_gold_kem"]),
    (MA, "usage ngoai danh sach (MF5)", " or any(u not in USAGE for u in usage)", "", ["MF5_usage"]),
    (MA, "usage rong (MF5)", " or not usage or ", " or ", ["MF5_usage"]),
    (MA, "bo kiem gold (MF9, MF4)", '    if gold:\n        raise ManifestError(f"anh video gold', '    if False:\n        raise ManifestError(f"anh video gold', ["MF9_vai_tro_development", "MF4_train_candidate_tren"]),
    (MA, "chi kiem usage, bo role (MF9)", 'if role != "development" and "train_candidate" not in usage:', 'if "train_candidate" not in usage:', ["MF9_vai_tro_development"]),
    (MA, "chi kiem role, bo usage (MF4)", 'if role != "development" and "train_candidate" not in usage:', 'if role != "development":', ["MF4_train_candidate_tren"]),
    (MA, "bo kiem role la (MF9)", "    if role not in ROLES:\n", "    if False:\n", ["MF9_vai_tro_la"]),
    (MA, "khong ro video van qua (MF9)", "    if unknown:\n", "    if False:\n", ["MF9_khong_ro"]),
    (MA, "gap 31 thanh 1 cum (MF6)", 'r["frame"] - prev > gap', 'r["frame"] - prev > gap + 1', ["MF6_khoang_cach"]),
    (MA, "gap 30 tach cum (MF6)", 'r["frame"] - prev > gap', 'r["frame"] - prev >= gap', ["MF6_khoang_cach"]),
    (MA, "gom cum dong physical_unit (MF6)", '            r["independence_status"] = "estimated"\n', '            r["independence_status"] = "estimated"\n            r["physical_unit_id"] = r["linevue_cluster_id"]\n', ["MF6_khoang_cach", "MF6_khong_tu_dat"]),
    (MA, "gop nhan anh vao cum (MF6)", 'by_key[(r["run"], r["label"])].append(r)', 'by_key[(r["run"], "")].append(r)', ["MF6_khac_nhan"]),
    (MA, "build dat moc gio (MF7)", '"manifest_version": MANIFEST_VERSION,', '"manifest_version": str(__import__("time").time_ns()),', ["MF7"]),
    (MA, "trung noi dung gop physical_unit (MF8)", 'by[r["image_content_id"]].append(r["image_id"])', 'by[r["image_content_id"]].append(r["image_id"]); r["physical_unit_id"] = r["image_content_id"]', ["MF8_cung_sha", "MF8_khong_gop"]),
    (MA, "khong ghi quan he trung (MF8)", '"duplicates": exact_duplicates(rows)', '"duplicates": []', ["MF8_cung_sha"]),
    (MA, "content = sha tep (MF13)", 'content = leak_guard.canonical_pixels(im)[1]', "content = file_sha", ["MF13_khac_byte", "MF13_ham"]),
    (MA, "content chi theo co (MF14)", 'content = leak_guard.canonical_pixels(im)[1]', 'content = str(im.size)', ["MF14", "MF13_ham"]),
    (MA, "ghi thang khong qua tam (MF10)", "        tmp.write_text(json.dumps(doc, ensure_ascii=False, sort_keys=True), encoding=\"utf-8\")\n", "        path.write_text(json.dumps(doc, ensure_ascii=False, sort_keys=True), encoding=\"utf-8\")\n        tmp.write_text(\"\")\n", ["MF10_loi_giua"]),
    (MA, "bien mat lot qua (MF11)", 'raise ManifestError(f"tep bien mat giua luc quet va luc bam: {f.name}") from e', "raise", ["MF11_tep_bien_mat"]),
    (MA, "bo kiem doi giua chung (MF11)", "if st.st_size != size or st.st_mtime_ns != mtime_ns or len(b) != size:", "if False:", ["MF11_tep_doi", "MF11_cung_co"]),
    (MA, "chi so co, bo mtime (MF11)", "st.st_size != size or st.st_mtime_ns != mtime_ns or", "st.st_size != size or", ["MF11_cung_co"]),
    (MA, "giai ma tu duong dan (MF11)", "with Image.open(io.BytesIO(b)) as im:", "with Image.open(f) as im:", ["MF11_bam_dung_byte"]),
    (MA, "bo expected_sha (MF12)", "if expected_sha is not None and hashlib.sha256(b).hexdigest() != expected_sha:", "if False:", ["MF12_tep_manifest"]),
    (MA, "bo kiem records_sha (MF12)", ' or doc.get("records_sha256") != leak_guard.records_sha(doc["records"])', "", ["MF12_sua_ban_ghi"]),
    (MA, "image_id trung lot", "    if trung:\n", "    if False:\n", ["image_id_trung"]),
    # provenance
    (PV, "bo kiem thieu truong (P1)", "    if miss:\n", "    if False:\n", ["P1_thieu_truong", "P1_khong_co_khoa", "P3_thieu_version"]),
    (PV, "kind la lot (P4)", "    if not isinstance(kind, str) or kind not in REQUIRED:\n        raise ProvenanceError(f\"kind {kind!r} khong biet ({sorted(REQUIRED)})\")\n", "    if not isinstance(kind, str) or kind not in REQUIRED:\n        return prov\n", ["P4_kind_la"]),
    (PV, "licence tu khai qua (P2)", '    _check_licence_form(prov["licence"])\n    return prov', "    return prov", ["P2_licence"]),
    (PV, "chap nhan ma DS tuy y (P2)", "all(isinstance(x, str) and DS_ID.match(x) for x in lic[\"ds\"])", "True", ["P2_licence"]),
    (PV, "bo kiem kind khi load (P5)", 'if kind and prov["kind"] != kind:', "if False:", ["P5"]),
    (PV, "khong so hash tep that (P6, P9, P10)", 'return [] if sha256_file(p) == sha else [f"{ten}: hash khai lech tep that {rel}"]', "return []", ["P6_hash_dung", "P6_tep_that", "P9", "P10"]),
    (PV, "truong hash khong tro tep van qua (P6)", 'else [f"{f}: khai hash ma khong tro tep"]', "else []", ["P6_truong_hash"]),
    (PV, "khong khai cha van qua (P6)", '    if "parents" not in prov:\n', "    if False:\n", ["P6_khong_khai_truong_cha"]),
    (PV, "duong dan thoat vung (P6)", 'if not rel or w.drive or w.root or ".." in w.parts:\n        return None\n    p = (base / rel).resolve()\n    return p if p.is_relative_to(base.resolve()) else None', "return (base / rel).resolve()", ["P6_duong_dan"]),
    (PV, "artefact khong provenance van qua (P7)", '    p = Path(artifact).with_name("provenance.json")\n    if not p.is_file():\n', '    p = Path(artifact).with_name("provenance.json")\n    if False:\n', ["P7_khong_co"]),
    (PV, "tep provenance thieu khong tu choi (P7)", '    if not p.is_file():\n        raise ProvenanceError(f"khong co provenance: {p}")\n', "    if not p.is_file():\n        return {\"status\": LINEAGE_VERIFIED, \"problems\": [], \"deep_lineage\": \"NOT_CHECKED\"}\n", ["P7_khong_co"]),
    (PV, "cha thieu van qua (P8)", 'return [f"{ten}: khong co tep {rel}"]', "return []", ["P8"]),
    (PV, "require_lineage khong chan", 'if kq["status"] != LINEAGE_VERIFIED:', "if False:", ["P6_hash_dung", "P8"]),
    (PV, "read_verified khong so (P11)", 'if hashlib.sha256(b).hexdigest() != sha256:', "if False:", ["P11_cau_hinh"]),
    (PV, "ma DS khong tra (P12)", "    if thieu:\n", "    if False:\n", ["P12_ma_ds", "P12_vao_lineage"]),
    (PV, "dong SRS khong tra (P12)", "    if la:\n", "    if False:\n", ["P12_dong"]),
    (PV, "lineage bo licence (P12)", '        check_licence(prov["licence"])\n', "        pass\n", ["P12_vao_lineage"]),
    (PV, "tuyen bo deep lineage (ranh gioi FID-006)", '"deep_lineage": "NOT_CHECKED"}\n\n\ndef require', '"deep_lineage": "VERIFIED"}\n\n\ndef require', ["lineage_dung_du"]),
    # prep
    (PR, "mask hong khong chan (PR1)", '                raise PrepError(f"mask cap hong / thieu (co {mask_flags or \'khong co mask\'}) — chan anh nay")\n', "                pass\n", ["PR1_mask_hong"]),
    (PR, "flags bi bo qua (PR1)", "if flags or not mask_xyxy:", "if not mask_xyxy:", ["PR1_mask_hong"]),
    (PR, "degraded cho official (PR2)", 'if allow_degraded and purpose != "diagnostic_only":', "if False:", ["PR2_degraded_voi", "PR2_official_la"]),
    (PR, "purpose la lot (PR2)", "    if purpose not in PURPOSES:\n", "    if False:\n", ["PR2_muc_dich"]),
    (PR, "degraded vao cong (PR2)", '"gate_eligible": purpose == "official" and not degraded', '"gate_eligible": True', ["PR2_ket_qua"]),
    (PR, "khong dem rieng (PR2)", '"degraded_diagnostic": sum(p["degraded"] for p in plans)', '"degraded_diagnostic": 0', ["PR2_diagnostic"]),
    (PR, "K5 khong chan (PR3)", "if max(dl, ds) > tol:", "if False:", ["PR3_lech", "PR3_dao"]),
    (PR, "K5 chi canh dai (PR3)", "if max(dl, ds) > tol:", "if dl > tol:", ["PR3_lech"]),
    (PR, "K5 nguong >= (PR3)", "if max(dl, ds) > tol:", "if max(dl, ds) >= tol:", ["PR3_dung_5"]),
    (PR, "K5 sap canh, bo truc (PR3)", "lr, sr = resized_wh[axis], resized_wh[1 - axis]", "lr, sr = max(resized_wh), min(resized_wh)", ["PR3_dao"]),
    (PR, "o -> anh sai ti le (PR4)", "(c - a) * tw / 1000, (d - b) * th / 1000]", "(c - a) * th / 1000, (d - b) * tw / 1000]", ["PR4"]),
    (PR, "anh -> o khong tru goc (PR4)", "return [x - tile[0], y - tile[1], x + w - tile[0], y + h - tile[1]]", "return [x, y, x + w, y + h]", ["PR4"]),
    (PR, "nhan REVIEW (PR5)", 'if st != "PASS":', 'if st == "FAIL":', ["PR5_review_fail"]),
    (PR, "nhan FAIL (PR5)", 'if st != "PASS":', 'if st == "REVIEW":', ["PR5_review_fail"]),
    (PR, "thieu status coi PASS (PR5)", '    if st is None:\n        raise PrepError(f"{image_id}: thieu status = FAIL (FID-003 §3.4)")\n    if st != "PASS":', '    if st not in (None, "PASS"):', ["PR5_thieu_status"]),
    (PR, "nhan manifest khong dan xuat (PR5)", 'if doc["kind"] != "derived":', "if False:", ["PR5_manifest_khong"]),
    (PR, "bo kiem anh nguon (PR6)", 'if leak_guard.sha256_bytes(img_b) != rec.get("source_sha256"):', "if False:", ["PR6_mask_cua"]),
    (PR, "bo kiem tep mask (PR6)", 'if leak_guard.sha256_bytes(mask_b) != rec.get("mask_sha256"):', "if False:", ["PR6_mask_bi_sua"]),
    (PR, "mask khac parent (PR6)", 'if rec.get("mask_source_image_id") != rec.get("parent_image_id"):', "if False:", ["PR6_mask_khac"]),
    (PR, "tep thieu lot OSError (PR5)", '    except OSError as e:\n        raise PrepError(f"{image_id}: khong doc duoc anh / mask = FAIL") from e\n', "    except ZeroDivisionError:\n        raise\n", ["PR5_khong_tim_thay_mask"]),
    (PR, "mask lech co (PR6)", "if im.size != wh:", "if False:", ["PR6_mask_lech"]),
    # run_exp
    (RX, "mkdir cho ton tai (R1, R2, R4)", "run_dir.mkdir(exist_ok=False)", "run_dir.mkdir(exist_ok=True)", ["R2", "R4_vao_lai"]),
    (RX, "chay lai khong can cha (R1)", "        if co:\n", "        if False:\n", ["R1_chay_lai_ma_luot"]),
    (RX, "luot con ghi de RUN_INFO (R1)", "for p in (exp / \"RUN_INFO.json\", exp / f\"RUN_INFO_{run_id}.json\"):\n        try:\n            with open(p, \"x\", encoding=\"utf-8\") as f:", "for p in (exp / \"RUN_INFO.json\",):\n        try:\n            with open(p, \"w\", encoding=\"utf-8\") as f:", ["R1_luot_con"]),
    (RX, "them co bo qua (R1)", 'if head[i] == "--official":', 'if head[i] == "--force":\n            i += 1\n        elif head[i] == "--official":', ["R1_khong_co_co"]),
    (RX, "ghi thang RUN_INFO (R3)", '    tmp = path.with_name(f"{path.name}.tmp{os.getpid()}")\n    tmp.write_text(json.dumps(info, ensure_ascii=False, indent=1), encoding="utf-8")\n    os.replace(tmp, path)\n', '    os.replace\n    path.write_text(json.dumps(info, ensure_ascii=False, indent=1), encoding="utf-8")\n', ["R3_crash_luc"]),
    (RX, "RUNNING tinh COMPLETED (R3)", 'return st if st in ("COMPLETED", "FAILED") else "INCOMPLETE"', 'return "COMPLETED" if st == "RUNNING" else st if st in ("COMPLETED", "FAILED") else "INCOMPLETE"', ["R3_crash_trong", "R3_crash_luc", "R3_exit_0"]),
    (RX, "khong co RUN_INFO coi xong (R3)", '    except (OSError, ValueError, AttributeError):\n        return "INCOMPLETE"', '    except (OSError, ValueError, AttributeError):\n        return "COMPLETED"', ["R3_crash_truoc", "R3_run_info_hong"]),
    (RX, "exit khac 0 van COMPLETED", '"status": "COMPLETED" if rc == 0 else "FAILED"', '"status": "COMPLETED"', ["exit_khac_0"]),
    (RX, "cha khong ton tai van qua (R4)", '    elif not (base / f"run-{parent_run_id}").is_dir():\n', "    elif False:\n", ["R4_cha_khong"]),
    (RX, "khong ghi cha (R4)", '"parent_run_id": parent_run_id, ', '"parent_run_id": None, ', ["R4_luot_moi"]),
    (RX, "official lech khoa van chay (R5)", "    if official and lech:\n", "    if False:\n", ["R5_luot_chinh_thuc"]),
    (RX, "official thieu tep khoa (R5)", "    if official and not lock_file.is_file():\n", "    if False:\n", ["R5_chinh_thuc_thieu"]),
    (RX, "khong ghi phien ban that (R5)", '"packages": versions, ', '"packages": {}, ', ["R5_run_info"]),
    (RX, "ma luot sai dinh dang", "if not RUN_ID.fullmatch(run_id):", "if False:", ["ma_luot_sai"]),
]
sai = 0
try:
    for f, ten, a, b, can in DB:
        if a not in g[f]:
            print("KHONG KHOP MAU", ten)
            sai += 1
            continue
        f.write_text(g[f].replace(a, b, 1), encoding="utf-8", newline="\n")
        out = subprocess.run([sys.executable, "-m", "pytest", str(ROOT / TEST[f]), "-q", "-p", "no:cacheprovider", "--tb=line"], capture_output=True, text=True, encoding="utf-8", errors="replace", cwd=ROOT).stdout
        fails = [x for x in out.splitlines() if x.startswith("FAILED") or x.startswith("ERROR")]
        do = sorted({x.split("::")[-1].split(" ")[0].split("[")[0].replace("test_t005_", "") for x in fails if "::" in x})
        crash = [x for x in fails if re.search(r"(Type|Name|Syntax|Attribute|Index)Error", x)]
        thieu = [c for c in can if not any(c in d for d in do)]
        ok = do and not thieu and not crash
        sai += not ok
        print(("DAT " if ok else "CHUA DAT ") + ten, "| do:", len(do), do[:2], "| thieu:", thieu, "| crash:", [x[:100] for x in crash[:1]], flush=True)
        f.write_text(g[f], encoding="utf-8", newline="\n")
finally:
    for f, t in g.items():
        f.write_text(t, encoding="utf-8", newline="\n")
print("TONG", len(DB), "CHUA DAT", sai)
