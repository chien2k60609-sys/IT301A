# Phản biện mã do AI viết: báo cáo khách hàng thân thiết

## 1. Các bộ dữ liệu thử

| Bộ | Dữ liệu (buyers, min_orders) | Kết quả đúng | Kết quả của mã AI | Đúng / Sai | Sau khi sửa (hàm 1 / hàm 2) |
|---|---|---|---|---|---|
| 1 | (["KH01", "KH01", "KH02"], 2) | ['KH01'] | [] | Sai | ['KH01'] / ['KH01'] |
| 2 | (["KH03", "kh03 ", " kh03"], 2) | ['KH03'] | [] | Sai | ['KH03'] / ['KH03'] |
| 3 | (["kh01 ", "kh01 ", "kh01 "], 2) | ['KH01'] | ['kh01 '] | Sai | ['KH01'] / ['KH01'] |
| 4 | (["KH09", "KH09", "KH09", "KH02", "KH02", "KH02"], 2) | ['KH02', 'KH09'] | ['KH09', 'KH02'] | Sai | ['KH02', 'KH09'] / ['KH02', 'KH09'] |
| 5 | (["KH03", "KH01", "kh03 ", "KH02", " kh01", "KH03"], 2) | ['KH01', 'KH03'] | [] | Sai | ['KH01', 'KH03'] / ['KH01', 'KH03'] |
| 6 | (50.000 đơn, 25.000 khách, min_orders = 2) | 25.000 khách | [] (101.22s) | Sai | 25.000 khách / 25.000 khách |

## 2. Các lỗi tìm được

| Lỗi | Bộ dữ liệu làm lộ lỗi | Dòng lệnh gây lỗi | Nguyên nhân |
|---|---|---|---|
| 1 | Bộ 1: (["KH01", "KH01", "KH02"], 2) | buyers.count(b) > min_orders (dòng 10) | Dùng > thay vì >= nên sót khách có đúng min_orders đơn |
| 2 | Bộ 2, Bộ 3 | for b in buyers (dòng 9-11) | Không strip().upper() nên không gom được và sai định dạng |
| 3 | Bộ 4 | return result (dòng 12) | Không sắp xếp tăng dần trước khi trả về |

### Chạy tay lỗi 1
(["KH01", "KH01", "KH02"], 2):

| Lượt | b | count(b) | > 2 | result |
|---|---|---|---|---|
| 1 | "KH01" | 2 | Sai | [] |
| 2 | "KH01" | 2 | Sai | [] |
| 3 | "KH02" | 1 | Sai | [] |

### Chạy tay lỗi 2
(["KH03", "kh03 ", " kh03"], 2):

| Lượt | b | count(b) | > 2 | result |
|---|---|---|---|---|
| 1 | "KH03" | 1 | Sai | [] |
| 2 | "kh03 " | 1 | Sai | [] |
| 3 | " kh03" | 1 | Sai | [] |

### Chạy tay lỗi 3
(["KH09", "KH09", "KH09", "KH02", "KH02", "KH02"], 2):

| Lượt | b | count > 2 | not in result | result |
|---|---|---|---|---|
| 1 | "KH09" | Đúng | Đúng | ['KH09'] |
| 2-3 | "KH09" | Đúng | Sai | ['KH09'] |
| 4 | "KH02" | Đúng | Đúng | ['KH09', 'KH02'] |
| 5-6 | "KH02" | Đúng | Sai | ['KH09', 'KH02'] |

## 3. Độ phức tạp thật của mã AI

Số lần so sánh của count() với n đơn của n khách khác nhau: n * n = n^2.

Số lần so sánh của in result: 0 (nếu min_orders >= 2 vì không ai đủ ngưỡng), tối đa n(n - 1) / 2 (nếu tất cả đều vào result).

Big-O thời gian: O(n^2) ; bộ nhớ phụ: O(n).

Thời gian đo với 50.000 đơn: 101.22 giây (Python 3.12.10, Intel64 Family 6 Model 142 Stepping 10).

## 4. Nhật ký giữ – sửa – loại bỏ

| Phần trong mã của AI | Quyết định (giữ / sửa / loại bỏ) | Lý do |
|---|---|---|
| Vòng lặp for b in buyers | Sửa | Duyệt trên list mới đã strip().upper() để không sửa buyers gốc |
| buyers.count(b) > min_orders | Sửa | Đếm trên list đã chuẩn hóa và đổi > thành >= |
| b not in result và append | Giữ (hàm 1) / Loại bỏ (hàm 2) | Hàm 1 cần lọc trùng; hàm 2 gom nhóm sau khi sắp xếp nên không cần |
| Giá trị trả về result | Sửa | Thêm result.sort() để xếp tăng dần |
| Lời giải thích "O(n), bộ nhớ phụ O(1)" | Loại bỏ | Sai: thực tế mất O(n^2) thời gian và O(n) bộ nhớ |

## 5. Giải pháp thứ hai

Ý tưởng: Tạo list mới đã chuẩn hóa rồi sắp xếp tăng dần để các mã giống nhau đứng cạnh nhau, sau đó duyệt 1 lượt đếm từng nhóm.

Mã giả:

```text
nếu buyers rỗng: trả về []
sorted_buyers = sorted(b.strip().upper() cho b trong buyers)
current_code = sorted_buyers[0], count = 0, result = []
cho code trong sorted_buyers:
    nếu code == current_code: count += 1
    ngược lại:
        nếu count >= min_orders: thêm current_code vào result
        current_code = code, count = 1
nếu count >= min_orders: thêm current_code vào result
trả về result
```

| Tiêu chí | Mã AI đã sửa | Giải pháp thứ hai |
|---|---|---|
| Thời gian (Big-O) | O(n^2) | O(n log n) |
| Bộ nhớ phụ (Big-O) | O(n) | O(n) |
| Thời gian đo với 50.000 đơn | 92.70 giây | 0.03 giây |
| Dễ đọc | Rất dễ đọc | Dễ đọc |
| Phù hợp với 100 đơn / 50.000 đơn | 100 ổn / 50.000 quá chậm | Phù hợp cả 100 và 50.000 đơn |

Giải pháp chọn cho báo cáo quý và lý do: Chọn giải pháp thứ hai (loyal_customers_fast) vì cho cùng kết quả đúng, không dùng set/dict và chạy 50.000 đơn chỉ mất 0.03 giây.
