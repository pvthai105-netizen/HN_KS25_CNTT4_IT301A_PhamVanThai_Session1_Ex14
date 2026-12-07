# Phân tích và thiết kế: bảng xếp hạng sản phẩm bán chạy

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `top_k_v1(sales, k)` | `sales`: list chứa các dict; `k`: int | List các tuple `(code, sold)`, sắp xếp số lượng bán giảm dần | `[]` nếu `k <= 0` hoặc `sales` rỗng; nếu `k > n` thì trả về toàn bộ sản phẩm |
| `top_k_v2(sales, k)` | `sales`: list chứa các dict; `k`: int | List các tuple `(code, sold)`, sắp xếp số lượng bán giảm dần | `[]` nếu `k <= 0` hoặc `sales` rỗng; nếu `k > n` thì trả về toàn bộ sản phẩm |
| `top_message(sales, k)` | `sales`: list chứa các dict; `k`: int | Chuỗi thông báo danh sách sản phẩm bán chạy | Trả về thông báo lỗi nếu `k <= 0` hoặc `sales` rỗng |

**Yêu cầu chung:**
- Sản phẩm có số lượng bán cao hơn được xếp trước.
- Nếu hai sản phẩm có số lượng bán bằng nhau thì sản phẩm xuất hiện trước trong danh sách gốc được xếp trước.
- Không làm thay đổi danh sách `sales` ban đầu.

## 2. Giải pháp 1

**Ý tưởng:**

Sử dụng hàm `sorted()` để sắp xếp toàn bộ danh sách sản phẩm theo số lượng bán giảm dần. Sau đó sử dụng slicing `[:k]` để lấy K sản phẩm đầu tiên.

Hàm `sorted()` tạo ra một danh sách mới nên không làm thay đổi danh sách `sales` ban đầu. Ngoài ra, Python sử dụng thuật toán sắp xếp ổn định nên thứ tự ban đầu của các sản phẩm có cùng số lượng bán vẫn được giữ nguyên.

**Minh họa trên ví dụ ở mục 1:**

Dữ liệu ban đầu:

```python
sales = [
    {"code": "SP01", "sold": 95},
    {"code": "SP02", "sold": 40},
    {"code": "SP03", "sold": 120},
    {"code": "SP04", "sold": 7},
    {"code": "SP05", "sold": 95},
    {"code": "SP06", "sold": 60}
]
```

Với `k = 3`, sau khi sắp xếp toàn bộ danh sách:

```python
[
    {"code": "SP03", "sold": 120},
    {"code": "SP01", "sold": 95},
    {"code": "SP05", "sold": 95},
    {"code": "SP06", "sold": 60},
    {"code": "SP02", "sold": 40},
    {"code": "SP04", "sold": 7}
]
```

Lấy 3 sản phẩm đầu tiên và chuyển thành tuple:

```python
[
    ("SP03", 120),
    ("SP01", 95),
    ("SP05", 95)
]
```

**Mã giả:**

```text
Bắt đầu
    Nếu k <= 0 hoặc danh sách rỗng:
        Trả về danh sách rỗng

    Sắp xếp toàn bộ sản phẩm theo số lượng bán giảm dần

    Tạo danh sách kết quả rỗng

    Lấy k sản phẩm đầu tiên:
        Chuyển mỗi sản phẩm thành tuple (code, sold)
        Thêm vào danh sách kết quả

    Trả về danh sách kết quả
Kết thúc
```

## 3. Giải pháp 2

**Ý tưởng:**

Duyệt lần lượt từng sản phẩm trong danh sách `sales`, đồng thời duy trì một danh sách `top` chỉ chứa tối đa K sản phẩm bán chạy nhất.

Với mỗi sản phẩm:
- Tìm vị trí thích hợp để chèn sản phẩm vào danh sách `top` theo thứ tự số lượng bán giảm dần.
- Nếu danh sách chưa đủ K sản phẩm thì thêm sản phẩm mới.
- Nếu thêm vào khiến danh sách vượt quá K phần tử thì loại bỏ phần tử cuối cùng bằng `pop()`, vì đây là sản phẩm có số lượng bán thấp nhất.
- Nếu sản phẩm mới không đủ tốt để vào Top K thì bỏ qua.

Khi hai sản phẩm có số lượng bán bằng nhau, điều kiện so sánh `>=` giúp sản phẩm xuất hiện trước được giữ thứ tự ưu tiên.

**Minh họa trên ví dụ ở mục 1:**

Với `k = 3`, quá trình duyệt như sau:

| Sản phẩm được xét | Danh sách Top 3 sau khi xét |
|---|---|
| SP01 (95) | SP01 (95) |
| SP02 (40) | SP01 (95), SP02 (40) |
| SP03 (120) | SP03 (120), SP01 (95), SP02 (40) |
| SP04 (7) | SP03 (120), SP01 (95), SP02 (40) |
| SP05 (95) | SP03 (120), SP01 (95), SP05 (95) |
| SP06 (60) | SP03 (120), SP01 (95), SP05 (95) |

Kết quả cuối cùng:

```python
[
    ("SP03", 120),
    ("SP01", 95),
    ("SP05", 95)
]
```

**Mã giả:**

```text
Bắt đầu
    Nếu k <= 0 hoặc danh sách rỗng:
        Trả về danh sách rỗng

    Tạo danh sách top rỗng

    Duyệt từng sản phẩm trong sales:
        Tìm vị trí chèn phù hợp trong top

        Nếu vị trí chèn nhỏ hơn k:
            Chèn sản phẩm vào top

            Nếu số lượng phần tử trong top lớn hơn k:
                Xóa phần tử cuối cùng

    Trả về top
Kết thúc
```

## 4. Đo thời gian bằng timeit

Sử dụng thư viện `timeit` để đo thời gian thực thi của hai giải pháp với số lượng sản phẩm đầu vào là 200.000 và các giá trị K khác nhau.

**Code đo thời gian:**

```python
import timeit
import random

n = 200000

sales_test = [
    {"code": f"SP{i}", "sold": random.randint(1, 100000)}
    for i in range(n)
]

for k in [3, 100, 2000]:
    time_v1 = timeit.timeit(
        lambda: top_k_v1(sales_test, k),
        number=1
    )

    time_v2 = timeit.timeit(
        lambda: top_k_v2(sales_test, k),
        number=1
    )

    print(f"K = {k}")
    print(f"Giải pháp 1: {time_v1:.6f} giây")
    print(f"Giải pháp 2: {time_v2:.6f} giây")
```

**Bảng kết quả đo:**

| n | Giải pháp 1 (giây) | Giải pháp 2 (giây) |
|---|---|---|
| 200.000, k = 3 | Điền kết quả chạy thực tế | Điền kết quả chạy thực tế |
| 200.000, k = 100 | Điền kết quả chạy thực tế | Điền kết quả chạy thực tế |
| 200.000, k = 2.000 | Điền kết quả chạy thực tế | Điền kết quả chạy thực tế |

**Phiên bản Python và máy đo:**

- Phiên bản Python: Điền kết quả từ `python --version`.
- CPU: Điền tên bộ xử lý của máy.
- RAM: Điền dung lượng RAM.
- Hệ điều hành: Windows.

Lưu ý: Giải pháp 2 có thể chạy chậm đáng kể khi K lớn vì phải tìm vị trí và chèn phần tử trong danh sách. Đặc biệt, trường hợp K = 2.000 có thể mất nhiều thời gian hơn hai trường hợp còn lại.

## 5. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Thời gian (Big-O) | O(n log n) | O(n × k) |
| Bộ nhớ phụ (Big-O) | O(n) | O(k) |
| Kết quả đo | Tương đối ổn định khi K thay đổi | Có thể nhanh khi K nhỏ, chậm hơn khi K lớn |
| Dễ đọc, dễ bảo trì | Dễ đọc, code ngắn gọn | Phức tạp hơn do phải tìm vị trí và chèn phần tử |
| Phù hợp với bối cảnh | Phù hợp khi cần sắp xếp toàn bộ hoặc K tương đối lớn | Phù hợp khi chỉ cần một số ít sản phẩm bán chạy nhất |

**Giải pháp được chọn và lý do:**

Chọn giải pháp 2 khi hệ thống chỉ cần lấy một số lượng nhỏ sản phẩm bán chạy nhất, chẳng hạn Top 3 hoặc Top 10.

Lý do:
- Chỉ cần duyệt danh sách một lần.
- Không phải sắp xếp toàn bộ sản phẩm.
- Chỉ sử dụng bộ nhớ phụ O(k), tiết kiệm hơn so với O(n) của giải pháp 1 khi K nhỏ hơn N rất nhiều.

Tuy nhiên, khi K lớn, giải pháp 1 có thể hiệu quả hơn vì giải pháp 2 có độ phức tạp O(n × k).

## 6. Chạy tay

Với dữ liệu gồm 6 sản phẩm và `k = 3`, bảng dưới đây mô tả trạng thái sau mỗi lần xét một sản phẩm.

| Sản phẩm được xét | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| SP01 (95) | Đã đọc SP01, chưa sắp xếp | SP01 (95) |
| SP02 (40) | Đã đọc SP01, SP02, chưa sắp xếp | SP01 (95), SP02 (40) |
| SP03 (120) | Đã đọc SP01, SP02, SP03, chưa sắp xếp | SP03 (120), SP01 (95), SP02 (40) |
| SP04 (7) | Đã đọc SP01 đến SP04, chưa sắp xếp | SP03 (120), SP01 (95), SP02 (40) |
| SP05 (95) | Đã đọc SP01 đến SP05, chưa sắp xếp | SP03 (120), SP01 (95), SP05 (95) |
| SP06 (60) | Đã đọc toàn bộ dữ liệu, tiến hành sắp xếp | SP03 (120), SP01 (95), SP05 (95) |

Sau khi giải pháp 1 duyệt hết dữ liệu, danh sách được sắp xếp:

```python
[
    ("SP03", 120),
    ("SP01", 95),
    ("SP05", 95),
    ("SP06", 60),
    ("SP02", 40),
    ("SP04", 7)
]
```

Lấy 3 phần tử đầu tiên, ta có kết quả:

```python
[
    ("SP03", 120),
    ("SP01", 95),
    ("SP05", 95)
]
```

Hai giải pháp cho kết quả giống nhau và không làm thay đổi danh sách dữ liệu ban đầu.