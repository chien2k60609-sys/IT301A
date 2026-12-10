"""Nghiệp vụ bảng thông báo đơn hàng của ứng dụng Tiki.

Thông báo mới nhất đứng đầu. Bảng thông báo là danh sách liên kết đơn có head và size. Không dùng list Python để lưu bảng.
Các hàm đo so sánh với list Python bằng timeit.
"""
import timeit


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class NoticeFeed:
    """Danh sách liên kết đơn có head và size."""

    def __init__(self):
        self.head = None
        self.size = 0

    def add_first(self, value):
        """Thêm value trước head, tăng size."""
        node = Node(value)
        node.next = self.head
        self.head = node
        self.size += 1

    def get(self, index):
        """Giá trị ở chỉ số index (0 là head); ngoài 0..size-1 báo IndexError("Chỉ số ngoài phạm vi")."""
        if index < 0 or index >= self.size:
            raise IndexError("Chỉ số ngoài phạm vi")
        current = self.head
        for _ in range(index):
            current = current.next
        return current.value


def make_feed():
    """Có sẵn. Bảng mẫu: thêm lần lượt 5 thông báo, thông báo thêm sau cùng đứng đầu."""
    feed = NoticeFeed()
    for text in ["TK1001 đã xác nhận", "TK1001 đang giao", "TK1002 đã xác nhận", "TK1001 đã giao", "TK1003 đã xác nhận"]:
        feed.add_first(text)
    return feed


def push(feed, text):
    """Thêm thông báo mới (bỏ khoảng trắng hai đầu, 1 đến 60 ký tự, sai báo ValueError("Thông báo phải có từ 1 đến 60 ký tự")).
    Trả về nội dung đã thêm."""
    content = text.strip()
    if len(content) < 1 or len(content) > 60:
        raise ValueError("Thông báo phải có từ 1 đến 60 ký tự")
    feed.add_first(content)
    return content


def parse_count(text, low, high, message):
    """Có sẵn. Số nguyên trong [low, high], sai báo ValueError(message)."""
    text = text.strip()
    if not text.isdigit() or not low <= int(text) <= high:
        raise ValueError(message)
    return int(text)


def latest(feed, k_text):
    """k thông báo mới nhất (k là số nguyên dương; k lớn hơn size thì lấy tất cả) dưới dạng list, duyệt một lần từ head.
    k sai báo ValueError("Số thông báo phải là số nguyên dương")."""
    k_str = k_text.strip()
    if not (k_str.isascii() and k_str.isdigit()) or int(k_str) <= 0:
        raise ValueError("Số thông báo phải là số nguyên dương")
    k = int(k_str)
    items = []
    current = feed.head
    while current is not None and len(items) < k:
        items.append(current.value)
        current = current.next
    return items


def notice_at(feed, i_text):
    """Thông báo thứ i (đếm từ 1, mới nhất là 1); ngoài 1..size báo ValueError("Thứ tự phải từ 1 đến <size>")."""
    pos = parse_count(i_text, 1, feed.size, f"Thứ tự phải từ 1 đến {feed.size}")
    return feed.get(pos - 1)


def bench_front(sizes, number=1):
    """Với từng n: thời gian (ms) thêm n thông báo vào đầu một list rỗng bằng insert(0, ...) và vào một NoticeFeed rỗng.
    Trả về list bộ (n, ms list, ms danh sách liên kết)."""
    results = []
    for n in sizes:
        list_seconds = 0.0
        link_seconds = 0.0
        for _ in range(number):
            arr = []
            start = timeit.default_timer()
            for i in range(n):
                arr.insert(0, i)
            list_seconds += timeit.default_timer() - start

            feed = NoticeFeed()
            start = timeit.default_timer()
            for i in range(n):
                feed.add_first(i)
            link_seconds += timeit.default_timer() - start
        results.append((n, list_seconds / number * 1000, link_seconds / number * 1000))
    return results


def bench_index(sizes, probes=200, number=1):
    """Với từng n: dựng list và NoticeFeed n phần tử (không tính giờ), rồi đo (ms) đọc probes vị trí rải đều 0..n-1
    bằng items[i] và bằng feed.get(i). Trả về list bộ (n, ms list, ms danh sách liên kết)."""
    results = []
    for n in sizes:
        # Dựng sẵn dữ liệu và danh sách vị trí cần đọc trước khi bấm giờ
        items = list(range(n))
        feed = NoticeFeed()
        for i in range(n):
            feed.add_first(i)
        step = max(1, n // probes)
        positions = []
        for k in range(probes):
            positions.append(min(n - 1, k * step))

        start = timeit.default_timer()
        for _ in range(number):
            for idx in positions:
                _ = items[idx]
        list_seconds = timeit.default_timer() - start

        start = timeit.default_timer()
        for _ in range(number):
            for idx in positions:
                _ = feed.get(idx)
        link_seconds = timeit.default_timer() - start

        results.append((n, list_seconds / number * 1000, link_seconds / number * 1000))
    return results
