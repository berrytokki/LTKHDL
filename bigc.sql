CREATE DATABASE IF NOT EXISTS bigc CHARACTER SET utf8mb4; -- Tạo CSDL bigc
USE bigc; 
CREATE TABLE IF NOT EXISTS ban_hang ( -- Tạo bảng lưu giao dịch bán hàng nếu chưa tồn tại
  id INT AUTO_INCREMENT PRIMARY KEY, -- Khóa chính tự tăng
  ma_don VARCHAR(10), ma_khach VARCHAR(10), thoi_gian_mua DATETIME, -- Mã đơn, mã khách, thời điểm mua
  gioi_tinh VARCHAR(10), tuoi INT, nghe_nghiep VARCHAR(50), -- Thông tin nhân khẩu học khách hàng
  quan_huyen VARCHAR(100), chi_nhanh VARCHAR(100), -- Khu vực và chi nhánh Big C
  ten_san_pham VARCHAR(100), danh_muc VARCHAR(100), -- Tên mặt hàng và danh mục
  so_luong INT, don_gia INT, giam_gia DECIMAL(4,2), thanh_tien BIGINT, -- Số lượng, đơn giá, tỷ lệ giảm, thành tiền
  phuong_thuc_thanh_toan VARCHAR(30) -- Hình thức thanh toán
);

