class DiemThi:
    def __init__(self, capacity=100):
        self._size = 0
        self._capacity = capacity
        self._data = [None] * capacity

    def __size__(self):
        return self._size

    def _additem(self, k, v):
        if self._size == self._capacity:
            print("Danh sách đã đầy")
            return
        if k < 0:
            k = 0
        elif k > self._size:
            k = self._size
        for i in range(self._size, k, -1):
            self._data[i] = self._data[i - 1]
        self._data[k] = v
        self._size += 1

    def _insertitem(self, k, v):
        if self._size == 0:
            print("Danh sách rỗng")
        elif not 0 <= k < self._size:
            print("Chỉ số vượt ngoài khoảng của mảng")
        else:
            self._data[k] = v

    def _pop(self, k=-1):
        if self._size == 0:
            print("Danh sách rỗng")
            return None
        if k == -1:
            k = self._size - 1
        if k < 0 or k > self._size - 1:
            print("Chỉ số vượt ngoài khoảng của mảng")
            return None
        temp = self._data[k]
        for i in range(k, self._size - 1):
            self._data[i] = self._data[i + 1]
        self._data[self._size - 1] = None
        self._size -= 1
        return temp

    def _viewlist(self):
        for i in range(self._size):
            print(self._data[i], end=" ")
        print()


ds = None
while True:
    print("\n1. Khởi tạo danh sách")
    print("2. Thêm 1 điểm thi mới vào danh sách")
    print("3. Cập nhật điểm thi")
    print("4. Xem điểm thi theo vị trí")
    print("5. Xem toàn bộ điểm thi")
    print("6. Kết thúc")
    chon = input("Chọn chức năng: ")

    if chon == "1":
        n = int(input("Nhập số lượng tối đa: "))
        ds = DiemThi(n)
        print("Đã khởi tạo!")
    elif chon == "2":
        k = int(input("Nhập vị trí k: "))
        v = float(input("Nhập điểm: "))
        ds._additem(k, v)
    elif chon == "3":
        k = int(input("Nhập vị trí k: "))
        v = float(input("Nhập điểm mới: "))
        ds._insertitem(k, v)
    elif chon == "4":
        k = int(input("Nhập vị trí cần xem: "))
        if 0 <= k < ds.__size__():
            print("Điểm thi:", ds._data[k])
        else:
            print("Chỉ số vượt ngoài khoảng của mảng")
    elif chon == "5":
        ds._viewlist()
    elif chon == "6":
        break
