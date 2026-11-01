"""ALN-FID-007 v1.1 §3.7 — bộ pilot luật vẽ trên ảnh LineVue (ALN-044, T11). Chạy: python docs/records/references/ALN-REF-011/tao_pilot.py
Chọn ảnh ngẫu nhiên có seed, chỉ từ video KHÔNG gold (loại new_inspection_09 / _14 + video cách ly, đọc configs/gold_registry.yaml),
rải đều theo video và theo thư mục anomaly / good (tên thư mục không phải đáp án — SRS-DATA-014). Không dùng model / GPT (Andy phiên 6).
Đầu ra NGOÀI GIT (ảnh khách, NFR-002): runs/ALN-044/pilot/ — ve.html (vòng 1), ve_vong2.html (vòng lặp ~10 ảnh xáo, mở sau ≥ 1 ngày), danh_sach.json.
Trang tham chiếu ảnh tại chỗ trong data/raw/linevue (không chép ảnh)."""
import json
import random
import sys
from collections import defaultdict
from pathlib import Path

from tao_bang_mau import LOP

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(ROOT / "src"))
from autoline import leak_guard, manifest  # noqa: E402

SEED = 20261031
N, N_ANOMALY, N_VONG2 = 25, 15, 10
OUT = ROOT / "runs/ALN-044/pilot"
VUONG = ["không xác định được lớp", "không phân biệt được mức", "không tìm được sợi tham chiếu", "hai lớp chồng nhau",
         "không rõ ranh giới box", "hiện tượng ngoài 7 lớp"]


def chon():
    reg = leak_guard.load_registry()
    cam = reg["gold"] | reg["quarantined"]
    man = json.loads((ROOT / "data/raw/linevue/manifest_sha256.json").read_text(encoding="utf-8"))
    by = defaultdict(list)
    for t in man["tep"]:
        v = manifest.source_video(Path(t["path"]).stem)
        if v is None or v in cam:
            continue
        by[(t["path"].split("/")[0], v)].append(t)
    rng = random.Random(SEED)
    out = []
    for thu_muc, n in (("anomaly", N_ANOMALY), ("good", N - N_ANOMALY)):
        vids = sorted(v for f, v in by if f == thu_muc)
        rng.shuffle(vids)
        pool = {v: rng.sample(by[(thu_muc, v)], len(by[(thu_muc, v)])) for v in vids}
        i = 0
        while sum(1 for x in out if x["thu_muc"] == thu_muc) < n:
            v = vids[i % len(vids)]
            if pool[v]:
                t = pool[v].pop()
                out.append({"path": t["path"], "sha256": t["sha256"], "video": v, "thu_muc": thu_muc})
            i += 1
    rng.shuffle(out)
    for k, x in enumerate(out, 1):
        x["ma"] = f"P{k:02d}"            # ma mo: trang khong hien ten tep / thu muc (ten tep lo nhan anomaly / good)
    return out, sorted(cam)


TRANG = r"""<!DOCTYPE html><meta charset=utf-8><title>__TIEU_DE__</title>
<style>body{font:14px sans-serif;margin:12px;background:#f4f4f4}#bar{display:flex;gap:8px;align-items:center;flex-wrap:wrap;margin-bottom:8px}
#wrap{position:relative;display:inline-block}canvas{border:1px solid #888;cursor:crosshair;background:#000;max-width:100%}
#side{display:grid;grid-template-columns:1fr;gap:6px;margin-top:8px}.b{background:#fff;border:1px solid #ccc;padding:6px;border-radius:4px}
.b.sel{border:2px solid #d00}button{font:inherit;padding:4px 10px}textarea{width:100%;height:140px;font:12px monospace}
.hint{color:#555;font-size:12px}label{margin-right:10px}</style>
<h2>__TIEU_DE__</h2>
<p class=hint>Kéo chuột trên ảnh để vẽ box. Mỗi box chọn lớp + mức (chỉ hiện mức hợp lệ của lớp). Không chắc → chọn "không chắc". Kết quả tự giữ trong trình duyệt.
Xong hết bấm <b>Xuất kết quả</b> rồi dán phần chữ vào chat cho Claude. Không dùng GPT / model khi vẽ. Hướng dẫn: <a href="__HD__">huong_dan_pilot.html</a></p>
<div id=bar><button onclick=di(-1)>◀ ảnh trước</button><b id=so></b><button onclick=di(1)>ảnh sau ▶</button>
<button onclick=xoa()>Xoá box đang chọn</button><span class=hint id=tg></span></div>
<div id=wrap><canvas id=c></canvas></div>
<div class=b><b>Cả ảnh:</b> <label><input type=checkbox id=f_khong> không có lỗi thuộc 7 lớp</label>
<label><input type=checkbox id=f_ngoai> có hiện tượng ngoài 7 lớp (không vẽ box)</label><label><input type=checkbox id=f_mo> ảnh mờ, không đủ chi tiết</label><br>
<b>Vướng:</b> <span id=vuong></span><br><b>Ghi chú:</b> <input id=ghi style="width:70%"></div>
<div id=side></div>
<p><button onclick=xuat()>Xuất kết quả</button> <span class=hint id=da></span></p><textarea id=out readonly></textarea>
<script>
var ANH=__ANH__,LOP=__LOP__,VUONG=__VUONG__,K="__KHOA__",KC="không chắc";
var S=JSON.parse(localStorage.getItem(K)||"null")||{bat_dau:new Date().toISOString(),anh:{}};
var cur=0,img=new Image(),sc=1,sel=-1,keo=null,c=document.getElementById("c"),x=c.getContext("2d");
function luu(){try{localStorage.setItem(K,JSON.stringify(S))}catch(e){}}
function A(){var m=ANH[cur].ma;if(!S.anh[m])S.anh[m]={box:[],khong_loi:false,ngoai_7_lop:false,mo:false,vuong:[],ghi_chu:"",giay:0};return S.anh[m]}
var t0=Date.now();function cong(){A().giay+=Math.round((Date.now()-t0)/1000);t0=Date.now();luu()}
function ve(){x.drawImage(img,0,0,c.width,c.height);A().box.forEach(function(b,i){x.lineWidth=i==sel?3:2;x.strokeStyle=i==sel?"#f00":(b.lop?"#0f0":"#ff0");
x.strokeRect(b.x*sc,b.y*sc,b.w*sc,b.h*sc);x.fillStyle=x.strokeStyle;x.font="14px sans-serif";x.fillText((i+1)+" "+(b.lop||"?"),b.x*sc+2,b.y*sc-4)});
if(keo){x.strokeStyle="#0ff";x.strokeRect(Math.min(keo.a,keo.c),Math.min(keo.b,keo.d),Math.abs(keo.c-keo.a),Math.abs(keo.d-keo.b))}}
function ds(){var h="",a=A();a.box.forEach(function(b,i){var l="<option value=''>lớp</option>";Object.keys(LOP).concat([KC]).forEach(function(k){l+="<option"+(b.lop==k?" selected":"")+">"+k+"</option>"});
var m="<option value=''>mức</option>";(b.lop==KC?[KC]:(LOP[b.lop]||[]).concat([KC])).forEach(function(k){m+="<option"+(b.muc==k?" selected":"")+">"+k+"</option>"});
h+="<div class='b"+(i==sel?" sel":"")+"' onclick='chon("+i+")'>Box "+(i+1)+" <select onchange='dat("+i+",\"lop\",this.value)'>"+l+"</select> <select onchange='dat("+i+",\"muc\",this.value)'>"+m+"</select> <input placeholder='ghi chú box' value='"+(b.ghi||"").replace(/'/g,"&#39;")+"' onchange='dat("+i+",\"ghi\",this.value)'></div>"});
document.getElementById("side").innerHTML=h||"<div class=b>Chưa có box.</div>";
document.getElementById("f_khong").checked=a.khong_loi;document.getElementById("f_ngoai").checked=a.ngoai_7_lop;document.getElementById("f_mo").checked=a.mo;
document.getElementById("ghi").value=a.ghi_chu;document.getElementById("vuong").innerHTML=VUONG.map(function(v){return "<label><input type=checkbox "+(a.vuong.indexOf(v)>=0?"checked ":"")+"onchange='vg(this,\""+v+"\")'>"+v+"</label>"}).join("");
var xong=ANH.filter(function(p){var s=S.anh[p.ma];return s&&(s.box.length||s.khong_loi||s.mo)}).length;document.getElementById("da").textContent="đã làm "+xong+" / "+ANH.length+" ảnh";}
function chon(i){sel=i;ve();ds()}
function dat(i,k,v){var b=A().box[i];b[k]=v;if(k=="lop"){b.muc=v==KC?KC:""}luu();ve();ds()}
function vg(el,v){var a=A();a.vuong=a.vuong.filter(function(z){return z!=v});if(el.checked)a.vuong.push(v);luu()}
["f_khong","f_ngoai","f_mo"].forEach(function(id,j){document.getElementById(id).onchange=function(){A()[["khong_loi","ngoai_7_lop","mo"][j]]=this.checked;luu();ds()}});
document.getElementById("ghi").onchange=function(){A().ghi_chu=this.value;luu()};
function xoa(){if(sel<0)return;A().box.splice(sel,1);sel=-1;luu();ve();ds()}
function pos(e){var r=c.getBoundingClientRect();return [(e.clientX-r.left)*c.width/r.width,(e.clientY-r.top)*c.height/r.height]}
c.onmousedown=function(e){var p=pos(e);keo={a:p[0],b:p[1],c:p[0],d:p[1]}};
c.onmousemove=function(e){if(!keo)return;var p=pos(e);keo.c=p[0];keo.d=p[1];ve()};
c.onmouseup=function(e){if(!keo)return;var w=Math.abs(keo.c-keo.a),h=Math.abs(keo.d-keo.b);
if(w>4&&h>4){A().box.push({x:Math.round(Math.min(keo.a,keo.c)/sc),y:Math.round(Math.min(keo.b,keo.d)/sc),w:Math.round(w/sc),h:Math.round(h/sc),lop:"",muc:"",ghi:""});sel=A().box.length-1;luu()}
else{var q=pos(e),bs=A().box;sel=-1;for(var i=bs.length-1;i>=0;i--){var b=bs[i];if(q[0]>=b.x*sc&&q[0]<=(b.x+b.w)*sc&&q[1]>=b.y*sc&&q[1]<=(b.y+b.h)*sc){sel=i;break}}}
keo=null;ve();ds()};
function mo(i){cong();cur=(i+ANH.length)%ANH.length;sel=-1;document.getElementById("so").textContent="Ảnh "+ANH[cur].ma+" ("+(cur+1)+" / "+ANH.length+")";
img.onload=function(){sc=Math.min(1,(window.innerWidth-40)/img.naturalWidth);c.width=Math.round(img.naturalWidth*sc);c.height=Math.round(img.naturalHeight*sc);ve();ds()};
img.onerror=function(){document.getElementById("so").textContent="Không mở được ảnh "+ANH[cur].ma+" — mở trang từ đúng thư mục runs/ALN-044/pilot"};img.src=ANH[cur].src}
function di(d){mo(cur+d)}
function xuat(){cong();var thieu=[];ANH.forEach(function(p){var s=S.anh[p.ma];if(!s||!(s.box.length||s.khong_loi||s.mo))thieu.push(p.ma);else s.box.forEach(function(b,i){if(!b.lop||!b.muc)thieu.push(p.ma+" box "+(i+1))})});
var r={trang:"__KHOA__",xuat_luc:new Date().toISOString(),con_thieu:thieu,ket_qua:S};var t=JSON.stringify(r);document.getElementById("out").value=t;
try{navigator.clipboard.writeText(t);document.getElementById("da").textContent="Đã chép vào clipboard. Còn thiếu: "+(thieu.join(", ")||"không")}catch(e){document.getElementById("da").textContent="Chọn hết ô dưới rồi Ctrl+C"}}
setInterval(function(){document.getElementById("tg").textContent="giây ở ảnh này: "+(A().giay+Math.round((Date.now()-t0)/1000))},1000);
mo(0);
</script>"""

HUONG_DAN = """<!DOCTYPE html><meta charset=utf-8><title>Hướng dẫn pilot luật vẽ LineVue</title>
<style>body{font:15px sans-serif;max-width:900px;margin:20px auto;line-height:1.5}td,th{border:1px solid #bbb;padding:4px 8px}table{border-collapse:collapse}</style>
<h1>Pilot luật vẽ trên ảnh LineVue (ALN-044, FID-007 v1.1 §3.7)</h1>
<p><b>Mục đích:</b> kiểm luật vẽ 7 lớp Hydro có áp được và nhất quán trên ảnh LineVue không. <b>Không phải</b> tạo nhãn train, <b>không phải</b> bài thi đạt / trượt.</p>
<h2>Trước khi vẽ</h2><ol><li>Mở <a href="__REF__/huong_dan_phan_biet.html">bảng hướng dẫn phân biệt</a> và <a href="__REF__/bang_mau.html">bảng mẫu 51 ô</a> ở tab bên cạnh.</li>
<li>Không dùng GPT / model, không xem nháp máy.</li><li>__N__ ảnh, khoảng 45–60 phút. Có thể dừng giữa chừng: trang tự giữ bài.</li></ol>
<h2>Vòng 1 — <a href="ve.html">mở trang vẽ</a></h2><ol><li>Kéo chuột vẽ box quanh từng vùng lỗi. Mỗi box chọn lớp + mức.</li>
<li>Cùng lớp, cùng vết trên một ảnh = 1 box. Hai lớp tách được trên cùng vùng = 2 box (B2).</li>
<li>Không phân biệt được lớp → "không chắc", <b>không đoán</b>. Ảnh mờ → tích "ảnh mờ", không đoán lớp.</li>
<li>Hiện tượng ngoài 7 lớp (mold, shadow, đổi màu, ăn mòn…) → <b>không vẽ box</b>, tích "ngoài 7 lớp".</li>
<li>Không có lỗi 7 lớp → tích "không có lỗi thuộc 7 lớp". Tên thư mục gốc không phải đáp án nên trang không hiện.</li>
<li>Mọi chỗ vướng → tích ô "Vướng" + ghi chú. Đây là kết quả quan trọng nhất của pilot.</li>
<li>Xong: bấm <b>Xuất kết quả</b>, dán chữ vào chat cho Claude.</li></ol>
<h2>Tình huống pilot cần kết luận</h2><table><tr><th>Tình huống</th><th>Cách xử lý</th></tr>
<tr><td>Sợi đứt, có dấu nóng chảy</td><td>ghi lại: broken, welded hay 2 vùng riêng — đối chiếu bảng mẫu</td></tr>
<tr><td>Sợi đứt, thò ra, không thấy dấu nóng chảy</td><td>không tự suy ra welded</td></tr>
<tr><td>Vùng spaced có phần welded tách được</td><td>2 box nếu vùng tách thật</td></tr>
<tr><td>Không phân biệt được lớp</td><td>"không chắc"</td></tr><tr><td>Ảnh mờ</td><td>không đoán lớp</td></tr></table>
<h2>Vòng 2 (lặp) — sau ít nhất 1 ngày</h2><p>Mở <a href="ve_vong2.html">trang vòng 2</a>: __N2__ ảnh đã xáo, <b>không xem lại vòng 1</b>. Claude so lớp, mức, số box, hình học và hỏi nguyên nhân chỗ khác (đo nhất quán của chính Andy).</p>
<h2>Sau đó Claude làm</h2><p>Rà nhất quán giữa nhãn, luật và bảng mẫu (không phải chuyên gia độc lập), phân loại bất đồng theo nguyên nhân, đề xuất sửa FID-007 → Andy duyệt → khoá bộ lớp (ALN-041 DONE).</p>
<p style="color:#666">Ảnh: chọn ngẫu nhiên seed __SEED__, chỉ từ video không gold (loại __CAM__), rải đều theo video. Danh sách: danh_sach.json.</p>"""


def trang(anh, tieu_de, khoa):
    return (TRANG.replace("__TIEU_DE__", tieu_de).replace("__KHOA__", khoa).replace("__HD__", "huong_dan_pilot.html")
            .replace("__ANH__", json.dumps([{"ma": a["ma"], "src": "../../../data/raw/linevue/" + a["path"]} for a in anh]))
            .replace("__LOP__", json.dumps(LOP, ensure_ascii=False)).replace("__VUONG__", json.dumps(VUONG, ensure_ascii=False)))


def main():
    anh, cam = chon()
    vong2 = random.Random(SEED + 1).sample(anh, N_VONG2)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "ve.html").write_text(trang(anh, "Pilot vẽ LineVue — vòng 1", "aln044_vong1"), encoding="utf-8")
    (OUT / "ve_vong2.html").write_text(trang(vong2, "Pilot vẽ LineVue — vòng 2 (lặp)", "aln044_vong2"), encoding="utf-8")
    ref = Path("../../../docs/records/references/ALN-REF-011").as_posix()
    (OUT / "huong_dan_pilot.html").write_text(HUONG_DAN.replace("__REF__", ref).replace("__N__", str(N)).replace("__N2__", str(N_VONG2))
                                              .replace("__SEED__", str(SEED)).replace("__CAM__", ", ".join(cam)), encoding="utf-8")
    (OUT / "danh_sach.json").write_text(json.dumps({"seed": SEED, "loai_video": cam, "anh": anh, "vong2": [a["ma"] for a in vong2]}, ensure_ascii=False, indent=1), encoding="utf-8")
    from collections import Counter
    print(len(anh), "anh", Counter(a["thu_muc"] for a in anh), "video", len({a["video"] for a in anh}), Counter(a["video"] for a in anh))


if __name__ == "__main__":
    main()
