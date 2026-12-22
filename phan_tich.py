"""Thống kê và phân nhóm khách hàng."""  # Docstring mô-đun phân tích
import pandas as pd  # Xử lý bảng
from scipy.stats import kruskal, chi2_contingency, mannwhitneyu  # Các phép kiểm định phi tham số & Chi-square

def tong_hop_don(du_lieu):  # Tổng hợp doanh thu theo đơn
    """Gộp các dòng sản phẩm thành 1 dòng cho mỗi đơn."""
    return du_lieu.groupby(["ma_don", "ma_khach", "nghe_nghiep", "thoi_gian_mua"],
                           as_index=False)["thanh_tien"].sum()

def tinh_rfm(du_lieu):  # Tính R, F, M và phân nhóm khách hàng
    """Chấm điểm R (gần đây), F (tần suất), M (tiền) từ 1 đến 5."""
    moc = du_lieu["thoi_gian_mua"].max()  # Mốc thời gian tham chiếu (giao dịch mới nhất)
    r = du_lieu.groupby("ma_khach").agg(cuoi=("thoi_gian_mua", "max"),  # Ngày mua cuối cùng
        F=("ma_don", "nunique"), M=("thanh_tien", "sum"))  # Tần suất đơn và tổng chi
    r["R"] = (moc - r.pop("cuoi")).dt.days  # số ngày từ lần mua cuối
    diem = lambda cot: (cot.rank(pct=True) * 5).apply(lambda x: max(1, int(-(-x // 1))))  # Quy đổi percentile sang 1-5
    r["diem_R"], r["diem_F"], r["diem_M"] = 6 - diem(r["R"]), diem(r["F"]), diem(r["M"])  # Đảo chiều R (ít ngày = điểm cao)
    def nhom(x):  # Quy tắc gán nhãn phân khúc RFM
        if x.diem_R >= 4 and x.diem_F >= 4 and x.diem_M >= 4: return "VIP"
        if x.diem_R <= 2 and x.diem_F >= 3: return "Sắp rời bỏ"
        if x.diem_R >= 4 and x.diem_F <= 2: return "Mới / mua lại"
        if x.diem_R <= 2: return "Ít gắn bó"
        return "Thông thường"
    r["nhom"] = r.apply(nhom, axis=1)  # Gán cột nhóm khách
    return r.reset_index()  # Đưa ma_khach về cột thường

def ho_so_khach(du_lieu):  # Tổng hợp hồ sơ ở mức khách hàng
    """Mỗi khách 1 dòng: tuổi, nghề, số lần mua, tổng chi, giá trị đơn trung bình."""
    don = du_lieu.groupby(["ma_khach", "ma_don"], as_index=False).agg(  # Gộp từng đơn trước
        tien=("thanh_tien", "sum"), tuoi=("tuoi", "first"), nghe=("nghe_nghiep", "first"))
    return don.groupby("ma_khach").agg(tuoi=("tuoi", "median"),  # Gộp từng khách
        nghe=("nghe", lambda x: x[x != "Khác"].mode().iat[0] if (x != "Khác").any() else "Khác"),  # Nghề phổ biến nhất
        so_lan_mua=("ma_don", "count"), tong_chi=("tien", "sum"), don_trung_binh=("tien", "mean"))

def kiem_dinh(du_lieu):  # Chạy 3 kiểm định thống kê chính
    """Kiểm tra mối liên hệ có ý nghĩa thống kê không (p < 0.05 là có)."""
    don = du_lieu.groupby("ma_don").agg(tien=("thanh_tien", "sum"),  # Tổng hợp theo đơn
        nghe=("nghe_nghiep", lambda x: x.mode().iat[0]), tg=("thoi_gian_mua", "first"))
    buoi = pd.cut(don.tg.dt.hour, [-1, 11, 16, 23], labels=["Sáng", "Chiều", "Tối"])  # Phân buổi trong ngày
    cuoi = don.tg.dt.dayofweek >= 5  # Cờ đánh dấu cuối tuần
    ket_qua = [  # Danh sách kết quả p-value
        ("Nghề và giá trị đơn", "Kruskal-Wallis", kruskal(*[g.tien for _, g in don.groupby("nghe")]).pvalue),
        ("Nghề và buổi mua", "Chi bình phương", chi2_contingency(pd.crosstab(don.nghe, buoi)).pvalue),
        ("Cuối tuần và giá trị đơn", "Mann-Whitney", mannwhitneyu(don.tien[cuoi], don.tien[~cuoi]).pvalue)]
    b = pd.DataFrame(ket_qua, columns=["Mối liên hệ", "Phép kiểm định", "p"])  # Tạo bảng kết quả
    b["Kết luận"] = b.p.map(lambda p: "Có liên hệ" if p < 0.05 else "Chưa đủ bằng chứng")  # Kết luận theo alpha=0.05
    b["p"] = b.p.map(lambda p: f"{p:.3g}")  # Định dạng gọn p-value
    return b