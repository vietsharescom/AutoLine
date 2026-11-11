"""EXP-086 §4c — "nếu chỉnh luật thì sao" trên CHÍNH lô P12 / P14–P16 (Andy hỏi). KHÔNG nhìn lại ảnh, chỉ biến đổi máy móc box đã khoá:
  luật 1 sửa: thêm lại vạch Claude đã ghi "bỏ theo T1-09" (toạ độ ghi TRƯỚC khi chấm) → scratch, bề ngang box ≥ 0,34 sợi (trung vị box scratch pilot)
  luật 3 / 9 sửa: box crushed kéo theo cỡ pilot (dài ≥ 2,29 · rộng ≥ 0,63 sợi, giữ tâm, dài theo trục dọc ảnh)
Số cỡ lấy từ danh_gia_nguong.json (nhãn pilot 23 ảnh, GỒM cả 4 ảnh này) → kết quả LẠC QUAN, không phải đánh giá độc lập.
→ box_claude_v2.json → chấm bằng cham.py (cùng thước).
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
BO_LUAT1 = {"P12": [(1060, 285, 25, 85)], "P16": [(1080, 700, 12, 60)]}   # từ box_claude.json "bo_theo_luat"


def main():
    v1 = json.loads((HERE / "box_claude.json").read_text(encoding="utf-8"))
    ng = json.loads((HERE / "danh_gia_nguong.json").read_text(encoding="utf-8"))
    soi = json.loads((ROOT / "runs/ALN-EXP-086/xem/soi_px.json").read_text(encoding="utf-8"))
    cr_dai, cr_rong, sc_rong = ng["crushed"]["dai_trung_vi"], ng["crushed"]["ngang_trung_vi"], ng["scratch"]["ngang_trung_vi"]
    out = {"ghi_chu": "v2 = v1 + chỉnh luật 1 / 3 / 9 máy móc (chinh_luat.py), không nhìn lại ảnh", "anh": {}}
    for m, bs in v1["anh"].items():
        so = soi[m]
        moi = []
        for b in bs:
            x, y, w, h = b["box"]
            if b["lop"] == "crushed":
                cx, cy = x + w / 2, y + h / 2
                w2, h2 = max(w, cr_rong * so), max(h, cr_dai * so)
                b = dict(b, box=[round(cx - w2 / 2, 1), round(cy - h2 / 2, 1), round(w2, 1), round(h2, 1)], chinh="luat 3/9: crushed theo cỡ pilot")
            moi.append(b)
        for (x, y, w, h) in BO_LUAT1.get(m, []):
            cx = x + w / 2
            w2 = max(w, sc_rong * so)
            moi.append({"box": [round(cx - w2 / 2, 1), y, round(w2, 1), h], "lop": "scratch", "dong": "T2-01", "tin": "thap", "chinh": "luat 1: them lai vach bi bo"})
        out["anh"][m] = moi
    (HERE / "box_claude_v2.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({m: len(v) for m, v in out["anh"].items()}))


if __name__ == "__main__":
    main()
