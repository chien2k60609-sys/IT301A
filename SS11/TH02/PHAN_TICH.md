# Phân tích và thiết kế: tổng đài Mobifone

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem hàng chờ | Không nhập | Từng dòng "i. CGxxx \| số điện thoại" và "Đang chờ: n cuộc gọi" | Hàng trống: in "Đang chờ: 0 cuộc gọi" |
| 2. Có cuộc gọi đến | Số điện thoại (str) | "Đã xếp CGxxx (số), vị trí n." | Bẫy 1 (thêm sau khi hết): head, tail đặt lại về node mới; Bẫy 3 (trùng số đang chờ): "Lỗi: Số <số> đang trong hàng chờ", số đã nghe xong gọi lại bình thường và cấp mã mới; Bẫy 4 (sai 10 số / không bắt đầu bằng 0): "Lỗi: Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0" |
| 3. Nhận cuộc gọi | Không nhập | "Đang nghe CGxxx (số)." | Bẫy 1 (lấy hết đưa head, tail về None); Bẫy 4 (hàng trống): "Lỗi: Không có cuộc gọi đang chờ" |
| 4. Xem cuộc gọi tiếp theo | Không nhập | "Tiếp theo: CGxxx (số)" | Bẫy 2 (không lấy ra): xem nhiều lần vẫn cùng cuộc gọi, size không đổi; Bẫy 4 (hàng trống): "Không có cuộc gọi đang chờ." |
| 5. Thoát và menu | Lựa chọn 1-5 (str) | Thoát in "Tổng đài kết thúc ca trực. Tạm biệt!" rồi dừng | Bẫy 4 (chọn sai menu): "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5." |

## 2. Luồng chương trình

```text
queue = make_queue()
lặp vô hạn:
    in menu chính (1-5)
    nhập lựa chọn choice
    nếu choice == "1": gọi waiting(queue) in từng cuộc gọi và "Đang chờ: <queue.size()> cuộc gọi"
    nếu choice == "2": nhập số -> gọi incoming(queue, phone); lỗi ValueError in "Lỗi: ..."
    nếu choice == "3": gọi answer(queue); lỗi ValueError in "Lỗi: ..."
    nếu choice == "4": gọi queue.peek(); lỗi IndexError in "Không có cuộc gọi đang chờ."
    nếu choice == "5": in "Tổng đài kết thúc ca trực. Tạm biệt!" rồi thoát
    ngược lại: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
```

## 3. Sơ đồ head, tail

```text
Ban đầu (make_queue):
head = CG001 -> CG002 -> CG003 -> None
                         ^ tail

Nhận CG001 (dequeue):
head = CG002 -> CG003 -> None
                ^ tail

Nhận CG002 (dequeue, còn 1 node):
head = CG003 -> None
       ^ tail

Nhận CG003 (dequeue phần tử cuối cùng):
head = None, tail = None

Có cuộc gọi mới CG005 (enqueue vào hàng rỗng):
head = CG005 -> None
       ^ tail
```

## 4. Big-O và so với list

- Vì sao cần cả head và tail: head dùng để lấy cuộc gọi ở đầu hàng trong O(1), còn tail dùng để nối cuộc gọi mới vào cuối hàng trong O(1) mà không phải duyệt từ đầu tới cuối mỗi lần thêm.
- Big-O các phương thức của LinkedQueue:
  - enqueue: O(1) (nối trực tiếp sau tail)
  - dequeue: O(1) (lấy và dời head sang head.next)
  - peek: O(1) (đọc trực tiếp head.value)
  - is_empty: O(1) (so sánh _size == 0)
  - size: O(1) (trả về _size)
- Vì sao list.pop(0) không phù hợp khi hàng chờ dài: mỗi lần lấy phần tử đầu của list n phần tử phải dời toàn bộ n - 1 phần tử phía sau sang trái một ô (O(n)), nên xử lý n cuộc gọi liên tiếp tốn O(n^2) và làm tổng đài chậm dần khi giờ cao điểm.
