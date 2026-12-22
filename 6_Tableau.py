"""Hiển thị dashboard từ Tableau Public."""  # Docstring trang Tableau
import streamlit as st  # Giao diện Streamlit
import streamlit.components.v1 as components  # Thành phần nhúng iframe HTML
from xu_ly.giao_dien import tieu_de  # Banner tiêu đề

# Link dashboard của nhóm: dán vào giữa hai dấu ngoặc kép sau khi publish
LINK = "https://public.tableau.com/views/BigC_Nhom8/TngQuan"

tieu_de("Tableau", "Bảng điều khiển hành vi mua sắm của khách hàng")  # Banner trang
if LINK:  # Nếu đã cấu hình link dashboard
    goc = LINK.split("?")[0]  # Bỏ query string nếu có
    st.link_button("Mở trên Tableau Public", goc)  # Nút mở dashboard ở tab mới
    components.iframe(goc + "?:embed=y&:showVizHome=no", height=850, scrolling=True)  # Nhúng iframe
else:
    st.warning("Chưa có dashboard.")  # Thông báo khi thiếu link