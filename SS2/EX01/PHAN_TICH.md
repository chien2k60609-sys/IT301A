# Phân tích và thiết kế: đơn giao trong ngày GHTK

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | Không nhập | In từng đơn kèm STT và dòng "Tổng: X đơn, thu hộ Y" | Danh sách rỗng: "Danh sách đơn đang trống." |
| 2 | mã, người nhận, quận, tiền thu hộ (str) | Chuẩn hóa mã hoa, thêm cuối và in "Đã thêm đơn <mã>. Hiện có <n> đơn." | Bẫy 1 (mã trống/trùng kể cả chữ thường, tên/quận trống, tiền âm/thập phân/chữ): "Lỗi: <thông báo>", không đổi danh sách |
| 3 | mã đơn (str) | "Tìm thấy: <đơn> (đã so sánh k mã)." | Bẫy 2 (" gh1003 " vẫn thấy GH1003; không thấy: "Không tìm thấy đơn <mã> (đã so sánh n mã)."; mã trống: báo lỗi) |
| 4 | tên quận (str) | "Quận <tên> có k đơn." (không phân biệt hoa thường) | Tên quận trống: "Lỗi: Quận không được để trống" |
| Menu | lựa chọn 1-5 (str) | Thực hiện chức năng 1-4; chọn 5 in "Đã lưu ca làm việc. Tạm biệt!" và thoát | Bẫy 3 (abc, 7, 2.5, Enter): "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5." rồi hỏi lại |

## 2. Luồng chương trình

```text
orders = make_orders()
lặp vô hạn:
    in menu chính
    nhập lựa chọn choice
    nếu choice == "1": gọi show_orders(orders)
    nếu choice == "2": gọi add_menu(orders)
    nếu choice == "3": gọi find_menu(orders)
    nếu choice == "4": gọi district_menu(orders)
    nếu choice == "5": in "Đã lưu ca làm việc. Tạm biệt!" rồi thoát vòng lặp
    ngược lại: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
```

## 3. Số lần so sánh của tra cứu

| Trường hợp | 5 đơn mẫu | n đơn |
|---|---|---|
| Mã ở đầu | 1 | 1 |
| Mã ở cuối | 5 | n |
| Mã không có | 5 | n |

Với n đơn (n >= 1): tốt nhất là 1 bước, xấu nhất là n bước.

## 4. Big-O

| Chức năng | Big-O thời gian | Lý do |
|---|---|---|
| 1. Xem danh sách và tổng thu hộ | O(n) | Duyệt hết n đơn để in từng dòng và tính tổng |
| 2. Thêm đơn mới | O(n) | Phải duyệt tối đa n đơn để kiểm tra trùng mã trước khi thêm vào cuối |
| 3. Tra cứu đơn theo mã | O(n) | Tìm kiếm tuần tự, xấu nhất so sánh cả n mã |
| 4. Đếm đơn theo quận | O(n) | Phải duyệt qua toàn bộ n đơn để đối chiếu tên quận |
