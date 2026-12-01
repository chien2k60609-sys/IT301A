# Phân tích và thiết kế: khung giờ cao điểm

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| parse_hour(text) | Chuỗi (str) | Số nguyên 0..23 | Bẫy 1 (thừa khoảng trắng): vẫn ra giờ nguyên; Bẫy 2 (sai định dạng/ngoài khoảng): None |
| count_by_hour(times) | Danh sách chuỗi (list) | Bộ (list 24 số nguyên, số dòng lỗi) | Bẫy 1: cộng vào ô giờ; Bẫy 2: tăng số dòng lỗi; Bẫy 5 (rỗng/toàn lỗi): list 24 số 0 và số dòng lỗi |
| peak_hour_message(times) | Danh sách chuỗi (list) | Chuỗi thông báo giờ cao điểm, số đơn, số dòng lỗi | Bẫy 3 (bằng nhau): chọn giờ sớm hơn; Bẫy 4: thêm 0 phía trước (00, 08); Bẫy 5: "Chưa có đơn hàng hợp lệ. Bỏ qua X dòng lỗi." |

## 2. Vì sao 24 ô đếm là đủ; các ô khác 0 sau kịch bản chạy thử

Vì một ngày chỉ có 24 giờ (từ 0 đến 23) và chỉ cần tổng số đơn mỗi giờ nên không cần lưu từng đơn.

| Giờ | Số đơn |
|---|---|
| 9 | 1 |
| 13 | 2 |
| 20 | 3 |
| 21 | 2 |

## 3. Các bước kiểm tra trong parse_hour

1. Xóa khoảng trắng hai đầu bằng strip().
2. Kiểm tra độ dài đúng bằng 5 và ký tự ở giữa (vị trí 2) là dấu ":".
3. Kiểm tra 2 ký tự đầu và 2 ký tự cuối đều là chữ số (0-9).
4. Ép kiểu int() và kiểm tra giờ từ 0..23, phút từ 0..59.

Phải kiểm tra độ dài và dấu ":" trước khi gọi int() để tránh lỗi ValueError (làm sập chương trình) khi gặp chuỗi rỗng, chứa chữ hoặc sai định dạng.

## 4. Mã giả của peak_hour_message

```text
counts, invalid = count_by_hour(times)
best_hour = -1
best_count = 0

cho hour chạy từ 0 đến 23:
    nếu counts[hour] > best_count:   # Dùng dấu > (không dùng >=) để giữ giờ sớm hơn khi bằng nhau
        best_count = counts[hour]
        best_hour = hour

nếu best_count == 0:
    trả về "Chưa có đơn hàng hợp lệ. Bỏ qua {invalid} dòng lỗi."
ngược lại:
    trả về "Giờ cao điểm: {best_hour:02d}:00 - {best_hour:02d}:59 ({best_count} đơn). Bỏ qua {invalid} dòng lỗi."
```

## 5. Độ phức tạp

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---|---|
| parse_hour | O(1) | O(1) |
| count_by_hour | O(n) | O(1) |
| peak_hour_message | O(n) | O(1) |

So với cách lưu tất cả các giờ rồi sắp xếp: cách lưu và sắp xếp tốn thời gian O(n log n) và bộ nhớ O(n); còn cách dùng 24 ô đếm nhanh hơn với O(n) thời gian và chỉ tốn O(1) bộ nhớ.

## 6. Thêm khung giờ vắng nhất

- Chỉ cần duyệt lại 24 ô trong counts để tìm giờ có số đơn lớn hơn 0 và nhỏ nhất (không cần lưu thêm từng đơn).
- Độ phức tạp không thay đổi: thời gian vẫn O(n), bộ nhớ phụ vẫn O(1).
