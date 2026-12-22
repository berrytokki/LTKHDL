"""Làm sạch dữ liệu, so sánh trước và sau."""  # Docstring trang làm sạch
import pandas as pd  # Xử lý bảng CSV/Excel
import streamlit as st  # Giao diện Streamlit
from xu_ly.giao_dien import ke_soc  # Kẻ sọc bảng
from xu_ly.giao_dien import tieu_de, so_lieu  # Banner & KPI
from xu_ly.nhan import NHAN  # Nhãn cột tiếng Việt
from xu_ly.lam_sach import lam_sach_du_lieu, bao_cao_loi, COT_BAT_BUOC  # Logic làm sạch & kiểm tra lỗi
from xu_ly.co_so_du_lieu import luu_du_lieu  # Lưu bảng sạch vào MySQL

tieu_de("Làm sạch dữ liệu", "Phát hiện lỗi, làm sạch và lưu vào MySQL")  # Banner trang
# Tải file thô của mình lên, không tải thì dùng file mẫu của nhóm
st.subheader("1. Chọn file dữ liệu thô")
tep = st.file_uploader("File dữ liệu thô", type=["csv", "xlsx"])
if tep is None:
    tho = pd.read_csv("du_lieu/tho/bigc_tho.csv")  # Dùng file thô mặc định
else:
    tho = pd.read_csv(tep) if tep.name.endswith(".csv") else pd.read_excel(tep)  # Đọc file tải lên
thieu = set(COT_BAT_BUOC) - set(tho.columns)  # Kiểm tra thiếu cột bắt buộc
if thieu:
    st.error(f"File thiếu cột: {', '.join(thieu)}")
    st.stop()
st.subheader("2. Lỗi phát hiện được")  # Bảng thống kê lỗi thô
st.dataframe(ke_soc(bao_cao_loi(tho)), hide_index=True)
sach = lam_sach_du_lieu(tho)  # Chạy làm sạch dữ liệu
st.subheader("3. So sánh trước và sau")  # KPI đối chiếu trước/sau làm sạch
so_lieu([("Dòng trước", f"{len(tho):,}"), ("Dòng sau", f"{len(sach):,}"),
         ("Dòng trùng đã bỏ", int(tho.duplicated().sum())),
         ("Ô thiếu trước / sau", f"{tho.isna().sum().sum()} / {sach.isna().sum().sum()}")])
thieu_o = pd.DataFrame({"Cột": [NHAN[c] for c in COT_BAT_BUOC],  # Bảng so sánh số ô thiếu theo cột
    "Thiếu trước": tho[COT_BAT_BUOC].isna().sum().values, "Thiếu sau": sach[COT_BAT_BUOC].isna().sum().values})
t1, t2, t3 = st.tabs(["Ô thiếu theo cột", "Dữ liệu trước", "Dữ liệu sau"])  # 3 tab đối chiếu
t1.dataframe(ke_soc(thieu_o), hide_index=True)
t2.dataframe(ke_soc(tho.head(100)), column_config=NHAN, hide_index=True)
t3.dataframe(ke_soc(sach.head(100)), column_config=NHAN, hide_index=True)
st.subheader("4. Lưu kết quả")  # Tải CSV sạch hoặc ghi MySQL
st.download_button("Tải dữ liệu sạch", sach.to_csv(index=False).encode("utf-8-sig"), "bigc_sach.csv")
if st.button("Lưu vào MySQL", type="primary"):
    luu_du_lieu(sach)
    st.success("Đã lưu.")