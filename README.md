# Đề tài 5: Phân tích hành vi mua sắm của khách hàng Big C

> Đồ án sinh viên. Nếu dữ liệu được tự sinh thì đây là **dữ liệu mô phỏng**, không phải số liệu thật của Big C.

## 1. Thành viên và phân công

| Thành viên | Phụ trách |
|---|---|
| **Cung Ánh Dương (lead)** | Chia việc, tiến độ, GitHub, ghép code, Tableau, tổng hợp Word và slide |
| **Phạm Thu Hằng** | Tạo dữ liệu, làm sạch, chuẩn hóa |
| **Doãn Thị Yến Nhi** | Thống kê, RFM, biểu đồ, nhận xét |
| **Nguyễn Anh Quang Nhật** | App Streamlit, MySQL, CRUD, nhập/xuất, tìm kiếm |

Ai làm phần nào thì tự chụp màn hình, viết Word và làm slide phần đó.

## 2. Yêu cầu đề tài

- [ ] Tự chuẩn bị bộ dữ liệu kinh doanh của siêu thị
- [ ] Làm sạch và chuẩn hóa dữ liệu
- [ ] Ít nhất 5 loại biểu đồ
- [ ] Thống kê theo tần suất, tổng giá trị đơn, thời gian mua, nghề nghiệp...
- [ ] Phân tích mối liên hệ giữa hành vi, thói quen mua sắm và các yếu tố trên
- [ ] App: nhập, xuất, hiển thị, CRUD, tìm kiếm, thao tác dữ liệu, biểu đồ
- [ ] App kết nối và hiển thị dữ liệu từ Tableau
- [ ] Tài liệu mô tả chi tiết, có ảnh chụp màn hình
- [ ] Slide thuyết trình (nhóm)

## 3. Công cụ

- Python, VS Code
- MySQL Server, MySQL Workbench
- Tableau Public (miễn phí)
- Git, GitHub
- Word, PowerPoint
- Thư viện: Streamlit, Pandas, NumPy, Plotly, SQLAlchemy, PyMySQL, openpyxl

## 4. Kiến thức cần có

| Kiến thức | Nội dung | Ai cần nhất |
|---|---|---|
| Python | Biến, hàm, vòng lặp, đọc ghi file | Cả nhóm |
| Pandas | Lọc, gộp nhóm, xử lý thiếu và trùng | Hằng, Nhi |
| SQL | SELECT, INSERT, UPDATE, DELETE, WHERE, GROUP BY | Nhật |
| Streamlit | Bảng, nút, form, tải file lên và xuống | Nhật |
| Plotly | Vẽ biểu đồ | Nhi |
| Thống kê | Trung bình, trung vị, tương quan, RFM | Nhi |
| Tableau | Tạo dashboard, publish | Dương |
| Git | clone, pull, commit, push | Cả nhóm |

## 5. Cấu trúc thư mục

```
phan-tich-khach-hang-bigc/
├── app.py                        # Trang chủ
├── requirements.txt              # Thư viện cần cài
├── README.md
├── .gitignore                    # Chặn đẩy file bí mật
├── .streamlit/
│   └── secrets.toml              # Mật khẩu MySQL (không đẩy lên)
├── pages/
│   ├── 1_Du_lieu.py              # Nhập, xuất, hiển thị
│   ├── 2_Quan_ly.py              # CRUD, tìm kiếm, lọc
│   ├── 3_Lam_sach.py             # Làm sạch, so sánh trước/sau
│   ├── 4_Bieu_do.py              # Trực quan hóa
│   ├── 5_Phan_tich.py            # Thống kê, RFM, mối liên hệ
│   └── 6_Tableau.py              # Dashboard Tableau
├── xu_ly/
│   ├── tao_du_lieu.py
│   ├── co_so_du_lieu.py          # Kết nối MySQL, CRUD
│   ├── lam_sach.py
│   ├── phan_tich.py
│   └── ve_bieu_do.py
├── du_lieu/
│   ├── tho/bigc_tho.csv
│   ├── sach/bigc_sach.csv
│   └── bigc.sql                  # Tạo database MySQL
├── tableau/
│   └── bang_dieu_khien.twbx
└── tai_lieu/
    ├── hinh_anh/
    ├── BaoCao_DeTai5.docx
    └── Slide_DeTai5.pptx
```

## 6. Dữ liệu

Khoảng 5.000–10.000 dòng, gồm các cột:

`ma_don, ma_khach, thoi_gian_mua, gioi_tinh, tuoi, nghe_nghiep, quan_huyen, chi_nhanh, ten_san_pham, danh_muc, so_luong, don_gia, giam_gia, thanh_tien, phuong_thuc_thanh_toan`

- Cài sẵn quy luật mua sắm khi sinh dữ liệu và ghi rõ các giả định.
- Cố ý chèn lỗi (thiếu, trùng, sai định dạng, ngoại lai) để làm sạch.
- Mỗi đơn có thể nhiều dòng sản phẩm, nên khi tính giá trị đơn phải gộp theo `ma_don`.

## 7. Biểu đồ và phân tích

- Cột: doanh thu theo danh mục, nghề nghiệp
- Đường: doanh thu theo tháng
- Tròn/donut: phương thức thanh toán
- Histogram, boxplot: phân bố giá trị đơn
- Heatmap: số đơn theo thứ và giờ
- Scatter: tần suất mua và tổng chi tiêu
- RFM: phân nhóm khách hàng

Mỗi biểu đồ cần có nhận xét và đề xuất.

## 8. Cài đặt và chạy

Các lệnh này dùng được sau khi nhóm đã viết code.

```bash
git clone <link-repo>
cd phan-tich-khach-hang-bigc
pip install -r requirements.txt
streamlit run app.py
```

Nội dung `requirements.txt`:

```
streamlit
pandas
numpy
plotly
sqlalchemy
pymysql
openpyxl
```

Mẫu `.streamlit/secrets.toml`:

```toml
[mysql]
host = "localhost"
port = 3306
user = "root"
password = "mat_khau_cua_ban"
database = "bigc"
```

File `.gitignore` phải có dòng `.streamlit/secrets.toml`.

## 9. Lưu ý MySQL và Tableau

- Cả nhóm dùng chung `bigc.sql` để tạo database giống nhau.
- Tableau Public không kết nối thẳng MySQL, nên xuất CSV sạch rồi nạp vào Tableau.
- Dữ liệu trên Tableau Public ai cũng xem được.

## 10. Báo cáo Word

1. Bìa, phân công, mục lục
2. Giới thiệu đề tài, mục tiêu, công nghệ
3. Mô tả dữ liệu
4. Làm sạch và chuẩn hóa (ảnh trước/sau)
5. Phân tích, biểu đồ, mối liên hệ
6. Thiết kế và xây dựng ứng dụng
7. Kết nối Tableau
8. Kết luận, đề xuất, hạn chế, tài liệu tham khảo

## 11. Slide (12–15 trang)

Giới thiệu → Dữ liệu → Làm sạch → Kết quả phân tích → Demo app → Tableau → Đề xuất → Q&A

## 12. Thứ tự làm

1. Chốt cột dữ liệu
2. Tạo và làm sạch dữ liệu
3. Phân tích và làm app song song
4. Làm Tableau
5. Ghép code, kiểm tra
6. Hoàn thiện Word, slide
7. Tập demo

## 13. Ai quản lý file nào

| File / thư mục | Người phụ trách |
|---|---|
| `README.md`, `requirements.txt`, `.gitignore` | Dương |
| `pages/6_Tableau.py`, `tableau/` | Dương |
| `tai_lieu/` (bản Word và slide tổng hợp) | Dương |
| `xu_ly/tao_du_lieu.py`, `xu_ly/lam_sach.py` | Hằng |
| `pages/3_Lam_sach.py`, `du_lieu/tho/`, `du_lieu/sach/` | Hằng |
| `xu_ly/phan_tich.py`, `xu_ly/ve_bieu_do.py` | Nhi |
| `pages/4_Bieu_do.py`, `pages/5_Phan_tich.py` | Nhi |
| `app.py`, `pages/1_Du_lieu.py`, `pages/2_Quan_ly.py` | Nhật |
| `xu_ly/co_so_du_lieu.py`, `du_lieu/bigc.sql` | Nhật |
| `.streamlit/secrets.toml` | Mỗi người tự tạo trên máy mình |
| `tai_lieu/hinh_anh/` | Ai làm phần nào thì thêm ảnh phần đó |

Muốn sửa file của người khác thì báo người đó trước để tránh đè code.

## 14. Quy ước viết code

- Tên file, biến, hàm, cột: tiếng Việt **không dấu**, nối bằng `_` (ví dụ `tong_tien`, `lam_sach_du_lieu`).
- Chú thích và chữ hiển thị trên app: tiếng Việt **có dấu**.
- Từ khóa Python, SQL và tên hàm của thư viện giữ nguyên tiếng Anh.

```python
# Tính tổng tiền của từng đơn hàng
def tinh_tong_don(du_lieu):
    return du_lieu.groupby("ma_don")["thanh_tien"].sum()
```

## 15. Bảng thống nhất dữ liệu

| Cột | Kiểu (MySQL) | Quy ước |
|---|---|---|
| `ma_don` | VARCHAR(10) | DH00001 |
| `ma_khach` | VARCHAR(10) | KH0001 |
| `thoi_gian_mua` | DATETIME | 2026-12-21 18:30:00 |
| `gioi_tinh` | VARCHAR(10) | Nam, Nữ, Khác |
| `tuoi` | INT | 16–80 |
| `nghe_nghiep` | VARCHAR(50) | Học sinh - Sinh viên, Nhân viên văn phòng, Công nhân, Kinh doanh, Nội trợ, Hưu trí, Khác |
| `quan_huyen`, `chi_nhanh` | VARCHAR(100) | Có dấu |
| `ten_san_pham`, `danh_muc` | VARCHAR(100) | Có dấu |
| `so_luong` | INT | Lớn hơn 0 |
| `don_gia` | INT | VNĐ |
| `giam_gia` | DECIMAL(4,2) | 0–1 (0.10 là giảm 10%) |
| `thanh_tien` | BIGINT | so_luong × don_gia × (1 − giam_gia), làm tròn |
| `phuong_thuc_thanh_toan` | VARCHAR(30) | Tiền mặt, Thẻ, Ví điện tử, Chuyển khoản |

Database tên `bigc`, bảng tên `ban_hang`. Bảng có thêm cột `id` tự tăng làm khóa chính (vì một đơn có nhiều dòng).

## 16. Bảng thống nhất hàm

| Hàm | File | Nhận vào → Trả ra | Người viết |
|---|---|---|---|
| `tao_du_lieu(so_dong)` | `tao_du_lieu.py` | số dòng → DataFrame thô | Hằng |
| `lam_sach_du_lieu(du_lieu)` | `lam_sach.py` | DataFrame thô → DataFrame sạch | Hằng |
| `tai_du_lieu()` | `co_so_du_lieu.py` | không → DataFrame từ MySQL | Nhật |
| `luu_du_lieu(du_lieu)` | `co_so_du_lieu.py` | DataFrame → ghi vào MySQL | Nhật |
| `tinh_rfm(du_lieu)` | `phan_tich.py` | DataFrame → bảng RFM | Nhi |
| `ve_doanh_thu_danh_muc(du_lieu)` | `ve_bieu_do.py` | DataFrame → biểu đồ Plotly | Nhi |

Muốn đổi tên cột hay tên hàm thì báo cả nhóm và sửa bảng này trước.

## 17. Thứ tự phụ thuộc

| Bước | Việc | Người làm | Cần chờ |
|---|---|---|---|
| 1 | Chốt bảng ở mục 15, 16; tạo repo | Dương và cả nhóm | Không |
| 2 | Tạo file mẫu 100 dòng sạch `du_lieu/sach/mau.csv` | Hằng | Bước 1 |
| 3a | Sinh dữ liệu đầy đủ và làm sạch | Hằng | Bước 2 |
| 3b | Biểu đồ, RFM (chạy trên file mẫu) | Nhi | Bước 2 |
| 3c | MySQL, CRUD, khung app | Nhật | Bước 2 |
| 3d | Làm thử dashboard Tableau | Dương | Bước 2 |
| 4 | Thay file mẫu bằng dữ liệu thật, ghép code | Dương và cả nhóm | Bước 3 |
| 5 | Chốt nhận xét, Tableau, ảnh chụp, Word, slide | Cả nhóm | Bước 4 |
