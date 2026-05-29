# bố cục 
from requests import options

import streamlit as st

#side bar
with st.sidebar:
    st.title("Bộ lọc")
    option = st.selectbox("Chọn ngành", options)

# cột
col1, col2 = st.columns(2)

with col1:
    st.metric("Sinh viên", 100)

with col2:
    st.metric("Giảng viên", 20)

#expander
with st.expander("Xem chi tiết"):
    st.write("Thông tin chi tiết...")

#tabs

tab1, tab2 = st.tabs(["Tab 1", "Tab 2"])

progress = st.progress(0)

for i in range(100):
    progress.progress(i + 1)