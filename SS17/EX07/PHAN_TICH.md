# Phân tích lỗi: bảng Flash Sale

## 1. Chạy tay thêm 89

Ban đầu `board = [49, 79, 99, 99, 149]`, `price = 89`. Sau `board.append(89)`, `board = [49, 79, 99, 99, 149, 89]` và `j = len(board) - 2 = 4`.

| j | So sánh | Dịch? | board |
|---|---|---|---|
| 4 | `4 > 0` và `149 >= 89` (Đúng) | Có (`board[5] = 149`) | `[49, 79, 99, 99, 149, 149]` |
| 3 | `3 > 0` và `99 >= 89` (Đúng) | Có (`board[4] = 99`) | `[49, 79, 99, 99, 99, 149]` |
| 2 | `2 > 0` và `99 >= 89` (Đúng) | Có (`board[3] = 99`) | `[49, 79, 99, 99, 99, 149]` |
| 1 | `1 > 0` và `79 >= 89` (Sai) | Không (dừng vòng lặp) | `[49, 79, 99, 99, 99, 149]` |

- Ô được đặt giá mới: `board[j + 1] = board[2] = 89` → `[49, 79, 89, 99, 99, 149]`.
- Giá trị trả về của mã hiện tại: `return j` nên trả về **`1`** (sai, đúng phải là `2`).

## 2. Thêm 29

Với bảng `[49, 79, 89, 99, 99, 99, 149]`, thêm `price = 29`:
- Các bước `j = 6, 5, 4, 3, 2, 1` đều thỏa `j > 0` và `board[j] >= 29`, nên lần lượt dịch `149, 99, 99, 99, 89, 79` sang phải một ô.
- Khi `j` giảm xuống **`0`**, điều kiện `while j > 0` bị **Sai** nên vòng lặp dừng ngay tại `j = 0`, **không xét phần tử `board[0] = 49`**.
- Sau đó `board[j + 1] = board[1] = 29`, khiến `29` bị kẹt ở ô `1` (sau `49`), không thể lên ô `0`.

## 3. Thêm 99 khi đã có hai món 99

Với bảng `[49, 79, 89, 99, 99, 149]`, thêm `price = 99`:
- Do mã hiện tại dùng `board[j] >= price`, hai món `99` cũ ở ô `3` và `4` đều thỏa `99 >= 99` nên bị dịch sang phải thành ô `4` và `5`.
- Món `99` mới được đặt vào **ô `3`** (trước hai món `99` cũ).
- Theo quy tắc đề bài (món mới đứng **sau** mọi món cùng giá đã có), món `99` mới phải được đặt ở **ô `5`**.
- Dòng gây khác biệt: `while j > 0 and board[j] >= price:` (dùng `>=` thay vì `>`).

## 4. Lỗi vị trí trả về

- Dòng làm vị trí trả về sai: `return j`. Khi vòng lặp dừng tại `j`, ô vừa chèn giá trị mới là `j + 1`, nên hàm luôn trả về nhỏ hơn thực tế 1 đơn vị.
- Với bảng trống `[]`: sau `board.append(59)`, `len(board) = 1` nên `j = len(board) - 2 = -1`. Vòng lặp `while` không chạy, `board[0] = 59`, và hàm `return j` nên trả về **`-1`**.

## 5. Danh sách lỗi và dữ liệu làm lộ

Có tất cả **3 lỗi**:

| Lỗi | Dòng | Dữ liệu làm lộ |
|---|---|---|
| Dùng `j > 0` thay vì `j >= 0` (bỏ sót ô `0`) | `while j > 0 and board[j] >= price:` | `board = [49]`, `price = 29` (giá mới nhỏ hơn phần tử đầu) |
| Dùng `>=` thay vì `>` (dịch cả món cùng giá) | `while j > 0 and board[j] >= price:` | `board = [99]`, `price = 99` (giá mới trùng giá đã có) |
| Trả về `j` thay vì `j + 1` (lệch -1) | `return j` | `board = []`, `price = 59` (bảng trống trả về `-1`) hoặc mọi test khác |

## 6. Số phép so sánh khi thêm một món

Sau khi sửa, thêm 1 món vào bảng đã xếp gồm `n` món (`n >= 1`):
- **Ít nhất:** **1** phép so sánh — xảy ra khi `price >= board[n - 1]` (món mới đắt nhất hoặc bằng món đắt nhất hiện có, vòng lặp dừng ngay ở lần kiểm tra đầu tiên).
- **Nhiều nhất:** **`n`** phép so sánh — xảy ra khi `price < board[0]` (món mới rẻ nhất sàn, phải so sánh và dịch toàn bộ `n` phần tử để lên ô `0`).
- *(Với bảng trống `n = 0`: **0** phép so sánh vì `j = -1` không vào vòng lặp).*

## 7. So với xếp lại cả bảng

Khi bảng đã xếp sẵn `n` món và ta thêm 1 món mới vào cuối:
- **Chèn một lượt (`insert_sorted`):** chỉ tốn từ **`1` đến `n`** phép so sánh (`O(n)`).
- **Gọi lại Insertion sort cho cả bảng (`n + 1` phần tử):** vẫn phải duyệt lại từ `i = 1` đến `n`, tốn ít nhất **`n`** phép so sánh (kể cả khi món mới đắt nhất) và tối đa khoảng **`2n - 1`** phép so sánh (khi món mới rẻ nhất, phải duyệt qua `n - 1` phần tử đầu tốn `n - 1` phép so sánh cộng thêm `n` phép ở lượt cuối).

Vì vậy chèn một lượt giúp bỏ qua hoàn toàn phần đã xếp, tiết kiệm đáng kể số phép so sánh khi hệ thống xử lý liên tục.

## 8. Bộ dữ liệu thử

| Dữ liệu | board và vị trí mong đợi | Kết quả sau khi sửa |
|---|---|---|
| Bảng trống: `[]`, thêm `59` | `[59]`, vị trí `0` | `[59]`, vị trí `0` (Đúng) |
| Giá rẻ nhất: `[49, 79]`, thêm `29` | `[29, 49, 79]`, vị trí `0` | `[29, 49, 79]`, vị trí `0` (Đúng) |
| Giá đắt nhất: `[29, 49, 79]`, thêm `199` | `[29, 49, 79, 199]`, vị trí `3` | `[29, 49, 79, 199]`, vị trí `3` (Đúng) |
| Giá trùng: `[49, 99, 99, 149]`, thêm `99` | `[49, 99, 99, 99, 149]`, vị trí `3` | `[49, 99, 99, 99, 149]`, vị trí `3` (Đúng) |
| Giá ở giữa: `[49, 79, 99, 149]`, thêm `89` | `[49, 79, 89, 99, 149]`, vị trí `2` | `[49, 79, 89, 99, 149]`, vị trí `2` (Đúng) |
```[cite: 4, 5, 6]
