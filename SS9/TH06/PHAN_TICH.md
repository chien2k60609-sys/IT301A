# Phân tích và thiết kế: lệnh chờ Agribank

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem lệnh chờ | Không nhập | In từng lệnh "LCxxxx \| tài khoản \| số tiền" và "Tổng: n lệnh, tổng tiền" | Hàng trống: in "Tổng: 0 lệnh, 0đ" |
| 2. Nhập lệnh | Số tài khoản, số tiền (str) | "Đã nhập LCxxxx: <tiền>. Còn n lệnh chờ." | Bẫy 1 (sau khi xử lý hết vẫn tăng tiếp mã); Bẫy 4: "Lỗi: Số tài khoản phải gồm 13 chữ số" hoặc "Lỗi: Số tiền phải là số nguyên từ 10.000 đến 500.000.000" |
| 3. Xử lý lệnh | Số lệnh k (str) | Từng dòng "Đã xử lý LCxxxx: <tiền>" rồi "Còn n lệnh chờ." (k > size thì xử lý hết) | Bẫy 1 (lấy hết đưa head, tail về None, size về 0); Bẫy 4: "Lỗi: Số lệnh phải là số nguyên dương" hoặc "Lỗi: Không có lệnh chờ xử lý" |
| 4. Đo so sánh với list | Không nhập | Bảng thời gian n = 10.000, 20.000, 40.000 và dòng "Bộ nhớ mỗi phần tử: list 8 byte, node 136 byte" | Bẫy 2, 3 (chỉ đo đoạn lấy hết từ đầu, số byte lấy theo máy đang chạy) |
| 5. Thoát và menu | Lựa chọn 1-5 (str) | Thoát in "Agribank cảm ơn quý khách!" rồi dừng | Bẫy 4 (chọn sai menu): "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5." |

## 2. Luồng chương trình

```text
line = make_line()
lặp vô hạn:
    in menu chính (1-5)
    nhập lựa chọn choice
    nếu choice == "1": duyệt từ line.head in từng lệnh rồi in Tổng số lệnh và pending_total(line)
    nếu choice == "2": nhập tài khoản, số tiền -> gọi submit(line, ...); lỗi ValueError in "Lỗi: ..."
    nếu choice == "3": nhập k -> gọi process(line, k); lỗi ValueError in "Lỗi: ..."
    nếu choice == "4": chạy bench_drain(SIZES) và memory_per_item() rồi in bảng kết quả
    nếu choice == "5": in "Agribank cảm ơn quý khách!" rồi thoát
    ngược lại: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
```

## 3. Thời gian

| Thao tác | list | Danh sách liên kết | Lý do |
|---|---|---|---|
| Lấy một phần tử ở đầu | O(n) | O(1) | pop(0) của list phải dồn toàn bộ phần tử sau sang trái; remove_first chỉ dời head sang head.next |
| Lấy hết n phần tử | O(n^2) | O(n) | list lặp n lần dịch dồn nên tổng khoảng n(n - 1)/2 bước; liên kết chỉ dời head đúng n lần |

Phiên bản Python, máy đo: Python 3.12.10, Windows.

| n | pop(0) (ms) | remove_first (ms) |
|---|---|---|
| 10.000 | 31.7 | 14.7 |
| 20.000 | 131.9 (x4,2) | 17.6 (x1,2) |
| 40.000 | 554.6 (x4,2) | 39.8 (x2,3) |

Khi n tăng gấp đôi, cột pop(0) tăng xấp xỉ 4 lần (đúng quy luật O(n^2)), còn remove_first tăng chậm hơn nhiều (khoảng 1,2 đến 2,3 lần, đặc trưng của O(n)).

## 4. Bộ nhớ

- Trên máy đo (Python 3.12.10): mỗi ô trong list tốn 8 byte, mỗi đối tượng Node tốn 136 byte.
- Node tốn hơn nhiều vì một ô list chỉ chứa 1 tham chiếu trỏ tới dữ liệu, còn mỗi Node là một thực thể lớp riêng nên phải mang thêm thông tin đối tượng Python, thuộc tính next và bảng từ điển __dict__ của node.
- Với 40.000 lệnh, mức chênh lệch là: (136 - 8) x 40.000 = 5.120.000 byte = 5.000 KiB (khoảng 4,88 MiB).

## 5. Kết luận

Agribank nên chuyển sang dùng danh sách liên kết đơn (OrderLine): khi ngày cao điểm có hàng chục nghìn lệnh, thao tác lấy đầu hàng giữ tốc độ O(1) nên tổng thời gian xử lý tăng tuyến tính và nhanh hơn hẳn list, trong khi bộ nhớ tăng thêm cho 40.000 lệnh chỉ khoảng 5.000 KiB (chưa tới 5 MiB), hoàn toàn chấp nhận được.
