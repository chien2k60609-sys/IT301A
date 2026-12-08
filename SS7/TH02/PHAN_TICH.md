# Phân tích và thiết kế: sơ đồ ghế CGV

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem sơ đồ ghế | Không nhập | Vẽ sơ đồ A..E và dòng "Còn trống a/n ghế" | Sau khi đặt/hủy, số ghế trống và sơ đồ cập nhật đúng |
| 2. Đặt ghế | Tên ghế (str, vd a5) | "Đã đặt ghế A5." | Bẫy 2 (sai dạng: "Lỗi: Ghế không hợp lệ"; ngoài phòng: "Lỗi: Ghế ngoài phòng chiếu"); Bẫy 3: "Lỗi: Ghế <GHẾ> đã có người đặt" |
| 3. Hủy ghế | Tên ghế (str, vd c6) | "Đã hủy ghế C6." | Bẫy 2 (như trên); Bẫy 3: "Lỗi: Ghế <GHẾ> chưa được đặt" |
| 4. Tìm ghế ngồi cùng nhau | Số người k (str, 1..10) | "Gợi ý: <đầu> đến <cuối>" hoặc "Không còn đủ ghế liền nhau." | Bẫy 4 (đầu hàng, cuối hàng, cả hàng, không đủ); Bẫy 5 (ngoài 1..10): "Lỗi: Số người phải là số nguyên từ 1 đến 10" |
| Menu chính | Lựa chọn 1-5 (str) | 1-4 chạy chức năng; 5 in "Chúc quý khách xem phim vui vẻ!" và thoát | Bẫy 5 (nhập sai): "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5." |

## 2. Luồng chương trình

```text
hall = make_sample_hall()
lặp vô hạn:
    in menu chính
    nhập lựa chọn choice
    match choice:
        case "1": in render(hall) và số ghế trống/tổng
        case "2": nhập ghế, gọi book(hall, seat_text) (lỗi in "Lỗi: ...")
        case "3": nhập ghế, gọi cancel(hall, seat_text) (lỗi in "Lỗi: ...")
        case "4": nhập k (1..10), gọi find_block(hall, k) và in gợi ý
        case "5": in "Chúc quý khách xem phim vui vẻ!" rồi thoát
        case _: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
```

## 3. Sơ đồ tham chiếu; kiểm chứng bằng is

Với [["."] * 3] * 2 (dùng chung một list):

```text
hall ---> [ ref0, ref0 ]
              \    /
               v  v
            ['.', '.', '.']   (hall[0] is hall[1] -> True)
```

Với make_hall(2, 3) (tạo mỗi hàng là một list riêng):

```text
hall ---> [ ref0, ref1 ]
              |     |
              v     v
      ['.', '.', '.']   ['.', '.', '.']   (hall[0] is hall[1] -> False)
```

## 4. Công thức chỉ số và Big-O

Công thức đổi C5 thành chỉ số:
- Hàng: row = ord('C') - ord('A') = 2
- Ghế: col = int('5') - 1 = 4
-> Truy cập ô hall[2][4].

| Thao tác | Big-O theo R, C | Lý do |
|---|---|---|
| Đặt ghế (book) | O(1) | Truy cập trực tiếp hall[row][col] theo chỉ số |
| Đếm ghế trống (free_count) | O(R * C) | Duyệt qua toàn bộ R hàng và C ghế |
| Tìm khối ghế (find_block) | O(R * C) | Mỗi hàng duyệt đúng một lượt C ghế để đếm ghế trống liên tiếp |
