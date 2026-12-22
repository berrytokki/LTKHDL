"""Khung app, thanh bên và trang chủ. Chạy: streamlit run app.py"""  # Mô tả vai trò file và lệnh chạy app
import streamlit as st  # Thư viện xây dựng giao diện web Streamlit
from xu_ly.giao_dien import CSS, tieu_de, so_lieu  # Nhập CSS và các hàm UI dùng chung
from xu_ly.co_so_du_lieu import tai_du_lieu  # Nhập hàm đọc dữ liệu bán hàng từ MySQL

st.set_page_config(page_title="Đề tài 5 - Nhóm 8", page_icon="🛒", layout="wide")  # Cấu hình tiêu đề, icon và khung rộng
st.markdown(CSS, unsafe_allow_html=True)  # Tiêm CSS tùy chỉnh vào toàn bộ ứng dụng

def tao_trang(tep, ten, bieu_tuong):  # Hàm tạo đối tượng trang cho st.navigation
    return st.Page(f"pages/{tep}.py", title=ten, icon=f":material/{bieu_tuong}:")  # Trả về trang kèm icon Material

du_lieu = [tao_trang("3_Lam_sach", "Làm sạch dữ liệu", "cleaning_services"),  # Nhóm trang xử lý dữ liệu: làm sạch
           tao_trang("1_Du_lieu", "Nhập, xuất, hiển thị", "database"),  # Nhóm trang xử lý dữ liệu: nhập/xuất/xem
           tao_trang("2_Quan_ly", "Tìm kiếm và CRUD", "edit_square")]  # Nhóm trang xử lý dữ liệu: tìm kiếm & CRUD
bao_cao = [tao_trang("4_Bieu_do", "Trực quan hóa", "bar_chart"),  # Nhóm trang báo cáo: biểu đồ
           tao_trang("5_Phan_tich", "Phân tích hành vi", "insights"),  # Nhóm trang báo cáo: phân tích & RFM
           tao_trang("6_Tableau", "Tableau", "dashboard")]  # Nhóm trang báo cáo: nhúng Tableau

def trang_chu():  # Định nghĩa nội dung trang chủ
    tieu_de("Phân tích dữ liệu về hành vi mua sắm của khách hàng trong siêu thị Big C", "Đề tài 5 - Nhóm 8")  # Banner đầu trang
    d = tai_du_lieu()  # Đọc bảng ban_hang từ MySQL
    if not d.empty:  # Chỉ tính KPI nếu có dữ liệu
        don = d.groupby("ma_don").thanh_tien.sum()  # Gộp thành tiền theo từng mã đơn hàng
        so_lieu([("Số đơn hàng", f"{len(don):,}"), ("Số khách hàng", f"{d.ma_khach.nunique():,}"),  # Hàng KPI 1 & 2
                 ("Doanh thu", f"{don.sum():,.0f} đ"), ("Đơn trung bình", f"{don.mean():,.0f} đ")])  # Hàng KPI 3 & 4
    for ten_nhom, cac_trang in [("Xử lý dữ liệu", du_lieu), ("Phân tích và trực quan", bao_cao)]:  # Lặp 2 nhóm chức năng
        st.subheader(ten_nhom)  # Tiêu đề nhóm trên trang chủ
        for cot, trang in zip(st.columns(3), cac_trang):  # Chia 3 cột cho từng thẻ trang
            with cot.container(border=True):  # Khung viền cho thẻ điều hướng
                st.page_link(trang, label=trang.title, icon=trang.icon)  # Nút chuyển nhanh sang trang con
    st.caption("Nguồn: dữ liệu mô phỏng do nhóm xây dựng.")  # Ghi chú nguồn dữ liệu

dieu_huong = st.navigation({  # Khởi tạo thanh điều hướng đa trang
    "Tổng quan": [st.Page(trang_chu, title="Trang chủ", icon=":material/home:", default=True)],  # Trang chủ mặc định
    "Xử lý dữ liệu": du_lieu, "Phân tích": bao_cao})  # Gắn 2 nhóm trang con
with st.sidebar.container(border=True):  # Khung thông tin nhóm ở cuối sidebar
    st.markdown("**Nhóm 8**")  # Tên nhóm
    st.caption("Cung Ánh Dương  \nPhạm Thu Hằng  \nDoãn Thị Yến Nhi  \nNguyễn Anh Quang Nhật")  # Danh sách 4 thành viên
dieu_huong.run()  # Chạy trang đang được chọn