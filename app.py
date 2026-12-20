import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Quản lý điểm sinh viên", layout="wide")
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

data = {
    "Ho_ten": ["An", "Bình", "Chi", "Dũng", "Hà", "Lan", "Minh", "Nam", "Phúc", "Trang"],
    "Chuyen_can": [8.5, 9.0, 7.0, 9.5, 8.0, 6.5, 9.0, 7.5, 8.0, 9.5],
    "Giua_ky": [7.5, 8.0, 6.0, 9.0, 7.0, 5.5, 8.5, 6.5, 7.5, 9.0],
    "Cuoi_ky": [7.8, 8.2, 6.8, 9.2, 7.2, 6.0, 8.6, 7.0, 7.4, 9.5],
}
df = pd.DataFrame(data)
df["Tong_ket"] = (0.2 * df["Chuyen_can"] + 0.3 * df["Giua_ky"] + 0.5 * df["Cuoi_ky"]).round(2)

def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    return "Yếu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

st.subheader("Bảng điểm lớp")
st.dataframe(
    df.rename(columns={
        "Ho_ten": "Họ tên",
        "Chuyen_can": "Chuyên cần",
        "Giua_ky": "Giữa kỳ",
        "Cuoi_ky": "Cuối kỳ",
        "Tong_ket": "Tổng kết",
        "Xep_loai": "Xếp loại",
    }),
    use_container_width=True,
    hide_index=True,
)

diem_tb = df["Tong_ket"].mean()
sv_max = df.loc[df["Tong_ket"].idxmax()]
sv_min = df.loc[df["Tong_ket"].idxmin()]
so_dat = int((df["Tong_ket"] >= 5.0).sum())

c1, c2, c3, c4 = st.columns(4)
c1.metric("Điểm TB lớp", f"{diem_tb:.2f}")
c2.metric("Cao nhất", f"{sv_max['Ho_ten']} ({sv_max['Tong_ket']})")
c3.metric("Thấp nhất", f"{sv_min['Ho_ten']} ({sv_min['Tong_ket']})")
c4.metric("Số SV đạt", f"{so_dat}/{len(df)}")

st.divider()

st.subheader("Tra cứu chi tiết sinh viên")
sv_chon = st.selectbox("Chọn sinh viên", df["Ho_ten"].tolist())
row = df[df["Ho_ten"] == sv_chon].iloc[0]

s1, s2, s3, s4, s5 = st.columns(5)
s1.metric("Chuyên cần", row["Chuyen_can"])
s2.metric("Giữa kỳ", row["Giua_ky"])
s3.metric("Cuối kỳ", row["Cuoi_ky"])
s4.metric("Tổng kết", row["Tong_ket"])
s5.metric("Xếp loại", row["Xep_loai"])

st.divider()

st.subheader("Biểu đồ điểm tổng kết")
df_chart = df.sort_values("Ho_ten", ascending=False)
fig, ax = plt.subplots(figsize=(8, 4.5))
ax.barh(df_chart["Ho_ten"], df_chart["Tong_ket"])
ax.set_title("Điểm tổng kết của 10 sinh viên")
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Sinh viên")
ax.set_xlim(0, 10)
ax.grid(axis="x", linestyle="--", alpha=0.4)
st.pyplot(fig)

st.markdown(
    "<p style='font-size: 12px; color: gray; text-align: center;'>Người tạo: PHAM NGUYEN NHU HA MSSV:051308004068
    unsafe_allow_html=True,
)
