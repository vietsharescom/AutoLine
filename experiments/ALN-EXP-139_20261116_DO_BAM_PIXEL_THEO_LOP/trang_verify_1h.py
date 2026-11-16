"""ALN-EXP-139 v0.3 Bước 1H — trang verify mask chuyên gia Hydro (ALN-342, QĐ 356 / 359).

Sinh `runs/ALN-EXP-139/verify_1h/verify_1h.html` + ảnh cắt / ảnh toàn khung, mở thẳng bằng trình duyệt (cùng cách ALN-282
`scripts/trang_review_lv.py`: localStorage + nút "Tải kết quả").
Trang hiện: ảnh gốc (cắt quanh box) + **mask chuyên gia LG-HY** + định nghĩa Sổ đặc tính v0.4 (`defect_spec.yaml`:
pixel_bang_chung · pixel_ngu_canh · pixel_chong_lan · khong_nham_voi). **KHÔNG** đưa output máy (may_hydro_v*.json) vào trang.
Andy chọn: 1 Đạt theo Sổ → LEGACY_VERIFIED · 2 Sửa (cọ tô / xoá) → HUMAN_CORRECTED · 3 Sai chỗ · 4 Không đủ bằng chứng
(3 / 4 → legacy_reference) · A cờ AMBIGUOUS_BOUNDARY · đếm giây thao tác thật (active_seconds) + số nét cọ.
Ảnh đọc QUA REGISTRY ALN-DS-002 (TR-HY), kiểm sha từng khung với manifest (CA-052). 0 USD, không model.
    python experiments/ALN-EXP-139_20261116_DO_BAM_PIXEL_THEO_LOP/trang_verify_1h.py
Kết quả Andy tải về → đặt `runs/ALN-EXP-139/verify_1h/verify_1h_ket_qua.json` → `nhan_verify_1h.py` → `rp_hy_v1.json`.
"""
import hashlib
import json
import os
import sys
from pathlib import Path

import cv2
import numpy as np
import yaml

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
from autoline.geometry import decode_rle  # noqa: E402

MAU = ROOT / "runs/ALN-EXP-139/mau_hydro_v1.json"
OUT = ROOT / "runs/ALN-EXP-139/verify_1h"
SPEC = ROOT / "configs/ref018_v3/defect_spec.yaml"
THU_TU_LOP = ["LONG_SCRATCH", "CRUSHED", "DEPOSIT", "BROKEN_STRAND", "WELDED_STRAND", "SPACED_STRAND", "BENT_STRAND"]


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def khung_cat(box, soi, W, H):
    """Vùng cắt [x0, y0, x1, y1]: box nở 0,6 × cạnh dài + 1,5 sợi mỗi phía, cạnh tối thiểu 240 px, kẹp trong ảnh."""
    x, y, w, h = box
    pad = 0.6 * max(w, h) + 1.5 * (soi or 30)
    x0, y0, x1, y1 = x - pad, y - pad, x + w + pad, y + h + pad
    for a, b, lim in ((0, 2, W), (1, 3, H)):
        c = [x0, y0, x1, y1]
        if c[b] - c[a] < 240:
            m = (c[a] + c[b]) / 2
            c[a], c[b] = m - 120, m + 120
        x0, y0, x1, y1 = c
    x0, y0 = max(0, int(np.floor(x0))), max(0, int(np.floor(y0)))
    x1, y1 = min(W, int(np.ceil(x1))), min(H, int(np.ceil(y1)))
    return [x0, y0, x1, y1]


def rle_hang(m):
    """Mask nhị phân → chuỗi độ dài loạt, đọc theo HÀNG, bắt đầu bằng loạt 0 (cùng quy ước JS trong trang + nhan_verify_1h)."""
    f = np.asarray(m, dtype=np.uint8).ravel()
    if not len(f):
        return []
    doi = np.flatnonzero(np.diff(f)) + 1
    bien = np.concatenate([[0], doi, [len(f)]])
    loat = np.diff(bien).tolist()
    return ([0] + loat) if f[0] else loat


def giai_rle_hang(loat, h, w):
    f = np.zeros(h * w, np.uint8)
    i, v = 0, 0
    for n in loat:
        if v:
            f[i:i + n] = 1
        i += n
        v ^= 1
    return f.reshape(h, w)


def thu_tu_xoay_vong(mau):
    """Xoay vòng theo lớp (THU_TU_LOP), trong lớp giữ thứ tự mẫu (đã xoay vòng cáp ở chon_mau) → N vết đầu trải đủ lớp.
    Andy Tin #1981: kiểm code, chấm ~30 vết đầu là đủ (≈ 4–5 vết / lớp)."""
    theo = {l: [m for m in mau if m["lop"] == l] for l in THU_TU_LOP}
    out = []
    while any(theo.values()):
        for l in THU_TU_LOP:
            if theo[l]:
                out.append(theo[l].pop(0))
    return out


def dinh_nghia():
    d = yaml.safe_load(SPEC.read_text(encoding="utf-8"))
    keys = ["dinh_nghia", "dau_hieu_duong", "khong_nham_voi", "dinh_nghia_am", "pixel_bang_chung", "pixel_ngu_canh", "pixel_chong_lan"]
    return {l["node"]: {k: l.get(k) for k in keys} for l in d["lop"]}, d.get("phien_ban")


def main():
    src = yaml.safe_load((ROOT / "configs/data_sources.yaml").read_text(encoding="utf-8"))
    ds = next(d for d in src["datasets"] if d["id"] == "ALN-DS-002")
    assert ds.get("ma_tap") == "TR-HY"
    base = ROOT / ds["path"]
    man = {t["path"]: t["sha256"] for t in json.loads((ROOT / ds["manifest"]).read_text(encoding="utf-8"))["tep"]}
    doc = json.loads(MAU.read_text(encoding="utf-8"))
    dn, pb = dinh_nghia()
    (OUT / "anh").mkdir(parents=True, exist_ok=True)
    vet = []
    for m in thu_tu_xoay_vong(doc["mau"]):
        p = base / m["khung"]
        if man.get(m["khung"]) != sha(p):
            raise SystemExit(f"[EXP-139 1H] sai sha ảnh {m['khung']}")
        img = cv2.imread(str(p))
        H, W = img.shape[:2]
        mk = decode_rle(m["mask_chuyen_gia_rle"])
        assert mk.shape == (H, W), (m["ma"], mk.shape, (H, W))
        x0, y0, x1, y1 = khung_cat(m["box_xywh"], m["soi_px"], W, H)
        ys, xs = np.nonzero(mk)
        lech = bool(len(xs)) and (xs.min() < x0 or ys.min() < y0 or xs.max() >= x1 or ys.max() >= y1)
        if lech:                                   # mask chuyên gia vượt box xa → nới vùng cắt bao trọn mask (+ 20 px)
            x0, y0 = max(0, min(x0, int(xs.min()) - 20)), max(0, min(y0, int(ys.min()) - 20))
            x1, y1 = min(W, max(x1, int(xs.max()) + 21)), min(H, max(y1, int(ys.max()) + 21))
        cv2.imwrite(str(OUT / "anh" / f"{m['ma']}_cat.png"), img[y0:y1, x0:x1])
        tn = img.copy()
        x, y, w, h = [int(round(v)) for v in m["box_xywh"]]
        cv2.rectangle(tn, (x0, y0), (x1, y1), (255, 255, 255), 3)
        cv2.rectangle(tn, (x, y), (x + w, y + h), (0, 0, 255), 4)
        s = 640 / W
        cv2.imwrite(str(OUT / "anh" / f"{m['ma']}_toan.jpg"), cv2.resize(tn, (640, int(H * s)), interpolation=cv2.INTER_AREA),
                    [cv2.IMWRITE_JPEG_QUALITY, 85])
        cat = mk[y0:y1, x0:x1]
        vet.append({"ma": m["ma"], "lop": m["lop"], "vet": m["vet"], "cap": m["cap"], "video": m["video"], "khung": m["khung"],
                    "soi": m["soi_px"], "goc": Path(os.path.relpath(p, OUT)).as_posix(), "goc_tuyet_doi": str(p), "cat": [x0, y0, x1, y1], "box": [m["box_xywh"][0] - x0, m["box_xywh"][1] - y0,
                                                                         m["box_xywh"][2], m["box_xywh"][3]],
                    "mask": rle_hang(cat), "px_ngoai_cat": int(mk.sum() - cat.sum()), "mask_vuot_box": bool(lech)})
    data = {"mau_sha256": sha(MAU), "spec_phien_ban": pb, "spec_sha256": sha(SPEC), "dinh_nghia": dn, "vet": vet}
    (OUT / "verify_1h.html").write_text(TPL.replace("__DATA__", json.dumps(data, ensure_ascii=False)), encoding="utf-8")
    ngoai = [v["ma"] for v in vet if v["px_ngoai_cat"]]
    assert not ngoai, f"mask còn tràn ngoài vùng cắt: {ngoai}"
    print(f"→ {OUT / 'verify_1h.html'} · {len(vet)} vết · mask vượt box (đã nới vùng cắt): "
          f"{[v['ma'] for v in vet if v['mask_vuot_box']] or 'không'}")


TPL = r"""<!doctype html><html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Verify mask Hydro 1H</title>
<style>
:root{--bg:#f6f7f9;--fg:#1d2330;--mut:#667;--card:#fff;--line:#d5d9e0;--ok:#1a7f37;--bad:#c62828;--warn:#b26a00;--acc:#2457c5}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--bg:#15181e;--fg:#e6e9ef;--mut:#99a;--card:#1f232b;--line:#333a46;--ok:#4cc26a;--bad:#ff6b6b;--warn:#f0a63a;--acc:#7aa2ff}}
body{margin:0;background:var(--bg);color:var(--fg);font:14px system-ui,sans-serif}
#top{display:flex;gap:10px;align-items:center;padding:8px 16px;border-bottom:1px solid var(--line);flex-wrap:wrap}
#main{display:flex;gap:16px;padding:12px 16px;flex-wrap:wrap}
#hai{display:flex;gap:10px;flex-wrap:wrap;align-items:flex-start}
.wrap{position:relative;flex:0 0 auto;background:#000;line-height:0}
.wrap img,.wrap canvas{display:block;image-rendering:pixelated}
.wrap canvas{position:absolute;left:0;top:0}
.nhan{font-size:12px;font-weight:bold;margin-bottom:3px}
#main>div:first-child{flex:1 1 0;min-width:300px}
#lop{display:flex;gap:8px;align-items:center;flex-wrap:wrap;margin-bottom:8px}
#lop input[type=range]{width:90px;vertical-align:middle}
#side{flex:1;min-width:300px;max-width:460px}
.card{background:var(--card);border:1px solid var(--line);border-radius:8px;padding:10px;margin-bottom:10px}
button{padding:5px 10px;border-radius:6px;border:1px solid var(--line);background:var(--card);color:var(--fg);cursor:pointer}
button.on{outline:3px solid var(--acc)}
.k{display:inline-block;min-width:18px;text-align:center;border:1px solid var(--line);border-radius:4px;padding:0 4px;font-family:monospace}
.mut{color:var(--mut)} .dn b{display:block;margin-top:6px} .dn div{margin-left:6px}
#ds{display:flex;flex-wrap:wrap;gap:3px} #ds span{width:14px;height:14px;border-radius:3px;border:1px solid var(--line);cursor:pointer}
textarea{width:100%;box-sizing:border-box;background:var(--card);color:var(--fg);border:1px solid var(--line);border-radius:6px}
</style></head><body>
<div id="top"><b>EXP-139 Bước 1H — verify mask chuyên gia Hydro theo Sổ v0.4</b>
<button onclick="go(-1)">← Trước</button><span id="pos"></span><button onclick="go(1)">Sau →</button>
<span id="tong" class="mut"></span><button onclick="tai()">⬇ Tải kết quả</button>
</div>
<div id="main"><div>
<div id="lop" class="card"><b>Lớp mask</b>
<button id="m0" onclick="kieu(0)">Đặc</button><button id="m1" onclick="kieu(1)">Viền</button><button id="m2" onclick="kieu(2)">Tắt <span class="k">H</span></button>
<span class="mut">độ đậm</span><input id="dd" type="range" min="0.1" max="0.9" step="0.05" oninput="ALPHA=+this.value;phu()">
<span class="mut">tương phản</span><input id="tp" type="range" min="1" max="3" step="0.1" oninput="TP=+this.value;loc()">
<span class="mut">sáng</span><input id="sg" type="range" min="0.6" max="2" step="0.05" oninput="SG=+this.value;loc()">
<span class="mut">zoom</span><input id="zm" type="range" min="0.5" max="6" step="0.25" oninput="ZM=+this.value;ve()">
<button onclick="canh()" id="bc">Cạnh nhau ✓</button></div>
<div id="hai"><div id="p1"><div class="nhan">ẢNH GỐC — không mask (đối chiếu)</div><div class="wrap"><img id="im2"><canvas id="cur2"></canvas></div></div>
<div><div class="nhan">MASK CHUYÊN GIA — sửa ở đây hoặc bên trái</div><div class="wrap"><img id="im"><canvas id="ov"></canvas><canvas id="cur"></canvas></div></div></div>
<div class="mut" style="margin-top:6px">Khung đỏ nét đứt = box chuyên gia · vòng tròn = cọ (hiện cả 2 ảnh) · <span class="k">H</span> bật / tắt mask · giữ <span class="k">Space</span> = ẩn tạm · <span class="k">O</span> đổi kiểu (đặc → viền → tắt)</div></div>
<div id="side">
<div class="card"><b id="ten"></b><div class="mut" id="tt"></div><div style="margin-top:6px"><a id="lk" target="_blank">🔍 Mở ảnh gốc 1920 × 1080 (tab mới)</a> · <button onclick="chep()">📋 Chép đường dẫn</button></div><div class="mut" id="dg" style="word-break:break-all;font-size:12px"></div><a id="lk2" target="_blank" title="bấm = mở ảnh gốc"><img id="toan" style="margin-top:6px;width:100%"></a><div class="mut">vị trí trong khung: trắng = vùng cắt · đỏ = box</div></div>
<div class="card"><b>Quyết định</b> <span class="mut">— <b>Đạt theo Sổ</b> (Andy Tin #1978): mask nằm đúng vết + tô đúng "Vùng bằng chứng" của lớp (thẻ Sổ bên dưới); không đặt ngưỡng pixel</span><br>
<button id="b1" onclick="quyet('DAT')"><span class="k">1</span> Đạt theo Sổ</button>
<button id="b2" onclick="quyet('SUA')"><span class="k">2</span> Sửa</button>
<button id="b3" onclick="quyet('SAI_CHO')"><span class="k">3</span> Sai chỗ</button>
<button id="b4" onclick="quyet('KHONG_DU')"><span class="k">4</span> Không đủ bằng chứng</button><br>
<label style="display:inline-block;margin-top:6px"><input type="checkbox" id="amb" onchange="coAmb()"> <span class="k">A</span> biên không rõ (AMBIGUOUS_BOUNDARY — chỉ giữ vùng lõi)</label>
<div style="margin-top:6px"><b>Cọ</b> (vẽ = tự chọn "Sửa"): chuột trái tô · chuột phải / <span class="k">Shift</span> xoá · cỡ <span class="k">[</span><span class="k">]</span> <b id="cv"></b> px
<button onclick="hoanTac()">↶ Hoàn tác</button> <button onclick="veLai()">⟲ Trả mask chuyên gia</button> <button onclick="xoaHet()">✕ Xoá hết mask</button></div>
<textarea id="gc" rows="2" placeholder="ghi chú (tuỳ chọn)" oninput="ghiChu()"></textarea>
<div class="mut">Đạt = LEGACY_VERIFIED · Sửa = HUMAN_CORRECTED → vào RP-HY-v1 · Sai chỗ / Không đủ = legacy_reference (không làm mốc). Mask chỉ vẽ <b>vùng bằng chứng</b>, không vẽ vùng ngữ cảnh.</div></div>
<div class="card dn" id="dn"></div>
<div class="card"><b>Tiến độ</b> <span class="mut">(xanh Đạt · cam Sửa · đỏ Sai / Không đủ · xám chưa)</span><div id="ds"></div></div>
</div></div>
<script>
const D=__DATA__;const KEY="aln342_verify_1h_v1";let S={};try{S=JSON.parse(localStorage.getItem(KEY)||"{}")}catch(e){}
let I=0,ZM=0,KIEU=1,AN=false,R=6,UNDO=[],ve_=null,lastAct=Date.now(),ALPHA=0.35,TP=1,SG=1,CANH=true;const MAU_PHU=[255,0,200];
try{const p=JSON.parse(localStorage.getItem(KEY+"_xem")||"{}");if(p.k!==undefined)KIEU=p.k;if(p.a)ALPHA=p.a;if(p.t)TP=p.t;if(p.s)SG=p.s;if(p.c===false)CANH=false}catch(e){}
const im=document.getElementById("im"),im2=document.getElementById("im2"),ov=document.getElementById("ov"),cur=document.getElementById("cur"),cur2=document.getElementById("cur2");const CURS=[cur,cur2];
function luuXem(){try{localStorage.setItem(KEY+"_xem",JSON.stringify({k:KIEU,a:ALPHA,t:TP,s:SG,c:CANH}))}catch(e){}}
function kieu(k){KIEU=k;luuXem();phu();nut()}
function nut(){[0,1,2].forEach(k=>document.getElementById("m"+k).classList.toggle("on",KIEU===k));document.getElementById("bc").textContent=CANH?"Cạnh nhau ✓":"Cạnh nhau ✗";
document.getElementById("p1").style.display=CANH?"":"none";document.getElementById("dd").value=ALPHA;document.getElementById("tp").value=TP;document.getElementById("sg").value=SG}
function loc(){const f=`contrast(${TP}) brightness(${SG})`;im.style.filter=f;im2.style.filter=f;luuXem()}
function canh(){CANH=!CANH;ZM=0;luuXem();nut();ve()}
function luu(){try{localStorage.setItem(KEY,JSON.stringify(S))}catch(e){}tong()}
function giai(loat,n){const f=new Uint8Array(n);let i=0,v=0;for(const k of loat){if(v)f.fill(1,i,i+k);i+=k;v^=1}return f}
function nen(f){const o=[];let v=0,n=0;for(let i=0;i<f.length;i++){if(f[i]!==v){o.push(n);n=0;v^=1}n++}o.push(n);return o}
function V(){return D.vet[I]}function WH(v){return[v.cat[2]-v.cat[0],v.cat[3]-v.cat[1]]}
function st(v){return S[v.ma]||(S[v.ma]={quyet:null,amb:false,ghi_chu:"",giay:0,net:0,doi_quyet:0,sua:null})}
let MK=null;
function napMask(){const v=V(),s=st(v),[w,h]=WH(v);MK=s.sua?giai(s.sua,w*h):giai(v.mask,w*h);UNDO=[]}
function ve(){const v=V(),[w,h]=WH(v);if(!ZM){const W=innerWidth-560,H=innerHeight;
const z=CANH?Math.max(Math.min((W-10)/2/w,0.72*H/h),Math.min(W/w,0.36*H/h)):Math.min(W/w,0.72*H/h);   // cạnh nhau hoặc chồng trên–dưới, lấy cách cho ảnh to hơn
ZM=Math.max(0.5,Math.min(6,Math.floor(z*4)/4));document.getElementById("zm").value=ZM}
[im,im2,ov,cur,cur2].forEach(c=>{c.style.width=w*ZM+"px";c.style.height=h*ZM+"px"});ov.width=w;ov.height=h;CURS.forEach(c=>{c.width=Math.round(w*ZM);c.height=Math.round(h*ZM)});phu()}
function phu(){const v=V(),[w,h]=WH(v),c=ov.getContext("2d"),id=c.createImageData(w,h),d=id.data;
if(!AN&&KIEU<2){for(let y=0;y<h;y++)for(let x=0;x<w;x++){const i=y*w+x;if(!MK[i])continue;
const bien=x===0||y===0||x===w-1||y===h-1||!MK[i-1]||!MK[i+1]||!MK[i-w]||!MK[i+w];if(KIEU===1&&!bien)continue;
const j=i*4;d[j]=bien?255:MAU_PHU[0];d[j+1]=bien?255:MAU_PHU[1];d[j+2]=bien?0:MAU_PHU[2];d[j+3]=bien?255:Math.round(ALPHA*255)}}
c.putImageData(id,0,0);const b=v.box;CURS.forEach(cv=>{const g=cv.getContext("2d");g.clearRect(0,0,cv.width,cv.height);g.lineWidth=2;g.strokeStyle="#ff2a2a";g.setLineDash([6,4]);
g.strokeRect(b[0]*ZM,b[1]*ZM,b[2]*ZM,b[3]*ZM);g.setLineDash([]);if(ve_&&ve_.p){g.strokeStyle=ve_.xoa?"#00e5ff":"#fff";g.beginPath();g.arc(ve_.p[0]*ZM,ve_.p[1]*ZM,Math.max(2,R*ZM),0,7);g.stroke();
g.strokeStyle="#000";g.beginPath();g.arc(ve_.p[0]*ZM,ve_.p[1]*ZM,Math.max(2,R*ZM)+1.5,0,7);g.stroke()}})}
function hien(){const v=V(),s=st(v),dn=D.dinh_nghia[v.lop]||{};document.getElementById("pos").textContent=(I+1)+" / "+D.vet.length;
document.getElementById("ten").textContent=v.ma+" · "+v.lop;document.getElementById("tt").textContent="cáp "+v.cap+" · "+v.video+" · "+v.khung.split("/").pop()+" · sợi ≈ "+(v.soi?v.soi.toFixed(0):"?")+" px"+(v.mask_vuot_box?" · ⚠ mask chuyên gia vượt xa box (vùng cắt đã nới để thấy hết)":"");
["DAT","SUA","SAI_CHO","KHONG_DU"].forEach((q,k)=>document.getElementById("b"+(k+1)).classList.toggle("on",s.quyet===q));
document.getElementById("amb").checked=!!s.amb;document.getElementById("gc").value=s.ghi_chu||"";document.getElementById("cv").textContent=R;
const L=x=>Array.isArray(x)?x.join(" · "):(x||"—");
document.getElementById("dn").innerHTML="<b>Sổ v"+D.spec_phien_ban+" — "+v.lop+": "+L(dn.dinh_nghia)+"</b><b>Vùng bằng chứng (VẼ phần này)</b><div>"+L(dn.pixel_bang_chung)+"</div><b>Vùng ngữ cảnh (KHÔNG vẽ)</b><div>"+L(dn.pixel_ngu_canh)+"</div><b>Chồng lấn</b><div>"+L(dn.pixel_chong_lan)+"</div><b>Dấu hiệu</b><div>"+L(dn.dau_hieu_duong)+"</div><b>Không nhầm với</b><div>"+L(dn.khong_nham_voi)+"</div><b>Âm</b><div>"+L(dn.dinh_nghia_am)+"</div>";
let h="";D.vet.forEach((x,k)=>{const q=(S[x.ma]||{}).quyet;const c=q==="DAT"?"var(--ok)":q==="SUA"?"var(--warn)":q?"var(--bad)":"transparent";h+=`<span title="${x.ma} ${x.lop}" style="background:${c};${k===I?"outline:2px solid var(--acc)":""}" onclick="go(${k}-I)"></span>`});document.getElementById("ds").innerHTML=h}
function chep(){const s=V().goc_tuyet_doi;try{navigator.clipboard.writeText(s)}catch(e){prompt("Đường dẫn ảnh gốc:",s)}}
function mo(){napMask();const g=V();document.getElementById("lk").href=g.goc;document.getElementById("lk2").href=g.goc;document.getElementById("dg").textContent=g.goc_tuyet_doi+" · vùng cắt x "+g.cat[0]+"–"+g.cat[2]+", y "+g.cat[1]+"–"+g.cat[3];im.onload=()=>{ve();hien()};im.src="anh/"+V().ma+"_cat.png";im2.src=im.src;document.getElementById("toan").src="anh/"+V().ma+"_toan.jpg";ve();hien()}
function go(d){I=Math.min(D.vet.length-1,Math.max(0,I+d));mo()}
function tong(){const n=D.vet.filter(v=>(S[v.ma]||{}).quyet).length;document.getElementById("tong").textContent="đã quyết "+n+" · mục tiêu 30 (kiểm code — Andy Tin #1981; 30 vết đầu đã trải đủ 7 lớp)"+(n>=30?" ✓ đủ — bấm Tải kết quả":"")}
function doiMask(){const v=V(),s=st(v);s.sua=nen(MK);if(s.quyet!=="SUA"){s.quyet="SUA";s.doi_quyet++}luu();hien()}
function quyet(q){const v=V(),s=st(v);if(q==="DAT"&&s.sua){if(!confirm("Đã sửa mask. Chọn Đạt = bỏ phần sửa, giữ mask chuyên gia?"))return;s.sua=null;napMask();phu()}
if(s.quyet!==q){s.quyet=q;s.doi_quyet++}lastAct=Date.now();luu();hien()}
function coAmb(){st(V()).amb=document.getElementById("amb").checked;luu()}
function ghiChu(){st(V()).ghi_chu=document.getElementById("gc").value;lastAct=Date.now();luu()}
function hoanTac(){const u=UNDO.pop();if(!u)return;MK=u;doiMask();phu()}
function veLai(){UNDO.push(MK.slice());const s=st(V());s.sua=null;napMask();phu();if(s.quyet==="SUA"){s.quyet=null}luu();hien()}
function xoaHet(){UNDO.push(MK.slice());MK.fill(0);st(V()).net++;doiMask();phu()}
function to(p,xoa){const v=V(),[w,h]=WH(v);for(let y=Math.max(0,Math.floor(p[1]-R));y<=Math.min(h-1,Math.ceil(p[1]+R));y++)for(let x=Math.max(0,Math.floor(p[0]-R));x<=Math.min(w-1,Math.ceil(p[0]+R));x++){if((x+.5-p[0])**2+(y+.5-p[1])**2<=R*R)MK[y*w+x]=xoa?0:1}}
function pt(e){const r=e.currentTarget.getBoundingClientRect();return[(e.clientX-r.left)/ZM,(e.clientY-r.top)/ZM]}
cur.addEventListener("contextmenu",e=>e.preventDefault());
cur.addEventListener("mousedown",e=>{e.preventDefault();UNDO.push(MK.slice());if(UNDO.length>30)UNDO.shift();ve_={xoa:e.button===2||e.shiftKey,p:pt(e),dang:true};to(ve_.p,ve_.xoa);st(V()).net++;lastAct=Date.now();phu()});
CURS.forEach(cv=>cv.addEventListener("mousemove",e=>{const p=pt(e);if(ve_&&ve_.dang){const q=ve_.p,n=Math.ceil(Math.hypot(p[0]-q[0],p[1]-q[1])/Math.max(1,R/2));for(let k=1;k<=n;k++)to([q[0]+(p[0]-q[0])*k/n,q[1]+(p[1]-q[1])*k/n],ve_.xoa);ve_.p=p;lastAct=Date.now()}else{ve_={xoa:e.shiftKey,p:p,dang:false}}phu()}));
window.addEventListener("mouseup",()=>{if(ve_&&ve_.dang){ve_.dang=false;doiMask()}});
CURS.forEach(cv=>cv.addEventListener("mouseleave",()=>{if(ve_&&!ve_.dang){ve_=null;phu()}}));
cur2.style.cursor="crosshair";cur.style.cursor="crosshair";
document.addEventListener("click",e=>{const b=e.target.closest("button");if(b)b.blur()});
window.addEventListener("keydown",e=>{lastAct=Date.now();if(e.target.tagName==="TEXTAREA")return;
if(e.key==="ArrowRight"){go(1);return}if(e.key==="ArrowLeft"){go(-1);return}
if((e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==="z"){e.preventDefault();hoanTac();return}
if(e.key===" "){e.preventDefault();if(!AN){AN=true;phu()}return}
const q={"1":"DAT","2":"SUA","3":"SAI_CHO","4":"KHONG_DU"}[e.key];if(q){quyet(q);return}
if(e.key==="a"||e.key==="A"){const c=document.getElementById("amb");c.checked=!c.checked;coAmb();return}
if(e.key==="o"||e.key==="O"){kieu((KIEU+1)%3);return}
if(e.key==="h"||e.key==="H"){kieu(KIEU===2?(KIEU_TRUOC||1):(KIEU_TRUOC=KIEU,2));return}
if(e.key==="["){R=Math.max(1,R-1);hien();phu()}if(e.key==="]"){R=Math.min(60,R+1);hien();phu()}});
window.addEventListener("keyup",e=>{if(e.key===" "){AN=false;phu()}});
["mousemove","wheel"].forEach(t=>window.addEventListener(t,()=>{lastAct=Date.now()},{passive:true}));
setInterval(()=>{if(document.visibilityState==="visible"&&document.hasFocus()&&Date.now()-lastAct<30000){st(V()).giay++;if(st(V()).giay%5===0)luu()}},1000);
function tai(){const out={loai:"ALN-EXP-139 Bước 1H — Andy verify mask chuyên gia Hydro (ALN-342)",luc:new Date().toISOString(),mau_sha256:D.mau_sha256,spec_phien_ban:D.spec_phien_ban,spec_sha256:D.spec_sha256,
quy_uoc_mask:"crop [x0,y0,x1,y1] · độ dài loạt theo HÀNG bắt đầu bằng loạt 0",vet:{}};
D.vet.forEach(v=>{const s=S[v.ma];if(!s)return;out.vet[v.ma]={lop:v.lop,quyet:s.quyet,ambiguous_boundary:!!s.amb,ghi_chu:s.ghi_chu||"",active_seconds:s.giay,so_net_co:s.net,doi_quyet:s.doi_quyet,cat:v.cat,mask_sua:s.quyet==="SUA"?s.sua:null}});
const bl=new Blob([JSON.stringify(out)],{type:"application/json"}),u=URL.createObjectURL(bl),l=document.createElement("a");l.href=u;l.download="verify_1h_ket_qua.json";l.click()}
let KIEU_TRUOC=1;window.addEventListener("resize",()=>{ZM=0;ve()});nut();loc();mo();tong();
</script></body></html>"""

if __name__ == "__main__":
    main()
