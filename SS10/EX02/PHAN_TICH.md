# Phân tích lỗi: kiểm tra dấu ngoặc trong mẫu tin nhắn

## 1. matches của mã hiện tại; viết lại

- Trong mã hiện tại, matches("{", "]") kiểm tra "{" in "([{" và "]" in ")]}" đều đúng nên trả về True (sai, vì đây không phải cùng một cặp).
- Viết lại để chỉ 3 cặp (), [], {} trả True:

```python
def matches(open_ch, close_ch):
    return (
        (open_ch == "(" and close_ch == ")")
        or (open_ch == "[" and close_ch == "]")
        or (open_ch == "{" and close_ch == "}")
    )
```

## 2. Chạy tay mẫu thiếu dấu đóng

Xét is_balanced("Đơn (dự kiến {ngay}") với mã hiện tại:

| Ký tự | Ngăn xếp sau ký tự |
|---|---|
| '(' | ['('] |
| '{' | ['(', '{'] |
| '}' | ['('] |

Hết chuỗi, ngăn xếp vẫn còn ['('] (chưa được đóng), nhưng dòng cuối viết return True nên hàm trả True (sai, đáng lẽ phải trả False).

## 3. Chạy tay mẫu đóng thừa; cách sửa

- Chạy is_balanced("Hoàn tiền) cho đơn {ma_don}"): từ đầu tới hết chữ "Hoàn tiền", chưa gặp dấu mở nào nên stack vẫn rỗng [].
- Khi gặp dấu ')' đầu tiên, nhánh elif ch in ")]}" chạy tới dòng top = stack.pop() (dòng 14 của mã gốc) và báo lỗi IndexError: pop from empty list vì gọi pop trên list rỗng.
- Cách sửa: kiểm tra if not stack: return False ngay trước dòng top = stack.pop().

## 4. Ba kiểu sai và ba dòng xử lý

| Kiểu sai | Dòng xử lý |
|---|---|
| Lệch cặp | if not matches(top, ch): return False |
| Đóng thừa | if not stack: return False |
| Mở thừa | return len(stack) == 0 |

## 5. Số lần push, pop; Big-O

- Với chuỗi dài n ký tự, hàm thực hiện tối đa n lần push (nếu cả n ký tự đều là dấu mở) và tổng số lần pop không vượt quá số lần push (tối đa n // 2 lần pop nếu đóng mở hết).
- Big-O thời gian: O(n), vì duyệt chuỗi đúng một lần, mỗi ký tự push/pop mất O(1).
- Big-O bộ nhớ phụ: O(n), vì trong trường hợp xấu nhất stack chứa tối đa n dấu mở.

## 6. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Sau khi sửa |
|---|---|---|
| "" (chuỗi rỗng) | True | True |
| "([)]" | False | False |
| ")(" | False | False |
| "({[a]})" (lồng sâu ba tầng) | True | True |
| "(([" (chỉ có dấu mở) | False | False |

## 7. Phản biện cách chỉ đếm số dấu mở và đóng

Cách chỉ đếm tổng số dấu mở và tổng số dấu đóng rồi so bằng nhau sẽ cho kết quả sai với mẫu ")(" hoặc "([)]": cả hai đều có số dấu mở bằng số dấu đóng (1 bằng 1 hoặc 2 bằng 2), nhưng thực tế dấu đóng đứng trước dấu mở hoặc hai cặp cắt chéo nhau nên đều là False.
