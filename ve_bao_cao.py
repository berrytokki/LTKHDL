"""Script xuất toàn bộ 15 biểu đồ (Hình 5.1 -> 5.15) giống 100% báo cáo Word."""
import os
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from xu_ly.phan_tich import tong_hop_don, tinh_rfm, ho_so_khach
from xu_ly import ve_bieu_do as v

# Cấu hình phông chữ & màu chuẩn của báo cáo Word
plt.rcParams["font.sans-serif"] = ["DejaVu Sans", "Arial"]
plt.rcParams["axes.unicode_minus"] = False
plt.rcParams["text.color"] = "#432F2E"
plt.rcParams["axes.labelcolor"] = "#432F2E"
plt.rcParams["xtick.color"] = "#432F2E"
plt.rcParams["ytick.color"] = "#432F2E"

MAU = ["#432F2E", "#7A99B1", "#E8C566", "#C4DAE8"]
CMAP_BIGC = LinearSegmentedColormap.from_list("bigc", ["#FFFFFF", "#FEEFB8", "#C4DAE8", "#432F2E"])

THU_MUC = "anh_bao_cao"
os.makedirs(THU_MUC, exist_ok=True)

d = pd.read_csv("du_lieu/sach/bigc_sach.csv", parse_dates=["thoi_gian_mua"])
don = tong_hop_don(d)
kh = ho_so_khach(d)
rfm = tinh_rfm(d)

def _khung(ax, tieu_de, nhan_x="", nhan_y="", xoay_x=0):
    ax.set_title(tieu_de, fontsize=13, fontweight="bold", pad=12, color="#432F2E")
    ax.set_xlabel(nhan_x, fontsize=10, labelpad=6)
    ax.set_ylabel(nhan_y, fontsize=10, labelpad=6)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color("#432F2E")
    ax.spines["bottom"].set_color("#432F2E")
    if xoay_x > 0:
        plt.setp(ax.get_xticklabels(), rotation=xoay_x, ha="right")

def _luu(ten):
    plt.tight_layout()
    plt.savefig(os.path.join(THU_MUC, ten), dpi=300, facecolor="#FFFFFF")
    plt.close()

# 1. Hình 5.1: Phân bố số lần mua của khách hàng
fig, ax = plt.subplots(figsize=(8, 4))
ax.hist(kh["so_lan_mua"], bins=range(1, 18), align="left", color="#7A99B1", edgecolor="#FFFFFF", linewidth=1.2)
ax.set_xticks(range(1, 17))
_khung(ax, "Phân bố số lần mua của khách hàng", "Số lần mua", "Số khách")
_luu("hinh_5_1.png")

# 2. Hình 5.2: Tần suất mua trung bình theo nghề nghiệp
ts = kh.groupby("nghe")["so_lan_mua"].mean().sort_values(ascending=False)
fig, ax = plt.subplots(figsize=(8, 4.2))
bars = ax.bar(ts.index, ts.values, color=(MAU * 2)[:len(ts)], width=0.62)
ax.bar_label(bars, fmt="%.2f", padding=3, fontsize=9)
_khung(ax, "Tần suất mua trung bình theo nghề nghiệp", "", "Số đơn / khách", xoay_x=20)
_luu("hinh_5_2.png")

# 3. Hình 5.3: Phân bố giá trị đơn hàng
fig, ax = plt.subplots(figsize=(8, 4))
ax.hist(don["thanh_tien"] / 1e3, bins=30, color="#C4DAE8", edgecolor="#432F2E", linewidth=0.9)
_khung(ax, "Phân bố giá trị đơn hàng", "Giá trị đơn (nghìn đồng)", "Số đơn")
_luu("hinh_5_3.png")

# 4. Hình 5.4: Số đơn theo thứ và giờ
bg = don.assign(thu=don["thoi_gian_mua"].dt.dayofweek, gio=don["thoi_gian_mua"].dt.hour)
mt = bg.pivot_table(index="thu", columns="gio", values="ma_don", aggfunc="count", fill_value=0)
fig, ax = plt.subplots(figsize=(8.5, 4.2))
im = ax.imshow(mt.values, cmap=CMAP_BIGC, aspect="auto")
ax.set_xticks(range(len(mt.columns))); ax.set_xticklabels(mt.columns)
ax.set_yticks(range(7)); ax.set_yticklabels(["T2", "T3", "T4", "T5", "T6", "T7", "CN"])
plt.colorbar(im, ax=ax, label="Số đơn")
_khung(ax, "Số đơn theo thứ và giờ", "Giờ", "Thứ")
_luu("hinh_5_4.png")

# 5. Hình 5.5: Doanh thu theo tháng
dt_thang = d.groupby(d["thoi_gian_mua"].dt.month)["thanh_tien"].sum() / 1e6
nhan_t = [f"T{m}" for m in dt_thang.index]
fig, ax = plt.subplots(figsize=(8, 4))
ax.plot(nhan_t, dt_thang.values, color="#432F2E", linewidth=2.5, marker="o", markersize=7,
        markerfacecolor="#C4DAE8", markeredgecolor="#432F2E", markeredgewidth=1.5)
for x, y in zip(nhan_t, dt_thang.values):
    ax.annotate(f"{y:.1f}", (x, y), textcoords="offset points", xytext=(0, 8), ha="center", fontsize=8.5)
ax.set_ylim(75, 117)
_khung(ax, "Doanh thu theo tháng (năm 2026)", "", "Triệu đồng")
_luu("hinh_5_5.png")

# 6. Hình 5.6: Giá trị đơn hàng theo nghề nghiệp (xuất từ Plotly giống hệt báo cáo)
v.ve_don_theo_nghe(d).write_image(os.path.join(THU_MUC, "hinh_5_6.png"), width=1100, height=450, scale=2)

# 7 & 8. Hình 5.7 & 5.8: Đơn trung bình theo giới tính & độ tuổi
ct = d.groupby("ma_don", as_index=False).agg(gioi_tinh=("gioi_tinh", "first"), tuoi=("tuoi", "first"), tien=("thanh_tien", "sum"))
ct["do_tuoi"] = pd.cut(ct["tuoi"], [15, 24, 34, 44, 54, 80], labels=["16-24", "25-34", "35-44", "45-54", "55-80"])
for cot, ten_f, td in [("gioi_tinh", "hinh_5_7.png", "Đơn trung bình theo giới tính"),
                       ("do_tuoi", "hinh_5_8.png", "Đơn trung bình theo độ tuổi")]:
    tb = ct.groupby(cot, observed=False)["tien"].mean() / 1e3
    fig, ax = plt.subplots(figsize=(6.5, 4))
    bars = ax.bar(tb.index.astype(str), tb.values, color=(MAU * 2)[:len(tb)], width=0.55)
    ax.bar_label(bars, fmt="%.0f", padding=3, fontsize=9)
    _khung(ax, td, "", "Nghìn đồng")
    _luu(ten_f)

# 9, 10, 11. Hình 5.9, 5.10, 5.11: Doanh thu theo danh mục, sản phẩm, chi nhánh
for cot, ten_f, td, chieu_sx, xoay in [
    ("danh_muc", "hinh_5_9.png", "Doanh thu theo danh mục", False, 0),
    ("ten_san_pham", "hinh_5_10.png", "Doanh thu theo sản phẩm", False, 25),
    ("chi_nhanh", "hinh_5_11.png", "Doanh thu theo chi nhánh", True, 0),
]:
    dt = (d.groupby(cot)["thanh_tien"].sum() / 1e6).sort_values(ascending=chieu_sx)
    fig, ax = plt.subplots(figsize=(8, 4.2))
    bars = ax.bar(dt.index, dt.values, color=(MAU * 3)[:len(dt)], width=0.58)
    ax.bar_label(bars, fmt="%.1f", padding=3, fontsize=9)
    _khung(ax, td, "", "Triệu đồng", xoay_x=xoay)
    _luu(ten_f)

# 12. Hình 5.12: Phương thức thanh toán (xuất từ Plotly giống hệt báo cáo)
v.ve_thanh_toan(d).write_image(os.path.join(THU_MUC, "hinh_5_12.png"), width=1000, height=450, scale=2)

# 13. Hình 5.13: Ma trận tương quan
corr = kh[["tuoi", "so_lan_mua", "tong_chi", "don_trung_binh"]].corr()
nhan_c = ["Tuổi", "Số lần mua", "Tổng chi", "Đơn TB"]
fig, ax = plt.subplots(figsize=(6, 5))
im = ax.imshow(corr.values, cmap=CMAP_BIGC, vmin=0, vmax=1)
ax.set_xticks(range(4)); ax.set_xticklabels(nhan_c)
ax.set_yticks(range(4)); ax.set_yticklabels(nhan_c)
for i in range(4):
    for j in range(4):
        val = corr.values[i, j]
        ax.text(j, i, f"{val:.2f}", ha="center", va="center", color="#FFFFFF" if val > 0.7 else "#432F2E", fontsize=10)
plt.colorbar(im, ax=ax)
_khung(ax, "Ma trận tương quan")
_luu("hinh_5_13.png")

# 14. Hình 5.14: Số khách hàng theo nhóm RFM
dem_rfm = rfm["nhom"].value_counts()
fig, ax = plt.subplots(figsize=(7.5, 4))
bars = ax.bar(dem_rfm.index, dem_rfm.values, color=(MAU * 2)[:len(dem_rfm)], width=0.55)
ax.bar_label(bars, fmt="%d", padding=3, fontsize=9)
_khung(ax, "Số khách hàng theo nhóm RFM", "", "Số khách")
_luu("hinh_5_14.png")

# 15. Hình 5.15: Tần suất mua và tổng chi tiêu
fig, ax = plt.subplots(figsize=(8, 4.5))
mau_rfm = {"Mới / mua lại": "#C4DAE8", "Sắp rời bỏ": "#B39B5E", "Thông thường": "#D8E6F0", "VIP": "#432F2E", "Ít gắn bó": "#E07A5F"}
for ten_nhom, df_n in rfm.groupby("nhom"):
    ax.scatter(df_n["F"], df_n["M"] / 1e6, label=ten_nhom, color=mau_rfm.get(ten_nhom, "#7A99B1"), edgecolors="#432F2E", s=45, alpha=0.9)
ax.legend(frameon=True, facecolor="#FFFFFF", loc="upper left")
_khung(ax, "Tần suất mua và tổng chi tiêu", "Số lần mua (F)", "Tổng chi, triệu đồng (M)")
_luu("hinh_5_15.png")

print("Đã xuất đủ 15 hình (hinh_5_1.png -> hinh_5_15.png) vào thư mục anh_bao_cao/!")
