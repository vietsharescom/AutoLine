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


if __name__ == "__main__":
    so_test(); dot_f28(); hydro_nen(); nhan_nguon(); so_cai_tre(); thieu_truoc_sau()
    print("ok")
