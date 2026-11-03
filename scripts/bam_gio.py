"""ALN-135 / D7 (QĐ 91) — bấm giờ từng ảnh cho E2 (vẽ tay) và E3 (sửa nháp), ghi JSON từng dòng.
Kế hoạch: docs/records/Andy_Note/ke_hoach_E1_E3.md §1.2 (ghi gì) · QĐ 93 X8 (tách giờ box / mask).

    python scripts/bam_gio.py --tap e2 [--dao] [--nguoi Andy]
    python scripts/bam_gio.py --tap e3 [--dao]

Mỗi ảnh 2 pha theo thứ tự: BOX (vẽ / sửa box + lớp) → MASK (duyệt / sửa mask cùng đầu ra). Phím (gõ rồi Enter):
    (Enter)  bắt đầu ảnh / xong pha hiện tại        p  tạm dừng ↔ tiếp (gián đoạn: điện thoại, nghỉ…) — không tính giờ
    b        bỏ ảnh này (ghi bo = true, có lý do)    q  thoát (ảnh đang dở KHÔNG ghi; chạy lại tiếp từ ảnh đó)
Xong ảnh: nhập số box · số thao tác (E2 tuỳ chọn) · độ khó 1–3 · ghi chú. Ghi runs/ALN-135/gio_<tap>.jsonl; chạy lại bỏ ảnh đã ghi.
Danh sách ảnh phải khớp sha khoá (runs/ALN-135/e2_e3_danh_sach.sha256) — lệch thì dừng.
"""
import argparse
import hashlib
import json
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "runs" / "ALN-135"
PHA = ("box", "mask")


class DongHo:
    """Đồng hồ một ảnh: các pha nối tiếp, tạm dừng không tính giờ. clock = giây đơn điệu, utc = chuỗi giờ UTC."""

    def __init__(self, clock=time.monotonic, utc=lambda: time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())):
        self.clock, self.utc = clock, utc
        self.giay = {p: 0.0 for p in PHA}
        self.tam_dung = []
        self.k = -1
        self.t0 = self.dung_tu = None
        self.bat_dau_utc = self.ket_thuc_utc = None

    @property
    def pha(self):
        return PHA[self.k] if 0 <= self.k < len(PHA) else None

    def bat_dau(self):
        self.k, self.t0, self.bat_dau_utc = 0, self.clock(), self.utc()

    def doi_tam_dung(self):
        """Tạm dừng nếu đang chạy, tiếp nếu đang dừng. → True khi vừa dừng."""
        if self.pha is None:
            raise RuntimeError("chưa bắt đầu")
        now = self.clock()
        if self.dung_tu is None:
            self.giay[self.pha] += now - self.t0
            self.dung_tu = now
            return True
        self.tam_dung.append({"pha": self.pha, "giay": round(now - self.dung_tu, 1)})
        self.dung_tu, self.t0 = None, now
        return False

    def xong_pha(self):
        """Kết thúc pha hiện tại (tự tiếp nếu đang dừng). → True khi đã xong mọi pha."""
        if self.pha is None:
            raise RuntimeError("chưa bắt đầu")
        if self.dung_tu is not None:
            self.doi_tam_dung()
        now = self.clock()
        self.giay[self.pha] += now - self.t0
        self.t0, self.k = now, self.k + 1
        if self.pha is None:
            self.ket_thuc_utc = self.utc()
            return True
        return False

    def ket_qua(self):
        return {"bat_dau_utc": self.bat_dau_utc, "ket_thuc_utc": self.ket_thuc_utc,
                "giay": {p: round(v, 1) for p, v in self.giay.items()}, "giay_tong": round(sum(self.giay.values()), 1),
                "phut_tong": round(sum(self.giay.values()) / 60, 2),
                "tam_dung": self.tam_dung, "so_lan_tam_dung": len(self.tam_dung),
                "giay_tam_dung": round(sum(x["giay"] for x in self.tam_dung), 1)}


def nap_danh_sach(tap, thu_muc=OUT):
    """Danh sách tập `tap` từ tệp khoá; sha lệch → SystemExit."""
    f = thu_muc / "e2_e3_danh_sach.json"
    sha_khoa = (thu_muc / "e2_e3_danh_sach.sha256").read_text(encoding="utf-8").split()[0]
    if hashlib.sha256(f.read_bytes()).hexdigest() != sha_khoa:
        raise SystemExit("DỪNG: e2_e3_danh_sach.json lệch sha khoá")
    return json.loads(f.read_text(encoding="utf-8"))[tap], sha_khoa


def da_ghi(tep):
    if not tep.exists():
        return set()
    return {json.loads(x)["ma"] for x in tep.read_text(encoding="utf-8").splitlines() if x.strip()}


def _so(hoi, nhap, cho_trong=False, mien=None):
    while True:
        s = nhap(hoi).strip()
        if cho_trong and s == "":
            return None
        if s.isdigit() and (mien is None or int(s) in mien):
            return int(s)
        print("  nhập số" + (f" trong {sorted(mien)}" if mien else ""))


def chay(ds, tap, tep, sha_khoa, nguoi, nhap=input, dong_ho=DongHo):
    """Vòng bấm giờ. → số ảnh đã ghi lượt này. `nhap` / `dong_ho` thay được khi test."""
    xong = da_ghi(tep)
    con = [a for a in ds if a["ma"] not in xong]
    print(f"{tap.upper()}: {len(ds)} ảnh · đã ghi {len(xong)} · còn {len(con)} → {tep}")
    ghi = 0
    for i, a in enumerate(con):
        print(f"\n[{i + 1}/{len(con)}] {a['ma']} · {a['run']} · {a['path']}")
        if nhap("  Mở ảnh trong CVAT. Enter = BẮT ĐẦU (q = thoát): ").strip().lower() == "q":
            break
        dh = dong_ho()
        dh.bat_dau()
        bo = thoat = False
        ly_do = None
        while dh.pha is not None:
            s = nhap(f"  [{dh.pha.upper()}{' — TẠM DỪNG' if dh.dung_tu is not None else ''}] Enter = xong pha · p · b · q: ").strip().lower()
            if s == "p":
                print("  tạm dừng" if dh.doi_tam_dung() else "  tiếp")
            elif s == "b":
                bo, ly_do = True, nhap("  Lý do bỏ: ").strip()
                dh.xong_pha()
                while dh.pha is not None:
                    dh.xong_pha()
            elif s == "q":
                thoat = True
                break
            elif s == "":
                dh.xong_pha()
        if thoat:
            print("  thoát — ảnh này chưa ghi")
            break
        rec = {"ma": a["ma"], "tap": tap, "path": a["path"], "sha256": a["sha256"], "run": a["run"], "cum": a["cum"],
               "nguoi": nguoi, "danh_sach_sha256": sha_khoa, **dh.ket_qua(), "bo": bo, "ly_do_bo": ly_do}
        if not bo:
            rec["so_box"] = _so("  Số box cuối: ", nhap)
            rec["so_thao_tac"] = _so("  Số thao tác (Enter = bỏ qua): ", nhap, cho_trong=True)
            rec["do_kho"] = _so("  Độ khó 1–3: ", nhap, mien={1, 2, 3})
        rec["ghi_chu"] = nhap("  Ghi chú (Enter = trống): ").strip()
        tep.parent.mkdir(parents=True, exist_ok=True)
        with tep.open("a", encoding="utf-8") as fh:
            fh.write(json.dumps(rec, ensure_ascii=False) + "\n")
        ghi += 1
        print(f"  ghi: box {rec['giay']['box']} s · mask {rec['giay']['mask']} s · tạm dừng {rec['giay_tam_dung']} s")
    return ghi


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tap", required=True, choices=["e2", "e3"])
    ap.add_argument("--dao", action="store_true", help="đảo thứ tự ảnh (phiên xen kẽ, F25)")
    ap.add_argument("--nguoi", default="Andy")
    a = ap.parse_args()
    ds, sha = nap_danh_sach(a.tap)
    chay(ds[::-1] if a.dao else ds, a.tap, OUT / f"gio_{a.tap}.jsonl", sha, a.nguoi)


if __name__ == "__main__":
    main()
