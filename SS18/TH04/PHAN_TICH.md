# Phân tích và thiết kế: thứ tự lên máy bay Vietjet

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem thứ tự lên máy bay | Chọn `1` (str) | Danh sách dạng `1. <mã> | <nhóm> | ghế <ghế>` xếp theo nhóm ưu tiên, hàng giảm dần, chữ ghế tăng dần. Danh sách gốc không đổi. | Hết khách: `Không còn khách chờ`. Bẫy 5: Không sửa danh sách check-in gốc. |
| 2. Check-in hành khách | Chọn `2`, `mã vé` (str), `nhóm` (str), `ghế` (str) | `Đã check-in <MÃ VÉ>` (mã, nhóm, ghế được chuẩn hóa) | Sai mã vé: `Lỗi: Mã vé phải có dạng VJ và 4 chữ số`<br>Bẫy 3 (trùng mã): `Lỗi: Hành khách đã check-in: <MÃ VÉ>`<br>Sai nhóm: `Lỗi: Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường`<br>Sai ghế: `Lỗi: Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F`<br>Bẫy 3 (trùng ghế): `Lỗi: Ghế <GHẾ> đã có người` |
| 3. Mời khách lên máy bay | Chọn `3`, `k` (str) | Xóa `k` khách đầu thứ tự khỏi danh sách chờ và in `Mời lên máy bay: <mã>, <mã>, ...` | Bẫy 4 (`k = 0`, `k > n`, chữ, hoặc không còn khách): `Lỗi: Số khách phải từ 1 đến <n>` (nếu `n == 0` thì báo `Không còn khách chờ`) |
| 4. Thoát | Chọn `4` (str) | `Còn <n> khách chờ. Tạm biệt!` và kết thúc chương trình. | Nhập lựa chọn menu ngoài `1-4`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |

## 2. Luồng chương trình

1. Khởi tạo `passengers = make_passengers()`.
2. Lặp vô hạn `while True`:
   - In menu bằng `show_menu()`.
   - Đọc `choice = input("Chọn chức năng (1-4): ").strip()`.
   - Nếu `choice == "1"`:
     - Gọi `rows = boarding_order(passengers)`.
     - Nếu `rows` rỗng: in `Không còn khách chờ`.
     - Ngược lại: duyệt in từng dòng `f"{idx}. {ticket} | {group} | ghế {seat}"`.
   - Nếu `choice == "2"`:
     - Đọc `ticket`, `group`, `seat`.
     - Gọi `check_in(passengers, ticket, group, seat)` trong `try...except ValueError`.
     - Hợp lệ: in `f"Đã check-in {code}"`. Lỗi: in `f"Lỗi: {err}"`.
   - Nếu `choice == "3"`:
     - Nếu `passengers` rỗng: in `Không còn khách chờ`.
     - Ngược lại: đọc `k_text`, gọi `board(passengers, k_text)` trong `try...except ValueError`.
     - Hợp lệ: in `f"Mời lên máy bay: {', '.join(codes)}"`. Lỗi: in `f"Lỗi: {err}"`.
   - Nếu `choice == "4"`: in `f"Còn {len(passengers)} khách chờ. Tạm biệt!"` và `break`.
   - Khác: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.`

## 3. Khóa so sánh ba tiêu chí

Để xếp **nhóm tăng dần** (0 → 1 → 2), **hàng ghế giảm dần** (40 → 1) và **chữ ghế tăng dần** (A → F) trong cùng một lần so sánh tuple, ta dùng **dấu âm** cho số hàng:

```python
key(passenger) = (group_rank(group), -row, seat_letter)
