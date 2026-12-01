# Phân tích và thiết kế: ước lượng thời gian chạy báo cáo đêm

## 1. Input / Output

| Hàm | Đầu vào | Hợp lệ | Trong các bẫy |
|---|---|---|---|
| normalize(complexity) | str | 1 trong 5 dạng chuẩn của SUPPORTED | Bẫy 1: vẫn chuẩn hóa được; Bẫy 2: None |
| estimate_steps(complexity, n) | str, int | Số bước nguyên (>= 1) | Bẫy 2, Bẫy 4: None; Bẫy 3 (n = 1): 1; Bẫy 5: số nguyên chính xác |
| growth_ratio(complexity, n1, n2) | str, int, int | Số thực (round 1 chữ số) | Bẫy 2, Bẫy 4: None |
| fits_window(complexity, n, steps_per_second, seconds) | str, int, int, int | "Kịp: ..." hoặc "Không kịp: ..." | Bẫy 2: "Không hỗ trợ..."; Bẫy 4: "Số lượng dữ liệu phải lớn hơn 0." |

## 2. Các bước chuẩn hóa

1. Bỏ mọi khoảng trắng.
2. Đổi o đầu thành O, phần trong ngoặc về chữ thường (N thành n).
3. Đổi ² thành ^2.
4. Tra bảng SUPPORTED (không có trả về None).

| Cách viết | Sau bước 1 | Sau bước 2 | Sau bước 3 | Kết quả |
|---|---|---|---|---|
| " o(log N) " | o(logN) | O(logn) | O(logn) | O(log n) |
| "O( n log n )" | O(nlogn) | O(nlogn) | O(nlogn) | O(n log n) |
| "O(n²)" | O(n²) | O(n²) | O(n^2) | O(n^2) |

## 3. Mã giả của estimate_steps; vì sao dùng halvings

```text
standard = normalize(complexity)
nếu standard == None hoặc n <= 0: trả về None
tính steps theo bảng (O(log n) gọi halvings(n), O(n log n) lấy n * halvings(n))
trả về max(1, steps)
```

Dùng halvings thay vì math.log để tính hoàn toàn bằng số nguyên (tránh sai số thực) và tận dụng hàm có sẵn.

## 4. growth_ratio của O(n) và O(log n)

- O(n): số bước bằng n nên tỉ lệ luôn bằng n2 / n1.
- O(log n): khi n tăng nhiều lần (1.000 lên 10.000), số lần chia đôi chỉ tăng thêm 4 (9 lên 13), nên 13 / 9 = 1.4 vẫn gần 1.

## 5. Độ phức tạp

| Hàm | Thời gian | Lý do |
|---|---|---|
| halvings | O(log n) | Mỗi vòng lặp chia đôi n (n // 2) đến khi còn 1 |
| estimate_steps | O(log n) | Gọi halvings(n) tối đa 1 lần; các lớp còn lại chỉ O(1) |

Ước lượng O(n^2) với n = 2.000.000 chạy tức thì vì chỉ tính 1 phép nhân n * n mất O(1), không chạy vòng lặp thật.
