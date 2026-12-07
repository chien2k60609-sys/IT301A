# Phân tích lỗi: ước lượng chi phí thao tác

## 1. Các tham chiếu phải dịch

Với list ["A", "B", "C", "D", "E", "F"] (n = 6):

| Thao tác | Tham chiếu phải dịch | Số lượng | Mã hiện tại |
|---|---|---|---|
| pop(0) | B, C, D, E, F sang trái 1 ô | 5 | 6 (dư 1 vì dùng n - i) |
| pop(5) | Không có | 0 | 1 (dư 1) |
| insert(0, x) | A, B, C, D, E, F sang phải 1 ô | 6 | 5 (thiếu 1 vì dùng n - i - 1) |
| insert(6, x) | Không có | 0 | -1 (thiếu 1) |

## 2. pop(-1)

- Mã hiện tại không đổi chỉ số âm nên tính trực tiếp 6 - (-1) = 7.
- Chỉ số -1 phải đổi thành -1 + 6 = 5 trước khi áp công thức n - i - 1 = 6 - 5 - 1 = 0.

## 3. insert(99, x)

- Sau khi kẹp 99 về 6, mã hiện tại tính sai n - i - 1 = 6 - 6 - 1 = -1 nên ra số âm.
- Kẹp chỉ số rồi áp công thức đúng n - i thì ra 6 - 6 = 0.

## 4. queue_cost: vì sao gấp đôi; công thức đóng

- Mã hiện tại tính k * shift_cost("pop", n, 0) = k * n (giả sử hàng luôn dài n và dùng công thức dư 1), nên với k = n ra n^2, lớn hơn gấp đôi thực tế.
- Thực tế mỗi lần pop(0) hàng ngắn đi 1 người, lần thứ t dịch n - t - 1 tham chiếu.
- Công thức đóng khi k = n: n * (n - 1) // 2.

## 5. Hàng 200.000 người: pop(0) và đảo một lần rồi pop()

- Phục vụ bằng pop(0): dịch tổng cộng 200.000 * 199.999 / 2 = 19.999.900.000 tham chiếu, Big-O là O(n^2).
- Đảo hàng một lần rồi phục vụ bằng pop(): đảo mất n bước, mỗi lần pop() cuối hàng dịch 0 tham chiếu, tổng cộng khoảng n bước (200.000), Big-O là O(n).

## 6. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Sau khi sửa |
|---|---|---|
| List rỗng: queue_cost(0, 3) | 0 | 0 |
| Chỉ số -n: shift_cost("pop", 6, -6) | 5 | 5 |
| insert chỉ số rất âm: shift_cost("insert", 6, -99) | 6 | 6 |
| k lớn hơn n: queue_cost(5, 9) | 10 | 10 |
