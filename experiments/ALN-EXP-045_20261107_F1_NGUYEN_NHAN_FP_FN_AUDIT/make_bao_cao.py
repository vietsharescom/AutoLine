"""ALN-EXP-045 — hình cho báo cáo thử nghiệm Word (sau DONE v1.0). CHỈ đọc ket_qua.json (run cuối) — không chấm số mới,
không đọc ảnh / nhãn thước. Mỗi hình chứng minh 1 nhận định ở BAO_CAO_THU_NGHIEM.md.

    python experiments/ALN-EXP-045_20261107_F1_NGUYEN_NHAN_FP_FN_AUDIT/make_bao_cao.py
"""
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

HERE = Path(__file__).resolve().parent
FIGS = HERE / "figs"
INK, INK2, MUTED, GRID = "#0b0b0b", "#52514e", "#b9b7b0", "#e4e3df"
BLUE, ORANGE, AQUA, YELLOW, VIOLET = "#2a78d6", "#eb6834", "#1baf7a", "#eda100", "#6250d6"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "axes.edgecolor": MUTED, "axes.labelcolor": INK2,
                     "xtick.color": INK2, "ytick.color": INK2, "axes.titlesize": 10, "axes.titleweight": "bold", "axes.titlecolor": INK})


def _truc(ax, truc="x"):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.grid(axis=truc, color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)


def _luu(fig, ten):
    fig.tight_layout()
    fig.savefig(FIGS / ten, dpi=160, facecolor="white")
    plt.close(fig)
    print("hình:", ten)


def _barh(ax, nhan, so, mau, n, nhan_so=True):
    y = range(len(nhan))
    ax.barh(list(y), so, color=mau, height=0.62, edgecolor="white", linewidth=2)
    for i, v in enumerate(so):
        if nhan_so:
            ax.text(v + max(so) * 0.015, i, f"{v}  ({v / n:.0%})", va="center", fontsize=8.5, color=INK)
    ax.set_yticks(list(y), nhan)
    ax.invert_yaxis()
    ax.set_xlim(0, max(so) * 1.28)
    _truc(ax)


def h1_ba_khoi(k):
    """Nhận định 1: box máy bị 'xoá' không phải đều là FP — chỉ 41 % rác thật."""
    b = k["ba_khoi"]
    nhan = ["Rác thật (không có vết)", "Vết thật — người CHƯA vẽ", "Bất định", "Vết thật — box lệch / trùng\n/ phủ nhiều vết (hình học)", "Vết đúng (chấm sai)"]
    so = [b["rac_that"], b["thuoc_thieu"], b["bat_dinh"], b["hinh_hoc"], b["vet_dung"]]
    mau = [ORANGE, BLUE, MUTED, BLUE, BLUE]
    fig, ax = plt.subplots(figsize=(7.6, 3.0))
    _barh(ax, nhan, so, mau, b["n"])
    ax.set_xlabel(f"số box máy bị tính 'xoá' (n = {b['n']}, nhóm A + B + C)")
    ax.set_title("Box máy bị 'xoá' thật ra là gì (xanh = có vết thật)", loc="left")
    _luu(fig, "bc1_ba_khoi.png")


def h2_thuoc_thieu(k):
    """Nhận định 2: thước thiếu vết → T3 kích hoạt (nguồn A 30 % ≥ 25 %)."""
    t = k["T3"]
    ten = {"A": "A — pilot (box máy\nkhông khớp nhãn)", "B": "B — box người\nđã xoá ở L01", "C": "C — box máy\n'xoá' trên Q4"}
    nhan, tl, ns = [], [], []
    for g in ("A", "B", "C"):
        d = t["theo_nhom"][g]
        nhan.append(ten[g]); tl.append(d["dem"] / d["n"]); ns.append(f"{d['dem']} / {d['n']}")
    g = t["gop"]
    nhan.append("Gộp A + B + C"); tl.append(g["dem"] / g["n"]); ns.append(f"{g['dem']} / {g['n']}")
    fig, ax = plt.subplots(figsize=(7.6, 3.1))
    x = range(len(nhan))
    mau = [BLUE if v >= 0.25 else MUTED for v in tl[:3]] + [INK2]
    ax.bar(list(x), tl, color=mau, width=0.58, edgecolor="white", linewidth=2)
    lo, hi = t["ktc_gop"]
    ax.errorbar([3], [tl[3]], yerr=[[tl[3] - lo], [hi - tl[3]]], fmt="none", ecolor=INK, capsize=5, linewidth=1.2)
    for i, (v, s) in enumerate(zip(tl, ns)):
        ax.text(i, (hi + 0.012) if i == 3 else (v + 0.012), f"{v:.0%}\n({s})", ha="center", fontsize=8.5, color=INK)
    ax.axhline(0.25, color=ORANGE, linewidth=1.4, linestyle="--")
    ax.text(1.5, 0.255, "ngưỡng T3 = 25 %", color=INK2, fontsize=8, ha="center", va="bottom")
    ax.set_xlim(-0.5, 3.9)
    ax.set_xticks(list(x), nhan)
    ax.set_ylim(0, 0.45)
    ax.yaxis.set_major_formatter(matplotlib.ticker.PercentFormatter(1.0, decimals=0))
    ax.set_ylabel("tỉ lệ 'vết thật người chưa vẽ'")
    ax.set_title("Tỉ lệ vết thật người chưa vẽ, theo nguồn", loc="left")
    _truc(ax, "y")
    _luu(fig, "bc2_thuoc_thieu_theo_nguon.png")


def h3_pareto(k):
    """Nhận định 3: rác thật lớn nhất = N01 bụi / bẩn / mốc."""
    p = k["pareto"]["box"]
    ten = {"N01": "N01 bụi / bẩn / mốc đen", "N10": "N10 khác", "N04": "N04 kết cấu bề mặt", "N02": "N02 bóng / phản sáng",
           "N03": "N03 khe sợi", "chua_ma": "chưa ghi mã", "N05": "N05 bu-lông / kẹp", "N09": "ngoài dải cáp"}
    ds = sorted(p.items(), key=lambda x: -x[1])
    n = sum(p.values())
    fig, ax = plt.subplots(figsize=(7.6, 2.9))
    _barh(ax, [ten.get(a, a) for a, _ in ds], [b for _, b in ds], [ORANGE if a == "N01" else MUTED for a, _ in ds], n)
    ax.axvline(0.40 * n, color=INK2, linewidth=1.1, linestyle="--")
    ax.text(0.40 * n + 0.2, len(ds) - 0.6, "40 % (luật ưu tiên T4)", color=INK2, fontsize=8)
    ax.set_xlabel(f"số box rác thật (n = {n}; N05 bu-lông / kẹp = 0 vì đã lọc dải cáp)")
    ax.set_title("Nguyên nhân box rác thật", loc="left")
    _luu(fig, "bc3_pareto_rac.png")


def h4_fn(k):
    """Nhận định 4: FN chủ yếu do định vị / thước rộng, không phải máy mù."""
    f = k["FN"]["nhan"]
    th = k["the_ghi_chu"]["theo_loai"]["nguoi"]
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(9.2, 2.9), gridspec_kw={"width_ratios": [1.1, 1]})
    nh = [("may_lech", "máy có box gần nhưng\nkhông khớp @ IoU 0,3"), ("vet_mo", "vết mờ — máy không thấy"),
          ("khong_phai_vet", "không phải vết (thước thừa)"), ("bat_dinh", "bất định")]
    so = [f.get(a, 0) for a, _ in nh]
    _barh(a1, [b for _, b in nh], so, [BLUE, ORANGE, MUTED, MUTED], k["FN"]["n"])
    a1.set_xlabel(f"số vết người vẽ máy bỏ sót (n = {k['FN']['n']})")
    a1.set_title("FN: 68 % là lệch định vị", loc="left")
    ten = [("gt_rong", "thước vẽ rộng"), ("vung_day_dac", "vùng dày đặc"), ("gop_xien", "vết xiên không gộp"),
           ("vet_doc_bien", "vết dọc biên"), ("mix_chong", "nhiều loại chồng"), ("khe_bui", "khe bụi")]
    so2 = [th.get(a, 0) for a, _ in ten]
    a2.barh(range(len(ten)), so2, color=[BLUE if i < 3 else MUTED for i in range(len(ten))], height=0.62, edgecolor="white", linewidth=2)
    for i, v in enumerate(so2):
        a2.text(v + 0.15, i, str(v), va="center", fontsize=8.5, color=INK)
    a2.set_yticks(range(len(ten)), [b for _, b in ten])
    a2.invert_yaxis()
    a2.set_xlim(0, max(so2) * 1.25)
    _truc(a2)
    a2.set_xlabel("số ô FN có thẻ (1 ô có thể nhiều thẻ)")
    a2.set_title("Ghi chú Andy trên ô FN", loc="left")
    _luu(fig, "bc4_fn_nguyen_nhan.png")


def h5_doi_chung(k):
    """Nhận định 5: trang gán tin được — đối chứng dương / âm đúng chiều."""
    t = k["theo_nhom"]
    nhom = [("F+", "F+ đối chứng dương\n(box máy đã khớp)"), ("F-", "F− đối chứng âm\n(vùng trống)"), ("A", "A pilot"), ("B", "B L01 người xoá"),
            ("C", "C Q4 'xoá'"), ("E", "E FN (box người)"), ("G", "G vùng ngẫu nhiên")]
    lop = [("co_vet", "có vết", BLUE), ("bat_dinh", "bất định", MUTED), ("khong_vet", "không vết", ORANGE)]
    fig, ax = plt.subplots(figsize=(7.8, 3.3))
    for i, (g, _) in enumerate(nhom):
        d = t[g]; n = sum(d.values()); x0 = 0
        for key, _, m in lop:
            v = d.get(key, 0) / n
            if v:
                ax.barh(i, v, left=x0, color=m, height=0.62, edgecolor="white", linewidth=2)
                if v >= 0.12:
                    ax.text(x0 + v / 2, i, f"{d[key]}", ha="center", va="center", fontsize=8, color="white")
            x0 += v
        ax.text(1.01, i, f"n = {n}", va="center", fontsize=8, color=INK2)
    ax.set_yticks(range(len(nhom)), [b for _, b in nhom])
    ax.invert_yaxis()
    ax.set_xlim(0, 1.1)
    ax.xaxis.set_major_formatter(matplotlib.ticker.PercentFormatter(1.0, decimals=0))
    ax.legend(handles=[plt.Rectangle((0, 0), 1, 1, color=m) for _, _, m in lop], labels=[b for _, b, _ in lop],
              loc="upper center", bbox_to_anchor=(0.5, -0.1), ncol=3, frameon=False, fontsize=8.5)
    ax.set_title("Tầng 1 'có vết thật không' theo nhóm", loc="left")
    _truc(ax)
    _luu(fig, "bc5_doi_chung_theo_nhom.png")


def h6_the(k):
    """Nhận định 6: box máy 'sai' phần lớn vì định nghĩa / ngưỡng chưa có."""
    th = k["the_ghi_chu"]["theo_loai"]["may"]
    ten = [("nho_duoi_nguong", "vết nhỏ dưới ngưỡng nhìn"), ("mold", "chấm mốc đen"), ("abrasion_nhe", "mòn sáng nhẹ"),
           ("gt_rong", "thước vẽ rộng"), ("den_chua_dinh_nghia", "vết đen chưa định nghĩa"), ("vet_doc_bien", "vết dọc biên"),
           ("cap_oxy_hoa", "cáp oxy hoá / rỗ"), ("vung_day_dac", "vùng dày đặc")]
    so = [th.get(a, 0) for a, _ in ten]
    dn = {"nho_duoi_nguong", "mold", "abrasion_nhe", "den_chua_dinh_nghia", "vet_doc_bien", "cap_oxy_hoa"}
    fig, ax = plt.subplots(figsize=(7.6, 3.0))
    ax.barh(range(len(ten)), so, color=[VIOLET if a in dn else MUTED for a, _ in ten], height=0.62, edgecolor="white", linewidth=2)
    for i, v in enumerate(so):
        ax.text(v + 0.2, i, str(v), va="center", fontsize=8.5, color=INK)
    ax.set_yticks(range(len(ten)), [b for _, b in ten])
    ax.invert_yaxis()
    ax.set_xlim(0, max(so) * 1.2)
    _truc(ax)
    ax.set_xlabel("số ô box máy có ghi chú (một ô có thể nhiều thẻ)")
    ax.set_title("Ghi chú Andy trên box máy (tím = cần định nghĩa / ngưỡng)", loc="left")
    _luu(fig, "bc6_the_ghi_chu_may.png")


def h7_truoc_sau(k):
    """Minh bạch: số trước / sau sửa tầng 1 theo ghi chú."""
    tr, sa = k["truoc_sua_ghi_chu"]["ba_khoi"], k["ba_khoi"]
    ten = [("rac_that", "rác thật"), ("thuoc_thieu", "thước thiếu"), ("bat_dinh", "bất định"), ("hinh_hoc", "hình học"), ("vet_dung", "vết đúng")]
    fig, ax = plt.subplots(figsize=(7.6, 2.8))
    y = range(len(ten))
    ax.barh([i - 0.19 for i in y], [tr.get(a, 0) for a, _ in ten], height=0.36, color=MUTED, edgecolor="white", linewidth=2, label="trước sửa (tầng 1 lượt 1)")
    ax.barh([i + 0.19 for i in y], [sa.get(a, 0) for a, _ in ten], height=0.36, color=BLUE, edgecolor="white", linewidth=2, label="sau sửa theo ghi chú (hiện hành)")
    for i, (a, _) in enumerate(ten):
        ax.text(tr.get(a, 0) + 0.4, i - 0.19, str(tr.get(a, 0)), va="center", fontsize=8, color=INK2)
        ax.text(sa.get(a, 0) + 0.4, i + 0.19, str(sa.get(a, 0)), va="center", fontsize=8, color=INK)
    ax.set_yticks(list(y), [b for _, b in ten])
    ax.invert_yaxis()
    ax.set_xlim(0, 42)
    _truc(ax)
    ax.legend(frameon=False, fontsize=8, loc="lower right")
    ax.set_xlabel(f"số box (n = 85) · trước sửa còn {tr.get('thieu_tang2', 0)} box thiếu tầng 2")
    ax.set_title(f"Trước / sau sửa tầng 1 theo ghi chú ({k['sua_ghi_chu']['n']} / 147 ô)", loc="left")
    _luu(fig, "bc7_truoc_sau_sua_ghi_chu.png")


def main():
    k = json.loads((HERE / "ket_qua.json").read_text(encoding="utf-8"))
    for f in (h1_ba_khoi, h2_thuoc_thieu, h3_pareto, h4_fn, h5_doi_chung, h6_the, h7_truoc_sau):
        f(k)


if __name__ == "__main__":
    main()
