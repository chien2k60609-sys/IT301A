# Phân tích và thiết kế: đặt cọc CellphoneS

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem danh sách | Cách xem 1 hoặc 2; nếu 2 nhập từ vị trí (str) | 1: to_text() và "Tổng: n khách". 2: tối đa 3 dòng "p. KHxxx" | Bẫy 3 (trang cuối ở n - 1): chỉ in 2 khách còn lại; Bẫy 4, 5 (sai vị trí / sai menu phụ): "Lỗi: Vị trí phải..." hoặc "Lựa chọn không hợp lệ." |
| 2. Khách đặt cọc | Mã khách (str) | "Đã nhận cọc của KHxxx, vị trí n." (gõ thường như kh106 vẫn hợp lệ) | Bẫy 5 (sai dạng / mã trùng): "Lỗi: Mã khách phải có dạng KH và 3 chữ số" hoặc "Lỗi: Khách KHxxx đã có trong danh sách" |
| 3. Chèn khách ưu tiên | Mã khách, vị trí chèn (str) | "Đã chèn KHxxx vào vị trí p." (1 đến n + 1) | Bẫy 1, 2 (đầu/cuối/rỗng): cập nhật đúng head, tail; Bẫy 4, 5 (kiểm tra mã trước vị trí): sai báo "Lỗi: ..." tương ứng |
| 4. Hủy suất theo vị trí | Vị trí hủy (str) | "Đã hủy suất của KHxxx (vị trí p)." | Bẫy 1, 2 (hủy đầu/cuối): cập nhật head, lùi tail về node trước; Bẫy 4, 5 (trống / vị trí sai): "Lỗi: Danh sách đặt cọc đang trống" hoặc "Lỗi: Vị trí phải..." |
| 5. Thoát và menu | Lựa chọn 1-5 (str) | Thoát in "Đã lưu danh sách đặt cọc. Tạm biệt!" rồi dừng | Bẫy 5 (chọn sai menu chính): "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5." |

## 2. Luồng chương trình

```text
customers = make_list()
lặp vô hạn:
    in menu chính (1-5)
    nhập choice
    nếu choice == "1": hỏi 1 (in toàn bộ + Tổng) hoặc 2 (nhập vị trí -> page(customers, start))
    nếu choice == "2": nhập mã -> deposit(customers, code); lỗi ValueError in "Lỗi: ..."
    nếu choice == "3": nhập mã, vị trí -> prioritize(customers, code, pos); lỗi ValueError in "Lỗi: ..."
    nếu choice == "4": nhập vị trí -> cancel_at(customers, pos); lỗi ValueError in "Lỗi: ..."
    nếu choice == "5": in "Đã lưu danh sách đặt cọc. Tạm biệt!" rồi dừng
    ngược lại: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
```

## 3. Sơ đồ con trỏ khi chèn, hủy

```text
1) Chèn vào vị trí 1 (thêm KH200 trước head):
   new_node.next = head; head = new_node (tail giữ nguyên; nếu rỗng thì head = tail = new_node)
   [KH200] ---> head cũ (KH101) -> ... -> tail (KH106) -> None
   ^ head mới

2) Chèn vào giữa (thêm X vào sau node A, trước B):
   A -> B   ==>   new_node.next = A.next (B); A.next = new_node (head, tail không đổi)
   A -> X -> B

3) Chèn vào vị trí n + 1 (thêm KH201 sau tail):
   tail.next = new_node; tail = new_node (head không đổi)
   ... -> KH106 -> KH201 -> None
                   ^ tail mới

4) Hủy vị trí n (xóa tail hiện tại):
   đi tới prev ở vị trí n - 1: prev.next = None; tail = prev (nếu chỉ có 1 node thì head = tail = None)
   ... -> KH106 -> None   (bỏ KH201)
          ^ tail mới
```

## 4. Số node đi qua và Big-O

| Phương thức | Số node đi qua (vị trí k) | Big-O |
|---|---|---|
| get(index) | Đi từ head qua k node (index = k - 1) | O(n) |
| insert_at(index, value) | Kiểm tra count() qua n node; dời con trỏ vị trí 1 là 0 bước, vị trí n + 1 qua tail ngay, vị trí k ở giữa qua k - 1 node | O(n) |
| remove_at(index) | Kiểm tra count() qua n node; vị trí 1 đổi head ngay, vị trí k (kể cả n) qua k - 1 node để giữ node trước nó | O(n) |
| page(customers, start_text) | Gọi count() qua n node, rồi gọi get() tối đa 3 lần từ vị trí k (tối đa n bước mỗi lần) | O(n) |

## 5. So với list Python

- Chèn ở vị trí 1 (đầu danh sách):
  - Danh sách liên kết đơn: chỉ tạo node mới, cho new_node.next = head rồi gán head = new_node nên bước nối con trỏ chỉ tốn O(1), không phải dịch các phần tử phía sau (trong bài có gọi count() để kiểm tra phạm vi nên cả hàm insert_at là O(n)).
  - list Python (list.insert(0, x)): phải dịch toàn bộ n phần tử hiện có sang phải một vị trí nên luôn tốn O(n).
  - Bù lại, truy cập trực tiếp ở giữa (get) trên list Python tốn O(1) còn danh sách liên kết đơn phải đi từ head nên tốn O(n).
