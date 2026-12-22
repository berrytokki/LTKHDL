"""Các hàm vẽ biểu đồ bằng Plotly (7 loại) - đồng bộ với báo cáo Word."""
import plotly.express as px  # Nhập thư viện Plotly Express (viết tắt là px) để vẽ nhanh biểu đồ tương tác
from xu_ly.nhan import NHAN  # Nhập từ điển NHAN để tự động đổi tên cột không dấu thành tiếng Việt có dấu
import xu_ly.giao_dien  # Nhập module giao_dien để kích hoạt template màu sắc chung
from xu_ly.phan_tich import tong_hop_don  # Nhập hàm tong_hop_don để gộp các dòng sản phẩm thành từng đơn hàng

# Khai báo bảng màu chuẩn khớp với báo cáo Word: Nâu đậm, Xanh xám, Vàng bơ, Xanh nhạt
BANG_MAU = ["#432F2E", "#7A99B1", "#E8C566", "#C4DAE8", "#432F2E", "#7A99B1", "#E8C566"]

def _ap_dung_khung(fig, co_chu_thich=True):  # Hàm dùng chung để định dạng khung, phông chữ và lề cho mọi biểu đồ
    fig.update_layout(  # Cập nhật bố cục tổng thể của biểu đồ
        showlegend=co_chu_thich,  # Bật (True) hoặc tắt (False) bảng chú thích màu bên cạnh biểu đồ
        font=dict(color="#432F2E"),  # Đặt màu chữ mặc định là nâu đậm
        title=dict(font=dict(size=17, color="#432F2E")),  # Đặt cỡ chữ 17 và màu nâu đậm cho tiêu đề
        plot_bgcolor="#FFFFFF",  # Đặt nền vùng vẽ bên trong trục là màu trắng
        paper_bgcolor="#FFFFFF",  # Đặt nền khung giấy bên ngoài là màu trắng
        margin=dict(t=56, r=24, b=48, l=52),  # Căn lề trên, phải, dưới, trái để nhãn số không bị cắt
    )
    return fig  # Trả về biểu đồ đã định dạng hoàn chỉnh

def ve_doanh_thu_danh_muc(d):  # Hàm 1: Vẽ biểu đồ cột doanh thu theo danh mục (khớp Hình 5.9 trong Word)
    t = (  # Tạo bảng dữ liệu t đã tính tổng và sắp xếp
        d.groupby("danh_muc", as_index=False)["thanh_tien"]  # Gom nhóm dữ liệu theo cột 'danh_muc' và lấy cột 'thanh_tien'
        .sum()  # Tính tổng doanh thu của từng danh mục
        .sort_values("thanh_tien", ascending=False)  # Sắp xếp doanh thu giảm dần từ lớn đến bé
    )
    t["trieu"] = t["thanh_tien"] / 1e6  # Quy đổi doanh thu sang đơn vị triệu đồng (chia 1.000.000)
    fig = px.bar(  # Khởi tạo biểu đồ cột
        t,  # Truyền bảng dữ liệu t vào biểu đồ
        x="danh_muc",  # Trục ngang X hiển thị tên danh mục
        y="trieu",  # Trục dọc Y hiển thị doanh thu triệu đồng
        color="danh_muc",  # Tô mỗi danh mục một màu khác nhau
        text=t["trieu"].map(lambda x: f"{x:.1f}"),  # Tạo nhãn số làm tròn 1 chữ số thập phân (vd: 435.0)
        color_discrete_sequence=BANG_MAU,  # Sử dụng bảng màu chuẩn của nhóm
        labels={"danh_muc": "Danh mục", "trieu": "Triệu đồng"},  # Đặt nhãn tiếng Việt cho 2 trục
        title="Doanh thu theo danh mục",  # Đặt tiêu đề biểu đồ
    )
    fig.update_traces(  # Tùy chỉnh hiển thị của các cột
        marker_line_width=0,  # Xóa viền quanh cột
        textposition="outside",  # Đặt con số doanh thu nằm phía trên đỉnh mỗi cột
        cliponaxis=False,  # Cho phép số trên cột cao nhất hiển thị đầy đủ không bị khung cắt mất
    )
    return _ap_dung_khung(fig, co_chu_thich=False)  # Áp dụng khung chuẩn và tắt chú thích thừa

def ve_doanh_thu_thang(d):  # Hàm 2: Vẽ biểu đồ đường doanh thu theo tháng T1 -> T11 (khớp Hình 5.5 trong Word)
    t = d.groupby(d["thoi_gian_mua"].dt.month)["thanh_tien"].sum().reset_index()  # Tách tháng (1-11), tính tổng tiền từng tháng
    t["thang"] = "T" + t["thoi_gian_mua"].astype(str)  # Ghép chữ "T" vào trước số tháng thành "T1", "T2"...
    t["trieu"] = t["thanh_tien"] / 1e6  # Quy đổi doanh thu sang đơn vị triệu đồng
    fig = px.line(  # Khởi tạo biểu đồ đường
        t,  # Truyền bảng dữ liệu theo tháng
        x="thang",  # Trục ngang X hiển thị các tháng T1 -> T11
        y="trieu",  # Trục dọc Y hiển thị doanh thu triệu đồng
        markers=True,  # Hiển thị chấm tròn đánh dấu tại từng mốc tháng
        text=t["trieu"].map(lambda x: f"{x:.1f}"),  # Hiển thị số doanh thu làm tròn 1 số lẻ tại mỗi điểm
        labels={"thang": "Tháng", "trieu": "Triệu đồng"},  # Đặt nhãn tiếng Việt cho 2 trục
        title="Doanh thu theo tháng (năm 2026)",  # Đặt tiêu đề biểu đồ
    )
    fig.update_traces(  # Tùy chỉnh nét đường và chấm tròn
        line=dict(color="#432F2E", width=3.5),  # Đường nối màu nâu đậm, dày 3.5px
        marker=dict(color="#C4DAE8", size=9, line=dict(width=1.8, color="#432F2E")),  # Điểm tròn xanh nhạt, cỡ 9px, viền nâu đậm
        textposition="top center",  # Đặt nhãn số nằm chính giữa phía trên mỗi điểm tròn
        cliponaxis=False,  # Không cắt mất số liệu nếu điểm nằm sát mép trên
    )
    fig.update_yaxes(range=[75, 117])  # Giới hạn trục dọc từ 75 đến 117 triệu để nhìn rõ biến động
    return _ap_dung_khung(fig, co_chu_thich=False)  # Áp dụng khung chuẩn, tắt chú thích thừa

def ve_thanh_toan(d):  # Hàm 3: Vẽ biểu đồ tròn khuyết tỷ trọng phương thức thanh toán (khớp Hình 5.12 trong Word)
    t = d.drop_duplicates("ma_don")  # Lọc bỏ dòng trùng mã đơn để mỗi đơn hàng chỉ đếm 1 lần thanh toán
    fig = px.pie(  # Khởi tạo biểu đồ tròn
        t,  # Truyền bảng đơn hàng duy nhất
        names="phuong_thuc_thanh_toan",  # Chia miếng bánh theo cột phương thức thanh toán
        color_discrete_sequence=BANG_MAU,  # Tô màu các miếng bánh theo bảng màu chuẩn
        labels=NHAN,  # Dùng từ điển NHAN đổi tên hiển thị sang tiếng Việt
        title="Phương thức thanh toán",  # Đặt tiêu đề biểu đồ
        hole=0.45,  # Khoét lỗ rỗng ở tâm bán kính 45% để tạo biểu đồ Donut
    )
    fig.update_traces(  # Tùy chỉnh hiển thị trên từng miếng bánh
        textinfo="percent+label",  # Hiển thị cả phần trăm và tên phương thức ngay trong miếng bánh
        marker=dict(line=dict(color="#FFFFFF", width=2)),  # Kẻ viền trắng dày 2px ngăn cách các miếng bánh
    )
    return _ap_dung_khung(fig, co_chu_thich=True)  # Áp dụng khung chuẩn và bật bảng chú thích bên phải

def ve_phan_bo_don(d):  # Hàm 4: Vẽ biểu đồ tần suất (Histogram) phân bố giá trị đơn (khớp Hình 5.3 trong Word)
    don = tong_hop_don(d).copy()  # Gộp các dòng sản phẩm thành tổng tiền từng đơn hàng và tạo bản sao
    don["nghin"] = don["thanh_tien"] / 1e3  # Quy đổi giá trị đơn sang đơn vị nghìn đồng (chia 1.000)
    fig = px.histogram(  # Khởi tạo biểu đồ Histogram
        don,  # Truyền bảng đơn hàng đã gộp
        x="nghin",  # Trục ngang X chia các khoảng giá trị đơn (nghìn đồng)
        nbins=30,  # Chia dữ liệu thành khoảng 30 cột
        color_discrete_sequence=["#C4DAE8"],  # Tô các cột bằng màu xanh nhạt
        labels={"nghin": "Giá trị đơn (nghìn đồng)"},  # Đặt nhãn tiếng Việt cho trục X
        title="Phân bố giá trị đơn hàng",  # Đặt tiêu đề biểu đồ
    )
    fig.update_traces(  # Tùy chỉnh viền cột và khung thông tin khi rê chuột
        marker_line_color="#432F2E",  # Kẻ viền nâu đậm quanh từng cột
        marker_line_width=1,  # Độ dày viền 1px
        hovertemplate="Giá trị đơn: %{x} nghìn đồng<br>Số đơn: %{y}<extra></extra>",  # Định dạng thông tin khi di chuột vào
    )
    fig.update_yaxes(title_text="Số đơn")  # Đặt tên trục dọc Y là "Số đơn"
    return _ap_dung_khung(fig, co_chu_thich=False)  # Áp dụng khung chuẩn, tắt chú thích thừa

def ve_don_theo_nghe(d):  # Hàm 5: Vẽ biểu đồ hộp (Boxplot) giá trị đơn theo nghề (khớp Hình 5.6 trong Word)
    don = tong_hop_don(d).copy()  # Gộp dữ liệu theo từng đơn hàng
    don["nghin"] = don["thanh_tien"] / 1e3  # Quy đổi giá trị đơn sang đơn vị nghìn đồng
    thu_tu = (  # Lấy danh sách nghề xếp giảm dần theo giá trị trung vị (median)
        don.groupby("nghe_nghiep")["nghin"]  # Gom nhóm đơn theo nghề nghiệp
        .median()  # Tính giá trị trung vị của mỗi nghề
        .sort_values(ascending=False)  # Sắp xếp trung vị từ cao xuống thấp
        .index.tolist()  # Xuất ra danh sách tên nghề theo thứ tự giảm dần
    )
    fig = px.box(  # Khởi tạo biểu đồ hộp
        don,  # Truyền bảng đơn hàng
        x="nghe_nghiep",  # Trục ngang X hiển thị tên các nghề nghiệp
        y="nghin",  # Trục dọc Y hiển thị giá trị đơn (nghìn đồng)
        color="nghe_nghiep",  # Tô mỗi hộp nghề nghiệp một màu
        category_orders={"nghe_nghiep": thu_tu},  # Ép trục X sắp xếp đúng thứ tự giảm dần từ trái qua phải
        color_discrete_sequence=BANG_MAU,  # Dùng bảng màu chuẩn của nhóm
        labels={"nghe_nghiep": "Nghề nghiệp", "nghin": "Nghìn đồng"},  # Đặt nhãn tiếng Việt cho 2 trục
        title="Giá trị đơn hàng theo nghề nghiệp",  # Đặt tiêu đề biểu đồ
    )
    return _ap_dung_khung(fig, co_chu_thich=False)  # Áp dụng khung chuẩn, tắt chú thích thừa

def ve_gio_mua(d):  # Hàm 6: Vẽ biểu đồ nhiệt (Heatmap) số đơn theo Thứ và Giờ (khớp Hình 5.4 trong Word)
    t = tong_hop_don(d)  # Gộp dữ liệu theo từng đơn hàng để không đếm trùng đơn
    b = t.assign(thu=t.thoi_gian_mua.dt.dayofweek, gio=t.thoi_gian_mua.dt.hour)  # Tách thêm cột thứ (0-6) và giờ (0-23)
    b = b.pivot_table(  # Xoay bảng thành ma trận 2 chiều
        index="thu", columns="gio", values="ma_don", aggfunc="count", fill_value=0  # Hàng là Thứ, cột là Giờ, đếm số đơn, ô trống điền 0
    )
    b.index = b.index.map(dict(enumerate(["T2", "T3", "T4", "T5", "T6", "T7", "CN"])))  # Đổi số 0..6 thành nhãn T2..CN
    fig = px.imshow(  # Khởi tạo biểu đồ nhiệt từ ma trận b
        b,  # Truyền ma trận đếm số đơn
        color_continuous_scale=["#FFFFFF", "#FEEFB8", "#C4DAE8", "#432F2E"],  # Thang màu chuyển từ trắng -> vàng -> xanh -> nâu đậm
        aspect="auto",  # Co giãn ô vuông tự động cho vừa chiều rộng khung web
        labels={"x": "Giờ", "y": "Thứ", "color": "Số đơn"},  # Đặt nhãn tiếng Việt cho các trục và thang màu
        title="Số đơn theo thứ và giờ",  # Đặt tiêu đề biểu đồ
    )
    return _ap_dung_khung(fig, co_chu_thich=True)  # Áp dụng khung chuẩn và hiện thanh thang màu bên phải

def ve_tan_suat_chi_tieu(rfm):  # Hàm 7: Vẽ biểu đồ phân tán (Scatter) số lần mua và tổng chi tiêu (khớp Hình 5.15 trong Word)
    r = rfm.copy()  # Tạo bản sao bảng phân tích RFM
    r["trieu"] = r["M"] / 1e6  # Quy đổi cột tổng chi tiêu (M) sang đơn vị triệu đồng
    fig = px.scatter(  # Khởi tạo biểu đồ phân tán
        r,  # Truyền bảng dữ liệu khách hàng RFM
    x="F",  # Trục ngang X là tần suất mua hàng (số lần mua F)
    y="trieu",  # Trục dọc Y là tổng chi tiêu (triệu đồng)
    color="nhom",  # Tô màu các chấm tròn theo từng nhóm khách hàng (VIP, Thông thường...)
    color_discrete_sequence=BANG_MAU,  # Dùng bảng màu chuẩn của nhóm
    labels={  # Đổi nhãn hiển thị sang tiếng Việt
    "F": "Số lần mua (F)",
    "trieu": "Tổng chi, triệu đồng (M)",
    "nhom": "Nhóm khách",
}, 
title="Tần suất mua và tổng chi tiêu",  # Đặt tiêu đề biểu đồ
)
    fig.update_traces(  # Tùy chỉnh kích thước và viền của các chấm tròn
        marker=dict(size=9, opacity=0.92, line=dict(width=1, color="#432F2E"))  # Chấm tròn cỡ 9px, có viền nâu đậm dày 1px
)
    return _ap_dung_khung(fig, co_chu_thich=True)  # Áp dụng khung chuẩn và bật hộp chú thích nhóm khách
