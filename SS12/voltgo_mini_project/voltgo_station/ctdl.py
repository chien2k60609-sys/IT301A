"""Phần 1 (AI-0): thư viện cấu trúc dữ liệu tuyến tính của VoltGo.

LinkedQueue và LinkedStack lưu dữ liệu bằng các Node nối nhau; không dùng list hay collections.deque bên trong.
"""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class LinkedQueue:
    """Hàng đợi: vào ở cuối (tail), ra ở đầu (head)."""

    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

    def is_empty(self):
        """Có sẵn."""
        return self.head is None

    def peek(self):
        """Có sẵn. Giá trị ở đầu hàng, không lấy ra."""
        if self.head is None:
            raise IndexError("hàng đợi rỗng")
        return self.head.value

    def to_list(self):
        """Có sẵn. List các giá trị từ đầu đến cuối hàng."""
        ket_qua = []
        current = self.head
        while current is not None:
            ket_qua.append(current.value)
            current = current.next
        return ket_qua

    def enqueue(self, value):
        """Thêm value vào cuối hàng, O(1)."""
        node = Node(value)          # tạo node mới chứa giá trị cần thêm
        if self.head is None:       # nếu hàng đợi đang rỗng
            self.head = node        # node mới là phần tử đầu hàng
            self.tail = node        # đồng thời cũng là phần tử cuối hàng
        else:                       # nếu hàng đợi đã có sẵn phần tử
            self.tail.next = node   # nối đuôi của node cuối hiện tại sang node mới
            self.tail = node        # cập nhật tail trỏ tới node mới vừa thêm
        self._size += 1             # tăng số lượng phần tử lên 1

    def dequeue(self):
        """Lấy và trả về giá trị ở đầu hàng, O(1). Rỗng báo IndexError("hàng đợi rỗng")."""
        if self.head is None:               # kiểm tra nếu hàng đợi đang rỗng
            raise IndexError("hàng đợi rỗng")  # báo lỗi theo đúng quy định
        value = self.head.value             # lưu lại giá trị của node đầu hàng
        self.head = self.head.next          # dời head sang node đứng kế tiếp
        if self.head is None:               # nếu sau khi lấy hàng đợi trở nên rỗng
            self.tail = None                # đưa tail về None để khớp với head
        self._size -= 1                     # giảm số lượng phần tử đi 1
        return value                        # trả về giá trị vừa lấy ở đầu hàng

    def size(self):
        """Số phần tử, O(1)."""
        return self._size  # trả về số lượng phần tử đang được theo dõi

    def roi_hang(self, value):
        """Bỏ node đầu tiên có giá trị value, trả True; không có thì trả False, hàng giữ nguyên."""
        prev = None                         # lưu node đứng ngay trước current
        current = self.head                 # bắt đầu duyệt từ đầu hàng
        while current is not None:          # lặp qua từng node cho đến hết hàng
            if current.value == value:      # nếu tìm thấy node đầu tiên có giá trị khớp
                if prev is None:            # trường hợp xóa trúng node đầu (head)
                    self.head = current.next  # dời head sang node đứng sau current
                else:                       # trường hợp xóa node ở giữa hoặc cuối hàng
                    prev.next = current.next  # nối thẳng node trước qua node sau current
                if current is self.tail:    # nếu node bị xóa là phần tử cuối (tail)
                    self.tail = prev        # lùi tail về node đứng ngay trước nó
                self._size -= 1             # giảm số lượng phần tử đi 1
                return True                 # báo đã tìm thấy và xóa thành công
            prev = current                  # cập nhật prev thành node hiện tại
            current = current.next          # bước tiếp sang node kế sau
        return False                        # duyệt hết hàng không thấy nên trả False


class LinkedStack:
    """Ngăn xếp: thêm và lấy ở đầu danh sách liên kết (head là đỉnh)."""

    def __init__(self):
        self.head = None
        self._size = 0

    def is_empty(self):
        """Có sẵn."""
        return self.head is None

    def push(self, value):
        """Đặt value lên đỉnh, O(1)."""
        self.head = Node(value, self.head)  # tạo node mới trỏ tới đỉnh cũ rồi đặt làm đỉnh mới
        self._size += 1                     # tăng số lượng phần tử lên 1

    def pop(self):
        """Lấy và trả về giá trị ở đỉnh, O(1). Rỗng báo IndexError("ngăn xếp rỗng")."""
        if self.head is None:               # kiểm tra nếu ngăn xếp đang rỗng
            raise IndexError("ngăn xếp rỗng")  # báo lỗi theo đúng quy định
        value = self.head.value             # lấy giá trị tại node đỉnh
        self.head = self.head.next          # dời đỉnh xuống node kế bên dưới
        self._size -= 1                     # giảm số lượng phần tử đi 1
        return value                        # trả về giá trị vừa lấy khỏi đỉnh

    def peek(self):
        """Giá trị ở đỉnh, không lấy ra. Rỗng báo IndexError("ngăn xếp rỗng")."""
        if self.head is None:               # kiểm tra nếu ngăn xếp đang rỗng
            raise IndexError("ngăn xếp rỗng")  # báo lỗi khi không có phần tử để xem
        return self.head.value              # trả về giá trị đỉnh mà không xóa node

    def size(self):
        """Số phần tử, O(1)."""
        return self._size  # trả về số lượng phần tử đang có trong ngăn xếp

    def clear(self):
        """Bỏ hết phần tử, O(1)."""
        self.head = None  # ngắt tham chiếu tới toàn bộ các node trong ngăn xếp
        self._size = 0    # đặt lại số lượng phần tử về 0
