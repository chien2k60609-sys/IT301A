# Phân tích lỗi: ước lượng chi phí thao tác

## 1. Các tham chiếu phải dịch

Xét list ["A", "B", "C", "D", "E", "F"] gồm 6 phần tử:

| Thao tác | Tham chiếu phải dịch | Số lượng | Mã hiện tại |
|---|---|---|---|
| pop(0) | Dịch 5 phần tử B..F sang trái | 5 | 6 (sai vì tính n - i) |
| pop(5) | Không phần tử nào dịch | 0 | 1 (sai vì thiếu - 1) |
| insert(0, x) | Dịch cả 6 phần tử A..F sang phải | 6 | 5 (sai vì trừ thêm 1) |
| insert(6, x) | Không phần tử nào dịch | 0 | -1 (sai vì trừ thêm 1) |

## 2. pop(-1)

- Mã cũ giữ nguyên i = -1 rồi lấy 6 - (-1) = 7 nên sai.
- Trước khi áp công thức n - 1 - idx, cần quy đổi -1 thành -1 + 6 = 5, khi đó kết quả là 6 - 1 - 5 = 0.

## 3. insert(99, x)

- Kẹp 99 xuống 6 xong, mã cũ lấy 6 - 6 - 1 = -1 nên ra số âm.
- Khi dùng công thức đúng n - idx sau khi kẹp idx về 0..6, kết quả là 6 - 6 = 0.

## 4. queue_cost: vì sao gấp đôi; công thức đóng

- Mã cũ lấy k * shift_cost("pop", n, 0) nên mỗi lượt đều tính là n tham chiếu thay vì giảm dần theo độ dài hàng còn lại; khi k = n ra n^2, gấp khoảng 2 lần thực tế.
- Tổng số lần dịch đúng khi k = n là (n - 1) + (n - 2) + ... + 0 = n * (n - 1) // 2.

## 5. Hàng 200.000 người: pop(0) và đảo một lần rồi pop()

- Dùng pop(0) phục vụ hết 200.000 người phải dịch 200.000 * 199.999 / 2 = 19.999.900.000 tham chiếu, độ phức tạp O(n^2).
- Đảo ngược hàng một lần (mất khoảng n bước) rồi lấy từng người bằng pop() cuối hàng (0 lần dịch mỗi lượt) chỉ tốn tổng cộng O(n) bước.

## 6. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Sau khi sửa |
|---|---|---|
| List rỗng: shift_cost("insert", 0, 5) | 0 | 0 |
| Chỉ số -n: shift_cost("pop", 4, -4) | 3 | 3 |
| insert chỉ số rất âm: shift_cost("insert", 4, -50) | 4 | 4 |
| k lớn hơn n: queue_cost(4, 10) | 6 | 6 |
