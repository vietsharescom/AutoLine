"""EXP-141 B10 (QĐ 377 D1 / D5 · QĐ 378): màn hình review Stage 0 — box tô MÀU CỜ + tên lớp máy, góc màn hình luôn hiện số.

Khác trang_duyet_nhanh.py (lô 1 / 2, giữ nguyên): viền theo cờ 🔴 nghi lỗi · ⚪ dưới ngưỡng · 🟠 vùng ABRASION · ◌ chưa đo
(NO_VALID_MASK — vẫn hiện, vẫn tính) · nút ✓ Đúng / ✗ Sai / ? Chưa chắc · đổi lớp (= Đúng, lớp mới) · ✎ sửa box ·
＋ VẼ THÊM chỗ máy sót (kéo chuột trên ảnh toàn cảnh, chọn lớp) · bảng số trực tiếp: giây / ảnh · tổng thao tác ·
% box đúng · % cờ đỏ đúng · cờ bắt lỗi · số vết vẽ thêm. Giây = `active_seconds` (chỉ đếm khi cửa sổ có focus và có thao tác ≤ 30 s).
Vào: <thu_muc>/goi_verify.json  {ten, lop_chon[], dinh_nghia{lop: chữ}, roi[{ma, anh, w, h, video, cap, de_xuat[{id, box xywh, lop, co, nguon, nhan_co}]}]}
Ra:  <thu_muc>/duyet.html + <thu_muc>/o/*.jpg · Andy bấm "Tải kết quả" → verify_ket_qua.json (mọi thao tác + log + them[]).
    python scripts/trang_duyet_b10.py <thu_muc>
"""
import json
import sys
from pathlib import Path

from PIL import Image, ImageDraw

CO_MAU = {"do": (220, 40, 40), "xam": (150, 150, 150), "cam": (255, 140, 0), "chua_do": (90, 120, 200), "an": (255, 255, 255)}   # "an" = ẩn cờ (lô Y)
CO_MAU_VE = {"xam": (255, 255, 255)}      # Andy Tin #2327: box xám vẽ màu TRẮNG viền đen (xám không thấy trên cáp)
CO_MAU_TOAN = CO_MAU_VE
CO_HOP_LE = set(CO_MAU)
CAM_TRONG_GOI = ("bay", "loai_bay", "goc_bay", "trap")


def kiem_goi(goi: dict) -> None:
    """Gói hợp lệ: mỗi đề xuất có id / box / lop / co (cờ ∈ 4 loại), không mang khoá bẫy, id không trùng."""
    ids = set()
    for k in ("ten", "lop_chon", "roi"):
        if k not in goi:
            raise ValueError(f"gói thiếu {k}")
    for r in goi["roi"]:
        for d in r["de_xuat"]:
            if not {"id", "box", "lop", "co"} <= set(d):
                raise ValueError(f"đề xuất thiếu id / box / lop / co ở {r['ma']}")
            if d["co"] not in CO_HOP_LE:
                raise ValueError(f"cờ lạ {d['co']} ở {d['id']}")
            if any(x.lower() in CAM_TRONG_GOI for x in d):
                raise ValueError(f"gói lộ khoá bẫy ở {d['id']}")
            if d["id"] in ids:
                raise ValueError(f"id trùng {d['id']}")
            ids.add(d["id"])


def goc(dr, x, y, w, h, k, mau):
    """4 góc lùi ra ngoài box 3 px — không đè lên vết (Andy Tin #2019)."""
    # Andy Tin #2326: góc xám mảnh không thấy trên nền cáp sáng → góc dày hơn + viền đen bao ngoài (nổi trên mọi nền)
    # + đường viền mảnh nét đứt quanh box (lùi ra ngoài, không đè vết)
    g, n, lw = 4 * k, max(18 * k, 0.35 * min(w, h)), max(3, round(3.5 * k))
    x0, y0, x1, y1 = x - g, y - g, x + w + g, y + h + g
    for mau_, rong in (((0, 0, 0), lw + max(2, round(2 * k))), (mau, lw)):
        for cx, cy, sx, sy in ((x0, y0, 1, 1), (x1, y0, -1, 1), (x0, y1, 1, -1), (x1, y1, -1, -1)):
            dr.line([(cx, cy), (cx + sx * n, cy)], fill=mau_, width=rong)
            dr.line([(cx, cy), (cx, cy + sy * n)], fill=mau_, width=rong)
    buoc, lw2 = max(6 * k, 4), max(1, round(1.2 * k))
    for (ax, ay), (bx, by) in (((x0, y0), (x1, y0)), ((x1, y0), (x1, y1)), ((x1, y1), (x0, y1)), ((x0, y1), (x0, y0))):
        L = max(abs(bx - ax), abs(by - ay))
        m = int(L // (2 * buoc))
        for i in range(m):
            t0, t1 = 2 * i * buoc / L, (2 * i + 1) * buoc / L
            dr.line([(ax + (bx - ax) * t0, ay + (by - ay) * t0), (ax + (bx - ax) * t1, ay + (by - ay) * t1)], fill=mau, width=lw2)


def cat_o(im, d, ra, mask=None):
    """Andy Tin #2317: ô GỐC (xác nhận hiện tượng — chỉ 4 góc ngoài box) + ô MASK cùng khung (kiểm ranh giới pixel)."""
    x, y, w, h = d["box"]
    m = max(w, h, 60)
    x0, y0, x1, y1 = int(max(0, x - m)), int(max(0, y - m)), int(min(im.width, x + w + m)), int(min(im.height, y + h + m))
    c = im.crop((x0, y0, x1, y1)).convert("RGB")
    k = max(c.width, c.height) / 260
    goc(ImageDraw.Draw(c), x - x0, y - y0, w, h, k, CO_MAU_VE.get(d["co"], CO_MAU[d["co"]]))
    c2 = c.copy()
    c.thumbnail((260, 260))
    c.save(ra, quality=88)
    if mask is not None:
        mk = mask.crop((x0, y0, x1, y1)).convert("L")
        lop = Image.new("RGB", c2.size, (0, 255, 255) if d["co"] != "cam" else (255, 0, 255))
        c2 = Image.composite(Image.blend(c2, lop, 0.55), c2, mk)
        dr = ImageDraw.Draw(c2)
        dr.rectangle([x - x0, y - y0, x - x0 + w, y - y0 + h], outline=CO_MAU[d["co"]], width=max(1, round(k)))
        c2.thumbnail((260, 260))
        c2.save(str(ra).replace(".jpg", "_m.jpg"), quality=88)


def sinh(thu_muc: Path) -> Path:
    thu_muc = Path(thu_muc)
    goi = json.loads((thu_muc / "goi_verify.json").read_text(encoding="utf-8"))
    kiem_goi(goi)
    (thu_muc / "o").mkdir(exist_ok=True)
    for r in goi["roi"]:
        im = Image.open(thu_muc / r["anh"])
        for d in r["de_xuat"]:
            mk = Image.open(thu_muc / d["mask"]) if d.get("mask") and (thu_muc / d["mask"]).exists() else None
            cat_o(im, d, thu_muc / "o" / f"{d['id']}.jpg", mk)
            d["co_mask_anh"] = mk is not None
        t = im.convert("RGB")
        dr = ImageDraw.Draw(t)
        k = max(t.width, t.height) / 520
        for i, d in enumerate(r["de_xuat"]):          # Andy Tin #2327: vẽ cả box xám (dưới ngưỡng) — viền trắng + đen, nhìn thấy trên cáp
            x, y, w, h = d["box"]
            goc(dr, x, y, w, h, k, CO_MAU_TOAN.get(d["co"], CO_MAU[d["co"]]))
            dr.text((x + w + 8 * k, y), str(i), fill=CO_MAU_TOAN.get(d["co"], CO_MAU[d["co"]]))
        t.thumbnail((520, 520))
        t.save(thu_muc / "o" / f"{r['ma']}_toan.jpg", quality=85)
    out = thu_muc / "duyet.html"
    cau = goi.get("cau_hoi")
    html = TPL.replace("__DATA__", json.dumps(goi, ensure_ascii=False)).replace("__TIEU_DE__", goi.get("tieu_de", "Duyệt Stage 0 — X141 (PILOT)"))
    html = html.replace("__CAU_HOI__", f'<div style="margin:8px 16px;padding:10px 14px;border:2px solid #c62828;border-radius:8px;font-size:15px"><b>CÂU HỎI CHẤM (khoá, không đổi giữa lượt):</b> {cau}</div>' if cau else "")
    if cau:                                                  # lô Y: bỏ chú giải màu cờ (cờ ẩn) — chỉ còn câu hỏi chấm
        import re
        html = re.sub(r'<span class="mut">Viền:.*?</span>\s*(?=<button class="to" onclick="tai\(\)">)', "", html, count=1, flags=re.S)
    out.write_text(html, encoding="utf-8")
    return out


TPL = r"""<!doctype html><html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>__TIEU_DE__</title>
<style>
:root{--bg:#f6f7f9;--fg:#1d2330;--mut:#667;--card:#fff;--line:#d5d9e0;--ok:#1a7f37;--bad:#c62828;--unc:#8a6d00;--do:#dc2828;--xam:#969696;--cam:#ff8c00;--cd:#5a78c8}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--bg:#15181e;--fg:#e6e9ef;--mut:#99a;--card:#1f232b;--line:#333a46;--ok:#4cc26a;--bad:#ff6b6b;--unc:#e0c050}}
body{margin:0;background:var(--bg);color:var(--fg);font:14px system-ui,sans-serif}
#top{position:sticky;top:0;z-index:3;display:flex;gap:12px;align-items:center;padding:8px 16px;background:var(--bg);border-bottom:1px solid var(--line);flex-wrap:wrap}
#so{position:fixed;right:12px;bottom:12px;z-index:5;background:var(--card);border:2px solid var(--line);border-radius:10px;padding:8px 12px;font-size:13px;line-height:1.55;box-shadow:0 2px 10px rgba(0,0,0,.2);min-width:210px}
#so b{font-size:15px}
.anh{margin:14px 16px;padding:10px;background:var(--card);border:1px solid var(--line);border-radius:10px}
.dau{display:flex;gap:14px;align-items:flex-start;flex-wrap:wrap}.dau img{width:260px;border-radius:6px;cursor:crosshair}
.luoi{display:flex;flex-wrap:wrap;gap:10px;margin-top:10px}
.o{width:330px;border:3px solid var(--line);border-radius:8px;padding:4px;background:var(--card)}
.cap{display:flex;gap:4px}.cap a,.cap .nomask{flex:1}.cap img{width:100%;display:block;border-radius:4px;cursor:zoom-in}
.nomask{display:flex;align-items:center;justify-content:center;text-align:center;font-size:11px;color:var(--mut);border:1px dashed var(--line);border-radius:4px;min-height:120px}
table.dt{width:100%;font-size:11.5px;border-collapse:collapse;margin-top:3px}table.dt td{padding:0 3px;border-bottom:1px solid var(--line)}table.dt td:last-child{text-align:right;font-variant-numeric:tabular-nums}
.o.dung{border-color:var(--ok)}.o.sai{border-color:var(--bad);opacity:.55}.o.unc{border-color:var(--unc)}
.co{font-size:12px;font-weight:bold;border-radius:4px;padding:1px 5px;margin-top:3px;color:#fff}
.co.do{background:var(--do)}.co.xam{background:var(--xam)}.co.cam{background:var(--cam)}.co.chua_do{background:var(--cd)}
.hang{display:flex;gap:4px;margin-top:4px}.hang button{flex:1;padding:6px 0;border-radius:6px;border:1px solid var(--line);background:var(--card);color:var(--fg);cursor:pointer;font-size:13px}
.hang button.on.d{background:var(--ok);color:#fff}.hang button.on.s{background:var(--bad);color:#fff}.hang button.on.u{background:var(--unc);color:#fff}.hang button.on.t{background:#6b5bd2;color:#fff}.o.trung{border-color:#6b5bd2;opacity:.6}
.da{font-size:13px;font-weight:bold;text-align:center;border-radius:4px;padding:2px;margin-top:4px;color:#fff}.da.giu{background:var(--ok)}.da.bo{background:var(--bad)}.da.chua_chac{background:var(--unc)}.da.trung{background:#6b5bd2}.da.chap_nhan{background:#2f7d8c}.o.cn{border-color:#2f7d8c}.hang button.on.c{background:#2f7d8c;color:#fff}.da.chua{background:transparent;color:var(--mut);font-weight:normal;border:1px dashed var(--line)}
select{width:100%;margin-top:4px;padding:3px;border-radius:6px;border:1px solid var(--line);background:var(--card);color:var(--fg)}
.mut{color:var(--mut)} button.to{padding:6px 12px;border-radius:6px;border:1px solid var(--line);background:var(--card);color:var(--fg);cursor:pointer}
#md{position:fixed;inset:0;background:rgba(0,0,0,.6);display:none;z-index:9;align-items:flex-start;justify-content:center;padding-top:12px;overflow:auto}
#mdk{background:var(--card);border-radius:10px;padding:10px;max-width:96vw}
#cv{display:block;cursor:crosshair;max-width:92vw;max-height:78vh}
.them{font-size:12px;margin-top:6px}.them span{display:inline-block;margin:2px 6px 2px 0;padding:1px 6px;border:1px dashed var(--ok);border-radius:4px}
details{margin-top:4px}
</style></head><body>
<div id="top"><b>__TIEU_DE__</b><span id="tong" class="mut"></span>
<span class="mut">Viền: <b style="color:var(--do)">đỏ = nghi LỖI</b> · <b style="color:var(--xam)">xám = dưới ngưỡng</b> · <b style="color:var(--cam)">cam = vùng ABRASION</b> · <b style="color:var(--cd)">xanh = chưa đo</b> — cờ chỉ là gợi ý, chấm theo chuẩn khách · lớp sai → chọn lớp khác · máy sót vết → <b>＋ Vẽ thêm</b> (hoặc bấm ảnh toàn cảnh)</span>
<button class="to" onclick="tai()">⬇ Tải kết quả</button></div>
__CAU_HOI__<details style="margin:8px 16px"><summary>Định nghĩa lớp LineVue (Sổ DT21 / DT03)</summary><div id="dn"></div></details>
<div id="ds"></div>
<div id="so"></div>
<div id="md"><div id="mdk"><div style="margin-bottom:6px"><b id="mdt"></b> <span id="mdh" class="mut"></span></div><canvas id="cv" width="640" height="640"></canvas>
<div id="mdc" style="margin-top:6px;min-height:34px"></div><div style="margin-top:8px;display:flex;gap:8px;align-items:center;flex-wrap:wrap" id="mdn"></div></div></div>
<script>
const G=__DATA__,LOP=G.lop_chon,KEY="duyet_b10_"+G.ten;let S={};try{S=JSON.parse(localStorage.getItem(KEY)||"{}")}catch(e){}
let lastAct=Date.now(),cur=null;const T0=Date.now();
const NCO_G=G.ten_co||{};const NCO0={an:"box máy",do:"🔴 NGHI LỖI",xam:"⚪ dưới ngưỡng",cam:"🟠 vùng ABRASION",chua_do:"◌ chưa đo (không có mask)"},NCO=Object.assign({},NCO0,NCO_G);   // Stage 1: gói đặt tên cờ riêng (ten_co)
const CHINH=["d_canh","rong_p90","dt","dai","d_L_tb","d_ti_sang","d_ti_toi","d_coh","n_vet"];
const TEN={d_canh:"cạnh (vết − vành)"+(typeof G.nguong_canh==="number"?" · ngưỡng "+G.nguong_canh:" · ngưỡng theo lớp ("+Object.entries(G.nguong_canh||{}).map(([k,v])=>k.slice(0,3)+" "+Math.round(v)).join(" · ")+")"),rong_p90:"rộng p90 (sợi)",dt:"diện tích (sợi²)",dai:"dài (sợi)",d_L_tb:"ΔL* sáng(+) / tối(−)",d_ti_sang:"Δ tỉ lệ px sáng",d_ti_toi:"Δ tỉ lệ px tối",d_coh:"Δ đồng hướng vân",n_vet:"số vết trong box"};
const MAU={an:"#ffffff",do:"#dc2828",xam:"#969696",cam:"#ff8c00",chua_do:"#5a78c8"};
function luu(){try{localStorage.setItem(KEY,JSON.stringify(S))}catch(e){}so()}
function st(ma){return S[ma]||(S[ma]={giay:0,dx:{},them:[],log:[]})}
function lg(ma,a,id){st(ma).log.push([Math.round((Date.now()-T0)/100)/10,a,id]);cur=ma;lastAct=Date.now()}
document.getElementById("dn").innerHTML=Object.entries(G.dinh_nghia||{}).map(([k,v])=>`<p><b>${k}</b>: ${v||""}</p>`).join("");
function ve(){let h="";G.roi.forEach((r,k)=>{const s=st(r.ma);
h+=`<div class="anh" data-ma="${r.ma}"><div class="dau"><img src="o/${r.ma}_toan.jpg" title="bấm để vẽ thêm vết máy sót" onclick="moVe('${r.ma}')"><div><b>Ảnh ${k+1} / ${G.roi.length}</b> · ${r.ma} · <b>${r.de_xuat.filter(d=>d.co!=="xam").length} cần xem</b> <span class="mut">(+ ${r.de_xuat.filter(d=>d.co==="xam").length} dưới ngưỡng)</span><br><br>
<button class="to" onclick="moVe('${r.ma}')">🔍 Ảnh to: bấm box để chấm · kéo để vẽ thêm</button>${r.ve_mu?"":`<br><br><button class="to" title="mọi box CHƯA chấm: đỏ → Đúng (là lỗi) · cam / xanh để người quyết · trắng → Sai (chấp nhận) · box đã chấm giữ nguyên" onclick="tatCa('${r.ma}')">✓ Máy đúng cả ảnh (1 lần bấm)</button>`}
<div class="them">${s.them.map((t,j)=>`<span>＋${j} ${t.lop} <a href="#" onclick="xoaThem('${r.ma}',${j});return false">✕</a></span>`).join("")}</div></div></div><div class="luoi">`;
const nX=r.de_xuat.filter(d=>d.co==="xam").length;let moXam=false;
if(r.ve_mu)h+=`<div class="da chua" style="font-size:14px;padding:8px;text-align:left">✎ <b>VẼ MÙ</b> — máy KHÔNG hiện box ở ảnh này: bấm 🔍, kéo chuột quanh MỌI vết THẬT (cả vết lỗi lẫn vết khách chấp nhận — không vẽ bụi / bóng / mép cáp), chọn lớp, Lưu. Vẽ xong (hoặc không có vết) → bấm "Xong ảnh này". Ảnh này chỉ dùng ĐÁNH GIÁ máy, không vào train.</div>${s.log.some(e=>e[1]==="xong_ve_mu")?`<div class="da" style="font-size:15px;padding:8px;background:var(--ok);color:#fff;border-radius:6px">✅ ĐÃ XONG ảnh này · ${s.them.length} vết đã vẽ <button class="to" onclick="lg('${r.ma}','mo_lai_ve_mu',null);st('${r.ma}').log=st('${r.ma}').log.filter(e=>e[1]!=='xong_ve_mu');luu();ve()">↺ mở lại</button></div>`:`<button class="to" onclick="lg('${r.ma}','xong_ve_mu',null);luu();ve()">✓ Xong ảnh này</button>`}`;   /* Tin #2457: nút Xong có phản hồi (trước chỉ ghi log ngầm) */
r.de_xuat.forEach((d,i)=>{const x=s.dx[d.id]||{},q=x.qd,lop=x.lop||d.lop;
if(d.co==="xam"&&!moXam){moXam=true;h+=`</div><details class="xam" data-ma="${r.ma}" ${s.moXam?"open":""} ontoggle="moX('${r.ma}',this.open)"><summary class="mut" style="margin-top:8px;cursor:pointer">⚪ ${nX} box DƯỚI NGƯỠNG (máy cho là khách chấp nhận) — bấm để xem / chấm</summary><div class="luoi">`}const opt=LOP.map(L=>`<option value="${L}" ${L===lop?"selected":""}>${L}</option>`).join("");
const dt=d.dac_tinh||{},chinh=Object.entries(dt).filter(([k])=>CHINH.includes(k)),phu=Object.entries(dt).filter(([k])=>!CHINH.includes(k));
h+=`<div class="o ${q==="giu"?"dung":q==="bo"?"sai":q==="chua_chac"?"unc":q==="trung"?"trung":q==="chap_nhan"?"cn":""}"><div class="cap"><a href="o/${d.id}.jpg" target="_blank" title="ảnh gốc"><img src="o/${d.id}.jpg" loading="lazy"></a>${d.co_mask_anh?`<a href="o/${d.id}_m.jpg" target="_blank" title="mask / pixel vùng"><img src="o/${d.id}_m.jpg" loading="lazy"></a>`:`<div class="nomask">không có mask<br>${d.ly_do||""}</div>`}</div>
<div class="mut" style="font-size:11px;display:flex"><span style="flex:1">gốc</span><span style="flex:1">mask${d.nguon?" · "+d.nguon:""}</span></div>
${q?`<div class="da ${q}">ANDY: ${({giu:"✓ LỖI — vết thật, khách gọi lỗi",chap_nhan:"◐ VẾT THẬT — khách chấp nhận",bo:"✗ SAI — không có vết / máy nhầm",chua_chac:"? CHƯA CHẮC",trung:"⧉ TRÙNG box khác"})[q]}${x.lop?" · lớp "+x.lop:""}</div>`:`<div class="da chua">chưa chấm</div>`}
<div class="co ${d.co}">${NCO[d.co]}${d.nhan_co?" · "+d.nhan_co:""}</div><div style="font-size:12px">#${i}${d.lop?` · máy: <b>${d.lop}</b>`:""}${d.xs!=null?` <span class="mut">(xs ${d.xs})</span>`:""}${x.box?" · ✎ box đã sửa":""}</div>
<table class="dt">${chinh.map(([k,v])=>`<tr><td>${TEN[k]||k}</td><td>${v}</td></tr>`).join("")}</table>${phu.length?`<details><summary class="mut" style="font-size:11px">đủ ${phu.length+chinh.length} chỉ tiêu</summary><table class="dt">${phu.map(([k,v])=>`<tr><td>${k}</td><td>${v}</td></tr>`).join("")}</table></details>`:""}
<div class="hang"><button class="d ${q==="giu"?"on":""}" onclick="qd('${r.ma}','${d.id}','giu')" title="vết thật, khách gọi LỖI">✓ Lỗi</button><button class="c ${q==="chap_nhan"?"on":""}" onclick="qd('${r.ma}','${d.id}','chap_nhan')" title="máy tìm đúng vết thật, nhưng khách CHẤP NHẬN">◐ Chấp nhận</button><button class="s ${q==="bo"?"on":""}" onclick="qd('${r.ma}','${d.id}','bo')" title="không có vết / máy nhầm (mép cáp, ánh sáng, vật lạ)">✗ Sai</button><button class="u ${q==="chua_chac"?"on":""}" onclick="qd('${r.ma}','${d.id}','chua_chac')">?</button><button class="t ${q==="trung"?"on":""}" title="box này trùng vết với box khác đã chấm Đúng" onclick="qd('${r.ma}','${d.id}','trung')">⧉ Trùng</button></div>
<div class="hang"><button onclick="moBox('${r.ma}','${d.id}')">✎ Sửa box</button></div><select onchange="doiLop('${r.ma}','${d.id}',this.value)">${opt}</select></div>`});
h+=moXam?"</div></details></div>":"</div></div>"});document.getElementById("ds").innerHTML=h;so()}
function moX(ma,v){const s=st(ma);if(!!s.moXam===v)return;s.moXam=v;lg(ma,v?"mo_duoi_nguong":"dong_duoi_nguong",null);luu()}
function dx0(ma,id){return G.roi.find(r=>r.ma===ma).de_xuat.find(z=>z.id===id)}
function qd(ma,id,q){const x=st(ma).dx[id]||(st(ma).dx[id]={});x.qd=x.qd===q?null:q;delete x.nguon_qd;lg(ma,q,id);luu();ve1()}
function doiLop(ma,id,L){const x=st(ma).dx[id]||(st(ma).dx[id]={});x.lop=L===dx0(ma,id).lop?null:L;x.qd="giu";lg(ma,"doi_lop",id);luu();ve1()}
// Andy Tin #2339: đồng ý máy cả ảnh — box chưa chấm nhận đúng kết luận máy (đỏ / cam = lỗi → giu · trắng = chấp nhận → bo · chưa đo: để trống)
function tatCa(ma){const r=G.roi.find(z=>z.ma===ma),s=st(ma);r.de_xuat.forEach(d=>{const x=s.dx[d.id]||(s.dx[d.id]={});if(x.qd)return;
if(d.co==="do"){x.qd="giu";x.nguon_qd="dong_y_may"}   /* Tin #2442: 🟠 cam = máy ĐỀ NGHỊ (ngưỡng TẠM) → người quyết, nút không tự điền */else if(d.co==="xam"){x.qd="chap_nhan";x.nguon_qd="dong_y_may"}});lg(ma,"dong_y_may_ca_anh",null);luu();ve1()}
function xoaThem(ma,j){st(ma).them.splice(j,1);lg(ma,"xoa_ve_them",j);luu();ve1()}
// ---- modal: VẼ THÊM (toàn ảnh) hoặc SỬA BOX (vùng quanh box)
let E=null;const cv=()=>document.getElementById("cv");
function moModal(ma,v,che,tieuDe,goiY,nut){const r=G.roi.find(z=>z.ma===ma),im=new Image();E=Object.assign({ma,v,im,keo:null},che);
im.onload=()=>{const c=cv(),s=Math.min(1200/v[2],760/v[3]);c.width=Math.round(v[2]*s);c.height=Math.round(v[3]*s);E.s=s;document.getElementById("mdk").style.width=(c.width+20)+"px";veMd()};im.src=r.anh;
document.getElementById("mdt").textContent=tieuDe;document.getElementById("mdh").textContent=goiY;document.getElementById("mdn").innerHTML=nut;document.getElementById("md").style.display="flex";veChon()}
function moVe(ma){const r=G.roi.find(z=>z.ma===ma);const opt=LOP.map(L=>`<option value="${L}">${L}</option>`).join("");
moModal(ma,[0,0,r.w,r.h],{che:"ve",b:null,chon:null},"Chấm + vẽ thêm · "+ma,"— BẤM vào box máy (#i) để chấm box đó · KÉO chuột ở chỗ trống quanh vết lỗi máy sót để vẽ thêm, chọn lớp, bấm Lưu",
`<span id="veThem" style="display:none;background:#0b3d0b;color:#fff;padding:4px 8px;border-radius:6px">＋ VẾT VẼ THÊM — lớp: <select id="lopThem" style="width:auto">${opt}</select> <button class="to" onclick="luuThem()">💾 Lưu vết vẽ thêm</button> <button class="to" onclick="E.b=null;veThem(false);veMd()">Huỷ</button></span><button class="to" onclick="dongMd()">Đóng</button>`)}
function veThem(on){const el=document.getElementById("veThem");if(el)el.style.display=on?"inline-block":"none"}
function moBox(ma,id){const r=G.roi.find(z=>z.ma===ma),d=dx0(ma,id),x=st(ma).dx[id]||{},b=(x.box||d.box).slice(),m=Math.max(b[2],b[3],120)*3;
const v=[Math.max(0,b[0]-m),Math.max(0,b[1]-m)];v.push(Math.min(r.w,b[0]+b[2]+m)-v[0],Math.min(r.h,b[1]+b[3]+m)-v[1]);
moModal(ma,v,{che:"sua",id,b},"Sửa box #"+r.de_xuat.indexOf(d)+" · "+ma,"— kéo 4 ô vuông ở góc",
`<button class="to" onclick="luuBox()">💾 Lưu box</button><button class="to" onclick="boBox()">↺ Trả box máy</button><button class="to" onclick="dongMd()">Đóng</button>`)}
function goc4(){const[a,b,w,h]=E.b;return[[a,b],[a+w,b],[a,b+h],[a+w,b+h]]}
function veMd(){const c=cv(),g=c.getContext("2d"),[vx,vy,vw,vh]=E.v,s=E.s;g.drawImage(E.im,vx,vy,vw,vh,0,0,c.width,c.height);
const r=G.roi.find(z=>z.ma===E.ma);if(E.che==="ve"){const sx=st(E.ma);r.de_xuat.forEach((d,i)=>{const bb=(sx.dx[d.id]||{}).box||d.box,X=(bb[0]-vx)*s-3,Y=(bb[1]-vy)*s-3,W=bb[2]*s+6,H=bb[3]*s+6,q=(sx.dx[d.id]||{}).qd,mau=d.co==="xam"?"#ffffff":MAU[d.co];
const nh="#"+i+(q?" "+KQ[q]:"");g.strokeStyle="#000";g.lineWidth=5;g.strokeRect(X,Y,W,H);g.strokeStyle=E.chon===d.id?"#ffe600":mau;g.lineWidth=E.chon===d.id?4:2.5;g.strokeRect(X,Y,W,H);
g.font="bold 14px system-ui";g.lineWidth=3;g.strokeStyle="#000";g.strokeText(nh,X+W+3,Y+12);g.fillStyle=q?MAUQ[q]:mau;g.fillText(nh,X+W+3,Y+12)});st(E.ma).them.forEach(t=>{g.strokeStyle="#3cff3c";g.setLineDash([6,4]);g.lineWidth=2;g.strokeRect((t.box[0]-vx)*s,(t.box[1]-vy)*s,t.box[2]*s,t.box[3]*s);g.setLineDash([])});
if(E.chon){const d=r.de_xuat.find(z=>z.id===E.chon),bb=(sx.dx[d.id]||{}).box||d.box;gocBox(bb).forEach(([x,y])=>{g.fillStyle="#ffe600";g.strokeStyle="#000";g.lineWidth=1.5;g.fillRect((x-vx)*s-7,(y-vy)*s-7,14,14);g.strokeRect((x-vx)*s-7,(y-vy)*s-7,14,14)})}}
{const soi=(G.soi_px||{})[r.cap]||69.3,L=0.5*soi*s,x0=12,y0=c.height-16;   // Andy Tin #2338: thước 0,5 sợi (khe > thước → vẽ tách)
g.fillStyle="rgba(0,0,0,.65)";g.fillRect(x0-6,y0-24,Math.max(L,60)+70,34);g.strokeStyle="#ffe600";g.lineWidth=4;g.beginPath();g.moveTo(x0,y0);g.lineTo(x0+L,y0);g.moveTo(x0,y0-6);g.lineTo(x0,y0+6);g.moveTo(x0+L,y0-6);g.lineTo(x0+L,y0+6);g.stroke();
g.font="bold 13px system-ui";g.fillStyle="#ffe600";g.fillText("0,5 sợi (cáp "+(r.cap||"?")+")",x0,y0-10)}
if(!E.b)return;const[a,b,w,h]=E.b;g.strokeStyle="#3cff3c";g.lineWidth=2;g.strokeRect((a-vx)*s,(b-vy)*s,w*s,h*s);
if(E.che==="sua")goc4().forEach(([x,y])=>{g.fillStyle="#fff";g.strokeStyle="#000";g.lineWidth=1;g.fillRect((x-vx)*s-6,(y-vy)*s-6,12,12);g.strokeRect((x-vx)*s-6,(y-vy)*s-6,12,12)})}
function ptc(e){const c=cv(),R=c.getBoundingClientRect(),k=c.width/R.width;return[(e.clientX-R.left)*k/E.s+E.v[0],(e.clientY-R.top)*k/E.s+E.v[1]]}
window.addEventListener("mousedown",e=>{if(!E||e.target.id!=="cv")return;const p=ptc(e);if(E.che==="ve"){
if(E.chon){const d=dx0(E.ma,E.chon),x=st(E.ma).dx[d.id]||{},bb=(x.box||d.box),t=10/E.s,i=gocBox(bb).findIndex(([gx,gy])=>Math.abs(p[0]-gx)<t&&Math.abs(p[1]-gy)<t);
if(i>=0){E.keo=20+i;E.sb=bb.slice();e.preventDefault();return}}E.goc0=p;E.b=[p[0],p[1],1,1];E.keo=9;e.preventDefault();return}
const t=12/E.s,i=goc4().findIndex(([x,y])=>Math.abs(p[0]-x)<t&&Math.abs(p[1]-y)<t);if(i>=0){E.keo=i;e.preventDefault()}});
window.addEventListener("mousemove",e=>{if(!E||E.keo===null)return;const p=ptc(e);
if(E.keo>=20){let[a,b,w,h]=E.sb,x1=a+w,y1=b+h,i=E.keo-20;if(i%2===0)a=p[0];else x1=p[0];if(i<2)b=p[1];else y1=p[1];   // Andy Tin #2353: kéo góc box máy đã chọn trên ảnh to
E.sb=[Math.min(a,x1),Math.min(b,y1),Math.max(3,Math.abs(x1-a)),Math.max(3,Math.abs(y1-b))].map(v=>Math.round(v*10)/10);
const x=st(E.ma).dx[E.chon]||(st(E.ma).dx[E.chon]={});x.box=E.sb.slice();veMd();return}if(E.keo===9){const[a,b]=E.goc0;E.b=[Math.min(a,p[0]),Math.min(b,p[1]),Math.abs(p[0]-a),Math.abs(p[1]-b)].map(v=>Math.round(v*10)/10);veMd();return}
let[a,b,w,h]=E.b,x1=a+w,y1=b+h;if(E.keo%2===0)a=p[0];else x1=p[0];if(E.keo<2)b=p[1];else y1=p[1];
E.b=[Math.min(a,x1),Math.min(b,y1),Math.max(3,Math.abs(x1-a)),Math.max(3,Math.abs(y1-b))].map(v=>Math.round(v*10)/10);veMd()});
window.addEventListener("mouseup",()=>{if(!E)return;if(E.keo>=20){const x=st(E.ma).dx[E.chon];if(!x.qd)x.qd="giu";lg(E.ma,"sua_box",E.chon);luu();E.keo=null;ve1();veMd();veChon();return}if(E.che==="ve"&&E.keo===9&&E.b){if(E.b[2]*E.s<5&&E.b[3]*E.s<5){chonBox(E.goc0);E.b=null;veThem(false);veMd()}
else{E.chon=null;veChon();veThem(true);veMd()}}E.keo=null});   // Andy Tin #2342: bấm = chọn box máy · kéo = vết vẽ thêm (chỉ khi đó mới hiện ô lớp vẽ thêm)
// Andy Tin #2336: BẤM vào box máy trong khung ảnh to → chấm box đó ngay (✓ / ✗ / ? / ⧉ / đổi lớp / sửa box)
const KQ={giu:"✓",chap_nhan:"◐",bo:"✗",chua_chac:"?",trung:"⧉"},MAUQ={giu:"#4cc26a",chap_nhan:"#5fd0e0",bo:"#ff6b6b",chua_chac:"#e0c050",trung:"#a99bff"};
function gocBox(b){const[a,c,w,h]=b;return[[a,c],[a+w,c],[a,c+h],[a+w,c+h]]}
function chonBox(p){const r=G.roi.find(z=>z.ma===E.ma),sx=st(E.ma),t=4/E.s;let best=null,dt=1e18;
r.de_xuat.forEach(d=>{const b=(sx.dx[d.id]||{}).box||d.box;if(p[0]>=b[0]-t&&p[0]<=b[0]+b[2]+t&&p[1]>=b[1]-t&&p[1]<=b[1]+b[3]+t&&b[2]*b[3]<dt){dt=b[2]*b[3];best=d}});
E.chon=best?best.id:null;veChon()}
function veChon(){const el=document.getElementById("mdc");if(!E||!E.chon){el.innerHTML=E&&E.che==="ve"?'<span class="mut">Bấm vào một box có số để chấm nó.</span>':"";return}
const r=G.roi.find(z=>z.ma===E.ma),d=r.de_xuat.find(z=>z.id===E.chon),i=r.de_xuat.indexOf(d),x=st(E.ma).dx[d.id]||{},q=x.qd,lop=x.lop||d.lop;
const nut=(k,t,c)=>`<button class="to" style="${q===k?"background:"+MAUQ[k]+";color:#fff;font-weight:bold":""}" onclick="qdMd('${k}')">${t}</button>`;
el.innerHTML=`<b style="color:#ffe600;background:#000;padding:1px 6px;border-radius:4px">#${i}</b> máy: <b>${d.lop}</b> · ${NCO[d.co]}${d.nhan_co?" · "+d.nhan_co:""} &nbsp; ${nut("giu","✓ Lỗi")} ${nut("chap_nhan","◐ Vết thật – chấp nhận")} ${nut("bo","✗ Sai (không có vết)")} ${nut("chua_chac","?")} ${nut("trung","⧉ Trùng")}
&nbsp; Lớp box #${i}: <select style="width:auto" onchange="doiLop('${E.ma}','${d.id}',this.value);veMd();veChon()">${LOP.map(L=>`<option ${L===lop?"selected":""}>${L}</option>`).join("")}</select> <button class="to" onclick="const m=E.ma,id=E.chon;dongMd();moBox(m,id)">✎ Sửa box</button>`}
function qdMd(k){qd(E.ma,E.chon,k);veMd();veChon()}
function luuThem(){if(!E.b||E.b[2]<4||E.b[3]<4){alert("Kéo chuột quanh vết trước");return}const ma=E.ma,s=st(ma);s.them.push({box:E.b.slice(),lop:document.getElementById("lopThem").value});lg(ma,"ve_them",s.them.length-1);luu();E.b=null;veThem(false);veMd();ve1()}
function luuBox(){const ma=E.ma,id=E.id,x=st(ma).dx[id]||(st(ma).dx[id]={});x.box=E.b.slice();x.qd="giu";lg(ma,"sua_box",id);luu();dongMd();ve1()}
function boBox(){const x=st(E.ma).dx[E.id]||{};delete x.box;luu();dongMd();ve1()}
function dongMd(){document.getElementById("md").style.display="none";E=null}
function ve1(){const y=window.scrollY;ve();window.scrollTo(0,y)}
// ---- bảng số trực tiếp (góc phải dưới)
function pct(a,b){return b?Math.round(100*a/b)+"%":"–"}
function so(){let n=0,xong=0,giu=0,bo=0,cn=0,dg=0,dd=0,redGiu=0,giay=0,anh=0,tt=0,them=0;
G.roi.forEach(r=>{const s=st(r.ma);giay+=s.giay;if(s.giay>0||s.log.length)anh++;tt+=s.log.length;them+=s.them.length;r.de_xuat.forEach(d=>{n++;const q=(s.dx[d.id]||{}).qd;if(q)xong++;
if(q==="giu"){giu++;if(d.co==="do")redGiu++}if(q==="chap_nhan")cn++;if(q==="bo")bo++;if(d.co==="do"&&["giu","bo","chap_nhan"].includes(q)){dd++;if(q==="giu")dg++}})});
document.getElementById("tong").textContent=`đã duyệt ${xong} / ${n} ô`;
document.getElementById("so").innerHTML=`⏱ <b>${anh?Math.round(giay/anh):0} s / ảnh</b> <span class="mut">(${Math.floor(giay/60)} ph ${giay%60} s · ${anh} ảnh)</span><br>
🖱 thao tác: <b>${tt}</b> · vẽ thêm: <b>${them}</b><br>🎯 máy tìm đúng vết: <b>${pct(giu+cn,giu+cn+bo)}</b> <span class="mut">(${giu+cn} / ${giu+cn+bo})</span><br>✓ lỗi ${giu} · ◐ chấp nhận ${cn} · ✗ sai ${bo}<br>
🔴 cờ đỏ đúng: <b>${pct(dg,dd)}</b> <span class="mut">(${dg} / ${dd})</span><br>🔴 cờ bắt lỗi: <b>${pct(redGiu,giu)}</b> <span class="mut">(${redGiu} / ${giu})</span>`}
["mousemove","scroll","keydown","click"].forEach(t=>window.addEventListener(t,e=>{lastAct=Date.now();const a=e.target&&e.target.closest?e.target.closest(".anh"):null;if(a)cur=a.dataset.ma;else if(E)cur=E.ma},{passive:true}));
setInterval(()=>{if(cur&&document.visibilityState==="visible"&&document.hasFocus()&&Date.now()-lastAct<30000){st(cur).giay++;if(st(cur).giay%5===0)luu();else so()}},1000);
function tai(){const out={loai:"EXP-141 B10 duyệt Stage 0",goi:G.ten,luc:new Date().toISOString(),roi:{}};G.roi.forEach(r=>{const s=st(r.ma);
out.roi[r.ma]={active_seconds:s.giay,mo_duoi_nguong:!!s.moXam,de_xuat:r.de_xuat.map(d=>{const x=s.dx[d.id]||{};return{id:d.id,box_may:d.box,lop_may:d.lop,co:d.co,nguon:d.nguon||null,qd:x.qd||null,nguon_qd:x.qd?(x.nguon_qd||"andy_tung_box"):null,lop:x.lop||null,box:x.box||null}}),them:s.them,log:s.log}});
const bl=new Blob([JSON.stringify(out)],{type:"application/json"}),u=URL.createObjectURL(bl),l=document.createElement("a");l.href=u;l.download="verify_ket_qua.json";l.click()}
ve();
</script></body></html>"""

if __name__ == "__main__":
    print("→", sinh(Path(sys.argv[1])))
