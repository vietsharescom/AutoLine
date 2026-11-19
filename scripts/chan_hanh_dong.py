"""RPT-056 GĐ 1 (QĐ 390 / 391 / 392, Andy Tin #2558) — tầng D EXECUTION CONTROL: máy bảo vệ quyền Andy (K4).

Hai phần:
  ghi_co(prompt)  — gọi từ hook UserPromptSubmit (session_digest.py --line): đọc tin Andy, ghi QUYỀN Andy vừa cho vào
                    runs/_phien/duyet.json. Mỗi tin ghi đè → quyền chỉ sống tới tin kế tiếp.
  main()          — hook PreToolUse (Bash · PowerShell · Write · Edit · NotebookEdit): lệnh K4 khi CHƯA có quyền → deny.

Chặn khi chưa có quyền:  git commit · git push · xoá (Remove-Item / rm / del / rmdir / git rm / git clean) ·
                          di chuyển (Move-Item / mv / git mv / Rename-Item) · ghi tệp NGOÀI dự án (Write / Edit / NotebookEdit).
Chặn LUÔN (không cờ nào mở): `--no-verify` (bỏ qua git hook — CLAUDE.md cấm).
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
LENH = {
    "commit": r"\bgit\b[^|;&\n]*\bcommit\b",
    "push": r"\bgit\b[^|;&\n]*\bpush\b",
    "xoa": r"(?<![\w-])(Remove-Item|rm|rmdir|rd|del|erase)(?![\w-])|\bgit\s+(rm|clean)\b|shutil\.rmtree|os\.remove|\.unlink\(",
    "di_chuyen": r"(?<![\w-])(Move-Item|mv|move|Rename-Item)(?![\w-])|\bgit\s+mv\b",
}


def quyen_tu_tin(prompt: str | None) -> list[str]:
    t = (prompt or "").lower()
    return sorted(k for k, rx in QUYEN.items() if re.search(rx, t))


def ghi_co(prompt: str | None) -> list[str]:
    q = quyen_tu_tin(prompt)
    CO.parent.mkdir(parents=True, exist_ok=True)
    CO.write_text(json.dumps({"quyen": q, "tin": (prompt or "")[:120]}, ensure_ascii=False), encoding="utf-8")
    return q


def doc_co() -> set:
    try:
        return set(json.loads(CO.read_text(encoding="utf-8")).get("quyen", []))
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


def main() -> int:
    try:
        raw = sys.stdin.buffer.read().decode("utf-8", errors="replace")
        d = json.loads(raw) if raw.strip() else {}
        ly_do = quyet(d.get("tool_name", ""), d.get("tool_input") or {}, doc_co())
        if ly_do:
            sys.stdout.reconfigure(encoding="utf-8")
            print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny",
                                                     "permissionDecisionReason": ly_do}}, ensure_ascii=False))
    except Exception:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
