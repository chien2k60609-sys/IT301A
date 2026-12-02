# Phân tích và thiết kế: kho sách Fahasa

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | Không nhập | In từng đầu sách có STT và dòng "Tổng: a đầu sách, b cuốn, trị giá c" | Kho rỗng: "Kho sách đang trống." |
| 2 | Mã (str), nếu có nhập thêm SL (str); nếu mới nhập tên, giá, SL (str) | Đã có: "Đã cộng thêm sách. Tồn mới: ...". Mới: "Đã thêm sách mới ... Kho có ... đầu sách." | Bẫy 1 & Bẫy 3 (mã/tên trống, giá/số lượng <= 0 hoặc không phải số nguyên): "Lỗi: <thông báo>", kho giữ nguyên |
| 3 | Mã sách, số lượng bán (str) | "Đã bán. <tên> còn <n> cuốn." (bán hết thì còn 0) | Bẫy 1 & Bẫy 2 (không có mã, bán quá tồn, SL sai): "Lỗi: <thông báo>", tồn giữ nguyên |
| 4 | Không nhập | In "Top 3 sách tồn nhiều nhất:" và tối đa 3 dòng có STT (bằng nhau giữ thứ tự kho) | Kho rỗng: "Kho sách đang trống." |
| Menu | Lựa chọn 1-5 (str) | Gọi chức năng 1-4; chọn 5 in "Đã đóng sổ kho. Hẹn gặp lại!" và thoát | Bẫy 4 (lựa chọn ngoài 1-5 hoặc Enter): "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5." và hỏi lại |

## 2. Luồng chương trình

```text
books = make_books()
lặp vô hạn:
    in menu chính
    nhập lựa chọn choice
    nếu choice == "1": gọi show_books(books)
    nếu choice == "2": gọi receive_menu(books)
    nếu choice == "3": gọi sell_menu(books)
    nếu choice == "4": gọi top_menu(books)
    nếu choice == "5": in "Đã đóng sổ kho. Hẹn gặp lại!" rồi thoát vòng lặp
    ngược lại: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
```

## 3. Top 3 và thứ tự của kho; bộ nhớ phụ

- Không được sắp xếp thẳng trên danh sách kho (books.sort) vì sẽ làm xáo trộn thứ tự ban đầu của kho, ảnh hưởng vị trí hiển thị và đối soát sổ sách.
- Dùng hàm sorted(books, ...) tạo một danh sách mới để sắp xếp mà vẫn giữ nguyên books và giữ thứ tự cũ khi số tồn bằng nhau; cách này tốn thêm O(n) bộ nhớ phụ theo n đầu sách.

## 4. Big-O

| Chức năng | Big-O thời gian | Lý do |
|---|---|---|
| 1. Xem kho sách | O(n) | Duyệt qua toàn bộ n đầu sách để in và cộng tổng tồn, tổng giá trị |
| 2. Nhập sách | O(n) | Tìm kiếm tuyến tính theo mã qua tối đa n đầu sách để kiểm tra trùng/tồn tại |
| 3. Bán sách | O(n) | Tìm đầu sách theo mã duyệt tối đa n phần tử trước khi trừ tồn |
| 4. Top 3 tồn nhiều nhất | O(n log n) | Sắp xếp bản sao gồm n đầu sách bằng sorted rồi lấy 3 phần tử đầu |
