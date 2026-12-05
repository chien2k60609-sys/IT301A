# Phân tích và thiết kế: mã vận đơn J&T

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Kiểm tra mã (2 cách) | Chọn 1 hoặc 2 (str); chọn 1 nhập mã; chọn 2 nhập 9 chữ số | Cách 1: "Mã <mã> hợp lệ." hoặc "sai chữ số kiểm tra."; Cách 2: "Mã đầy đủ: JT..." | Bẫy 1 ("jt 8402-1937-52" thành JT8402193752); Bẫy 2: "Lỗi: Mã vận đơn phải gồm JT và 10 chữ số"; Bẫy 5: "Lỗi: Cần đúng 9 chữ số" |
| 2. Nhận đơn | Mã vận đơn, tên người nhận (str) | "Đã nhận <mã> cho <tên>. Có <n> đơn." | Bẫy 2 & Bẫy 4 (sai dạng, sai Luhn, đã nhận, thiếu tên): "Lỗi: <thông báo>", danh sách giữ nguyên |
| 3. Kiểm tra lô mã | Các mã cách nhau bởi dấu phẩy (str) | "Hợp lệ <a>/<n> mã." và "Mã sai: ..." (nếu có) | Bẫy 3 (lô rỗng hoặc không có mã sai): không in dòng "Mã sai:" |
| 4. Xem đơn đã nhận | Không nhập | In từng đơn có STT | Sổ rỗng: "Chưa có đơn nào." |
| Menu chính, menu phụ | Lựa chọn (str) | 1-4 chạy chức năng; 5 in "Đã đóng ca nhận hàng. Tạm biệt!" và thoát | Bẫy 5: menu phụ in "Lựa chọn không hợp lệ."; menu chính in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5." |

## 2. Luồng chương trình

```text
parcels = make_parcels()
lặp vô hạn:
    in menu chính
    nhập lựa chọn choice
    match choice:
        case "1": gọi check_menu() (match sub_choice: 1 kiểm tra mã, 2 tính chữ số kiểm tra)
        case "2": nhập mã và tên, gọi receive() (lỗi in "Lỗi: ...")
        case "3": nhập lô mã tách theo dấu phẩy, gọi invalid_codes() rồi in kết quả
        case "4": in danh sách parcels
        case "5": in "Đã đóng ca nhận hàng. Tạm biệt!" rồi thoát
        case _: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
```

## 3. Ba hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| clean | text == "" -> trả về "" | Bỏ qua nếu text[0] là " " hoặc "-", ngược lại lấy text[0].upper() + clean(text[1:]) | Độ dài chuỗi giảm 1 sau mỗi lần gọi nên sẽ về rỗng |
| luhn_sum | digits == "" -> trả về 0 | Tính giá trị chữ số cuối digits[-1] (gấp đôi nếu double, > 9 thì trừ 9) + luhn_sum(digits[:-1], not double) | Độ dài chuỗi giảm 1 mỗi lần cắt digits[:-1] nên sẽ về rỗng |
| invalid_codes | codes rỗng -> trả về [] | Kiểm tra codes[0].strip(), sai thì ghép vào trước kết quả invalid_codes(codes[1:]) | Số phần tử của list giảm 1 sau mỗi lần gọi nên sẽ về rỗng |

Chạy tay luhn_sum("8402193752", False):

| Tầng | Chữ số | Gấp đôi? | Giá trị cộng |
|---|---|---|---|
| 1 | 2 | Không | 2 |
| 2 | 5 | Có (5 * 2 = 10 -> 10 - 9) | 1 |
| 3 | 7 | Không | 7 |
| 4 | 3 | Có (3 * 2 = 6) | 6 |
| 5 | 9 | Không | 9 |
| 6 | 1 | Có (1 * 2 = 2) | 2 |
| 7 | 2 | Không | 2 |
| 8 | 0 | Có (0 * 2 = 0) | 0 |
| 9 | 4 | Không | 4 |
| 10 | 8 | Có (8 * 2 = 16 -> 16 - 9) | 7 |

Tổng trả về ở tầng 11 ("") là 0, cộng ngược lên: 2 + 1 + 7 + 6 + 9 + 2 + 2 + 0 + 4 + 7 = 40.

## 4. Chi phí chép chuỗi khi cắt text[1:]

- Với chuỗi dài n ký tự, các lần cắt text[1:] lần lượt chép n - 1, n - 2, ..., 1 ký tự.
- Tổng số ký tự phải chép là n(n - 1) / 2.
- Big-O thời gian của clean là O(n^2).
