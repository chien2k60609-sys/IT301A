# Phân tích lỗi: ô "Chuyến rẻ nhất"

## 1. Cây chia và các lần trộn của mã hiện tại

Danh sách ban đầu (6 chuyến):
`[FT101(250), FT108(290), FT102(310), FT103(250), FT110(275), FT105(290)]`[cite: 6]

**Quá trình chia (`mid = len(a) // 2`):**


## 2. Giải thuật merge_sort_by và lưu đồ

### 2.1. Ý tưởng tổng quát (Chia để trị - Divide and Conquer)

Hàm `merge_sort_by(items, key)` áp dụng kỹ thuật **chia để trị** để sắp xếp tăng dần theo giá trị `key(phần tử)`:
1. **Chia (Divide):** Chia đôi danh sách `items` thành hai nửa `left` và `right` cho đến khi mỗi nửa chỉ còn `0` hoặc `1` phần tử (vì danh sách có ≤ 1 phần tử luôn tự nó đã có thứ tự).
2. **Trị (Conquer):** Gọi đệ quy sắp xếp tăng dần lần lượt cho nửa trái và nửa phải.
3. **Trộn (Combine/Merge):** Dùng hai con trỏ `i` và `j` để trộn hai nửa đã có thứ tự thành một danh sách mới `merged` hoàn chỉnh vẫn giữ đúng thứ tự tăng dần và tính ổn định.

### 2.2. Các bước giải thuật chi tiết

* **B1 — Điều kiện dừng (Base Case):**
  * Kiểm tra `if len(items) <= 1:`.
  * Nếu đúng (danh sách rỗng `[]` hoặc chỉ có 1 phần tử `[x]`), trả về `items[:]`.
  * *Mục đích của `items[:]` thay vì `return items`:* luôn tạo ra một **list mới** trong bộ nhớ, đảm bảo hàm không bao giờ trả về tham chiếu trực tiếp của danh sách gốc (đáp ứng Bẫy 3 và Bẫy 4).

* **B2 — Chia đôi danh sách:**
  * Tính chỉ số giữa: `mid = len(items) // 2`.
  * Cắt thành hai list con mới:
    * `left_half = items[:mid]` (chứa các phần tử từ chỉ số `0` đến `mid - 1`).
    * `right_half = items[mid:]` (chứa các phần tử từ chỉ số `mid` đến hết).
  * *Lưu ý quan trọng:* Mọi phần tử trong `left_half` đều có vị trí ban đầu **đứng trước** mọi phần tử trong `right_half`. Đây là cơ sở để đảm bảo tính ổn định khi trộn.

* **B3 — Gọi đệ quy sắp xếp từng nửa:**
  * `left = merge_sort_by(left_half, key)`
  * `right = merge_sort_by(right_half, key)`
  * Sau bước này, cả `left` và `right` đều là các danh sách mới đã được xếp tăng dần theo `key`.

* **B4 — Khởi tạo bước trộn:**
  * Tạo danh sách rỗng `merged = []` để chứa kết quả sau khi trộn.
  * Khởi tạo hai con trỏ chỉ số: `i = 0` (để duyệt `left`) và `j = 0` (để duyệt `right`).

* **B5 — So sánh và trộn hai nửa:**
  * Lặp `while i < len(left) and j < len(right):` (khi cả hai nửa vẫn còn phần tử chưa xét):
    * So sánh `key(left[i]) <= key(right[j])`.
    * Nếu **đúng** (`key` bên trái nhỏ hơn hoặc **bằng** `key` bên phải): thêm `left[i]` vào cuối `merged`, tăng `i += 1`.
    * Nếu **sai** (`key` bên trái lớn hơn hẳn `key` bên phải): thêm `right[j]` vào cuối `merged`, tăng `j += 1`.

* **B6 — Nối phần còn lại (Residual Elements):**
  * Khi vòng lặp `while` kết thúc, một trong hai nửa (`left` hoặc `right`) đã duyệt hết, nửa còn lại có thể vẫn còn các phần tử lớn hơn tất cả phần tử đã đưa vào `merged` (và bản thân chúng đã có thứ tự tăng dần).
  * Thực hiện:
    * `merged.extend(left[i:])` (nếu `left` hết thì `left[i:]` là `[]`, không ảnh hưởng).
    * `merged.extend(right[j:])` (nếu `right` hết thì `right[j:]` là `[]`, không ảnh hưởng).

* **B7 — Trả về kết quả:**
  * Trả về `merged` — một danh sách hoàn toàn mới, đã được xếp tăng dần theo `key`, ổn định và không làm biến đổi `items` ban đầu.

### 2.3. Dòng lệnh bảo đảm tính ổn định

Tính ổn định của toàn bộ giải thuật nằm ở dòng so sánh trong bước B5:
```python
if key(left[i]) <= key(right[j]):
