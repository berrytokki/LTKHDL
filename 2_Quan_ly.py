"""Tìm kiếm, lọc, thêm, sửa, xóa."""  # Docstring trang quản lý
import streamlit as st  # Giao diện Streamlit
from xu_ly.giao_dien import ke_soc  # Kẻ sọc bảng
from xu_ly.giao_dien import tieu_de, so_lieu  # Banner & KPI
from xu_ly.nhan import NHAN  # Nhãn cột tiếng Việt
import unicodedata  # Chuẩn hóa Unicode bỏ dấu tiếng Việt
from xu_ly.co_so_du_lieu import tai_du_lieu, them_dong, sua_dong, xoa_dong, kiem_tra  # Hàm CRUD MySQL

# --- Tìm kiếm không phân biệt hoa thường và dấu tiếng Việt ---
def bo_dau(chuoi):
    """'Cầu Giấy' -> 'cau giay'."""
    chuoi = str(chuoi).replace("đ", "d").replace("Đ", "D")  # Chuẩn hóa chữ đ/Đ
    chuoi = unicodedata.normalize("NFD", chuoi)  # Tách dấu khỏi ký tự gốc
    return "".join(k for k in chuoi if unicodedata.category(k) != "Mn").lower()  # Bỏ dấu & viết thường

def tim(bang, tu_khoa, cot="tat_ca"):
    """Giữ các dòng chứa MỌI từ trong từ khóa (cách nhau bằng dấu cách). cot='id' thì khớp đúng số."""
    tu_khoa = tu_khoa.strip()
    if not tu_khoa:
        return bang
    if cot == "id":
        return bang[bang["id"].astype(str) == tu_khoa]  # Khớp chính xác ID
    cac_cot = list(bang.columns) if cot == "tat_ca" else [cot]  # Chọn phạm vi cột tìm
    kho = bang[cac_cot].astype(str).agg(" ".join, axis=1).map(bo_dau)  # Ghép & bỏ dấu
    dat = kho.map(lambda dong: all(t in dong for t in bo_dau(tu_khoa).split()))  # Khớp đủ mọi từ khóa
    return bang[dat]

tieu_de("Quản lý", "Tìm kiếm, thêm, sửa và xóa dữ liệu")  # Banner trang
d = tai_du_lieu()  # Tải dữ liệu từ MySQL
if d.empty:  # Dừng nếu bảng rỗng
    st.warning("Chưa có dữ liệu.")
    st.stop()
st.subheader("1. Tìm kiếm và lọc")  # Khu vực tìm kiếm & lọc
with st.container(border=True):
    c1, c2 = st.columns([1, 2])
    cot = c1.selectbox("Tìm theo", ["tat_ca"] + list(d.columns),
                       format_func=lambda c: "Tất cả các cột" if c == "tat_ca" else NHAN.get(c, c))
    tu = c2.text_input("Từ khóa", placeholder="Gõ có dấu hay không dấu đều được; nhiều từ cách nhau bằng dấu cách")
    a, b, c = st.columns(3)
    nghe = a.multiselect("Nghề nghiệp", sorted(d.nghe_nghiep.unique()), placeholder="Tất cả")
    danh_muc = b.multiselect("Danh mục", sorted(d.danh_muc.unique()), placeholder="Tất cả")
    khoang = c.date_input("Khoảng ngày", (d.thoi_gian_mua.min().date(), d.thoi_gian_mua.max().date()))
    with st.expander("Lọc thêm"):  # Bộ lọc nâng cao
        e1, e2, e3 = st.columns(3)
        gioi = e1.multiselect("Giới tính", sorted(d.gioi_tinh.unique()), placeholder="Tất cả")
        chi_nhanh = e2.multiselect("Chi nhánh", sorted(d.chi_nhanh.unique()), placeholder="Tất cả")
        thanh_toan = e3.multiselect("Thanh toán", sorted(d.phuong_thuc_thanh_toan.unique()), placeholder="Tất cả")
        tuoi = st.slider("Độ tuổi", int(d.tuoi.min()), int(d.tuoi.max()), (int(d.tuoi.min()), int(d.tuoi.max())))
        tien_max = int(d.thanh_tien.max())
        tien = st.slider("Thành tiền (đ)", 0, tien_max, (0, tien_max), step=10000)
kq = tim(d, tu, cot)  # Áp dụng tìm kiếm từ khóa
for ten_cot, chon in [("nghe_nghiep", nghe), ("danh_muc", danh_muc), ("gioi_tinh", gioi),  # Áp dụng bộ lọc nhiều lựa chọn
                      ("chi_nhanh", chi_nhanh), ("phuong_thuc_thanh_toan", thanh_toan)]:
    if chon:
        kq = kq[kq[ten_cot].isin(chon)]
kq = kq[kq.tuoi.between(*tuoi) & kq.thanh_tien.between(*tien)]  # Lọc theo tuổi và thành tiền
if len(khoang) == 2:
    kq = kq[kq.thoi_gian_mua.dt.date.between(*khoang)]  # Lọc theo khoảng ngày

st.subheader("2. Kết quả")  # Khu vực hiển thị kết quả lọc
so_lieu([("Số dòng", f"{len(kq):,}"), ("Số đơn", f"{kq.ma_don.nunique():,}"), ("Tổng tiền", f"{kq.thanh_tien.sum():,.0f} đ")])
st.dataframe(ke_soc(kq), column_config=NHAN, hide_index=True)
st.download_button("Tải kết quả tìm kiếm (CSV)", kq.to_csv(index=False).encode("utf-8-sig"), "ket_qua_tim_kiem.csv")

st.subheader("3. Thay đổi dữ liệu")  # Khu vực CRUD
them, sua = st.tabs(["Thêm dòng", "Sửa hoặc xóa"])
with them:  # Tab thêm dòng mới
    moi = st.data_editor(d.tail(1).drop(columns=["id", "thanh_tien"]), column_config=NHAN, hide_index=True, key="them")
    if st.button("Thêm", type="primary"):
        dong = moi.iloc[0].to_dict()
        loi = kiem_tra(dong)  # Kiểm tra hợp lệ & tính thành tiền
        if loi:
            st.error(loi)
        else:
            them_dong(dong)
            st.success("Đã thêm.")
with sua:  # Tab sửa hoặc xóa theo id
    ma = int(st.number_input("id của dòng", min_value=1, value=int(d.id.iloc[0]), step=1))
    chon = d[d.id == ma]
    if chon.empty:
        st.warning("Không có id này.")
    else:
        moi = st.data_editor(chon.drop(columns=["id", "thanh_tien"]), column_config=NHAN, hide_index=True, key=f"sua{ma}")
        dong_y = st.checkbox("Tôi chắc chắn muốn thay đổi")  # Cờ xác nhận an toàn trước khi sửa/xóa
        if st.button("Cập nhật", type="primary", disabled=not dong_y):
            dong = moi.iloc[0].to_dict()
            loi = kiem_tra(dong)
            if loi:
                st.error(loi)
            else:
                sua_dong(ma, dong)
                st.success("Đã cập nhật.")
        if st.button("Xóa", disabled=not dong_y):
            xoa_dong(ma)
            st.success("Đã xóa.")