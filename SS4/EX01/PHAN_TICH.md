# Phân tích lỗi: điểm thưởng chuỗi ngày điểm danh

## 1. Ba câu hỏi kiểm tra cho streak_points (mã hiện tại)

| Câu hỏi | Trả lời | Đúng / Sai | Dòng lệnh |
|---|---|---|---|
| 1. Cơ sở trả đúng chưa? | Sai: bỏ sót n = 0, còn n = 1 lại trả 0 thay vì 100 | Sai | Dòng 7-8 (if n == 1: return 0) |
| 2. Phần ghép đúng chưa? | Sai: cộng thêm n thay vì 100 * n | Sai | Dòng 9 (return streak_points(n - 1) + n) |
| 3. Có tiến về cơ sở không? | Với n >= 1 có giảm về 1, nhưng n = 0 giảm xuống âm nên không gặp cơ sở | Sai (khi n = 0) | Dòng 9 (streak_points(n - 1)) |

## 2. Chạy tay streak_points(3)

| Lời gọi | Gọi tiếp | Giá trị trả về |
|---|---|---|
| streak_points(3) | streak_points(2) + 3 | 2 + 3 = 5 |
| streak_points(2) | streak_points(1) + 2 | 0 + 2 = 2 |
| streak_points(1) | Dừng (cơ sở n == 1) | 0 |

Ra 5 vì streak_points(1) trả về 0, rồi cộng thêm 2 và 3 thành 0 + 2 + 3 = 5.

## 3. streak_points(0) và cách sửa trường hợp cơ sở

- Lời gọi tiếp theo của streak_points(0) là streak_points(-1), rồi -2, -3...
- Không bao giờ gặp cơ sở vì điều kiện là n == 1 mà n giảm dần về âm nên Python báo lỗi RecursionError.
- Sửa trường hợp cơ sở thành: if n == 0: return 0.

## 4. Phần ghép đúng

- Phần ghép + n sai vì theo quy định ngày thứ n nhận 100 * n điểm chứ không phải n điểm.
- Viết lại phần ghép: return streak_points(n - 1) + 100 * n.

## 5. Ba câu hỏi kiểm tra cho count_digits

1. Cơ sở trả đúng chưa? Sai ở dòng 14-15 (if n < 10: return 0). Số có một chữ số phải trả về 1.
2. Phần ghép đúng chưa? Đúng ở dòng 16 (1 + count_digits(n // 10)).
3. Có tiến về cơ sở không? Đúng ở dòng 16 (n // 10 giảm dần số nguyên dương về nhỏ hơn 10).

## 6. Số lần gọi đệ quy và Big-O

- Với chuỗi n ngày, streak_points(n) gọi đệ quy thêm n lần (tổng cộng n + 1 lần gọi hàm tính cả lần đầu).
- Big-O thời gian: O(n).

## 7. Bộ dữ liệu thử

| Hàm | Đầu vào | Kết quả mong đợi | Kết quả sau khi sửa |
|---|---|---|---|
| streak_points | n = 0 (nhỏ nhất) | 0 | 0 |
| streak_points | n = 1 | 100 | 100 |
| streak_points | n = 7 | 2800 | 2800 |
| count_digits | n = 1 (nhỏ nhất) | 1 | 1 |
| count_digits | n = 45000 | 5 | 5 |
| count_digits | n = 1250000 | 7 | 7 |
