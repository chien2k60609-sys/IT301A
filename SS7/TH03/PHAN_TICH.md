# Phân tích và thiết kế: dọn đơn Pharmacity

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem danh sách đơn | Không nhập | In từng đơn có STT và "Tổng: n đơn" | Danh sách rỗng: "Chưa có đơn nào." |
| 2. Nhận đơn | Mã PC + 4 số, tiền (str) | "Đã nhận đơn PCxxxx (...)." | Bẫy 5 (sai dạng/tiền): "Lỗi: Mã đơn phải có dạng PC và 4 chữ số" hoặc "Lỗi: Số tiền phải là số nguyên dương" |
| 3. Hủy đơn | Mã đơn (str) | "Đã hủy k đơn." (mọi đơn MOI cùng mã đổi thành HUY) | Bẫy 5 (không có hoặc đã hủy): "Lỗi: Không có đơn <MÃ> đang chờ" |
| 4. Dọn danh sách (3 thao tác) | Chọn 1-3 (str) | 1: "Đã bỏ k đơn hủy. Còn n đơn."; 2: "Đã gộp k đơn trùng. Còn n đơn."; 3: "Đã đảo thứ tự danh sách." | Bẫy 1-4 (giữ thứ tự, chỉ gộp liền nhau, 1 đơn/rỗng không lỗi, 200.000 đơn < 2s); Bẫy 5 (chọn sai): "Lựa chọn không hợp lệ." |
| Menu chính | Lựa chọn 1-5 (str) | 1-4 chạy chức năng; 5 in "Đã chốt danh sách đơn. Tạm biệt!" và thoát | Bẫy 5 (nhập sai): "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5." |

## 2. Luồng chương trình

```text
orders = make_orders()
lặp vô hạn:
    in menu chính
    nhập lựa chọn choice
    match choice:
        case "1": gọi show_orders(orders)
        case "2": nhập mã, tiền -> gọi add_order (lỗi in "Lỗi: ...")
        case "3": nhập mã -> gọi cancel_order (lỗi in "Lỗi: ...")
        case "4": gọi clean_menu(orders) (match 1 bỏ hủy / 2 gộp trùng / 3 đảo ngược)
        case "5": in "Đã chốt danh sách đơn. Tạm biệt!" rồi thoát
        case _: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
```

## 3. Chạy tay compact

| Chỉ số đọc | Chỉ số ghi | Danh sách mã sau bước | Số lần gán |
|---|---|---|---|
| 0 | 1 | [PC1001, PC1002, PC1003, PC1003, PC1004, PC1005, PC1005, PC1005, PC1006] | 0 |
| 1 | 1 | [PC1001, PC1002, PC1003, PC1003, PC1004, PC1005, PC1005, PC1005, PC1006] | 0 |
| 2 | 2 | [PC1001, PC1003, PC1002, PC1003, PC1004, PC1005, PC1005, PC1005, PC1006] | 2 |
| 3 | 3 | [PC1001, PC1003, PC1003, PC1002, PC1004, PC1005, PC1005, PC1005, PC1006] | 4 |
| 4 | 3 | [PC1001, PC1003, PC1003, PC1002, PC1004, PC1005, PC1005, PC1005, PC1006] | 4 |
| 5 | 4 | [PC1001, PC1003, PC1003, PC1005, PC1004, PC1002, PC1005, PC1005, PC1006] | 6 |
| 6 | 5 | [PC1001, PC1003, PC1003, PC1005, PC1005, PC1002, PC1004, PC1005, PC1006] | 8 |
| 7 | 6 | [PC1001, PC1003, PC1003, PC1005, PC1005, PC1005, PC1004, PC1002, PC1006] | 10 |
| 8 | 7 | [PC1001, PC1003, PC1003, PC1005, PC1005, PC1005, PC1006, PC1002, PC1004] | 12 |

Kết quả cuối: giữ 7 đơn MOI lên đầu, 2 đơn HUY ở cuối, tổng 12 lần gán.

## 4. remove trong vòng lặp và dồn tại chỗ

| Cách | Số phần tử bị dịch | Big-O |
|---|---|---|
| remove trong vòng lặp | Tới cỡ n^2 (mỗi lần xóa phải dịch toàn bộ phần sau sang trái) | O(n^2) |
| Dồn tại chỗ | Không dịch đuôi qua nhiều lần, chỉ gán tối đa n lần trong 1 lượt | O(n) |

Vì sao del orders[k:] ở cuối chấp nhận được: vì xóa một lát cắt ở cuối danh sách không phải dồn bất kỳ phần tử nào phía sau sang trái, chỉ thực hiện một lần duy nhất hết O(n - k), không làm tăng thành O(n^2).
