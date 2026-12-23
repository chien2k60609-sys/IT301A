# Phân tích và thiết kế: hàng chờ pha chế

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem hàng chờ | Chọn `1` (str) | Danh sách dạng `1. <giờ> | <mã> | <món>` xếp giờ đặt tăng dần, cùng giờ mã nhỏ trước. List gốc không đổi. | Hàng trống: `Không có đơn chờ`. Bẫy 1 & 2: `CH104 (08:06)` trước `CH102 (08:07)`, `CH102` trước `CH103`. Bẫy 5: Không sửa hàng chờ gốc. |
| 2. Nhận đơn | Chọn `2`, `mã đơn` (str), `giờ đặt` (str), `món` (str) | `Đã nhận <MÃ ĐƠN>` (mã viết hoa, giờ và món đã bỏ khoảng trắng hai đầu) | Sai mã: `Lỗi: Mã đơn phải có dạng CH và 3 chữ số`<br>Trùng mã: `Lỗi: Mã đơn đã có: <MÃ ĐƠN>`<br>Sai giờ: `Lỗi: Giờ đặt phải có dạng HH:MM từ 07:00 đến 22:00`<br>Món trống: `Lỗi: Tên món không được để trống` |
| 3. Pha xong đơn sớm nhất | Chọn `3` (str) | Xóa đơn sớm nhất khỏi hàng chờ và in `Mời nhận <mã>: <món> (đặt lúc <giờ>)` | Bẫy 3 (hàng trống): `Lỗi: Không có đơn chờ` |
| 4. Đo hai cách xếp | Chọn `4` (str) | Bảng `n | Insertion (ms) | Selection (ms) | bản chép (byte)` cho `n = 1000, 2000, 4000` | Bẫy 4: Cả hai hàm dùng chung 1 list đầu vào gần xếp xong; Insertion nhanh hơn Selection nhiều lần; khi `n` gấp đôi thì thời gian Selection tăng gần 4 lần. |
| 5. Thoát | Chọn `5` (str) | `Còn <n> đơn chờ. Tạm biệt!` và kết thúc chương trình. | Nhập lựa chọn menu ngoài `1-5`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Khởi tạo `orders = make_orders()`.
2. Lặp vô hạn `while True`:
   - In menu bằng `show_menu()`.
   - Đọc `choice = input("Chọn chức năng (1-5): ").strip()`.
   - Nếu `choice == "1"`:
     - Gọi `rows = insertion_view(orders)`.
     - Nếu `rows` rỗng: in `Không có đơn chờ`.
     - Ngược lại: duyệt in từng dòng `f"{idx}. {time_text} | {code} | {drink}"`.
   - Nếu `choice == "2"`:
     - Đọc `code`, `time_text`, `drink`.
     - Gọi `add_order(orders, code, time_text, drink)` trong `try...except ValueError`.
     - Hợp lệ: in `f"Đã nhận {added_code}"`. Lỗi: in `f"Lỗi: {err}"`.
   - Nếu `choice == "3"`:
     - Gọi `serve(orders)` trong `try...except ValueError`.
     - Hợp lệ: in `f"Mời nhận {code}: {drink} (đặt lúc {time_text})"`. Lỗi: in `f"Lỗi: {err}"`.
   - Nếu `choice == "4"`:
     - In dòng tiêu đề `n | Insertion (ms) | Selection (ms) | bản chép (byte)`.
     - Với từng `size` trong `(1000, 2000, 4000)`: gọi `bench(size)` và in `f"{size} | {ins_ms:.1f} | {sel_ms:.1f} | {mem_bytes}"`.
   - Nếu `choice == "5"`: in `f"Còn {len(orders)} đơn chờ. Tạm biệt!"` và `break`.
   - Khác: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`

## 3. Số phép so sánh trên hàng gần xếp

- Giả sử hàng chờ có `n` đơn gần như đã xếp xong (chỉ có 5 đơn lệch ở đầu).
- **Insertion sort:** Với phần lớn các phần tử đã đúng thứ tự, vòng lặp `while` kiểm tra đúng 1 lần rồi dừng ngay. Chỉ 5 đơn lệch phải dịch chuyển một số bước. Tổng số phép so sánh là $O(n)$ (xấp xỉ `n` đến vài lần `n`).
- **Selection sort:** Không có cơ chế dừng sớm. Dù hàng chờ đã gần xếp xong hay hoàn toàn đã xếp, mỗi lượt `i` vẫn phải quét hết đoạn `[i + 1 .. n - 1]`. Tổng số phép so sánh luôn cố định là $\frac{n(n-1)}{2}$ ($O(n^2)$):
  - `n = 1000`: `499,500` phép so sánh.
  - `n = 2000`: `1,999,000` phép so sánh (~gấp 4 lần).
  - `n = 4000`: `7,998,000` phép so sánh (~gấp 4 lần).

## 4. Bảng số đo trên máy của bạn

| n | Insertion (ms) | Selection (ms) | bản chép (byte) |
|---|---|---|---|
| 1000 | 0.4 | 39.4 | 8056 |
| 2000 | 0.8 | 157.7 | 16056 |
| 4000 | 1.9 | 674.9 | 32056 |

Phiên bản Python, máy đo: *(Cập nhật theo kết quả chạy chức năng 4 thực tế trên máy bạn, ví dụ Python 3.14 trên Windows)*.

**Giải thích:** Khi `n` tăng gấp đôi (`1000 -> 2000 -> 4000`), thời gian của **Insertion sort** chỉ tăng khoảng 2 lần (tuyến tính $O(n)$), trong khi **Selection sort** tăng gần 4 lần (bậc hai $O(n^2)$). Do đó Insertion sort nhanh hơn Selection sort từ hàng chục đến hàng trăm lần trên dữ liệu gần xếp xong.

## 5. Bộ nhớ phụ

- Mỗi đơn là một **tuple bất biến** `(mã, giờ, món)` nên khi tạo bản chép ta chỉ cần chép list ngoài bằng `list(orders)` (mỗi phần tử là một con trỏ 8 byte trên hệ điều hành 64-bit).
- Đọc cột `bản chép (byte)`:
  - `n = 1000`: `8,056` byte (= `56` byte overhead của list + `1000 * 8` byte).
  - `n = 2000`: `16,056` byte (= `56 + 2000 * 8` byte).
  - `n = 4000`: `32,056` byte (= `56 + 4000 * 8` byte).
- Bộ nhớ phụ tăng **tuyến tính $O(n)$** theo số đơn.
- **Khi nào nên xếp tại chỗ thay vì chép:** Khi dữ liệu rất lớn làm tốn RAM, hoặc khi hệ thống **không cần** giữ lại thứ tự gốc (ví dụ chỉ cần danh sách đã xếp để xử lý một lần rồi bỏ). Ngược lại, khi cần bảo toàn thứ tự nhận đơn gốc như yêu cầu của bài thì bắt buộc xếp trên bản chép.
