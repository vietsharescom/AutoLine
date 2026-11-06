"""ALN-189 — trang xem 39 ảnh cách ly `old_old_defect_folder` (RPT-007 R18, configs/gold_registry.yaml quarantined_videos).
Chỉ dựng trang HTML trỏ tới ảnh tại chỗ (không chép ảnh, không đọc nhãn). Andy chọn từng ảnh → nút "Tải lựa chọn" lưu JSON.
    python scripts/xem_anh_cach_ly.py   → runs/ALN-189/xem_39_anh.html (ngoài git — ảnh khách)"""
import html
import json
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
THU_MUC = ROOT / "data/raw/linevue/anomaly"
OUT = ROOT / "runs/ALN-189"
CHON = [("hiem", "Có vết lớp hiếm (crushed · deposit · welded · broken · bent · spaced)"),
        ("thuong", "Có vết thường (long scratch)"),
        ("khong", "Không dùng (không rõ vết / không phải cáp / trùng)")]


def main():
    anh = sorted(p for p in THU_MUC.iterdir() if "old_old_defect_folder" in p.name)
    if len(anh) != 39:
        raise SystemExit(f"DỪNG: mong 39 ảnh, thấy {len(anh)}")
    OUT.mkdir(parents=True, exist_ok=True)
    the = []
    for k, p in enumerate(anh, 1):
        with Image.open(p) as im:
            w, h, fmt = im.width, im.height, im.format
        src = Path("../../data/raw/linevue/anomaly") / p.name
        radio = "".join(f'<label><input type="radio" name="a{k}" value="{v}"> {html.escape(t)}</label><br>' for v, t in CHON)
        the.append(f'<div class="o"><a href="{src.as_posix()}" target="_blank"><img src="{src.as_posix()}" loading="lazy"></a>'
                   f'<div class="t"><b>C{k:02d}</b> · {w} × {h} · {fmt} · <span class="n">{html.escape(p.name)}</span></div>'
                   f'<div class="r" data-ten="{html.escape(p.name)}" data-k="a{k}">{radio}'
                   f'<input type="text" placeholder="ghi chú (lớp thấy được…)" style="width:95%"></div></div>')
    trang = f"""<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><title>ALN-189 — 39 ảnh cách ly</title>
<style>body{{font-family:Segoe UI,Arial,sans-serif;margin:16px;background:#fcfcfb}}.g{{display:grid;grid-template-columns:repeat(2,1fr);gap:14px}}
.o{{border:1px solid #e4e3de;border-radius:6px;padding:8px;background:#fff}}img{{width:100%;cursor:zoom-in}}.t{{font-size:12px;color:#52514e;margin:4px 0}}
.n{{font-family:Consolas,monospace;font-size:11px}}.r{{font-size:13px}}button{{font-size:14px;padding:6px 14px}}</style></head><body>
<h2>ALN-189 — 39 ảnh <code>old_old_defect_folder</code> (đang cách ly, RPT-007 R18)</h2>
<p>Ảnh khách gốc, chỉ xem — không chép, không có nhãn. Bấm ảnh để mở cỡ thật. Chọn mỗi ảnh một ô, rồi bấm <b>Tải lựa chọn</b> (lưu JSON vào thư mục Tải về) và gửi lại cho Claude.</p>
<button onclick="tai()">Tải lựa chọn</button> <span id="dem"></span>
<div class="g">{''.join(the)}</div>
<p><button onclick="tai()">Tải lựa chọn</button></p>
<script>
function tai(){{const o=[];document.querySelectorAll('.r').forEach(r=>{{const c=r.querySelector('input[type=radio]:checked');
o.push({{anh:r.dataset.ten,chon:c?c.value:null,ghi_chu:r.querySelector('input[type=text]').value}})}});
const n=o.filter(x=>x.chon).length;document.getElementById('dem').textContent=n+' / '+o.length+' ảnh đã chọn';
const b=new Blob([JSON.stringify({{viec:'ALN-189',lua_chon:o}},null,1)],{{type:'application/json'}});
const a=document.createElement('a');a.href=URL.createObjectURL(b);a.download='aln189_lua_chon.json';a.click();}}
</script></body></html>"""
    (OUT / "xem_39_anh.html").write_text(trang, encoding="utf-8")
    (OUT / "danh_sach.json").write_text(json.dumps([{"ma": f"C{k:02d}", "anh": p.name} for k, p in enumerate(anh, 1)], ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"ok {len(anh)} ảnh → {(OUT / 'xem_39_anh.html').relative_to(ROOT)}")


if __name__ == "__main__":
    main()
