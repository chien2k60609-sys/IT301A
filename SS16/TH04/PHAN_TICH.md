# Phân tích và thiết kế: soát vé Lotte Cinema

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Quét vé | `code_text` (`str`) | `Mời vào, ghế <ghế>.` | - Vé lạ hoặc đã hoàn: `Lỗi: Vé không thuộc suất chiếu này: <MÃ>`<br>- Vé quét lần 2: `Lỗi: Vé <MÃ> đã quét, ghế <ghế>` |
| 2. Hoàn vé | `code_text` (`str`) | `Đã hoàn vé, ghế <ghế> được mở bán lại.` | - Vé lạ hoặc đã hoàn: `Lỗi: Vé không thuộc suất chiếu này: <MÃ>`<br>- Vé đã quét: `Lỗi: Vé đã quét, không hoàn được` |
| 3. Thống kê suất chiếu | `sub_choice` (`"1"` hoặc `"2"`) | - `1`: `Đã vào k/n khách`<br>- `2`: `Chưa vào: <mã (ghế), ...>` | - Tất cả đã vào: `Chưa vào: không có`<br>- Nhập menu phụ sai: `Lựa chọn không hợp lệ.` |
| 4. Thoát | Lựa chọn `"4"` (`str`) | `Đã vào k/n khách. Đóng cửa phòng chiếu!` | - Nhập menu chính sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |

## 2. Luồng chương trình

1. Khởi tạo `tickets = make_show()` (dict mã vé -> ghế) và `scanned = set()` (tập rỗng các mã vé đã quét).
2. Vòng lặp `while True`:
   - In menu chính bằng `show_menu()` và đọc `choice` (đã `.strip()`).
   - Chọn `"1"`: đọc mã vé, gọi `scan(tickets, scanned, code_text)` trong `try/except ValueError`. Hợp lệ thì in ghế mời vào, lỗi thì in `Lỗi: <thông báo>`.
   - Chọn `"2"`: đọc mã vé, gọi `refund(tickets, scanned, code_text)` trong `try/except ValueError`. Hợp lệ thì in xác nhận hoàn vé, lỗi thì in `Lỗi: <thông báo>`.
   - Chọn `"3"`: in menu phụ và đọc `sub_choice`:
     - `"1"`: in kết quả `arrived_line(tickets, scanned)`.
     - `"2"`: gọi `not_arrived(tickets, scanned)`. Nếu list rỗng in `Chưa vào: không có`, ngược lại nối bằng `", "`.
     - Khác: in `Lựa chọn không hợp lệ.`.
   - Chọn `"4"`: in dòng `Đã vào k/n khách. Đóng cửa phòng chiếu!` và `break` để thoát.
   - Khác: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.`.

## 3. Sau từng thao tác

(Theo kịch bản chạy thử màn hình mẫu và `KEYS` trong `kiem_tra.py`)

| Thao tác | `scanned` | Số vé của suất | Kết quả |
|---|---|---|---|
| Bắt đầu | `{}` | 8 | Chờ thao tác |
| Quét `LT1001` | `{"LT1001"}` | 8 | Mời vào, ghế F07. |
| Quét `lt1001` | `{"LT1001"}` | 8 | Lỗi: Vé LT1001 đã quét, ghế F07 |
| Quét `LT2001` | `{"LT1001"}` | 8 | Lỗi: Vé không thuộc suất chiếu này: LT2001 |
| Quét `lt1003` | `{"LT1001", "LT1003"}` | 8 | Mời vào, ghế G01. |
| Hoàn `LT1005` | `{"LT1001", "LT1003"}` | 7 | Đã hoàn vé, ghế H10 được mở bán lại. |
| Hoàn `LT1003` | `{"LT1001", "LT1003"}` | 7 | Lỗi: Vé đã quét, không hoàn được |
| Quét `LT1005` | `{"LT1001", "LT1003"}` | 7 | Lỗi: Vé không thuộc suất chiếu này: LT1005 |

## 4. Dict, set và Big-O

- **Vì sao `tickets` là `dict`?** Vì mỗi mã vé cần gắn với số ghế tương ứng (`mã vé -> ghế`) để tra cứu ghế nhanh khi quét vé hoặc in danh sách chưa vào, đồng thời `dict` trong Python giữ nguyên thứ tự thêm vào (thứ tự bán).
- **Vì sao `scanned` là `set`?** Vì `scanned` chỉ cần lưu tập hợp các mã vé đã quét (không trùng lặp, không cần gắn thêm giá trị phụ) và kiểm tra `code in scanned` với tốc độ rất nhanh nhờ bảng băm.
- **Độ phức tạp Big-O:** (với $N$ là số lượng vé của suất chiếu)
  - `scan`: **$O(1)$** (kiểm tra trong `dict`, kiểm tra trong `set`, thêm vào `set` đều là $O(1)$ trung bình).
  - `refund`: **$O(1)$** (kiểm tra trong `dict`, `set` và xóa bằng `pop()` đều là $O(1)$ trung bình).
  - `not_arrived`: **$O(N)$** (cần duyệt qua toàn bộ `tickets` để giữ thứ tự bán, mỗi bước kiểm tra `code not in scanned` tốn $O(1)$).
