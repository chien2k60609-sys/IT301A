# Phân tích lỗi: tra cứu đơn hàng theo mã

## 1. Các giá trị của i với danh sách 4 đơn; đơn không bao giờ được xét

- Vì điều kiện là i < 4 - 1 (tức i < 3) nên biến i chỉ chạy các giá trị: 0, 1, 2.
- Đơn không bao giờ được xét là đơn cuối cùng: DH1004 (vị trí 3).

## 2. Bảng chạy tay lần tra DH0903

| Lượt | i | checked | Đơn đang xét | Ghi chú |
|---|---|---|---|---|
| 1 | 0 -> 1 | 0 -> 1 | DH0901 | Chưa đúng mã, tăng checked và i lên 1 |
| 2 | 1 | 1 | DH0902 (Đã hủy) | Gặp continue nên bỏ qua checked += 1 và i += 1 |
| 3 | 1 | 1 | DH0902 (Đã hủy) | i vẫn là 1, lặp lại giống lượt 2 |

Từ lượt 2 trở đi giá trị của i không còn thay đổi (vẫn giữ nguyên là 1).

Vì sao vòng lặp không dừng: Khi gặp đơn DH0902 có trạng thái "Đã hủy", lệnh continue nhảy về đầu vòng while và bỏ qua i += 1. Vì i mãi bằng 1 nên điều kiện i < 2 luôn đúng, vòng lặp chạy mãi không dừng.

## 3. Dòng lệnh bỏ qua i += 1 và cách viết lại thân vòng lặp

Dòng lệnh làm vòng lặp bỏ qua i += 1 là lệnh continue.

Viết lại vòng lặp:

```python
while i < len(orders):
    checked += 1
    if orders[i]["status"] != "Đã hủy" and orders[i]["code"] == code:
        return i, checked
    i += 1
```

## 4. Đơn đã hủy có được cộng vào checked không

Không, vì lệnh checked += 1 nằm sau continue nên khi gặp đơn "Đã hủy" thì bị bỏ qua, không được cộng vào checked.

## 5. Tra mã DH0902 phải trả về gì

Phải trả về (None, 3).
Không được trả về vị trí 1 vì đơn "Đã hủy" coi như không có, nên hàm vẫn phải duyệt tiếp đến hết danh sách (xét đủ 3 đơn).

## 6. Số đơn đã xét trong trường hợp tốt nhất và xấu nhất

- Trường hợp tốt nhất: 1 đơn (khi đơn cần tìm ở vị trí đầu tiên và không bị hủy).
- Trường hợp xấu nhất: n đơn (khi đơn cần tìm nằm ở cuối, không có trong danh sách, hoặc mã cần tìm thuộc đơn "Đã hủy").

## 7. Ba bộ dữ liệu thử

| Bộ | Dữ liệu | Kết quả mong đợi | Kết quả sau khi sửa |
|---|---|---|---|
| Mã có | danh sách week, mã "DH0903" | (2, 3) | (2, 3) |
| Mã không có | danh sách today, mã "DH9999" | (None, 4) | (None, 4) |
| Danh sách rỗng | danh sách [], mã "DH1001" | (None, 0) | (None, 0) |
