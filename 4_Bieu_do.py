"""Trực quan hóa."""  # Docstring trang biểu đồ
import streamlit as st  # Giao diện Streamlit
from xu_ly.giao_dien import tieu_de, so_lieu, ve  # Banner, KPI & khung biểu đồ
from xu_ly.phan_tich import tong_hop_don  # Hàm gộp đơn
from xu_ly import ve_bieu_do as v  # Mô-đun vẽ 7 biểu đồ Plotly
from xu_ly.co_so_du_lieu import tai_du_lieu  # Đọc dữ liệu MySQL

tieu_de("Biểu đồ", "Doanh thu, đơn hàng và thói quen mua sắm")  # Banner trang
d = tai_du_lieu()  # Tải dữ liệu
if d.empty:
    st.warning("Chưa có dữ liệu.")
    st.stop()
def nhan_xet(chuoi, ten):  # Sinh nhận xét tự động max/min
    """Câu nhận xét tự tính từ dữ liệu."""
    st.write(f"{ten} cao nhất: **{chuoi.idxmax()}**, thấp nhất: **{chuoi.idxmin()}**.")

don = tong_hop_don(d)  # Gộp đơn
so_lieu([("Tổng doanh thu", f"{d.thanh_tien.sum():,.0f} đ"), ("Số đơn", f"{len(don):,}"),  # KPI tổng quan
         ("Trung vị mỗi đơn", f"{don.thanh_tien.median():,.0f} đ")])
a, b, c = st.tabs(["Doanh thu", "Đơn hàng", "Thói quen mua"])  # 3 tab biểu đồ
with a:
    ve(v.ve_doanh_thu_danh_muc(d)); nhan_xet(d.groupby("danh_muc").thanh_tien.sum(), "Doanh thu danh mục")  # Cột danh mục
    ve(v.ve_doanh_thu_thang(d)); nhan_xet(d.groupby(d.thoi_gian_mua.dt.strftime("tháng %m/%Y")).thanh_tien.sum(), "Tháng doanh thu")  # Đường tháng
with b:
    ve(v.ve_phan_bo_don(d))  # Histogram giá trị đơn
    ve(v.ve_don_theo_nghe(d)); nhan_xet(don.groupby("nghe_nghiep").thanh_tien.median(), "Trung vị đơn theo nghề")  # Boxplot nghề
with c:
    ve(v.ve_gio_mua(d)); nhan_xet(don.thoi_gian_mua.dt.hour.value_counts(), "Giờ đông đơn")  # Heatmap giờ mua
    ve(v.ve_thanh_toan(d)); nhan_xet(d.drop_duplicates("ma_don").phuong_thuc_thanh_toan.value_counts(), "Cách thanh toán")  # Donut thanh toán