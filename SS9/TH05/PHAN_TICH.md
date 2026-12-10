# Phân tích và thiết kế: thông báo Tiki

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem k thông báo mới nhất | Số thông báo k (str) | Tối đa k dòng "1. <nội dung>" từ mới nhất đến cũ nhất | Bẫy 2 (k > size / bảng rỗng): k > size in tất cả; bảng rỗng trả list rỗng, in "Chưa có thông báo nào."; Bẫy 4 (k <= 0 / không phải số): "Lỗi: Số thông báo phải là số nguyên dương" |
| 2. Thêm thông báo | Nội dung (str) | "Đã thêm. Có n thông báo." (thêm vào đầu bảng) | Bẫy 4 (rỗng hoặc quá 60 ký tự): "Lỗi: Thông báo phải có từ 1 đến 60 ký tự" |
| 3. Xem theo thứ tự | Thứ tự i (str) | In nội dung thông báo thứ i (1 là mới nhất ở head) | Bẫy 1, 4 (ngoài 1..size hoặc không phải số): "Lỗi: Thứ tự phải từ 1 đến <size>" |
| 4. Đo so sánh với list | Chọn 1 hoặc 2 (str) | Bảng thời gian thêm vào đầu (10.000, 20.000, 40.000) hoặc đọc 200 vị trí (2.000, 4.000, 8.000) | Bẫy 3 (chỉ đo phần thao tác cần so sánh); Bẫy 4 (chọn sai menu phụ): "Lựa chọn không hợp lệ." |
| 5. Thoát và menu | Lựa chọn 1-5 (str) | Thoát in "Cảm ơn bạn đã mua sắm trên Tiki!" rồi dừng | Bẫy 4 (chọn sai menu chính): "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5." |

## 2. Luồng chương trình

```text
feed = make_feed()
lặp vô hạn:
    in menu chính (1-5)
    nhập lựa chọn choice
    nếu choice == "1": nhập k -> gọi latest(feed, k) rồi đánh số in ra; lỗi in "Lỗi: ..."
    nếu choice == "2": nhập nội dung -> gọi push(feed, text) rồi in số lượng mới; lỗi in "Lỗi: ..."
    nếu choice == "3": nhập i -> gọi notice_at(feed, i) và in nội dung; lỗi in "Lỗi: ..."
    nếu choice == "4": mở menu phụ chọn 1 (bench_front) hoặc 2 (bench_index)
    nếu choice == "5": in "Cảm ơn bạn đã mua sắm trên Tiki!" rồi thoát
    ngược lại: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
```

## 3. Big-O

| Thao tác | list | Danh sách liên kết | Lý do |
|---|---|---|---|
| Thêm vào đầu (1 lần) | O(n) | O(1) | insert(0, x) của list phải dời toàn bộ n phần tử sang phải; add_first chỉ nối node mới trước head |
| Đọc vị trí i | O(1) | O(n) | list tính thẳng địa chỉ ô thứ i; get(i) phải đi từ head qua i node mới tới nơi |

## 4. Số đo trên máy bạn

Phiên bản Python, máy đo: Python 3.12.10, Windows.

| Phép đo | n | list (ms) | Danh sách liên kết (ms) |
|---|---|---|---|
| Thêm vào đầu (n lần) | 10.000 | 131.16 | 27.02 |
| Thêm vào đầu (n lần) | 20.000 | 415.94 (x3,2) | 31.97 (x1,2) |
| Thêm vào đầu (n lần) | 40.000 | 1951.46 (x4,7) | 42.41 (x1,3) |
| Đọc 200 vị trí rải đều | 2.000 | 0.02 | 16.23 |
| Đọc 200 vị trí rải đều | 4.000 | 0.02 (x1,0) | 40.33 (x2,5) |
| Đọc 200 vị trí rải đều | 8.000 | 0.04 | 59.45 (x1,5) |

Nhận xét theo Big-O:
- Khi thêm n lần vào đầu: list tăng xấp xỉ 3,2 đến 4,7 lần mỗi khi n gấp đôi, khớp O(n^2); danh sách liên kết tăng chậm hơn nhiều (1,2–1,3 lần), khớp O(n).
- Khi đọc 200 vị trí rải đều: list giữ ở mức 0,02–0,04 ms gần như không đổi khi n tăng, khớp O(1); danh sách liên kết tăng khoảng 1,5 đến 2,5 lần khi n gấp đôi (từ 16,23 ms lên 59,45 ms khi n gấp 4), khớp O(n).

## 5. Kết luận

- Màn hình bảng thông báo chính (liên tục thêm thông báo mới vào đầu và thường chỉ lấy k thông báo mới nhất từ head) nên dùng danh sách liên kết đơn vì thêm đầu rất nhanh (O(1), 40.000 lần hết 42,41 ms so với 1951,46 ms của list).
- Màn hình nhảy thẳng tới thông báo thứ i bất kỳ theo chỉ số nên dùng list Python vì đọc vị trí ngẫu nhiên đạt O(1) (0,04 ms so với 59,45 ms ở 8.000 phần tử).
