#!/usr/bin/env python3
"""Nhac AI chong quen (docs/iso/AIMS_MANUAL.md §8.4, §11). Chi TRICH tu tep that, khong tu viet noi dung.
  python scripts/session_digest.py          -> in van ban (dung tay / trong start)
  python scripts/session_digest.py --json   -> JSON cho hook SessionStart (mo phien, sau compact, clear, resume)
  python scripts/session_digest.py --line   -> 1 dong nhac cho hook UserPromptSubmit
Nguon: PROJECT_STATUS.md (WORKING_ON, VIEC CAN LAM TIEP, VIEC MO, SAI SOT) + AIMS_MANUAL.md §8.1 (the nhac giua 2 marker)."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STATUS = ROOT / "PROJECT_STATUS.md"
MANUAL = ROOT / "docs" / "iso" / "AIMS_MANUAL.md"


def _read(p: Path) -> str:
    try:
        return p.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return ""


def _section(text: str, title_regex: str, max_lines: int = 12) -> list:
    out, on = [], False
    for ln in text.splitlines():
        if ln.startswith("## "):
            if on:
                break
            on = bool(re.search(title_regex, ln))
            continue
        if on and ln.strip():
            out.append(ln.rstrip())
    return out[:max_lines]


def _block(text: str, tag: str) -> str:
    m = re.search(rf"<!-- {tag}-START -->\n(.*?)\n<!-- {tag}-END -->", text, flags=re.S)
    return m.group(1).strip() if m else f"[THIEU {tag} trong AIMS_MANUAL §8.1 — doc docs/iso/AIMS_MANUAL.md]"


def queue(st: str) -> str:
    """Hang doi phien (AIMS_MANUAL §11b): 'dang lam #K …; cho #… '. Rong -> chuoi bao rong."""
    # RPT-056 GĐ 1 (Tin #2547 / #2558): dòng thật dạng "| (phiên 65) 3 · Tin #… |" — regex cũ chỉ khớp "| 3 |" nên báo "trống"
    # SAI ở mọi tin. Nay: lấy dòng của phiên MỚI NHẤT (số phiên lớn nhất); vẫn nhận dạng cũ "| 3 |".
    tat_ca = [x for x in _section(st, r"HÀNG ĐỢI PHIÊN", 120) if re.match(r"^\| (\(phiên \d+\) )?\d+", x)]
    so_phien = [int(m.group(1)) for x in tat_ca if (m := re.match(r"^\| \(phiên (\d+)\)", x))]
    rows = [x for x in tat_ca if f"(phiên {max(so_phien)})" in x] if so_phien else [x for x in tat_ca if re.match(r"^\| \d+ \|", x)]
    def tt(r):                   # phiên 66: xét ĐẦU ô trạng thái — "XONG … · CHỜ: …" từng bị đếm là CHỜ (nhắc sai)
        c = [x.strip() for x in r.strip().strip("|").split("|")]
        return re.sub(r"[*_]", "", c[-1] if c else "").strip().upper()
    doing = [r for r in rows if tt(r).startswith("ĐANG LÀM")]
    waiting = [r for r in rows if tt(r).startswith(("ĐANG CHỜ", "CHỜ"))]

    def short(r):
        c = [x.strip() for x in r.strip("|").split("|")]
        return f"#{c[0]} {c[1][:70]}"
    if not rows:
        return "[Hàng đợi phiên] trống — việc Andy giao: ghi vào PROJECT_STATUS \"HÀNG ĐỢI PHIÊN\" (QĐ 275: ghi để theo dõi, không chặn)."
    return ("[Hàng đợi phiên] ĐANG LÀM: " + ("; ".join(short(r) for r in doing) or "—") +
            " | CHỜ: " + ("; ".join(short(r) for r in waiting) or "—") +
            f" | tổng {len(rows)} việc (§11b: việc mới → ghi CHỜ, 1 việc đang làm)")


def build() -> str:
    st, man = _read(STATUS), _read(MANUAL)
    out = ["[ALN memory digest] Nguon: PROJECT_STATUS.md + docs/iso/AIMS_MANUAL.md §8.1. Ban trich chi la goi y — doc tep that truoc khi lam."]
    # ALN-371 / QĐ 393 (ngân sách ngữ cảnh, RPT-056 §H.5): chỉ đoạn ĐẦU của WORKING_ON (phiên hiện hành) — trước đây nạp
    # 8 đoạn = lịch sử nhiều phiên (~8.400 ký tự). "VIỆC CẦN LÀM TIẾP" trong PROJECT_STATUS là ghi chú phiên 40–60 đã cũ
    # (đầu mục ghi nguồn sống = backlog.py) → không nạp nữa, chỉ trỏ nguồn sống.
    wo = _section(st, r"WORKING_ON", 1)
    w = wo[0] if wo else "[khong tim thay muc WORKING_ON trong PROJECT_STATUS]"
    out.append("WORKING_ON: " + (w if len(w) <= WO_TOI_DA else w[:WO_TOI_DA] + " … [cắt — đọc PROJECT_STATUS WORKING_ON]"))
    out.append(queue(st))
    out.append("VIEC TIEP THEO: nguồn sống `python scripts/backlog.py` (Waiting Andy · In Progress · To Do) + mục TIẾP trong WORKING_ON")
    opened = [x for x in _section(st, r"^## VIỆC MỞ", 40) if re.match(r"^\| (PA|CT|TP)-\d+", x) and "OPEN" in x]
    out.append(f"VIEC MO: {len(opened)} — " + "; ".join(x.split("|")[1].strip() for x in opened[:8]))
    ca = ca_mo(st)
    out.append(f"SAI SOT (CA) DANG MO: {len(ca)}" + (" — mới nhất " + "; ".join(ca[:3]) if ca else ""))
    out.append(_block(man, "REMIND-CARD"))
    return "\n".join(out)


WO_TOI_DA = 2500


def ca_mo(st: str) -> list:
    """CA còn mở. ALN-371: trước chỉ khớp chữ 'OPEN' → báo 1 CA trong khi ~30 CA ghi 'MỞ' / 'Mở' (máy nhắc sai)."""
    ra = []
    for x in _section(st, r"SAI SÓT", 400):
        if re.match(r"^\| CA-\d+", x):
            c = [y.strip() for y in x.strip("|").split("|")]
            tt = re.sub(r"[*_]", "", c[-1]).strip().lower()
            if tt.startswith(("mở", "open")):
                ra.append(c[0])
    return ra


def hai_bang_line() -> str:
    """QĐ 336 / 337: tài liệu kiến trúc / FID / EXP lệch HAI BẢNG (DATASET_TABLE + Sổ đặc tính) → 1 dòng cảnh báo mỗi tin."""
    try:
        import importlib.util
        spec = importlib.util.spec_from_file_location("check_docs", Path(__file__).with_name("check_docs.py"))
        cd = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(cd)
        loi = cd.hai_bang_thieu()
    except Exception as e:      # noqa: BLE001
        return f"[2 BẢNG] không kiểm được ({type(e).__name__}) — tự kiểm link DATASET_TABLE + Sổ đặc tính trước khi trả lời"
    if not loi:
        return ""
    return f"[2 BẢNG LỆCH {len(loi)} chỗ — sửa cùng lượt, không chặn việc OPERATE (QĐ 337 / 382)] " + " · ".join(loi[:3]) + (" …" if len(loi) > 3 else "")


def sad_line() -> str:
    """Andy Tin #2214: SAD đổi → mọi tài liệu đồng bộ (AIMS §8.1b) + Word kế hoạch không cũ → 1 dòng cảnh báo mỗi tin."""
    try:
        import importlib.util
        spec = importlib.util.spec_from_file_location("check_docs", Path(__file__).with_name("check_docs.py"))
        cd = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(cd)
        loi = cd.sad_dong_bo_thieu()
    except Exception as e:      # noqa: BLE001
        return f"[SAD ĐỒNG BỘ] không kiểm được ({type(e).__name__}) — tự rà AIMS §8.1b"
    if not loi:
        return ""
    return f"[SAD ĐỔI — {len(loi)} chỗ chưa đồng bộ — sửa cùng lượt, không chặn việc OPERATE (AIMS §8.1b / QĐ 382)] " + " · ".join(loi[:4]) + (" …" if len(loi) > 4 else "")


def so_cai_line() -> str:
    """So cai thieu su kien chinh (AIMS §11d L1, Andy #414, CA-018) — dung chung ham voi check_docs. Loi doc -> bao, khong im lang."""
    try:
        import importlib.util
        spec = importlib.util.spec_from_file_location("check_docs", Path(__file__).with_name("check_docs.py"))
        cd = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(cd)
        miss = cd.so_cai_thieu()
    except Exception as e:      # noqa: BLE001
        return f"[Sổ cái] không kiểm được ({type(e).__name__}) — tự kiểm SO_CAI trước khi trả lời"
    if not miss:
        return ""
    return "[Sổ cái thiếu — nên ghi SC-… (QĐ 275: cảnh báo, không chặn)] " + " · ".join(miss)


TIN_DIR = ROOT / "runs" / "tin"          # ngoai git (runs/ trong .gitignore)
TIN_BAT_DAU = 1001                        # AIMS §11b Q4b: so cuoi co ghi = #960 (phien 19); phien 20-39 khong dem -> bat dau lai #1001


def cap_so_tin(prompt: str = "", thu_muc: Path = None) -> int:
    """Cap so tin moi cho Andy (Q4b): tang bo dem, ghi nhat ky jsonl. Tra ve so vua cap."""
    import datetime
    d = Path(thu_muc) if thu_muc else TIN_DIR
    d.mkdir(parents=True, exist_ok=True)
    f = d / "dem_tin.json"
    so = TIN_BAT_DAU - 1
    if f.exists():
        try:
            so = int(json.loads(f.read_text(encoding="utf-8"))["so_cuoi"])
        except Exception:
            pass
    so += 1
    f.write_text(json.dumps({"so_cuoi": so}), encoding="utf-8")
    dong = {"tin": so, "luc": datetime.datetime.now().isoformat(timespec="seconds"),
            "dau": (prompt or "").strip().replace("\n", " ")[:160]}
    with open(d / "nhat_ky_tin.jsonl", "a", encoding="utf-8") as g:
        g.write(json.dumps(dong, ensure_ascii=False) + "\n")
    return so


_SESSION_ID = None   # session_id của hook UserPromptSubmit (do _doc_prompt_hook đọc) → cờ duyệt K4 theo phiên


def _doc_prompt_hook() -> str:
    """Hook UserPromptSubmit gui JSON qua stdin ({"prompt": ...}); chay tay (tty) -> bo qua."""
    try:
        if sys.stdin is None or sys.stdin.isatty():
            return None
        raw = sys.stdin.buffer.read().decode("utf-8", errors="replace")  # Windows: stdin mac dinh cp1252 -> loi dau tieng Viet
        if not raw.strip():
            return None
        d = json.loads(raw)
        global _SESSION_ID
        _SESSION_ID = d.get("session_id")   # Tin #2602: cờ duyệt K4 theo phiên (phiên song song từng ghi đè cờ chung)
        return d.get("prompt", "") or "(chỉ ảnh / không chữ)"   # tin Andy chỉ có ảnh vẫn cấp số
    except Exception:
        return ""


def _backlog_cho(bl: Path = ROOT / "configs" / "backlog.yaml", toi_da: int = 4) -> list:
    """Quyết định THẬT chờ Andy = mục backlog `Waiting Andy` ưu tiên 1 (sau dọn backlog Tin #2405). Chỉ đọc."""
    try:
        import yaml
        d = yaml.safe_load(bl.read_text(encoding="utf-8"))
    except Exception:            # noqa: BLE001
        return []
    ds = d if isinstance(d, list) else (d.get("items") or [])
    def that(i):                 # đã phân loại → chỉ WAITING_ANDY (UNKNOWN không hiện) · chưa phân loại → ưu tiên 1
        return i.get("phan_loai") == "WAITING_ANDY" if "phan_loai" in i else i.get("uu_tien") == 1
    cho = [i for i in ds if isinstance(i, dict) and i.get("trang_thai") == "Waiting Andy" and that(i)]
    cho.sort(key=lambda i: i.get("uu_tien") or 9)
    return [f"{i['key']} {str(i.get('ten', ''))[:40]}" for i in cho][:toi_da]


def cho_line(s1: Path = ROOT / "runs" / "STAGE1", bl: Path = ROOT / "configs" / "backlog.yaml") -> str:
    """QĐ 382 (d) / Andy Tin #2403 / #2405: 1 dòng ngắn mỗi tin — "Đang chờ Andy: … · Claude tiếp tục: …". CHỈ ĐỌC runs/STAGE1 + backlog.
    Lô chờ chấm = có review/duyet.html, chưa có verify_ket_qua*.json · có tệp chấm mà chưa chi_so.json = Claude nợ xử lý.
    Một mục chờ Andy KHÔNG chặn việc khác (QĐ 382 quy tắc 2)."""
    cho, no = [], []
    for d in sorted(s1.glob("lo_*")):
        rv = d / "review"
        if not (rv / "duyet.html").exists():
            continue
        lo = d.name[3:]
        if not list(rv.glob("verify_ket_qua*.json")):
            cho.append(lo)
        elif not (d / "chi_so.json").exists():
            no.append(lo)
    andy = ([f"chấm lô {', '.join(cho)}"] if cho else []) + _backlog_cho(bl)
    vi = " · ".join(andy) if andy else "không có"
    if no:
        ke = f"CLAUDE NỢ — xử lý lô {', '.join(no)} ngay (stage1_xu_ly_lo.py --lo … --tong --ap)"
    elif cho:
        ke = "việc OPERATE độc lập (backlog To Do / In Progress) — không chờ lô đang chấm"
    else:
        ke = "LÔ KẾ CHƯA DỰNG — dựng ngay (stage1_chon_lo.py → stage1_trang.py → kiem_trang_cham.py)"
    return f"[Đang chờ Andy: {vi} / Claude tiếp tục: {ke}]"


def dong_tin(so: int) -> str:
    return f"[Tin #{so}] Claude: đầu câu trả lời ghi **Tin #{so}**; tin Andy có nhiều mục → mỗi mục trả lời ghi #{so}.1, #{so}.2 … (AIMS §11b Q4b)"


def dong_moi_tin() -> list:
    """Các dòng nhắc nạp vào MỖI tin (sau dòng số tin). Tách hàm để scripts/quy_tac.py đo ngân sách (ALN-371) mà không cấp số tin."""
    ra = [_block(_read(MANUAL), "REMIND-LINE"), queue(_read(STATUS)), cho_line()]
    return ra + [x for x in (so_cai_line(), hai_bang_line(), sad_line()) if x]


def main(argv) -> int:
    if "--line" in argv:
        pr = _doc_prompt_hook()
        if pr and pr.lstrip().startswith(("<task-notification", "[SYSTEM NOTIFICATION", "<system-reminder")):
            pr = None   # thông báo máy (nền xong …) — không phải tin Andy, không cấp số
        if pr is None:  # chay tay / khong co tin Andy -> khong cap so (tranh nhay so)
            print("[Tin #?] chay tay — khong cap so")
        else:            # RPT-056 GĐ 1: cờ quyền K4 từ tin Andy (chỉ sống tới tin kế) — hook PreToolUse chan_hanh_dong.py đọc
            try:
                sys.path.insert(0, str(ROOT / "scripts"))
                import chan_hanh_dong
                q = chan_hanh_dong.ghi_co(pr, _SESSION_ID)
                if q:
                    print(f"[Cờ duyệt K4] tin này mở quyền: {', '.join(q)} (chỉ tới tin kế tiếp)")
            except Exception as e:  # noqa: BLE001
                print(f"[Cờ duyệt K4] lỗi ghi cờ: {e}")
        so = cap_so_tin(pr) if pr is not None else None
        if so: print(dong_tin(so))
        for x in dong_moi_tin():
            print(x)
    elif "--json" in argv:
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "SessionStart", "additionalContext": build()}}, ensure_ascii=False))
    else:
        print(build())
    return 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:]))
