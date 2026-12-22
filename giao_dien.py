"""Giao diện dùng chung: tiêu đề trang, khung số liệu, màu biểu đồ (Blue - Butter - Chocopie)."""
import plotly.graph_objects as go  # Nhập đối tượng layout để cấu hình giao diện biểu đồ Plotly
import plotly.io as pio  # Nhập công cụ quản lý template giao diện của Plotly
import streamlit as st  # Nhập thư viện Streamlit để dựng giao diện web

# Khai báo 4 mã màu chuẩn khớp báo cáo Word (Nâu đậm, Xanh xám, Vàng bơ, Xanh nhạt) và lặp lại cho đủ dải màu
MAU = ["#432F2E", "#7A99B1", "#E8C566", "#C4DAE8", "#432F2E", "#7A99B1", "#E8C566"]

pio.templates["blue_butter_chocopie"] = go.layout.Template(layout=dict(  # Đăng ký template màu sắc riêng
    colorway=MAU,  # Đặt thứ tự màu mặc định cho các cột/đường biểu đồ
    font=dict(color="#432F2E"),  # Đặt màu chữ chung là nâu đậm
    title=dict(font=dict(size=18, color="#432F2E")),  # Đặt cỡ chữ 18 và màu nâu đậm cho tiêu đề biểu đồ
    plot_bgcolor="#FFFFFF",  # Đặt nền vùng vẽ bên trong trục là màu trắng
    paper_bgcolor="#FFFFFF",  # Đặt nền khung bao bên ngoài biểu đồ là màu trắng
    yaxis=dict(gridcolor="#E6EFF5"),  # Đặt màu đường lưới ngang trục Y là xanh rất nhạt
    xaxis=dict(gridcolor="#F5F2E8"),  # Đặt màu đường lưới dọc trục X là kem rất nhạt
))
pio.templates.default = "blue_butter_chocopie"  # Kích hoạt template vừa tạo làm mặc định cho toàn ứng dụng

CSS = """<style>
.block-container {padding-top: 3.0rem; max-width: 1400px;} /* Căn lề trên và giới hạn chiều rộng nội dung web */
[data-testid="stSidebarNav"]::before { /* Chèn tiêu đề đề tài lên đầu thanh menu bên trái */
  content: "ĐỀ TÀI 5\\A Hành vi mua sắm\\A khách hàng Big C";
  white-space: pre; /* Giữ nguyên ngắt dòng theo ký tự \\A */
  display: block;
  font-size: 24px;
  line-height: 1.5;
  font-weight: 800;
  color: #432F2E;
  padding: 0 0 14px;
}
[data-testid="stSidebarNav"] a[aria-current="page"], /* Tô nền nâu đậm cho trang đang được chọn ở menu trái */
[data-testid="stSidebarNav"] a[aria-current="page"] span { /* Đổi chữ trang đang chọn thành màu trắng */
  background: #432F2E;
  color: #FFFFFF !important;
  font-weight: 700;
  border-radius: 10px;
}
[data-testid="stMetric"] { /* Tạo khung nền vàng bơ cho các thẻ chỉ số KPI */
  background: #FEEFB8;
  border: 1px solid #C4DAE8;
  border-radius: 14px;
  padding: 16px 20px;
}
[data-testid="stMetric"] * { /* Đổi toàn bộ chữ bên trong thẻ KPI sang màu nâu đậm */
  color: #432F2E !important;
}
[data-testid="stBaseButton-primary"]:not(:disabled):not([aria-disabled="true"]), /* Tô nền nâu đậm cho các nút bấm chính */
[data-testid="stBaseButton-primary"]:not(:disabled):not([aria-disabled="true"]) * {
  background-color: #432F2E !important;
  border-color: #432F2E !important;
  color: #FFFFFF !important;
  font-weight: 600 !important;
}
[data-testid="stBaseButton-primary"]:not(:disabled):not([aria-disabled="true"]):hover, /* Đổi màu nút khi rê chuột vào */
[data-testid="stBaseButton-primary"]:not(:disabled):not([aria-disabled="true"]):hover * {
  background-color: #5C4341 !important;
  border-color: #5C4341 !important;
  color: #FFFFFF !important;
}
h3 {color: #432F2E; padding-bottom: 4px;} /* Đổi màu các tiêu đề mục h3 sang nâu đậm */
[data-testid="stHeaderActionElements"] {display: none;} /* Ẩn biểu tượng mắt xích thừa bên cạnh tiêu đề */
</style>"""

def tieu_de(ten, mo_ta):  # Hàm vẽ dải banner tiêu đề ở đầu mỗi trang
    st.markdown(f"""<div style="background:#C4DAE8;border:1px solid #9EC0D6;border-radius:16px;padding:22px 28px;margin-bottom:20px">
<div style="color:#432F2E;font-size:30px;font-weight:800;line-height:1.35">{ten}</div>
<div style="color:#432F2E;opacity:0.82;font-size:15px">{mo_ta}</div></div>""", unsafe_allow_html=True)

def so_lieu(cac_muc):  # Hàm vẽ một hàng các thẻ số liệu KPI (truyền vào danh sách các cặp tên và giá trị)
    with st.container(key=f"so_lieu_{cac_muc[0][0]}"):  # Tạo khung chứa có khóa riêng để tránh trùng lặp giao diện
        for cot, (ten, gia_tri) in zip(st.columns(len(cac_muc)), cac_muc):  # Chia đều số cột bằng số lượng chỉ số
            cot.metric(ten, gia_tri)  # Hiển thị từng ô số liệu lên từng cột

def ve(hinh):  # Hàm bọc biểu đồ Plotly vào khung có viền và giữ nguyên màu sắc đã thiết lập
    st.container(border=True).plotly_chart(hinh, theme=None, use_container_width=True)  # theme=None ngăn Streamlit đổi màu biểu đồ

def ke_soc(bang):  # Hàm tô màu xen kẽ trắng và kem nhạt cho các dòng trong bảng dữ liệu
    def to_mau(cot):  # Hàm con quy định màu nền từng dòng theo chỉ số chẵn/lẻ
        return ["background-color: #FFFBEB" if i % 2 else "background-color: #FFFFFF" for i in range(len(cot))]
    return bang.style.apply(to_mau).format(precision=2)  # Áp dụng màu nền và làm tròn số thập phân 2 chữ số
