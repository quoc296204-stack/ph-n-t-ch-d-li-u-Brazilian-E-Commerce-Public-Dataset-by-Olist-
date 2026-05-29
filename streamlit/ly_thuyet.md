# Tổng hợp kiến thức cốt lõi về Streamlit

## 1. Cơ chế hoạt động (Data Flow)

Streamlit có một luồng dữ liệu rất đặc thù giúp việc lập trình trở nên đơn giản như viết script Python thuần túy:

- **Chạy lại toàn bộ script:** Bất cứ khi nào có một sự thay đổi trong mã nguồn hoặc người dùng tương tác với các widget (như kéo thanh trượt, nhấn nút), Streamlit sẽ **chạy lại toàn bộ script Python từ đầu đến cuối**.
- **Trạng thái Widget:** Khi script chạy lại, Streamlit sẽ gán giá trị hiện tại của widget vào biến tương ứng trong mã của bạn.
- **Bộ nhớ đệm (Caching):** Để tăng tốc ứng dụng và tránh tính toán lại các tác vụ nặng, bạn có thể sử dụng trình trang trí **`@st.cache_data`** để bỏ qua các hàm tốn kém khi script chạy lại.

---

## 2. Các hàm hiển thị dữ liệu và văn bản

Streamlit cung cấp nhiều cách để đưa thông tin lên giao diện:

### Magic Commands

Bạn chỉ cần viết một biến hoặc một giá trị trên một dòng riêng biệt, Streamlit sẽ tự động gọi `st.write()` để hiển thị mà không cần hàm bổ trợ.

### `st.write()`

Được coi là "con dao đa năng", có thể hiển thị:

- Văn bản
- Dữ liệu
- Biểu đồ Matplotlib
- Altair
- Nhiều kiểu dữ liệu khác

### Hiển thị dữ liệu bảng

#### `st.dataframe()`

Hiển thị bảng dữ liệu dưới dạng **tương tác**:

- Sắp xếp dữ liệu
- Lọc dữ liệu
- Cuộn bảng

#### `st.table()`

Hiển thị bảng dữ liệu dưới dạng **tĩnh**.

### Văn bản nâng cao

#### `st.markdown()`

- Hỗ trợ Markdown
- Hỗ trợ tùy chỉnh màu sắc CSS cho văn bản

#### `st.metric()`

Hiển thị các chỉ số đo lường với tham số:

```python
st.metric(
    label="Doanh thu",
    value="10.000.000 VNĐ",
    delta="+15%",
    delta_description="So với tháng trước"
)
```

---

## 3. Các Widget tương tác

Widget là thành phần cho phép người dùng điều khiển ứng dụng.

### Các widget phổ biến

#### Thanh trượt

```python
st.slider()
```

#### Nút nhấn

```python
st.button()
```

#### Hộp chọn

```python
st.selectbox()
```

#### Hộp kiểm

```python
st.checkbox()
```

Dùng để:

- Ẩn/hiện nội dung
- Bật/tắt chức năng

### Quản lý trạng thái

Mỗi widget có thể được gán một **`key`** duy nhất để lưu trữ trạng thái trong **Session State**.

Ví dụ:

```python
st.text_input("Tên", key="username")
```

### Liên kết URL

Các widget không kích hoạt (non-trigger widgets) hỗ trợ tham số **`bind`** để đồng bộ trạng thái với tham số truy vấn trên URL.

---

## 4. Biểu đồ và Bản đồ

### Biểu đồ tích hợp

#### Biểu đồ đường

```python
st.line_chart(data)
```

#### Biểu đồ cột

```python
st.bar_chart(data)
```

### Bản đồ

```python
st.map(data)
```

Hiển thị các điểm dữ liệu trên bản đồ dựa trên tọa độ địa lý.

### Thư viện hỗ trợ

Streamlit hỗ trợ tốt cho:

- Matplotlib
- Altair
- deck.gl
- Plotly
- Bokeh
- Nhiều thư viện trực quan hóa khác

---

## 5. Bố cục ứng dụng (Layout)

### Sidebar

```python
st.sidebar
```

Đưa các widget hoặc thông tin vào bảng điều khiển bên trái.

Ví dụ:

```python
with st.sidebar:
    st.title("Bộ lọc")
    option = st.selectbox("Chọn ngành", options)
```

### Columns

```python
st.columns()
```

Sắp xếp các thành phần nằm cạnh nhau theo hàng ngang.

Ví dụ:

```python
col1, col2 = st.columns(2)

with col1:
    st.metric("Sinh viên", 100)

with col2:
    st.metric("Giảng viên", 20)
```

### Expander

```python
st.expander()
```

Tạo vùng nội dung có thể đóng/mở để tiết kiệm không gian.

Ví dụ:

```python
with st.expander("Xem chi tiết"):
    st.write("Thông tin chi tiết...")
```

### Tabs

```python
st.tabs()
```

Tạo các thẻ tab giúp chia nội dung thành nhiều phần.

### Popover

```python
st.popover()
```

Tạo cửa sổ bật lên có thể theo dõi trạng thái đóng/mở và kích hoạt chạy lại script.

### Thanh tiến trình

```python
st.progress()
```

Hiển thị trạng thái của các tác vụ mất nhiều thời gian.

Ví dụ:

```python
progress = st.progress(0)

for i in range(100):
    progress.progress(i + 1)
```

---

## 6. Quy trình phát triển

### Chạy ứng dụng

Sử dụng lệnh:

```bash
streamlit run your_script.py
```

Ví dụ:

```bash
streamlit run app.py
```

### Vòng lặp phát triển

Nên đặt:

- Cửa sổ soạn thảo code
- Trình duyệt chạy Streamlit

cạnh nhau.

Khi lưu tệp:

- Streamlit sẽ phát hiện thay đổi
- Tự động hoặc yêu cầu cập nhật giao diện
- Chạy lại toàn bộ script để phản ánh thay đổi mới nhất

---

# Tóm tắt nhanh

| Nhóm chức năng | Hàm tiêu biểu |
|---------------|---------------|
| Hiển thị dữ liệu | `st.write()`, `st.dataframe()`, `st.table()` |
| Văn bản | `st.markdown()`, `st.metric()` |
| Widget | `st.slider()`, `st.button()`, `st.selectbox()`, `st.checkbox()` |
| Biểu đồ | `st.line_chart()`, `st.bar_chart()` |
| Bản đồ | `st.map()` |
| Bố cục | `st.sidebar`, `st.columns()`, `st.expander()`, `st.tabs()` |
| Tiến trình | `st.progress()` |
| Cache | `@st.cache_data` |
| Chạy ứng dụng | `streamlit run app.py` |