"""Làm sạch và chuẩn hóa dữ liệu."""  # Mô tả mô-đun làm sạch
import pandas as pd  # Thư viện xử lý bảng

def lam_sach_du_lieu(du_lieu):  # Quy trình làm sạch 7 bước
    """Nhận bảng thô, trả về bảng sạch (không sửa bảng gốc)."""
    b = du_lieu.drop_duplicates().copy()                        # 1. bỏ dòng trùng
    b["gioi_tinh"] = b["gioi_tinh"].str.strip().str.capitalize()  # 2. chuẩn hóa chữ
    # 3. Đọc lần lượt 2 định dạng ngày
    chuoi = b["thoi_gian_mua"].astype(str)  # Chuyển cột ngày sang chuỗi để parse
    ngay = pd.to_datetime(chuoi, format="%Y-%m-%d %H:%M:%S", errors="coerce")  # Định dạng ISO
    b["thoi_gian_mua"] = ngay.fillna(pd.to_datetime(chuoi, format="%d/%m/%Y %H:%M", errors="coerce"))  # Dự phòng dd/mm/yyyy
    b = b.dropna(subset=["thoi_gian_mua"])  # Loại dòng không đọc được thời gian
    # 4. Nghề thiếu: lấy từ đơn khác của cùng khách, không có thì ghi "Khác"
    nghe = b.groupby("ma_khach")["nghe_nghiep"].transform("first")  # Tìm nghề đã biết của khách
    b["nghe_nghiep"] = b["nghe_nghiep"].fillna(nghe).fillna("Khác")  # Bù nghề thiếu
    # 5. Tuổi ngoài 16-80 là lỗi: thay bằng tuổi của chính khách, cuối cùng mới dùng trung vị
    tuoi = b["tuoi"].where(b["tuoi"].between(16, 80))  # Giữ tuổi hợp lệ, biến tuổi lỗi thành NaN
    cua_khach = tuoi.groupby(b["ma_khach"]).transform("median")  # Trung vị tuổi theo từng khách
    b["tuoi"] = tuoi.fillna(cua_khach).fillna(tuoi.median()).round().astype(int)  # Bù và ép kiểu int
    b["so_luong"] = b["so_luong"].abs()                         # 6. giả định số âm là nhập nhầm dấu
    b = b[b["so_luong"] > 0]  # Giữ các dòng có số lượng dương
    # 7. Tính lại thành tiền cho khớp
    b["thanh_tien"] = (b["so_luong"] * b["don_gia"] * (1 - b["giam_gia"])).round().astype(int)
    return b.reset_index(drop=True)  # Đánh lại index sạch từ 0

COT_BAT_BUOC = ["ma_don", "ma_khach", "thoi_gian_mua", "gioi_tinh", "tuoi", "nghe_nghiep",  # Danh sách 15 cột bắt buộc
    "quan_huyen", "chi_nhanh", "ten_san_pham", "danh_muc", "so_luong", "don_gia",
    "giam_gia", "thanh_tien", "phuong_thuc_thanh_toan"]

def bao_cao_loi(b):  # Thống kê số lượng từng loại lỗi trên bảng thô
    """Đếm số lỗi mỗi loại trong dữ liệu thô (để đưa vào báo cáo)."""
    return pd.DataFrame({"Loại lỗi": ["Dòng trùng", "Thiếu nghề", "Thiếu tuổi", "Tuổi ngoài 16-80",
                         "Giới tính sai định dạng", "Số lượng âm", "Ngày dạng dd/mm/yyyy"],
        "Số lượng": [b.duplicated().sum(), b.nghe_nghiep.isna().sum(), b.tuoi.isna().sum(),
                     (b.tuoi.notna() & ~b.tuoi.between(16, 80)).sum(),
                     (~b.gioi_tinh.isin(["Nam", "Nữ", "Khác"])).sum(), (b.so_luong < 0).sum(),
                     b.thoi_gian_mua.astype(str).str.contains("/").sum()]})