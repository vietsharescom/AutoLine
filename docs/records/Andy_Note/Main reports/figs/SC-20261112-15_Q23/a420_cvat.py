"""Tin #1025 — đưa 420andy.jpg vào CVAT local để Andy vẽ đáp án. Task TRỐNG (không box máy) để đáp án không bị kéo theo máy.
Nhãn = bộ nhãn Stage 1 (stage1_lo: S.labels_stage1(lớp taxonomy)). Ghi project / task / job vào a420_cvat.json."""
import importlib.util, json, sys, time
from pathlib import Path
ROOT = Path(r"D:\AutoLine"); HERE = Path(__file__).parent
sys.path.insert(0, str(ROOT / "src")); sys.path.insert(0, str(ROOT / "scripts"))
sp = importlib.util.spec_from_file_location("stage1_lo", ROOT / "scripts" / "stage1_lo.py")
L = importlib.util.module_from_spec(sp); sp.loader.exec_module(L)
ANH = r"D:\Auto_Lable_temp\Test\420andy.jpg"
st = HERE / "a420_cvat.json"
if st.exists():
    raise SystemExit(f"đã có task: {st.read_text(encoding='utf-8')}")
tax = L.C.load()
with L._client() as cl:
    p = cl.projects.create({"name": "ALN-TIN1025 420andy - dap an Andy (anh LineVue inspection_19 000420)",
                            "labels": L.S.labels_stage1(L._lop(tax))})
    t = cl.tasks.create_from_data(spec={"name": "ALN-TIN1025 420andy.jpg - Andy ve dap an (khong co box may)", "project_id": p.id},
                                  resources=[ANH], data_params={"image_quality": 100})
    jobs = [j.id for j in t.get_jobs()]
    host = cl.api_client.configuration.host.rstrip("/")
    o = {"project_id": p.id, "task_id": t.id, "jobs": jobs, "tao_luc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
         "url": f"{host}/tasks/{t.id}/jobs/{jobs[0]}"}
    st.write_text(json.dumps(o, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(o, ensure_ascii=False))
