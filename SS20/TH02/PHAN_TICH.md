# Phân tích và thiết kế: bảng giá khuyến mãi Co.opmart

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem bảng giá | Chọn `"1"` (`str`) | Danh sách sản phẩm xếp tăng dần theo giá, cùng giá theo tên (`1. Sữa tươi 1L - 32000 đ`...). List gốc không đổi. | Cùng giá: Bánh quy đứng trước Nước mắm 500ml. List rỗng/1 phần tử trả list mới. |
| 2. Thêm sản phẩm | Chọn `"2"`, `name` (`str`), `price_text` (`str`) | `Đã thêm <tên đã strip>` | Tên rỗng: `Lỗi: Tên sản phẩm không được để trống`<br>Trùng tên (không phân biệt hoa/thường): `Lỗi: Sản phẩm đã có: <tên>`<br>Giá sai (`< 1000`, `> 5000000`, số thực, âm, chữ, rỗng): `Lỗi: Giá phải là số nguyên từ 1000 đến 5000000` |
| 3. Đổi giá | Chọn `"3"`, `name` (`str`), `price_text` (`str`) | `Đã đổi giá <tên gốc>: <cũ> -> <mới>` | Không tìm thấy tên: `Lỗi: Không có sản phẩm <tên>`<br>Giá sai: `Lỗi: Giá phải là số nguyên từ 1000 đến 5000000` |
| 4. Xem k sản phẩm rẻ nhất | Chọn `"4"`, `k_text` (`str`) | `k` dòng đầu tiên sau khi sắp xếp tăng dần | `k < 1`, `k > n`, chữ, rỗng: `Lỗi: Số sản phẩm phải từ 1 đến <n>` |
| 5. Thoát | Chọn `"5"` (`str`) | `Đang có <n> sản phẩm. Tạm biệt!` và kết thúc | Nhập ngoài `1-5`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Khởi tạo `items = make_items()`.
2. Lặp vô hạn:
   - Gọi `show_menu()`.
   - Đọc `choice = input("Chọn chức năng (1-5): ").strip()`.
   - Nếu `choice == "1"`: gọi `show_rows(merge_sort_items(items))`.
   - Nếu `choice == "2"`: đọc tên và giá, gọi `add_item`; bắt `ValueError` và in `Lỗi: <thông báo>`.
   - Nếu `choice == "3"`: đọc tên và giá mới, gọi `update_price`; bắt `ValueError` và in `Lỗi: <thông báo>`.
   - Nếu `choice == "4"`: đọc `k`, gọi `show_rows(cheapest(items, k))`; bắt `ValueError` và in `Lỗi: <thông báo>`.
   - Nếu `choice == "5"`: in số sản phẩm hiện có và `break`.
   - Khác: in thông báo lựa chọn không hợp lệ.

## 3. Merge sort: giải thuật, lưu đồ, cây chia trên 6 sản phẩm

### Giải thuật từng bước
- **B1 (Cơ sở):** Nếu `len(items) <= 1`, trả về bản sao `list(items)`.
- **B2 (Chia):** Tính `mid = len(items) // 2`. Chia thành `items[:mid]` và `items[mid:]`.
- **B3 (Đệ quy trái):** `left = merge_sort_items(items[:mid])`.
- **B4 (Đệ quy phải):** `right = merge_sort_items(items[mid:])`.
- **B5 (Trộn):** Dùng hai con trỏ `i = 0`, `j = 0`. Lặp khi `i < len(left)` và `j < len(right)`: nếu `comes_first(left[i], right[j])` thì đưa `left[i]` vào `result`, tăng `i`; ngược lại đưa `right[j]` vào `result`, tăng `j`. Nối phần còn lại `left[i:]` và `right[j:]` vào `result` rồi trả về.

### Lưu đồ
```text
[Bắt đầu merge_sort_items(items)]
               |
        len(items) <= 1 ?
        /              \
      (Đúng)          (Sai)
        |               |
  trả list(items)   mid = len(items) // 2
                    left = merge_sort_items(items[:mid])
                    right = merge_sort_items(items[mid:])
                    trộn left & right theo comes_first()
                    trả result
