"""Hinh so cai ghi bu phien 7, 8, 9 (2026-10-31 → 2026-11-01). So lieu that, nguon ghi o tung ham.
Chay trong thu muc `Main reports`: python scripts/so_cai_s9_figs.py"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parents[1]
ROOT = HERE.parents[3]
plt.rcParams.update({"font.size": 11, "axes.spines.top": False, "axes.spines.right": False})


def out(ma):
    d = HERE / "figs" / ma
    d.mkdir(parents=True, exist_ok=True)
    return d


def so_test():
    """So test xanh cuoi moi phien (V0: SC-20261030-07 = 341 · start phien 9 = 590 · cuoi phien 9 = 634)."""
    ten, n = ["phiên 6\n30/10", "phiên 7–8\n31/10 – 01/11", "phiên 9\n01/11"], [341, 590, 634]
    fig, ax = plt.subplots(figsize=(7, 3.6))
    b = ax.bar(ten, n, color=["#9aa5b1", "#4a7fb5", "#2f9e6e"])
    ax.bar_label(b, padding=3)
    ax.set_ylabel("số test xanh")
    ax.set_title("Số test tự động tăng theo phiên (V0)")
    fig.tight_layout()
    fig.savefig(out("SC-20261031-01_LUU_DO_JAMES_BO_LOP") / "so_test_theo_phien.png", dpi=130)


def dot_f28():
    """Thu tu dot CONS-028 F28 (V1, doc nguyen van dong F28)."""
    dot = [("Đợt 0", "chuẩn hoá ảnh Hydro → model nền 5-fold ∥ N1 gọi tên ∥ mốc vẽ tay ~10 ảnh"),
           ("Đợt 1", "N2 GPT tìm vùng + N8 ∥ EXP-015 dải cáp → khoá pipeline v0"),
           ("Đợt 2", "chạy model nền + GPT trên lô sửa đầu LineVue → cổng tạm F26"),
           ("Đợt 3", "B0–B4 độc lập trên _09 → chọn cấu hình → nghiệm thu → bật chính thức"),
           ("Bàn giao", "_14 mở một lần")]
    fig, ax = plt.subplots(figsize=(10, 3.4))
    for i, (d, s) in enumerate(dot):
        ax.barh(len(dot) - i, 1, left=i, color=["#2f9e6e", "#4a7fb5", "#e08a2c", "#b5524a", "#7d6bb3"][i])
        ax.text(i + 0.05, len(dot) - i, d, va="center", color="white", fontweight="bold")
        ax.text(i + 1.08, len(dot) - i, s, va="center", fontsize=9.5)
    ax.set_xlim(0, 11)
    ax.axis("off")
    ax.set_title("Kế hoạch FINAL ALN-CONS-028 (QĐ 59) — thứ tự F28", loc="left")
    fig.tight_layout()
    fig.savefig(out("SC-20261101-01_CONS028_FINAL") / "thu_tu_f28.png", dpi=130)


def hydro_nen():
    """ALN-036 chay toan Hydro (V0: so_do.jsonl trong data/derived)."""
    rows = [json.loads(l) for l in (ROOT / "data/derived/cableinspect_ad_nen_v1_xam128/so_do.jsonl").read_text(encoding="utf-8").splitlines()]
    fig, ax = plt.subplots(1, 2, figsize=(10, 3.6))
    ax[0].hist([r["rong_tv"] for r in rows], bins=40, color="#4a7fb5")
    ax[0].set_xlabel("bề rộng cáp trung vị (px)")
    ax[0].set_ylabel("số ảnh")
    ax[0].set_title(f"{len(rows)} ảnh · {sum(r['status'] == 'PASS' for r in rows)} PASS")
    ax[1].hist([r["rong_lech"] for r in rows], bins=40, color="#e08a2c")
    ax[1].set_xlabel("độ lệch bề rộng p95 − p5 (px)")
    ax[1].set_title("đuôi phải → mẫu audit T6")
    fig.suptitle("ALN-036: chuẩn hoá toàn bộ ảnh Hydro (V0)")
    fig.tight_layout()
    fig.savefig(out("SC-20261101-02_CHUAN_HOA_TOAN_HYDRO") / "so_do_toan_hydro.png", dpi=130)


def nhan_nguon():
    """5 nhan nguon + ai lam gi (QD 63, ALN-REF-014 §2) — hinh minh hoa quy trinh."""
    nhan = [("HYDRO_SOURCE", "nguyên văn S1 / tên, mức Hydro", "#2f9e6e"),
            ("HYDRO_DATA", "đo trên 3.864 box chuyên gia", "#4a7fb5"),
            ("AUTOLINE_OPERATIONAL", "Andy quyết, qua bài kiểm mù", "#e08a2c"),
            ("HYPOTHESIS", "giả thuyết máy — chỉ thí nghiệm (N1)", "#9aa5b1"),
            ("UNRESOLVED", "chưa căn cứ → uncertain", "#b5524a")]
    fig, ax = plt.subplots(figsize=(9.5, 3.4))
    for i, (n, s, c) in enumerate(nhan):
        y = len(nhan) - i
        ax.barh(y, 3.2, color=c)
        ax.text(0.1, y, n, va="center", color="white", fontweight="bold", fontsize=10)
        ax.text(3.35, y, s, va="center", fontsize=10)
    ax.set_xlim(0, 9)
    ax.axis("off")
    ax.set_title("Chuẩn lớp có bằng chứng — 5 nhãn nguồn (QĐ 63): Andy quyết luật · nhãn chuyên gia Hydro kiểm · Claude đo / dựng / chấm", loc="left", fontsize=10)
    fig.tight_layout()
    fig.savefig(out("SC-20261101-03_BUOC2_FID_CHUAN_LOP") / "nam_nhan_nguon.png", dpi=130)


def so_cai_tre():
    """So muc so cai theo ngay truoc khi ghi bu (V0: dem SC-… trong SO_CAI_AUTOLINE.md luc 01/11 truoc ghi bu)."""
    ngay, n = ["28/10", "29/10", "30/10", "31/10", "01/11"], [1, 5, 8, 0, 0]
    fig, ax = plt.subplots(figsize=(7, 3.4))
    b = ax.bar(ngay, n, color=["#4a7fb5"] * 3 + ["#b5524a"] * 2)
    ax.bar_label(b, padding=3)
    ax.set_ylabel("số mục sổ cái")
    ax.set_title("Sổ cái bị bỏ trống 31/10 – 01/11 (CA-018) — trước khi ghi bù")
    fig.tight_layout()
    fig.savefig(out("SC-20261101-04_SAI_SOT_CA017_CA018") / "so_muc_theo_ngay.png", dpi=130)


def thieu_truoc_sau():
    """V0: check_docs.so_cai_thieu() tren so o commit c115dca (doi chieu nguon hien tai) = 13 QĐ (53–56, 58–66) · 3 CA (016–018) · 3 FID (007 v1.4, 013 v1.1, 014 v1.2); so hien tai = 0."""
    loai, truoc = ["QĐ", "CA", "FID duyệt"], [13, 3, 3]
    fig, ax = plt.subplots(figsize=(7, 3.6))
    x = range(len(loai))
    b1 = ax.bar([i - 0.2 for i in x], truoc, 0.4, label="sổ ở commit c115dca", color="#b5524a")
    b2 = ax.bar([i + 0.2 for i in x], [0, 0, 0], 0.4, label="sổ hiện tại (máy chặn)", color="#2f9e6e")
    ax.bar_label(b1, padding=3)
    ax.bar_label(b2, padding=3)
    ax.set_xticks(list(x), loai)
    ax.set_ylabel("số sự kiện chính thiếu trong sổ")
    ax.set_title("so_cai_thieu(): 19 → 0 (V0)")
    ax.legend(frameon=False)
    fig.tight_layout()
    fig.savefig(out("SC-20261101-05_SO_CAI_TU_KIEM") / "thieu_truoc_sau.png", dpi=130)


def box_vs_nhom():
    """V0: data/raw/cableinspect_ad/cable_{1,2,3}.json — so box va so nhom vet (cap + anomaly_id) theo lop."""
    box, nhom = {}, {}
    for c in (1, 2, 3):
        d = json.loads((ROOT / f"data/raw/cableinspect_ad/cable_{c}.json").read_text(encoding="utf-8"))
        ten = {x["id"]: x["name"] for x in d["categories"]}
        for a in d["annotations"]:
            k = ten[a["category_id"]]
            box[k] = box.get(k, 0) + 1
            nhom.setdefault(k, set()).add((c, a["attributes"]["anomaly_id"]))
    lop = sorted(box, key=lambda k: -box[k])
    fig, ax = plt.subplots(1, 2, figsize=(11, 3.8))
    b = ax[0].barh(lop[::-1], [box[k] for k in lop[::-1]], color="#9aa5b1")
    ax[0].bar_label(b, padding=3)
    ax[0].set_title(f"box: {sum(box.values())}")
    n = [len(nhom[k]) for k in lop[::-1]]
    b = ax[1].barh(lop[::-1], n, color=["#b5524a" if x < 10 else "#4a7fb5" for x in n])
    ax[1].bar_label(b, padding=3)
    ax[1].axvline(10, color="#b5524a", ls="--", lw=1)
    ax[1].set_title(f"nhóm vết (cặp nhóm, lớp): {sum(len(v) for v in nhom.values())} — đỏ < 10")
    fig.suptitle("Đơn vị độc lập là nhóm vết, không phải box (V0)")
    fig.tight_layout()
    fig.savefig(out("SC-20261101-06_GPT_DUYET_EXP016") / "box_vs_nhom_vet.png", dpi=130)
    return box, {k: len(v) for k, v in nhom.items()}


def duoc_khong_duoc():
    """V1: bang GPT ALN-CONS-031/gpt_20261101_harking.md §4 + sua cua Claude (luat nguoi: mot lan chia) — hinh minh hoa."""
    dong = [("Mô tả phân bố kích thước trên toàn Hydro (ghi là mô tả)", True),
            ("Luật MÁY: đặt từ train fold k → chấm fold k", True),
            ("Luật NGƯỜI: ca khó từ 4 fold → bài kiểm mù fold còn lại (bỏ nhóm Andy đã xem)", True),
            ("Kết quả khám phá → giả thuyết mới → đăng ký bài kiểm mù mới", True),
            ("Xem kết quả fold k rồi sửa luật và chấm lại fold k", False),
            ("Xem cả 5 fold, chọn ngưỡng đẹp nhất, báo CV như đánh giá độc lập", False),
            ("Andy đặt luật 5 lần cho 5 fold sau khi đã xem ảnh mọi fold", False)]
    fig, ax = plt.subplots(figsize=(10, 3.9))
    for i, (s, ok) in enumerate(dong):
        y = len(dong) - i
        ax.barh(y, 0.6, color="#2f9e6e" if ok else "#b5524a")
        ax.text(0.3, y, "ĐƯỢC" if ok else "KHÔNG", ha="center", va="center", color="white", fontweight="bold", fontsize=9)
        ax.text(0.7, y, s, va="center", fontsize=10)
    ax.set_xlim(0, 10)
    ax.axis("off")
    ax.set_title("Chống hậu nghiệm hoá với 5 fold Hydro (GPT §4 + sửa của Claude)", loc="left")
    fig.tight_layout()
    fig.savefig(out("SC-20261101-07_CHONG_HARKING") / "duoc_khong_duoc.png", dpi=130)


def so_lan_nhin():
    """V0: scripts/so_nhin.py dem() — so lan nhin moi fold Hydro (moc truoc EXP-016)."""
    import importlib.util
    spec = importlib.util.spec_from_file_location("so_nhin", ROOT / "scripts/so_nhin.py")
    sn = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(sn)
    d = sn.dem()
    fold = [1, 2, 3, 4, 5]
    fig, ax = plt.subplots(figsize=(7, 3.4))
    b = ax.bar([f"fold {f}" for f in fold], [d.get(f, 0) for f in fold], color="#4a7fb5")
    ax.bar_label(b, padding=3)
    ax.set_ylim(0, max(5, max(d.values(), default=0) + 1))
    ax.set_ylabel("số lần nhìn")
    ax.set_title("Sổ đếm lượt nhìn fold Hydro (QĐ 67) — V0")
    fig.tight_layout()
    fig.savefig(out("SC-20261101-08_SO_NHIN_FOLD") / "so_lan_nhin.png", dpi=130)


def chuoi_truy_vet():
    """V1: chuoi truy vet gia thuyet de nghi o ALN-CONS-032 (GPT P0.4) — hinh minh hoa."""
    buoc = ["Phát hiện\n(EXP-016, EXPLORATORY)", "Giả thuyết\n(mã H-nn, thời điểm)", "Luật vN\n(Andy, khoá lúc …)",
            "Tập kiểm mù\n(khoá TRƯỚC luật)", "Kết quả\nPASS / FAIL /\nINCONCLUSIVE", "Card\n(nhãn nguồn)"]
    fig, ax = plt.subplots(figsize=(11, 2.6))
    for i, s in enumerate(buoc):
        ax.add_patch(plt.Rectangle((i * 1.8, 0), 1.5, 1, color=["#9aa5b1", "#e08a2c", "#e08a2c", "#4a7fb5", "#4a7fb5", "#2f9e6e"][i]))
        ax.text(i * 1.8 + 0.75, 0.5, s, ha="center", va="center", color="white", fontsize=9, fontweight="bold")
        if i < len(buoc) - 1:
            ax.annotate("", xy=(i * 1.8 + 1.78, 0.5), xytext=(i * 1.8 + 1.52, 0.5), arrowprops=dict(arrowstyle="->"))
    ax.set_xlim(-0.1, 10.8)
    ax.set_ylim(-0.1, 1.1)
    ax.axis("off")
    ax.set_title("Mỗi luật phải truy được: phát hiện → giả thuyết → luật → tập kiểm (khoá trước) → kết quả → card", loc="left", fontsize=10)
    fig.tight_layout()
    fig.savefig(out("SC-20261101-09_GPT_KIEM_RPT009") / "chuoi_truy_vet.png", dpi=130)


def tong_ket_phien9():
    """V0: dem tu PROJECT_STATUS / git — phien 9: 9 QĐ (60–68) · 5 lan duyet van ban (FID-014 v1.0, v1.1, v1.2 · FID-007 v1.4 · REF-014 v1.2)
    · 4 tu van (CONS-029…032) · 2 CA (017, 018) · 6 commit (31f792a, a11fa74, c115dca, 746691d, eadaa91, a801f73) · test +64 (590 → 654)."""
    ten = ["QĐ", "duyệt văn bản", "tư vấn GPT", "CA (sai sót)", "commit", "test mới ÷ 10"]
    n = [9, 5, 4, 2, 6, 6.4]
    fig, ax = plt.subplots(figsize=(8, 3.6))
    b = ax.bar(ten, n, color=["#4a7fb5", "#2f9e6e", "#9aa5b1", "#b5524a", "#7d6bb3", "#e08a2c"])
    ax.bar_label(b, labels=["9", "5", "4", "2", "6", "+64"], padding=3)
    ax.set_title("Phiên 9 (01/11, tin #380–#433) — V0")
    fig.tight_layout()
    fig.savefig(out("SC-20261101-11_TONG_KET_PHIEN_9") / "tong_ket.png", dpi=130)


if __name__ == "__main__":
    tong_ket_phien9()
    so_test(); dot_f28(); hydro_nen(); nhan_nguon(); so_cai_tre(); thieu_truoc_sau(); duoc_khong_duoc(); so_lan_nhin(); chuoi_truy_vet()
    print(box_vs_nhom())
    print("ok")
