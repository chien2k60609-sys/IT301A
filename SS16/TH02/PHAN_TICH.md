# Phân tích và thiết kế: bán hàng Phúc Long

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem thực đơn | Lựa chọn `"1"` (`str`) | In danh sách thực đơn dạng `<MÃ> \| <TÊN> \| <GIÁ>đ` | Không có |
| 2. Bán món | `code_text` (`str`), `qty_text` (`str`) | `Đã bán <tên món>. Trong ca: <tổng số ly> ly` | - Mã chữ thường/có khoảng trắng (`" td02 "`): chuẩn hóa thành `"TD02"`.<br>- Mã không tồn tại: `Lỗi: Không có món <MÃ>`<br>- Số ly sai (`0`, `21`, âm, thập phân, chữ, rỗng): `Lỗi: Số ly phải từ 1 đến 20` (không đổi `sales`) |
| 3. Thống kê ca | Lựa chọn `"3"` (`str`) | Mỗi món đã bán 1 dòng `<tên>: <số ly> ly, <tiền>đ` (theo thứ tự thực đơn) và dòng `Tổng doanh thu: <tổng>đ` | - Ca chưa bán món nào: chỉ in `Tổng doanh thu: 0đ` |
| 4. Món bán chạy nhất | Lựa chọn `"4"` (`str`) | `Bán chạy nhất: <danh sách tên món> (<số ly> ly)` | - Ca chưa bán món nào: `Lỗi: Ca này chưa bán món nào`<br>- Nhiều món bằng nhau: liệt kê tất cả theo thứ tự thực đơn, cách nhau bởi dấu `, ` |
| 5. Thoát | Lựa chọn `"5"` (`str`) | `Đã chốt ca. Tạm biệt!` và kết thúc chương trình | Nhập ngoài 1-5: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Khởi tạo `menu = make_menu()` và từ điển đếm rỗng `sales = {}`.
2. Lặp vô hạn:
   - Gọi `show_menu()` để in menu chính.
   - Đọc `choice` từ người dùng (đã `.strip()`).
   - Nếu `choice == "1"`: duyệt `menu` và in từng món kèm giá đã định dạng bằng `money()`.
   - Nếu `choice == "2"`: đọc `code_text`, `qty_text`; gọi `sell(menu, sales, code_text, qty_text)` trong khối `try/except ValueError`. Nếu hợp lệ in xác nhận, nếu lỗi in `Lỗi: <thông báo>`.
   - Nếu `choice == "3"`: gọi `shift_report(menu, sales)` và in từng dòng trả về.
   - Nếu `choice == "4"`: gọi `best_sellers(menu, sales)` trong khối `try/except ValueError`. Nếu hợp lệ in tên các món bán chạy nhất và số ly, nếu lỗi in `Lỗi: <thông báo>`.
   - Nếu `choice == "5"`: in lời chào chốt ca và `break` thoát vòng lặp.
   - Trường hợp khác: in thông báo lựa chọn không hợp lệ.

## 3. Dict sales sau từng lần bán

(Theo kịch bản chạy thử `KEYS` trong `kiem_tra.py`)

| Lần bán | `sales` sau lần bán |
|---|---|
| Bắt đầu ca | `{}` |
| Bán `"td02"`, số ly `"3"` | `{"TD02": 3}` |
| Bán `"XX99"`, số ly `"1"` (lỗi) | `{"TD02": 3}` |
| Bán `"CF03"`, số ly `"25"` (lỗi) | `{"TD02": 3}` |
| Bán `"CF03"`, số ly `"3"` | `{"TD02": 3, "CF03": 3}` |
| Bán `"TD02"`, số ly `"1"` | `{"TD02": 4, "CF03": 3}` |

## 4. So sánh list các lần bán và dict đếm

Gọi $N$ là tổng số lần bán trong ca và $M$ là số lượng món có trong thực đơn ($M$ rất nhỏ so với $N$).

| Tiêu chí | Cách cũ (`list` các lần bán) | Cách mới (`dict` đếm ngay khi bán) |
|---|---|---|
| Thêm 1 lần bán | $O(1)$ (chỉ `append` vào cuối list) | $O(1)$ (tra cứu và cộng dồn trực tiếp qua khóa băm) |
| Thống kê cuối ca | $O(M \times N)$ (dùng vòng lặp lồng nhau duyệt lại toàn bộ list cho từng món) | $O(M)$ (chỉ duyệt qua thực đơn và tra cứu số ly trong `sales` với $O(1)$) |
| Bộ nhớ sử dụng | $O(N)$ (phình to theo hàng nghìn/hàng trăm nghìn giao dịch) | $O(M)$ (tối đa chỉ lưu đúng số món trong thực đơn) |
