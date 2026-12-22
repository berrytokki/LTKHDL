"""Sinh dữ liệu MÔ PHỎNG (không phải số liệu thật của Big C), có cài sẵn lỗi."""  # Docstring mô-đun sinh dữ liệu
import numpy as np  # Sinh số ngẫu nhiên có seed
import pandas as pd  # Tạo và thao tác DataFrame

# Danh mục -> các sản phẩm và đơn giá (VNĐ)
SAN_PHAM = {
    "Thực phẩm tươi": {"Thịt heo": 85000, "Rau cải": 18000, "Trứng gà": 35000},
    "Đồ uống": {"Sữa tươi": 32000, "Nước ngọt": 12000, "Cà phê": 65000},
    "Gia dụng": {"Nồi inox": 250000, "Nước rửa chén": 30000},
    "Chăm sóc cá nhân": {"Dầu gội": 120000, "Kem đánh răng": 35000},
}
# Nghề nghiệp -> các giờ hay đi mua (giả định để phân tích)
GIO_MUA = {
    "Học sinh - Sinh viên": [11, 12, 17, 20], "Nhân viên văn phòng": [12, 18, 19, 20],
    "Công nhân": [17, 18, 19], "Kinh doanh": [10, 14, 20],
    "Nội trợ": [8, 9, 10, 16], "Hưu trí": [7, 8, 9], "Khác": [9, 13, 18],
}

def tao_du_lieu(so_don=2000):  # Sinh bảng dữ liệu thô mặc định 2.000 đơn
    """Trả về bảng dữ liệu thô. Mỗi đơn hàng có 1-4 dòng sản phẩm."""
    rng = np.random.default_rng(42)  # cố định để cả nhóm ra cùng dữ liệu
    # Mỗi khách có thông tin cố định
    khach = [{"ma_khach": f"KH{i:04d}",  # Mã khách 4 chữ số
              "gioi_tinh": rng.choice(["Nam", "Nữ"], p=[0.4, 0.6]),  # Tỷ lệ giới tính
              "tuoi": int(rng.integers(18, 65)),  # Tuổi khởi tạo
              "nghe_nghiep": rng.choice(list(GIO_MUA)),  # Nghề ngẫu nhiên
              "quan_huyen": rng.choice(["Cầu Giấy", "Long Biên", "Hà Đông"])}  # Quận/huyện
             for i in range(1, 501)]  # Tạo 500 khách hàng
    # Tuổi phải hợp với nghề
    khoang_tuoi = {"Học sinh - Sinh viên": (17, 24), "Hưu trí": (55, 75)}
    for k in khach:
        thap, cao = khoang_tuoi.get(k["nghe_nghiep"], (23, 55))  # Khoảng tuổi mặc định cho nghề khác
        k["tuoi"] = int(rng.integers(thap, cao + 1))  # Gán lại tuổi hợp nghề
    # GIẢ ĐỊNH 1: tần suất đi siêu thị khác nhau theo nghề
    ts = {"Nội trợ": 2.5, "Hưu trí": 1.6, "Nhân viên văn phòng": 1.3, "Học sinh - Sinh viên": 0.6}
    trong_so = np.array([ts.get(k["nghe_nghiep"], 1.0) for k in khach])  # Trọng số từng khách
    trong_so /= trong_so.sum()  # Chuẩn hóa thành phân phối xác suất
    # GIẢ ĐỊNH 2: số lượng mua thêm (hoặc bớt) theo nghề
    them_sl = {"Kinh doanh": 2, "Nội trợ": 1, "Nhân viên văn phòng": 1}
    mat_hang = [(dm, ten, gia) for dm, ds in SAN_PHAM.items() for ten, gia in ds.items()]  # Làm phẳng danh sách SP
    cac_ngay = pd.date_range("2026-01-01", "2026-11-30")  # Dải ngày mô phỏng
    dong = []  # Lưu các dòng chi tiết đơn hàng
    for i in range(1, so_don + 1):  # Lặp qua từng đơn hàng
        k = khach[rng.choice(len(khach), p=trong_so)]  # Chọn khách theo trọng số tần suất
        ngay = cac_ngay[rng.integers(len(cac_ngay))]  # Chọn ngày ngẫu nhiên
        gio = int(rng.choice(GIO_MUA[k["nghe_nghiep"]]))  # Chọn giờ theo nghề
        thoi_gian = ngay + pd.Timedelta(hours=gio, minutes=int(rng.integers(60)))  # Ghép phút ngẫu nhiên
        cuoi_tuan = ngay.dayofweek >= 5  # giả định: cuối tuần mua nhiều hơn
        chi_nhanh = "Big C " + k["quan_huyen"]  # Tên chi nhánh theo quận
        thanh_toan = rng.choice(["Tiền mặt", "Thẻ", "Ví điện tử", "Chuyển khoản"])  # Phương thức thanh toán
        for j in rng.choice(len(mat_hang), int(rng.integers(1, 5)), replace=False):  # 1-4 sản phẩm mỗi đơn
            dm, ten, gia = mat_hang[j]  # Lấy danh mục, tên, đơn giá
            sl = int(rng.integers(1, 4)) + (2 if cuoi_tuan else 0) + them_sl.get(k["nghe_nghiep"], 0)  # Tính số lượng
            giam = float(rng.choice([0, 0.05, 0.1]))  # Mức giảm giá
            dong.append({"ma_don": f"DH{i:05d}", **k, "thoi_gian_mua": str(thoi_gian),  # Thêm bản ghi chi tiết
                         "chi_nhanh": chi_nhanh, "ten_san_pham": ten, "danh_muc": dm,
                         "so_luong": sl, "don_gia": gia, "giam_gia": giam,
                         "thanh_tien": round(sl * gia * (1 - giam)),
                         "phuong_thuc_thanh_toan": thanh_toan})
    bang = pd.DataFrame(dong)  # Chuyển danh sách dòng thành DataFrame
    # --- Cố ý làm bẩn dữ liệu ---
    chon = lambda n: rng.choice(len(bang), n, replace=False)  # Hàm chọn ngẫu nhiên n chỉ số dòng
    bang.loc[chon(100), "nghe_nghiep"] = None          # thiếu nghề
    bang.loc[chon(80), "tuoi"] = np.nan                # thiếu tuổi
    bang.loc[chon(20), "tuoi"] = 200                   # tuổi vô lý
    j = chon(150)                                      # thừa khoảng trắng, sai hoa thường
    bang.loc[j, "gioi_tinh"] = " " + bang.loc[j, "gioi_tinh"].str.upper() + " "
    bang.loc[chon(30), "so_luong"] *= -1               # số âm
    i = chon(200)                                      # ngày kiểu dd/mm/yyyy
    bang.loc[i, "thoi_gian_mua"] = pd.to_datetime(bang.loc[i, "thoi_gian_mua"]).dt.strftime("%d/%m/%Y %H:%M")
    return pd.concat([bang, bang.sample(100, random_state=1)], ignore_index=True)  # dòng trùng