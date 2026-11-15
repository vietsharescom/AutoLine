#!/usr/bin/env python3
"""Theo doi tien do (chep tu LVL scripts/progress.py — LVL QD 57; so ke thua docs/records/SO_KE_THUA.md): doc README EXP + FID trong repo + configs/pipeline_map.yaml -> SINH
  (1) khoi tu dong trong docs/records/reports/ALN-RPT-001_*/README.md (giua 2 dau AUTO)
  (2) docs/records/Andy_Note/Main reports/pipeline.html (canh so cai SO_CAI_AUTOLINE.md; Andy Tin #165)
  (3) khoi tu dong trong docs/records/reports/ALN-RPT-004_*/README.md (ke hoach tong: phase -> epic -> cong + ke_hoach + thu_tu FID / EXP — CT-015)
Khong ai sua tay 3 ban nay. So / phien ban / trang thai lay tu README; trang thai buoc + ghi chu lay tu pipeline_map.yaml.
  python scripts/progress.py            # sinh lai
  python scripts/progress.py --check    # chi kiem: loi -> ma thoat 1 (test_progress goi)
  python scripts/progress.py --plan     # in KE HOACH (viec chua xong) ra man hinh — lenh `start` goi
Kiem: EXP DONE ma bang §0 con "chua chay" / "(dien" · EXP / FID chua co trong ban do · ban do tro toi ma khong co tep · ban sinh cu
  · ke_hoach: trang_thai sai · tro toi buoc / EXP / FID khong co · viec chua xong thieu `ai` / `tiep_theo`
  · phases / epics (Andy tin #48): epic tro phase / ke_hoach khong co · kieu kiem cong la. Cong danh gia tu repo (plan / fid / exp / has / tay)
    -> epic XONG khi moi cong dat; phase QUA khi moi epic XONG (bang Phase -> Epic -> Cong trong RPT-001 + pipeline.html)."""
import html
import re
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import backlog as BL  # noqa: E402  backlog chuan ALN-nnn (ALN-RPT-006)

ROOT = Path(__file__).resolve().parent.parent
MAP = ROOT / "configs" / "pipeline_map.yaml"
RPT = next((ROOT / "docs" / "records" / "reports").glob("ALN-RPT-001_*"), None)
# Trang tien do HTML nam canh so cai du an (Andy Tin #165: "move link nay sang ...\Andy_Note\Main reports")
HTML_OUT = ROOT / "docs" / "records" / "Andy_Note" / "Main reports" / "pipeline.html"
RPT4 = next((ROOT / "docs" / "records" / "reports").glob("ALN-RPT-004_*"), None)
BEGIN = "<!-- AUTO:BEGIN — sinh bởi scripts/progress.py, không sửa tay -->"
END = "<!-- AUTO:END -->"
HEAD = re.compile(r"Version: (v[\d.]+) \| Status: (\w+).*?\| Date: (\d{4}-\d{2}-\d{2})")
STALE_RE = re.compile(r"chưa chạy|\(điền", re.I)
LINK = re.compile(r"\[([^\]]+)\]\([^)]+\)")
STATE = {"ok": ("✅", "đã làm, có số"), "mot_phan": ("⚠️", "một phần / số yếu"), "chua": ("❌", "chưa làm")}
PLAN_STATE = {"dang": ("▶", "đang làm"), "tiep": ("⏭", "làm tiếp"), "cho_andy": ("⏳", "chờ Andy"),
              "sau": ("…", "sau"), "xong": ("✅", "xong")}


def _clean(s, n=260):
    s = LINK.sub(r"\1", s).replace("**", "").replace("`", "").replace("\\|", "|").strip(" |")
    return s if len(s) <= n else s[: n - 1].rstrip() + "…"


def _row(sec, label):
    for line in sec.splitlines():
        if line.startswith(f"| {label} |"):
            return line.split("|", 2)[2].rsplit("|", 1)[0].strip()
    return None


def _section(text, num):
    m = re.search(rf"^## {num}\.(.*?)(?=^## \d)", text, re.M | re.S)
    return m.group(1) if m else ""


def read_doc(path, kind):
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    m = HEAD.search(lines[1]) if len(lines) > 1 else None
    code = path.parent.name[4:11] if kind == "EXP" else path.name[4:11]
    title = lines[0].lstrip("# ").split("—", 1)[-1].strip() if lines else ""
    d = {"code": code, "kind": kind, "title": _clean(title, 140), "version": m.group(1) if m else "?",
         "status": m.group(2) if m else "?", "date": m.group(3) if m else "", "summary": "", "stale_s0": False}
    if kind == "EXP":
        s0 = _section(text, 0)
        res = _row(s0, "Độ chính xác") or _row(s0, "Kết quả")
        if res and not STALE_RE.search(res):
            d["summary"] = _clean(res)
        else:
            s5 = _section(text, 5)
            first = next((l for l in s5.splitlines()[1:] if l.strip() and not l.startswith("|---")), "")
            d["summary"] = _clean(first) if first else _clean(res or "")
        d["stale_s0"] = d["status"] == "DONE" and bool(res) and bool(STALE_RE.search(res))
        s5 = _section(text + "\n## 9.", 5)
        m5 = KQ_RE.search(next((l for l in s5.splitlines()[1:] if l.strip()), ""))
        d["ket_qua"] = m5.group(0) if m5 else ""
    else:
        hl = re.search(r"(v[\d.]+) DONE vẫn hiệu lực", lines[1]) if len(lines) > 1 else None
        d["done_hieu_luc"] = hl.group(1) if hl else ""
        lam = next((l for l in lines[2:10] if "Làm ở:" in l), "")
        d["code_files"] = [f for p in re.findall(r"`([^`]+)`", lam.split("Làm ở:", 1)[1] if lam else "")
                           for f in _expand(p) if "/" in f and not f.endswith("/")]   # bỏ chữ trong `…` không phải tệp (vd `taxonomy`)
    return d


KQ_RE = re.compile(r"KHÔNG ĐẠT|INCONCLUSIVE|Chưa ĐẠT|ĐẠT")
BRACE = re.compile(r"\{([^{}]+)\}")


def _expand(p):
    """`src/{a,b}.py` -> [src/a.py, src/b.py]."""
    m = BRACE.search(p)
    if not m:
        return [p]
    return [x for v in m.group(1).split(",") for x in _expand(p[:m.start()] + v.strip() + p[m.end():])]


def collect():
    docs = {}
    for p in sorted((ROOT / "experiments").glob("ALN-EXP-*/README.md")):
        d = read_doc(p, "EXP")
        docs[d["code"]] = d
    for p in sorted((ROOT / "docs" / "features").glob("ALN-FID-*.md")):
        d = read_doc(p, "FID")
        docs[d["code"]] = d
    return docs


def problems(docs, pmap):
    out = [f"{c}: README DONE nhưng bảng §0 còn 'chưa chạy' / '(điền'" for c, d in sorted(docs.items()) if d["stale_s0"]]
    used = {c for t in pmap["tang"] for b in t["buoc"] for c in b["fid"] + b["exp"]}
    out += [f"{c}: chưa có trong configs/pipeline_map.yaml" for c in sorted(docs) if c not in used]
    out += [f"pipeline_map: {c} không có tệp" for c in sorted(used) if c not in docs]
    out += [f"pipeline_map: bước {b['id']} trang_thai '{b['trang_thai']}' sai" for t in pmap["tang"] for b in t["buoc"]
            if b["trang_thai"] not in STATE]
    steps = {b["id"] for t in pmap["tang"] for b in t["buoc"]}
    for k in pmap.get("ke_hoach", []):
        if k.get("trang_thai") not in PLAN_STATE:
            out.append(f"ke_hoach {k.get('id')}: trang_thai '{k.get('trang_thai')}' sai")
        out += [f"ke_hoach {k.get('id')}: bước {s} không có" for s in k.get("buoc", []) if s not in steps]
        out += [f"ke_hoach {k.get('id')}: {c} không có tệp" for c in k.get("lien_quan", []) if c not in docs]
        if k.get("trang_thai") != "xong" and not (k.get("ai") and k.get("tiep_theo")):
            out.append(f"ke_hoach {k.get('id')}: việc chưa xong phải có `ai` + `tiep_theo`")
    return out + epic_problems(pmap) + order_problems(pmap) + qt_problems(docs, pmap)


# ---- QUY TRINH TUNG BUOC (Andy 2026-10-31): buoc -> FID (viet / duyet / code / nghiem thu) -> EXP (chay / ket qua) -> buoc ke ----
QT_STATE = {"xong": ("✅", "XONG", "ok"), "dang": ("▶", "một phần", "mot_phan"), "chua": ("…", "chưa", "chua")}


def qt_problems(docs, pmap):
    qt = pmap.get("quy_trinh")
    if not qt:
        return []
    used = {c for s in qt for c in s.get("fid", []) + s.get("exp", [])}
    out = [f"{c}: chưa có trong quy_trinh (pipeline_map.yaml)" for c in sorted(docs) if c not in used]
    dl = pmap.get("dang_lam") or {}
    if dl and dl.get("buoc") not in {s["so"] for s in qt}:
        out.append(f"dang_lam: bước {dl.get('buoc')} không có trong quy_trinh")
    jo = [o["id"] for sl in pmap.get("james_luu_do", []) for o in sl.get("o", [])]
    if jo:
        jd = {j for s in qt for j in s.get("j", [])}
        out += [f"lưu đồ James: ô {j} chưa gắn bước nào trong quy_trinh" for j in jo if j not in jd]
        out += [f"quy_trinh: ô {j} không có trong james_luu_do" for j in sorted(jd - set(jo))]
    return out


def build_james_html(docs, pmap, root=None):
    """Luu do goc James danh so J01…: moi o -> buoc cua minh + trang thai buoc (mau)."""
    e = html.escape
    sl = pmap.get("james_luu_do") or []
    if not sl:
        return ""
    steps = quy_trinh(docs, pmap, root)
    by_j = {}
    for s in steps:
        for j in s.get("j", []):
            by_j.setdefault(j, []).append(s)
    out = ['<h3 style="margin:14px 0 6px">Lưu đồ gốc James — đánh số từng ô (J01…)</h3><div class="flow">']
    for x in sl:
        boxes = []
        for o in x.get("o", []):
            ss = by_j.get(o["id"], [])
            st = "xong" if ss and all(s["trang_thai"] == "xong" for s in ss) else ("dang" if any(s["trang_thai"] != "chua" for s in ss) else "chua")
            buoc = " · ".join(f"→ bước {s['so']}" for s in ss) or "→ chưa gắn bước"
            boxes.append(f'<div class="fbox flow-{st}"><b>{e(o["id"])} · {e(o["ten"])}</b>'
                         f'<span class="st">{e(o.get("mo_ta", ""))}</span><div class="nhanh">{e(buoc)}</div></div>')
        out.append(f'<div class="lane"><h3>{e(x["slide"])}</h3><div class="boxes">{"".join(boxes)}</div></div>')
    out.append('<div class="counts">Mỗi ô = một ô trên slide gốc James (docs/records/source/20261009_james_slides/), đánh số J01… theo thứ tự đọc. '
               'Màu = trạng thái bước của mình gắn với ô đó. Bước không có ô J = bước THÊM.</div></div>')
    return "".join(out)


def _fid_cell(c, docs, root, over, names=None):
    names = names or {}
    d = docs.get(c)
    if d is None:
        return {"ma": c, "ten": names.get(c, ""), "viet": False, "duyet": "chưa viết", "code": (0, 0), "nghiem_thu": False}
    files = over.get(c) or d.get("code_files", [])
    st = d.get("status", "?")
    duyet = {"DONE": "đã duyệt", "APPROVED": "đã duyệt", "DRAFT": "chờ duyệt"}.get(st, st)
    cu = d.get("done_hieu_luc", "")
    if cu:
        duyet = f"bản mới chờ duyệt ({cu} DONE hiệu lực)"
    return {"ma": c, "ten": d.get("title", ""), "viet": True, "version": d.get("version", "?"), "status": st, "duyet": duyet,
            "code": (sum((Path(root) / f).exists() for f in files), len(files)), "nghiem_thu": st == "DONE" or bool(cu)}


def _exp_cell(c, docs, names=None):
    d = docs.get(c)
    if d is None:
        return {"ma": c, "ten": (names or {}).get(c, ""), "viet": False, "status": "", "chay": False, "ket_qua": ""}
    st = d.get("status", "?")
    return {"ma": c, "ten": d.get("title", ""), "viet": True, "version": d.get("version", "?"), "status": st,
            "chay": st == "DONE", "ket_qua": d.get("ket_qua", "") if st == "DONE" else ""}


def quy_trinh(docs, pmap, root=None):
    """Moi buoc -> o FID / EXP tinh tu ho so. XONG = moi FID DONE + moi EXP DONE (hoac xong_tay co bang chung)."""
    root = root or ROOT
    over = pmap.get("code_tep") or {}
    out = []
    for s in pmap.get("quy_trinh", []):
        names = pmap.get("ten_chua_viet") or {}
        f = [_fid_cell(c, docs, root, over, names) for c in s.get("fid", [])]
        x = [_exp_cell(c, docs, names) for c in s.get("exp", [])]
        if s.get("xong_tay") or ((f or x) and all(i["nghiem_thu"] for i in f) and all(i["chay"] for i in x)):
            tt = "xong"
        elif any(i["viet"] for i in f + x):
            tt = "dang"
        else:
            tt = "chua"
        out.append({**s, "fid": f, "exp": x, "trang_thai": tt})
    return out


FLOW_CSS = (".flow{display:grid;gap:10px;margin:12px 0 18px}.lane{border:1px solid var(--line);border-radius:10px;padding:8px 10px;background:var(--panel)}"
            ".lane h3{margin:0 0 6px;font-size:.8rem;color:var(--muted);font-weight:600}.boxes{display:flex;flex-wrap:wrap;align-items:stretch;gap:6px}"
            ".fbox{border-radius:8px;padding:6px 9px;min-width:120px;max-width:190px;font-size:.78rem;border:1px solid var(--line)}"
            ".fbox b{display:block}.fbox .st{font-size:.7rem}.flow-ok{background:var(--ok-bg)}.flow-dang{background:var(--part-bg)}"
            ".flow-chua{background:var(--no-bg)}.flow-cur{outline:3px solid var(--accent)}.arr{align-self:center;color:var(--muted)}"
            ".them{border-style:dashed}.nhanh{font-size:.7rem;color:var(--muted);margin-top:4px}")


def build_flow_html(docs, pmap, root=None):
    """Luu do pipeline: lan (slide James / chuan bi) -> o buoc, mau theo trang thai, o dang lam vien dam."""
    e = html.escape
    steps = quy_trinh(docs, pmap, root)
    if not steps:
        return ""
    cur = (pmap.get("dang_lam") or {}).get("buoc")
    lanes = []
    for s in steps:
        if not lanes or lanes[-1][0] != s.get("lan", ""):
            lanes.append((s.get("lan", ""), []))
        lanes[-1][1].append(s)
    out = [f"<style>{FLOW_CSS}</style><div class=\"flow\">"]
    for lan, ss in lanes:
        boxes = []
        for s in ss:
            k = QT_STATE[s["trang_thai"]]
            cls = f'fbox flow-{s["trang_thai"]}' + (" flow-cur" if s["so"] == cur else "") + (" them" if str(s.get("james", "")).startswith("thêm") else "")
            nh = f'<div class="nhanh">{e(str(s["nhanh"]))}</div>' if s.get("nhanh") else ""
            jt = " ".join(s.get("j", [])) or "THÊM"
            boxes.append(f'<div class="{cls}"><b>{e(str(s["so"]))}. {e(str(s.get("ngan") or s["ten"]))}</b><span class="code">{e(jt)}</span><br>'
                         f'<span class="st">{k[0]} {k[1]} · {e(str(s.get("epic", "")))} · {e(str(s.get("james", "")))[:40]}</span>{nh}</div>')
        out.append(f'<div class="lane"><h3>{e(lan)}</h3><div class="boxes">{"<span class=arr>→</span>".join(boxes)}</div></div>')
    out.append('<div class="counts">Viền đứt = bước thêm ngoài slide James (có nguồn QĐ) · viền đậm = đang làm · '
               'xanh XONG · vàng một phần · đỏ chưa</div></div>')
    return "".join(out)


TN_CSS = ".flow-xong{background:var(--ok-bg)}.tn-kq{font-size:.72rem;margin-top:3px}"


def build_thu_nghiem_html(docs, pmap):
    """Kế hoạch thử nghiệm — đã tới đâu (Andy phiên 19): làn → ô; ô có `exp` lấy trạng thái từ README (DONE xong · có README dang · chưa có chua),
    ô không có EXP dùng `trang_thai` khai trong pipeline_map.yaml `thu_nghiem` (xong / dang / chua). Ô `dang_lam` viền đậm."""
    tn = pmap.get("thu_nghiem") or {}
    if not tn.get("lan"):
        return ""
    e = html.escape
    nhan = {"xong": "✅ XONG", "dang": "▶ đang / một phần", "chua": "… chưa"}
    out = [f'<section><h2>▶ {e(str(tn.get("tieu_de", "Kế hoạch thử nghiệm")))}</h2>',
           f'<div class="counts">{e(str(tn.get("ghi_chu", "")))}</div><style>{FLOW_CSS}{TN_CSS}</style><div class="flow">']
    for lan in tn["lan"]:
        boxes = []
        for b in lan.get("buoc", []):
            if b.get("exp"):
                c = _exp_cell(b["exp"], docs)
                tt = "xong" if c["chay"] else ("dang" if c["viet"] else "chua")
                ma = f'{b["exp"]} {c.get("status", "")}'.strip()
            else:
                tt, ma = b.get("trang_thai", "chua"), b.get("aln", "")
            cls = f"fbox flow-{tt}" + (" flow-cur" if b.get("ma") == tn.get("dang_lam") else "")
            kq = f'<div class="tn-kq">{e(str(b["ket_qua"]))}</div>' if b.get("ket_qua") else ""
            boxes.append(f'<div class="{cls}"><b>{e(str(b.get("ma", "")))} · {e(str(b.get("ten", "")))}</b>'
                         f'<span class="code">{e(str(ma))}</span><br><span class="st">{nhan[tt]}</span>{kq}</div>')
        out.append(f'<div class="lane"><h3>{e(str(lan.get("ten", "")))}</h3><div class="boxes">{"<span class=arr>→</span>".join(boxes)}</div></div>')
    out.append('<div class="counts">Xanh = README DONE / xong · vàng = đang làm hoặc có README chưa DONE · đỏ = chưa · viền đậm = việc kế. '
               'Nguồn: configs/pipeline_map.yaml `thu_nghiem` + README EXP; chi tiết: docs/records/Andy_Note/ke_hoach_thu_nghiem_sau_LVL.md §00 / §00e.</div></div></section>')
    return "".join(out)


def _yn(ok, yes, no, part=False):
    cls = "ok" if ok else ("mot_phan" if part else "chua")
    return f'<span class="pill {cls}">{html.escape(yes if ok else no)}</span>'


def build_quy_trinh_html(docs, pmap, root=None):
    e = html.escape
    steps = quy_trinh(docs, pmap, root)
    if not steps:
        return ""
    dl = pmap.get("dang_lam") or {}
    items = {}
    if BL.SRC.exists():
        try:
            items = BL.compute(BL.load(), docs, root or ROOT)
        except Exception:                          # trang van sinh duoc khi backlog loi; loi backlog bao o BL.problems
            items = {}
    parts = ['<section><h2>▶ Quy trình từng bước — bám 3 slide James</h2><div class="counts">Mỗi bước: FID (đã viết? đã duyệt? '
             'có tệp code? nghiệm thu DONE?) → thí nghiệm (đã chạy? ĐẠT?) → xong mới sang bước kế. Máy tính từ hồ sơ, không sửa tay. '
             'Quy trình: ALN-REF-012 · QĐ 54 · báo cáo ALN-RPT-008.</div>', build_flow_html(docs, pmap, root), build_james_html(docs, pmap, root)]
    if dl:
        parts.append(f'<div class="tbl"><table><tbody><tr class="mot_phan"><td class="step">ĐANG LÀM</td><td>'
                     f'<b>Bước {e(str(dl.get("buoc")))}</b> · <span class="code">{e(str(dl.get("ma", "")))}</span> · {e(str(dl.get("viec", "")))}'
                     f'<p class="exp"><b>Còn thiếu:</b> {e(str(dl.get("thieu", "—")))}</p>'
                     f'<p class="exp"><b>Sẽ làm:</b> {e(str(dl.get("se_lam", "—")))}</p></td></tr></tbody></table></div>')
    parts.append('<div class="tbl"><table><thead><tr><th>Bước</th><th>James</th><th>Trạng thái</th><th>FID: viết · duyệt · code · nghiệm thu</th>'
                 '<th>Thí nghiệm: chạy · kết quả</th><th>Việc backlog</th></tr></thead><tbody>')
    for s in steps:
        k = QT_STATE[s["trang_thai"]]
        cur = ' style="outline:2px solid var(--accent)"' if dl.get("buoc") == s["so"] else ""
        fr = []
        for f in s["fid"]:
            if not f["viet"]:
                fr.append(f'<p class="exp"><span class="code">{e(f["ma"])}</span> {_yn(False, "", "chưa viết")}'
                          f'<br><span class="st">{e(f["ten"])}</span></p>')
                continue
            n, m = f["code"]
            code = _yn(m > 0 and n == m, f"code {n}/{m}", f"code {n}/{m}" if m else "code —", part=0 < n < m)
            fr.append(f'<p class="exp"><span class="code">{e(f["ma"])}</span> <span class="st">{e(f["version"])} {e(f["status"])}</span> '
                      f'{_yn(True, "viết", "")} {_yn(f["duyet"] == "đã duyệt", "duyệt", f["duyet"])} {code} '
                      f'{_yn(f["nghiem_thu"], "nghiệm thu", "chưa nghiệm thu")}<br><span class="st">{e(f["ten"])}</span></p>')
        xr = []
        for x in s["exp"]:
            if not x["viet"]:
                xr.append(f'<p class="exp"><span class="code">{e(x["ma"])}</span> {_yn(False, "", "chưa viết")}'
                          f'<br><span class="st">{e(x["ten"])}</span></p>')
                continue
            kq = x["ket_qua"]
            # KHÔNG ĐẠT = thí nghiệm đã chạy xong, có kết luận (giả thuyết bị bác) — không phải bước lỗi, không chặn bước (Andy #656)
            res = (_yn(kq == "ĐẠT", kq, (kq + " · đã kết luận, không chặn bước") if kq == "KHÔNG ĐẠT" else (kq or "?"),
                       part=kq in ("INCONCLUSIVE", "Chưa ĐẠT", "KHÔNG ĐẠT")) if x["chay"]
                   else _yn(False, "", "chưa chạy" + (" · chờ duyệt README" if x["status"] == "DRAFT" else ""), part=x["status"] == "APPROVED"))
            xr.append(f'<p class="exp"><span class="code">{e(x["ma"])}</span> <span class="st">{e(x["version"])} {e(x["status"])}</span> {res}'
                      f'<br><span class="st">{e(x["ten"])}</span></p>')
        if s.get("xong_tay"):
            xr.append(f'<p class="exp">{_yn(True, "có bằng chứng", "")} {e(str(s["xong_tay"]))}</p>')
        vc = "<br>".join(f'<span class="code">{e(v)}</span> <span class="st">{e(items.get(v, {}).get("st", "?"))}</span>'
                         for v in s.get("viec", [])) or "—"
        cg = f'<br><span class="st">Cổng sang bước kế: {e(str(s["cong"]))}</span>' if s.get("cong") else ""
        parts.append(f'<tr class="{k[2]}"{cur}><td class="step">{e(str(s["so"]))}. {e(s["ten"])}<br><span class="st">{e(str(s.get("epic", "")))}</span>{cg}</td>'
                     f'<td class="note"><span class="code">{e(" ".join(s.get("j", [])) or "THÊM")}</span><br>{e(str(s.get("james", "")))}</td><td><span class="pill {k[2]}">{k[0]} {k[1]}</span></td>'
                     f'<td>{"".join(fr) or "—"}</td><td>{"".join(xr) or "—"}</td><td>{vc}</td></tr>')
    parts.append("</tbody></table></div></section>")
    return "".join(parts)


CODE_RE = re.compile(r"^(FID|EXP)-\d{3}$")


def order_problems(pmap):
    """thu_tu (CT-015): ma dung dang · khong trung · epic co · moi ma fid: / exp: o cong epic phai co trong thu_tu."""
    if "thu_tu" not in pmap:
        return []
    out, eps = [], {e.get("id") for e in pmap.get("epics", [])}
    mas = [x.get("ma") for x in pmap["thu_tu"]]
    for x in pmap["thu_tu"]:
        if not CODE_RE.match(str(x.get("ma"))):
            out.append(f"thu_tu: mã '{x.get('ma')}' sai dạng FID-NNN / EXP-NNN")
        if x.get("epic") not in eps:
            out.append(f"thu_tu {x.get('ma')}: epic '{x.get('epic')}' không có")
    out += [f"thu_tu: {m} trùng" for m in sorted({m for m in mas if mas.count(m) > 1})]
    for e in pmap.get("epics", []):
        for c in e.get("cong", []):
            kind, _, arg = c.get("kiem", "").partition(":")
            if kind in ("fid", "exp") and arg not in mas:
                out.append(f"epic {e.get('id')}: cổng {arg} chưa có trong thu_tu")
    return out


GATE_KINDS = ("plan", "fid", "exp", "has", "file", "tay")
NO_DOCS = "chưa có hồ sơ FID / EXP nào"


def gate(g, docs, pmap, root=None):
    """Danh gia 1 cong -> (dat: bool, bang_chung: str). Chi doc repo (khong doc data/ ngoai git) de ket qua on dinh."""
    root = root or ROOT
    k = g.get("kiem", "")
    if k == "tay":
        return bool(g.get("dat")), (g.get("xac_nhan") or "chờ người xác nhận")
    kind, _, arg = k.partition(":")
    if kind == "plan":
        st = next((x.get("trang_thai") for x in pmap.get("ke_hoach", []) if x.get("id") == arg), None)
        return st == "xong", f"ke_hoach {arg}: {st}"
    if kind in ("fid", "exp"):
        d = docs.get(arg)
        return (d is not None and d["status"] == "DONE"), (f"{arg} {d['version']} {d['status']}" if d else f"{arg} chưa có tệp")
    if kind == "has":
        path, _, txt = arg.partition("|")
        p = root / path
        return (p.exists() and txt in p.read_text(encoding="utf-8")), path
    if kind == "file":
        return (root / arg).exists(), arg
    return False, f"kiểu kiểm '{kind}' lạ"


def epic_status(pmap, docs, root=None):
    """-> list phase: {id, ten, qua, epics: [{id, ten, xong, n_dat, n, cong: [(tieu_chi, dat, bang_chung)]}]}"""
    out = []
    for ph in pmap.get("phases", []):
        eps = []
        for e in [x for x in pmap.get("epics", []) if x.get("phase") == ph["id"]]:
            cs = [(c["tieu_chi"],) + gate(c, docs, pmap, root) for c in e.get("cong", [])]
            n_dat = sum(c[1] for c in cs)
            eps.append({"id": e["id"], "ten": e["ten"], "cong": cs, "n_dat": n_dat, "n": len(cs), "xong": bool(cs) and n_dat == len(cs)})
        out.append({"id": ph["id"], "ten": ph["ten"], "slide": ph.get("slide", ""), "epics": eps,
                    "qua": bool(eps) and all(x["xong"] for x in eps)})
    return out


def epic_problems(pmap):
    out, phs, plan = [], {p["id"] for p in pmap.get("phases", [])}, {k.get("id") for k in pmap.get("ke_hoach", [])}
    for e in pmap.get("epics", []):
        if e.get("phase") not in phs:
            out.append(f"epic {e.get('id')}: phase '{e.get('phase')}' không có")
        out += [f"epic {e.get('id')}: ke_hoach {x} không có" for x in e.get("ke_hoach", []) if x not in plan]
        out += [f"epic {e.get('id')}: kiểu kiểm cổng '{c.get('kiem')}' lạ" for c in e.get("cong", [])
                if c.get("kiem", "").partition(":")[0] not in GATE_KINDS]
        if not e.get("cong"):
            out.append(f"epic {e.get('id')}: chưa có cổng")
    return out


def open_plan(pmap):
    return [k for k in pmap.get("ke_hoach", []) if k["trang_thai"] != "xong"]


def counts(docs):
    fid = [d for d in docs.values() if d["kind"] == "FID"]
    exp = [d for d in docs.values() if d["kind"] == "EXP"]
    by = lambda L, s: sum(d["status"] == s for d in L)  # noqa: E731
    return {"fid": len(fid), "fid_ok": by(fid, "APPROVED"), "exp": len(exp), "exp_done": by(exp, "DONE"),
            "exp_appr": by(exp, "APPROVED"), "exp_draft": by(exp, "DRAFT"), "exp_sup": by(exp, "SUPERSEDED"),
            "date": max((d["date"] for d in docs.values() if d["date"]), default="")}


def build_md(docs, pmap):
    c = counts(docs)
    out = [BEGIN, "", f"### Tổng (tự đếm từ README — {('đến ' + c['date']) if c['date'] else NO_DOCS})",
           f"Hồ sơ tìm thấy: **{c['fid']} FID** (`docs/features/ALN-FID-*.md`) · **{c['exp']} EXP** (`experiments/ALN-EXP-*/README.md`). "
           f"FID: **{c['fid_ok']} / {c['fid']} APPROVED** · EXP: **{c['exp_done']} DONE** · {c['exp_appr']} APPROVED (đang chạy) · "
           f"{c['exp_draft']} DRAFT · {c['exp_sup']} SUPERSEDED. **APPROVED = được bắt đầu; nghiệm thu = DONE** (cổng epic chỉ tính DONE).", ""]
    if pmap.get("phases"):
        out += ["### Tiến độ Phase → Epic → Cổng (configs/pipeline_map.yaml `phases` / `epics`; cổng tự đánh giá từ repo)",
                "Epic XONG khi mọi cổng ✅ · Phase QUA khi mọi epic trong phase XONG · làm song song được, nhưng chưa qua cổng thì không tính sang phase sau.", "",
                "| Phase | Epic | Cổng đạt | Trạng thái | Cổng còn thiếu |", "|---|---|---|---|---|"]
        for ph in epic_status(pmap, docs):
            for i, ep in enumerate(ph["epics"]):
                pcol = f"**{ph['id']}** {ph['ten']} — {'✅ QUA' if ph['qua'] else '⏳ chưa qua'}" if i == 0 else ""
                thieu = "<br>".join(f"❌ {t} ({b})" for t, ok, b in ep["cong"] if not ok) or "—"
                st = "✅ XONG" if ep["xong"] else ("▶ một phần" if ep["n_dat"] else "… chưa")
                out.append(f"| {pcol} | **{ep['id']}** {ep['ten']} | {ep['n_dat']} / {ep['n']} | {st} | {thieu.replace('|', '/')} |")
        out.append("")
    out += _plan_rows(pmap)
    for t in pmap["tang"]:
        n = {k: sum(b["trang_thai"] == k for b in t["buoc"]) for k in STATE}
        out += [f"### {t['ten']}", f"✅ {n['ok']} · ⚠️ {n['mot_phan']} · ❌ {n['chua']} bước", "",
                "| Bước | | FID | Thí nghiệm — số chính (tự lấy từ README) | Còn thiếu / ghi chú |", "|---|---|---|---|---|"]
        for b in t["buoc"]:
            fid = " · ".join(f"{x} {docs[x]['version']} {docs[x]['status']}" for x in b["fid"] if x in docs) or "—"
            exps = "<br>".join(f"**{x}** {docs[x]['version']} {docs[x]['status']}: {docs[x]['summary']}".replace("|", "/")
                               for x in b["exp"] if x in docs) or "—"
            out.append(f"| {b['ten']} | {STATE[b['trang_thai']][0]} | {fid} | {exps} | {b['thieu'].replace('|', '/')} |")
        out.append("")
    out.append(END)
    return "\n".join(out)


def _plan_rows(pmap):
    if not pmap.get("ke_hoach"):
        return []
    out = [f"### Kế hoạch — việc tiếp (configs/pipeline_map.yaml `ke_hoach`, cập nhật {pmap.get('ke_hoach_ngay', '?')})",
           "| # | Việc | | Ai | Bước tiếp theo / điều kiện | Liên quan |", "|---|---|---|---|---|---|"]
    for k in pmap["ke_hoach"]:
        rel = " · ".join(k.get("lien_quan", []) + k.get("buoc", [])) or "—"
        out.append(f"| {k['id']} | {k['viec']} | {PLAN_STATE[k['trang_thai']][0]} {PLAN_STATE[k['trang_thai']][1]} | "
                   f"{k.get('ai', '—')} | {k.get('tiep_theo', '—')} | {rel} |".replace("\n", " "))
    return out + [""]


def build_plan_md(docs, pmap):
    """Khoi tu dong cua ALN-RPT-004 (CT-015): phase -> epic -> tung cong · ke_hoach · thu_tu FID / EXP kem hien trang tu README."""
    out = [BEGIN, "", "Tự sinh từ `configs/pipeline_map.yaml` (`phases` / `epics` / `ke_hoach` / `thu_tu`) + README FID / EXP — "
           "chạy `python scripts/progress.py` (hook SessionStart · `start` 5b · `end` 4b). Sửa YAML, không sửa khối này.", ""]
    if pmap.get("phases"):
        out += ["### Phase → Epic → Cổng (hiện trạng)", "| Phase | Epic | Cổng | | Bằng chứng |", "|---|---|---|---|---|"]
        for ph in epic_status(pmap, docs):
            head = f"**{ph['id']}** {ph['ten']} — {'✅ QUA' if ph['qua'] else '⏳ chưa qua'}"
            for i, ep in enumerate(ph["epics"]):
                ecol = f"**{ep['id']}** {ep['ten']} ({ep['n_dat']} / {ep['n']}{' ✅' if ep['xong'] else ''})"
                for j, (t, ok, b) in enumerate(ep["cong"]):
                    out.append(f"| {head if i == 0 and j == 0 else ''} | {ecol if j == 0 else ''} | {t} | {'✅' if ok else '❌'} | {b} |"
                               .replace("\n", " "))
        out.append("")
    out += _plan_rows(pmap)
    if pmap.get("thu_tu"):
        out += ["### Thứ tự viết FID / EXP (`thu_tu` — cùng số = song song)", "| # | Mã | Nội dung | Epic | Cần trước | Hiện trạng |",
                "|---|---|---|---|---|---|"]
        for x in sorted(pmap["thu_tu"], key=lambda x: x.get("n", 0)):
            d = docs.get(x["ma"])
            st = f"{d['version']} {d['status']}" if d else "chưa có tệp"
            out.append(f"| {x.get('n', '')} | ALN-{x['ma']} | {x.get('viec', '')} | {x.get('epic', '')} | {x.get('can_truoc', '—')} | {st} |")
        out.append("")
    out.append(END)
    return "\n".join(out)


CSS = """
:root{--bg:#f6f7f5;--panel:#ffffff;--fg:#1d2420;--muted:#5d6a63;--line:#d9dfdb;--accent:#2f6f5e;
--ok:#2e7d4f;--ok-bg:#e3f2e8;--part:#9a6a00;--part-bg:#fbf0d6;--no:#a33a32;--no-bg:#f8e1df;
--body:"Be Vietnam Pro",system-ui,sans-serif;--mono:"JetBrains Mono",ui-monospace,monospace}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--bg:#121715;--panel:#1a211e;--fg:#e4ebe7;--muted:#9aa8a0;
--line:#2c3631;--accent:#7cc4ad;--ok:#7fd3a0;--ok-bg:#1f3a2a;--part:#e6c070;--part-bg:#3a3018;--no:#f0958c;--no-bg:#3d2220;color-scheme:dark}}
:root[data-theme="dark"]{--bg:#121715;--panel:#1a211e;--fg:#e4ebe7;--muted:#9aa8a0;--line:#2c3631;--accent:#7cc4ad;
--ok:#7fd3a0;--ok-bg:#1f3a2a;--part:#e6c070;--part-bg:#3a3018;--no:#f0958c;--no-bg:#3d2220;color-scheme:dark}
body{background:var(--bg);color:var(--fg);font-family:var(--body);font-size:14px;line-height:1.5}
.wrap{max-width:1180px;margin:0 auto;padding-block:24px 48px;padding-left:max(16px,env(safe-area-inset-left,0px));
padding-right:max(16px,env(safe-area-inset-right,0px));display:grid;gap:28px}
h1{font-size:1.6rem;margin:0;text-wrap:balance}h2{font-size:1.15rem;margin:0;text-wrap:balance}
.sub{color:var(--muted);margin:4px 0 0}.code{font-family:var(--mono);font-size:.82rem}
.tiles{display:flex;flex-wrap:wrap;gap:12px}.tile{background:var(--panel);border:1px solid var(--line);border-radius:8px;
padding:12px 16px;min-width:150px;flex:1}.tile b{display:block;font-size:1.5rem;font-variant-numeric:tabular-nums}
.tile span{color:var(--muted);font-size:.8rem;letter-spacing:.02em}
section{display:grid;gap:10px}.counts{color:var(--muted);font-size:.85rem}
.tbl{overflow-x:auto;background:var(--panel);border:1px solid var(--line);border-radius:8px}
table{border-collapse:collapse;width:100%;min-width:760px}th,td{text-align:left;vertical-align:top;padding:9px 12px;border-top:1px solid var(--line)}
th{font-size:.75rem;text-transform:uppercase;letter-spacing:.05em;color:var(--muted);border-top:0}
td.step{font-weight:600;min-width:170px}.pill{display:inline-block;padding:2px 9px;border-radius:999px;font-size:.75rem;font-weight:600;white-space:nowrap}
.ok{color:var(--ok);background:var(--ok-bg)}.mot_phan{color:var(--part);background:var(--part-bg)}.chua{color:var(--no);background:var(--no-bg)}
tr.chua td.step{box-shadow:inset 3px 0 0 var(--no)}tr.mot_phan td.step{box-shadow:inset 3px 0 0 var(--part)}tr.ok td.step{box-shadow:inset 3px 0 0 var(--ok)}
.exp{margin:0 0 6px}.exp:last-child{margin:0}.st{font-family:var(--mono);font-size:.75rem;color:var(--muted)}
.note{color:var(--muted)}footer{color:var(--muted);font-size:.8rem}
a:focus-visible{outline:2px solid var(--accent)}
"""


def build_html(docs, pmap):
    e = html.escape
    c = counts(docs)
    parts = ['<title>AutoLine Pipeline Map</title><meta name="claude:viewport-fit-sides" content="cover">',
             '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="stylesheet" href="https://fonts.googleapis.com/'
             'css2?family=Be+Vietnam+Pro:wght@400;600;700&family=JetBrains+Mono:wght@400;600&display=swap">',
             f"<style>{CSS}</style>", '<div class="wrap"><header><h1>Tiến độ AutoLine — backlog chuẩn</h1>',
             f'<p class="sub">Sinh tự động từ README thí nghiệm / FID trong repo (scripts/progress.py) — '
             f'{("dữ liệu đến " + e(c["date"])) if c["date"] else e(NO_DOCS)} · tìm thấy {c["fid"]} FID / {c["exp"]} EXP · '
             'APPROVED = được bắt đầu, DONE = nghiệm thu.</p></header>',
             '<div class="tiles">'
             f'<div class="tile"><b>{c["fid_ok"]} / {c["fid"]}</b><span>FID APPROVED</span></div>'
             f'<div class="tile"><b>{c["exp_done"]}</b><span>thí nghiệm DONE</span></div>'
             f'<div class="tile"><b>{c["exp_appr"]}</b><span>đang chạy (APPROVED)</span></div>'
             f'<div class="tile"><b>{c["exp_draft"]}</b><span>DRAFT chưa chạy</span></div></div>']
    parts.append(build_quy_trinh_html(docs, pmap))
    parts.append(build_thu_nghiem_html(docs, pmap))
    if BL.SRC.exists():                            # QĐ 55: bảng cũ (cổng epic, kế hoạch A / N / F0, bước cũ) bỏ khỏi trang — còn ở RPT-001 / RPT-004
        parts.append(BL.build_html(BL.load(), docs))
    if not BL.SRC.exists():
        parts += _old_sections(docs, pmap)
    parts.append('<footer>Nguồn: configs/pipeline_map.yaml (quy_trinh, james_luu_do, dang_lam) + configs/backlog.yaml + README từng EXP / FID '
                 '(phiên bản, trạng thái, số chính). Không sửa trang này bằng tay — chạy lại scripts/progress.py. Bảng cũ: ALN-RPT-001 / RPT-004.</footer></div>')
    return "\n".join(parts) + "\n"


def _old_sections(docs, pmap):
    """Bang cu (du an chua co backlog — khuon moi): cong Phase -> Epic, ke hoach, buoc tang."""
    e = html.escape
    parts = []
    if pmap.get("phases"):
        st = epic_status(pmap, docs)
        n_ep = sum(len(p["epics"]) for p in st)
        n_xong = sum(x["xong"] for p in st for x in p["epics"])
        n_c = sum(x["n"] for p in st for x in p["epics"])
        n_cd = sum(x["n_dat"] for p in st for x in p["epics"])
        parts.append(f'<section><h2>Tiến độ Phase → Epic → Cổng</h2><div class="counts">{n_xong} / {n_ep} epic xong · {n_cd} / {n_c} cổng đạt · '
                     'epic XONG khi mọi cổng đạt; phase QUA khi mọi epic trong phase xong</div>')
        for ph in st:
            cls = "ok" if ph["qua"] else ""
            parts.append(f'<div class="tbl"><table><thead><tr><th colspan="4">{e(ph["id"])} · {e(ph["ten"])} '
                         f'<span class="pill {cls}">{"✅ QUA" if ph["qua"] else "⏳ chưa qua"}</span> <span class="st">{e(ph["slide"])}</span></th></tr>'
                         '<tr><th>Epic</th><th>Cổng đạt</th><th>Trạng thái</th><th>Cổng (✅ đạt · ❌ còn thiếu — bằng chứng)</th></tr></thead><tbody>')
            for ep in ph["epics"]:
                k = "ok" if ep["xong"] else ("mot_phan" if ep["n_dat"] else "chua")
                lab = "✅ XONG" if ep["xong"] else ("▶ một phần" if ep["n_dat"] else "… chưa")
                cg = "".join(f'<p class="exp">{"✅" if ok else "❌"} {e(t)} <span class="st">{e(b)}</span></p>' for t, ok, b in ep["cong"])
                parts.append(f'<tr class="{k}"><td class="step">{e(ep["id"])} · {e(ep["ten"])}</td><td class="code">{ep["n_dat"]} / {ep["n"]}</td>'
                             f'<td><span class="pill {k}">{lab}</span></td><td>{cg}</td></tr>')
            parts.append("</tbody></table></div>")
        parts.append("</section>")
    if pmap.get("ke_hoach"):
        n = {s: sum(k["trang_thai"] == s for k in pmap["ke_hoach"]) for s in PLAN_STATE}
        parts.append(f'<section><h2>Kế hoạch — việc tiếp</h2><div class="counts">cập nhật {e(str(pmap.get("ke_hoach_ngay", "?")))} · '
                     + " · ".join(f'{PLAN_STATE[s][0]} {n[s]} {PLAN_STATE[s][1]}' for s in PLAN_STATE)
                     + '</div><div class="tbl"><table><thead><tr><th>#</th><th>Việc</th><th>Trạng thái</th><th>Ai</th>'
                     '<th>Bước tiếp theo / điều kiện</th><th>Liên quan</th></tr></thead><tbody>')
        for k in pmap["ke_hoach"]:
            s = k["trang_thai"]
            cls = {"xong": "ok", "dang": "mot_phan", "tiep": "mot_phan", "cho_andy": "chua", "sau": ""}[s]
            rel = "<br>".join(f'<span class="code">{e(x)}</span>' + (f' <span class="st">{e(docs[x]["version"])} {e(docs[x]["status"])}</span>'
                                                                   if x in docs else "") for x in k.get("lien_quan", []) + k.get("buoc", [])) or "—"
            parts.append(f'<tr class="{cls}"><td class="code">{e(k["id"])}</td><td class="step">{e(k["viec"])}</td>'
                         f'<td><span class="pill {cls}">{PLAN_STATE[s][0]} {e(PLAN_STATE[s][1])}</span></td><td>{e(k.get("ai", "—"))}</td>'
                         f'<td class="note">{e(k.get("tiep_theo", "—"))}</td><td>{rel}</td></tr>')
        parts.append("</tbody></table></div></section>")
    for t in pmap["tang"]:
        n = {k: sum(b["trang_thai"] == k for b in t["buoc"]) for k in STATE}
        parts.append(f'<section><h2>{e(t["ten"])}</h2><div class="counts">✅ {n["ok"]} đã làm · ⚠️ {n["mot_phan"]} một phần · '
                     f'❌ {n["chua"]} chưa làm</div><div class="tbl"><table><thead><tr><th>Bước</th><th>Trạng thái</th><th>FID</th>'
                     '<th>Thí nghiệm — số chính</th><th>Còn thiếu</th></tr></thead><tbody>')
        for b in t["buoc"]:
            k = b["trang_thai"]
            fid = "<br>".join(f'<span class="code">{e(x)}</span> <span class="st">{e(docs[x]["version"])} {e(docs[x]["status"])}</span>'
                              for x in b["fid"] if x in docs) or "—"
            exps = "".join(f'<p class="exp"><span class="code"><b>{e(x)}</b></span> <span class="st">{e(docs[x]["version"])} '
                           f'{e(docs[x]["status"])}</span><br>{e(docs[x]["summary"])}</p>' for x in b["exp"] if x in docs) or "—"
            parts.append(f'<tr class="{k}"><td class="step">{e(b["ten"])}</td><td><span class="pill {k}">{STATE[k][0]} {e(STATE[k][1])}'
                         f'</span></td><td>{fid}</td><td>{exps}</td><td class="note">{e(b["thieu"])}</td></tr>')
        parts.append("</tbody></table></div></section>")
    return parts


SO_CAI = HTML_OUT.with_name("SO_CAI_AUTOLINE.md")


def build_so_cai_md(docs, pmap):
    """Khoi tu sinh Phan A so cai (Andy #415, CA-018): buoc dang lam + MOI viec ALN cua buoc do va viec tiep — ma · noi dung · trang thai · truy o dau · ai."""
    items = BL.compute(BL.load(), docs) if BL.SRC.exists() else {}
    dl = pmap.get("dang_lam", {})
    buoc = dl.get("buoc")
    step = next((s for s in pmap.get("quy_trinh", []) if s.get("so") == buoc), {})
    tiep = [k for nh in ("claude", "andy") for g in (BL.load().get("viec_tiep", {}).get(nh) or []) for k in g.get("viec", [])] if BL.SRC.exists() else []
    keys = list(dict.fromkeys(list(step.get("viec", [])) + tiep))

    def cell(x):
        return str(x or "—").replace("|", "/").replace("\n", " ")
    out = [BEGIN, ""] + _so_cai_ke_hoach(docs, pmap, items, cell) + ["", f"### Việc ALN của bước đang làm — chi tiết (tự sinh từ `configs/backlog.yaml` + `pipeline_map.yaml`, không sửa tay)",
           f"**Bước {buoc} · {cell(step.get('ten'))}** · ô James {', '.join(step.get('j', [])) or '—'} · cổng: {cell(step.get('cong'))}", "",
           f"**Đang làm:** {cell(dl.get('viec'))}", "", f"**Còn thiếu:** {cell(dl.get('thieu'))}", "",
           "| Mã | Nội dung | Trạng thái | Ai | Truy ở đâu | Ghi chú |", "|---|---|---|---|---|---|"]
    for k in keys:
        it = items.get(k)
        if not it:
            out.append(f"| {k} | (không có trong backlog) | — | — | — | — |")
            continue
        out.append(f"| {k} | {cell(it.get('ten'))} | {cell(it.get('st'))} | {cell(it.get('nguoi'))} | {cell(it.get('tai_lieu'))} | {cell(it.get('ghi_chu'))[:220]} |")
    out += ["", "Bảng đầy đủ mọi việc: [pipeline.html](pipeline.html) · việc phát sinh theo phiên: ALN-RPT-008 §6.0.", ""]
    out += ["", END]
    return "\n".join(out)


def _so_cai_ke_hoach(docs, pmap, items, cell):
    """Andy #609: Phan A so cai trinh bay giong pipeline.html — (1a) luu do goc James J01… · (1b) dang lam · (1c) tien do tung buoc FID / EXP / ALN."""
    steps = quy_trinh(docs, pmap)
    dl = pmap.get("dang_lam") or {}
    by_j = {}
    for s in steps:
        for j in s.get("j", []):
            by_j.setdefault(j, []).append(s)
    out = ["### Kế hoạch theo lưu đồ James (tự sinh — cùng nguồn với pipeline.html)", "",
           "**(1a) Lưu đồ gốc James — từng ô J01… gắn với bước dự án** (✅ xong · ▶ một phần · … chưa)", "",
           "| Slide | Ô | Nội dung ô (James) | → Bước | Trạng thái |", "|---|---|---|---|---|"]
    for x in pmap.get("james_luu_do") or []:
        for o in x.get("o", []):
            ss = by_j.get(o["id"], [])
            st = "xong" if ss and all(s["trang_thai"] == "xong" for s in ss) else ("dang" if any(s["trang_thai"] != "chua" for s in ss) else "chua")
            k = QT_STATE[st]
            out.append(f"| {cell(x.get('slide')).split('—')[0].strip()} | {o['id']} | **{cell(o.get('ten'))}** — {cell(o.get('mo_ta'))} | "
                       f"{', '.join(str(s['so']) for s in ss) or '—'} | {k[0]} {k[1]} |")
    out += ["", f"**(1b) Đang làm:** Bước {dl.get('buoc')} · `{cell(dl.get('ma'))}` · {cell(dl.get('viec'))}", "",
            f"**Còn thiếu:** {cell(dl.get('thieu'))}", "", f"**Sẽ làm:** {cell(dl.get('se_lam'))}", "",
            "**(1c) Tiến độ từng bước — FID / thí nghiệm / việc backlog**", "",
            "| Bước | Ô James | Trạng thái | FID (phiên bản · trạng thái · code · nghiệm thu) | Thí nghiệm (kết quả) | Việc backlog |",
            "|---|---|---|---|---|---|"]
    for s in steps:
        k = QT_STATE[s["trang_thai"]]
        fr = []
        for f in s["fid"]:
            if not f["viet"]:
                fr.append(f"{f['ma']} chưa viết")
                continue
            n, m = f["code"]
            fr.append(f"{f['ma']} {f['version']} {f['status']} · code {n}/{m} · {'nghiệm thu' if f['nghiem_thu'] else 'chưa nghiệm thu'}")
        xr = [f"{x['ma']} {x.get('version', '')} {x['status'] or 'chưa viết'}{(' — ' + x['ket_qua']) if x.get('ket_qua') else ''}" for x in s["exp"]]
        if s.get("xong_tay"):
            xr.append(f"bằng chứng: {cell(s['xong_tay'])[:80]}")
        vc = " · ".join(f"{v} {items.get(v, {}).get('st', '?')}" for v in s.get("viec", []))
        dang = " ◀ ĐANG LÀM" if s["so"] == dl.get("buoc") else ""
        out.append(f"| **{s['so']}. {cell(s.get('ten'))}**{dang} ({cell(s.get('epic'))}) | {' '.join(s.get('j', [])) or 'THÊM'} | {k[0]} {k[1]} | "
                   f"{' ¦ '.join(fr) or '—'} | {' ¦ '.join(xr) or '—'} | {vc or '—'} |")
    return out + [""] + _chi_tiet_viec(steps, items, cell)


SC_BLOCK = re.compile(r'<a id="(sc-\d{8}-\d\d)"></a>\s*\n### (SC-(\d{4})(\d\d)(\d\d)-\d\d) — ([^\n]*)\n(.*?)(?=\n<a id="|\n## Phần|\Z)', re.S)
MA_HS = re.compile(r"\b(?:ALN-)?(FID-\d{3}|EXP-\d{3}|RPT-\d{3}|REF-\d{3}|CONS-\d{3})\b")
ANH = re.compile(r"!\[[^\]]*\]\(([^)]+)\)")


def _so_cai_muc():
    """Muc Phan B so cai: [(ma, ngay dd/mm, ten, than, [hinh])] — doc lai chinh so cai de noi viec ALN voi ngay + hinh."""
    if not SO_CAI.exists():
        return []
    t = SO_CAI.read_text(encoding="utf-8")
    t = t[t.find("## Phần B"):] if "## Phần B" in t else t
    return [(m.group(2), f"{m.group(5)}/{m.group(4)}", m.group(6), m.group(7), ANH.findall(m.group(7))) for m in SC_BLOCK.finditer(t)]


def _ho_so_link(ma):
    """Ma FID / EXP / RPT / REF / CONS -> link tuong doi tu thu muc so cai (khong co tep -> chi ten)."""
    pre, so = ma.split("-")
    goc = {"FID": ("docs/features", f"ALN-FID-{so}_*.md"), "EXP": ("experiments", f"ALN-EXP-{so}_*"), "RPT": ("docs/records/reports", f"ALN-RPT-{so}_*"),
           "REF": ("docs/records/references", f"ALN-REF-{so}_*.md"), "CONS": ("docs/records/consultations", f"ALN-CONS-{so}_*.md")}[pre]
    hit = sorted((ROOT / goc[0]).glob(goc[1]))
    if not hit:
        return ma, None, []
    p = hit[0] / "README.md" if hit[0].is_dir() else hit[0]
    hinh = sorted((hit[0] / "figs").glob("*.png")) if hit[0].is_dir() else []
    return ma, "../../../../" + p.relative_to(ROOT).as_posix(), ["../../../../" + h.relative_to(ROOT).as_posix() for h in hinh]


def _chi_tiet_viec(steps, items, cell):
    """Andy #611: duoi (1c) — tung viec ALN theo thu tu buoc 0 → 11: trang thai · ho so (FID / EXP / RPT…) · muc so cai theo ngay · hinh."""
    muc = _so_cai_muc()
    out = ["**(1d) Chi tiết từng việc ALN theo thứ tự pipeline (bước 0 → 11)** — mỗi việc: trạng thái · hồ sơ (FID / thí nghiệm / báo cáo) · "
           "mục sổ cái theo ngày (Phần B) · hình chứng minh. Việc không có mục sổ cái / hình = chưa có bằng chứng ghi sổ.", ""]
    for s in steps:
        k = QT_STATE[s["trang_thai"]]
        out += [f"#### Bước {s['so']}. {cell(s.get('ten'))} — {cell(s.get('epic'))} · ô James {' '.join(s.get('j', [])) or 'THÊM'} · {k[0]} {k[1]}", ""]
        ma_b = [f["ma"] for f in s["fid"]] + [x["ma"] for x in s["exp"]]
        if ma_b:
            lk, hinh = [], []
            for ma in ma_b:
                ma, p, h = _ho_so_link(ma)
                lk.append(f"[{ma}]({p})" if p else f"{ma} (chưa viết)")
                hinh += h[:3]
            scb = [x for x in muc if any(re.search(rf"\b(?:ALN-)?{re.escape(m)}\b", x[3] + " " + x[2]) for m in ma_b)]
            out += [f"**Hồ sơ của bước:** {' · '.join(lk)}", "",
                    f"**Sổ cái nhắc tới:** {' · '.join(f'[{x[0]}](#{x[0].lower()}) ({x[1]})' for x in scb[:12]) or '—'}", "",
                    f"**Hình thí nghiệm:** {' · '.join(f'[{Path(h).stem}]({h})' for h in hinh[:8]) or '—'}", ""]
        for v in s.get("viec", []):
            it = items.get(v) or {}
            chu = " ".join(str(it.get(f, "")) for f in ("ten", "tai_lieu", "dod", "ghi_chu", "xac_nhan", "kiem"))
            hs = list(dict.fromkeys(MA_HS.findall(chu)))
            lk, hinh = [], []
            for ma in hs[:8]:
                ma, p, h = _ho_so_link(ma)
                lk.append(f"[{ma}]({p})" if p else ma)
                hinh += h[:2]
            tok = [v] + [x.strip() for x in str(it.get("ma_cu", "")).replace("(", ",").replace(")", ",").split(",")
                         if re.fullmatch(r"[A-Z]{1,3}\d*(-\d+)?[a-z]?", x.strip() or "-")]
            tok += hs[:8]
            sc = [x for x in muc if any(re.search(rf"(?<![\w-])(?:ALN-)?{re.escape(tk)}(?![\w-])", x[3] + " " + x[2]) for tk in tok)]
            for x in sc:
                hinh += x[4][:2]
            hinh = list(dict.fromkeys(hinh))
            out.append(f"- **{v} — {cell(it.get('ten', '(không có trong backlog)'))[:150]}** · [{cell(it.get('st'))}] · {cell(it.get('nguoi'))}")
            out.append(f"  - Hồ sơ: {' · '.join(lk) or '— (không ghi mã FID / EXP / báo cáo)'}")
            out.append(f"  - Sổ cái: {' · '.join(f'[{x[0]}](#{x[0].lower()}) ({x[1]})' for x in sc[:8]) or '— chưa có mục nào nhắc việc này'}")
            out.append(f"  - Hình: {' · '.join(f'[{Path(h).stem}]({h})' for h in hinh[:6]) or '— chưa có'}")
            if it.get("xac_nhan") or it.get("dod"):
                out.append(f"  - Bằng chứng xong: {cell(it.get('xac_nhan') or ('DoD: ' + str(it.get('dod'))))[:220]}")
        out.append("")
    return out


def splice(readme_text, block, name="RPT-001"):
    if BEGIN in readme_text and END in readme_text:
        a, rest = readme_text.split(BEGIN, 1)
        return a + block + rest.split(END, 1)[1]
    raise SystemExit(f"{name} README thiếu dấu AUTO:BEGIN / AUTO:END")


def sync_block(readme, block, name, check):
    """Ghep khoi tu dong vao README; check=True -> chi bao loi khi cu (khong ghi)."""
    cur = readme.read_text(encoding="utf-8")
    new = splice(cur, block, name)
    if new == cur:
        return []
    if check:
        return [f"{name} khối tự động cũ — chạy python scripts/progress.py"]
    readme.write_text(new, encoding="utf-8", newline="\n")
    return []


def run(check=False):
    """RPT-001 / RPT-004 la tuy chon: du an moi tu khuon ISO chua co thi chi sinh pipeline.html (AIMS §14.5, ALN-018)."""
    pmap = yaml.safe_load(MAP.read_text(encoding="utf-8"))
    docs = collect()
    errs = problems(docs, pmap)
    if BL.SRC.exists():
        errs += BL.problems(BL.load(), docs)
    if RPT is not None:
        errs += sync_block(RPT / "README.md", build_md(docs, pmap), "RPT-001", check)
    if RPT4 is not None:
        errs += sync_block(RPT4 / "README.md", build_plan_md(docs, pmap), "RPT-004", check)
    if SO_CAI.exists() and BEGIN in SO_CAI.read_text(encoding="utf-8"):
        errs += sync_block(SO_CAI, build_so_cai_md(docs, pmap), "SO_CAI", check)
    page = build_html(docs, pmap)
    hp = HTML_OUT
    hp.parent.mkdir(parents=True, exist_ok=True)
    if check:
        if not hp.exists() or hp.read_text(encoding="utf-8") != page:
            errs.append("pipeline.html cũ — chạy python scripts/progress.py (rồi đăng lại artifact)")
    else:
        if not hp.exists() or hp.read_text(encoding="utf-8") != page:
            hp.write_text(page, encoding="utf-8", newline="\n")
    return errs


if __name__ == "__main__":
    if "--plan" in sys.argv:
        pm = yaml.safe_load(MAP.read_text(encoding="utf-8"))
        print(f"KE HOACH (pipeline_map.yaml, cap nhat {pm.get('ke_hoach_ngay', '?')}) — viec chua xong:")
        for k in open_plan(pm):
            print(f"  {PLAN_STATE[k['trang_thai']][0]} {k['id']} [{k['ai']}] {k['viec']} -> {k['tiep_theo']}")
        if pm.get("phases"):
            print("PHASE -> EPIC (cong dat / tong):")
            for ph in epic_status(pm, collect()):
                print(f"  {ph['id']} {'QUA' if ph['qua'] else 'chua qua'}: " +
                      " · ".join(f"{x['id']} {x['n_dat']}/{x['n']}{' XONG' if x['xong'] else ''}" for x in ph["epics"]))
        sys.exit(0)
    chk = "--check" in sys.argv
    errs = run(check=chk)
    if not chk:                                    # Andy Tin #1696: bản đồ tài liệu Andy_Note luôn mới cùng lúc với pipeline.html
        import ban_do_tai_lieu
        ban_do_tai_lieu.main(quiet=True)
    if "--quiet" in sys.argv:                      # hook SessionStart: sinh lai im lang moi lan mo phien (Andy tin #48)
        sys.exit(0)
    for x in errs:
        print("VI PHAM:", x)
    print(f"progress: {len(errs)} vi pham" + ("" if chk else " — da sinh RPT-001 + pipeline.html + RPT-004"))
    sys.exit(1 if errs else 0)
