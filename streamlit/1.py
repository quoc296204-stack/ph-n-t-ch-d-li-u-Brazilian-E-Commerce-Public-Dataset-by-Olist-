import streamlit as st 
import pandas as pd 
import numpy as np
df = pd.DataFrame({
    'first column': [1, 2, 3, 4],
    'second column': [10, 20, 30, 40]
})
# bảng động thay đổi được 
st.write(df)
# bảng tĩnh 

st.table(df)

# tạo bảng ngẫu nghiên 
df = np.random.randn(10, 20)

# phương thúc styler để làm nổi bật giá trị lớn nhất trong mỗi cột
dataframe = pd.DataFrame(
    np.random.randn(10, 20),
    columns=('col %d' % i for i in range(20)))

st.dataframe(dataframe.style.highlight_max(axis=0))

dataframe1 = pd.DataFrame(
    np.random.randn(10, 20),
    columns=('col %d' % i for i in range(20)))
st.table(dataframe1)
# vẽ biểu đđồ

chart_data = pd.DataFrame(
     np.random.randn(20, 3),
     columns=['a', 'b', 'c'])

st.line_chart(chart_data)
st.bar_chart(chart_data)

import matplotlib.pyplot as plt 

plt.bar([1, 2, 3], [10, 20, 15])
plt.title('Bar Chart')
plt.xlabel('X-axis')
plt.ylabel('Y-axis')    
plt.grid(ls='--')
st.pyplot(plt )


map_data = pd.DataFrame(
    np.random.randn(1000, 2) / [50, 50] + [37.76, -122.4],
    columns=['lat', 'lon'])

st.map(map_data)

x = st.slider('x')  # 👈 this is a widget
st.write(x, 'squared is', x * x)

st.markdown("""# Heading 1
## Heading 2    """)

st.metric(label="Temperature", value="70 °F", delta="1.2 °F")
st.metric(
    label="Doanh thu",
    value="10.000.000 VNĐ",
    delta="+15%",
    delta_description="So với tháng trước"
)

