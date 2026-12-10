# Phân tích và thiết kế: hàng chờ Viettel Post

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem hàng chờ | Không nhập | Chuỗi to_text() và "Đang chờ: n khách" | Hàng trống: in "None" và "Đang chờ: 0 khách" |
| 2. Lấy số | Không nhập | "Đã cấp số VPxxx. Phía trước có k khách." | Sau khi gọi hết hoặc khách cuối bỏ về vẫn nối vào đúng cuối; số đã cấp tăng liên tục, không dùng lại |
| 3. Gọi khách tiếp theo | Không nhập | "Mời khách số VPxxx đến quầy." | Bẫy 2, 3 (hàng trống): bắt IndexError, không dừng chương trình, in "Không còn khách trong hàng chờ." |
| 4. Tra vị trí | Số thứ tự (str) | "VPxxx đang ở vị trí p, còn p - 1 khách phía trước." (gõ thường như vp003 vẫn hợp lệ) | Bẫy 4 (sai dạng): "Lỗi: Số thứ tự phải có dạng VP và 3 chữ số"; không có: "Lỗi: Không có số VPxxx trong hàng chờ" |
| 5. Khách bỏ về | Số thứ tự (str) | "Khách số VPxxx đã rời hàng chờ." | Bẫy 1 (bỏ về ở tail): lùi tail về node trước; Bẫy 4 (sai dạng / không có): "Lỗi: ..." như chức năng 4 |
| 6. Thoát và menu | Lựa chọn 1-6 (str) | Thoát in "Bưu cục đóng cửa. Hẹn gặp lại!" rồi dừng | Bẫy 4 (chọn sai menu): "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6." |

## 2. Luồng chương trình

```text
line = make_line()
lặp vô hạn:
    in menu chính (1-6)
    nhập lựa chọn choice
    nếu choice == "1": in line.to_text() và "Đang chờ: <line.count()> khách"
    nếu choice == "2": gọi take_ticket(line), in số mới và line.count() - 1 khách phía trước
    nếu choice == "3": gọi call_next(line); nếu IndexError thì in "Không còn khách trong hàng chờ."
    nếu choice == "4": nhập mã -> normalize -> position(line, code); lỗi ValueError in "Lỗi: ..."
    nếu choice == "5": nhập mã -> leave(line, text); lỗi ValueError in "Lỗi: ..."
    nếu choice == "6": in "Bưu cục đóng cửa. Hẹn gặp lại!" rồi thoát
    ngược lại: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6."
```

## 3. Sơ đồ head, tail sau từng thao tác

```text
Ban đầu (make_line):
head = VP001 -> VP002 -> VP003 -> VP004 -> None
                                  ^ tail

Sau khi gọi khách (chức năng 3, bỏ VP001):
head = VP002 -> VP003 -> VP004 -> None
                         ^ tail

Sau khi lấy số (chức năng 2, cấp VP005):
head = VP002 -> VP003 -> VP004 -> VP005 -> None
                                  ^ tail

Sau khi khách cuối VP005 bỏ về (chức năng 5, xóa tail):
head = VP002 -> VP003 -> VP004 -> None
                         ^ tail

Sau khi lấy số tiếp (cấp VP006, nối sau tail mới):
head = VP002 -> VP003 -> VP004 -> VP006 -> None
                                  ^ tail
```

## 4. Trường hợp biên

| Phương thức | Trường hợp | Trước | Sau / kết quả |
|---|---|---|---|
| remove_first | Rỗng | head = None, tail = None | Báo IndexError("danh sách rỗng, không có phần tử để lấy") |
| remove_first | Một node | head = tail = A -> None | head = None, tail = None; trả "A" |
| remove_first | Trúng head (nhiều node) | head = A -> B -> None, tail = B | head = B -> None, tail = B; trả "A" |
| remove | Rỗng | head = None, tail = None | Không đổi; trả False |
| remove | Một node (trúng) | head = tail = A -> None | head = None, tail = None; trả True |
| remove | Trúng head | head = A -> B -> None, tail = B | head = B -> None, tail = B; trả True |
| remove | Trúng tail | head = A -> B -> None, tail = B | head = A -> None, tail = A; trả True |
| remove | Không có | head = A -> B -> None, tail = B | Hàng chờ giữ nguyên; trả False |

## 5. Big-O

| Phương thức | Big-O | Lý do |
|---|---|---|
| add_last | O(1) | Có sẵn con trỏ tail nên nối thẳng vào tail.next và cập nhật tail ngay |
| remove_first | O(1) | Chỉ dời head sang head.next, không phải duyệt hay dồn các node còn lại |
| count | O(n) | Phải duyệt từ head qua cả n node để đếm |
| find | O(n) | Trường hợp xấu nhất phải duyệt qua toàn bộ n node từ head |
| remove | O(n) | Phải duyệt từ head để tìm node cần xóa và giữ con trỏ tới node đứng ngay trước nó |
