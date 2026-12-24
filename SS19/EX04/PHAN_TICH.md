# Phân tích lỗi: hai nút sắp xếp chuyến

## 1. by_price hiện tại: khóa và kết quả

Hàm `by_price` hiện tại dùng `key=lambda t: t[2]` (chỉ lấy giá), sau đó sắp xếp tại chỗ bằng `sort()`[cite: 1].

| Chuyến | Khóa | Vị trí trong kết quả |
|---|---|---|
| FT105 (13:00, 290, 4.6) | 290 | 4 |
| FT103 (09:15, 250, 4.6) | 250 | 1 |
| FT102 (07:00, 310, 4.8) | 310 | 6 |
| FT108 (06:30, 290, 4.9) | 290 | 5 |
| FT101 (05:30, 250, 4.8) | 250 | 2 |
| FT110 (10:00, 275, 4.6) | 275 | 3 |

Kết quả trả về: `FT103, FT101, FT110, FT105, FT108, FT102`[cite: 1].

* **Vì sao FT103 đứng trước FT101?** Cả hai chuyến đều có cùng giá là `250` (cùng khóa `250`). Do `sort()` / `sorted()` của Python có **tính ổn định (stable)**, khi khóa bằng nhau nó giữ nguyên thứ tự xuất hiện trong list đầu vào. Trong list gốc (thứ tự mở bán), `FT103` đứng ở vị trí trước `FT101`, nên sau khi sắp xếp `FT103` (09:15) vẫn đứng trước `FT101` (05:30).

## 2. Lỗi làm mất thứ tự mở bán

* Dòng code gây lỗi: `trips.sort(key=lambda t: t[2])`[cite: 1].
* Phương thức `.sort()` thực hiện sắp xếp **tại chỗ (in-place)**, trực tiếp thay đổi thứ tự các phần tử bên trong list gốc `trips` được truyền vào[cite: 1].
* Dù sau đó hàm có `return trips`[cite: 1], giá trị trả về chỉ là tham chiếu tới chính list đã bị biến đổi đó. Vì vậy khi in lại `codes(trips)` ở dòng cuối[cite: 1], list `trips` không còn giữ thứ tự mở bán ban đầu nữa.

## 3. Nếu viết return trips.sort(...)

* Nếu sửa thành `return trips.sort(key=...)`, hàm `by_price` sẽ trả về `None`, vì phương thức `.sort()` của list trong Python sắp xếp tại chỗ và luôn trả về `None`.
* Ở dòng in đầu tiên: `print("Giá thấp đến cao:", codes(by_price(trips)))`[cite: 1], hàm `codes(trips)` sẽ chạy `", ".join(t[0] for t in trips)`[cite: 1] với `trips = None`. Chương trình sẽ báo lỗi:
  `TypeError: 'NoneType' object is not iterable`

## 4. by_rating hiện tại: khóa và kết quả

Hàm `by_rating` hiện tại dùng `sorted(trips, key=lambda t: (t[3], t[2]), reverse=True)`[cite: 1].

| Chuyến | Khóa `(điểm, giá)` | Vị trí sau khi đảo (`reverse=True`) |
|---|---|---|
| FT105 (13:00, 290, 4.6) | `(4.6, 290)` | 4 |
| FT103 (09:15, 250, 4.6) | `(4.6, 250)` | 6 |
| FT102 (07:00, 310, 4.8) | `(4.8, 310)` | 2 |
| FT108 (06:30, 290, 4.9) | `(4.9, 290)` | 1 |
| FT101 (05:30, 250, 4.8) | `(4.8, 250)` | 3 |
| FT110 (10:00, 275, 4.6) | `(4.6, 275)` | 5 |

Kết quả trả về: `FT108, FT102, FT101, FT105, FT110, FT103`[cite: 1].

* **Các nhóm bằng điểm bị sai:** Do `reverse=True` đảo chiều **toàn bộ tuple** (đảo cả điểm lẫn giá), nên giá bị xếp giảm dần thay vì tăng dần:
  * Nhóm `4.8` điểm: `FT102` (310) đứng trước `FT101` (250). Đúng ra `FT101` phải đứng trước `FT102`.
  * Nhóm `4.6` điểm: `FT105` (290) → `FT110` (275) → `FT103` (250). Đúng ra phải là `FT103` (250) → `FT110` (275) → `FT105` (290).

## 5. Khóa đúng cho hai hàm

* **`by_price`**: `sorted(trips, key=lambda t: (t[2], t[1]))`
  * Tiêu chí chính: `t[2]` (giá tăng dần).
  * Tiêu chí phụ: `t[1]` (giờ khởi hành dạng `"HH:MM"`, so sánh chuỗi tăng dần sẽ cho giờ sớm trước).
* **`by_rating`**: `sorted(trips, key=lambda t: (-t[3], t[2]))`
  * Tiêu chí chính: `-t[3]` (đổi dấu điểm đánh giá để sắp xếp giảm dần khi Python xếp tăng dần).
  * Tiêu chí phụ: `t[2]` (giá giữ nguyên dấu dương để xếp tăng dần).
  * **Vì sao không cần `reverse=True`?** Vì dấu trừ `-` chỉ đảo chiều riêng cột điểm đánh giá (`-4.9 < -4.8 < -4.6`), trong khi cột giá vẫn giữ nguyên chiều tăng dần (`250 < 275 < 290`). Nếu thêm `reverse=True`, cả hai tiêu chí sẽ lại bị đảo ngược.

## 6. by_rating bằng hai lượt

Có thể tận dụng **tính ổn định** của `sorted()` để sắp xếp hai lượt (tiêu chí phụ trước, tiêu chí chính sau):


