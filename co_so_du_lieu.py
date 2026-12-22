"""Kết nối MySQL và các thao tác thêm, đọc, sửa, xóa (CRUD)."""  # Mô tả mô-đun CSDL
import pandas as pd  # Xử lý dữ liệu dạng DataFrame
import streamlit as st  # Truy cập st.secrets
from sqlalchemy import create_engine, text  # Tạo engine và câu lệnh SQL tham số hóa
from sqlalchemy.engine import URL  # Xây dựng URL kết nối an toàn

def ket_noi():  # Tạo engine kết nối MySQL
    """Tạo kết nối từ thông tin trong .streamlit/secrets.toml."""
    c = st.secrets["mysql"]  # Đọc section [mysql] từ secrets
    url = URL.create("mysql+pymysql", c["user"], c["password"], c["host"], c["port"],  # Ghép thông tin kết nối
                     c["database"], query={"charset": "utf8mb4"})  # Ép bảng mã utf8mb4
    return create_engine(url)  # Trả về SQLAlchemy Engine

def tai_du_lieu():  # Đọc toàn bộ bảng ban_hang
    """Đọc toàn bộ bảng ban_hang."""
    return pd.read_sql("SELECT * FROM ban_hang", ket_noi(), parse_dates=["thoi_gian_mua"])  # Ép kiểu datetime

def luu_du_lieu(du_lieu):  # Ghi đè toàn bộ bảng trong 1 transaction
    """Thay toàn bộ dữ liệu trong bảng (lỗi giữa chừng thì tự hoàn tác)."""
    with ket_noi().begin() as kn:  # Mở transaction tự commit/rollback
        kn.execute(text("DELETE FROM ban_hang"))  # Xóa dữ liệu cũ
        du_lieu.drop(columns="id", errors="ignore").to_sql("ban_hang", kn, if_exists="append", index=False)  # Nạp mới

def them_dong(dong):  # Thêm 1 dòng vào bảng
    """Thêm 1 dòng. dong là dict {tên cột: giá trị}."""
    pd.DataFrame([dong]).to_sql("ban_hang", ket_noi(), if_exists="append", index=False)  # Chèn 1 bản ghi

def kiem_tra(d):  # Kiểm tra hợp lệ và tính lại thành tiền
    """Trả về thông báo lỗi, hoặc None nếu dòng hợp lệ. Đồng thời tính lại thành tiền."""
    if any(pd.isna(v) or str(v).strip() == "" for v in d.values()): return "Không được để trống."  # Chặn ô trống
    if d["so_luong"] <= 0 or d["don_gia"] < 0: return "Số lượng phải > 0, đơn giá không âm."  # Ràng buộc số lượng/giá
    if not 0 <= d["giam_gia"] <= 1: return "Giảm giá phải từ 0 đến 1."  # Ràng buộc tỷ lệ giảm giá
    if not 16 <= d["tuoi"] <= 80: return "Tuổi phải từ 16 đến 80."  # Ràng buộc độ tuổi
    d["thanh_tien"] = round(d["so_luong"] * d["don_gia"] * (1 - d["giam_gia"]))  # Tự tính lại thành tiền

def sua_dong(ma_id, d):  # Cập nhật 1 dòng theo id
    """Cập nhật mọi cột của 1 dòng."""
    gan = ", ".join(f"{cot}=:{cot}" for cot in d)  # tên cột lấy từ bảng, không do người dùng gõ
    gia_tri = {k: (v.item() if hasattr(v, "item") else v) for k, v in d.items()}  # Chuyển numpy scalar sang Python
    with ket_noi().begin() as kn:  # Mở transaction cập nhật
        kn.execute(text(f"UPDATE ban_hang SET {gan} WHERE id=:id"), {**gia_tri, "id": ma_id})  # Thực thi UPDATE

def xoa_dong(ma_id):  # Xóa 1 dòng theo id
    """Xóa 1 dòng theo id."""
    with ket_noi().begin() as kn:  # Mở transaction xóa
        kn.execute(text("DELETE FROM ban_hang WHERE id=:id"), {"id": ma_id})  # Thực thi DELETE