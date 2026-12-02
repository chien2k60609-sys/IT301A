# Phân tích và thiết kế: bảng doanh số TGDĐ

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 (2 cách xem) | Cách xem 1 hoặc 2 (str) | Cách 1: in theo thứ tự gốc; Cách 2: xếp hạng giảm dần (bằng nhau giữ thứ tự gốc) | Bẫy 3 (bảng rỗng): "Chưa có nhân viên nào."; Bẫy 4: "Lựa chọn không hợp lệ." |
| 2 (2 thao tác) | Thao tác 1: mã, số tiền (str); Thao tác 2: mã (str) | Thao tác 1: "Đã cập nhật: ..."; Thao tác 2: "Đã xóa <MÃ> - <TÊN>. Còn k nhân viên." | Bẫy 2 (mã không có, số <= 0/lẻ/chữ): "Lỗi: <thông báo>", bảng giữ nguyên |
| 3 | Không nhập | Hai dòng "Cao nhất: ..." và "Thấp nhất: ..." (bằng nhau lấy người đứng trước) | Bẫy 3 (bảng rỗng): "Chưa có nhân viên nào." |
| 4 (2 thống kê) | Chọn 1 hoặc 2 (str); chọn 1 nhập thêm ngưỡng KPI (str) | Chọn 1: "Đạt KPI X triệu: a/n nhân viên."; Chọn 2: "Doanh số trung bình: X,Y triệu." | Bẫy 2 (KPI sai): "Lỗi: Ngưỡng KPI phải là số nguyên dương"; Bẫy 3 (bảng rỗng): "Chưa có nhân viên nào." |
| Menu chính, menu phụ | Lựa chọn menu (str) | 1-4 chạy chức năng; 5 in "Đã chốt bảng doanh số. Tạm biệt!" và thoát | Bẫy 4: menu chính sai in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."; menu phụ sai in "Lựa chọn không hợp lệ." |

## 2. Luồng chương trình

```text
staff = make_staff()
lặp vô hạn:
    in menu chính
    nhập lựa chọn choice
    nếu choice == "1": gọi view_menu(staff)
    nếu choice == "2": gọi update_menu(staff)
    nếu choice == "3": tìm best, worst bằng best_and_worst(staff) rồi in (rỗng in EMPTY)
    nếu choice == "4": gọi stats_menu(staff)
    nếu choice == "5": in "Đã chốt bảng doanh số. Tạm biệt!" rồi thoát vòng lặp
    ngược lại: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
```

## 3. Xếp hạng: sort() hay sorted()

- sort(): sắp xếp trực tiếp tại chỗ nên làm thay đổi thứ tự bảng gốc staff, bộ nhớ phụ gần như O(1).
- sorted(): tạo ra một danh sách mới đã sắp xếp nên giữ nguyên thứ tự gốc của staff và tốn O(n) bộ nhớ phụ.
- Chọn sorted() vì đề yêu cầu bảng gốc dùng để chấm công không được đổi thứ tự khi xem xếp hạng, và vẫn giữ nguyên thứ tự cũ khi doanh số bằng nhau.

## 4. Cao nhất và thấp nhất trong một lượt

| Cách | Big-O thời gian | Bộ nhớ phụ |
|---|---|---|
| Một lượt duyệt | O(n) | O(1) |
| Sắp xếp rồi lấy đầu, cuối | O(n log n) | O(n) (dùng sorted) hoặc O(1) (dùng sort làm hỏng bảng gốc) |

Duyệt một lượt vừa nhanh hơn (O(n) so với O(n log n)), vừa không tốn list phụ và không làm đổi thứ tự bảng.
