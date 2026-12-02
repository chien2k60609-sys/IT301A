# Phân tích và thiết kế: báo cáo cuối ca The Coffee House

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Ghi đơn mới | STT món 1-5, số ly 1-20 (str) | "Đã ghi TCHxxxx: k ly <món>." | Bẫy 5 (món ngoài 1-5, ly ngoài 1-20/chữ): "Lỗi: Món phải là số từ 1 đến 5" hoặc "Lỗi: Số ly phải là số nguyên từ 1 đến 20" |
| 2. Báo cáo cuối ca | Không nhập | "Tổng: a ly, b món.", "Bán chạy nhất: <món> (k ly).", "3 đơn gần nhất: ..." | Bẫy 1 (bằng ly lấy món xuất hiện trước); Bẫy 2 (sổ rỗng): "Ca này chưa có đơn nào." |
| 3. Tra cứu đơn | Mã đơn (str) | "<mã>: <số ly> ly <tên món>." | Không tìm thấy: "Không tìm thấy đơn." |
| 4. Đo so sánh | Không nhập | Bảng thời gian (ms) bản cũ và bản mới với n = 5000, 10000, 20000 | Không có |
| Menu chính | Lựa chọn 1-5 (str) | 1-4 chạy chức năng; 5 in "Đã chốt ca. Hẹn gặp lại!" và thoát | Bẫy 5 (nhập sai): "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5." |

Luồng chương trình:
Khởi tạo orders = make_orders(), lặp menu 1-5 gọi add_menu / report_menu / find_order / benchmark_menu, chọn 5 thì in lời chào và thoát.

## 2. Các đoạn của report_slow

| Đoạn | Việc làm | Thao tác list | Số bước theo n, d | Big-O |
|---|---|---|---|---|
| 1 (dòng 27-30) | Lọc d món khác nhau | Kiểm tra not in drinks, nối drinks + [order[1]] | n * d + d^2 | O(n * d) |
| 2 (dòng 31-38) | Đếm số ly từng món, tìm bán chạy nhất | Vòng lặp lồng for drink in drinks và for order in orders | d * n | O(n * d) |
| 3 (dòng 39-41) | Tính tổng số ly | Duyệt tuần tự orders | n | O(n) |
| 4 (dòng 42-46) | Lấy top đơn gần nhất | insert(0, ...) lặp n lần rồi pop() ở cuối | n(n - 1) / 2 + (n - top) | O(n^2) |

Đoạn làm bản cũ chậm nhất khi n lớn là đoạn 4 (insert(0, order[0]) tốn O(n^2) do mỗi lần chèn đầu phải dịch toàn bộ phần tử sang phải, kể cả khi số món d nhỏ cố định).

## 3. Thiết kế report_fast

- Đoạn 1, 2, 3 gộp lại: duyệt orders 1 lượt (O(n)) để cộng total và gom (tên món, vị trí đầu tiên, số ly) vào list pairs, rồi sắp xếp pairs.sort() (O(n log n)) và duyệt 1 lượt đếm nhóm để tìm số món và món bán chạy nhất (dùng vị trí đầu tiên để bằng nhau vẫn lấy món xuất hiện trước).
- Đoạn 4: thay insert(0) và pop() bằng duyệt ngược chỉ số cuối của orders tối đa top phần tử rồi append vào recent (O(min(top, n)), chỉ O(1) khi top = 3).
- Không dùng dict, set, insert(0), pop(0), nối + trong vòng lặp, và không làm thay đổi orders.

## 4. Big-O và số đo

| Bản | Big-O thời gian | Bộ nhớ phụ |
|---|---|---|
| report_slow | O(n^2) | O(n) |
| report_fast | O(n log n) | O(n) |

Phiên bản Python, máy đo: Python 3.12.10, Intel64 Family 6 Model 142 Stepping 10, GenuineIntel.

| n | Bản cũ (ms) | Bản mới (ms) |
|---|---|---|
| 5.000 | 40.4 | 7.1 |
| 10.000 | 115.2 | 12.7 |
| 20.000 | 378.7 | 41.6 |

## Nghiên cứu mở rộng

Cách đo thời gian đáng tin:
- time.perf_counter() dùng bộ đếm độ phân giải cao nhất để đo khoảng thời gian thực thi (tính hiệu end - start).
- timeit.repeat() tự động tắt Garbage Collector khi đo và chạy lặp lại nhiều lần theo từng nhóm (number), trả về danh sách kết quả.
- Nên lấy giá trị nhỏ nhất (min - phản ánh tốc độ thuần của thuật toán ít bị nhiễu nhất) hoặc trung vị (median - tránh bị ảnh hưởng bởi các lần giật bất thường) thay vì tin vào 1 lần đo đơn lẻ.

| Cách đo | Nhỏ nhất | Lớn nhất | Trung vị |
|---|---|---|---|
| 20 lần perf_counter | 81.16 ms | 150.54 ms | 98.40 ms |
| timeit.repeat | 77.99 ms | 85.83 ms | 79.03 ms |

Giải thích: Các lần đo perf_counter chênh nhau nhiều (81.16 ms đến 150.54 ms) do CPU bận chạy các tiến trình nền của Windows, bộ nhớ đệm (cache) nóng/lạnh khác nhau và Python chạy Garbage Collector bất chợt. Còn timeit.repeat tắt GC và chạy theo lô 10 lần nên các kết quả ổn định và sát nhau hơn (77.99 ms đến 85.83 ms).

Nguồn đã đọc:

1. Tài liệu chính thức Python 3 - module time (time.perf_counter): https://docs.python.org/3/library/time.html
2. Tài liệu chính thức Python 3 - module timeit (timeit.repeat) và phần trả lời tổng hợp của trợ lý AI: https://docs.python.org/3/library/timeit.html
