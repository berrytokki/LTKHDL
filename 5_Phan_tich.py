"""Thống kê, mối liên hệ và RFM."""
import pandas as pd  # Nhập thư viện Pandas để xử lý bảng và phân nhóm độ tuổi
import streamlit as st  # Nhập thư viện Streamlit để dựng giao diện trang web
from xu_ly.giao_dien import ke_soc, tieu_de, so_lieu, ve  # Nhập các hàm giao diện dùng chung
from xu_ly.nhan import NHAN  # Nhập từ điển nhãn tiếng Việt có dấu
import plotly.express as px  # Nhập Plotly Express để vẽ các biểu đồ phân tích chi tiết
from xu_ly.co_so_du_lieu import tai_du_lieu  # Nhập hàm tải dữ liệu từ cơ sở dữ liệu MySQL
from xu_ly.phan_tich import tong_hop_don, tinh_rfm, ho_so_khach, kiem_dinh  # Nhập các hàm phân tích thống kê
from xu_ly.ve_bieu_do import ve_tan_suat_chi_tieu, ve_phan_bo_don, ve_gio_mua, ve_don_theo_nghe  # Nhập các hàm biểu đồ có sẵn

# Khai báo bảng màu chuẩn khớp với báo cáo Word: Nâu đậm, Xanh xám, Vàng bơ, Xanh nhạt
MAU_CHUAN = ["#432F2E", "#7A99B1", "#E8C566", "#C4DAE8", "#432F2E", "#7A99B1", "#E8C566", "#C4DAE8", "#432F2E", "#7A99B1"]

tieu_de("Phân tích hành vi mua sắm", "Theo tần suất, giá trị đơn hàng, thời gian mua sắm và nghề nghiệp")  # Vẽ banner tiêu đề
d = tai_du_lieu()  # Đọc toàn bộ dữ liệu bán hàng từ MySQL
if d.empty:  # Kiểm tra nếu bảng dữ liệu đang trống thì hiện cảnh báo và dừng trang
    st.warning("Chưa có dữ liệu.")
    st.stop()

don = tong_hop_don(d)  # Gộp các dòng sản phẩm lẻ thành 1 dòng tổng tiền cho mỗi đơn hàng
so_lieu([  # Hiển thị 3 thẻ KPI tổng quan ở đầu trang
    ("Số đơn", f"{len(don):,}"),
    ("Số khách", don.ma_khach.nunique()),
    ("Đơn trung bình", f"{don.thanh_tien.mean():,.0f} đ")
])

# Chia giao diện thành 8 thẻ (tabs) tương ứng với các nội dung phân tích trong Chương 5
tan_suat, gia_tri, thoi_gian, nghe_nghiep, gioi_tuoi, san_pham, lien_he, nhom = st.tabs([
    "Tần suất", "Giá trị đơn hàng", "Thời gian mua sắm", "Nghề nghiệp",
    "Giới tính và độ tuổi", "Sản phẩm và địa điểm", "Mối liên hệ", "Nhóm khách (RFM)"
])

kh = ho_so_khach(d)  # Tạo bảng hồ sơ tổng hợp cho từng khách hàng
theo_nghe = don.groupby("nghe_nghiep").agg(  # Gom nhóm đơn hàng theo nghề nghiệp để tính số đơn, số khách và đơn trung bình
    so_don=("ma_don", "count"),
    so_khach=("ma_khach", "nunique"),
    don_trung_binh=("thanh_tien", "mean")
)
theo_nghe["tan_suat"] = theo_nghe.so_don / theo_nghe.so_khach  # Tính tần suất mua trung bình mỗi khách theo từng nghề

with tan_suat:  # Tab 1: Phân tích tần suất mua sắm (Hình 5.1)
    so_lieu([("Lần mua trung bình mỗi khách", f"{kh.so_lan_mua.mean():.1f}"), ("Khách mua nhiều nhất", f"{kh.so_lan_mua.max()} lần")])
    fig_ts = px.histogram(  # Vẽ biểu đồ phân bố số lần mua với màu xanh xám #7A99B1 giống Hình 5.1
        kh, x="so_lan_mua", color_discrete_sequence=["#7A99B1"],
        labels=NHAN, title="Phân bố số lần mua của khách hàng"
    )
    fig_ts.update_traces(xbins=dict(size=1), marker_line_color="#FFFFFF", marker_line_width=1.5,
                         hovertemplate="Số lần mua: %{x}<br>Số khách: %{y}<extra></extra>")
    fig_ts.update_layout(plot_bgcolor="#FFFFFF", paper_bgcolor="#FFFFFF", xaxis=dict(dtick=1))
    fig_ts.update_yaxes(title_text="Số khách")
    ve(fig_ts)
    st.write(f"Một nửa số khách mua không quá **{kh.so_lan_mua.median():.0f} lần**.")

with gia_tri:  # Tab 2: Phân tích giá trị đơn hàng (Hình 5.3)
    so_lieu([("Trung bình", f"{don.thanh_tien.mean():,.0f} đ"), ("Trung vị", f"{don.thanh_tien.median():,.0f} đ"),
             ("Lớn nhất", f"{don.thanh_tien.max():,.0f} đ")])
    ve(ve_phan_bo_don(d))  # Gọi hàm vẽ Histogram từ file ve_bieu_do.py
with thoi_gian:  # Tab 3: Phân tích thời gian mua sắm (Hình 5.4)
    loai = don.thoi_gian_mua.dt.dayofweek.map(lambda x: "Cuối tuần" if x >= 5 else "Ngày thường")  # Phân loại ngày thường / cuối tuần
    tb = don.groupby(loai)["thanh_tien"].mean()  # Tính giá trị đơn trung bình theo 2 loại ngày
    so_lieu([(f"Đơn trung bình {ten.lower()}", f"{gt:,.0f} đ") for ten, gt in tb.items()])
    ve(ve_gio_mua(d))  # Gọi hàm vẽ Heatmap từ file ve_bieu_do.py
    st.write(f"Giờ có nhiều đơn nhất là **{don.thoi_gian_mua.dt.hour.mode().iat[0]} giờ**.")

with nghe_nghiep:  # Tab 4: Phân tích theo nghề nghiệp (Hình 5.6)
    st.dataframe(ke_soc(theo_nghe.round(1).rename(index=NHAN).rename_axis("Nghề nghiệp")), column_config=NHAN)
    ve(ve_don_theo_nghe(d))  # Gọi hàm vẽ Boxplot từ file ve_bieu_do.py
    st.write(f"Nhóm mua thường xuyên nhất: **{theo_nghe.tan_suat.idxmax()}**. "
             f"Nhóm có đơn trung bình cao nhất: **{theo_nghe.don_trung_binh.idxmax()}**.")

with gioi_tuoi:  # Tab 5: Phân tích theo giới tính và độ tuổi (Hình 5.7 & 5.8)
    ct = d.groupby("ma_don", as_index=False).agg(gioi_tinh=("gioi_tinh", "first"), tuoi=("tuoi", "first"), tien=("thanh_tien", "sum"))
    ct["do_tuoi"] = pd.cut(ct.tuoi, [15, 24, 34, 44, 54, 80], labels=["16-24", "25-34", "35-44", "45-54", "55-80"]).astype(str)
    for cot, ten in [("gioi_tinh", "Giới tính"), ("do_tuoi", "Độ tuổi")]:  # Lặp vẽ lần lượt 2 biểu đồ Giới tính và Độ tuổi
        t = ct.groupby(cot, as_index=False).agg(so_don=("tien", "count"), don_tb=("tien", "mean"))
        t["nghin"] = t["don_tb"] / 1e3  # Quy đổi đơn trung bình sang nghìn đồng
        fig_gt = px.bar(  # Vẽ biểu đồ cột có màu chuẩn và gắn số trên đỉnh cột
            t, x=cot, y="nghin", color=cot, text=t["nghin"].map(lambda x: f"{x:.0f}"),
            color_discrete_sequence=MAU_CHUAN, labels={cot: ten, "nghin": "Nghìn đồng"},
            title=f"Đơn trung bình theo {ten.lower()}"        
        )
        fig_gt.update_traces(textposition="outside", cliponaxis=False)
        fig_gt.update_layout(showlegend=False, plot_bgcolor="#FFFFFF", paper_bgcolor="#FFFFFF")
        ve(fig_gt)
        st.dataframe(ke_soc(t.drop(columns="nghin").round(0).rename(columns={cot: ten, "so_don": "Số đơn", "don_tb": "Đơn trung bình"})), hide_index=True)

with san_pham:  # Tab 6: Phân tích sản phẩm và địa điểm (Hình 5.10 & 5.11)
    sp = d.groupby("ten_san_pham", as_index=False).agg(doanh_thu=("thanh_tien", "sum")).sort_values("doanh_thu", ascending=False)
    sp["trieu"] = sp["doanh_thu"] / 1e6  # Quy đổi doanh thu sản phẩm sang triệu đồng
    fig_sp = px.bar(  # Vẽ biểu đồ cột doanh thu theo sản phẩm xếp giảm dần
        sp, x="ten_san_pham", y="trieu", color="ten_san_pham", text=sp["trieu"].map(lambda x: f"{x:.1f}"),
        color_discrete_sequence=MAU_CHUAN, labels={"ten_san_pham": "Sản phẩm", "trieu": "Triệu đồng"},
        title="Doanh thu theo sản phẩm"
            )
    fig_sp.update_traces(textposition="outside", cliponaxis=False)
    fig_sp.update_layout(showlegend=False, plot_bgcolor="#FFFFFF", paper_bgcolor="#FFFFFF")
    ve(fig_sp)
    st.write(f"Sản phẩm bán chạy nhất theo doanh thu: **{sp.iloc[0].ten_san_pham}**.")

    cn = d.groupby("chi_nhanh", as_index=False).thanh_tien.sum()  # Tính tổng doanh thu theo từng chi nhánh
    cn["trieu"] = cn["thanh_tien"] / 1e6  # Quy đổi doanh thu chi nhánh sang triệu đồng
    fig_cn = px.bar(  # Vẽ biểu đồ cột doanh thu theo chi nhánh (Cầu Giấy, Hà Đông, Long Biên)
        cn, x="chi_nhanh", y="trieu", color="chi_nhanh", text=cn["trieu"].map(lambda x: f"{x:.1f}"),
        color_discrete_sequence=["#432F2E", "#7A99B1", "#E8C566"], labels={"chi_nhanh": "Chi nhánh", "trieu": "Triệu đồng"},
        title="Doanh thu theo chi nhánh"
    )
    fig_cn.update_traces(textposition="outside", cliponaxis=False)
    fig_cn.update_layout(showlegend=False, plot_bgcolor="#FFFFFF", paper_bgcolor="#FFFFFF")
    ve(fig_cn)

    don_dau = d.drop_duplicates("ma_don")  # Lọc mỗi đơn hàng 1 dòng để tính tỷ lệ phương thức thanh toán
    tt = (pd.crosstab(don_dau.nghe_nghiep, don_dau.phuong_thuc_thanh_toan, normalize="index") * 100).round(1)
    st.subheader("Tỷ lệ phương thức thanh toán theo nghề (%)")
    st.dataframe(ke_soc(tt.rename_axis("Nghề nghiệp").reset_index()), hide_index=True)

with lien_he:  # Tab 7: Ma trận tương quan và kiểm định thống kê (Hình 5.13)
    ve(px.imshow(
        kh.corr(numeric_only=True).round(2).rename(index=NHAN, columns=NHAN), text_auto=True,
        color_continuous_scale=["#FFFFFF", "#FEEFB8", "#C4DAE8", "#432F2E"], title="Ma trận tương quan"
    ))
    st.subheader("Kiểm định thống kê")
    st.dataframe(ke_soc(kiem_dinh(d)), hide_index=True)
    st.caption("Kết quả trên dữ liệu mô phỏng; có liên hệ không đồng nghĩa với quan hệ nhân quả.")

with nhom:  # Tab 8: Phân nhóm khách hàng theo mô hình RFM (Hình 5.14 & 5.15)
    rfm = tinh_rfm(d)  # Tính điểm R, F, M và phân nhóm khách hàng
    dem = rfm.nhom.value_counts().reset_index()  # Đếm số lượng khách hàng thuộc từng nhóm
    fig_rfm = px.bar(  # Vẽ biểu đồ cột số khách hàng theo nhóm RFM giống Hình 5.14
        dem, x="nhom", y="count", color="nhom", text="count",
        color_discrete_sequence=MAU_CHUAN, labels={"nhom": "Nhóm khách", "count": "Số khách"},
        title="Số khách hàng theo nhóm RFM"
    )
    fig_rfm.update_traces(textposition="outside", cliponaxis=False)
    fig_rfm.update_layout(showlegend=False, plot_bgcolor="#FFFFFF", paper_bgcolor="#FFFFFF")
    ve(fig_rfm)
    ve(ve_tan_suat_chi_tieu(rfm))  # Gọi hàm vẽ biểu đồ phân tán Scatter từ file ve_bieu_do.py
    st.dataframe(ke_soc(rfm), column_config=NHAN, hide_index=True)