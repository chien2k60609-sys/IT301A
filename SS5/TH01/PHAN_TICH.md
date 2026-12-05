# Phân tích và thiết kế: thẻ thành viên Highlands

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem lịch sử và điểm | Không nhập | In từng hóa đơn có STT và dòng "Điểm: <p> - Hạng: <hạng>" | Bẫy 1 (lịch sử rỗng): "Chưa có hóa đơn nào."; Bẫy 2 (hóa đơn < 10.000đ): 0 điểm |
| 2. Thêm hóa đơn | Số tiền (str) | "Đã thêm hóa đơn <tiền>. Điểm mới: <p>." | Bẫy 3 (ngoài 1.000..5.000.000 hoặc không phải số nguyên): "Lỗi: Số tiền phải là số nguyên từ 1.000 đến 5.000.000" |
| 3. Đếm hóa đơn lớn | Ngưỡng tiền (str) | "Có <k> hóa đơn từ <ngưỡng> trở lên." (bằng ngưỡng cũng tính) | Bẫy 1 (rỗng): 0 hóa đơn; Bẫy 3 (không phải số nguyên dương): "Lỗi: Ngưỡng phải là số nguyên dương" |
| 4. Hóa đơn lớn nhất | Không nhập | "Hóa đơn lớn nhất: <tiền>" | Bẫy 1 (rỗng): "Chưa có hóa đơn nào." |
| Menu chính | Lựa chọn 1-5 (str) | 1-4 chạy chức năng; 5 in "Cảm ơn quý khách. Hẹn gặp lại!" và thoát | Bẫy 4 (nhập sai): "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5." |

## 2. Luồng chương trình

```text
bills = make_bills()
lặp vô hạn:
    in menu chính
    nhập lựa chọn choice
    match choice:
        case "1": gọi show_history(bills)
        case "2": nhập tiền, gọi add_bill rồi in tiền và điểm mới (lỗi thì in "Lỗi: ...")
        case "3": gọi count_menu(bills)
        case "4": gọi largest(bills) rồi in hóa đơn lớn nhất (rỗng in "Chưa có hóa đơn nào.")
        case "5": in "Cảm ơn quý khách. Hẹn gặp lại!" rồi thoát
        case _: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
```

## 3. Ba hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| total_points | bills rỗng -> trả về 0 | (bills[0] // 10000) + total_points(bills[1:]) | Mỗi lần cắt bỏ bills[0], độ dài list giảm 1 nên sẽ về rỗng |
| count_big | bills rỗng -> trả về 0 | cộng 1 (nếu bills[0] >= threshold) + count_big(bills[1:], threshold) | Độ dài list giảm 1 mỗi lần gọi nên chắc chắn về rỗng |
| largest | rỗng -> None; 1 phần tử -> bills[0] | Lưu rest_biggest = largest(bills[1:]) rồi lấy số lớn hơn với bills[0] | Độ dài list giảm 1 mỗi lần gọi nên sẽ về 1 phần tử |

Chuỗi lời gọi của total_points([45000, 120000, 59000]):

```text
total_points([45000, 120000, 59000])
  = 4 + total_points([120000, 59000])
  = 4 + (12 + total_points([59000]))
  = 4 + (12 + (5 + total_points([])))
  = 4 + (12 + (5 + 0))
  = 21
```

## 4. Hội viên có 5.000 hóa đơn

- Chương trình bị lỗi RecursionError (vượt quá độ sâu đệ quy tối đa).
- Vì mặc định Python chỉ cho phép tối đa khoảng 1.000 tầng gọi đệ quy lồng nhau, mà 5.000 hóa đơn tạo ra 5.000 tầng gọi nên tràn ngăn xếp gọi hàm (call stack).
