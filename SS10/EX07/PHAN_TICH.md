# Phân tích lỗi: hàng yêu cầu hỗ trợ dùng deque

## 1. Chạy tay kịch bản (mã hiện tại)

| Thao tác | waiting (trái → phải) | Trả về |
|---|---|---|
| add("YC01") | ['YC01'] | - |
| add("YC02") | ['YC01', 'YC02'] | - |
| add("YC03") | ['YC01', 'YC02', 'YC03'] | - |
| add_urgent("GAP1") | ['YC01', 'YC02', 'YC03', 'GAP1'] | - |
| serve() lần 1 | ['YC01', 'YC02', 'YC03'] | 'GAP1' |
| serve() lần 2 | ['YC01', 'YC02'] | 'YC03' |
| serve() lần 3 | ['YC01'] | 'YC02' |
| add("YC04") | ['YC01', 'YC04'] | - |
| serve() lần 4 | ['YC01'] | 'YC04' |
| serve() lần 5 | [] | 'YC01' |
| serve() lần 6 | [] | Lỗi IndexError: pop from an empty deque |

ADT đang hoạt động: Ngăn xếp (Stack — vào sau ra trước, LIFO), vì cả add, add_urgent đều thêm vào bên phải và serve cũng lấy từ bên phải.

## 2. Vì sao GAP1 vẫn ra đầu tiên

- Do add_urgent("GAP1") dùng append nên GAP1 nằm ở ngoài cùng bên phải, tình cờ đứng đúng đầu lấy của serve() (dùng pop()), nên vẫn ra đầu tiên.
- Nếu thêm một yêu cầu thường ngay sau GAP1 (ví dụ YC04), yêu cầu thường đó sẽ nằm bên phải GAP1 và bị phục vụ trước cả GAP1.

## 3. Sửa serve, add_urgent; hai yêu cầu gấp

- Sửa add_urgent: dùng self.waiting.appendleft(code) để đưa yêu cầu gấp lên đầu bên trái.
- Sửa serve: dùng self.waiting.popleft() để lấy người đứng đầu bên trái.
- Với G1 rồi G2: sau G1 là ['G1'], thêm G2 thành ['G2', 'G1'], nên khi gọi serve() sẽ phục vụ G2 trước rồi mới tới G1. Đúng đặc tả (nhiều yêu cầu gấp thì cái đến sau đứng trước).

## 4. Hàng rỗng

- Kiểm tra trước khi lấy: if not self.waiting: return None
- Không nên ghi None vào self.recent, vì None không phải yêu cầu được phục vụ; ghi vào sẽ đẩy mất mã yêu cầu thật gần nhất.

## 5. recent với maxlen

- Khi self.recent đã đủ 3 mã và dùng appendleft thêm mã mới vào đầu trái, phần tử ở ngoài cùng bên phải (mã cũ nhất trong 3 mã) tự động bị bỏ.
- Nếu đổi sang self.recent.append(code) (mới nằm bên phải), recent_list() phải đảo ngược để giữ thứ tự mới nhất trước: return list(reversed(self.recent))

## 6. Bộ dữ liệu thử

| Chuỗi thao tác | Kết quả mong đợi | Sau khi sửa |
|---|---|---|
| Hàng rỗng: serve(), recent_list() | None, [] | None, [] (Đúng) |
| Chỉ yêu cầu gấp: add_urgent G1, G2; serve() 3 lần | ['G2', 'G1', None] | ['G2', 'G1', None] (Đúng) |
| Phục vụ 5 lượt A..E rồi xem recent_list() | Phục vụ ['A', 'B', 'C', 'D', 'E'], gần nhất ['E', 'D', 'C'] | ['A', 'B', 'C', 'D', 'E'], ['E', 'D', 'C'] (Đúng) |
| Xen kẽ: add Y1, Y2 -> serve -> add_urgent G1 -> serve -> add Y3 -> serve 2 lần | Phục vụ ['Y1', 'G1', 'Y2', 'Y3'], gần nhất ['Y3', 'Y2', 'G1'] | ['Y1', 'G1', 'Y2', 'Y3'], ['Y3', 'Y2', 'G1'] (Đúng) |

## 7. Big-O sau khi sửa

- add(code): O(1) (append vào cuối deque)
- add_urgent(code): O(1) (appendleft vào đầu deque)
- serve(): O(1) (popleft ở đầu waiting và appendleft vào recent)
- recent_list(): O(1) (sao chép tối đa 3 phần tử do maxlen=3)
