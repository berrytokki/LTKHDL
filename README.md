# Đề tài 5: Phân tích hành vi mua sắm của khách hàng trong siêu thị Big C

Nhóm 8. Dữ liệu là dữ liệu mô phỏng do nhóm xây dựng.

## Thành viên và phần phụ trách
| Thành viên | Phụ trách | File |
|---|---|---|
| Cung Ánh Dương (trưởng nhóm) | Ghép code, Tableau, tổng hợp báo cáo | `app.py`, `pages/6_Tableau.py`, `xu_ly/giao_dien.py` |
| Phạm Thu Hằng | Dữ liệu, làm sạch | `xu_ly/tao_du_lieu.py`, `xu_ly/lam_sach.py`, `pages/3_Lam_sach.py` |
| Doãn Thị Yến Nhi | Phân tích, biểu đồ | `xu_ly/phan_tich.py`, `xu_ly/ve_bieu_do.py`, `pages/4_Bieu_do.py`, `pages/5_Phan_tich.py` |
| Nguyễn Anh Quang Nhật | MySQL, CRUD, nhập/xuất | `xu_ly/co_so_du_lieu.py`, `pages/1_Du_lieu.py`, `pages/2_Quan_ly.py`, `du_lieu/bigc.sql` |

## Công nghệ
Python, Streamlit, Pandas, Plotly, SciPy, MySQL, Tableau Public.

## Cài đặt và chạy
1. Chạy `du_lieu/bigc.sql` trong MySQL Workbench.
2. Chép `.streamlit/secrets.toml.example` thành `.streamlit/secrets.toml`, điền mật khẩu MySQL.
3. `pip install -r requirements.txt`
4. `streamlit run app.py`
5. Vào trang Làm sạch dữ liệu, bấm lưu vào MySQL.

## Giả định khi sinh dữ liệu
- Giờ mua khác nhau theo nghề nghiệp.
- Tần suất và số lượng mua khác nhau theo nghề nghiệp.
- Cuối tuần mua số lượng nhiều hơn.
- Tuổi phù hợp với nghề (sinh viên 17-24, hưu trí 55-75).
