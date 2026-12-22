"""Tạo lại các file CSV: thô, sạch và mẫu 100 dòng."""  # Mô tả mục đích script
from xu_ly.tao_du_lieu import tao_du_lieu  # Nhập hàm sinh dữ liệu thô mô phỏng
from xu_ly.lam_sach import lam_sach_du_lieu  # Nhập hàm làm sạch dữ liệu

tho = tao_du_lieu()  # Sinh bảng dữ liệu thô có cài sẵn lỗi
sach = lam_sach_du_lieu(tho)  # Làm sạch dữ liệu thô thành bảng sạch
for bang, duong_dan in [(tho, "du_lieu/tho/bigc_tho.csv"), (sach, "du_lieu/sach/bigc_sach.csv"),  # Danh sách file CSV cần xuất
                        (sach.head(100), "du_lieu/sach/mau.csv")]:  # Thêm file mẫu 100 dòng đầu
    bang.to_csv(duong_dan, index=False, encoding="utf-8-sig")  # Ghi CSV UTF-8 có BOM để mở Excel không lỗi dấu
    print(duong_dan, len(bang))  # In đường dẫn và số dòng đã ghi