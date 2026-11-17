"""ALN-EXP-019 E1 — GPT tìm vùng trên dải cáp ×1 / ×2 (README v1.0 APPROVED, QĐ 95).

    python scripts/run_exp.py ALN-EXP-019 -- python experiments/ALN-EXP-019_20261102_E1_GPT_TIM_VUNG/e1.py --buoc dai_cap
Bước: dai_cap (GPU, 25 dải LV + ảnh ghép → Andy xem) · thu_kho · lv · hy · cham — chạy theo thứ tự README §3.4.
"""
import argparse
import hashlib
import json
import sys
import time
from pathlib import Path

import numpy as np
import yaml

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
CFG = yaml.safe_load((HERE / "config.yaml").read_text(encoding="utf-8"))
RUNS = ROOT / "runs" / CFG["exp"]


def sha_file(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def kiem_khoa():
    """Mọi tệp khoá trong config phải khớp sha — lệch → dừng (README §2.7)."""
    lv = CFG["lv"]
    for tep, sha in ((HERE / CFG["prompt"]["tep"], CFG["prompt"]["sha256"]), (ROOT / lv["danh_sach"], lv["danh_sach_sha256"]),
                     (ROOT / lv["tham_chieu"], lv["tham_chieu_sha256"]), (ROOT / lv["defect_id"], lv["defect_id_sha256"])):
        if sha_file(tep) != sha:
            raise SystemExit(f"DỪNG: {tep.name} lệch sha khoá")


def nap_lv():
    lv = CFG["lv"]
    ds = json.loads((ROOT / lv["danh_sach"]).read_text(encoding="utf-8"))["anh"]
    ref = json.loads((ROOT / lv["tham_chieu"]).read_text(encoding="utf-8"))["anh"]
    if len(ds) != lv["so_anh"] or sum(len(v["box"]) for v in ref.values()) != lv["so_box"] \
            or sum(len(v["bat_dinh"]) for v in ref.values()) != lv["so_bat_dinh"]:
        raise SystemExit("DỪNG: số ảnh / box / bat_dinh lệch README")
    # QĐ 370 (Andy Tin #2110): riêng lô Gold TG (`cho_phep_gold_tg`, đặt bởi stage1_lo khi danh sách lô có vai_tro GOLD_TG)
    # được chạy SUY LUẬN nháp B trên `_14` để người verify thành Gold — `_09` vẫn chặn; lô khác vẫn chặn cả hai.
    tg = lv.get("cho_phep_gold_tg") is True
    if any("_09" in a["video"] or ("_14" in a["video"] and not tg) for a in ds):
        raise SystemExit("DỪNG: ảnh video niêm phong trong danh sách")
    for a in ds:
        if sha_file(ROOT / lv["anh"] / a["path"]) != a["sha256"]:
            raise SystemExit(f"DỪNG: ảnh {a['ma']} lệch sha danh sách")
    return ds, ref


# ---------------------------------------------------------------- bước dai_cap
def buoc_dai_cap():
    from PIL import Image

    from autoline import dai_cap as dc
    kiem_khoa()
    ds, ref = nap_lv()
    c = CFG["dai_cap"]
    out = RUNS / "dai_cap"
    (out / "mask").mkdir(parents=True, exist_ok=True)
    fq = out / "qwen.json"
    qwen = json.loads(fq.read_text(encoding="utf-8")) if fq.exists() else {}
    todo = [a for a in ds if a["ma"] not in qwen]
    if todo:
        q = dc.Qwen(ROOT / c["qwen_dir"], c["qwen_max_pixels"], c["qwen_max_new_tokens"])
        try:
            for a in todo:
                img = Image.open(ROOT / CFG["lv"]["anh"] / a["path"]).convert("RGB")
                rec = q.ask(img)
                dets = dc.parse_rel1000(rec["raw"], *img.size)
                b = dc.box_cap(dets or [])
                qwen[a["ma"]] = {"raw": rec["raw"][:300], "sec": rec["sec"], "box_xywh": None if b is None else [round(v, 1) for v in b]}
                print(f"  Qwen {a['ma']} {rec['sec']}s → {qwen[a['ma']]['box_xywh']}", flush=True)
                fq.write_text(json.dumps(qwen, ensure_ascii=False, indent=1), encoding="utf-8")
        finally:
            q.close()
    s = dc.Sam3Box(ROOT / c["sam3_dir"])
    rows = []
    try:
        for a in ds:
            img = Image.open(ROOT / CFG["lv"]["anh"] / a["path"]).convert("RGB")
            W, H = img.size
            row = {"ma": a["ma"], "video": a["video"], "anh_sha256": a["sha256"], "qwen_box_xywh": qwen[a["ma"]]["box_xywh"], "co": []}
            b = row["qwen_box_xywh"]
            if b is None:
                row["co"] = ["no_box"]
                rows.append(row)
                continue
            m, iou = s.segment(img, [b[0], b[1], b[0] + b[2], b[1] + b[3]])
            mg = dc.gian(m, c["gian_px"])
            frac = float(mg.mean())
            crop = dc.khung_cat(mg, c["le_px"])
            row.update(sam3_iou=round(iou, 4), mask_frac=round(frac, 5), crop_xyxy=crop, co=dc.co_chat_luong(frac, iou, c))
            if crop is None:
                row["co"].append("empty_mask")
            else:
                Image.fromarray((mg * 255).astype(np.uint8), "L").save(out / "mask" / f"{a['ma']}.png")
                row["mask_sha256"] = sha_file(out / "mask" / f"{a['ma']}.png")
                boxes = [x["bbox"] for x in ref[a["ma"]]["box"]] + [x["bbox"] for x in ref[a["ma"]]["bat_dinh"]]
                row["crop_edge_risk"] = dc.crop_edge_risk(mg, crop, boxes)
                row["crop_wh"] = [crop[2] - crop[0], crop[3] - crop[1]]
            rows.append(row)
            print(f"  SAM 3 {a['ma']} iou {row['sam3_iou']} mask {frac:.3f} crop {crop} co {row['co']}", flush=True)
        vram = s.vram_mb()
    finally:
        s.close()
    kq = {"cau_hinh": c, "vram_dinh_mb": vram, "anh": rows, "ngay_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
    (out / "dai_cap.json").write_text(json.dumps(kq, ensure_ascii=False, indent=1), encoding="utf-8")
    anh_ghep(ds, ref, rows, out / "kiem_25_dai_cap.png")
    n_co = sum(bool(r["co"]) for r in rows)
    n_cat = sum(bool(r.get("crop_edge_risk", {}).get("box_bi_cat")) for r in rows)
    n_cham = sum(bool(r.get("crop_edge_risk", {}).get("mask_cham_bien")) for r in rows)
    print(f"xong 25 dải · ảnh có cờ {n_co} · ảnh có box bị cắt {n_cat} · mask chạm biên crop {n_cham} · VRAM {vram} MB", flush=True)


def anh_ghep(ds, ref, rows, path):
    """Ảnh ghép cho Andy (README §3.2): ảnh gốc · viền mask (xanh lá) · khung cắt (vàng) · box Andy (đỏ = bị crop cắt, trắng = trong crop)."""
    import cv2
    from PIL import Image, ImageDraw, ImageFont
    try:
        font = ImageFont.truetype("C:/Windows/Fonts/segoeui.ttf", 22)
    except OSError:
        font = ImageFont.load_default(size=22)
    tw, th, cot = 640, 360, 5
    by = {r["ma"]: r for r in rows}
    hang = (len(ds) + cot - 1) // cot
    G = Image.new("RGB", (cot * tw, hang * (th + 34)), "white")
    for k, a in enumerate(ds):
        r = by[a["ma"]]
        im = Image.open(ROOT / CFG["lv"]["anh"] / a["path"]).convert("RGB")
        d = ImageDraw.Draw(im)
        mp = RUNS / "dai_cap" / "mask" / f"{a['ma']}.png"
        if mp.exists():
            m = np.asarray(Image.open(mp)) > 0
            cs, _ = cv2.findContours(m.astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
            for cc in cs:
                d.line([tuple(p[0]) for p in cc] + [tuple(cc[0][0])], fill=(0, 230, 90), width=4)
        cat = set(r.get("crop_edge_risk", {}).get("box_bi_cat", []))
        hop = ref[a["ma"]]["box"] + ref[a["ma"]]["bat_dinh"]
        for i, b in enumerate(hop):                                  # box xoay vẽ đúng 4 đỉnh (CA-024)
            mau = (255, 40, 40) if i in cat else (0, 200, 255) if b.get("obb") else (255, 255, 255)
            if b.get("obb"):
                d.polygon([tuple(p) for p in b["obb"]], outline=mau, width=4)
            else:
                x, y, w, h = b["bbox"]
                d.rectangle([x, y, x + w, y + h], outline=mau, width=4)
        if r.get("crop_xyxy"):
            d.rectangle(r["crop_xyxy"], outline=(255, 215, 0), width=6)
        x0, y0 = (k % cot) * tw, (k // cot) * (th + 34)
        G.paste(im.resize((tw, th), Image.LANCZOS), (x0, y0 + 34))
        nhan = f"{a['ma']} · iou {r.get('sam3_iou')} · rộng {r.get('crop_wh', ['?'])[0]} px" + (f" · {','.join(r['co'])}" if r["co"] else "") \
            + (f" · CẮT {len(cat)} box" if cat else "")
        ImageDraw.Draw(G).text((x0 + 6, y0 + 4), nhan, fill=(200, 0, 0) if (r["co"] or cat) else "black", font=font)
    G.save(path)
    print("ảnh ghép:", path, flush=True)


# ---------------------------------------------------------------- crop + gọi GPT (README §3.1–§3.3)
SCHEMA = {"type": "object", "additionalProperties": False, "required": ["boxes"],
          "properties": {"boxes": {"type": "array", "items": {"type": "object", "additionalProperties": False, "required": ["bbox_2d"],
                                                              "properties": {"bbox_2d": {"type": "array", "items": {"type": "integer"}}}}}}}


def _mod(ten, tep):
    import importlib.util
    sp = importlib.util.spec_from_file_location(ten, tep)
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


def anh_gui(arr_rgb, crop, zoom):
    """Cắt dải (crop_xyxy) trên ảnh gốc RGB → phóng `zoom` LANCZOS → (JPEG bytes, W_gửi, H_gửi)."""
    import io

    from PIL import Image
    x1, y1, x2, y2 = crop
    im = Image.fromarray(np.ascontiguousarray(arr_rgb[y1:y2, x1:x2]))
    if zoom != 1:
        im = im.resize((im.width * zoom, im.height * zoom), Image.LANCZOS)
    b = io.BytesIO()
    im.save(b, "JPEG", quality=CFG["api"]["jpeg_q"])
    return b.getvalue(), im.width, im.height


def quy_ve_goc(rel, crop, wg, hg, zoom):
    """[x1, y1, x2, y2] thang 0–1000 trên ảnh gửi → xywh pixel ảnh gốc (README §2.2 Toạ độ). Hỏng → None."""
    if not (isinstance(rel, list) and len(rel) == 4 and all(isinstance(v, (int, float)) for v in rel)):
        return None
    a, b, c, d = rel
    if not (0 <= a < c <= 1000 and 0 <= b < d <= 1000):
        return None
    sx, sy = wg / 1000 / zoom, hg / 1000 / zoom
    return (crop[0] + a * sx, crop[1] + b * sy, (c - a) * sx, (d - b) * sy)


class Goi:
    """Một client GPT dùng chung + trần chi phí + ghi jsonl từng dòng (chạy lại bỏ khoá đã có, không lỗi)."""

    def __init__(self, tep_jsonl, prompt_tep=None, prompt_sha=None):
        from openai import OpenAI

        from autoline import leak_guard
        self.lg = leak_guard
        n1 = _mod("n1", next((ROOT / "experiments").glob("ALN-EXP-017_*/n1.py")))
        khoa = n1.doc_khoa(Path(CFG["api"]["env_file"]).read_text(encoding="utf-8"), CFG["api"]["key_label"])
        self.client = OpenAI(api_key=khoa)
        del khoa
        tep = HERE / (prompt_tep or CFG["prompt"]["tep"])
        self.prompt_sha = prompt_sha or CFG["prompt"]["sha256"]
        if sha_file(tep) != self.prompt_sha:
            raise SystemExit(f"DỪNG: {tep.name} lệch sha khoá")
        user = tep.read_text(encoding="utf-8")
        self.tpl = {"system": "", "user": user, "sha256": leak_guard.sha256_bytes(("\n" + user).encode("utf-8"))}
        self.f = tep_jsonl
        self.f.parent.mkdir(parents=True, exist_ok=True)
        self.ban = {}
        if self.f.exists():
            for x in self.f.read_text(encoding="utf-8").splitlines():
                if x.strip():
                    r = json.loads(x)
                    if r["key"] not in self.ban or not r.get("error"):
                        self.ban[r["key"]] = r
        self.tong = self._tong_tat_ca()

    def _tong_tat_ca(self):
        v = r = 0
        for f in RUNS.glob("goi_*.jsonl"):
            for x in f.read_text(encoding="utf-8").splitlines():
                if x.strip():
                    o = json.loads(x)
                    v += o.get("tok_vao", 0)
                    r += o.get("tok_ra", 0)
        return {"vao": v, "ra": r}

    def usd(self):
        c = CFG["chi_phi"]
        return self.tong["vao"] / 1e6 * c["usd_moi_trieu_token_vao"] + self.tong["ra"] / 1e6 * c["usd_moi_trieu_token_ra"]

    def mot(self, key, jpeg, meta):
        import base64

        from PIL import Image
        import io
        if key in self.ban and not self.ban[key].get("error"):
            return self.ban[key]
        if self.usd() > CFG["chi_phi"]["tran_usd"]:
            raise SystemExit(f"DỪNG: vượt trần {CFG['chi_phi']['tran_usd']} USD (đã {self.usd():.3f}) — hỏi Andy")
        _, csha = self.lg.canonical_pixels(Image.open(io.BytesIO(jpeg)))
        req = self.lg.build_request(self.tpl, self.lg.opaque_image_id(csha), jpeg, {"model": CFG["api"]["model"]})
        self.lg.preflight("vlm_call", request=req)
        a = CFG["api"]
        kw = {"model": a["model"], "max_completion_tokens": a["max_completion_tokens"],
              "messages": [{"role": "user", "content": [
                  {"type": "text", "text": req["user"]},
                  {"type": "image_url", "image_url": {"url": "data:image/jpeg;base64," + base64.b64encode(jpeg).decode(), "detail": a["image_detail"]}}]}],
              "response_format": {"type": "json_schema", "json_schema": {"name": "tim_vung", "schema": SCHEMA, "strict": True}}}
        rec = {"key": key, **meta, "opaque_image_id": req["opaque_image_id"], "anh_gui_sha256": hashlib.sha256(jpeg).hexdigest(),
               "anh_gui_byte": len(jpeg), "prompt_sha256": self.prompt_sha, "utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
               "tok_vao": 0, "tok_ra": 0}
        for lan in range(a["goi_lai_khi_loi_mang"]):
            try:
                for thu in range(2):                                  # sai schema → gọi lại 1 lần
                    t0 = time.time()
                    r = self.client.chat.completions.create(**kw)
                    rec["tok_vao"] += r.usage.prompt_tokens
                    rec["tok_ra"] += r.usage.completion_tokens
                    rec.update(model_tra=r.model, request_id=getattr(r, "_request_id", None) or r.id, s=round(time.time() - t0, 2),
                               raw=r.choices[0].message.content, lan_goi=thu + 1)
                    try:
                        o = json.loads(rec["raw"])
                        ok = isinstance(o, dict) and isinstance(o.get("boxes"), list)
                    except (TypeError, ValueError):
                        ok = False
                    if ok:
                        rec["parsed"] = o
                        rec.pop("error", None)
                        break
                    rec["error"] = "ngoai_schema_2_lan"
                break
            except Exception as e:  # mạng → thử lại; khoá / tiền / model → dừng hẳn
                msg = f"{type(e).__name__}: {str(e)[:300]}"
                rec["error"] = msg
                if any(s in msg for s in ("insufficient_quota", "invalid_api_key", "model_not_found", "does not exist")):
                    self._ghi(rec)
                    raise SystemExit("DỪNG: lỗi khoá / hạn mức / model — xem dòng cuối " + self.f.name)
                time.sleep(5 * (lan + 1))
        if rec.get("model_tra") and rec["model_tra"] != a["model"]:
            self._ghi(rec)
            raise SystemExit(f"DỪNG: model trả về {rec['model_tra']} ≠ {a['model']} — hỏi Andy (A1)")
        self._ghi(rec)
        return rec

    def _ghi(self, rec):
        self.tong["vao"] += rec.get("tok_vao", 0)
        self.tong["ra"] += rec.get("tok_ra", 0)
        with self.f.open("a", encoding="utf-8") as fh:
            fh.write(json.dumps(rec, ensure_ascii=False) + "\n")
        self.ban[rec["key"]] = rec


def chay_song_song(goi, viec):
    """viec = [(key, ham_tao_jpeg_va_meta)] → gọi `luong` luồng; ghi tuần tự trong Goi._ghi (khoá)."""
    import threading
    from concurrent.futures import ThreadPoolExecutor
    khoa = threading.Lock()
    goc = goi._ghi

    def ghi_an_toan(rec):
        with khoa:
            goc(rec)
    goi._ghi = ghi_an_toan
    con = [(k, f) for k, f in viec if not (k in goi.ban and not goi.ban[k].get("error"))]
    print(f"gọi GPT: {len(viec) - len(con)} lượt đã có, còn {len(con)} · đã dùng {goi.usd():.3f} USD", flush=True)

    def mot(v):
        k, f = v
        jpeg, meta = f()
        return goi.mot(k, jpeg, meta)
    with ThreadPoolExecutor(CFG["api"]["luong"]) as ex:
        list(ex.map(mot, con))
    print(f"xong · tổng {goi.usd():.3f} USD (giá V2 chưa xác nhận)", flush=True)


# ---------------------------------------------------------------- Hydro: khung + dải
def nap_hy():
    x16 = _mod("x16", ROOT / "experiments/ALN-EXP-016_20261101_HYDRO_DATA_CHUAN_LOP/do.py")
    n1 = _mod("n1", next((ROOT / "experiments").glob("ALN-EXP-017_*/n1.py")))
    D = x16.nap({"du_lieu": CFG["hydro"]["du_lieu"]})
    units = [json.loads(x) for x in (ROOT / CFG["hydro"]["don_vi"]).read_text(encoding="utf-8").splitlines() if x.strip()]
    khung = sorted({u["khung"] for u in units})
    theo = {}
    for b in D["boxes"]:
        theo.setdefault(b["khung"], []).append(b)
    dx = n1.nhom_da_xem()
    lock = json.loads((ROOT / CFG["hydro"]["du_lieu"]["split"] / "split_hydro_lock.json").read_text(encoding="utf-8"))
    cum = {n: f"cum{i:03d}" for i, c in enumerate(lock["fold_cum"]) for n in c["nhom"]}
    nhom_khung = {}
    for k in khung:
        s = {b["nhom"] in dx for b in theo[k]}
        nhom_khung[k] = "da_xem" if s == {True} else "chua_xem" if s == {False} else "hon_hop"
    h = CFG["hydro"]
    so = (len(khung), sum(len(theo[k]) for k in khung), len({b["nhom"] for k in khung for b in theo[k]}),
          len({cum[b["nhom"]] for k in khung for b in theo[k]}), len({D["khung"][k]["video"] for k in khung}))
    if so != (h["so_khung"], h["so_box"], h["so_nhom"], h["so_cum"], h["so_video"]) \
            or {g: sum(v == g for v in nhom_khung.values()) for g in h["nhom_khung"]} != h["nhom_khung"]:
        raise SystemExit(f"DỪNG: số Hydro lệch README: {so}")
    return x16, D, khung, theo, cum, nhom_khung


def chon_khung_sach(D, khung_e1):
    """40 khung CONFIRMED_CLEAN (README §3.2): seed 20261108, ≤ 3 / video, ≥ 30 khung cách khung có box cùng video. Ghi trước khi gọi GPT."""
    import random
    f = RUNS / "hy_khung_sach.json"
    if f.exists():
        return json.loads(f.read_text(encoding="utf-8"))["khung"]
    s = CFG["hydro"]["khung_sach"]
    co_box = {}
    for b in D["boxes"]:
        v = D["khung"][b["khung"]]["video"]
        co_box.setdefault(v, []).append(int(b["khung"].rsplit("_", 1)[1]))
    ung = []
    for k, v in sorted(D["khung"].items()):
        if v["sach"] and k not in khung_e1 and k in D["mask"]:
            so = int(k.rsplit("_", 1)[1])
            if all(abs(so - x) >= s["cach_khung_co_box"] for x in co_box.get(v["video"], [])):
                ung.append(k)
    rng = random.Random(s["seed"])
    rng.shuffle(ung)
    chon, dem = [], {}
    for k in ung:
        v = D["khung"][k]["video"]
        if dem.get(v, 0) < s["toi_da_moi_video"]:
            chon.append(k)
            dem[v] = dem.get(v, 0) + 1
        if len(chon) == s["so"]:
            break
    if len(chon) != s["so"]:
        raise SystemExit(f"DỪNG: chỉ chọn được {len(chon)} khung sạch")
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(json.dumps({"luat": s, "khung": sorted(chon)}, ensure_ascii=False, indent=1), encoding="utf-8")
    return sorted(chon)


def crop_hy(x16, D, iid):
    """Dải Hydro: khung bao mask M_CORE + lề 16 px theo chiều cao, đủ chiều rộng ảnh, trên ảnh gốc (README §3.2)."""
    import cv2
    m = x16._doc_mask(D, iid)
    ys, _ = np.nonzero(m)
    if not len(ys):
        return None, None
    arr = cv2.cvtColor(cv2.imdecode(np.fromfile(str(D["raw"] / D["khung"][iid]["tep"]), np.uint8), cv2.IMREAD_COLOR), cv2.COLOR_BGR2RGB)
    H, W = arr.shape[:2]
    le = CFG["hydro"]["le_px"]
    return arr, [0, int(max(0, ys.min() - le)), W, int(min(H, ys.max() + 1 + le))]


# ---------------------------------------------------------------- các bước gọi GPT
def _viec_lv(ds, crops, zooms, luot_list):
    from PIL import Image
    viec = []
    for a in ds:
        for z in zooms:
            for l in luot_list:
                def f(a=a, z=z, l=l):
                    arr = np.asarray(Image.open(ROOT / CFG["lv"]["anh"] / a["path"]).convert("RGB"))
                    jpeg, wg, hg = anh_gui(arr, crops[a["ma"]], z)
                    return jpeg, {"bo": "lv", "ma": a["ma"], "video": a["video"], "zoom": z, "luot": l, "crop_xyxy": crops[a["ma"]],
                                  "wh_gui": [wg, hg], "ly_do": "chinh" if l == 0 else "on_dinh"}
                viec.append((f"lv|{a['ma']}|x{z}|{l}", f))
    return viec


def _crops_lv():
    dc = json.loads((RUNS / "dai_cap" / "dai_cap.json").read_text(encoding="utf-8"))
    return {r["ma"]: r["crop_xyxy"] for r in dc["anh"]}


def buoc_thu_kho():
    import random
    kiem_khoa()
    x16, D, khung, theo, cum, nhom = nap_hy()
    sach = chon_khung_sach(D, set(khung))
    ung = sorted(k for k in D["mask"] if k in D["khung"] and k not in set(khung) | set(sach))
    pick = sorted(random.Random(CFG["luot"]["thu_kho_seed"]).sample(ung, CFG["luot"]["thu_kho_so_khung"]))
    goi = Goi(RUNS / "goi_thu_kho.jsonl")
    viec = []
    for k in pick:
        for z in CFG["crop"]["zoom"]:
            def f(k=k, z=z):
                arr, crop = crop_hy(x16, D, k)
                jpeg, wg, hg = anh_gui(arr, crop, z)
                return jpeg, {"bo": "thu_kho", "khung": k, "zoom": z, "crop_xyxy": crop, "wh_gui": [wg, hg], "ly_do": "thu_kho"}
            viec.append((f"thu_kho|{k}|x{z}", f))
    chay_song_song(goi, viec)
    rs = list(goi.ban.values())
    tom = {"luot": len(rs), "loi": sum(bool(r.get("error")) for r in rs), "model_tra": sorted({r.get("model_tra") for r in rs}),
           "tok_vao_tb": float(np.mean([r["tok_vao"] for r in rs])), "tok_ra_tb": float(np.mean([r["tok_ra"] for r in rs])),
           "giay_tb": float(np.mean([r["s"] for r in rs if "s" in r])), "usd": goi.usd(),
           "kiem_thu_nho": [{"khung": r["khung"], "zoom": r["zoom"], "wh_gui": r["wh_gui"], "tok_vao": r["tok_vao"]} for r in rs],
           "so_box_tra": [len((r.get("parsed") or {}).get("boxes", [])) for r in rs]}
    so_luot = 6 + 2 * CFG["lv"]["so_anh"] + CFG["luot"]["on_dinh"]["so_anh"] * CFG["luot"]["on_dinh"]["them_luot"] \
        + 2 * (CFG["hydro"]["so_khung"] + CFG["hydro"]["khung_sach"]["so"])            # README v1.1: 582
    tom["so_luot_ke_hoach"] = so_luot
    ve = so_luot * (tom["tok_vao_tb"] / 1e6 * CFG["chi_phi"]["usd_moi_trieu_token_vao"] + tom["tok_ra_tb"] / 1e6 * CFG["chi_phi"]["usd_moi_trieu_token_ra"])
    tom["uoc_usd_ca_e1"] = ve
    (RUNS / "thu_kho_tom_tat.json").write_text(json.dumps(tom, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(tom, ensure_ascii=False, indent=1))
    if ve > CFG["chi_phi"]["tran_usd"]:
        print(f"⚠ ước {ve:.2f} USD > trần {CFG['chi_phi']['tran_usd']} — hỏi Andy trước khi chạy tiếp (README §3.5)")


def buoc_lv(kp=None):
    """kp = khoá trong CFG['kham_pha'] (vd 'v23', QĐ 97) → prompt + tệp ghi riêng; None = lượt chính (prompt khoá README)."""
    import random
    kiem_khoa()
    ds, ref = nap_lv()
    crops = _crops_lv()
    k = CFG["kham_pha"][kp] if kp else None
    goi = Goi(RUNS / (k["jsonl"] if k else "goi_lv.jsonl"), k and k["prompt"], k and k["sha256"])
    viec = _viec_lv(ds, crops, _zoom(k), [0])
    if not k or k.get("on_dinh", True):           # QĐ 98: nhánh khám phá có thể chỉ ×1, không lượt ổn định
        od = CFG["luot"]["on_dinh"]
        co_loi = [a for a in ds if ref[a["ma"]]["box"]]
        chon = sorted(random.Random(od["seed"]).sample(co_loi, od["so_anh"]), key=lambda a: a["ma"])
        viec += _viec_lv(chon, crops, [od["zoom"]], list(range(1, od["them_luot"] + 1)))
    chay_song_song(goi, viec)


def _zoom(k):
    """Zoom của lượt: nhánh khám phá khai `zoom` riêng (QĐ 98), không khai → như README (×1, ×2)."""
    return (k or {}).get("zoom", CFG["crop"]["zoom"])


def buoc_hy():
    kiem_khoa()
    x16, D, khung, theo, cum, nhom = nap_hy()
    sach = chon_khung_sach(D, set(khung))
    goi = Goi(RUNS / "goi_hy.jsonl")
    viec = []
    for k in khung + sach:
        for z in CFG["crop"]["zoom"]:
            def f(k=k, z=z):
                arr, crop = crop_hy(x16, D, k)
                jpeg, wg, hg = anh_gui(arr, crop, z)
                return jpeg, {"bo": "hy", "khung": k, "zoom": z, "crop_xyxy": crop, "wh_gui": [wg, hg], "ly_do": "chinh"}
            viec.append((f"hy|{k}|x{z}", f))
    chay_song_song(goi, viec)


# ---------------------------------------------------------------- chấm E1-LV (README §2, QĐ 94 / 96)
def _canh_ngan(b):
    """Bề rộng thật của vết: cạnh ngắn box xoay (obb) nếu có, không thì của bbox."""
    if b.get("obb"):
        p = np.array(b["obb"])
        return float(min(np.linalg.norm(p[1] - p[0]), np.linalg.norm(p[2] - p[1])))
    return float(min(b["bbox"][2], b["bbox"][3]))


def _du_lieu_lv(tep="goi_lv.jsonl"):
    ds, ref = nap_lv()
    rs = {}
    for x in (RUNS / tep).read_text(encoding="utf-8").splitlines():
        if x.strip():
            r = json.loads(x)
            if r["key"] not in rs or not r.get("error"):
                rs[r["key"]] = r
    return ds, ref, rs


def _anh_lv(a, ref, rec):
    """-> (preds [(id, xywh)], refs, bat_dinh, so_box_hong) cho 1 ảnh / 1 lượt."""
    m = a["ma"]
    refs = [{"id": f"{m}:b{i}", "box": tuple(b["bbox"]), "defect_id": f"{m}:b{i}", "lop": b["lop"], "canh": _canh_ngan(b)}
            for i, b in enumerate(ref[m]["box"])]
    bd = [{"box": tuple(b["bbox"]), "ly_do": b["ly_do"]} for b in ref[m]["bat_dinh"]]
    preds, hong = [], 0
    for n, bb in enumerate(((rec or {}).get("parsed") or {}).get("boxes", [])):
        g = quy_ve_goc(bb.get("bbox_2d"), rec["crop_xyxy"], rec["wh_gui"][0], rec["wh_gui"][1], rec["zoom"])
        if g is None:
            hong += 1
        else:
            preds.append((f"g{n:03d}", g))
    return preds, refs, bd, hong


def buoc_cham_lv(kp=None):
    from autoline import score
    from autoline import tim_vung as tv
    kiem_khoa()
    k_ = CFG["kham_pha"][kp] if kp else None
    ds, ref, rs = _du_lieu_lv(k_["jsonl"] if k_ else "goi_lv.jsonl")
    c = dict(CFG["cham"], fp_nho_px=10, phu_ti_le=0.5)
    bs = c["bootstrap"]
    out = {"prompt_sha256": k_["sha256"] if k_ else CFG["prompt"]["sha256"], "tham_chieu_sha256": CFG["lv"]["tham_chieu_sha256"],
           "loai": k_.get("loai", "KHÁM PHÁ trên 25 ảnh đã xem (QĐ 97) — không phải phép đo độc lập / xác nhận") if kp else "lượt chính README v1.1",
           "cau_hinh": {}}
    theo_anh = {}
    for z in _zoom(k_):
        kq_a, kq_b = [], []
        for a in ds:
            preds, refs, bd, hong = _anh_lv(a, ref, rs.get(f"lv|{a['ma']}|x{z}|0"))
            ka = tv.cham_anh(preds, refs, bd, c, che_do="a")
            ka.update(cum=a["video"], ma=a["ma"], box_hong_quy_doi=hong, so_ref=len(refs), so_pred=len(preds),
                      tp_ref=[r["id"] for r in refs if r["id"] not in ka["fn_id"]])
            kb = tv.cham_anh(preds, refs, bd, c, che_do="b")
            kb["cum"] = a["video"]
            kq_a.append(ka)
            kq_b.append(kb)
        theo_anh[z] = kq_a
        chinh, tam = tv.tong_hop(kq_a, "iou"), tv.tong_hop(kq_a, "tam")
        ci, ci_t = tv.bootstrap(kq_a, "iou", bs["n"], bs["seed"]), tv.bootstrap(kq_a, "tam", bs["n"], bs["seed"])
        d6 = tv.d6(ci["p"], ci["r"], ci_t["r"], ci["bo_luot"], c["d6"])
        refs_all = [(a, r) for a in ds for r in _anh_lv(a, ref, None)[1]]
        tp_set = {i for k in kq_a for i in k["tp_ref"]}
        lop = {}
        for _, r in refs_all:
            lop.setdefault(r["lop"], [0, 0])
            lop[r["lop"]][0] += r["id"] in tp_set
            lop[r["lop"]][1] += 1
        co = {"<20": [0, 0], "20-40": [0, 0], ">40": [0, 0]}
        for _, r in refs_all:
            k = "<20" if r["canh"] < 20 else "20-40" if r["canh"] <= 40 else ">40"
            co[k][0] += r["id"] in tp_set
            co[k][1] += 1
        co_loi = [k for k in kq_a if k["so_ref"]]
        khong_loi = [k for k in kq_a if not k["so_ref"]]
        so_vet = sum(k["so_vet"] for k in kq_a)
        dt = [x for k in kq_a for x in k["dien_tich_box_gpt"]]
        out["cau_hinh"][f"x{z}"] = {
            "iou": chinh, "iou_ktc": ci, "tam": tam, "tam_ktc": ci_t, "d6": d6,
            "do_nhay_b": tv.tong_hop(kq_b, "iou"),
            "loo_video": {v: {"p": t["p"], "r": t["r"]} for v, t in tv.loo(kq_a, "iou").items()},
            "defect_coverage_tam": sum(len(k["vet_tim_thay"]) for k in kq_a) / so_vet,
            "phu_50": sum(len(k["phu"]) for k in kq_a) / so_vet,
            "box_gop": sum(k["box_gop"] for k in kq_a), "vet_moi_box_gop": [x for k in kq_a for x in k["vet_moi_box_gop"]],
            "image_hit_rate": sum(bool(k["vet_tim_thay"]) for k in co_loi) / len(co_loi),
            "anh_khong_loi_khong_box": sum(k["so_pred"] == 0 for k in khong_loi), "so_anh_khong_loi": len(khong_loi),
            "fp_anh_co_loi": sum(k["iou"]["fp"] for k in co_loi) / len(co_loi),
            "fp_anh_khong_loi": sum(k["iou"]["fp"] for k in khong_loi) / len(khong_loi) if khong_loi else None,
            "fp_nho": sum(k["fp_nho"] for k in kq_a), "fp_lon": sum(k["fp_lon"] for k in kq_a),
            "box_gpt": len(dt), "box_gpt_moi_anh": len(dt) / len(kq_a), "dien_tich_box_gpt_tb": float(np.mean(dt)) if dt else None,
            "anh_khong_box_gpt": sum(k["so_pred"] == 0 for k in kq_a), "box_hong": sum(k["box_hong"] + k["box_hong_quy_doi"] for k in kq_a),
            "bao_trum_bat_dinh": sum(k["bao_trum_bat_dinh"] for k in kq_a),
            "r_theo_lop": {k: {"tp": v[0], "n": v[1]} for k, v in sorted(lop.items())},
            "r_theo_canh_ngan": {k: {"tp": v[0], "n": v[1]} for k, v in co.items()},
            "theo_anh": [{"ma": k["ma"], "video": k["cum"], "ref": k["so_ref"], "gpt": k["so_pred"], **k["iou"]} for k in kq_a]}
    if len(theo_anh) < 2:                          # nhánh chỉ ×1 (QĐ 98): không có §2.6 / ổn định
        _ghi_lv(out, rs, kp)
        return
    # §2.6 chọn ×1 / ×2: hiệu theo cặp ảnh, bootstrap theo video
    import random
    vids = sorted({a["video"] for a in ds})
    rng = random.Random(bs["seed"])
    dr, dfp = [], []
    by = {z: {k["ma"]: k for k in theo_anh[z]} for z in theo_anh}
    for _ in range(bs["n"]):
        mau = [rng.choice(vids) for _ in vids]
        ms = [a["ma"] for v in mau for a in ds if a["video"] == v]
        t = {z: tv.tong_hop([by[z][m] for m in ms], "iou") for z in by}
        if t[1]["r"] is not None and t[2]["r"] is not None:
            dr.append(t[1]["r"] - t[2]["r"])
            dfp.append(t[1]["fp_anh"] - t[2]["fp_anh"])
    ci = lambda v: (float(np.percentile(v, 2.5)), float(np.percentile(v, 97.5)))  # noqa: E731
    hop = [z for z in (1, 2) if out["cau_hinh"][f"x{z}"]["d6"]["trang_thai"] != "DUNG"]
    lr, lf = ci(dr), ci(dfp)
    if not hop:
        chon, ly = None, "cả hai cấu hình DỪNG"
    elif len(hop) == 1:
        chon, ly = hop[0], "chỉ một cấu hình không DỪNG"
    elif lr[0] > 0 or lr[1] < 0:
        chon, ly = (1 if lr[0] > 0 else 2), "R khác rõ (KTC hiệu không chứa 0)"
    elif lf[0] > 0 or lf[1] < 0:
        chon, ly = (1 if lf[1] < 0 else 2), "FP / ảnh khác rõ"
    else:
        chon, ly = 1, "hoà → ×1 (Andy #744)"
    out["chon_e3"] = {"zoom": chon, "ly_do": ly, "hieu_r_x1_tru_x2_ktc": lr, "hieu_fp_anh_x1_tru_x2_ktc": lf}
    # độ ổn định (×2, 5 ảnh, lượt 0–2)
    od = CFG["luot"]["on_dinh"]
    on = []
    for a in ds:
        ls = [rs.get(f"lv|{a['ma']}|x{od['zoom']}|{l}") for l in range(od["them_luot"] + 1)]
        if all(ls) and len(ls) > 1 and ls[1] is not None:
            pl = [_anh_lv(a, ref, r)[0] for r in ls]
            giu = sum(all(any(score.iou(b, b2) >= 0.5 for _, b2 in pl[j]) for j in range(1, len(pl))) for _, b in pl[0])
            on.append({"ma": a["ma"], "so_box_moi_luot": [len(p) for p in pl], "box_luot0_lap_lai": giu})
    out["on_dinh"] = on
    _ghi_lv(out, rs, kp)
    print("chọn E3:", out["chon_e3"])
    print("ổn định:", out["on_dinh"])


def _ghi_lv(out, rs, kp):
    """Chi phí + ghi ket_qua_lv[_kp].json + in tóm tắt từng zoom đã chấm."""
    goi = [r for r in rs.values()]
    out["chi_phi_lv"] = {"luot": len(goi), "tok_vao": sum(r["tok_vao"] for r in goi), "tok_ra": sum(r["tok_ra"] for r in goi),
                         "giay_tb": float(np.mean([r["s"] for r in goi if "s" in r])), "model_tra": sorted({r.get("model_tra") for r in goi})}
    out["chi_phi_lv"]["usd"] = out["chi_phi_lv"]["tok_vao"] / 1e6 * CFG["chi_phi"]["usd_moi_trieu_token_vao"] \
        + out["chi_phi_lv"]["tok_ra"] / 1e6 * CFG["chi_phi"]["usd_moi_trieu_token_ra"]
    ten = f"ket_qua_lv_{kp}.json" if kp else "ket_qua_lv.json"
    (RUNS / ten).write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    (HERE / ten).write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    for zk, h in out["cau_hinh"].items():
        z = zk[1:]
        print(f"×{z}: P {h['iou']['p']:.3f} {tuple(round(x, 3) for x in h['iou_ktc']['p'])} · R {h['iou']['r']:.3f} "
              f"{tuple(round(x, 3) for x in h['iou_ktc']['r'])} · F1 {h['iou']['f1']} · TP {h['iou']['tp']} FP {h['iou']['fp']} "
              f"FN {h['iou']['fn']} ign {h['iou']['ignore']} · tâm R {h['tam']['r']:.3f} · D6 {h['d6']['trang_thai']} ({h['d6']['ly_do']})")
        print(f"     coverage tâm {h['defect_coverage_tam']:.3f} · phủ {h['phu_50']:.3f} · gộp {h['box_gop']} · FP/ảnh {h['iou']['fp_anh']:.2f} "
              f"(có lỗi {h['fp_anh_co_loi']:.2f} / không lỗi {h['fp_anh_khong_loi']}) · box/ảnh {h['box_gpt_moi_anh']:.2f} · FP nhỏ {h['fp_nho']}")
    print("chi phí LV:", out["chi_phi_lv"])


# ---------------------------------------------------------------- chấm E1-HY (README §2.3, §3.2 — chẩn đoán, không D6)
def buoc_cham_hy():
    from autoline import tim_vung as tv
    kiem_khoa()
    x16, D, khung, theo, cum, nhom = nap_hy()
    sach = chon_khung_sach(D, set(khung))
    rs = {}
    for x in (RUNS / "goi_hy.jsonl").read_text(encoding="utf-8").splitlines():
        if x.strip():
            r = json.loads(x)
            if r["key"] not in rs or not r.get("error"):
                rs[r["key"]] = r
    c = dict(CFG["cham"], fp_nho_px=10, phu_ti_le=0.5)
    bs = c["bootstrap"]
    out = {"prompt_sha256": CFG["prompt"]["sha256"], "vai_tro": "chẩn đoán trên tập chuyên gia đã tuyển chọn — không phải test độc lập, không suy ra LineVue",
           "cau_hinh": {}}
    for z in CFG["crop"]["zoom"]:
        kq, kq_sach = [], []
        for k in khung + sach:
            rec = rs[f"hy|{k}|x{z}"]
            preds, hong = [], 0
            for n, bb in enumerate((rec.get("parsed") or {}).get("boxes", [])):
                g = quy_ve_goc(bb.get("bbox_2d"), rec["crop_xyxy"], rec["wh_gui"][0], rec["wh_gui"][1], z)
                if g is None:
                    hong += 1
                else:
                    preds.append((f"g{n:03d}", g))
            refs = [{"id": f"{k}:{i}", "box": tuple(b["bbox"]), "defect_id": f"{k}:{i}", "lop": b["lop"],
                     "canh": float(min(b["bbox"][2], b["bbox"][3]))} for i, b in enumerate(theo.get(k, []))] if k in theo and k in set(khung) else []
            r = tv.cham_anh(preds, refs, [], c, che_do="a")
            if k in set(khung):
                r.update(cum=cum[theo[k][0]["nhom"]], nhom=nhom[k], khung=k, so_pred=len(preds), hong=hong,
                         tp_ref=[x["id"] for x in refs if x["id"] not in r["fn_id"]], refs=refs)
                kq.append(r)
            else:
                kq_sach.append({"khung": k, "video": D["khung"][k]["video"], "so_box": len(preds), "hong": hong})
        def tom(ds):
            t = tv.tong_hop(ds, "iou")
            t["r_tam"] = tv.tong_hop(ds, "tam")["r"]
            t["coverage_tam"] = sum(len(x["vet_tim_thay"]) for x in ds) / max(1, sum(x["so_vet"] for x in ds))
            t["phu"] = sum(len(x["phu"]) for x in ds) / max(1, sum(x["so_vet"] for x in ds))
            t["box_gpt_moi_khung"] = sum(x["so_pred"] for x in ds) / len(ds)
            t["khung_0_box"] = sum(x["so_pred"] == 0 for x in ds)
            return t
        h = {"tong_226": tom(kq), "ktc": tv.bootstrap(kq, "iou", bs["n"], bs["seed"]),
             "ktc_tam": tv.bootstrap(kq, "tam", bs["n"], bs["seed"]),
             "theo_nhom": {g: tom([x for x in kq if x["nhom"] == g]) for g in ("chua_xem", "da_xem", "hon_hop")},
             "khung_sach": {"so": len(kq_sach), "fp_moi_khung": sum(x["so_box"] for x in kq_sach) / len(kq_sach),
                            "khung_co_box": sum(x["so_box"] > 0 for x in kq_sach)}}
        tp = {i for x in kq for i in x["tp_ref"]}
        allr = [r_ for x in kq for r_ in x["refs"]]
        lop, co = {}, {"<40": [0, 0], "40-80": [0, 0], ">80": [0, 0]}
        for r_ in allr:
            lop.setdefault(r_["lop"], [0, 0])
            lop[r_["lop"]][0] += r_["id"] in tp
            lop[r_["lop"]][1] += 1
            kk = "<40" if r_["canh"] < 40 else "40-80" if r_["canh"] <= 80 else ">80"
            co[kk][0] += r_["id"] in tp
            co[kk][1] += 1
        h["r_theo_lop"] = {k: {"tp": v[0], "n": v[1]} for k, v in sorted(lop.items())}
        h["r_theo_canh_ngan"] = {k: {"tp": v[0], "n": v[1]} for k, v in co.items()}
        out["cau_hinh"][f"x{z}"] = h
        t = h["tong_226"]
        print(f"HY ×{z}: P {t['p']:.3f} {tuple(round(v, 3) for v in h['ktc']['p'])} · R {t['r']:.3f} {tuple(round(v, 3) for v in h['ktc']['r'])} "
              f"· TP {t['tp']} FP {t['fp']} FN {t['fn']} · R tâm {t['r_tam']:.3f} · box/khung {t['box_gpt_moi_khung']:.2f} · khung 0 box {t['khung_0_box']}")
        for g, v in h["theo_nhom"].items():
            print(f"     {g}: P {v['p']} R {v['r']:.3f} (vết {v['tp'] + v['fn']})")
        print(f"     sạch: {h['khung_sach']} · lớp {h['r_theo_lop']} · cỡ {h['r_theo_canh_ngan']}")
    goi = list(rs.values())
    out["chi_phi_hy"] = {"luot": len(goi), "tok_vao": sum(r["tok_vao"] for r in goi), "tok_ra": sum(r["tok_ra"] for r in goi)}
    out["chi_phi_hy"]["usd"] = out["chi_phi_hy"]["tok_vao"] / 1e6 * CFG["chi_phi"]["usd_moi_trieu_token_vao"] \
        + out["chi_phi_hy"]["tok_ra"] / 1e6 * CFG["chi_phi"]["usd_moi_trieu_token_ra"]
    print("chi phí HY:", out["chi_phi_hy"])
    for p in (RUNS / "ket_qua_hy.json", HERE / "ket_qua_hy.json"):
        p.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--buoc", required=True, choices=["dai_cap", "thu_kho", "lv", "cham_lv", "hy", "cham"])
    ap.add_argument("--kham-pha", choices=sorted(CFG.get("kham_pha", {})), help="QĐ 97: lượt khám phá (prompt riêng, tệp riêng)")
    a = ap.parse_args()
    if a.buoc == "lv":
        buoc_lv(a.kham_pha)
    elif a.buoc == "cham_lv":
        buoc_cham_lv(a.kham_pha)
    else:
        {"dai_cap": buoc_dai_cap, "thu_kho": buoc_thu_kho, "hy": buoc_hy, "cham": buoc_cham_hy}[a.buoc]()


if __name__ == "__main__":
    main()
