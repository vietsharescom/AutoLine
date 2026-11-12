"""Tin #1070–#1074 — CVAT task chấm 1 ĐIỂM / vết deposit trên 113 ảnh đại diện (đã gộp khung trùng, runs/ALN-EXP-065/deposit_khoi.json)
từ thư mục Andy1011/Deposit. Task KHÔNG có box máy. Nhãn: deposit (điểm) · khong_thay_deposit (tag cả ảnh). Ghi dep_cvat.json + danh sách ảnh."""
import importlib.util, json, sys, time
from pathlib import Path
ROOT = Path(r"D:\AutoLine"); HERE = Path(__file__).parent
sys.path.insert(0, str(ROOT / "src")); sys.path.insert(0, str(ROOT / "scripts"))
st = HERE / "dep_cvat.json"
if st.exists():
    raise SystemExit(f"đã có task: {st.read_text(encoding='utf-8')}")
V = json.loads((ROOT / "runs/ALN-EXP-065/deposit_khoi.json").read_text(encoding="utf-8"))["vet"]
kho = {p.name: p for p in (ROOT / "Andy1011").rglob("*.jpg")} | {p.name: p for p in (ROOT / "Andy1011").rglob("*.png")}
ds, thieu = [], []
for v in sorted(V, key=lambda v: (v["video"], v["anh"])):
    ten = Path(v["anh"]).name
    p = kho.get(ten) or (ROOT / "data/raw/linevue" / v["anh"])
    (ds if p.exists() else thieu).append({"su_kien": v["su_kien"], "video": v["video"], "so_frame": v["so_frame"], "de_danh": v["de_danh"], "path": str(p)})
print("ảnh:", len(ds), "| thiếu:", len(thieu), thieu[:3])
(HERE / "dep_cvat_anh.json").write_text(json.dumps(ds, ensure_ascii=False, indent=1), encoding="utf-8")
sp = importlib.util.spec_from_file_location("stage1_lo", ROOT / "scripts" / "stage1_lo.py")
L = importlib.util.module_from_spec(sp); sp.loader.exec_module(L)
with L._client() as cl:
    p = cl.projects.create({"name": "ALN-DEPOSIT-DIEM - Andy cham 1 diem / vet deposit (Andy1011, 113 anh dai dien)",
                            "labels": [{"name": "deposit", "type": "points", "color": "#ff0000"},
                                       {"name": "khong_thay_deposit", "type": "tag", "color": "#808080"}]})
    t = cl.tasks.create_from_data(spec={"name": "Deposit - click 1 diem giua moi mang deposit; khong thay thi gan tag khong_thay_deposit", "project_id": p.id},
                                  resources=[d["path"] for d in ds], data_params={"image_quality": 100, "sorting_method": "predefined"})
    jobs = [j.id for j in t.get_jobs()]
    host = cl.api_client.configuration.host.rstrip("/")
    o = {"project_id": p.id, "task_id": t.id, "jobs": jobs, "so_anh": len(ds), "tao_luc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
         "url": f"{host}/tasks/{t.id}/jobs/{jobs[0]}"}
    st.write_text(json.dumps(o, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(o, ensure_ascii=False))
