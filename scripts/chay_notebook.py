"""Chạy mọi ô code của một notebook bằng kernel Python thật (jupyter_client + ipykernel) và LƯU kết quả (bảng, hình, HTML)
vào chính tệp .ipynb — Andy mở ra thấy ngay biểu đồ dưới từng ô (Andy Tin #2531). Ô lỗi → in lỗi, dừng, exit 1.
    python scripts/chay_notebook.py notebooks/chi_tieu_xuoc.ipynb [--hinh <thư mục>]   (--hinh: lưu thêm từng hình PNG để kiểm)
"""
import argparse
import base64
import json
import os
import sys
from pathlib import Path

from jupyter_client.manager import start_new_kernel


def chay(nb_path: Path, hinh: Path | None = None, timeout: int = 600) -> int:
    nb = json.loads(nb_path.read_text(encoding="utf-8"))
    km, kc = start_new_kernel(kernel_name="python3", cwd=str(nb_path.parent))
    loi = 0
    try:
        kc.execute("%matplotlib inline", store_history=False)
        kc.get_shell_msg(timeout=60)
        n_hinh = 0
        for i, c in enumerate(nb["cells"]):
            if c["cell_type"] != "code":
                continue
            msg_id = kc.execute("".join(c["source"]))
            outs = []
            while True:
                m = kc.get_iopub_msg(timeout=timeout)
                if m["parent_header"].get("msg_id") != msg_id:
                    continue
                t, ct = m["msg_type"], m["content"]
                if t == "stream":
                    outs.append({"output_type": "stream", "name": ct["name"], "text": ct["text"]})
                elif t in ("display_data", "execute_result"):
                    o = {"output_type": t, "data": ct["data"], "metadata": ct.get("metadata", {})}
                    if t == "execute_result":
                        o["execution_count"] = ct["execution_count"]
                    outs.append(o)
                    if hinh and "image/png" in ct["data"]:
                        n_hinh += 1
                        (hinh / f"o{i}_{n_hinh}.png").write_bytes(base64.b64decode(ct["data"]["image/png"]))
                elif t == "error":
                    outs.append({"output_type": "error", "ename": ct["ename"], "evalue": ct["evalue"], "traceback": ct["traceback"]})
                    print(f"[LỖI] ô {i}: {ct['ename']}: {ct['evalue']}")
                    loi = 1
                elif t == "status" and ct["execution_state"] == "idle":
                    break
            c["outputs"], c["execution_count"] = outs, i
            if loi:
                break
    finally:
        kc.stop_channels()
        km.shutdown_kernel(now=True)
    nb_path.write_text(json.dumps(nb, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{nb_path}: {'LỖI' if loi else 'chạy đủ'} · đã lưu kết quả vào notebook")
    mo_vscode(nb_path)
    return loi


def mo_vscode(p: Path) -> None:
    """Andy Tin #2614 "chưa thấy gì": notebook ghi bằng script không qua hook mo_notebook (chỉ bắt Write / Edit) → tự mở ở
    đây. Tab đang mở bản cũ: VS Code chỉ nạp lại khi tab không có thay đổi chưa lưu (nếu có → Andy chạy 'Revert File')."""
    import shutil
    import subprocess
    code = shutil.which("code") or shutil.which("code.cmd")
    if code and not os.environ.get("ALN_KHONG_MO_NB"):
        subprocess.Popen([code, "-r", str(p)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("notebook")
    ap.add_argument("--hinh")
    a = ap.parse_args()
    h = Path(a.hinh) if a.hinh else None
    if h:
        h.mkdir(parents=True, exist_ok=True)
    sys.exit(chay(Path(a.notebook).resolve(), h))
