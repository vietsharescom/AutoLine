#!/usr/bin/env python3
"""Tầng G — quản trị chỉ dẫn & bias (ALN-371 · QĐ 393 · RPT-056 §H.4 / §H.5 / §F.4 GĐ 4).

  python scripts/quy_tac.py              báo cáo: ngân sách ngữ cảnh · trùng · xung đột · memory · lỗi sổ
  python scripts/quy_tac.py --audit      bias audit hai chiều (đi tắt ↔ kiểm mãi) + xu hướng 5 lần gần nhất
  python scripts/quy_tac.py --audit --ghi  ... và ghi vào runs/_phien/bias_audit.jsonl (lệnh `end` gọi)

Nguồn: configs/quy_tac.yaml (Sổ quy tắc). Chỉ ĐỌC các tệp chỉ dẫn — không tự sửa CLAUDE.md / memory / QĐ:
bỏ / gộp quy định cụ thể do Andy duyệt (QĐ 393). Giới hạn: máy chỉ thấy lệch ĐO ĐƯỢC (trùng / xung đột đã khai trong sổ,
kích thước, đường dẫn hỏng, quá hạn rà); không biết một quy định có đúng mục đích hay không (RPT-056 §I).
"""
from __future__ import annotations

import datetime as dt
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
SO = ROOT / "configs/quy_tac.yaml"
MEM = Path.home() / ".claude/projects/d--AutoLine/memory"
TOAN_CUC = Path.home() / ".claude/CLAUDE.md"
AUDIT = ROOT / "runs/_phien/bias_audit.jsonl"

TU_NAP = {"claude_du_an", "claude_toan_cuc", "the_nhac", "dong_nhac", "memory_muc_luc"}
NOI_NAP = TU_NAP | {"chi_tra"}
CHIEU = {"than_trong", "di_tiep", "trung_tinh"}
THUC_THI = {"AI", "hook", "test", "Andy"}
LOAI_MEM = {"luat", "so_thich", "bai_hoc", "lich_su"}
BAT_BUOC = ("ma", "noi_dung", "nguon", "tang", "pham_vi", "chu_de", "chieu", "noi_nap", "thuc_thi")


def doc_so(p: Path = SO) -> dict:
    import yaml
    return yaml.safe_load(p.read_text(encoding="utf-8"))


def _ds(so: dict) -> list:
    return so.get("quy_tac") or []


# ---------------------------------------------------------------- 1. sổ hợp lệ
def kiem_truong(so: dict, root: Path = ROOT) -> list:
    loi, ma = [], {}
    for q in _ds(so):
        m = q.get("ma", "?")
        for k in BAT_BUOC:
            if q.get(k) in (None, ""):
                loi.append(f"{m}: thiếu trường {k}")
        if m in ma:
            loi.append(f"{m}: mã trùng")
        ma[m] = q
        if q.get("chieu") not in CHIEU:
            loi.append(f"{m}: chieu '{q.get('chieu')}' không hợp lệ")
        if q.get("noi_nap") not in NOI_NAP:
            loi.append(f"{m}: noi_nap '{q.get('noi_nap')}' không hợp lệ")
        if q.get("thuc_thi") not in THUC_THI:
            loi.append(f"{m}: thuc_thi '{q.get('thuc_thi')}' không hợp lệ")
        if q.get("thuc_thi") in ("hook", "test"):
            bk = q.get("bo_kiem")
            if not bk or not (root / bk).exists():
                loi.append(f"{m}: thuc_thi={q['thuc_thi']} nhưng bo_kiem '{bk}' không tồn tại (tuyên bố cưỡng chế phải có bộ kiểm)")
        if q.get("noi_nap") == "memory_muc_luc":
            if q.get("loai") not in LOAI_MEM:
                loi.append(f"{m}: memory thiếu loai hợp lệ")
            if not q.get("tep"):
                loi.append(f"{m}: memory thiếu tep")
    for q in _ds(so):
        for k in ("trung_voi", "ma_luat"):
            if k == "ma_luat" and re.fullmatch(r"QĐ \d+", str(q.get(k) or "")):
                continue                     # luật gốc là QĐ (tầng 2) — hợp lệ
            if q.get(k) and q[k] not in ma:
                loi.append(f"{q['ma']}: {k} → {q[k]} không có trong sổ")
        for d in q.get("doi_trong") or []:
            if d not in ma:
                loi.append(f"{q['ma']}: doi_trong → {d} không có trong sổ")
        if q.get("ma_luat") and ma.get(q["ma_luat"], {}).get("noi_nap") == "memory_muc_luc":
            loi.append(f"{q['ma']}: ma_luat trỏ tới memory khác — luật phải nằm ngoài memory")
    return loi


# ---------------------------------------------------------------- 2. trùng / xung đột
def _chong_pham_vi(a: str, b: str) -> bool:
    return a == b or "moi" in (a, b)


def xung_dot(so: dict) -> list:
    """Cặp quy tắc cùng chủ đề, chiều ngược (thận trọng ↔ đi tiếp), phạm vi chồng nhau, không khai doi_trong và chủ đề
    chưa có luật phân xử (phan_xu) → báo. Đây là nơi Claude dễ 'lật qua lật lại theo luật vừa đọc' (RPT-056 §H.1)."""
    ra, theo = [], {}
    for q in _ds(so):
        if q.get("het_hieu_luc"):
            continue
        theo.setdefault(q["chu_de"], []).append(q)
    for cd, ds in sorted(theo.items()):
        if any(q.get("phan_xu") for q in ds):
            continue
        tt = [q for q in ds if q["chieu"] == "than_trong"]
        dt_ = [q for q in ds if q["chieu"] == "di_tiep"]
        cap = [(a["ma"], b["ma"]) for a in tt for b in dt_
               if _chong_pham_vi(a["pham_vi"], b["pham_vi"])
               and b["ma"] not in (a.get("doi_trong") or []) and a["ma"] not in (b.get("doi_trong") or [])]
        if cap:
            ra.append(f"chủ đề '{cd}': {len(tt)} thận trọng ↔ {len(dt_)} đi tiếp, {len(cap)} cặp chưa phân xử "
                      f"(vd {cap[0][0]} ↔ {cap[0][1]}) — cần một luật phân xử (Andy duyệt)")
    return ra


def trung(so: dict) -> list:
    nhom = {}
    for q in _ds(so):
        if q.get("trung_voi"):
            nhom.setdefault(q["trung_voi"], []).append(q["ma"])
    return [f"{goc} được nhắc lại ở {len(ds)} chỗ: {', '.join(ds)}" for goc, ds in sorted(nhom.items())]


# ---------------------------------------------------------------- 3. memory
_DUONG = re.compile(r"`((?:scripts|configs|docs|tests|notebooks|src|data)/[^`*?<>|\s]+?)`")


def kiem_memory(so: dict, mem: Path = MEM, root: Path = ROOT, hom_nay: dt.date = None) -> list:
    ra = []
    if not mem.exists():
        return [f"không thấy thư mục memory {mem}"]
    hom_nay = hom_nay or dt.date.today()
    han = int(so.get("han_ra_ngay") or 45)
    tep = {p.name for p in mem.glob("*.md") if p.name != "MEMORY.md"}
    so_mem = {q["tep"]: q for q in _ds(so) if q.get("noi_nap") == "memory_muc_luc" and q.get("tep")}
    for t in sorted(tep - set(so_mem)):
        ra.append(f"memory {t} chưa có trong Sổ quy tắc")
    for t in sorted(set(so_mem) - tep):
        ra.append(f"Sổ có {so_mem[t]['ma']} → {t} nhưng tệp không còn")
    muc_luc = (mem / "MEMORY.md").read_text(encoding="utf-8") if (mem / "MEMORY.md").exists() else ""
    link = set(re.findall(r"\]\(([^)]+\.md)\)", muc_luc))
    for t in sorted(link - tep):
        ra.append(f"MEMORY.md trỏ tới {t} không tồn tại")
    for t in sorted(tep - link):
        ra.append(f"memory {t} không có trong mục lục MEMORY.md")
    for t, q in sorted(so_mem.items()):
        nr = q.get("ngay_ra")
        if isinstance(nr, str):
            nr = dt.date.fromisoformat(nr)
        if not nr or (hom_nay - nr).days > han:
            ra.append(f"{q['ma']} {t}: quá hạn rà ({nr}, hạn {han} ngày)")
        if q.get("loai") == "luat" and not q.get("ma_luat"):
            ra.append(f"{q['ma']} {t}: LUẬT chỉ nằm trong memory (tầng 6 nạp mỗi phiên) — đề xuất chuyển vào QĐ / CLAUDE.md rồi memory trỏ mã")
        if q.get("het_hieu_luc") and t in link:
            ra.append(f"{q['ma']} {t}: đã hết hiệu lực nhưng vẫn nạp qua mục lục — đề xuất gỡ khỏi MEMORY.md")
        if t in tep:
            for d in _DUONG.findall((mem / t).read_text(encoding="utf-8")):
                if not (root / d.rstrip(".,;:)")).exists() and "*" not in d:
                    ra.append(f"{q['ma']} {t}: trỏ tới `{d}` không tồn tại")
    return ra


# ---------------------------------------------------------------- 4. ngân sách ngữ cảnh
def do_ngu_canh(root: Path = ROOT) -> dict:
    import session_digest as S
    def n(p: Path, dong: int = None) -> int:
        try:
            t = p.read_text(encoding="utf-8")
        except OSError:
            return 0
        return len("\n".join(t.splitlines()[:dong])) if dong else len(t)
    d = {"claude_du_an": n(root / "CLAUDE.md"), "claude_toan_cuc": n(TOAN_CUC),
         "memory_muc_luc": n(MEM / "MEMORY.md", 200), "digest": len(S.build())}
    d["dau_phien"] = sum(d.values())
    d["moi_tin"] = len(S.dong_tin(9999)) + sum(len(x) + 1 for x in S.dong_moi_tin())
    return d


def dem_tu_nap(so: dict) -> int:
    return sum(1 for q in _ds(so) if q.get("noi_nap") in TU_NAP)


def kiem_ngan_sach(so: dict, do: dict) -> tuple[list, list]:
    """(vượt TRẦN = lỗi, vượt MỤC TIÊU = cảnh báo)."""
    ns, loi, cb = so.get("ngan_sach") or {}, [], []
    for k in ("dau_phien", "moi_tin"):
        if do[k] > ns.get(f"{k}_tran", 10 ** 9):
            loi.append(f"{k} {do[k]:,} ký tự > trần {ns[f'{k}_tran']:,}")
        elif do[k] > ns.get(f"{k}_muc_tieu", 10 ** 9):
            cb.append(f"{k} {do[k]:,} ký tự > mục tiêu {ns[f'{k}_muc_tieu']:,}")
    n = dem_tu_nap(so)
    if n > ns.get("so_quy_tac_tu_nap_tran", 10 ** 9):
        loi.append(f"số quy tắc tự nạp {n} > trần {ns['so_quy_tac_tu_nap_tran']} (chỉ được giảm)")
    return loi, cb


# ---------------------------------------------------------------- 5. bias audit hai chiều
def bias_audit(root: Path = ROOT) -> dict:
    """Chỉ số HAI CHIỀU (RPT-056 §H.6 / §H.7): không thể cùng tốt bằng cách cực đoan một phía. Đại diện, không phải bias thật."""
    import session_digest as S
    st = S._read(S.STATUS)
    r = {"ngay": dt.date.today().isoformat()}
    # chiều ĐI TẮT (premature stopping)
    try:
        import check_docs as CD
        moi, _ = CD.tach_nen(CD.check(root))
        r["check_docs_moi"] = len(moi)
    except Exception as e:  # noqa: BLE001
        r["check_docs_moi"] = f"lỗi {type(e).__name__}"
    r["ca_mo"] = len(S.ca_mo(st))
    rows = [x for x in S._section(st, r"HÀNG ĐỢI PHIÊN", 120) if re.match(r"^\| \(phiên \d+\)", x)]
    so_phien = max((int(re.match(r"^\| \(phiên (\d+)\)", x).group(1)) for x in rows), default=None)
    moi_nhat = [x for x in rows if so_phien and f"(phiên {so_phien})" in x]
    r["phien"] = so_phien
    r["hang_doi_chua_xong"] = sum(1 for x in moi_nhat if "XONG" not in x.split("|")[-2])
    # chiều KIỂM MÃI (over-validation)
    try:
        import yaml
        bl = yaml.safe_load((root / "configs/backlog.yaml").read_text(encoding="utf-8"))
        ds = bl if isinstance(bl, list) else (bl.get("items") or [])
        r["waiting_andy"] = sum(1 for i in ds if isinstance(i, dict) and i.get("trang_thai") == "Waiting Andy")
    except Exception:  # noqa: BLE001
        r["waiting_andy"] = None
    n = 0
    for p in (root / "experiments").glob("*/README.md"):
        dau = p.read_text(encoding="utf-8", errors="replace")[:600]
        if re.search(r"Status:\s*DRAFT", dau) and "HOÃN" not in dau:
            n += 1
    r["exp_draft_chua_hoan"] = n
    nk = root / "runs/_phien/chan.jsonl"
    hom_nay = r["ngay"]
    r["lan_chan_hom_nay"] = sum(1 for l in nk.read_text(encoding="utf-8").splitlines() if hom_nay in l) if nk.exists() else 0
    return r


def ghi_audit(r: dict, f: Path = AUDIT) -> None:
    f.parent.mkdir(parents=True, exist_ok=True)
    with open(f, "a", encoding="utf-8") as g:
        g.write(json.dumps(r, ensure_ascii=False) + "\n")


def xu_huong(f: Path = AUDIT, n: int = 5) -> list:
    if not f.exists():
        return []
    return [json.loads(l) for l in f.read_text(encoding="utf-8").splitlines() if l.strip()][-n:]


def dong_audit(r: dict) -> str:
    return (f"BIAS AUDIT (phiên {r.get('phien')}) — ĐI TẮT: check_docs mới {r['check_docs_moi']} · CA mở {r['ca_mo']} · "
            f"hàng đợi chưa xong {r['hang_doi_chua_xong']} | KIỂM MÃI: Waiting Andy {r['waiting_andy']} · "
            f"EXP DRAFT chưa hoãn {r['exp_draft_chua_hoan']} · lần hook chặn hôm nay {r['lan_chan_hom_nay']}")


# ---------------------------------------------------------------- CLI
def bao_cao() -> tuple[str, int]:
    so = doc_so()
    do = do_ngu_canh()
    loi_ns, cb_ns = kiem_ngan_sach(so, do)
    loi = kiem_truong(so) + loi_ns
    out = ["SỔ QUY TẮC (ALN-371 · QĐ 393) — configs/quy_tac.yaml",
           f"  quy tắc tự nạp: {dem_tu_nap(so)} (trần {so['ngan_sach']['so_quy_tac_tu_nap_tran']}, chỉ được giảm)",
           f"  NGÂN SÁCH: đầu phiên {do['dau_phien']:,} ký tự (CLAUDE.md dự án {do['claude_du_an']:,} · toàn cục "
           f"{do['claude_toan_cuc']:,} · mục lục memory {do['memory_muc_luc']:,} · digest {do['digest']:,}) · mỗi tin {do['moi_tin']:,}"]
    out += [f"  ⚠ {x}" for x in cb_ns]
    for ten, ds in (("TRÙNG (đề xuất gộp — Andy duyệt)", trung(so)), ("XUNG ĐỘT CHƯA PHÂN XỬ", xung_dot(so)),
                    ("MEMORY", kiem_memory(so))):
        out.append(f"  {ten}: {len(ds)}")
        out += [f"    - {x}" for x in ds]
    out.append(f"  LỖI SỔ / VƯỢT TRẦN: {len(loi)}")
    out += [f"    ✗ {x}" for x in loi]
    return "\n".join(out), len(loi)


def main(argv) -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    if "--audit" in argv:
        r = bias_audit()
        if "--ghi" in argv:
            ghi_audit(r)
        print(dong_audit(r))
        for x in xu_huong():
            print("  " + json.dumps(x, ensure_ascii=False))
        return 0
    txt, n = bao_cao()
    print(txt)
    return 1 if n else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
