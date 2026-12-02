# Phân tích và thiết kế: check-in Vietjet

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 (3 cách xem) | Cách xem 1-3 (str); nếu chọn 2/3 nhập thêm k (str) | Cách 1: in toàn bộ và "Tổng: n hành khách". Cách 2/3: in k người đầu/cuối (k > n in hết) | Bẫy 4 (k <= 0 hoặc không phải số nguyên): "Lỗi: Số hành khách phải là số nguyên dương" |
| 2 | Mã đặt chỗ, họ tên, hành lý kg (str) | "Đã check-in <mã> ở vị trí <i>/<n>." | Bẫy 1 & Bẫy 2 (mã sai, đã check-in, tên trống, kg ngoài 0..40): "Lỗi: <thông báo>", danh sách giữ nguyên |
| 3 (2 cách tìm) | Cách tìm 1-2 (str), mã đặt chỗ (str) | "Tìm tuần tự / Tìm có dừng sớm: <thông tin> (so sánh k mã)." hoặc "không có <mã>" | Bẫy 1 (mã sai định dạng): "Lỗi: Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số" |
| 4 | Không nhập | "Tổng hành lý: X kg. Vượt 20 kg: Y hành khách." | Danh sách rỗng: tổng 0 kg, 0 hành khách |
| Menu chính, menu phụ | Lựa chọn menu (str) | Chọn 1-4 gọi chức năng; chọn 5 in "Đóng quầy check-in. Chúc chuyến bay tốt đẹp!" và thoát | Bẫy 4: menu chính sai in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."; menu phụ sai in "Lựa chọn không hợp lệ." |

## 2. Luồng chương trình

```text
passengers = make_passengers()
lặp vô hạn:
    in menu chính
    nhập lựa chọn choice
    nếu choice == "1": gọi view_menu(passengers)
    nếu choice == "2": gọi checkin_menu(passengers)
    nếu choice == "3": gọi find_menu(passengers)
    nếu choice == "4": thống kê và in tổng kg, số khách vượt 20 kg
    nếu choice == "5": in "Đóng quầy check-in. Chúc chuyến bay tốt đẹp!" rồi thoát vòng lặp
    ngược lại: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
```

## 3. Số lần so sánh của hai cách tìm

| Mã | Tìm tuần tự | Tìm có dừng sớm |
|---|---|---|
| DN452 | 4 | 4 |
| CA000 | 6 | 3 |
| AA000 | 6 | 1 |
| ZZ999 | 6 | 6 |

Nhận xét và Big-O:
- Dừng sớm có lợi khi mã không có trong danh sách và nhỏ hơn mã cuối (ví dụ AA000, CA000).
- Dừng sớm không có lợi (bằng số bước tuần tự) khi mã có trong danh sách hoặc lớn hơn mọi mã hiện có (ví dụ ZZ999).
- Big-O xấu nhất: cả hai cách đều là O(n).

## 4. Chi phí check-in giữ thứ tự; bộ nhớ phụ của thống kê

- Check-in giữ thứ tự tốn O(n) bước: tối đa n bước để tìm vị trí chèn (kèm kiểm tra trùng), và tối đa n bước để dịch các phần tử phía sau khi dùng insert().
- Chức năng 4 chỉ cần bộ nhớ phụ O(1) vì chỉ dùng 2 biến tổng đơn lẻ (total_kg và over_limit) để cộng dồn khi duyệt danh sách, không tạo thêm list phụ.
