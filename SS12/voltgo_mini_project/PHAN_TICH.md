# PHÂN TÍCH VÀ THIẾT KẾ – MINI PROJECT VOLTGO STATION

- **Họ tên:** (điền họ tên)
- **Lớp:** (điền tên lớp)
- **Link repository:** (điền link GitHub [Tên Lớp]_IT301_MiniProject01)
- **Máy đo (CPU, hệ điều hành) và phiên bản Python:** Intel(R) Core(TM) i7-8650U CPU @ 1.90GHz, Microsoft Windows 11 Pro, Python 3.12.10

## 1. Lựa chọn cấu trúc dữ liệu

| Chức năng | Cấu trúc đã chọn | Thao tác chính và Big-O | Lý do chọn | Phương án đã loại và vì sao |
|---|---|---|---|---|
| Hàng xe chờ (FR-01, FR-05) | LinkedQueue (hai hàng đợi liên kết đơn) | enqueue O(1), dequeue O(1), kiểm tra trùng O(n) | Giữ đúng thứ tự vào trước ra trước, thêm cuối và gọi đầu đều O(1) không dời phần tử | list Python: pop(0) ở đầu tốn O(n) phải dồn toàn bộ hàng |
| Gọi xe luân phiên ưu tiên/thường (FR-06) | Hai LinkedQueue + biến đếm _lien_tiep | goi_xe O(1) | Chọn trực tiếp giữa hai đầu hàng và đếm tối đa 3 xe ưu tiên liên tiếp để không bỏ quên xe thường | Một hàng ưu tiên chung hoặc gộp list: chèn xen giữa tốn O(n) |
| Xe rời hàng chờ (FR-07) | LinkedQueue.roi_hang | Duyệt node và nối lại con trỏ O(n) | Xóa được ở đầu, giữa, cuối và cập nhật đúng head, tail, _size mà không đổi cấu trúc hàng | Mảng động có dịch phần tử: phải dời toàn bộ đoạn sau khi xóa giữa/đầu |
| Lịch sạc có Hoàn tác, Làm lại (FR-03) | list (ds_lich) + hai LinkedStack (_lich_su, _lam_lai) | dat_lich O(n), hoan_tac và lam_lai O(1) hoặc O(n) | Lịch sạc giữ thứ tự lượt; hoàn tác/làm lại hoạt động theo kiểu LIFO nên ngăn xếp khớp tự nhiên | Sao chép toàn bộ ds_lich mỗi lần thao tác: tốn bộ nhớ O(n) cho mỗi bước |
| Danh sách 5 xe vừa gọi (FR-06) | collections.deque(maxlen=5) | append O(1) | Tự động đẩy xe cũ nhất ở đầu khi đủ 5 xe, giữ thứ tự cũ trước mới sau đúng yêu cầu | list kèm pop(0): phải tự kiểm tra độ dài và dịch mảng khi đầy |
| Tính tiền theo bậc (FR-08) | Đệ quy trên list các tuple BANG_GIA | tien_sac O(b) với b là số bậc | Tách phần kWh vượt bậc đầu và gọi đệ quy cho các bậc sau, xử lý mọi số bậc | Viết if/elif cố định 3 bậc: sai ngay khi bảng giá thay đổi số bậc |

## 2. Độ phức tạp các phương thức

| Phương thức | Big-O (xấu nhất) | Lý do (một câu) |
|---|---|---|
| LinkedQueue.enqueue | O(1) | Có sẵn con trỏ tail nên chỉ nối node mới sau tail và cập nhật tail |
| LinkedQueue.dequeue | O(1) | Chỉ lấy giá trị ở head rồi dời head sang head.next |
| LinkedQueue.roi_hang | O(n) | Trường hợp xấu nhất phải duyệt qua cả n node từ head để tìm biển số |
| LichSac.huy_lich | O(n) | Phải tìm vị trí biển số trong ds_lich và pop(vi_tri) làm dồn phần tử phía sau |
| LichSac.hoan_tac (thao tác huỷ) | O(n) | Phải gọi ds_lich.insert(vi_tri, bien_so) nên có thể dồn tối đa n phần tử sang phải |
| TramSac.xe_den | O(n) | Phải duyệt hai hàng đợi hiện có để kiểm tra biển số trùng trước khi enqueue |
| TramSac.goi_xe | O(1) | Chỉ kiểm tra rỗng, dequeue ở đầu một trong hai hàng đợi và append vào deque maxlen=5 |

## 3. Số đo hiệu năng (chức năng 10 trên máy của bạn)

```text
n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)
20000 | 93.3 | 11.1 | 2.1
40000 | 301.9 | 21.5 | 3.9
80000 | 1732.4 | 43.2 | 7.0
```

Nhận xét: Khi n tăng gấp đôi, list.pop(0) tăng khoảng 3,2 đến 5,7 lần (đặc trưng độ phức tạp O(n^2) do mỗi lần lấy đầu phải dồn cả mảng), còn LinkedQueue và deque chỉ tăng khoảng 1,8 đến 2,0 lần đúng quy luật tuyến tính O(n). Vì deque cài bằng C nên chạy nhanh hơn LinkedQueue viết bằng Python khoảng 5–6 lần ở 80.000 phần tử. Với VoltGo, nếu tự cài nên dùng LinkedQueue thay vì list.pop(0), còn trong thực tế sản phẩm Python nên ưu tiên collections.deque cho hàng đợi quy mô lớn.

## 4. Phân tích mã do AI sinh (ai_thong_ke.py)

| Hàm | Đúng/Sai với yêu cầu | Big-O | Giải thích |
|---|---|---|---|
| ai_tong_kwh | Đúng | O(n) | Duyệt qua từng phiên một lần để cộng dồn kwh, trả 0 khi danh sách rỗng |
| ai_bo_phien_xong | Sai | O(n^2) | Gọi remove() ngay khi đang lặp làm nhảy qua phần tử kế tiếp nếu có hai phiên "xong" liền nhau, đồng thời làm thay đổi ds_phien đầu vào |
| ai_dem_luot | Đúng kết quả nhưng chậm | O(n^2) | Tạo lại [cap[0] for cap in ket_qua] và gọi count(bs) bên trong vòng lặp nên rất chậm khi dữ liệu lớn |
