"""RPT-056 GĐ 1 (QĐ 390 / 391 / 392, Andy Tin #2558) — tầng D EXECUTION CONTROL: máy bảo vệ quyền Andy (K4).

Hai phần:
  ghi_co(prompt)  — gọi từ hook UserPromptSubmit (session_digest.py --line): đọc tin Andy, ghi QUYỀN Andy vừa cho vào
                    runs/_phien/duyet/<session_id>.json (Tin #2602: riêng từng phiên; không có session_id → duyet.json).
                    Mỗi tin ghi đè tệp của phiên mình → quyền chỉ sống tới tin kế tiếp của CHÍNH phiên đó.
  main()          — hook PreToolUse (Bash · PowerShell · Write · Edit · NotebookEdit): lệnh K4 khi CHƯA có quyền → deny.

Chặn khi chưa có quyền:  git commit · git push · xoá (Remove-Item / rm / del / rmdir / git rm / git clean) ·
                          di chuyển (Move-Item / mv / git mv / Rename-Item) · ghi tệp NGOÀI dự án (Write / Edit / NotebookEdit).
Chặn LUÔN (không cờ nào mở): `--no-verify` (bỏ qua git hook — CLAUDE.md cấm) · lệnh GHI vào D:\\LineVue_Label /
D:\\Auto_Label (SRS-NFR-003 — luật lấy từ hook_guard.readonly_violation, gộp phiên 66 RPT-056 §J dòng 4).
Cho qua: xoá / di chuyển chỉ trong scratchpad Claude (Temp\\claude) · ghi vào dự án / scratchpad / memory dự án.

GIỚI HẠN (ghi thật, RPT-056 §D dòng 6): chỉ thấy CHUỖI LỆNH — không thấy bên trong script Python (`python x.py` tự xoá được);
nhận diện bằng mẫu → có thể chặn nhầm (vd chuỗi "git commit" trong mẫu tìm kiếm) hoặc lọt cách viết lạ. Luôn thoát 0.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CO = ROOT / "runs/_phien/duyet.json"
CHO_GHI = [ROOT, Path(r"C:\Users\PC\AppData\Local\Temp\claude"), Path.home() / ".claude/projects/d--AutoLine/memory"]
SCRATCH = "appdata\\local\\temp\\claude"

# Quyền từ tin Andy: tin BẮT ĐẦU bằng lệnh, hoặc có cụm đồng ý rõ ràng (tránh "khi nào cần commit…" thành quyền)
QUYEN = {
    "commit": r"^\s*(commit\b|ok\s+commit|đồng ý commit)|\b(hãy commit|commit đi|commit luôn|cho (phép )?commit|đồng ý commit)\b",
    "push": r"^\s*(push\b|ok\s+push|đồng ý push)|\b(hãy push|push đi|push luôn|cho (phép )?push|đồng ý push)\b",
    "xoa": r"^\s*(xoá|xóa|delete)\b|\b(xoá đi|xóa đi|cho (phép )?(xoá|xóa)|đồng ý (xoá|xóa)|ok (xoá|xóa))\b",
    "di_chuyen": r"^\s*(di chuyển|move)\b|\b(cho (phép )?di chuyển|đồng ý di chuyển|ok di chuyển)\b",
    "ghi_ngoai": r"\b(cho (phép )?ghi (ra )?ngoài|đồng ý ghi (ra )?ngoài)\b",
}
# Phiên 66 (Tin #2563 / #2565): chỉ nhận LỆNH ở vị trí lệnh — `git` là từ đứng đầu lệnh (không phải `.git/…`), theo sau là
# tuỳ chọn toàn cục (-c x=y · -C dir · --no-pager) rồi đúng lệnh con. Trước đây `Test-Path .git/hooks/pre-commit` bị chặn nhầm
# vì `\bgit\b` khớp `.git` và `\bcommit\b` khớp `pre-commit`.
_DAU = r"(?:^|(?<=[\s;|&(]))"  # đầu lệnh: đầu chuỗi hoặc sau khoảng trắng / ; | & (
_GIT = _DAU + r"git(?:\.exe)?(?:\s+-{1,2}[\w-]+(?:[= ]\S+)?)*\s+"
LENH = {
    "commit": _GIT + r"commit(?![\w-])",
    "push": _GIT + r"push(?![\w-])",
    "xoa": _DAU + r"(Remove-Item|rm|rmdir|rd|del|erase)(?![\w./\\-])|" + _GIT + r"(rm|clean)(?![\w-])"
           r"|shutil\.rmtree|os\.remove|\.unlink\(",
    "di_chuyen": _DAU + r"(Move-Item|mv|move|Rename-Item)(?![\w./\\-])|" + _GIT + r"mv(?![\w-])",
}


_THE_MAY = re.compile(r"<(ide_[a-z_]+|system-reminder|pasted_content)[^>]*>.*?</\1[^>]*>", re.S | re.I)


def lam_sach_tin(prompt: str | None) -> str:
    """Bỏ thẻ do IDE / hệ thống chèn (vd VS Code thêm `<ide_opened_file>…</ide_opened_file>` vào ĐẦU tin — Tin #2573 "commit"
    từng không mở quyền vì mẫu `^commit` không khớp). Nội dung dán (pasted_content) cũng bỏ: lệnh trong tài liệu dán ≠ lệnh Andy."""
    return _THE_MAY.sub(" ", prompt or "").strip()


def quyen_tu_tin(prompt: str | None) -> list[str]:
    t = lam_sach_tin(prompt).lower()
    return sorted(k for k, rx in QUYEN.items() if re.search(rx, t))


CO_PHIEN = ROOT / "runs/_phien/duyet"   # Tin #2602: một tệp cờ MỖI phiên — duyet/<session_id>.json


def tep_co(session_id: str | None = None, goc: Path | None = None) -> Path:
    """Tệp cờ của phiên. Tin #2598: cờ chung `duyet.json` bị phiên song song (Andy gõ 'end' ở đó) ghi đè → quyền
    'cho phép ghi ngoài' mất trước khi dùng. Có session_id → tệp riêng phiên; không có (chạy tay / test cũ) → tệp chung."""
    sid = re.sub(r"[^A-Za-z0-9_-]", "", session_id or "")[:80]
    if not sid:
        return goc if goc is not None else CO
    return (goc.parent / "duyet" if goc is not None else CO_PHIEN) / f"{sid}.json"


def ghi_co(prompt: str | None, session_id: str | None = None, goc: Path | None = None) -> list[str]:
    q = quyen_tu_tin(prompt)
    f = tep_co(session_id, goc)
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(json.dumps({"quyen": q, "tin": (prompt or "")[:120], "session_id": session_id}, ensure_ascii=False),
                 encoding="utf-8")
    return q


def doc_co(session_id: str | None = None, goc: Path | None = None) -> set:
    """Có session_id → CHỈ đọc tệp của phiên đó (không lùi về tệp chung — lùi = mở lại lỗi Tin #2598)."""
    try:
        return set(json.loads(tep_co(session_id, goc).read_text(encoding="utf-8")).get("quyen", []))
    except Exception:
        return set()


def _trong(p: Path, goc: Path) -> bool:
    try:
        p.resolve().relative_to(goc.resolve())
        return True
    except (ValueError, OSError):
        return False


def quyet(tool: str, inp: dict, co: set) -> str | None:
    """Trả lý do CHẶN (str) hoặc None (cho qua)."""
    if tool in ("Bash", "PowerShell"):
        c = inp.get("command") or ""
        # RPT-056 §J dòng 4 (Tin #2572): bảo vệ LVL / Auto_Label CHỈ ĐỌC (SRS-NFR-003, QĐ 170) — luật có sẵn trong
        # hook_guard.py (có test) nhưng chưa từng nối vào settings → gộp vào hook đang chạy. Không cờ nào mở (đổi = QĐ mới).
        try:
            sys.path.insert(0, str(ROOT / "scripts"))
            import hook_guard
            ly = hook_guard.readonly_violation(c)
        except Exception:  # noqa: BLE001
            ly = ""
        if ly:
            return f"K3: {ly} — D:\\LineVue_Label / D:\\Auto_Label CHỈ ĐỌC (SRS-NFR-003 · QĐ 170 câu 5–6). Cần đổi ở đó → hỏi Andy."
        if re.search(r"--no-verify\b", c):
            return "`--no-verify` bỏ qua git hook — luôn chặn (CLAUDE.md, RPT-056 GĐ 1)"
        chi_scratch = SCRATCH in c.lower()
        for k, rx in LENH.items():
            if re.search(rx, c, re.I) and k not in co:
                if k in ("xoa", "di_chuyen") and chi_scratch:
                    continue
                ten = {"commit": "commit", "push": "push", "xoa": "xoá", "di_chuyen": "di chuyển"}[k]
                return (f"K4: lệnh {ten} cần Andy duyệt trong tin gần nhất (QĐ 391 / 275). Claude: dừng, báo Andy "
                        f"(tệp · lý do · đề xuất) và chờ Andy gõ lệnh '{ten}'.")
        return None
    if tool in ("Write", "Edit", "NotebookEdit"):
        f = inp.get("file_path") or inp.get("notebook_path") or ""
        if f and not any(_trong(Path(f), g) for g in CHO_GHI) and "ghi_ngoai" not in co:
            return f"K3: ghi tệp ngoài dự án ({f}) cần Andy duyệt (CLAUDE.md §8, RPT-056 GĐ 1)."
    return None


NHAT_KY = ROOT / "runs/_phien/chan.jsonl"


def ghi_nhat_ky_chan(tool: str, inp: dict, ly_do: str, f: Path = None) -> None:
    """ALN-371 bias audit (RPT-056 §H.7): mỗi lần chặn ghi 1 dòng → scripts/quy_tac.py đếm số lần chặn / phiên (đối trọng
    'chặn nhầm làm chậm việc'). Lỗi ghi không được làm hỏng hook."""
    import datetime
    try:
        f = f or NHAT_KY
        f.parent.mkdir(parents=True, exist_ok=True)
        lenh = inp.get("command") or inp.get("file_path") or inp.get("notebook_path") or ""
        with open(f, "a", encoding="utf-8") as g:
            g.write(json.dumps({"luc": datetime.datetime.now().isoformat(timespec="seconds"), "tool": tool,
                                "lenh": str(lenh)[:200], "ly_do": ly_do[:80]}, ensure_ascii=False) + "\n")
    except Exception:
        pass


def main() -> int:
    try:
        raw = sys.stdin.buffer.read().decode("utf-8", errors="replace")
        d = json.loads(raw) if raw.strip() else {}
        ly_do = quyet(d.get("tool_name", ""), d.get("tool_input") or {}, doc_co(d.get("session_id")))
        if ly_do:
            ghi_nhat_ky_chan(d.get("tool_name", ""), d.get("tool_input") or {}, ly_do)
            sys.stdout.reconfigure(encoding="utf-8")
            print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny",
                                                     "permissionDecisionReason": ly_do}}, ensure_ascii=False))
    except Exception:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
