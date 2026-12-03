# Phân tích lỗi: giao dịch lớn nhất tháng

## 1. largest([]) và cơ sở đúng

- Vì sao largest([]) gây IndexError: hàm chỉ kiểm tra len(transactions) == 1, nên khi truyền [] (độ dài 0) hàm không dừng ở cơ sở mà truy cập transactions[0], gây lỗi IndexError.
- Sửa cơ sở: thêm if not transactions: return None ở đầu hàm, giữ nguyên if len(transactions) == 1: return transactions[0].

## 2. Cây lời gọi

Với [1, 2, 3]:

```text
largest([1, 2, 3])
├── largest([2, 3])
│   ├── largest([3])
│   └── largest([3])
└── largest([2, 3])
    ├── largest([3])
    └── largest([3])
```

Với [3, 2, 1]:

```text
largest([3, 2, 1])
└── largest([2, 1])
    └── largest([1])
```

| List | Số lời gọi |
|---|---|
| [1, 2, 3] | 7 |
| [3, 2, 1] | 3 |

## 3. Số lời gọi đo được với list tăng dần

| Độ dài | Số lời gọi |
|---|---|
| 10 | 1023 |
| 15 | 32767 |
| 20 | 1048575 |

Vì sao list giảm dần nhanh: phần tử đầu luôn lớn hơn phần còn lại nên điều kiện if transactions[0] > largest(transactions[1:]) luôn đúng và return ngay, không chạy lần gọi đệ quy thứ hai (chỉ mất n lời gọi thay vì 2^n - 1).

## 4. Phần ghép mới; số lời gọi; Big-O

- Sửa phần ghép: lưu vào biến rest_max = largest(transactions[1:]) rồi so sánh transactions[0] với rest_max.
- Sau khi sửa, list dài n (n >= 1) luôn cần đúng n lời gọi.
- Big-O thời gian: O(n) theo số lời gọi (tính cả chi phí cắt lát transactions[1:] là O(n^2)).

## 5. Chi phí sao chép lát cắt

- Ở tầng dài k, lát cắt transactions[1:] dài k - 1 (lần lượt n - 1, n - 2, ..., 1).
- Tổng số phần tử được sao chép với list dài n là n(n - 1) / 2.
- Khi n chỉ vài trăm (ví dụ n = 300 chỉ chép 44.850 phần tử, mất chưa tới 1 ms) nên hầu như không ảnh hưởng.

## 6. Bộ dữ liệu thử

| Đầu vào | Kết quả mong đợi | Kết quả sau khi sửa |
|---|---|---|
| [] | None | None |
| [75000] | 75000 | 75000 |
| [10000, 20000, 30000] | 30000 | 30000 |
| [50000, 120000, 120000, 30000] | 120000 | 120000 |
