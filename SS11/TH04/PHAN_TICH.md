# Phân tích và thiết kế: Quay lại, Tiến tới VnExpress

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem bài đang đọc | Không nhập | "Đang đọc: <mã>" | Bắt đầu ở trang chủ "Đang đọc: A100" |
| 2. Mở bài | Mã bài (str) | "Đang đọc: Axxx" (gõ thường như a201 hợp lệ; đẩy bài cũ vào back, xóa sạch forward) | Bẫy 1 (sau khi quay lại): forward bị xóa sạch; Bẫy 2 (đủ 5 bài): bài cũ nhất ở đầu back tự rơi ra; Bẫy 5 (sai dạng / đang đọc bài đó): "Lỗi: Mã bài phải có dạng A và 3 chữ số" hoặc "Lỗi: Bạn đang đọc bài Axxx" |
| 3. Quay lại | Không nhập | "Đang đọc: Axxx" (lấy bài cuối back, đẩy bài hiện tại sang forward) | Bẫy 3 (lấy bài gần nhất trước); Bẫy 5 (back rỗng): "Lỗi: Không có bài để quay lại" |
| 4. Tiến tới | Không nhập | "Đang đọc: Axxx" (lấy bài đỉnh forward, đẩy bài hiện tại sang back) | Bẫy 3 (lấy bài vừa rời đi trước); Bẫy 5 (forward rỗng): "Lỗi: Không có bài để tiến tới" |
| 5. Xem lịch sử | Chọn 1 hoặc 2 (str) | Các mã cách nhau bởi dấu phẩy, bài tới trước đứng trước; không có in "(trống)" | Bẫy 4 (không làm đổi back, forward); Bẫy 5 (menu phụ sai): "Lựa chọn không hợp lệ." |
| 6. Thoát và menu | Lựa chọn 1-6 (str) | Thoát in "Cảm ơn bạn đã đọc VnExpress!" rồi dừng | Bẫy 5 (chọn sai menu chính): "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6." |

## 2. Luồng chương trình

```text
reader = Reader()   (current = "A100", back = deque(maxlen=5), forward = [])
lặp vô hạn:
    in menu chính (1-6)
    nhập lựa chọn choice
    nếu choice == "1": in "Đang đọc: <reader.current>"
    nếu choice == "2": nhập mã -> gọi visit(reader, text); lỗi ValueError in "Lỗi: ..."
    nếu choice == "3": gọi go_back(reader); lỗi ValueError in "Lỗi: ..."
    nếu choice == "4": gọi go_forward(reader); lỗi ValueError in "Lỗi: ..."
    nếu choice == "5": mở menu phụ chọn 1 (history back) hoặc 2 (history forward)
    nếu choice == "6": in "Cảm ơn bạn đã đọc VnExpress!" rồi thoát
    ngược lại: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6."
```

## 3. Trạng thái sau từng thao tác

| Thao tác | current | back (cũ -> mới) | forward (đáy -> đỉnh) |
|---|---|---|---|
| Khởi tạo | A100 | [] | [] |
| Quay lại (lỗi rỗng) | A100 | [] | [] |
| Mở bài a201 | A201 | [A100] | [] |
| Mở bài A202 | A202 | [A100, A201] | [] |
| Mở lại A202 (lỗi) | A202 | [A100, A201] | [] |
| Quay lại lần 1 | A201 | [A100] | [A202] |
| Quay lại lần 2 | A100 | [] | [A202, A201] |
| Tiến tới | A201 | [A100] | [A202] |
| Mở bài mới A305 | A305 | [A100, A201] | [] |

## 4. deque(maxlen) và Big-O

- Vì sao xóa phần tử đầu list mỗi lần đầy là chậm và dễ sai:
  - Mỗi lần list.pop(0) phải dời toàn bộ phần tử còn lại sang trái nên tốn O(n).
  - Nếu xóa nhầm phần tử hoặc xóa sai lúc (như xóa ở cuối hoặc xóa trước khi kiểm tra độ dài) sẽ mất đúng bài vừa đọc thay vì bài cũ nhất.
- Khi back = deque(maxlen=5) đã đủ 5 phần tử và gọi append thêm bài mới: phần tử cũ nhất ở ngoài cùng bên trái tự động bị loại bỏ trong O(1), bài vừa đọc được thêm vào cuối (bên phải) nên luôn giữ 5 bài gần nhất.
- Big-O các thao tác:
  - visit: O(1) (trừ trường hợp forward có m phần tử thì clear() tốn O(m), nhưng số phần tử vào forward tối đa bằng số lần quay lại nên trung bình rất nhỏ).
  - go_back: O(1) (append vào list và pop cuối deque).
  - go_forward: O(1) (append vào deque và pop cuối list).
  - history: O(k) với k là số bài trong danh sách cần xem (tối đa 5 bài với back nên là O(1)).
