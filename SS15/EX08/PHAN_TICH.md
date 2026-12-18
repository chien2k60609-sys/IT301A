# Phân tích lỗi: bộ nhớ đệm báo giá

## 1. Chạy tay kịch bản (mã hiện tại)

| Lần hỏi | Khóa | Gọi dịch vụ? | _cache sau lần hỏi |
|---|---|---|---|
| 1. quote(5.2, "Bike") | 5 | Có (trả 35400) | {5: 35400} |
| 2. quote(5.2, "Car") | 5 | Không (trả 35400) | {5: 35400} |
| 3. quote(5.8, "Bike") | 5 | Không (trả 35400) | {5: 35400} |
| 4. quote(5.24, "Bike") | 5 | Không (trả 35400) | {5: 35400} |

## 2. Khóa thiếu loại xe; vì sao không dùng list

- Car 5.2 km trả giá của Bike vì khóa của mã cũ chỉ là int(distance_km), thiếu thông tin vehicle (loại xe). Lần đầu hỏi Bike 5.2 km đã lưu 35400 vào khóa 5, nên khi hỏi Car 5.2 km vẫn ra khóa 5 và lấy nhầm giá Bike.
- Không dùng list [quãng đường, loại xe] làm khóa dict được vì list là kiểu dữ liệu có thể thay đổi (mutable), không băm được (unhashable) nên Python báo lỗi TypeError: unhashable type: 'list'. Phải dùng tuple vì tuple bất biến (immutable).

## 3. int hay round

| Quãng đường | int(distance_km) | round(distance_km, 1) |
|---|---|---|
| 5.2 | 5 | 5.2 |
| 5.24 | 5 | 5.2 |
| 5.8 | 5 | 5.8 |
| 5.25 | 5 | 5.2 |

- Dùng int: cả 4 số 5.2, 5.24, 5.8, 5.25 đều bị cắt phần thập phân nên trùng hết về cùng khóa 5.
- Dùng round(distance_km, 1): 5.2, 5.24 và 5.25 (Python 3 làm tròn nửa về số chẵn gần nhất) trùng về khóa 5.2, còn 5.8 tách riêng thành khóa 5.8 đúng như đặc tả.

## 4. Gọi dịch vụ với quãng đường nào

- Nếu gọi self._service.price với quãng đường gốc chưa làm tròn thì giá lưu trong bộ nhớ đệm sẽ phụ thuộc vào việc khách nào hỏi trước tiên.
- Ví dụ với cùng khóa (5.2, "Bike"): nếu hỏi 5.16 km trước thì cache lưu giá 35200; nhưng nếu hỏi 5.24 km trước thì cache lại lưu giá 35500 cho cùng một khóa (5.2, "Bike").

## 5. clear và clear()

- self._cache.clear chỉ là biểu thức lấy ra đối tượng phương thức clear chứ chưa gọi hàm nên hoàn toàn không xóa gì trong _cache; vì đây là một biểu thức hợp lệ nên Python không báo lỗi.
- Sửa bằng cách thêm dấu ngoặc gọi hàm: self._cache.clear().

## 6. Số lần gọi dịch vụ, thời gian tiết kiệm

- Tổng số lần gọi quote trong kịch bản là 1.005 lần (4 lần đầu + 1.000 lần hỏi lại Car 5.2 km + 1 lần giờ cao điểm).
- Sau khi sửa: gọi dịch vụ tổng cộng 4 lần (3 lần trước reset() và 1 lần sau reset()). Nếu không có bộ nhớ đệm sẽ phải gọi 1.005 lần.
- Số lần tiết kiệm được: 1.005 - 4 = 1.001 lần. Với 300 ms mỗi lần gọi, thời gian tiết kiệm là 1.001 x 300 = 300.300 ms = 300,3 giây.

## 7. Kích thước bộ nhớ đệm

- Bộ nhớ đệm không lớn mãi vì quãng đường từ 0.1 đến 50.0 km (làm tròn 0.1 km) chỉ có 500 mức, nhân với 2 loại xe thì số khóa tối đa chỉ khoảng 500 x 2 = 1.000 khóa.
- Bộ nhớ đệm không đáng dùng khi các yêu cầu hầu như không lặp lại (khóa toàn khác nhau nên tỉ lệ trúng thấp, tốn RAM vô ích), hoặc hệ số thay đổi liên tục khiến phải reset() quá thường xuyên, hoặc hàm gốc tính rất nhanh không tốn chi phí đáng kể.

## 8. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Sau khi sửa |
|---|---|---|
| Cùng quãng đường 2 loại xe: quote(5.2, "Bike"), quote(5.2, "Car") | 35400 và 90700, calls = 2 | 35400 và 90700, calls = 2 |
| Cùng làm tròn 0.1 km: quote(5.2, "Bike"), quote(5.24, "Bike") | Đều trả 35400, calls = 1 | Đều trả 35400, calls = 1 |
| Hỏi lại sau reset(): quote(5.2, "Car") -> surge=1.5 -> reset() -> quote(5.2, "Car") | size về 0 rồi trả 136100, calls = 2 | size = 0 rồi 136100, calls = 2 |
| Đổi surge=1.5 mà không reset(): quote(5.2, "Car") -> surge=1.5 -> quote(5.2, "Car") | Vẫn trả giá cũ 90700 từ cache, calls = 1 | Trả 90700, calls = 1 |
| Hỏi 1.000 lần cùng khóa (5.2, "Car") | calls = 1, size() = 1 | calls = 1, size() = 1 |
