#!/usr/bin/env python3
"""Backlog chuan (kieu Jira / WBS — ALN-RPT-006, Andy Tin #170 / #172): configs/backlog.yaml la NGUON DUY NHAT cua ke hoach.
Moi viec MOT ma ALN-nnn. Ham o day: tinh trang thai (kiem tu dong + blocked_by + epic), bat loi, ve bang HTML cho pipeline.html.
  python scripts/backlog.py            # in tom tat: Waiting Andy · In Progress · viec san sang (To Do) · loi
"""
import html
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "configs" / "backlog.yaml"
STATUSES = ["Waiting Andy", "In Progress", "To Do", "Blocked", "Backlog", "Done"]
TYPES = ["Epic", "Story", "Task", "Decision"]
PHASES = ["P0", "P1", "P2", "P3", "P4"]
KEY_RE = re.compile(r"^ALN-\d{3}$")
DOC_RE = re.compile(r"\b(FID|EXP)-\d{3}\b")


def load(path=SRC):
    return yaml.safe_load(Path(path).read_text(encoding="utf-8"))


def check_one(k, docs, root):
    """1 dieu kien kiem -> (dat, bang_chung)."""
    kind, _, arg = k.partition(":")
    if kind in ("exp", "fid", "fid_ok"):
        d = docs.get(arg)
        ok = d is not None and (d["status"] == "DONE" or (kind == "fid_ok" and d["status"] == "APPROVED"))
        return ok, (f"{arg} {d['version']} {d['status']}" if d else f"{arg} chưa có tệp")
    if kind == "has":
        path, _, txt = arg.partition("|")
        p = root / path
        return (p.exists() and txt in p.read_text(encoding="utf-8")), path
    if kind == "file":
        return (root / arg).exists(), arg
    return False, f"kiểu kiểm lạ '{kind}'"


def epic_of(items, it):
    """Epic chua viec (viec con truc tiep, hoac sub-task cua Story)."""
    c = it.get("cha")
    return c if c in items and items[c]["loai"] == "Epic" else items.get(c, {}).get("cha")


def compute(bl, docs, root=None):
    """-> dict key -> item (+ 'st' trang thai tinh, 'bang_chung', 'loi')."""
    root = root or ROOT
    items = {i["key"]: dict(i) for i in bl.get("items", [])}
    for it in items.values():
        res = [check_one(k, docs, root) for k in it.get("kiem", [])]
        it["bang_chung"] = "; ".join(b for _, b in res)
        it["kiem_dat"] = bool(res) and all(ok for ok, _ in res)
        it["st"] = "Done" if it["kiem_dat"] else it["trang_thai"]
    for it in items.values():                       # To Do / Blocked theo blocked_by
        if it["loai"] != "Epic" and it["st"] in ("To Do", "Blocked"):
            open_ = [b for b in it.get("blocked_by", []) if b in items and items[b]["st"] != "Done"]
            it["st"] = "Blocked" if (open_ or (it["st"] == "Blocked" and it.get("cho"))) else "To Do"
    for it in items.values():                       # Epic theo viec con
        if it["loai"] == "Epic":
            kids = [x for x in items.values() if x["loai"] != "Epic" and epic_of(items, x) == it["key"]]
            if kids and all(x["st"] == "Done" for x in kids):
                it["st"] = "Done"
            elif any(x["st"] in ("Done", "In Progress", "Waiting Andy") for x in kids):
                it["st"] = "In Progress"
            else:
                it["st"] = "To Do"
    return items


def problems(bl, docs, root=None):
    items = compute(bl, docs, root)
    raw = bl.get("items", [])
    errs = []
    keys = [i.get("key") for i in raw]
    errs += [f"backlog: mã trùng {k}" for k in sorted({k for k in keys if keys.count(k) > 1})]
    for i in raw:
        k = i.get("key", "?")
        if not KEY_RE.match(str(k)):
            errs.append(f"backlog: mã sai dạng {k}")
        if i.get("loai") not in TYPES:
            errs.append(f"backlog: {k} loại lạ {i.get('loai')}")
        if i.get("trang_thai") not in STATUSES:
            errs.append(f"backlog: {k} trạng thái lạ {i.get('trang_thai')}")
        cha = i.get("cha")
        if i.get("loai") == "Epic":
            if cha not in PHASES:
                errs.append(f"backlog: epic {k} phải có cha P0…P4")
            if bl.get("epic_ke_hoach"):
                errs += [f"backlog: epic {k} thiếu {f}" for f in ("dot", "phu_trach", "khi_nao") if f not in i]
        elif cha not in items or items[cha]["loai"] not in ("Epic", "Story"):
            errs.append(f"backlog: {k} cha '{cha}' phải là Epic hoặc Story (sub-task) có thật")
        elif items[cha]["loai"] == "Story" and items[cha].get("cha") not in items:
            errs.append(f"backlog: {k} cha Story '{cha}' không thuộc epic nào")
        for b in i.get("blocked_by", []):
            if b not in items:
                errs.append(f"backlog: {k} blocked_by {b} không có")
        if "uu_tien" in i and i["uu_tien"] not in (1, 2, 3, 4, 5, 6):
            errs.append(f"backlog: {k} uu_tien phải 1–6")
        if i.get("trang_thai") == "Done" and i.get("loai") != "Epic" and not i.get("kiem") and not i.get("xac_nhan"):
            errs.append(f"backlog: {k} Done nhưng không có kiem / xac_nhan")
        if i.get("trang_thai") == "Done" and i.get("kiem") and not items[k]["kiem_dat"]:
            errs.append(f"backlog: {k} ghi Done nhưng kiểm chưa đạt ({items[k]['bang_chung']})")
    vt = bl.get("viec_tiep") or {}
    for bang, rows in [("nen_mong", bl.get("nen_mong", [])), ("thu_tu_chuan", bl.get("thu_tu_chuan", [])),
                       ("viec_tiep", vt.get("claude", []) + vt.get("andy", []))]:
        for r in rows:
            errs += [f"backlog: {bang} '{r.get('ten')}' trỏ {m} không có" for m in r.get("viec", []) if m not in items]
    # vong phu thuoc
    state = {}

    def dfs(k, path):
        if state.get(k) == 1:
            errs.append("backlog: vòng phụ thuộc " + " → ".join(path + [k]))
            return
        if state.get(k) == 2 or k not in items:
            return
        state[k] = 1
        for b in items[k].get("blocked_by", []):
            dfs(b, path + [k])
        state[k] = 2
    for k in items:
        dfs(k, [])
    # moi FID / EXP co tep trong repo phai gan vao it nhat 1 viec
    used = set()
    for i in raw:
        used |= {m.group(0) for f in ("tai_lieu", "dod", "ten") for m in DOC_RE.finditer(str(i.get(f, "")))}
        used |= {k.partition(":")[2] for k in i.get("kiem", []) if DOC_RE.match(k.partition(":")[2])}
    errs += [f"backlog: {c} có tệp nhưng chưa gắn vào việc nào" for c in sorted(docs) if c not in used]
    return errs


CSS = """
.bl-tiles{display:flex;flex-wrap:wrap;gap:8px}.bl-tiles button{font:inherit;border:1px solid var(--line);background:var(--panel);color:var(--fg);
border-radius:999px;padding:4px 12px;cursor:pointer}.bl-tiles button[aria-pressed=true]{background:var(--accent);color:var(--panel);border-color:var(--accent)}
.bl-search{font:inherit;padding:6px 10px;border:1px solid var(--line);border-radius:6px;background:var(--panel);color:var(--fg);min-width:260px}
tr.epic td{background:var(--bg);font-weight:700}.s-Done{color:var(--ok);background:var(--ok-bg)}.s-In-Progress{color:var(--accent);background:var(--ok-bg)}
.s-Waiting-Andy{color:var(--no);background:var(--no-bg)}.s-Blocked{color:var(--part);background:var(--part-bg)}.s-To-Do{color:var(--fg);background:var(--line)}
.s-Backlog{color:var(--muted);background:transparent;border:1px solid var(--line)}.key{font-family:var(--mono);font-weight:600;white-space:nowrap}
td.small{font-size:.8rem;color:var(--muted)}
"""
JS = """<script>(()=>{const q=document.getElementById('bl-q'),bs=[...document.querySelectorAll('.bl-tiles button')];let f='';
function run(){const t=q.value.toLowerCase();document.querySelectorAll('#bl tbody tr').forEach(r=>{if(r.classList.contains('epic')){r.hidden=false;return}
const ok=(!f||r.dataset.st===f)&&(!t||r.textContent.toLowerCase().includes(t));r.hidden=!ok});}
bs.forEach(b=>b.onclick=()=>{f=(f===b.dataset.st)?'':b.dataset.st;bs.forEach(x=>x.setAttribute('aria-pressed',x.dataset.st===f));run()});q.oninput=run;})();</script>"""


def _pill(st):
    return f'<span class="pill s-{st.replace(" ", "-")}">{html.escape(st)}</span>'


def nhom_st(viec, items):
    """Trang thai mot nhom viec, may tinh: het Done = XONG · co viec Done / dang lam = MOT PHAN · chi con cho Andy = CHO ANDY · con lai = CHUA."""
    st = [items[k]["st"] for k in viec]
    if st and all(s == "Done" for s in st):
        return "XONG"
    if any(s in ("Done", "In Progress") for s in st):
        return "MỘT PHẦN"
    return "CHỜ ANDY" if "Waiting Andy" in st else "CHƯA"


NHOM_PILL = {"XONG": "Done", "MỘT PHẦN": "In Progress", "CHỜ ANDY": "Waiting Andy", "CHƯA": "Blocked"}


def _bang_nhom(bl, items):
    """2 bang dau trang: nen mong + thu tu chuan theo pipeline tong."""
    e = html.escape

    def ma(viec):
        return " ".join(f'<span class="key">{e(k)}</span>' for k in viec) or "—"

    def pill(viec):
        s = nhom_st(viec, items)
        return f'<span class="pill s-{NHOM_PILL[s].replace(" ", "-")}">{e(s)}</span>'
    out = []
    vt = bl.get("viec_tiep")
    if vt:
        out.append(f'<h2>▶ Việc tiếp theo — ai làm gì, theo ưu tiên</h2><div class="counts">cập nhật {e(str(vt.get("ngay", "?")))} · trạng thái do máy tính từ backlog · '
                   'phiếu quyết định + bài làm của Andy: <a href="VIEC_ANDY.html">VIEC_ANDY.html</a></div>'
                   '<div class="tbl"><table id="bl-tiep"><thead><tr><th>Ai</th><th>#</th><th>Việc</th><th>Vì sao trước</th><th>Trạng thái</th><th>Mã</th></tr></thead><tbody>')
        for ai, rows in (("Claude", vt.get("claude", [])), ("Andy", vt.get("andy", []))):
            out += [f'<tr><td class="step">{e(ai)}</td><td class="key">{n}</td><td class="step">{e(r["ten"])}</td><td class="small">{e(r["vi_sao"])}</td>'
                    f'<td>{pill(r["viec"])}</td><td class="small">{ma(r["viec"])}</td></tr>' for n, r in enumerate(rows, 1)]
        out.append("</tbody></table></div>")
    if bl.get("nen_mong"):
        out.append('<h2>Nền móng — đã xong chưa</h2><div class="counts">trạng thái do máy tính từ việc con trong backlog; XONG khi mọi việc Done</div>'
                   '<div class="tbl"><table id="bl-nen"><thead><tr><th>Nền móng</th><th>Trạng thái</th><th>Đã có</th><th>Còn thiếu</th><th>Việc</th></tr></thead><tbody>')
        out += [f'<tr><td class="step">{e(r["ten"])}</td><td>{pill(r["viec"])}</td><td class="small">{e(r["da_co"])}</td><td class="small">{e(r["con_thieu"])}</td>'
                f'<td class="small">{ma(r["viec"])}</td></tr>' for r in bl["nen_mong"]]
        out.append("</tbody></table></div>")
    if bl.get("thu_tu_chuan"):
        out.append('<h2>Thứ tự chuẩn theo pipeline tổng — việc gì trước</h2><div class="counts">cùng số bước = làm song song · cột Slide = ô tương ứng trong đề bài James · chưa có ngày lịch</div>'
                   '<div class="tbl"><table id="bl-tt"><thead><tr><th>Bước</th><th>Việc</th><th>Slide</th><th>Trạng thái</th><th>Điều kiện qua bước</th><th>Mã</th></tr></thead><tbody>')
        out += [f'<tr><td class="key">{e(str(r["buoc"]))}</td><td class="step">{e(r["ten"])}</td><td class="small">{e(r["slide"])}</td><td>{pill(r["viec"])}</td>'
                f'<td class="small">{e(r["dieu_kien"])}</td><td class="small">{ma(r["viec"])}</td></tr>' for r in bl["thu_tu_chuan"]]
        out.append("</tbody></table></div>")
    return out


def build_html(bl, docs, root=None):
    e = html.escape
    items = compute(bl, docs, root)
    order = [i["key"] for i in bl.get("items", [])]
    n = {s: sum(1 for k in order if items[k]["loai"] != "Epic" and items[k]["st"] == s) for s in STATUSES}
    tot = sum(n.values())
    out = [f"<style>{CSS}</style>", '<section><h2>Backlog chuẩn (kiểu Jira) — mỗi việc một mã ALN-nnn</h2>',
           f'<div class="counts">nguồn configs/backlog.yaml · cập nhật {e(str(bl.get("backlog_ngay", "?")))} · {tot} việc · '
           f'{n["Done"]} Done · trạng thái Done / Blocked / Epic do máy tính từ repo · bảng nối mã cũ: ALN-RPT-006 §4</div>',
           '<div class="bl-tiles">' + "".join(f'<button type="button" data-st="{e(s)}" aria-pressed="false">{e(s)} · {n[s]}</button>' for s in STATUSES)
           + ' <input id="bl-q" class="bl-search" type="search" placeholder="lọc: mã, tên, FID / EXP, mã cũ…" aria-label="lọc backlog"></div>']

    def row(it):
        blk = ", ".join(it.get("blocked_by", [])) + ((" · " if it.get("blocked_by") else "") + it["cho"] if it.get("cho") else "")
        tl = e(it.get("tai_lieu", "—"))
        for c in sorted(set(DOC_RE.findall(it.get("tai_lieu", "")) and [m.group(0) for m in DOC_RE.finditer(it.get("tai_lieu", ""))])):
            if c in docs:
                tl = tl.replace(c, f'{c} <span class="st">{e(docs[c]["version"])} {e(docs[c]["status"])}</span>', 1)
        dod = e(it.get("dod", "—")) + (f'<br><span class="st">{e(it["bang_chung"])}</span>' if it.get("bang_chung") else "")
        note = f'<br><span class="st">{e(it["ghi_chu"])}</span>' if it.get("ghi_chu") else ""
        sub = it.get("cha") in items and items[it["cha"]]["loai"] == "Story"
        loai = f'Sub-task của {it["cha"]}' if sub else it["loai"]
        pr = it.get("uu_tien")
        prc = f'<span class="pill s-In-Progress">ưu tiên {pr}</span> ' if pr and pr <= 5 and it["st"] != "Done" else ""
        return (f'<tr data-st="{e(it["st"])}"><td class="key">{"↳ " if sub else ""}{e(it["key"])}</td><td class="small">{e(loai)}</td>'
                f'<td>{prc}{e(it["ten"])}{note}</td><td>{_pill(it["st"])}</td><td class="small">{e(it.get("nguoi", "—"))}</td>'
                f'<td class="key small">{e(blk) or "—"}</td><td class="small">{dod}</td><td class="small">{tl}</td>'
                f'<td class="small">{e(it.get("ma_cu", "—"))}</td></tr>')
    head = ('<div class="tbl"><table id="{id}"><thead><tr><th>Mã</th><th>Loại</th><th>Tên</th><th>Trạng thái</th><th>Người</th>'
            '<th>Blocked by</th><th>DoD (tiêu chí xong)</th><th>Tài liệu</th><th>Mã cũ</th></tr></thead><tbody>')
    out += _bang_nhom(bl, items)
    eps = sorted((items[k] for k in order if items[k]["loai"] == "Epic"), key=lambda x: (x.get("dot", 99), order.index(x["key"])))
    if eps:
        out.append('<h2>Kế hoạch theo Epic — ai phụ trách, khi nào làm</h2><div class="counts">xếp theo đợt; epic cùng đợt làm song song · '
                   '"khi nào" là điều kiện bắt đầu, chưa có ngày lịch vì chưa ước công · tiến độ + việc kế tiếp do máy tính từ backlog</div>'
                   '<div class="tbl"><table id="bl-epic"><thead><tr><th>Đợt</th><th>Epic</th><th>Phụ trách</th><th>Khi nào làm</th><th>Trạng thái</th>'
                   '<th>Tiến độ</th><th>Việc kế tiếp</th></tr></thead><tbody>')
        for ep in eps:
            kids = [items[x] for x in order if items[x]["loai"] != "Epic" and epic_of(items, items[x]) == ep["key"]]
            mo = [x for x in kids if x["st"] in ("In Progress", "Waiting Andy", "To Do")][:3]
            tiep = "<br>".join(f'<span class="key">{e(x["key"])}</span> {e(x["ten"][:70])} {_pill(x["st"])}' for x in mo) or ("—" if ep["st"] == "Done" else "chờ việc trước")
            out.append(f'<tr><td class="key">{e(str(ep.get("dot", "—")))}</td><td><span class="key">{e(ep["key"])}</span> {e(ep["ten"])}<br><span class="st">{e(ep["cha"])}</span></td>'
                       f'<td class="small">{e(ep.get("phu_trach", "—"))}</td><td class="small">{e(ep.get("khi_nao", "—"))}</td><td>{_pill(ep["st"])}</td>'
                       f'<td class="small">{sum(x["st"] == "Done" for x in kids)} / {len(kids)}</td><td class="small">{tiep}</td></tr>')
        out.append("</tbody></table></div>")
    wa = [items[k] for k in order if items[k]["st"] == "Waiting Andy"]
    if wa:
        out.append('<h2>⏳ Đang chờ Andy</h2>' + head.format(id="bl-wa") + "".join(row(x) for x in wa) + "</tbody></table></div>")
    pri = sorted((items[k] for k in order if items[k].get("uu_tien", 9) <= 5 and items[k]["st"] != "Done"), key=lambda x: (x["uu_tien"], order.index(x["key"])))
    if pri:
        out.append('<h2>▶ Thứ tự ưu tiên — đường găng (QĐ 24)</h2><div class="counts">1 chia gold Hydro · 2 bộ lớp + đặc tả bộ kiểm LineVue · '
                   '3 Andy vẽ (đường găng) · 4 code nền + thước đo · 5 EXP-004 kết quả thật đầu tiên</div>' + head.format(id="bl-pri") + "".join(row(x) for x in pri) + "</tbody></table></div>")
    out.append(head.format(id="bl"))
    for k in order:
        ep = items[k]
        if ep["loai"] != "Epic":
            continue
        kids = [items[x] for x in order if items[x]["loai"] != "Epic" and epic_of(items, items[x]) == k]
        nd = sum(x["st"] == "Done" for x in kids)
        out.append(f'<tr class="epic" data-st="{e(ep["st"])}"><td class="key">{e(k)}</td><td class="small">Epic · {e(ep["cha"])}</td>'
                   f'<td colspan="2">{e(ep["ten"])} {_pill(ep["st"])}</td><td colspan="5" class="small">{nd} / {len(kids)} việc Done · mã cũ {e(ep.get("ma_cu", "—"))}</td></tr>')
        out += [row(x) for x in kids]
    out.append("</tbody></table></div></section>" + JS)
    return "\n".join(out)


def summary(bl, docs, root=None):
    items = compute(bl, docs, root)
    order = [i["key"] for i in bl.get("items", [])]
    lines = []
    for s in ("Waiting Andy", "In Progress", "To Do"):
        ks = [k for k in order if items[k]["loai"] != "Epic" and items[k]["st"] == s]
        lines.append(f"{s} ({len(ks)}): " + (" · ".join(f"{k} {items[k]['ten'][:48]}" for k in ks[:8]) or "—"))
    return lines


if __name__ == "__main__":
    sys.path.insert(0, str(ROOT / "scripts"))
    import progress
    bl, docs = load(), progress.collect()
    for ln in summary(bl, docs):
        print(ln)
    errs = problems(bl, docs)
    for x in errs:
        print("LỖI:", x)
    sys.exit(1 if errs else 0)
