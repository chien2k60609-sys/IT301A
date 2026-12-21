# Phân tích và thiết kế: tài khoản cảnh báo VietinBank

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Kiểm tra giao dịch | `account_text` (`str`), `amount_text` (`str`) | - Bị chặn: `CHẶN: tài khoản <số> nằm trong danh sách cảnh báo`<br>- Cho phép: `Cho phép chuyển <tiền>đ tới <số>` | - Số tài khoản sai (`< 9` hoặc `> 14` chữ số, có chữ, rỗng): `Lỗi: Số tài khoản phải gồm 9 đến 14 chữ số`<br>- Số tiền sai (`< 10000`, âm, thập phân, chữ, rỗng): `Lỗi: Số tiền phải là số nguyên từ 10000 trở lên` |
| 2. Thêm tài khoản cảnh báo | `account_text` (`str`) | `Đã thêm <số>. Danh sách có <tổng> tài khoản.` | - Trùng số đã có (dù viết khác kiểu): `Lỗi: Tài khoản đã có trong danh sách cảnh báo`<br>- Số tài khoản sai: `Lỗi: Số tài khoản phải gồm 9 đến 14 chữ số` |
| 3. Kiểm tra một lô tài khoản | `batch_text` (`str`, các số cách nhau `,`) | `Chặn k/n: <số 1>, <số 2>, ...` (nếu `k = 0`: `Chặn 0/n: không có`) | - Có phần tử rỗng hoặc sai định dạng (vd: `123456789,,0071000123456`): `Lỗi: Số tài khoản phải gồm 9 đến 14 chữ số` |
| 4. Đo tra cứu list và set | Lựa chọn `"4"` (`str`) | Bảng `n \| list (ms) \| set (ms)` cho `n = 10000, 20000, 40000` | Không có (dữ liệu được dựng ngoài phần tính giờ) |
| 5. Thoát | Lựa chọn `"5"` (`str`) | `Đã đóng công cụ kiểm tra. Tạm biệt!` | Nhập ngoài 1-5: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Khởi tạo `index = build_index(make_blacklist())` (tập hợp `set` các số tài khoản đã chuẩn hóa).
2. Vòng lặp `while True`:
   - Gọi `show_menu()` và đọc `choice` (đã `.strip()`).
   - Chọn `"1"`: đọc `account_text`, `amount_text`; gọi `check_transfer()` trong `try/except ValueError`.
   - Chọn `"2"`: đọc `account_text`; gọi `add_to_blacklist()` trong `try/except ValueError`.
   - Chọn `"3"`: đọc `batch_text`; gọi `screen_batch()` trong `try/except ValueError` và in số bị chặn trên tổng kèm danh sách theo thứ tự nhập.
   - Chọn `"4"`: gọi `bench(SIZES, queries=2000)` và in bảng kết quả.
   - Chọn `"5"`: in lời chào và `break` để thoát.
   - Khác: in thông báo lựa chọn không hợp lệ.

## 3. Số đo trên máy của bạn

*(Thay số dưới đây bằng kết quả thực tế khi bạn chạy chức năng 4 trên máy của mình)*

| n | list (ms) | set (ms) | Tỉ lệ khi n gấp đôi |
|---|---|---|---|
| 10000 | *(điền số đo)* | *(điền số đo)* | - |
| 20000 | *(điền số đo)* | *(điền số đo)* | list tăng ~2 lần, set ~1 lần |
| 40000 | *(điền số đo)* | *(điền số đo)* | list tăng ~2 lần, set ~1 lần |

## 4. Big-O của in trên list và set

- **`in` trên `list`:** **$O(n)$** — Python phải duyệt lần lượt từng phần tử từ đầu đến cuối danh sách.
- **`in` trên `set`:** **$O(1)$** trung bình — Python dùng bảng băm (hash table) để nhảy thẳng tới vị trí của phần tử.
- **Tổng chi phí tra $q$ số trên danh sách $n$ số:**
  - Với `list`: **$O(q \times n)$**
  - Với `set`: **$O(q)$**

## 5. Kết luận gửi ban quản lý

Khi danh sách cảnh báo tăng gấp đôi, thời gian tra cứu trên `list` tăng xấp xỉ gấp đôi, trong khi thời gian tra cứu trên `set` gần như giữ nguyên không đổi và nhanh hơn hàng trăm đến hàng nghìn lần. Vì vậy, việc chuyển danh sách tài khoản cảnh báo từ `list` sang `set` là rất cần thiết để đảm bảo hệ thống VietinBank iPay xử lý tức thì ngay cả khi có hàng trăm nghìn tài khoản cảnh báo và hàng triệu lượt tra cứu mỗi ngày.
