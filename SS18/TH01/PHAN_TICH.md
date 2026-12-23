# Phân tích và thiết kế: bảng giá Bách Hóa Xanh

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem bảng giá (thấp đến cao) | Chọn `1` (str) | Danh sách mặt hàng dạng `1. <tên> - <giá> đ/kg` tăng dần theo giá, cùng giá theo tên. List gốc không đổi thứ tự. | Bẫy 3: Cùng giá luôn xếp theo tên (ổn định). Bẫy 4: Không sửa bảng gốc. |
| 2. Thêm mặt hàng | Chọn `2`, `tên` (str), `giá` (str) | `Đã thêm <tên đã bỏ khoảng trắng>` | Bẫy 1 (trùng tên khác hoa/thường): `Lỗi: Mặt hàng đã có: <tên>`<br>Tên rỗng: `Lỗi: Tên mặt hàng không được để trống`<br>Bẫy 2 (giá sai): `Lỗi: Giá phải là số nguyên từ 1000 đến 500000` |
| 3. Đổi giá | Chọn `3`, `tên` (str), `giá mới` (str) | `Đã đổi giá <tên gốc>: <giá cũ> -> <giá mới>` | Bẫy 1 (không tìm thấy tên): `Lỗi: Không có mặt hàng <tên>`<br>Tên rỗng: `Lỗi: Tên mặt hàng không được để trống`<br>Bẫy 2 (giá sai): `Lỗi: Giá phải là số nguyên từ 1000 đến 500000` |
| 4. Xem k món rẻ nhất | Chọn `4`, `k` (str) | `k` dòng đầu tiên của bảng giá đã xếp tăng dần. | `k` không phải số nguyên hoặc nằm ngoài `[1, n]`: `Lỗi: Số mặt hàng phải từ 1 đến <n>` |
| 5. Thoát | Chọn `5` (str) | `Đang có <n> mặt hàng. Tạm biệt!` và kết thúc chương trình. | Nhập lựa chọn menu ngoài `1-5`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Khởi tạo `items = make_items()`.
2. Lặp vô hạn `while True`:
   - In menu bằng `show_menu()`.
   - Đọc `choice = input("Chọn chức năng (1-5): ").strip()`.
   - Nếu `choice == "1"`: gọi `sort_by_price(items)` rồi in bằng `show_rows(...)`.
   - Nếu `choice == "2"`: đọc `name`, `price_text` → gọi `add_item(items, name, price_text)` trong `try...except ValueError` → in kết quả hoặc `Lỗi: <thông báo>`.
   - Nếu `choice == "3"`: đọc `name`, `price_text` → gọi `update_price(items, name, price_text)` trong `try...except ValueError` → in kết quả hoặc `Lỗi: <thông báo>`.
   - Nếu `choice == "4"`: đọc `k_text` → gọi `cheapest(items, k_text)` trong `try...except ValueError` → in bằng `show_rows(...)` hoặc `Lỗi: <thông báo>`.
   - Nếu `choice == "5"`: in `Đang có <len(items)> mặt hàng. Tạm biệt!` và `break`.
   - Khác: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`

## 3. Selection sort trên bản chép: giải thuật, lưu đồ, chạy tay

### Giải thuật từng bước
- **B1:** Tạo bản chép sâu từng cặp `[tên, giá]`: `result = [pair[:] for pair in items]`.
- **B2:** Lấy `n = len(result)`. Nếu `n <= 1`, trả về `result`.
- **B3:** Lặp `i` từ `0` đến `n - 2`:
  - Giả sử `min_idx = i`.
  - Lặp `j` từ `i + 1` đến `n - 1`:
    - So sánh theo cặp khóa `(giá, tên)` (tức là `result[j][1] < result[min_idx][1]`, hoặc bằng giá nhưng `result[j][0] < result[min_idx][0]`):
      - Nếu đúng thì cập nhật `min_idx = j`.
  - Nếu `min_idx != i`, hoán đổi `result[i]` và `result[min_idx]`.
- **B4:** Trả về `result`.
