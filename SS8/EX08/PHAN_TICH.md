# Phân tích lỗi: nút "Bài trước" và "Bài tiếp theo"

## 1. current ở đâu sau play_first() và next_song()? prev_song() hiện tại dời theo liên kết nào?

- Sau play_first(), current ở ZM001; sau next_song(), current ở ZM002.
- prev_song() của mã hiện tại dời current theo liên kết next nên nhảy sang bài sau (ZM003).

## 2. Dòng lệnh cần sửa trong prev_song

Đổi self.current = self.current.next thành self.current = self.current.prev (sau khi đã kiểm tra điều kiện biên).

## 3. Lần bấm "Bài trước" thứ hai: current thành gì? Vì sao AttributeError?

- Khi current đang ở ZM003 (ZM003.next là None), sau lệnh gán thì current thành None.
- Dòng return gọi self.current.value tức là đọc .value trên None nên báo AttributeError: 'NoneType' object has no attribute 'value'.

## 4. Vì sao phải kiểm tra biên trước khi dời current?

- Khi không kiểm tra trước, current bị gán thành None nên trình phát mất dấu bài đang phát.
- Kiểm tra biên trước giúp giữ nguyên current ở bài đầu hoặc bài cuối khi không thể đi tiếp.

## 5. Điều kiện "đang ở bài cuối", "đang ở bài đầu" chỉ dùng current

- Đang ở bài cuối: self.current.next is None
- Đang ở bài đầu: self.current.prev is None

## 6. Trình phát mới mở: current là gì? next_song() báo lỗi gì?

- Với trình phát mới mở, current là None.
- next_song() của mã hiện tại báo AttributeError ở dòng self.current = self.current.next (dòng 35 của mã ban đầu) vì gọi .next trên None.

## 7. play_first() khi danh sách chưa có bài: hiện tại làm gì, sửa thế nào?

- Hiện tại gán self.current = None rồi gọi self.current.value nên báo AttributeError.
- Sửa: kiểm tra if self.head is None: return "Danh sách phát đang trống." trước khi gán self.current.

## 8. Số bước mỗi lần bấm nút; nếu là danh sách liên kết đơn thì nút "Bài trước" tốn bao nhiêu?

- Với danh sách liên kết đôi: mỗi lần bấm nút chỉ tốn O(1) (1 bước theo next hoặc prev), dù danh sách dài 3 hay 3.000 bài.
- Nếu là danh sách liên kết đơn: nút "Bài trước" tốn O(n) bước vì không có con trỏ prev, phải duyệt từ head để tìm node đứng ngay trước current.

## Bảng trạng thái (nên điền)

| Thao tác | current trước | current sau | Thông báo trả về |
|---|---|---|---|
| play_first() | None | ZM001 | Đang phát: ZM001 |
| next_song() | ZM001 | ZM002 | Đang phát: ZM002 |
| prev_song() | ZM002 | ZM001 | Đang phát: ZM001 |
| prev_song() | ZM001 | ZM001 | Đã ở bài đầu, không thể lùi. |
| next_song() ở ZM003 | ZM003 | ZM003 | Đã ở bài cuối, không thể chuyển tiếp. |
