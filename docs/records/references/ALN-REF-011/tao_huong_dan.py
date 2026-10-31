"""ALN-FID-007 §3.6 (T10): trang huong dan phan biet lop + xem lai cau nham. Chi doc mau_51.json, dap_an.json, bai_kiem_andy.json.
Noi dung tach 3 muc: S1 (nguyen van ALN-REF-007 §3.1) · DO (nhan chuyen gia, ALN-REF-009 LVL-DEC-001 §3) · SUY (Claude suy ra, chua ai xac nhan).
Chay: python docs/records/references/ALN-REF-011/tao_huong_dan.py"""
import html
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
# lop: (muc, S1 nguyen van, dich, so loi, dai p50, cao p50) — dai = doc cap, cao = ngang cap, don vi = so soi
S1 = {
    "bent strand": [("light", "Distortion smaller than the width of a strand.", "cong lệch nhỏ hơn bề rộng 1 sợi", 15, 10.3, 2.5), ("important", "Distortion bigger than the width of a strand.", "cong lệch lớn hơn bề rộng 1 sợi", 1, 10.6, 2.7)],
    "spaced strand": [("light", "Slightly spaced, the next layer of strands cannot be seen.", "hở nhẹ, chưa thấy lớp sợi bên dưới", 74, 13.2, 3.4), ("important", "Next layer of strands can be seen.", "thấy lớp sợi bên dưới", 22, 22.3, 9.1)],
    "deposit": [("light", "Deposit is smaller than the width of a strand.", "chất bám nhỏ hơn bề rộng 1 sợi", 32, 5.7, 2.5), ("important", "Deposit is bigger than the width of a strand.", "chất bám lớn hơn bề rộng 1 sợi", 18, 5.7, 3.8)],
    "welded strand": [("superficial", "Each strand is identifiable.", "còn nhận ra từng sợi", 6, 4.4, 2.4), ("partial", "Strands are fused together.", "các sợi dính vào nhau", 7, 4.9, 3.6), ("deep", "A strand is completely disconnected by the fusion.", "một sợi bị đứt rời do nóng chảy", 7, 4.6, 3.0)],
    "crushed": [("light", "Crushed part is smaller than the width of a strand.", "phần bị dập nhỏ hơn bề rộng 1 sợi", 24, 2.4, 2.6), ("important", "Crushed part is bigger than the width of a strand.", "phần bị dập lớn hơn bề rộng 1 sợi", 7, 3.6, 3.9)],
    "long scratch": [("light", "Scratch width smaller than 1/3 of a strand width.", "bề rộng vết xước nhỏ hơn 1/3 sợi", 20, 18.8, 1.7), ("important", "Scratch width bigger than 1/3 of a strand width.", "bề rộng vết xước lớn hơn 1/3 sợi", 7, 23.1, 5.1)],
    "broken strand": [("partial", "The strand is modified but still connected.", "sợi biến dạng nhưng còn nối", 12, 1.8, 1.7), ("complete", "The strand is completely cut but still in place.", "sợi đứt hẳn nhưng còn nằm chỗ cũ", 9, 1.7, 1.3), ("extracted", "The strand is cut; part of it is seen outside of the cable.", "sợi đứt, một phần thò ra ngoài cáp", 15, 13.9, 1.6)],
}
# cap de lan: a, b, phan biet bang so do?, cau hoi kiem tra (SUY)
CAP = [
    ("bent strand", "spaced strand", "Cỡ box <b>chồng nhau</b> (bent 10,3 × 2,5 · spaced light 13,2 × 3,4): số đo <b>không</b> tách được. Phải nhìn hình.",
     "Nhìn chính sợi hay nhìn khe? <b>Sợi tự cong lệch khỏi đường đi</b>, khe không rõ → nghiêng bent. <b>Khe giữa hai sợi mở ra</b>, sợi tương đối thẳng → nghiêng spaced. Thấy lớp sợi bên dưới: chữ S1 chỉ về spaced important, <b>nhưng không tuyệt đối</b>: vết C1:036_00 có khe thấy lớp dưới, chuyên gia vẫn ghi bent light ở cả 15 box. Cặp này <b>chưa có luật phân xử</b>; không chắc thì dùng bất định."),
    ("deposit", "welded strand", "Cỡ box <b>chồng nhau</b> (deposit 5,7 × 2,5–3,8 · welded 4,4–4,9 × 2,4–3,6). Dữ liệu: 15 / 17 nhóm welded đi kèm lớp khác (FID-007 D2).",
     "Có vật chất <b>nằm trên</b> sợi, sợi bên dưới vẫn nguyên dạng → nghiêng deposit. Bản thân <b>các sợi dính vào nhau / dấu nóng chảy</b> → nghiêng welded. Chỗ khó nhất: welded superficial (còn nhận ra từng sợi) nhìn gần giống vết bám."),
    ("crushed", "long scratch", "<b>Tách được bằng số đo:</b> chiều dọc cáp crushed 2,4–3,6 sợi (p75 light 4,2) · scratch 18,8–23,1 sợi (p25 light 12,6). Vết dài nhiều lần → scratch; vết ngắn gần tròn → crushed.",
     "Vết <b>chạy dài dọc cáp</b>, hẹp → long scratch. Một <b>chỗ ngắn bị dập bẹp</b> → crushed."),
    ("broken strand", "crushed", "Thường tách được: broken partial / complete 1,7–1,8 × 1,3–1,7 (gói trong <b>1 sợi</b>) · crushed 2,4–3,6 × 2,6–3,9 (<b>rộng hơn</b>). <i>Câu nhầm nhiều nhất: 2 lần.</i>",
     "<b>Không cần đứt mới là broken</b> (S1: partial = sợi biến dạng nhưng còn nối). Tổn thương <b>gói trong một sợi</b>, kể cả chưa đứt → nghiêng broken. <b>Vùng dập rộng hơn 1 sợi</b> → nghiêng crushed."),
    ("broken strand", "bent strand", "Broken extracted dài 13,9 × 1,6 và bent 10,3 × 2,5 <b>khá gần nhau</b>; số đo không đủ.",
     "Theo sợi dọc vết: có <b>đầu đứt, sợi thò ra ngoài</b> → broken extracted (chữ S1). Sợi <b>liền, chỉ cong</b> → bent."),
    ("deposit", "long scratch", "Dọc cáp deposit 5,7 sợi · scratch 18,8–23,1 sợi: thường tách được.", "Vết có <b>chất phủ lên</b> và ngắn → deposit. <b>Đường xước mảnh, dài</b> → scratch."),
    ("spaced strand", "crushed", "Dọc cáp spaced 13,2–22,3 sợi · crushed 2,4–3,6 sợi: tách được.", "<b>Khe dài dọc cáp</b> → spaced. <b>Chỗ dập ngắn</b> → crushed."),
]
LY_DO = ["ảnh không đủ rõ", "định nghĩa mơ hồ", "giờ thấy chuyên gia đúng", "vẫn nghĩ tôi đúng / nghi nhãn"]


def main():
    mau = json.loads((HERE / "mau_51.json").read_text(encoding="utf-8"))
    dap = json.loads((HERE / "dap_an.json").read_text(encoding="utf-8"))["bai"]
    bai = {x["q"]: x for x in json.loads((HERE / "bai_kiem_andy.json").read_text(encoding="utf-8"))}

    def anh(lop, n=2):
        """Lay o mau cua lop, moi muc 1 o, uu tien ADEQUATE."""
        out, seen = [], set()
        for r in sorted(mau, key=lambda r: r["diversity_status"] != "ADEQUATE"):
            if r["lop"] == lop and r["muc"] not in seen and len(out) < n and "kem" not in r["selection_reason"]:
                seen.add(r["muc"])
                out.append(f"<figure><img src=mau/{r['o']}_cat.jpg alt='{lop}'><figcaption>{lop} · {r['muc']}</figcaption></figure>")
        return "".join(out)

    p = ["<!DOCTYPE html><html lang=vi><meta charset=utf-8><meta name=viewport content='width=device-width,initial-scale=1'><title>Phân biệt 7 lớp Hydro</title><style>"
         "body{font:15px/1.5 system-ui,sans-serif;margin:0 auto;padding:16px;max-width:1040px;color:#1c1c1c;background:#fff}h1{font-size:24px}h2{font-size:19px;margin-top:32px;border-bottom:2px solid #ccc;padding-bottom:4px}"
         "h3{font-size:16px;margin:0 0 6px}table{border-collapse:collapse;width:100%;margin:8px 0}td,th{border:1px solid #bbb;padding:5px 7px;text-align:left;vertical-align:top}th{background:#eee}"
         ".k{border:1px solid #bbb;border-radius:6px;padding:12px;margin:12px 0}.h{display:flex;flex-wrap:wrap;gap:8px;align-items:flex-start}figure{margin:0;width:230px}figure img{width:100%;display:block}figcaption{font-size:13px}"
         ".s1{background:#e8f3ea;padding:6px 8px;margin:6px 0}.do{background:#e7eff8;padding:6px 8px;margin:6px 0}.suy{background:#fdf1dc;padding:6px 8px;margin:6px 0}"
         ".b{font-weight:700}textarea{width:100%;box-sizing:border-box}select{font-size:14px;margin:4px 0}.q img{width:300px;max-width:100%}.tb{font-weight:700}@media(max-width:560px){figure{width:100%}}"
         "</style><h1>Phân biệt 7 lớp lỗi Hydro</h1>"
         "<p>Dùng khi vẽ gold và khi xem lại bài kiểm 20 box. Chỉ dùng nội bộ. Nguồn ảnh: CableInspect-AD, Hydro-Québec, CC BY-NC-SA 4.0.</p>"
         "<div class=k><b>Đọc trước:</b> Hydro <b>không công bố định nghĩa lớp</b>. Bảng S1 chỉ định nghĩa <b>mức</b>, và chuyên gia gán theo hình dạng. Vì vậy mỗi nội dung dưới đây mang một màu:"
         "<div class=s1><span class=b>S1</span>: chữ chuyên gia, nguyên văn (ALN-REF-007).</div><div class=do><span class=b>ĐO</span>: đo ngược từ nhãn chuyên gia, đơn vị số sợi, dài = dọc cáp, cao = ngang cáp, trung vị theo lỗi (ALN-REF-009, đo ở LVL 2026-10-23).</div>"
         "<div class=suy><span class=b>SUY</span>: Claude suy ra để gợi ý nhìn gì. <b>Chưa chuyên gia nào xác nhận</b>, chưa là luật. Không chắc thì dùng bất định (D1), đừng đoán.</div></div>"
         "<h2>1. Bảng tiêu chuẩn</h2><table><tr><th>Lớp</th><th>Mức</th><th>S1 nguyên văn</th><th>Tiếng Việt</th><th>Số lỗi</th><th>Dài × cao (sợi)</th></tr>"]
    for lop, ms in S1.items():
        for i, (m, en, vi, n, d, c) in enumerate(ms):
            p.append("<tr>" + (f"<td rowspan={len(ms)}><b>{lop}</b></td>" if i == 0 else "") + f"<td>{m}</td><td>{html.escape(en)}</td><td>{vi}</td><td>{n}</td><td>{str(d).replace('.', ',')} × {str(c).replace('.', ',')}</td></tr>")
    p.append("</table><p>Đếm theo <b>số sợi trên chính ảnh</b>, không quy đổi pixel (FID-007 C3). bent / important chỉ có 1 lỗi: đừng coi số đó là đại diện.</p>"
             "<h3>Mức nào dùng cho lớp nào</h3><table><tr><th>Bộ mức</th><th>Lớp</th><th>Đo cái gì</th></tr>"
             "<tr><td rowspan=5><b>light · important</b></td><td>bent strand</td><td>độ cong lệch so với bề rộng 1 sợi</td></tr>"
             "<tr><td>crushed</td><td>phần bị dập so với bề rộng 1 sợi</td></tr><tr><td>deposit</td><td>chất bám so với bề rộng 1 sợi</td></tr>"
             "<tr><td>long scratch</td><td>bề rộng vết xước so với <b>1/3</b> sợi</td></tr><tr><td>spaced strand</td><td><b>có thấy lớp sợi bên dưới không</b>, không đo bề rộng</td></tr>"
             "<tr><td><b>partial · complete · extracted</b></td><td>broken strand</td><td>trạng thái sợi: còn nối → đứt, còn chỗ cũ → đứt, thò ra ngoài</td></tr>"
             "<tr><td><b>superficial · partial · deep</b></td><td>welded strand</td><td>mức dính: còn nhận ra từng sợi → dính nhau → đứt rời do nóng chảy</td></tr></table>"
             "<p>Không so <code>light</code> với <code>partial</code>: chúng thuộc hai bộ mức khác nhau, không nằm trên cùng một thang. <code>partial</code> của broken và của welded cũng là hai nghĩa khác nhau (FID-007 §3.1).</p>"
             "<h2>2. Các cặp dễ lẫn</h2>")
    for a, b, do, suy in CAP:
        p.append(f"<div class=k><h3>{a} ↔ {b}</h3><div class=do><span class=b>ĐO:</span> {do}</div><div class=suy><span class=b>SUY:</span> {suy}</div><div class=h>{anh(a)}{anh(b)}</div></div>")
    p.append("<h2>3. Xem lại 9 câu nhầm</h2><p>Chọn vì sao, ghi thêm nếu muốn. Xong bấm <b>Lưu</b> ở cuối rồi dán kết quả vào chat cho Claude.</p>")
    n = 0
    for i, d in enumerate(dap):
        x = bai[i]
        if x["lop"] == d["lop"]:
            continue
        opt = "<option value=''>vì sao?</option>" + "".join(f"<option>{y}</option>" for y in LY_DO)
        p.append(f"<div class='k q' data-q={i + 1}><h3>Câu {i + 1}: chuyên gia <u>{d['lop']} · {d['muc']}</u>, Andy chọn {x['lop']} · {x['muc']}</h3><div class=h><img src=bai_kiem/q{i:02d}_cat.jpg alt='cắt sát'><img src=bai_kiem/q{i:02d}_nen.jpg alt='ngữ cảnh'></div>"
                 f"<select>{opt}</select><textarea rows=2 placeholder='ghi chú'></textarea></div>")
        n += 1
    p.append("<button onclick=luu()>Lưu</button> <span class=tb id=tb></span><textarea id=kq readonly rows=6 style='display:none;margin-top:8px'></textarea>"
             "<script>var K='aln_xem_lai_10';function lay(){return [].map.call(document.querySelectorAll('.q'),function(d){return{cau:+d.dataset.q,ly_do:d.querySelector('select').value,ghi_chu:d.querySelector('textarea').value}})}"
             "function giu(){try{localStorage.setItem(K,JSON.stringify(lay()))}catch(e){}}"
             "function nap(){var r=null;try{r=JSON.parse(localStorage.getItem(K))}catch(e){}if(!r)return;var q=document.querySelectorAll('.q');r.forEach(function(x,i){if(q[i]){q[i].querySelector('select').value=x.ly_do;q[i].querySelector('textarea').value=x.ghi_chu}})}"
             "function luu(){var s=JSON.stringify(lay()),t=document.getElementById('kq'),m=document.getElementById('tb');t.value=s;t.style.display='block';t.select();giu();"
             "var tay='Bấm vào ô dưới, Ctrl+A, Ctrl+C rồi dán vào chat cho Claude.';try{navigator.clipboard.writeText(s).then(function(){m.textContent='Đã chép: dán (Ctrl+V) vào chat cho Claude.'},function(){m.textContent=tay})}catch(e){m.textContent=tay}}"
             "nap();document.body.addEventListener('change',giu)</script></html>")
    (HERE / "huong_dan_phan_biet.html").write_text("".join(p), encoding="utf-8")
    print("cau nham", n, "cap", len(CAP))


if __name__ == "__main__":
    main()
