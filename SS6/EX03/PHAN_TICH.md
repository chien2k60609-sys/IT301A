# Phân tích lỗi: hàng chờ đặt xe tại sân bay

## 1. Chạy tay kịch bản với mã hiện tại

| Thao tác | Nội dung hàng sau thao tác | Kết quả trả về |
|---|---|---|
| join YC01..YC04 | ["YC01", "YC02", "YC03", "YC04"] | None |
| serve() lần 1 | ["YC01", "YC02", "YC03"] | "YC04" |
| serve() lần 2 | ["YC01", "YC02"] | "YC03" |
| position("YC04") | ["YC01", "YC02"] | Lỗi ValueError: 'YC04' is not in list |

Thao tác làm sai thứ tự: serve() gọi self._items.pop() (lấy ở cuối hàng thay vì đầu hàng), khiến ai đặt sau lại được phục vụ trước.

## 2. serve đúng; Big-O; hàng 300 và 200.000 người

```python
def serve(self):
    if not self._items:
        return None
    return self._items.pop(0)
```

- Big-O của pop(0) là O(n), vì phải dồn n - 1 phần tử còn lại sang trái 1 ô.
- Hàng 300 người: tối đa vài trăm lượt dồn rất nhanh, không ảnh hưởng màn hình.
- Hàng 200.000 người: mỗi lượt serve() dồn tới gần 200.000 phần tử; nếu phục vụ cả hàng tốn cỡ n(n - 1) / 2 bước (O(n^2)), rất chậm.

## 3. position: vì sao nhỏ hơn một; mã không có

- Nhỏ hơn thực tế 1 đơn vị vì self._items.index(code) trả về chỉ số tính từ 0, trong khi số thứ tự cho hành khách đếm từ 1 (thiếu + 1).
- Khi mã không có trong hàng, index(code) báo lỗi ValueError làm dừng chương trình; cần kiểm tra code not in self._items để trả về None.

## 4. cancel

- cancel báo lỗi ValueError khi mã truyền vào không có trong self._items (do remove(code) báo lỗi nếu không tìm thấy).
- Sửa để trả False: kiểm tra if code not in self._items: return False trước khi gọi self._items.remove(code).

## 5. Số phần tử phải xét trong trường hợp xấu nhất

- Với mỗi hàm position và cancel trong bản sửa: nếu mã ở cuối hàng thì cả kiểm tra in và index()/remove() đều duyệt hết n phần tử (tổng cộng tối đa 2n lần xét, tức O(n)); nếu mã không có thì lệnh in duyệt hết n phần tử rồi trả về ngay (O(n)).

## 6. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Sau khi sửa |
|---|---|---|
| Hàng rỗng: q = RideQueue(); q.serve() | None | None |
| Hủy mã không có: q = make("YC01", "YC02"); q.cancel("YC09") | False | False |
| Mã đứng đầu: q = make("YC01", "YC02", "YC03"); q.position("YC01") | 1 | 1 |
| Mã đứng cuối: q = make("YC01", "YC02", "YC03"); q.position("YC03") | 3 | 3 |
