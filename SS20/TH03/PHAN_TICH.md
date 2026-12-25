# Phân tích và thiết kế: lịch suất chiếu CGV

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem lịch theo tiêu chí | Chọn `"1"` (`str`), sau đó chọn tiêu chí `"1"`, `"2"` hoặc `"3"` (`str`) | Danh sách 6 suất được in dạng `1. S02 \| 09:15 \| P1 \| Doraemon \| 120 ghế` theo đúng thứ tự tiêu chí; lịch gốc không đổi. | Nhập ngoài `1, 2, 3`: `Lỗi: Tiêu chí phải là 1, 2 hoặc 3` |
| 2. Đặt vé | Chọn `"2"` (`str`), `code` (`str`), `seats_text` (`str`) | `Đã đặt vé suất <mã>, còn <n> ghế` | Không thấy mã: `Lỗi: Không có suất <mã>`<br>Suất 0 ghế: `Lỗi: Suất <mã> đã hết vé`<br>Số vé `< 1`, `> ghế trống`, số thực, chữ, rỗng: `Lỗi: Số vé phải từ 1 đến <ghế trống>` |
| 3. Xem suất còn vé | Chọn `"3"` (`str`) | Danh sách các suất có `ghế trống > 0`, sắp xếp như tiêu chí `"1"`. | Suất đã về 0 ghế (như S04, hoặc suất vừa đặt hết) sẽ không xuất hiện. |
| 4. Thoát | Chọn `"4"` (`str`) | `Tạm biệt!` và kết thúc chương trình. | Nhập menu ngoài `1-4`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |

## 2. Luồng chương trình

1. Khởi tạo `shows = make_shows()`.
2. Lặp vô hạn:
   - Gọi `show_menu()`.
   - Đọc `choice = input("Chọn chức năng (1-4): ").strip()`.
   - Nếu `choice == "1"`: in menu phụ 3 tiêu chí, đọc `criterion`, gọi `show_rows(sort_shows(shows, criterion))`; bắt `ValueError` in `Lỗi: <thông báo>`.
   - Nếu `choice == "2"`: đọc `code` và `seats_text`, gọi `book(shows, code, seats_text)` và in kết quả; bắt `ValueError` in `Lỗi: <thông báo>`.
   - Nếu `choice == "3"`: gọi `show_rows(still_open(shows))`.
   - Nếu `choice == "4"`: in `Tạm biệt!` và `break`.
   - Khác: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.`.

## 3. Khóa tuple của ba tiêu chí, chạy tay tiêu chí 2

- **Tiêu chí `"1"` (giờ tăng, phòng tăng):** `(s[2], s[3])` — tức `(giờ, phòng)`.
- **Tiêu chí `"2"` (ghế giảm, giờ tăng, phòng tăng):** `(-s[4], s[2], s[3])` — tức `(-ghế trống, giờ, phòng)`.
- **Tiêu chí `"3"` (tên phim A-Z, giờ tăng):** `(s[1], s[2])` — tức `(tên phim, giờ)`.

**Cách Python so sánh hai tuple:** So sánh từ trái sang phải từng cặp phần tử ở cùng vị trí. Cặp đầu tiên khác nhau sẽ quyết định thứ tự; nếu bằng nhau mới xét tiếp phần tử kế tiếp.

**Chạy tay tiêu chí `"2"` trên 6 suất mẫu:**
- `S01`: `(-42, "19:30", 3)`
- `S02`: `(-120, "09:15", 1)`
- `S03`: `(-42, "09:15", 2)`
- `S04`: `(0, "21:50", 1)`
- `S05`: `(-80, "14:00", 2)`
- `S06`: `(-42, "19:30", 1)`

Xếp tăng dần theo khóa tuple:
1. `(-120, "09:15", 1)` -> **S02**
2. `(-80, "14:00", 2)` -> **S05**
3. `(-42, "09:15", 2)` -> **S03**
4. `(-42, "19:30", 1)` -> **S06**
5. `(-42, "19:30", 3)` -> **S01**
6. `(0, "21:50", 1)` -> **S04**

Thứ tự kết quả: `["S02", "S05", "S03", "S06", "S01", "S04"]`.

## 4. Vì sao `reverse=True` sai

Nếu dùng khóa `(s[4], s[2], s[3])` kèm `reverse=True`, Python sẽ đảo ngược toàn bộ thứ tự của cả 3 thành phần: **ghế giảm, giờ giảm, phòng giảm**.

Ở nhóm cùng có 42 ghế trống (`S01`, `S03`, `S06`):
- Thứ tự đúng phải là: `S03 (09:15, P2)` -> `S06 (19:30, P1)` -> `S01 (19:30, P3)`.
- Khi dùng `reverse=True`, thứ tự bị đảo thành: `S01 (19:30, P3)` -> `S06 (19:30, P1)` -> `S03 (09:15, P2)` (giờ muộn và phòng lớn lại đứng trước giờ sớm và phòng nhỏ).

## 5. Big-O, `sorted` và `list.sort()`

- **Big-O của `sort_shows`:** $O(n \log n)$ vì hàm gọi `sorted()` đúng một lần (Python sử dụng thuật toán Timsort). Với $n = 20.000$ suất, hoàn thành trong chưa đầy 1 giây (dưới giới hạn 2 giây).
- **`sorted()` vs `list.sort()`:**
  - `sorted(shows, key=...)` trả về một **list mới** đã được sắp xếp và giữ nguyên thứ tự gốc của `shows`.
  - `shows.sort()` sắp xếp **tại chỗ** (in-place) làm mất thứ tự lên lịch ban đầu của `shows` và trả về `None`.
