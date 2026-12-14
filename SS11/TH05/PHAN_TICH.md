# Phân tích và thiết kế: hàng đợi thanh toán MoMo

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem hàng đợi | Không nhập | Từng dòng "YCxxxxx \| SĐT \| số tiền" và "Đang chờ: n yêu cầu" | Hàng trống: in "Đang chờ: 0 yêu cầu" |
| 2. Gửi yêu cầu | Số điện thoại, số tiền (str) | "Đã nhận YCxxxxx: <tiền>." (mã tăng liên tục không dùng lại) | Bẫy 4 (SĐT sai 10 số/không bắt đầu 0 hoặc tiền ngoài 1.000–50.000.000): "Lỗi: Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0" hoặc "Lỗi: Số tiền phải là số nguyên từ 1.000 đến 50.000.000" |
| 3. Xử lý yêu cầu | Số yêu cầu k (str) | Từng dòng "Đã xử lý YCxxxxx: <tiền>" theo thứ tự gửi | Bẫy 1 (k > số lượng): xử lý hết; Bẫy 4 (k <= 0 / không nguyên / hàng trống): "Lỗi: Số yêu cầu phải là số nguyên dương" hoặc "Lỗi: Không có yêu cầu đang chờ" |
| 4. Đo ba cách cài hàng đợi | Không nhập | Bảng thời gian n = 20.000, 40.000, 80.000 và dòng "80000 phần tử: list ... byte, deque ... byte" | Bẫy 2, 3 (dựng 3 hàng đợi ngoài phần tính giờ; bộ nhớ đo thật trên máy chạy) |
| 5. Thoát và menu | Lựa chọn 1-5 (str) | Thoát in "MoMo cảm ơn bạn!" rồi dừng | Bẫy 4 (chọn sai menu): "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5." |

## 2. Luồng chương trình

```text
queue = make_queue()
lặp vô hạn:
    in menu chính (1-5)
    nhập lựa chọn choice
    nếu choice == "1": duyệt queue.requests in từng yêu cầu rồi in "Đang chờ: <len> yêu cầu"
    nếu choice == "2": nhập SĐT, tiền -> gọi submit(queue, ...); lỗi ValueError in "Lỗi: ..."
    nếu choice == "3": nhập k -> gọi process(queue, k); lỗi ValueError in "Lỗi: ..."
    nếu choice == "4": gọi bench_drain(SIZES) và memory_report(80000) rồi in bảng kết quả
    nếu choice == "5": in "MoMo cảm ơn bạn!" rồi thoát
    ngược lại: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
```

## 3. Thời gian

| Cách | Lấy một phần tử (Big-O) | Lấy hết n phần tử (Big-O) |
|---|---|---|
| list.pop(0) | O(n) | O(n^2) |
| LinkedQueue | O(1) | O(n) |
| deque.popleft | O(1) | O(n) |

Phiên bản Python, máy đo: Python 3.12.10, Windows.

| n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms) |
|---|---|---|---|
| 20.000 | 92.6 | 9.7 | 2.0 |
| 40.000 | 301.7 (x3,3) | 21.3 (x2,2) | 3.9 (x2,0) |
| 80.000 | 1885.6 (x6,3) | 38.3 (x1,8) | 8.1 (x2,1) |

Khi n tăng gấp đôi: list.pop(0) tăng vọt (3,3 đến 6,3 lần) theo dạng O(n^2); còn cả LinkedQueue và deque.popleft đều tăng xấp xỉ 2 lần đúng quy luật tuyến tính O(n).

## 4. Bộ nhớ

- Với 80.000 phần tử trên máy đo: list tốn 640.056 byte, deque tốn 660.760 byte (chỉ chênh 20.704 byte, tức khoảng 20,2 KiB hay ~3,2%).
- So sánh LinkedQueue tự cài và collections.deque:
  - Tốc độ: cả hai cùng đạt O(1) khi lấy đầu, nhưng deque cài bằng ngôn ngữ C nên chạy nhanh hơn LinkedQueue viết bằng Python khoảng 4–5 lần (8,1 ms so với 38,3 ms ở 80.000 phần tử).
  - Bộ nhớ: deque lưu theo các khối mảng liên tiếp nên gọn gần tương đương list, trong khi LinkedQueue mỗi node là một đối tượng Python riêng (tốn thêm header, next, __dict__) nên tốn RAM hơn nhiều lần.
  - Công sức bảo trì: deque có sẵn trong thư viện chuẩn, đã kiểm thử kỹ và dùng ngay; LinkedQueue phải tự viết và tự giữ đúng head, tail, _size khi sửa đổi.

## 5. Kết luận

Ví MoMo nên chọn collections.deque cho hàng đợi yêu cầu thanh toán: vừa đảm bảo tốc độ O(1) ở hai đầu và nhanh hơn hẳn cả list lẫn LinkedQueue tự cài trong giờ cao điểm, vừa tiết kiệm bộ nhớ gần ngang list mà lại không tốn công viết và bảo trì cấu trúc liên kết thủ công.
