"""ALN-EXP-045 v0.2 (QĐ 169) — F1 + FN audit: box máy sai vì đâu, vết máy bỏ sót là gì. 0 USD, không GPU, không train.

    python scripts/run_exp.py ALN-EXP-045 -- python experiments/ALN-EXP-045_20261107_F1_NGUYEN_NHAN_FP_FN_AUDIT/f1.py --buoc gom
    ... --buoc trang                  → runs/ALN-EXP-045/trang/trang_f1.html (Andy gán, tải CSV)
    ... --buoc lap --csv <csv lượt chính>   (≥ 48 giờ sau) → runs/ALN-EXP-045/lap/trang_lap.html
    ... --buoc tong_hop --csv <csv> [--csv_lap <csv lặp>]

Phần thuần (chon_theo_video · ma_hoa · html_trang · doc_csv · tong_hop · am_kho · ket_luan · dong_thuan) có test: tests/test_f1_audit.py.
Phần nạp dữ liệu (gom) dùng lại tệp đã lưu EXP-032 / EXP-044 / L01 — không chạy model.
"""
import argparse
import csv
import hashlib
import json
import random
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
RUNS = ROOT / "runs" / "ALN-EXP-045"
FIG = HERE / "figs"
ANH = ROOT / "data" / "raw" / "linevue"
SEED = 0

# README §2.1 — lượt 1 (giữa khoảng kế hoạch; BOX A + B + C ≥ 80)
LUOT1 = {"A": 40, "B": 10, "C": 35, "E": 25, "F+": 15, "F-": 10, "G": 12}
NHOM_MAY = ("A", "B", "C", "D")                  # box máy bị "xoá" — 3 khối
NHOM_T3 = ("A", "B", "C")
CHAN_AM = ("C", "D", "E")                        # thước Q4 / E3 — không bao giờ vào âm khó (T7)
T1_VAL = ("co_vet", "khong_vet", "bat_dinh")
MA_N = ("N01", "N02", "N03", "N04", "N05", "N09", "N10")
T2_VAL = {1: ("vet_dung", "vet_lech", "vet_chua_ve", "trung", "phu_nhieu", "manh_vo"),          # box máy
          2: ("vet_mo", "vet_manh_nho", "may_lech", "bi_gop"),                                  # FN (box người)
          3: ("co_gt_co_may", "co_gt_khong_may", "khong_gt_co_may", "khong_gt_khong_may")}     # PATCH
LOAI_T = {"may": 1, "nguoi": 2, "patch": 3}
HINH_HOC = ("vet_lech", "trung", "phu_nhieu", "manh_vo")
FN_NHOM = {"vet_mo": "kho_nhan_dien", "vet_manh_nho": "kho_nhan_dien", "may_lech": "kho_dinh_vi", "bi_gop": "kho_dinh_vi"}
COT = ("ma_o", "tang1", "ma_n", "tang2", "co_phu", "giay_l1", "giay_l2", "ghi_chu")


# ============================================================ phần thuần (có test)
def chon_theo_video(xs, n, seed=SEED):
    """Lấy n ô rải đều theo video (vòng tròn: mỗi video 1 ô rồi mới lấy thêm), tất định theo seed; thiếu → lấy hết."""
    rng = random.Random(seed)
    nhom = defaultdict(list)
    for x in sorted(xs, key=lambda x: x["id_noi"]):
        nhom[x["video"]].append(x)
    for v in nhom.values():
        rng.shuffle(v)
    vids = sorted(nhom)
    rng.shuffle(vids)
    out = []
    while len(out) < min(n, len(xs)):
        for v in vids:
            if nhom[v] and len(out) < n:
                out.append(nhom[v].pop())
    return out


def ma_hoa(xs, seed=SEED, tien_to="F"):
    """Xáo + cấp mã mù F001…; trả (công khai cho html, bảng mã → (nhóm, id_noi)). Công khai KHÔNG có nguồn / nhóm / điểm / tên tệp."""
    ys = sorted(xs, key=lambda x: x["id_noi"])
    random.Random(seed).shuffle(ys)
    pub, bang = [], {}
    for i, x in enumerate(ys, 1):
        k = f"{tien_to}{i:03d}"
        p = {"k": k, "t": LOAI_T[x["loai"]], "c1": f"crops/{k}_1.jpg", "c2": f"crops/{k}_2.jpg",
             "s1": f"crops/{k}_s1.jpg", "s2": f"crops/{k}_s2.jpg"}
        if x.get("goi_y"):
            p["goi_y"] = x["goi_y"]
        pub.append(p)
        bang[k] = (x["nhom"], x["id_noi"])
    return pub, bang


def doc_csv(p):
    """CSV trang gán → {ma_o: nhãn}. Tầng 2 chỉ hợp lệ khi tầng 1 = co_vet (lượt 2 khoá tầng 1)."""
    out = {}
    with open(p, encoding="utf-8-sig", newline="") as f:
        for r in csv.DictReader(f):
            t1, t2 = (r.get("tang1") or "").strip(), (r.get("tang2") or "").strip()
            if t1 and t1 not in T1_VAL:
                raise ValueError(f"{r['ma_o']}: tầng 1 lạ '{t1}'")
            if t2 and t1 != "co_vet":
                raise ValueError(f"{r['ma_o']}: có tầng 2 '{t2}' nhưng tầng 1 = '{t1}'")
            mn = (r.get("ma_n") or "").strip()
            if mn and mn not in MA_N:
                raise ValueError(f"{r['ma_o']}: mã N lạ '{mn}'")
            out[r["ma_o"]] = {"tang1": t1, "ma_n": mn, "tang2": t2,
                              "co_phu": [c for c in (r.get("co_phu") or "").split("|") if c],
                              "giay_l1": float(r.get("giay_l1") or 0), "giay_l2": float(r.get("giay_l2") or 0),
                              "ghi_chu": r.get("ghi_chu") or ""}
    return out


def _tu(s):
    """Tách từ theo khoảng trắng / dấu câu ASCII; từ có chữ Việt (dấu) bị bỏ nguyên từ — chỉ giữ thẻ ASCII."""
    return [w for w in re.split(r"[\s,.;:|/]+", s or "") if re.fullmatch(r"[A-Za-z0-9_]+", w)]


def sua_theo_ghi_chu(nhan):
    """§4.1 (giữa lượt 2): ghi chú `khong_vet [N0x]` / `bat_dinh [N0x]` sửa tầng 1 đã khoá (lượt 1 chấm cả vùng cắt —
    hướng dẫn sai của Claude). Trả (nhãn mới, [ma_o, t1 cũ, t1 mới, t2 cũ]). Không đụng ô không có từ khoá; nhãn gốc giữ nguyên."""
    out, sua = {}, []
    for k, v in nhan.items():
        t = _tu(v.get("ghi_chu"))
        moi = "khong_vet" if "khong_vet" in t else "bat_dinh" if "bat_dinh" in t else None
        if moi and moi != v["tang1"]:
            mn = next((x for x in t if x in MA_N), "") if moi == "khong_vet" else ""
            out[k] = dict(v, tang1=moi, ma_n=mn or v.get("ma_n", ""), tang2="", co_phu=[])
            sua.append([k, v["tang1"], moi, v["tang2"]])
        else:
            out[k] = v
    return out, sua


def chon_lap_nhan(nhan):
    """T5 chọn ô theo nhãn ĐÃ sửa theo ghi chú (cùng nhãn dùng ở tong_hop)."""
    return sua_theo_ghi_chu(nhan)[0]


def dem_ghi_chu(meta, nhan):
    """Đếm thẻ ghi chú (bỏ từ khoá tầng 1 · mã N · tên nhãn tầng 2) theo loại ô (may / nguoi / patch)."""
    bo = set(T1_VAL) | set(MA_N) | {x for v in T2_VAL.values() for x in v}
    tong, theo = Counter(), defaultdict(Counter)
    for k, v in nhan.items():
        for x in dict.fromkeys(_tu(v.get("ghi_chu"))):
            if x in bo or not re.fullmatch(r"[a-z][a-z0-9_]*", x):
                continue
            tong[x] += 1
            if k in meta:
                theo[meta[k]["loai"]][x] += 1
    return {"tong": dict(tong.most_common()), "theo_loai": {l: dict(c.most_common()) for l, c in sorted(theo.items())}}


def _ti(dem, n):
    return {"dem": dem, "n": n}


def _r(d):
    return d["dem"] / d["n"] if d["n"] else None


def ktc_video(ds, seed=SEED, B=2000):
    """KTC 95 % bootstrap theo video: ds = [(video, 0/1)] → (thấp, cao) của tỉ lệ; < 2 video → None."""
    g = defaultdict(list)
    for v, y in ds:
        g[v].append(y)
    vs = sorted(g)
    if len(vs) < 2:
        return None
    rng = random.Random(seed)
    xs = []
    for _ in range(B):
        m = [y for v in (rng.choice(vs) for _ in vs) for y in g[v]]
        xs.append(sum(m) / len(m))
    xs.sort()
    return round(xs[int(0.025 * B)], 3), round(xs[int(0.975 * B) - 1], 3)


def tong_hop(meta, nhan, lap=None):
    """meta: {ma_o: ô (nhom, don_vi, loai, ma, video, cap)} · nhan: {ma_o: nhãn}. Chỉ ô đã gán tầng 1."""
    gan = {k: (meta[k], v) for k, v in nhan.items() if k in meta and v.get("tang1")}
    nh = lambda *g: [(o, v) for o, v in gan.values() if o["nhom"] in g]  # noqa: E731
    may = nh(*NHOM_MAY)
    bk = {"rac_that": 0, "hinh_hoc": 0, "thuoc_thieu": 0, "vet_dung": 0, "bat_dinh": 0, "n": len(may)}
    for o, v in may:
        if v["tang1"] == "khong_vet":
            bk["rac_that"] += 1
        elif v["tang1"] == "bat_dinh":
            bk["bat_dinh"] += 1
        elif v["tang2"] in HINH_HOC:
            bk["hinh_hoc"] += 1
        elif v["tang2"] == "vet_chua_ve":
            bk["thuoc_thieu"] += 1
        elif v["tang2"] == "vet_dung":
            bk["vet_dung"] += 1
        else:
            bk["thieu_tang2"] = bk.get("thieu_tang2", 0) + 1
    k = {"ba_khoi": bk, "theo_nhom": {g: dict(Counter(v["tang1"] for _, v in nh(g))) for g in ("A", "B", "C", "D", "E", "F+", "F-", "G")}}
    abc = nh(*NHOM_T3)
    k["T1"] = {"n": len(abc), "dat": len(abc) >= 80,
               "theo_nhom": {g: {"o": len(nh(g)), "anh": len({o["ma"] for o, _ in nh(g)}), "video": len({o["video"] for o, _ in nh(g)})} for g in NHOM_T3}}
    fp = nh("F+")
    k["T2a"] = _ti(sum(v["tang1"] == "co_vet" for _, v in fp), len(fp)) | {"dat": bool(fp) and _r(_ti(sum(v["tang1"] == "co_vet" for _, v in fp), len(fp))) >= 0.8}
    fm = [(o, v) for o, v in nh("F-") if o["don_vi"] == "PATCH"]
    t2b = _ti(sum(v["tang1"] == "khong_vet" for _, v in fm), len(fm))
    k["T2b"] = t2b | {"dat": bool(fm) and _r(t2b) >= 0.8}
    b = nh("B")
    t2c = _ti(sum(v["tang1"] == "co_vet" for _, v in b), len(b))
    k["T2c"] = t2c | {"co_thien_giu": bool(b) and _r(t2c) >= 0.3}
    cv = lambda xs: _ti(sum(v["tang2"] == "vet_chua_ve" for _, v in xs), len(xs))  # noqa: E731
    t3n = {g: cv(nh(g)) for g in NHOM_T3}
    gop = cv(abc)
    vid = defaultdict(list)
    for o, v in abc:
        vid[o["video"]].append((o, v))
    tap_trung_video = {x: cv(ys) for x, ys in vid.items() if len(ys) >= 5 and _r(cv(ys)) >= 0.5}
    kich = (bool(abc) and _r(gop) >= 0.25) or any(d["n"] >= 10 and _r(d) >= 0.25 for d in t3n.values())
    k["T3"] = {"theo_nhom": t3n, "gop": gop, "ktc_gop": ktc_video([(o["video"], int(v["tang2"] == "vet_chua_ve")) for o, v in abc]),
               "kich_hoat": kich, "tap_trung_video_xem_tay": tap_trung_video}
    rac = [(o, v) for o, v in may if v["tang1"] == "khong_vet"]
    par = {"box": dict(Counter(v["ma_n"] or "chua_ma" for _, v in rac)),
           "anh": {n: len({o["ma"] for o, v in rac if (v["ma_n"] or "chua_ma") == n}) for n in {v["ma_n"] or "chua_ma" for _, v in rac}},
           "video": {n: len({o["video"] for o, v in rac if (v["ma_n"] or "chua_ma") == n}) for n in {v["ma_n"] or "chua_ma" for _, v in rac}},
           "cap": {c: dict(Counter(v["ma_n"] or "chua_ma" for o, v in rac if o.get("cap") == c)) for c in sorted({o.get("cap") for o, _ in rac})}}
    top = max(par["box"].items(), key=lambda x: x[1]) if par["box"] else (None, 0)
    k["pareto"] = par
    k["T4"] = {"lon_nhat": top[0], "ti_le": round(top[1] / len(rac), 3) if rac else None, "uu_tien": bool(rac) and top[1] / len(rac) >= 0.4}
    fn = nh("E")
    fnl = Counter("khong_phai_vet" if v["tang1"] == "khong_vet" else "bat_dinh" if v["tang1"] == "bat_dinh" else (v["tang2"] or "thieu_tang2") for _, v in fn)
    fng = Counter("loi_quy_uoc" if x == "khong_phai_vet" else FN_NHOM.get(x, x) for x in fnl.elements())
    gg = nh("G")
    k["FN"] = {"nhan": dict(fnl), "nhom": dict(fng), "n": len(fn)}
    k["G"] = {"n": len(gg), "quan_he": dict(Counter(v["tang2"] for _, v in gg if v["tang1"] == "co_vet")),
              "ca_hai_bo_sot": sum(v["tang2"] == "khong_gt_khong_may" for _, v in gg)}
    k["T6"] = {"dat": len(fn) > 0 and len(gg) > 0}
    k["T5"] = {"dat": None} if lap is None else lap | {"dat": _r(lap["tang1"]) is not None and _r(lap["tang1"]) >= 0.7}
    k["gio"] = {"l1": round(sum(v["giay_l1"] for _, v in gan.values()) / 60, 1), "l2": round(sum(v.get("giay_l2", 0) for _, v in gan.values()) / 60, 1),
                "giay_o": round(sum(v["giay_l1"] + v.get("giay_l2", 0) for _, v in gan.values()) / len(gan), 1) if gan else None}
    k["ket_luan"] = ket_luan(k)
    return k


def am_kho(meta, nhan, du_train):
    """Ứng viên âm khó F2 (T7): chỉ nhóm A / B, `khong_vet` rõ, ảnh qua leak_guard (du_train). C / D / E không bao giờ."""
    return sorted(k for k, v in nhan.items() if k in meta and meta[k]["nhom"] in ("A", "B") and meta[k]["nhom"] not in CHAN_AM
                  and v.get("tang1") == "khong_vet" and du_train(meta[k]))


def ket_luan(k):
    if not (k["T1"]["dat"] and k["T2a"]["dat"] and k["T2b"]["dat"]):
        return "INCONCLUSIVE"
    if k["T3"]["kich_hoat"]:
        return "GT AUDIT REQUIRED"
    if k["T5"]["dat"] is None:
        return "CHỜ T5"
    return "ĐẠT" if k["T5"]["dat"] else "INCONCLUSIVE"


def dong_thuan(goc, lap, map_lap):
    """T5: lap {ma_lap: nhãn} so goc {ma_goc: nhãn} qua map_lap {ma_lap: ma_goc}."""
    t1 = t2 = n2 = 0
    bat = []
    for ml, mg in map_lap.items():
        a, b = goc.get(mg), lap.get(ml)
        if not a or not b or not b.get("tang1"):
            continue
        t1 += a["tang1"] == b["tang1"]
        if a["tang1"] == b["tang1"] == "co_vet":
            n2 += 1
            t2 += a.get("tang2") == b.get("tang2")
        if a["tang1"] != b["tang1"] or a.get("tang2") != b.get("tang2"):
            bat.append([mg, a["tang1"], a.get("tang2"), b["tang1"], b.get("tang2")])
    n1 = sum(1 for ml in map_lap if lap.get(ml, {}).get("tang1") and goc.get(map_lap[ml]))
    return {"tang1": _ti(t1, n1), "tang2": _ti(t2, n2), "bat_dong": bat}


# ============================================================ trang gán (html tĩnh)
def html_trang(pub, ten_csv):
    data = json.dumps(pub, ensure_ascii=False)
    opt = json.dumps({str(t): list(v) for t, v in T2_VAL.items()}, ensure_ascii=False)
    return (TRANG.replace("__DATA__", data).replace("__OPT__", opt).replace("__MAN__", json.dumps(list(MA_N)))
            .replace("__TEN__", ten_csv).replace("__COT__", ",".join(COT)))


TRANG = r"""<!doctype html><html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Gán nguyên nhân F1</title>
<style>
:root{--bg:#fafafa;--fg:#222;--mu:#777;--bd:#ccc;--ac:#1f6feb;--ok:#2c8a3c;--card:#fff}
@media (prefers-color-scheme:dark){:root{--bg:#161616;--fg:#ddd;--mu:#999;--bd:#444;--ac:#58a6ff;--ok:#56c26a;--card:#202020}}
body{margin:0;background:var(--bg);color:var(--fg);font:14px/1.45 system-ui,sans-serif}
header{position:sticky;top:0;background:var(--card);border-bottom:1px solid var(--bd);padding:8px 16px;display:flex;flex-wrap:wrap;gap:10px;align-items:center;z-index:2}
main{display:flex;flex-wrap:wrap;gap:16px;padding:12px 16px}
.anh{flex:1 1 420px;min-width:0;overflow:auto;max-height:78vh;border:1px solid var(--bd);background:#000}
.anh img{display:block;width:100%;height:76vh;object-fit:contain;cursor:zoom-in}
.anh.to img{width:auto;height:auto;object-fit:fill;cursor:zoom-out}
.dai{flex:0 0 180px;max-height:78vh;overflow:auto;border:1px solid var(--bd);background:#000}
.dai img{width:100%;display:block}
.bang{flex:1 1 260px}
button{font:inherit;padding:5px 10px;border:1px solid var(--bd);background:var(--card);color:var(--fg);border-radius:4px;cursor:pointer;margin:2px}
button.chon{background:var(--ac);color:#fff;border-color:var(--ac)}
button.phu{outline:2px dashed var(--ok)}
button:disabled{opacity:.4;cursor:default}
.mu{color:var(--mu);font-size:12px}
h3{margin:12px 0 4px;font-size:14px}
kbd{border:1px solid var(--bd);border-radius:3px;padding:0 4px;font-size:11px}
</style></head><body>
<header>
 <b id="luot">Lượt 1 — vùng này có vết thật không?</b>
 <span id="tien"></span>
 <button id="truoc">← trước</button><button id="sau">sau →</button>
 <button id="sang2">Sang lượt 2 (khoá tầng 1)</button>
 <button id="luu">Tải CSV</button>
 <label class="mu">Nạp CSV <input type="file" id="nap" accept=".csv"></label>
</header>
<main>
 <div class="anh" id="khung"><img id="im" alt="vùng cần xem"></div>
 <div class="dai"><img id="dai" alt="dải cáp"></div>
 <div class="bang" id="bang"></div>
</main>
<script>
const D = __DATA__, OPT = __OPT__, MAN = __MAN__, TEN = "__TEN__", COT = "__COT__".split(",");
const T1 = ["co_vet","khong_vet","bat_dinh"], T1_TEN = {co_vet:"Có vết thật",khong_vet:"Không có vết",bat_dinh:"Bất định"};
const N_TEN = {N01:"bụi / bẩn",N02:"bóng / phản sáng",N03:"khe sợi",N04:"kết cấu",N05:"bu-lông / kẹp / phụ kiện",N09:"ngoài dải cáp",N10:"khác"};
const KN = "qwertyu";
let S = {}, luot = 1, i = 0, t0 = performance.now();
let khoa1 = false;
for (const d of D) S[d.k] = {tang1:"",ma_n:"",tang2:"",co_phu:[],giay_l1:0,giay_l2:0,ghi_chu:""};
function nap_ls(){ try { const x = JSON.parse(localStorage.getItem(TEN) || "null"); if (x && x.S) { for (const k in x.S) if (S[k]) S[k] = x.S[k]; luot = x.luot || 1; } } catch(e) {} }
function luu_ls(){ try { localStorage.setItem(TEN, JSON.stringify({S, luot})); } catch(e) {} }
function ds(){ return luot === 1 ? D : D.filter(d => S[d.k].tang1 === "co_vet"); }
function tinh_gio(){ const n = performance.now(), d = ds()[i]; if (d) S[d.k][luot === 1 ? "giay_l1" : "giay_l2"] += (n - t0) / 1000; t0 = n; }
function di(k){ tinh_gio(); i = Math.max(0, Math.min(ds().length - 1, i + k)); ve(); }
function nut(txt, chon, f, cls){ const b = document.createElement("button"); b.textContent = txt; if (chon) b.className = "chon"; if (cls) b.classList.add(cls); b.onclick = f; return b; }
function ve(){
  khoa1 = luot === 2;
  const L = ds(), d = L[i], B = document.getElementById("bang"); B.innerHTML = "";
  document.getElementById("luot").textContent = luot === 1 ? "Lượt 1 — vùng này có vết thật không? (không box)" : "Lượt 2 — đỏ = ô đang xét · xanh lá = thước · xanh dương = box máy khác · cam = bất định";
  const xong = L.filter(x => luot === 1 ? S[x.k].tang1 : S[x.k].tang2).length;
  document.getElementById("tien").textContent = d ? `${d.k} · ${i + 1} / ${L.length} · đã gán ${xong}` : "không có ô";
  document.getElementById("sang2").disabled = luot === 2 || D.some(x => !S[x.k].tang1);
  if (!d) return;
  document.getElementById("khung").classList.remove("to"); document.getElementById("im").style.width = "";
  document.getElementById("im").src = luot === 1 ? d.c1 : d.c2;
  document.getElementById("dai").src = luot === 1 ? d.s1 : d.s2;
  const s = S[d.k];
  B.appendChild(Object.assign(document.createElement("h3"), {textContent: "Tầng 1" + (khoa1 ? " (đã khoá)" : "") }));
  T1.forEach((v, j) => { const b = nut(`${j + 1} · ${T1_TEN[v]}`, s.tang1 === v, () => { if (khoa1) return; s.tang1 = v; if (v !== "khong_vet") s.ma_n = ""; luu_ls(); ve(); }); b.disabled = khoa1; B.appendChild(b); });
  if (s.tang1 === "khong_vet" && d.t !== 3) {
    B.appendChild(Object.assign(document.createElement("h3"), {textContent: "Không vết vì"}));
    MAN.forEach((n, j) => { const b = nut(`${KN[j]} · ${n} ${N_TEN[n]}`, s.ma_n === n, () => { if (khoa1) return; s.ma_n = n; luu_ls(); ve(); }); b.disabled = khoa1; B.appendChild(b); });
  }
  if (luot === 2) {
    B.appendChild(Object.assign(document.createElement("h3"), {textContent: "Tầng 2 (chọn 1 nhãn chính · Shift+số = cờ phụ)"}));
    OPT[d.t].forEach((v, j) => B.appendChild(nut(`${j + 1} · ${v}`, s.tang2 === v, () => { s.tang2 = s.tang2 === v ? "" : v; luu_ls(); ve(); }, s.co_phu.includes(v) ? "phu" : "")));
    if (d.t === 1) { const p = document.createElement("div"); p.className = "mu"; p.textContent = "Cờ phụ: " + (s.co_phu.join(", ") || "—"); B.appendChild(p); }
    if (d.goi_y) { const g = document.createElement("div"); g.className = "mu"; g.textContent = "Gợi ý hình học (máy tính, sửa nếu sai): " + d.goi_y; B.appendChild(g); }
  }
  const gc = document.createElement("textarea"); gc.rows = 2; gc.style.width = "100%"; gc.placeholder = "ghi chú"; gc.value = s.ghi_chu || "";
  gc.oninput = () => { s.ghi_chu = gc.value; luu_ls(); }; B.appendChild(Object.assign(document.createElement("h3"), {textContent: "Ghi chú"})); B.appendChild(gc);
  const h = document.createElement("p"); h.className = "mu";
  h.innerHTML = "Phím: <kbd>1</kbd><kbd>2</kbd><kbd>3</kbd> tầng 1 · <kbd>q</kbd>…<kbd>u</kbd> mã N · <kbd>→</kbd>/<kbd>Enter</kbd> sau · <kbd>←</kbd> trước · bấm ảnh để xem gấp đôi cỡ gốc. Lượt 2: <kbd>1</kbd>…<kbd>6</kbd> nhãn (bấm lại = bỏ chọn) · <kbd>0</kbd>/<kbd>Delete</kbd> xoá nhãn tầng 2 · <kbd>Shift</kbd>+số cờ phụ.";
  B.appendChild(h);
}
document.getElementById("im").onclick = () => { const k = document.getElementById("khung"), im = document.getElementById("im");
  k.classList.toggle("to"); im.style.width = k.classList.contains("to") ? (im.naturalWidth * 2) + "px" : ""; };
document.getElementById("truoc").onclick = () => di(-1);
document.getElementById("sau").onclick = () => di(1);
document.getElementById("sang2").onclick = () => { if (!confirm("Sang lượt 2: tầng 1 sẽ khoá, không sửa được. Tiếp?")) return; tinh_gio(); luot = 2; i = 0; luu_ls(); ve(); };
document.addEventListener("keydown", e => {
  if (e.target.tagName === "TEXTAREA") return;
  const d = ds()[i]; if (!d) return; const s = S[d.k];
  if (e.key === "ArrowRight" || e.key === "Enter") { di(1); e.preventDefault(); return; }
  if (e.key === "ArrowLeft") { di(-1); return; }
  const so = parseInt(e.code && e.code.startsWith("Digit") ? e.code.slice(5) : e.key, 10);
  if (luot === 1) {
    if (so >= 1 && so <= 3) { s.tang1 = T1[so - 1]; if (s.tang1 !== "khong_vet") s.ma_n = ""; }
    const j = KN.indexOf(e.key); if (j >= 0 && s.tang1 === "khong_vet" && d.t !== 3) s.ma_n = MAN[j];
  } else if (so === 0 || e.key === "Delete") { s.tang2 = ""; s.co_phu = []; }
  else if (so >= 1 && so <= OPT[d.t].length) {
    const v = OPT[d.t][so - 1];
    if (e.shiftKey && d.t === 1) { s.co_phu = s.co_phu.includes(v) ? s.co_phu.filter(x => x !== v) : s.co_phu.concat([v]); }
    else s.tang2 = v;
  }
  luu_ls(); ve();
});
function csv_o(v){ v = String(v == null ? "" : v); return /[",\n]/.test(v) ? '"' + v.replace(/"/g, '""') + '"' : v; }
document.getElementById("luu").onclick = () => {
  tinh_gio();
  const r = [COT.join(",")].concat(D.map(d => { const s = S[d.k]; return [d.k, s.tang1, s.ma_n, s.tang2, s.co_phu.join("|"), s.giay_l1.toFixed(1), s.giay_l2.toFixed(1), s.ghi_chu].map(csv_o).join(","); }));
  const a = document.createElement("a"); a.href = URL.createObjectURL(new Blob(["﻿" + r.join("\n")], {type: "text/csv"}));
  const n = new Date(); a.download = `${TEN}_${n.getFullYear()}${String(n.getMonth() + 1).padStart(2, "0")}${String(n.getDate()).padStart(2, "0")}.csv`; a.click();
};
function tach(l){ const o = []; let c = "", q = false; for (let j = 0; j < l.length; j++) { const ch = l[j]; if (q) { if (ch === '"' && l[j + 1] === '"') { c += '"'; j++; } else if (ch === '"') q = false; else c += ch; } else if (ch === '"') q = true; else if (ch === ",") { o.push(c); c = ""; } else c += ch; } o.push(c); return o; }
document.getElementById("nap").onchange = ev => {
  const f = ev.target.files[0]; if (!f) return; const rd = new FileReader();
  rd.onload = () => { const L = rd.result.replace(/^﻿/, "").split(/\r?\n/).filter(x => x.trim()); const h = tach(L[0]); let co2 = false;
    for (const l of L.slice(1)) { const v = tach(l), o = {}; h.forEach((c, j) => o[c] = v[j] || ""); if (!S[o.ma_o]) continue;
      S[o.ma_o] = {tang1:o.tang1,ma_n:o.ma_n,tang2:o.tang2,co_phu:o.co_phu ? o.co_phu.split("|") : [],giay_l1:+o.giay_l1 || 0,giay_l2:+o.giay_l2 || 0,ghi_chu:o.ghi_chu};
      if (o.tang2 || +o.giay_l2 > 0) co2 = true; }
    luot = co2 ? 2 : 1; i = 0; luu_ls(); ve(); };
  rd.readAsText(f, "utf-8");
};
nap_ls(); ve();
</script></body></html>
"""


# ============================================================ nạp dữ liệu (dùng lại tệp đã lưu)
def _mod(glob, ten):
    import importlib.util
    sp = importlib.util.spec_from_file_location(ten, next((ROOT / "experiments").glob(glob)))
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


def _j(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def _w(p, o):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(o, ensure_ascii=False, indent=1), encoding="utf-8")


def _sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def _xyxy(b):
    return [b[0], b[1], b[0] + b[2], b[1] + b[3]]


def _xywh(p):
    return [p[0], p[1], p[2] - p[0], p[3] - p[1]]


def _cap(soi):
    return "A" if soi >= 60 else "B" if soi >= 50 else "C"


def _iomin(a, b):
    ax, bx = _xyxy(a), _xyxy(b)
    w, h = min(ax[2], bx[2]) - max(ax[0], bx[0]), min(ax[3], bx[3]) - max(ax[1], bx[1])
    if w <= 0 or h <= 0:
        return 0.0
    return w * h / max(1e-9, min(a[2] * a[3], b[2] * b[3]))


def _cham(a, b):
    ax, bx = _xyxy(a), _xyxy(b)
    return min(ax[2], bx[2]) > max(ax[0], bx[0]) and min(ax[3], bx[3]) > max(ax[1], bx[1])


def _o(nhom, i, bo, a, box, soi, loai, gt, may, bd, **kw):
    return {"id_noi": f"{nhom}-{bo}-{a['ma']}-{i}", "nhom": nhom, "don_vi": "PATCH" if loai == "patch" else "BOX", "loai": loai, "bo": bo,
            "ma": a["ma"], "path": a["path"], "video": a["video"], "box": [round(float(v), 1) for v in box], "soi": soi, "cap": _cap(soi),
            "gt": [[round(float(v), 1) for v in g] for g in gt], "may": [[round(float(v), 1) for v in m] for m in may],
            "bd": [[round(float(v), 1) for v in x] for x in bd], **kw}


def _goi_y_fn(g, may, gts):
    """Gợi ý hình học cho ô FN (README §2.2): máy có box gần (IoU > 0 hoặc tâm trong) → may_lech; 1 box máy phủ ≥ 2 vết → bi_gop."""
    from autoline import score
    best = max((score.iou(tuple(g), tuple(m)) for m in may), default=0.0)
    for m in may:
        if _iomin(g, m) >= 0.5 and sum(_iomin(x, m) >= 0.5 for x in gts) >= 2:
            return f"bi_gop (1 box máy phủ ≥ 2 vết; IoU gần nhất {best:.2f})"
    if best > 0:
        return f"may_lech (IoU gần nhất {best:.2f})"
    return "không có box máy chạm (IoU 0) — vet_mo / vet_manh_nho?"


def gom():
    import numpy as np
    from PIL import Image
    sys.path.insert(0, str(ROOT / "src"))
    from autoline import score
    from autoline import be_rong_soi as BR
    from autoline import leak_guard as LG
    gv = _mod("ALN-EXP-044_*/gv.py", "gv")
    T = gv._tp()
    soi_bang = gv._soi()
    soi_f = lambda path: soi_bang.get(BR.khoa_video(path), 69.3)  # noqa: E731
    rng = random.Random(SEED)
    O = defaultdict(list)
    anh = {}                                            # ma → (a, gt, may, bd, mask_path, crop_xyxy)

    # ---- pilot (A · F+ · PATCH) — trước Q4 (_va_e1_q4 đổi E1.CFG)
    ds_p, ref_p, crops_p, G, R = T.nap_pilot()
    U_p = T.S0.gop_u2(G, R)
    path_p = {x["ma"]: x["path"] for x in _j(ROOT / "runs/ALN-044/pilot/danh_sach.json")["anh"]}
    dc_p = {r["ma"]: r for r in _j(ROOT / "runs/ALN-EXP-019/dai_cap/dai_cap.json")["anh"]}
    for a in ds_p:
        _, refs, bd, _ = T.E1._anh_lv(a, ref_p, None)
        aa = {"ma": a["ma"], "path": path_p[a["ma"]], "video": BR.khoa_video(path_p[a["ma"]])}
        anh[a["ma"]] = (aa, [r["box"] for r in refs], [list(b) for b in U_p[a["ma"]]], [x["box"] for x in bd],
                        ROOT / "runs/ALN-EXP-019/dai_cap/mask" / f"{a['ma']}.png", (dc_p.get(a["ma"]) or {}).get("crop_xyxy"), "pilot")
    au = _j(ROOT / "runs/ALN-EXP-032/audit_tu_dong.json")
    for x in au["box"]:
        if x["nhom"] in ("can_xem", "TP") and x["ma"] in anh:
            aa, gt, may, bd, *_ = anh[x["ma"]]
            nh = "A" if x["nhom"] == "can_xem" else "F+"
            O[nh].append(_o(nh, x["id"], "pilot", aa, x["box"], soi_f(aa["path"]), "may", gt, [m for m in may if m != x["box"]], bd,
                            nguon=x.get("nguon"), diem=None))

    # ---- Q4 (C · E) — dự đoán đã lưu EXP-044 lượt chính: U2 seed 0 + gộp 0,5 sợi
    ds_q, ref_q = T.nap_q4()
    T._va_e1_q4(ds_q, ref_q)
    dc_q = {r["ma"]: r for r in _j(T.Q4 / "dai_cap" / "dai_cap.json")["anh"]}
    rs = {}
    for ln in (T.Q4 / "goi_q4_v23_3luot.jsonl").read_text(encoding="utf-8").splitlines():
        if ln.strip():
            r = json.loads(ln)
            if r["key"] not in rs or not r.get("error"):
                rs[r["key"]] = r
    Gq = {a["ma"]: [tuple(b) for _, b in T.E1._anh_lv(a, ref_q, rs.get(f"lv|{a['ma']}|x1|0"))[0]] for a in ds_q}
    raw = T._r(T.Q4 / "preds" / "p23_hydro1_s0.json")
    Rq = {a["ma"]: T.S0.lay_nhap(raw[a["ma"]], gate=T.DIEM["gate"], iom=T.DIEM["iom"], top_k=T.DIEM["top_k"]) for a in ds_q}
    Uq = gv.ap_gop(T.S0.gop_u2(Gq, Rq), ds_q, soi_bang, 0.5)
    from autoline import tim_vung as tv
    cf = T.E1.CFG["cham"]
    no = (cf["tam_no_px"], cf["tam_no_ti_le"])
    for a in ds_q:
        _, refs, bd, _ = T.E1._anh_lv(a, ref_q, None)
        aa = {"ma": a["ma"], "path": a["path"], "video": BR.khoa_video(a["path"])}
        ub = [list(b) for b in Uq[a["ma"]]]
        gt = [r["box"] for r in refs]
        anh[a["ma"]] = (aa, gt, ub, [x["box"] for x in bd], T.Q4 / "dai_cap" / "mask" / f"{a['ma']}.png", (dc_q.get(a["ma"]) or {}).get("crop_xyxy"), "q4")
        mt = score.match([score.Pred(f"u{i}", "a", "x", tuple(b)) for i, b in enumerate(ub)],
                         [score.GoldBox(r["id"], "a", "x", tuple(r["box"])) for r in refs], iou=0.3, by_class=False)
        khop, vk = {p for p, _, _ in mt.pairs}, {g for _, g, _ in mt.pairs}
        vet_keo = set()
        con = sorted([(i, b) for i, b in enumerate(ub) if f"u{i}" not in khop], key=lambda x: -max((score.iou(tuple(x[1]), r["box"]) for r in refs), default=0))
        for i, b in con:                                # như gv.thao_tac: bất định → bỏ · tâm trên vết chưa ghép → kéo · còn lại → xoá
            if any(tv.tam_trong(tuple(b), x["box"], *no) for x in bd):
                continue
            tam = [r for r in refs if tv.tam_trong(tuple(b), r["box"], *no) and r["id"] not in vk and r["id"] not in vet_keo]
            if tam:
                vet_keo.add(max(tam, key=lambda r: score.iou(tuple(b), r["box"]))["id"])
                continue
            O["C"].append(_o("C", f"u{i}", "q4", aa, b, soi_f(aa["path"]), "may", gt, [m for m in ub if m != b], anh[a["ma"]][3], nguon=None, diem=None))
        for r in refs:
            if r["id"] not in vk:
                O["E"].append(_o("E", r["id"], "q4", aa, r["box"], soi_f(aa["path"]), "nguoi", [g for g in gt if g != r["box"]], ub, anh[a["ma"]][3],
                                 goi_y=_goi_y_fn(r["box"], ub, gt)))

    # ---- L01 (B · E)
    L = ROOT / "runs/STAGE1/lo_L01"
    ds_l = {x["ma"]: x for x in _j(L / "danh_sach.json")["anh"]}
    nk = _j(L / "nhan_khoa_L01.json")["anh"]
    nh_l = defaultdict(list)
    for b in _j(L / "nhap.json")["box"]:
        nh_l[b["frame"]].append(_xywh(b["points"]))
    vs = _j(L / "vet_sot.json")
    bd_l = defaultdict(list)
    for v in vs:
        if v["lop"] == "uncertain":
            bd_l[v["frame"]].append(_xywh(v["points"]))
    for f, x in ds_l.items():
        aa = {"ma": f, "path": x["path"], "video": BR.khoa_video(x["path"])}
        anh[f] = (aa, [b["bbox"] for b in (nk.get(f) or {}).get("box", [])], nh_l[f], bd_l[f], None, None, "l01")
    for b in _j(L / "mau_am.json"):
        aa, gt, may, bd, *_ = anh[b["frame"]]
        bx = _xywh(b["points"])
        O["B"].append(_o("B", b["box_id"], "l01", aa, bx, soi_f(aa["path"]), "may", gt, [m for m in may if _iomin(m, bx) < 0.99], bd,
                         nguon=b.get("nguon"), ly_do_cu=b.get("ly_do"), diem=None))
    for j, v in enumerate(x for x in vs if x["lop"] != "uncertain"):
        aa, gt, may, bd, *_ = anh[v["frame"]]
        bx = _xywh(v["points"])
        O["E"].append(_o("E", f"sot{j}", "l01", aa, bx, soi_f(aa["path"]), "nguoi", gt, may, bd, goi_y=_goi_y_fn(bx, may, gt)))

    # ---- PATCH F− (dải cáp không chạm box nào) · G (ngẫu nhiên) — pilot + Q4
    cho = [m for m, v in sorted(anh.items()) if v[6] in ("pilot", "q4") and v[4] and Path(v[4]).exists()]
    masks = {m: np.asarray(Image.open(anh[m][4])) > 0 for m in cho}

    def patch(nhom, tranh_box, so):
        theo_vid = defaultdict(list)
        for m in cho:
            theo_vid[anh[m][0]["video"]].append(m)
        vids = sorted(theo_vid)
        rng.shuffle(vids)
        out, vong = [], 0
        while len(out) < so and vong < 50:
            vong += 1
            for v in vids:
                if len(out) >= so:
                    break
                m = rng.choice(theo_vid[v])
                aa, gt, may, bd, *_ = anh[m]
                s = soi_f(aa["path"])
                ys, xs = np.nonzero(masks[m])
                for _ in range(200):
                    k = rng.randrange(len(ys))
                    c = 4 * s
                    bx = [float(xs[k] - c / 2), float(ys[k] - c / 2), float(c), float(c)]
                    if bx[0] < 0 or bx[1] < 0 or bx[0] + c > masks[m].shape[1] or bx[1] + c > masks[m].shape[0]:
                        continue
                    if tranh_box and any(_cham(bx, t) for t in gt + may + bd):
                        continue
                    if any(o["ma"] == m and _cham(bx, o["box"]) for o in out):
                        continue
                    out.append(_o(nhom, f"p{len(out)}", anh[m][6], aa, bx, s, "patch", gt, may, bd))
                    break
        return out

    O["F-"] = patch("F-", True, 20)
    O["G"] = patch("G", False, 25)

    # ---- T7: ảnh A / B có train-eligible không (leak_guard đọc bằng chứng)
    du = {}
    try:
        reg = LG.load_registry()
        lin = LG.lineage_bo_nhan()
    except LG.LeakGuardError as e:
        reg, lin, du["_loi"] = None, None, str(e)
    for o in O["A"] + O["B"]:
        if o["ma"] in du or reg is None:
            continue
        try:
            LG.check_train_images([o["ma"]], reg, lineage=lin)
            du[o["ma"]] = "train_eligible"
        except LG.LeakGuardError as e:
            du[o["ma"]] = f"{e.status}: {e}"

    chon = {g: chon_theo_video(O[g], LUOT1[g], SEED) for g in LUOT1}
    luot1 = [o for g in LUOT1 for o in chon[g]]
    out = {"loai": "ALN-EXP-045 v0.2 bước gom — 8 nhóm từ tệp đã lưu (không chạy model); lượt 1 chọn theo video seed 0",
           "nguon": {"A_F+": "runs/ALN-EXP-032/audit_tu_dong.json (pilot U2 seed 0, IoU 0,5)",
                     "C_E": "Q4 U2 seed 0 + gộp 0,5 sợi (như EXP-044 gv.buoc_q4), ghép IoU 0,3",
                     "B_E": "runs/STAGE1/lo_L01 mau_am.json · vet_sot.json", "PATCH": "pilot + Q4 mask dải cáp, vuông 4 sợi"},
           "co_san": {g: len(O[g]) for g in ("A", "B", "C", "D", "E", "F+", "F-", "G")},
           "luot1": {g: len(chon[g]) for g in LUOT1}, "du_train": du,
           "o_luot1": luot1, "o_con_lai": [o for g in O for o in O[g] if o not in luot1]}
    _w(RUNS / "o.json", out)
    (RUNS / "o.sha256").write_text(f"{_sha(RUNS / 'o.json')}  o.json\n", encoding="utf-8")
    print("có sẵn:", out["co_san"])
    print("lượt 1:", out["luot1"], "· BOX A+B+C =", sum(out["luot1"][g] for g in NHOM_T3), "· tổng", len(luot1))
    print("train-eligible A/B:", Counter(v.split(":")[0] for k, v in du.items() if not k.startswith("_")))


# ============================================================ crop + trang
def _crop_box(o, W, H):
    s = o["soi"]
    x, y, w, h = o["box"]
    cx, cy = x + w / 2, y + h / 2
    hw, hh = max(w / 2 + s, 1.5 * s), max(h / 2 + s, 1.5 * s)
    return int(max(0, cx - hw)), int(max(0, cy - hh)), int(min(W, cx + hw)), int(min(H, cy + hh))


def goc_khung(r, ti_le=0.25):
    """4 góc chữ L của hình chữ nhật r = [x0, y0, x1, y1] (độ dài cạnh góc = ti_le × cạnh ngắn) → 8 đoạn thẳng."""
    x0, y0, x1, y1 = r
    L = ti_le * min(x1 - x0, y1 - y0)
    return [(x0, y0, x0 + L, y0), (x0, y0, x0, y0 + L), (x1, y0, x1 - L, y0), (x1, y0, x1, y0 + L),
            (x0, y1, x0 + L, y1), (x0, y1, x0, y1 - L), (x1, y1, x1 - L, y1), (x1, y1, x1, y1 - L)]


def _ve_crops(o, k, out_dir, dc, khung_giua=False):
    from PIL import Image, ImageDraw
    im = Image.open(ANH / o["path"]).convert("RGB")
    W, H = im.size
    c = _crop_box(o, W, H)
    c1 = im.crop(c)
    lw = max(2, int(o["soi"] / 25))
    sh = lambda b: [b[0] - c[0], b[1] - c[1], b[0] + b[2] - c[0], b[1] + b[3] - c[1]]  # noqa: E731
    if khung_giua:                       # ALN-214: lượt 1 T5 chỉ đánh dấu vùng xét bằng 4 góc xám (không box màu)
        d1 = ImageDraw.Draw(c1)
        for ln in goc_khung(sh(o["box"])):
            d1.line(ln, fill=(200, 200, 200), width=lw)
    c1.save(out_dir / f"{k}_1.jpg", quality=92)
    c2 = im.crop(c)
    d = ImageDraw.Draw(c2)
    for b in o["bd"]:
        d.rectangle(sh(b), outline=(255, 150, 0), width=lw)
    for b in o["may"]:
        d.rectangle(sh(b), outline=(40, 120, 255), width=lw)
    for b in o["gt"]:
        d.rectangle(sh(b), outline=(0, 200, 60), width=lw)
    d.rectangle(sh(o["box"]), outline=(255, 0, 0), width=lw + 1)
    c2.save(out_dir / f"{k}_2.jpg", quality=92)
    x0, y0, x1, y1 = dc if dc else (0, 0, W, H)
    pad = int(o["soi"])
    x0, x1 = max(0, x0 - pad), min(W, x1 + pad)
    s = im.crop((x0, y0, x1, y1))
    r = 900 / s.height
    s1 = s.resize((max(1, int(s.width * r)), 900))
    s1.save(out_dir / f"{k}_s1.jpg", quality=85)
    s2 = s1.copy()
    ImageDraw.Draw(s2).rectangle([(c[0] - x0) * r, (c[1] - y0) * r, (c[2] - x0) * r, (c[3] - y0) * r], outline=(255, 0, 0), width=3)
    s2.save(out_dir / f"{k}_s2.jpg", quality=85)


def _dc(o):
    p = {"pilot": ROOT / "runs/ALN-EXP-019/dai_cap/dai_cap.json", "q4": ROOT / "runs/ALN-EXP-032/q4/dai_cap/dai_cap.json"}.get(o["bo"])
    if not p:
        return None
    return next((r.get("crop_xyxy") for r in _j(p)["anh"] if r["ma"] == o["ma"]), None)


def _sinh_trang(xs, out_dir, tien_to, ten_csv, seed=SEED, khung_giua=False):
    (out_dir / "crops").mkdir(parents=True, exist_ok=True)
    pub, bang = ma_hoa(xs, seed, tien_to)
    theo = {x["id_noi"]: x for x in xs}
    for p in pub:
        _ve_crops(theo[bang[p["k"]][1]], p["k"], out_dir / "crops", _dc(theo[bang[p["k"]][1]]), khung_giua)
    h = html_trang(pub, ten_csv)
    if khung_giua:
        h = h.replace("Lượt 1 — vùng này có vết thật không? (không box)", "Lượt 1 — vùng TRONG 4 GÓC XÁM có vết thật không? (chỉ chấm trong khung, không chấm cả ảnh cắt)")
    (out_dir / f"trang_{tien_to.lower()}.html").write_text(h, encoding="utf-8")
    _w(out_dir / "bang_ma.json", {"seed": seed, "bang": bang})          # mã → nhóm / id_noi — KHÔNG đưa vào html
    return pub, bang


def trang():
    o = _j(RUNS / "o.json")
    if _sha(RUNS / "o.json") != (RUNS / "o.sha256").read_text(encoding="utf-8").split()[0]:
        raise SystemExit("DỪNG: o.json lệch sha")
    pub, _ = _sinh_trang(o["o_luot1"], RUNS / "trang", "F", "f1_andy_v1")
    print(f"trang: {len(pub)} ô → {RUNS / 'trang' / 'trang_f.html'}")


def lap(csv_goc):
    """T5: 20–30 ô chọn có chủ đích (vet_chua_ve · vet_lech · bat_dinh · trung · phu_nhieu) + bù ngẫu nhiên → trang mới, mã mới L001…"""
    o = _j(RUNS / "o.json")
    bang = _j(RUNS / "trang" / "bang_ma.json")["bang"]
    nh = chon_lap_nhan(doc_csv(csv_goc))
    theo = {x["id_noi"]: x for x in o["o_luot1"]}
    uu =[k for k, v in sorted(nh.items()) if v["tang2"] in ("vet_chua_ve", "vet_lech", "trung", "phu_nhieu") or v["tang1"] == "bat_dinh"]
    rng = random.Random(SEED + 1)
    rng.shuffle(uu)
    con = [k for k in sorted(nh) if k not in uu and nh[k]["tang1"]]
    rng.shuffle(con)
    ks = (uu[:18] + con)[:25]
    xs = [dict(theo[bang[k][1]], id_noi=theo[bang[k][1]]["id_noi"]) for k in ks]
    pub, bl = _sinh_trang(xs, RUNS / "lap", "L", "f1_andy_lap", khung_giua=True)
    goc = {v[1]: k for k, v in bang.items()}
    _w(RUNS / "lap" / "map_lap.json", {k: goc[v[1]] for k, v in bl.items()})
    print(f"lặp: {len(pub)} ô → {RUNS / 'lap' / 'trang_l.html'} (gán sau ≥ 48 giờ từ CSV lượt chính)")


def buoc_tong_hop(csv_goc, csv_lap=None):
    o = _j(RUNS / "o.json")
    bang = _j(RUNS / "trang" / "bang_ma.json")["bang"]
    theo = {x["id_noi"]: x for x in o["o_luot1"]}
    meta = {k: theo[v[1]] for k, v in bang.items()}
    nh_goc = doc_csv(csv_goc)
    nh, sua = sua_theo_ghi_chu(nh_goc)
    dt = None
    if csv_lap:
        dt = dong_thuan(nh, doc_csv(csv_lap), _j(RUNS / "lap" / "map_lap.json"))
    k = tong_hop(meta, nh, dt)
    k_goc = tong_hop(meta, nh_goc, dt)
    k["truoc_sua_ghi_chu"] = {x: k_goc[x] for x in ("ket_luan", "ba_khoi", "T2a", "T2b", "T2c", "T3", "T4", "FN", "G")}
    k["sua_ghi_chu"] = {"n": len(sua), "ds": sua}
    k["the_ghi_chu"] = dem_ghi_chu(meta, nh_goc)
    du = o["du_train"]
    k["am_kho_F2"] = [meta[x]["id_noi"] for x in am_kho(meta, nh, lambda m: du.get(m["ma"]) == "train_eligible")]
    k["csv"] = {"goc": str(csv_goc), "goc_sha256": _sha(csv_goc), "lap": str(csv_lap) if csv_lap else None}
    _w(HERE / "ket_qua.json", k)
    ve_hinh(k)
    print(json.dumps({x: k[x] for x in ("ket_luan", "ba_khoi", "T1", "T2a", "T2b", "T2c", "T3", "T4", "FN", "G", "T5", "gio")}, ensure_ascii=False, indent=1))


def ve_hinh(k):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    FIG.mkdir(exist_ok=True)
    fig, ax = plt.subplots(1, 3, figsize=(13, 3.8), dpi=130)
    b = k["ba_khoi"]
    ten = ["rac_that", "hinh_hoc", "thuoc_thieu", "vet_dung", "bat_dinh"]
    ax[0].bar(ten, [b.get(t, 0) for t in ten], color=["#d62728", "#ff7f0e", "#9467bd", "#2ca02c", "#7f7f7f"])
    ax[0].set_title(f"Box máy bị xoá (n = {b['n']}) — 3 khối", fontsize=10)
    p = sorted(k["pareto"]["box"].items(), key=lambda x: -x[1])
    ax[1].bar([x for x, _ in p], [y for _, y in p], color="#d62728")
    ax[1].set_title("Pareto rác thật theo mã N (số box)", fontsize=10)
    t3 = k["T3"]["theo_nhom"]
    ax[2].bar(list(t3) + ["gộp"], [(_r(t3[g]) or 0) for g in t3] + [_r(k["T3"]["gop"]) or 0], color="#9467bd")
    ax[2].axhline(0.25, color="#999", ls="--", lw=1)
    ax[2].set_ylim(0, 1)
    ax[2].set_title("T3 — tỉ lệ 'thước chưa vẽ' theo nguồn (vạch 25 %)", fontsize=10)
    for a in ax:
        a.tick_params(axis="x", labelsize=8, rotation=30)
        for s in ("top", "right"):
            a.spines[s].set_visible(False)
    fig.suptitle(f"ALN-EXP-045 — kết luận: {k['ket_luan']}", fontsize=11, x=0.01, ha="left")
    plt.tight_layout()
    plt.savefig(FIG / "f1_tong_hop.png")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--buoc", required=True, choices=["gom", "trang", "lap", "tong_hop"])
    ap.add_argument("--csv")
    ap.add_argument("--csv_lap")
    a = ap.parse_args()
    if a.buoc == "gom":
        gom()
    elif a.buoc == "trang":
        trang()
    elif a.buoc == "lap":
        lap(Path(a.csv))
    else:
        buoc_tong_hop(Path(a.csv), Path(a.csv_lap) if a.csv_lap else None)
