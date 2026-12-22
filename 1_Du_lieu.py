"""Hiển thị, xuất và nhập dữ liệu."""  # Docstring trang dữ liệu
import io  # Bộ đệm ghi file Excel trong RAM
import pandas as pd  # Xử lý CSV/Excel
import streamlit as st  # Giao diện Streamlit
from xu_ly.giao_dien import ke_soc  # Kẻ sọc bảng
from xu_ly.giao_dien import tieu_de, so_lieu  # Banner & KPI
from xu_ly.nhan import NHAN  # Nhãn cột tiếng Việt
from xu_ly.lam_sach import lam_sach_du_lieu  # Làm sạch dữ liệu nhập
from xu_ly.co_so_du_lieu import tai_du_lieu, luu_du_lieu, ket_noi  # Thao tác MySQL

def them_nhieu_dong(du_lieu):  # Hàm ghi nối dữ liệu vào bảng
    """Thêm nhiều dòng vào cuối bảng, không xóa dữ liệu cũ."""
    du_lieu.drop(columns="id", errors="ignore").to_sql("ban_hang", ket_noi(), if_exists="append", index=False)

tieu_de("Dữ liệu", "Xem, xuất và nhập dữ liệu bán hàng")  # Banner trang
d = tai_du_lieu()  # Tải dữ liệu hiện tại từ MySQL
so_lieu([("Số dòng", f"{len(d):,}"), ("Số đơn", f"{d.ma_don.nunique():,}"), ("Số khách", d.ma_khach.nunique())])  # KPI
xem, xuat, nhap = st.tabs(["Xem dữ liệu", "Xuất file", "Nhập file"])  # 3 tab chức năng
with xem:  # Tab xem bảng
    st.dataframe(ke_soc(d), column_config=NHAN, hide_index=True, height=480)
with xuat:  # Tab xuất CSV/Excel
    bo_nho = io.BytesIO()
    d.to_excel(bo_nho, index=False)  # Xuất Excel ra bộ đệm
    trai, phai = st.columns(2)
    trai.download_button("Tải CSV", d.to_csv(index=False).encode("utf-8-sig"), "bigc.csv", type="primary")  # Tải CSV
    phai.download_button("Tải Excel", bo_nho.getvalue(), "bigc.xlsx", type="primary")  # Tải XLSX
with nhap:  # Tab nhập file
    st.warning("Nhập file sẽ thay toàn bộ dữ liệu đang có.")  # Cảnh báo ghi đè
    che_do = st.radio("Cách nhập", ["Thay thế toàn bộ dữ liệu", "Thêm vào dữ liệu hiện có"], horizontal=True)  # Chế độ nhập
    tep = st.file_uploader("Chọn file CSV hoặc Excel", type=["csv", "xlsx"])  # Nhận file tải lên
    if tep and st.button("Xác nhận nhập", type="primary"):  # Thực thi khi bấm xác nhận
        moi = pd.read_csv(tep) if tep.name.endswith(".csv") else pd.read_excel(tep)  # Đọc file theo đuôi
        thieu = set(d.columns) - {"id"} - set(moi.columns)  # Kiểm tra cột thiếu
        if thieu:
            st.error(f"File thiếu cột: {', '.join(thieu)}")  # Báo lỗi nếu thiếu cột
        else:
            sach = lam_sach_du_lieu(moi.drop(columns="id", errors="ignore"))  # luôn làm sạch trước khi lưu
            if che_do.startswith("Thay"):  # Chế độ thay thế toàn bộ
                luu_du_lieu(sach)
                st.success(f"Đã thay bằng {len(sach):,} dòng. Tải lại trang để xem.")
            else:  # Chế độ thêm đơn mới
                moi_hon = sach[~sach.ma_don.isin(d.ma_don)]  # bỏ các đơn đã có để khỏi trùng
                them_nhieu_dong(moi_hon)
                st.success(f"Đã thêm {len(moi_hon):,} dòng; bỏ qua {len(sach) - len(moi_hon):,} dòng thuộc đơn đã có.")