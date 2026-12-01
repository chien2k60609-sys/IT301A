# Phân tích lỗi: chia lô đơn hàng cho kho

## 1. Kiểu dữ liệu của batch / 2; biểu thức chia đôi làm tròn lên

- batch / 2 cho kiểu số thực (float).
- Biểu thức làm tròn lên: (batch + 1) // 2.
- Với 625 đơn: (625 + 1) // 2 = 313.

## 2. Chạy tay 1.000 đơn, sức chứa 500

| Lượt | batch trước | Điều kiện batch >= capacity | batch sau |
|---|---|---|---|
| 1 | 1000 | 1000 >= 500 (Đúng) | 500.0 |
| 2 | 500.0 | 500.0 >= 500 (Đúng) | 250.0 |

Vì sao bị chia thêm: Ở lượt 2, batch = 500 vẫn thỏa batch >= 500 nên bị chia tiếp.

Cách sửa điều kiện: Đổi thành batch > capacity.

## 3. Vì sao capacity = 0 làm vòng lặp không dừng

| Lượt | batch |
|---|---|
| 1 | 50.0 |
| 2 | 25.0 |
| 3 | 12.5 |

Vì sao không dừng: Dù dùng / hay //, số dương chia đôi mãi vẫn không thể âm nên điều kiện dừng với 0 luôn đúng.

Kiểm tra cần thêm trước vòng lặp: if capacity <= 0: return None.

## 4. Số lần chia đôi theo n

| n | Số lần chia |
|---|---|
| 1.000 | 1 |
| 10.000 | 5 |
| 100.000 | 8 |
| 1.000.000 | 11 |

Khi n tăng 10 lần, số lần chia tăng thêm khoảng 3 đến 4 lần.

## 5. Vì sao là O(log n)

- Mỗi lượt chia đôi số đơn nên số bước là log2 n, tức O(log n).
- Không cần ghi cơ số vì đổi cơ số log chỉ nhân thêm hằng số, mà Big-O bỏ qua hằng số.

## 6. Ước lượng với 8.000.000 đơn

- Ước lượng: 1.000.000 đơn chia 11 lần; 8.000.000 gấp 8 (2^3) lần nên tăng thêm 3 lần, thành 14 lần.
- Chạy kiểm chứng: split_batches(8000000, 500) ra (14, 489), đúng 14 lần.
