# Phân tích và thiết kế: bộ sắp xếp kết quả tìm chuyến

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `merge_sort_by` | `items`: `list` các phần tử bất kỳ.<br>`key`: hàm (`callable`) nhận 1 phần tử và trả về giá trị so sánh được. | `list` mới gồm các phần tử của `items` đã xếp tăng theo `key(phần tử)`, giữ nguyên thứ tự gốc khi khóa bằng nhau (ổn định). | - **Bẫy 2 (bằng nhau):** giữ nguyên thứ tự xuất hiện trong `items`.<br>- **Bẫy 3 (không sửa gốc):** trả `list` mới, `items` không đổi.<br>- **Bẫy 4 (rỗng / 1 phần tử):** `[]` trả `[]`; `[x]` trả `[x]` (là list mới `items[:]`).<br>- **Bẫy 5 (20.000 phần tử):** vẫn chạy ổn định trong $O(n \log n)$. |
| `sort_trips` | `trips`: `list[tuple]` dạng `(mã, giờ, giá, điểm)`.<br>`criterion`: `str` tên tiêu chí sắp xếp. | `list[tuple]` mới đã xếp theo tiêu chí đã chuẩn hóa trong `CRITERIA` (`"giá tăng"` → cột 2 tăng, `"giờ sớm"` → cột 1 tăng, `"đánh giá cao"` → cột 3 giảm). | - **Bẫy 1 (viết khác kiểu / sai):** `"  Giờ Sớm "` → `"giờ sớm"` (hợp lệ); `" Rẻ "` → chuỗi `"Tiêu chí không hợp lệ: rẻ"`.<br>- **Bẫy 2 (bằng nhau):** giữ nguyên thứ tự mở bán (kể cả `"đánh giá cao"`).<br>- **Bẫy 3 (không sửa gốc):** trả `list` mới, `trips` giữ nguyên thứ tự mở bán.<br>- **Bẫy 4 (rỗng / 1 chuyến):** `[]` trả `[]`; `[t]` trả `[t]` (list mới).<br>- **Bẫy 5 (20.000 chuyến):** trả list 20.000 chuyến đã xếp trong < 2 giây. |
| `summary` | `trips`: `list[tuple]` dạng `(mã, giờ, giá, điểm)`.<br>`criterion`: `str` tên tiêu chí sắp xếp. | `str` định dạng `"<tiêu chí đã chuẩn hóa>: <mã1>, <mã2>, ..."` | - **Bẫy 1 (viết khác kiểu / sai):** `"  GIÁ TĂNG "` → `"giá tăng: FT101, ..."`; `"mới nhất"` → `"Tiêu chí không hợp lệ: mới nhất"`.<br>- **Bẫy 2 (bằng nhau):** thứ tự mã in ra giữ đúng thứ tự mở bán.<br>- **Bẫy 3 (không sửa gốc):** `trips` không bị thay đổi.<br>- **Bẫy 4 (rỗng):** trả `"Không có chuyến"` (kiểm tra `if not trips` sau khi kiểm tra tiêu chí hợp lệ, hoặc nếu tiêu chí sai thì ưu tiên báo tiêu chí không hợp lệ).<br>- **Bẫy 5 (20.000 chuyến):** trả chuỗi nối 20.000 mã. |

## 2. Giải thuật merge_sort_by và lưu đồ

### Các bước giải thuật

* **B1 (Điều kiện dừng):** Kiểm tra nếu `len(items) <= 1` thì trả về bản sao `items[:]` (đảm bảo luôn trả về `list` mới, không sửa hoặc trả tham chiếu trực tiếp của `items`).
* **B2 (Chia):** Tính chỉ số giữa `mid = len(items) // 2`. Chia danh sách thành hai nửa: `left_half = items[:mid]` và `right_half = items[mid:]`.
* **B3 (Trị - đệ quy):** Gọi đệ quy `left = merge_sort_by(left_half, key)` và `right = merge_sort_by(right_half, key)` để sắp xếp tăng dần từng nửa.
* **B4 (Khởi tạo trộn):** Tạo list rỗng `merged = []` và hai con trỏ `i = 0` (duyệt `left`), `j = 0` (duyệt `right`).
* **B5 (So sánh và trộn):** Lặp khi `i < len(left)` và `j < len(right)`:
  * So sánh `key(left[i]) <= key(right[j])`.
  * Nếu đúng: thêm `left[i]` vào `merged` và tăng `i += 1`.
  * Nếu sai: thêm `right[j]` vào `merged` và tăng `j += 1`.
* **B6 (Nối phần dư):** Khi một trong hai nửa đã duyệt hết, nối toàn bộ phần còn lại của nửa kia vào cuối `merged` bằng `merged.extend(left[i:])` và `merged.extend(right[j:])`.
* **B7 (Trả kết quả):** Trả về `merged`.

**Dòng bảo đảm tính ổn định:**
Dòng `if key(left[i]) <= key(right[j]):` ở B5. Vì mọi phần tử ở nửa `left` đều có vị trí ban đầu nằm trước mọi phần tử ở nửa `right`, khi hai phần tử có cùng khóa (`key(left[i]) == key(right[j])`), dấu `<=` bắt buộc thuật toán lấy `left[i]` trước `right[j]`, nhờ đó giữ nguyên thứ tự gốc.

### Lưu đồ

