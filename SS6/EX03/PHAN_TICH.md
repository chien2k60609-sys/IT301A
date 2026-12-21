# Phân tích lỗi: hàng chờ đặt xe tại sân bay

## 1. Chạy tay kịch bản với mã hiện tại

| Thao tác | Nội dung hàng sau thao tác | Kết quả trả về |
|---|---|---|
| Thêm YC01, YC02, YC03, YC04 | ["YC01", "YC02", "YC03", "YC04"] | - |
| Gọi serve() thứ 1 | ["YC01", "YC02", "YC03"] | "YC04" |
| Gọi serve() thứ 2 | ["YC01", "YC02"] | "YC03" |
| Gọi position("YC04") | ["YC01", "YC02"] | Báo lỗi ValueError |

Thao tác làm sai thứ tự: hàm serve() dùng pop() nên lấy nhầm người đứng cuối hàng thay vì người đứng đầu.

## 2. serve đúng; Big-O; hàng 300 và 200.000 người

```python
def serve(self):
    if len(self._items) == 0:
        return None
    return self._items.pop(0)
```

- Thao tác pop(0) có Big-O là O(n) do phải dồn toàn bộ n - 1 phần tử phía sau về trước.
- Hàng 300 người: mỗi lần dồn tối đa gần 300 ô, xử lý rất nhanh, không gây treo màn hình.
- Hàng 200.000 người: nếu phục vụ hết cả hàng thì tổng số lượt dồn cỡ n(n - 1) / 2 (O(n^2)), màn hình sẽ chờ rất lâu.

## 3. position: vì sao nhỏ hơn một; mã không có

- Do self._items.index(code) đếm chỉ số bắt đầu từ 0, còn số thứ tự hiển thị cho khách đếm từ 1 nên bị thiếu 1 đơn vị.
- Khi mã không có trong danh sách, index(code) sẽ ném lỗi ValueError; khi viết lại bằng vòng lặp tìm kiếm, không thấy thì trả về None.

## 4. cancel

- Trong mã cũ, cancel gọi self._items.remove(code) nên sẽ báo lỗi ValueError khi mã không tồn tại trong hàng.
- Cách sửa: duyệt bằng vòng lặp tìm vị trí của code, thấy thì xóa bằng pop(idx) và trả về True, hết vòng lặp chưa thấy thì trả về False.

## 5. Số phần tử phải xét trong trường hợp xấu nhất

- Trong bản sửa dùng vòng lặp duyệt từ đầu, trường hợp xấu nhất (mã nằm cuối hàng hoặc không có trong hàng) thì cả position và cancel đều xét đúng n phần tử (O(n)).

## 6. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Sau khi sửa |
|---|---|---|
| Hàng rỗng: q = make(); q.position("YC01") | None | None |
| Hủy mã không có: q = make("YC05", "YC06"); q.cancel("YC99") | False | False |
| Mã đứng đầu: q = make("YC05", "YC06", "YC07"); q.position("YC05") | 1 | 1 |
| Mã đứng cuối: q = make("YC05", "YC06", "YC07"); q.position("YC07") | 3 | 3 |
