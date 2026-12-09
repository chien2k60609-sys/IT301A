# Phân tích lỗi: đếm và tìm bài hát trong danh sách phát

## 1. Chạy tay count() trên danh sách bốn bài

| Vòng lặp | current trước vòng | total sau vòng | current sau vòng |
|---|---|---|---|
| 1 | ZM001 | 1 | ZM002 |
| 2 | ZM002 | 2 | ZM003 |
| 3 | ZM003 | 3 | ZM004 |

Vòng lặp dừng khi current ở node cuối ZM004 (vì ZM004.next là None). Node ZM004 chưa được đếm nên kết quả bị thiếu 1.

## 2. Điều kiện đúng của vòng while trong count

Đổi thành: while current is not None:

## 3. Vì sao empty.count() báo AttributeError? Sau khi sửa còn lỗi không?

- Danh sách rỗng có self.head là None, nên current là None. Điều kiện current.next is not None gọi .next trên None nên báo AttributeError.
- Sau khi đổi sang while current is not None:, với danh sách rỗng vòng lặp không chạy và trả về 0, không còn lỗi.

## 4. Trong find, biến nào bị dời đi? Sau find("ZM003"), head trỏ tới node nào?

- Biến bị dời đi là self.head (do lệnh self.head = self.head.next).
- Sau lệnh find("ZM003"), self.head đang trỏ tới node ZM003.

## 5. Các node ZM001, ZM002 còn trong bộ nhớ không? Còn đi tới được không?

- Không còn cách nào đi tới ZM001, ZM002 vì self.head (lối vào duy nhất của danh sách) đã trỏ sang ZM003.
- Khi không còn tham chiếu nào trỏ tới, bộ dọn rác của Python sẽ thu hồi ZM001 và ZM002 khỏi bộ nhớ.

## 6. Vì sao find("ZM999") trả về 2? Khi không tìm thấy phải trả về gì?

- Do lần find("ZM003") trước đó đã làm self.head dời sang ZM003, danh sách chỉ còn 2 node (ZM003, ZM004).
- Khi tìm "ZM999" không thấy, vòng lặp chạy hết 2 node nên position tăng lên 2 và hàm lại return position.
- Khi không tìm thấy, find phải trả về None.

## 7. Vòng lặp của find viết lại với biến current

```python
position = 0
current = self.head
while current is not None:
    if current.value == code:
        return position
    current = current.next
    position += 1
return None
```

## 8. Big-O thời gian của count và find, kèm lý do

- count có Big-O thời gian là O(n) vì phải đi qua toàn bộ n node từ đầu đến cuối.
- find có Big-O thời gian là O(n) vì trường hợp xấu nhất (bài ở cuối hoặc không có) phải duyệt qua cả n node.
