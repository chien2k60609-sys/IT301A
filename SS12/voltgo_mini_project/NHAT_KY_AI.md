# NHẬT KÝ DÙNG AI – MINI PROJECT VOLTGO STATION

## 1. Các cuộc trò chuyện với AI (Phần 2)

| STT | Công cụ | Link chia sẻ | Dùng cho mục nào |
|---|---|---|---|
| 1 | Antigravity AI | (điền link cuộc trò chuyện khi nộp nếu có) | Hỗ trợ triển khai Nhóm B (tram_sac.py, tien_sac.py, do_hieu_nang.py, main.py, ai_thong_ke.py) và chạy kiểm thử |

## 2. Giữ – sửa – loại bỏ (ai_thong_ke.py)

| Hàm | Quyết định (giữ / sửa / loại bỏ) | Dữ liệu thử chứng minh | Lý do |
|---|---|---|---|
| ai_tong_kwh | Giữ | [] -> 0; [{"bien_so": "A", "kwh": 10}, {"bien_so": "B", "kwh": 25}] -> 35 | Logic cộng dồn chính xác, không sửa đầu vào, độ phức tạp O(n) |
| ai_bo_phien_xong | Sửa (viết lại thành bo_phien_xong) | [{"bien_so": "A", "kwh": 10, "trang_thai": "xong"}, {"bien_so": "B", "kwh": 20, "trang_thai": "xong"}, {"bien_so": "C", "kwh": 30, "trang_thai": "dang_sac"}] -> ai_bo_phien_xong trả sai ["B", "C"] và sửa mất 1 phần tử trong list gốc; bo_phien_xong trả đúng ["C"] và giữ nguyên đầu vào | Xoá trong lúc duyệt làm sót phiên thứ hai khi hai phiên "xong" đứng cạnh nhau, lại làm hỏng dữ liệu gốc và tốn O(n^2) |
| ai_dem_luot | Loại bỏ (nếu dùng với dữ liệu lớn) | ["51K-1", "30A-2", "51K-1"] -> [("51K-1", 2), ("30A-2", 1)] | Kết quả đúng trên dữ liệu nhỏ nhưng độ phức tạp O(n^2) do lồng list comprehension và count() trong vòng lặp |

## 3. Mã AI viết cho bạn ở Phần 2: một chỗ AI viết sai hoặc chưa đủ và cách bạn phát hiện

- Trường hợp sai của mã AI viết sẵn (ai_bo_phien_xong): AI dùng ds_phien.remove(phien) ngay trong vòng lặp for phien in ds_phien. Khi chạy thử với hai phiên trạng thái "xong" nằm liền nhau (A xong, B xong, C đang sạc), phần tử B không bị xoá mà còn sót lại trong kết quả, đồng thời danh sách đầu vào bị thay đổi trực tiếp. Đã sửa thành hàm bo_phien_xong tạo list mới bằng duyệt một lượt O(n).
- Các trường hợp biên đã chạy kiểm chứng cho Phần 2:
  - TramSac: kiểm tra pin biên 0 (vào hàng ưu tiên), 19 (ưu tiên), 20 (vào hàng thường), 100 (thường), gọi xe khi có 5 ưu tiên + 2 thường cho đúng thứ tự 3 ưu tiên rồi 1 thường, gọi xe khi cả hai hàng đều rỗng trả None, và kiểm tra biển số trùng giữa hai hàng.
  - tien_sac: kiểm tra 0 kWh (0đ), 35 kWh (137.500đ) và bảng giá tuỳ biến 2 bậc [(5, 3000), (None, 5000)] với 12 kWh (50.000đ).
  - main.py: chạy thử chuỗi lệnh có đầy đủ dữ liệu lỗi (chọn menu 11, biển số sai, pin 200, xe trùng, huỷ/rời xe không tồn tại, hoàn tác/làm lại khi rỗng, kWh = 0 và abc) để chắc chắn chương trình không văng lỗi và giữ đúng thông báo từng chữ theo SRS.
