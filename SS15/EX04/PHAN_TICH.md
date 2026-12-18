# Phân tích lỗi: bảng tài xế tự mở rộng

## 1. Chạy tay kịch bản (mã hiện tại)

| Lệnh put | _size | _capacity | load_factor() | Gọi _resize? |
|---|---|---|---|---|
| 1 (TX1001) | 1 | 8 | 0 | Không |
| 2 (TX1002) | 2 | 8 | 0 | Không |
| 3 (TX1003) | 3 | 8 | 0 | Không |
| 4 (TX1004) | 4 | 8 | 0 | Không |
| 5 (TX1005) | 5 | 8 | 0 | Không |
| 6 (TX1006) | 6 | 8 | 0 | Không |
| 7 (TX1007) | 7 | 8 | 0 | Không |
| 8 (TX1008) | 24 | 32 | 0 | Có (mở rộng lồng 2 lần: 8 -> 16 -> 32) |
| 9 (TX1009) | 25 | 32 | 0 | Không |
| 10 (TX1010) | 26 | 32 | 0 | Không |
| 11 (TX1011) | 27 | 32 | 0 | Không |
| 12 (TX1012) | 28 | 32 | 0 | Không |
| 13 (TX1013) | 29 | 32 | 0 | Không |

## 2. Phép chia trong load_factor và lần mở rộng đầu

- load_factor() đang dùng phép chia nguyên // (self._size // self._capacity) nên khi _size < _capacity (1..7 chia 8) luôn cho kết quả 0, còn khi _size == _capacity (8 // 8) thì cho 1. Do đó nó chỉ trả về 0 hoặc 1.
- Với điều kiện >= 0.75, bảng chỉ mở rộng lần đầu ở tài xế thứ 8 (vì lúc này 8 // 8 = 1 >= 0.75).

## 3. put bên trong _resize

- Trong _resize của mã cũ, mỗi lần gọi self.put(pair[0], pair[1]) trên ô mới lại chạy dòng self._size += 1 nên làm _size bị tăng thêm 1 cho từng cặp cũ được chuyển sang.
- Chuỗi lời gọi ở tài xế thứ 8:
  put("TX1008") (_size=8, 8//8=1) -> _resize() (8 -> 16 ô) -> gọi self.put 8 lần (_size lên 16) -> tới cặp thứ 8 thấy 16//16=1 >= 0.75 -> gọi _resize() lồng nhau (16 -> 32 ô) -> gọi self.put 8 lần nữa -> kết thúc với _size = 24 và _capacity = 32.

## 4. Chỉ sửa phép chia thì còn lỗi gì

Khi chỉ đổi // thành / (vẫn giữ >= 0.75 và self.put trong _resize), chạy lại kịch bản ra:
- Sau 6 tài xế: 32 ô, size 18, hệ số tải 0.5625
- Sau 7 tài xế: 32 ô, size 19, hệ số tải 0.59375
- Sau 13 tài xế: 64 ô, size 37, hệ số tải 0.578125

Các lỗi còn lại: _size vẫn bị đếm sai gấp nhiều lần (37 thay vì 13) và vẫn xảy ra _resize lồng nhau làm bảng phình thành 64 ô; ngoài ra >= 0.75 làm bảng mở rộng sớm ngay ở tài xế thứ 6.

## 5. > 0.75 hay >= 0.75

- Với điều kiện >= 0.75 (trên code đã sửa / và _resize), bảng 8 ô mở rộng ngay ở tài xế thứ 6 (vì 6 / 8 = 0.75 >= 0.75), sai với yêu cầu "lớn hơn 0,75" (phải mở rộng ở tài xế thứ 7).
- Chạy thử 1.000 tài xế: cả hai điều kiện cùng dừng ở 2.048 ô (tại bảng 1.024 ô, >= mở rộng ở tài xế 768 còn > mở rộng ở tài xế 769; cả hai đều chưa đạt 1.536 nên giữ nguyên 2.048 ô).

## 6. Số lần mở rộng và số cặp băm lại với 100 tài xế

Sau khi sửa, thêm 100 tài xế thì bảng mở rộng 5 lần:
- Tài xế thứ 7 (8 -> 16 ô): băm lại 7 cặp
- Tài xế thứ 13 (16 -> 32 ô): băm lại 13 cặp
- Tài xế thứ 25 (32 -> 64 ô): băm lại 25 cặp
- Tài xế thứ 49 (64 -> 128 ô): băm lại 49 cặp
- Tài xế thứ 97 (128 -> 256 ô): băm lại 97 cặp
Tổng số cặp được băm lại: 7 + 13 + 25 + 49 + 97 = 191 cặp (bảng cuối có 256 ô).

## 7. Gấp đôi hay cộng thêm 8 ô

- Nếu mỗi lần đầy chỉ cộng thêm cố định 8 ô thì cứ thêm khoảng 6 tài xế bảng lại đầy và phải băm lại toàn bộ khóa hiện có, làm tổng chi phí chèn n tài xế thành O(n^2). Gấp đôi số ô giúp khoảng cách giữa các lần mở rộng tăng theo cấp số nhân, giữ chi phí trung bình của put ở mức O(1).
- Với 1.000 tài xế: gấp đôi số ô chỉ mở rộng 8 lần (lên 2.048 ô), còn cộng thêm 8 ô phải mở rộng tới 166 lần (lên 1.336 ô).

## 8. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Sau khi sửa |
|---|---|---|
| 6 tài xế | 8 ô, size 6, hệ số tải 0.75 | 8 ô, size 6, hệ số tải 0.75 |
| 7 tài xế | 16 ô, size 7, hệ số tải 0.4375 | 16 ô, size 7, hệ số tải 0.4375 |
| Cập nhật tên 20 lần 1 tài xế (trên 6 tài xế) | Giữ 8 ô, size 6, get("TX1001") trả "mới" | 8 ô, size 6, get("TX1001") trả "mới" |
| 100 tài xế | 256 ô, size 100, mọi cặp ở đúng _index | 256 ô, size 100, mọi cặp ở đúng _index |
| Tra mã không có ("TX9999") | Trả về None | None |
