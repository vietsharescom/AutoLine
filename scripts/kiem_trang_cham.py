"""Tự kiểm trang chấm Stage 1 TRƯỚC khi giao Andy (GPT.md Tin #2399: Andy không làm người kiểm thử UI).
Mở duyet.html bằng Edge headless (Playwright) → lỗi JS · ảnh hỏng (naturalWidth = 0) · số ô hiện · ảnh chụp review/_kiem.png.
    python scripts/kiem_trang_cham.py --lo OP02          # mã thoát 1 nếu có lỗi
"""
import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def kiem(html: Path, chup: Path | None = None) -> dict:
    from playwright.sync_api import sync_playwright
    loi = []
    with sync_playwright() as p:
        b = p.chromium.launch(channel="msedge", headless=True)
        pg = b.new_page(viewport={"width": 1600, "height": 1000})
        pg.on("pageerror", lambda e: loi.append(f"JS: {e}"))
        pg.on("console", lambda m: loi.append(f"console: {m.text}") if m.type == "error" else None)
        pg.set_default_timeout(30000)
        pg.goto(html.resolve().as_uri(), wait_until="load")
        pg.wait_for_timeout(1500)                                       # ảnh lazy trong khung nhìn tải xong
        hong = pg.evaluate("[...document.images].filter(i => i.complete && i.getBoundingClientRect().top < innerHeight"
                           " && i.naturalWidth === 0).map(i => i.src)")  # chỉ ảnh đã tải trong khung nhìn (lazy ngoài khung bỏ qua)
        n_img = pg.evaluate("document.images.length")
        n_o = pg.evaluate("document.querySelectorAll('.o').length")
        if chup:
            pg.screenshot(path=str(chup), full_page=False)
        b.close()
    loi += [f"ảnh hỏng: {s}" for s in hong]
    return {"loi": loi, "n_anh_the": n_img, "n_o": n_o}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--lo", required=True)
    a = ap.parse_args(argv)
    rv = ROOT / "runs/STAGE1" / f"lo_{a.lo}" / "review"
    r = kiem(rv / "duyet.html", rv / "_kiem.png")
    print(f"lô {a.lo}: {r['n_o']} ô · {r['n_anh_the']} thẻ ảnh · lỗi {len(r['loi'])}", *r["loi"][:10], sep="\n  ")
    return 1 if r["loi"] else 0


if __name__ == "__main__":
    sys.exit(main())
