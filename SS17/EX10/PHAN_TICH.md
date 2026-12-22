# Phân tích và thiết kế: thứ tự lấy hàng

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `priority_rank` | `label: str` (chuỗi mức ưu tiên) | `int`: `0` (Hỏa tốc), `1` (Nhanh), `2` (Tiêu chuẩn) | Bẫy 1 (`" hỏa tốc "`, `"NHANH"`): vẫn trả về `0`, `1`. Bẫy 2 (`"Siêu tốc"`, `""`): trả về `-1`. |
| `time_to_minutes` | `text: str` (chuỗi giờ `"HH:MM"`) | `int`: số phút từ `00:00` (`0` đến `1439`, ví dụ `"08:05"` → `485`) | Bẫy 2 (`"24:00"`, `"8:05"`, `"07:60"`, `"ab:cd"`, `""`): trả về `-1`. |
| `dispatch_order` | `orders: list[tuple[str, str, str]]` (list các bộ `(mã, mức ưu tiên, giờ)`) | `list[str]`: các dòng `"mã | Nhãn chuẩn | HH:MM"` đã xếp thứ tự, nối tiếp bằng các dòng `"Bỏ qua ..."` theo thứ tự nhận | Bẫy 1: in nhãn chuẩn (`Hỏa tốc`, `Nhanh`, `Tiêu chuẩn`). Bẫy 2: đơn sai được đẩy xuống cuối dạng `"Bỏ qua ..."`, không làm mất đơn hợp lệ (kiểm tra mức ưu tiên trước giờ). Bẫy 3: trùng mức và giờ thì xếp theo mã tăng dần. Bẫy 4: không sửa `orders`; nếu `orders` rỗng trả về `["Không có đơn"]`. Bẫy 5: xử lý `5.003` đơn gần xếp xong trong `< 1` giây. |

## 2. Dữ liệu dùng để so sánh hai đơn

Mỗi đơn hợp lệ được đóng gói thành một **tuple khóa sắp xếp** gồm 3 phần tử theo đúng thứ tự ưu tiên của quy tắc:
`(rank, minutes, code)`

- `rank`: số nguyên `0`, `1` hoặc `2` (từ `priority_rank`).
- `minutes`: số nguyên `0..1439` (từ `time_to_minutes`).
- `code`: chuỗi mã đơn (ví dụ `"LZ1003"`).

Vì Python so sánh tuple **từ trái sang phải** (so `rank` trước; nếu bằng nhau mới so `minutes`; nếu vẫn bằng nhau mới so `code`), nên chỉ cần **một phép so sánh** `key_a > key_b` là kiểm tra đủ cả 3 quy tắc.

**Mã giả khóa so sánh:**
```text
Đơn hợp lệ -> (priority_rank(label), time_to_minutes(time_text), order_id)
So sánh hai đơn A, B:
    A đứng sau B khi key(A) > key(B)
