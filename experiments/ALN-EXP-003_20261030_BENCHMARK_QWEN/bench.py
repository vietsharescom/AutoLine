"""ALN-EXP-003 — do toc do + VRAM Qwen (README v1.0 APPROVED, QD 39). Khong luu cau tra loi. Moi dieu kien mot tien trinh rieng.
Thu kho: --limit 3 --chi 2b_fp16_1016064 (ghi runs/ALN-EXP-003/dry/). Chinh thuc: ghi results/."""
import argparse
import csv
import json
import random
import statistics as st
import subprocess
import sys
import threading
import time
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def chon_anh(cfg):
    rng = random.Random(cfg["seed"])
    hy = sorted(str(p.relative_to(ROOT)) for p in (ROOT / cfg["data"]["hydro"]).rglob("*.png"))
    lv = sorted(str(p.relative_to(ROOT)) for p in (ROOT / cfg["data"]["linevue"]).rglob("*") if p.suffix.lower() in (".jpg", ".jpeg", ".png"))
    lv = [p for p in lv if not any(v in p for v in cfg["loai_video"])]
    n = cfg["so_anh_moi_nguon"]
    return [("hydro", p) for p in rng.sample(hy, n)] + [("linevue", p) for p in rng.sample(lv, n)]


def smi():
    r = subprocess.run(["nvidia-smi", "--query-gpu=memory.used,memory.free,temperature.gpu,clocks.gr,power.draw,utilization.gpu", "--format=csv,noheader,nounits"], capture_output=True, text=True).stdout.strip()
    return [float(x) if x.replace(".", "").isdigit() else None for x in r.split(", ")]


class May(threading.Thread):
    def __init__(self, gio):
        super().__init__(daemon=True)
        self.gio, self.dung, self.s = gio, False, []

    def run(self):
        while not self.dung:
            self.s.append(smi())
            time.sleep(self.gio)


def is_oom(e):
    return "out of memory" in str(e).lower() or type(e).__name__ == "OutOfMemoryError"


def mot_dieu_kien(cfg, key, dry_limit, out):
    import torch
    from PIL import Image
    from transformers import AutoModelForImageTextToText, AutoProcessor, BitsAndBytesConfig, StoppingCriteria, StoppingCriteriaList
    m = next(x for x in cfg["models"] if key.startswith(x["key"]))
    mp = int(key.rsplit("_", 1)[1])
    anh = chon_anh(cfg)
    if dry_limit:
        anh = anh[:dry_limit] + anh[-dry_limit:]
    kq = {"key": key, "model": m["key"], "max_pixels": mp, "quant": m["quant"], "torch": torch.__version__, "truoc": smi()}
    may = May(cfg["lay_mau_smi_giay"])
    may.start()
    rows, stage, status = [], "load", None
    t0 = time.time()
    try:
        kw = {"device_map": {"": 0}, "dtype": torch.float16}
        if m["quant"] == "nf4_4bit":
            kw["quantization_config"] = BitsAndBytesConfig(load_in_4bit=True, bnb_4bit_quant_type="nf4", bnb_4bit_compute_dtype=torch.float16)
        model = AutoModelForImageTextToText.from_pretrained(str(ROOT / m["path"]), local_files_only=True, **kw).eval()
        proc = AutoProcessor.from_pretrained(str(ROOT / m["path"]), local_files_only=True)
        proc.image_processor.size = {"shortest_edge": proc.image_processor.size.get("shortest_edge", 65536), "longest_edge": mp}
        kq["nap_giay"] = round(time.time() - t0, 1)
        kq["sau_nap"] = {"allocated_mib": round(torch.cuda.memory_allocated() / 2**20), "tham_so": sum(p.numel() for p in model.parameters())}
        torch.cuda.reset_peak_memory_stats()
        ps = proc.image_processor.patch_size

        class Moc(StoppingCriteria):
            def __init__(self):
                self.t = None

            def __call__(self, ids, scores, **k):
                torch.cuda.synchronize()
                if self.t is None:
                    self.t = time.time()
                return torch.zeros(ids.shape[0], dtype=torch.bool, device=ids.device)

        day = anh[:cfg["warmup"]] + anh
        for i, (nguon, p) in enumerate(day):
            if time.time() - t0 > cfg["tran_giay_moi_dieu_kien"]:
                status = "TIMEOUT"
                break
            img = Image.open(ROOT / p).convert("RGB")
            stage = "preprocess"
            t1 = time.time()
            msgs = [{"role": "user", "content": [{"type": "image", "image": img}, {"type": "text", "text": cfg["prompt"]}]}]
            inp = proc.apply_chat_template(msgs, add_generation_prompt=True, tokenize=True, return_dict=True, return_tensors="pt").to(model.device)
            _, gh, gw = (int(x) for x in inp["image_grid_thw"][0])
            moc = Moc()
            stage = "prefill"
            torch.cuda.synchronize()
            t2 = time.time()
            with torch.inference_mode():
                ra = model.generate(**inp, do_sample=False, max_new_tokens=cfg["max_new_tokens"], stopping_criteria=StoppingCriteriaList([moc]))
            torch.cuda.synchronize()
            t3 = time.time()
            n_vao, n_ra = inp["input_ids"].shape[1], ra.shape[1] - inp["input_ids"].shape[1]
            txt = proc.decode(ra[0][n_vao:], skip_special_tokens=True).strip().removeprefix("```json").removesuffix("```").strip()
            try:
                ok = "regions" in json.loads(txt)
            except ValueError:
                ok = False
            del txt
            rows.append({"i": i, "warmup": i < cfg["warmup"], "nguon": nguon, "goc_wh": list(img.size), "sau_proc_wh": [gw * ps, gh * ps], "giay": round(t3 - t1, 3), "preprocess": round(t2 - t1, 3),
                         "toi_token_dau": round((moc.t or t3) - t2, 3), "token_vao": n_vao, "token_ra": n_ra, "ket_thuc": "length" if n_ra >= cfg["max_new_tokens"] else "eos", "parse": ok,
                         "token_giay": round((n_ra - 1) / max(1e-6, t3 - (moc.t or t2)), 2)})
            with open(out / f"{key}.jsonl", "a", encoding="utf-8") as fp:
                fp.write(json.dumps(rows[-1]) + "\n")
            del inp, ra
            stage = "generate_xong"
        status = status or "XONG"
    except Exception as e:
        kq["loi"] = f"{type(e).__name__}: {str(e)[:300]}"
        status = ("OOM_" + stage) if is_oom(e) else "INVALID_RUN"
    may.dung = True
    may.join(2)
    kq["do"] = rows
    s = [x for x in may.s if len(x) == 6 and x[0] is not None]
    kq["smi"] = {"used_dinh": max((x[0] for x in s), default=None), "free_thap_nhat": min((x[1] for x in s), default=None), "nhiet_dinh": max((x[2] or 0 for x in s), default=None), "xung_tv": st.median([x[3] for x in s if x[3]] or [0]), "mau": len(s)}
    if torch.cuda.is_available():
        kq["torch_dinh"] = {"allocated_mib": round(torch.cuda.max_memory_allocated() / 2**20), "reserved_mib": round(torch.cuda.max_memory_reserved() / 2**20)}
    do = [r for r in rows if not r["warmup"]]
    can = len(anh)
    if status == "XONG" and len(do) == can:
        status = "RUNNABLE" if (kq["smi"]["free_thap_nhat"] or 0) >= cfg["free_rui_ro_mib"] else "RUNNABLE_WITH_RISK"
    kq["trang_thai"] = status
    kq["anh_xong"] = len(do)
    for n in ("hydro", "linevue"):
        g = sorted(r["giay"] for r in do if r["nguon"] == n)
        if g:
            kq[n] = {"n": len(g), "p50": round(st.median(g), 3), "p95_mo_ta": g[min(len(g) - 1, int(.95 * len(g)))], "token_ra_tv": st.median(r["token_ra"] for r in do if r["nguon"] == n), "cat_length": sum(r["ket_thuc"] == "length" for r in do if r["nguon"] == n), "parse_ok": sum(r["parse"] for r in do if r["nguon"] == n), "sau_proc": collections_mode([tuple(r["sau_proc_wh"]) for r in do if r["nguon"] == n])}
    (out / f"{key}.json").write_text(json.dumps({k: v for k, v in kq.items() if k != "do"}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({k: kq.get(k) for k in ("key", "trang_thai", "nap_giay", "torch_dinh", "smi", "hydro", "linevue", "loi")}, ensure_ascii=False), flush=True)



def collections_mode(x):
    return list(max(set(x), key=x.count))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default=str(HERE / "config.yaml"))
    ap.add_argument("--limit", type=int)
    ap.add_argument("--chi")
    ap.add_argument("--mot")
    A = ap.parse_args()
    cfg = yaml.safe_load(open(A.config, encoding="utf-8"))
    out = ROOT / "runs/ALN-EXP-003/dry" if A.limit else HERE / "results"
    out.mkdir(parents=True, exist_ok=True)
    if A.mot:
        mot_dieu_kien(cfg, A.mot, A.limit, out)
        return
    keys = [f"{m['key']}_{p}" for m in cfg["models"] for p in cfg["max_pixels"]]
    if A.chi:
        keys = [A.chi]
    (out / "anh.json").write_text(json.dumps(chon_anh(cfg), ensure_ascii=False, indent=0), encoding="utf-8")
    for k in keys:
        c = [sys.executable, str(Path(__file__).resolve()), "--config", A.config, "--mot", k] + (["--limit", str(A.limit)] if A.limit else [])
        try:
            r = subprocess.run(c, timeout=cfg["tran_giay_moi_dieu_kien"] + 300)
            print(k, "ma", r.returncode, flush=True)
        except subprocess.TimeoutExpired:
            (out / f"{k}.json").write_text(json.dumps({"key": k, "trang_thai": "TIMEOUT"}), encoding="utf-8")
        time.sleep(3)
    rows = [json.loads(p.read_text(encoding="utf-8")) for p in sorted(out.glob("*_*.json")) if p.name != "anh.json"]
    with open(out / "tong_hop.csv", "w", encoding="utf-8", newline="") as fp:
        cw = csv.writer(fp)
        cw.writerow(["key", "trang_thai", "anh_xong", "nap_giay", "alloc_mib", "reserved_mib", "smi_used", "smi_free_min", "nhiet", "hy_p50", "hy_p95", "lv_p50", "lv_p95", "cat_length", "parse_ok"])
        for r in rows:
            h, l, t, s = r.get("hydro", {}), r.get("linevue", {}), r.get("torch_dinh", {}), r.get("smi", {})
            cw.writerow([r["key"], r.get("trang_thai"), r.get("anh_xong"), r.get("nap_giay"), t.get("allocated_mib"), t.get("reserved_mib"), s.get("used_dinh"), s.get("free_thap_nhat"), s.get("nhiet_dinh"), h.get("p50"), h.get("p95_mo_ta"), l.get("p50"), l.get("p95_mo_ta"), h.get("cat_length", 0) + l.get("cat_length", 0), h.get("parse_ok", 0) + l.get("parse_ok", 0)])
    print((out / "tong_hop.csv").read_text(encoding="utf-8"))


if __name__ == "__main__":
    main()
