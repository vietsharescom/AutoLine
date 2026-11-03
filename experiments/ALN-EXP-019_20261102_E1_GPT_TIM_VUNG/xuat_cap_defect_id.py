"""ALN-EXP-019 — xuất ảnh các cặp box Andy có thể là CÙNG MỘT VẾT để Andy gán `defect_id` (README §2.1, Andy #743).

Chỉ vẽ box Andy (vòng 1 khoá b2) — không có đầu ra GPT tìm vùng → Andy vẫn mù.
Ứng viên: cùng ảnh, cùng lớp, chồng theo trục ngang, cách dọc < 60 px (luật Claude nêu ở README §2.1).
`defect_id` chỉ dùng cho báo cáo phụ "Defect Coverage" — không thay TP / FP / FN, P, R, F1 (Andy #743).

    python experiments/ALN-EXP-019_20261102_E1_GPT_TIM_VUNG/xuat_cap_defect_id.py
Ra: runs/ALN-EXP-019/defect_id/ (ngoài git — ảnh khách): cap_NN.png · tong_hop.png · phieu_defect_id.json (Andy điền `cung_vet`).
"""
import hashlib
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
VONG1 = ROOT / "runs/ALN-044/cvat/vong1_khoa_20261103_b3.json"        # b3 có góc xoay (CA-024); bản b2 cũ → runs/…/defect_id/ (sai hình học)
SHA_VONG1 = "91c6fae6f1954bc1f67f1dfe5821531cae9c2b3ac35d2956b4d63c5363aab9b1"
PILOT = ROOT / "runs/ALN-044/pilot/danh_sach.json"
RAW = ROOT / "data/raw/linevue"
OUT = ROOT / "runs/ALN-EXP-019/defect_id_b3"
KHOANG_DOC_PX = 60
LE_PX = 60
CAO_PX = 900                     # mỗi ô ghép cao cố định cho dễ nhìn
MAU = [(255, 60, 60), (40, 200, 255)]
FONT = "C:/Windows/Fonts/segoeui.ttf"   # có dấu tiếng Việt


def _font(co):
    try:
        return ImageFont.truetype(FONT, co)
    except OSError:
        return ImageFont.load_default(size=co)


def cap_ung_vien(anh):
    out = []
    for ma in sorted(anh):
        b = anh[ma]["box"]
        for i in range(len(b)):
            for j in range(i + 1, len(b)):
                if b[i]["lop"] != b[j]["lop"]:
                    continue
                x1, y1, w1, h1 = b[i]["bbox"]
                x2, y2, w2, h2 = b[j]["bbox"]
                chong_ngang = min(x1 + w1, x2 + w2) - max(x1, x2)
                khoang_doc = max(y1, y2) - min(y1 + h1, y2 + h2)
                if chong_ngang > 0 and khoang_doc < KHOANG_DOC_PX:
                    out.append({"ma": ma, "lop": b[i]["lop"], "i": i, "j": j, "bbox_a": b[i]["bbox"], "bbox_b": b[j]["bbox"],
                                "obb_a": b[i].get("obb"), "obb_b": b[j].get("obb"), "khoang_doc_px": round(khoang_doc, 1)})
    return out


def ve_cap(im, c, so):
    xs = [c["bbox_a"][0], c["bbox_b"][0], c["bbox_a"][0] + c["bbox_a"][2], c["bbox_b"][0] + c["bbox_b"][2]]
    ys = [c["bbox_a"][1], c["bbox_b"][1], c["bbox_a"][1] + c["bbox_a"][3], c["bbox_b"][1] + c["bbox_b"][3]]
    x0, y0 = max(0, int(min(xs)) - LE_PX), max(0, int(min(ys)) - LE_PX)
    x1, y1 = min(im.width, int(max(xs)) + LE_PX), min(im.height, int(max(ys)) + LE_PX)
    x0, x1 = max(0, x0 - 100), min(im.width, x1 + 100)   # thêm ngữ cảnh hai bên dải cáp
    crop = im.crop((x0, y0, x1, y1))
    z = CAO_PX / crop.height
    crop = crop.resize((round(crop.width * z), CAO_PX), Image.LANCZOS)
    d = ImageDraw.Draw(crop)
    for k, (bb, obb, ten) in enumerate(((c["bbox_a"], c.get("obb_a"), "A"), (c["bbox_b"], c.get("obb_b"), "B"))):
        bx, by, bw, bh = bb
        r = [(bx - x0) * z, (by - y0) * z, (bx + bw - x0) * z, (by + bh - y0) * z]
        if obb:                                                       # box xoay: vẽ đúng 4 đỉnh như CVAT (CA-024)
            d.polygon([((px - x0) * z, (py - y0) * z) for px, py in obb], outline=MAU[k], width=3)
        else:
            d.rectangle(r, outline=MAU[k], width=3)
        d.text((r[2] + 4, r[1]), ten, fill=MAU[k], font=_font(28))
    khung = Image.new("RGB", (max(crop.width, 460), CAO_PX + 70), "white")
    khung.paste(crop, ((khung.width - crop.width) // 2, 70))
    dk = ImageDraw.Draw(khung)
    dk.text((8, 4), f"Cặp {so:02d} · {c['ma']} · {c['lop']}", fill="black", font=_font(26))
    dk.text((8, 38), f"A = box {c['i']} · B = box {c['j']} · cách dọc {c['khoang_doc_px']} px", fill=(80, 80, 80), font=_font(18))
    return khung


def main():
    if hashlib.sha256(VONG1.read_bytes()).hexdigest() != SHA_VONG1:
        raise SystemExit("tệp khoá vòng 1 lệch sha — dừng")
    anh = json.loads(VONG1.read_text(encoding="utf-8"))["anh"]
    path = {a["ma"]: a["path"] for a in json.loads(PILOT.read_text(encoding="utf-8"))["anh"]}
    caps = cap_ung_vien(anh)
    OUT.mkdir(parents=True, exist_ok=True)
    tranh = []
    for so, c in enumerate(caps, 1):
        im = Image.open(RAW / path[c["ma"]]).convert("RGB")
        t = ve_cap(im, c, so)
        t.save(OUT / f"cap_{so:02d}.png")
        tranh.append(t)
        c["so"] = so
        c["ket_qua"] = None    # Andy điền: "cung" (cùng một vết → chung defect_id) / "khac" (hai vết → ID riêng) / "chua_xac_dinh" (không ép gán)
    w = sum(t.width for t in tranh) + 10 * (len(tranh) - 1)
    h = max(t.height for t in tranh)
    tong = Image.new("RGB", (w, h), (230, 230, 230))
    x = 0
    for t in tranh:
        tong.paste(t, (x, 0))
        x += t.width + 10
    tong.save(OUT / "tong_hop.png")
    phieu = {"muc_dich": "defect_id cho báo cáo phụ Defect Coverage — không thay TP / FP / FN, P, R, F1 (Andy #743)",
             "vong1_sha256": SHA_VONG1, "luat_ung_vien": f"cùng ảnh, cùng lớp, chồng ngang, cách dọc < {KHOANG_DOC_PX} px",
             "huong_dan": "mỗi cặp: ket_qua = 'cung' (A, B cùng một vết → chung defect_id) / 'khac' (hai vết → ID riêng) / "
                          "'chua_xac_dinh' (không đủ thông tin — để chưa giải quyết, không ép gán). Box và toạ độ gốc giữ nguyên, không gộp / sửa.",
             "gioi_han": "chỉ định danh vết + thống kê nhóm độc lập; không phải bằng chứng GPT phát hiện đúng vết (#744)",
             "cap": caps}
    (OUT / "phieu_defect_id.json").write_text(json.dumps(phieu, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{len(caps)} cặp → {OUT}")


if __name__ == "__main__":
    main()
