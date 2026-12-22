# Phân tích lỗi: báo cáo số phép so sánh

## 1. Mỗi dòng dem += 1 đang đếm gì

| Hàm | Vị trí bộ đếm | Thực ra đếm |
|---|---|---|
| `selection_sort_dem` | Ngoài vòng lặp `for j`, ngay sau khi tìm xong `min_index` | Số lượt của vòng lặp ngoài `i` (bằng số lần thực hiện lệnh hoán đổi cuối mỗi lượt, luôn là `n - 1`) |
| `bubble_sort_dem` | Bên trong khối `if a[j] > a[j + 1]:` | Số lần đổi chỗ hai phần tử |
| `insertion_sort_dem` | Bên trong thân vòng lặp `while j >= 0 and a[j] > key:` | Số lần dịch phần tử sang phải (bỏ sót lần so sánh làm vòng lặp dừng do `a[j] <= key`) |

## 2. Selection trên list đã xếp

Với list đã xếp 5 phần tử `[12, 18, 25, 31, 40]` (`n = 5`):
- Lượt `i = 0`: `j` chạy `1, 2, 3, 4` → **4** phép so sánh.
- Lượt `i = 1`: `j` chạy `2, 3, 4` → **3** phép so sánh.
- Lượt `i = 2`: `j` chạy `3, 4` → **2** phép so sánh.
- Lượt `i = 3`: `j` chạy `4` → **1** phép so sánh.

**Tổng số phép so sánh thật:** `4 + 3 + 2 + 1 = 10` (đúng bằng `n(n - 1)/2 = 5 * 4 / 2 = 10`), không phải `4` như mã cũ báo.

## 3. Bubble trên list gần xếp xong

Chạy tay trên `[12, 25, 18, 31, 40]`:

- **Lượt 1 (`i = 0`, `j` từ `0` đến `3`):**
  - `j = 0`: so `12 > 25` → Sai (không đổi chỗ)
  - `j = 1`: so `25 > 18` → Đúng (**đổi chỗ** → list thành `[12, 18, 25, 31, 40]`, `swapped = True`)
  - `j = 2`: so `25 > 31` → Sai (không đổi chỗ)
  - `j = 3`: so `31 > 40` → Sai (không đổi chỗ)
  - → Lượt 1 có **4** phép so sánh, **1** lần đổi chỗ.

- **Lượt 2 (`i = 1`, `j` từ `0` đến `2`):**
  - `j = 0`: so `12 > 18` → Sai (không đổi chỗ)
  - `j = 1`: so `18 > 25` → Sai (không đổi chỗ)
  - `j = 2`: so `25 > 31` → Sai (không đổi chỗ)
  - → `swapped = False` nên dừng sớm (`break`). Lượt 2 có **3** phép so sánh, **0** lần đổi chỗ.

- **Số phép so sánh thật:** `4 + 3 = 7`.
- **Số mã hiện tại báo:** `1` (chỉ đếm đúng 1 lần đổi chỗ).

## 4. Insertion trên list gần xếp xong

Chạy tay trên `[12, 25, 18, 31, 40]`:

- **Lượt `i = 1` (`key = 25`, `j = 0`):**
  - So `12 > 25` → Sai. Vòng dịch dừng do **so sánh giá trị (`a[j] <= key`)**. Mã cũ **không đếm** lần so này (thật: 1, cũ: 0).
- **Lượt `i = 2` (`key = 18`):**
  - `j = 1`: so `25 > 18` → Đúng, dịch `25` sang phải, `j = 0` (cũ có đếm: 1).
  - `j = 0`: so `12 > 18` → Sai. Vòng dịch dừng do **so sánh giá trị (`a[j] <= key`)**. Mã cũ **không đếm** lần so này (thật: 2, cũ: 1).
- **Lượt `i = 3` (`key = 31`, `j = 2`):**
  - So `25 > 31` → Sai. Vòng dịch dừng do **so sánh giá trị (`a[j] <= key`)**. Mã cũ **không đếm** lần so này (thật: 1, cũ: 0).
- **Lượt `i = 4` (`key = 40`, `j = 3`):**
  - So `31 > 40` → Sai. Vòng dịch dừng do **so sánh giá trị (`a[j] <= key`)**. Mã cũ **không đếm** lần so này (thật: 1, cũ: 0).

**Tổng:** số phép so sánh thật là `1 + 2 + 1 + 1 = 5`; mã cũ chỉ báo `1` vì bỏ sót cả 4 lần so làm vòng dừng.

## 5. Vì sao dòng xếp ngược trùng số đúng

Với dữ liệu xếp ngược, mọi phép so sánh hai phần tử đều cho kết quả **Đúng (`True`)**:
- **Bubble sort:** mọi cặp được so sánh đều phải đổi chỗ, nên `số lần đổi chỗ == số phép so sánh == n(n - 1)/2 = 10`.
- **Insertion sort:** ở mọi lượt, `key` luôn nhỏ hơn toàn bộ phần tử đứng trước nên vòng dịch chỉ dừng khi `j < 0` (không bao giờ dừng vì `a[j] <= key`). Vì vậy mọi phép so sánh đều đi vào thân vòng `while` để dịch phần tử, nên `số lần dịch == số phép so sánh == n(n - 1)/2 = 10`.

Do đó, chỉ kiểm thử bằng list xếp ngược đã không phát hiện được lỗi đặt sai vị trí bộ đếm.

## 6. Bảng sau khi sửa và thuật toán nên dùng

| Dữ liệu | Selection | Bubble | Insertion | Thuật toán nên dùng |
|---|---:|---:|---:|---|
| đã xếp | 10 | 4 | 4 | **Insertion sort** hoặc **Bubble sort** (cả hai chỉ tốn `n - 1` phép so sánh; Insertion sort thường thực tế hơn vì không cần biến cờ và ít thao tác phụ). |
| gần xếp xong | 10 | 7 | 5 | **Insertion sort** (ít phép so sánh nhất, thích ứng tốt với dữ liệu gần có thứ tự). |
| xáo trộn | 10 | 9 | 8 | **Insertion sort** (trên tập dữ liệu nhỏ của Lazada, tốn ít phép so sánh nhất trong ba thuật toán). |
| xếp ngược | 10 | 10 | 10 | Ba thuật toán có cùng số phép so sánh `n(n - 1)/2`, nhưng **Selection sort** có thể cân nhắc nếu chi phí hoán đổi lớn vì nó chỉ hoán đổi tối đa `n - 1` lần (ít hơn nhiều so với Bubble/Insertion). |

## 7. Đếm thêm j >= 0

- Khi thêm phép đếm điều kiện biên `j >= 0` trong `insertion_sort_dem`:
  - **List đã xếp (tốt nhất):** mỗi lượt kiểm tra `j >= 0` đúng 1 lần rồi kiểm tra `a[j] > key` 1 lần → tổng số đếm tăng gấp đôi từ `n - 1` lên `2(n - 1)`.
  - **List xếp ngược (xấu nhất):** ở lượt `i`, kiểm tra `j >= 0` tất cả `i + 1` lần (thêm 1 lần `j = -1` để thoát vòng) → tổng số đếm tăng thêm `n - 1`, từ `n(n - 1)/2` thành `n(n - 1)/2 + (n - 1)`.
- **Kết luận "gấp đôi n thì số đếm gấp bao nhiêu lần" không đổi:**
  - Ở trường hợp xấu nhất (bậc `O(n²)`), phần bậc hai `n²/2` vẫn chi phối khi `n` lớn, nên gấp đôi `n` vẫn làm số đếm tăng xấp xỉ **4 lần**.
  - Ở trường hợp tốt nhất (bậc `O(n)`), gấp đôi `n` vẫn làm số đếm tăng xấp xỉ **2 lần**.

## 8. Bộ dữ liệu thử

| Dữ liệu | Selection | Bubble | Insertion |
|---|---:|---:|---:|
| List rỗng (`[]`, `n = 0`) | 0 | 0 | 0 |
| Một phần tử (`[7]`, `n = 1`) | 0 | 0 | 0 |
| 100 phần tử đã xếp (`list(range(100))`, `n = 100`) | 4950 | 99 | 99 |
| 100 phần tử xếp ngược (`list(range(100, 0, -1))`, `n = 100`) | 4950 | 4950 | 4950 |
```[cite: 1, 2, 3]
