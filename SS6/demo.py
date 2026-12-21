class SalaryData:
    #Khởi tạo
    def __init__(self, capacity):
        self._data = [None] * capacity
    #Lấy số phần tử
    def __size__(self):
        return self._size
    #Lấy phần tử tại vị trí index
    def _getitem(self, index):
        if self._size == 0:
            print("Danh sách chưa có phần tử nào")
        elif index < 0 or index > self._size-1:
            print("chỉ số vượt ngoài khoảng của mảng")
        else:
            return self._data[index]

    def _pop(self, index):
        if self._size == 0:
            print("Danh sách rỗng")
        elif index < 0 or index > self._size-1:
            print("Chỉ số vượt ngoài khoảng của mảng")
        else:
            temp = self._data[index]
            for i in range (index, self._size-1):
                self._data[i] = self._data[i+1]
            self._data[self._size-1] = None
            self._size += -1
            return temp

    def _additem(self, index, item):
        if self._size == self._capacity:
            print("Danh sách đã đầy")
        elif index<0 or index> self._size-1:
            # Thêm phần tử vào đuôi
            self._data[self._size]= item
            self._size +=1
        else:
            #Thêm phần tử vào vị trí bất kì khác đuôi
            # Thực hiện thao tác dồn các phần tử về sau và chèn phần tử vào vị trí index
            for i in range(self._size, index, -1):
                self._data[i] = self._data[i-1]
            self._data[index]= item
            self._size +=1

    def _insert(self, index, item):
        if self._size == 0:
            print("Danh sách rỗng")
        elif not 0 <= index < self._size:
            print("Chỉ số vượt ngoài khoảng của mảng")
        else:
            self._data[index] = item


salaries = SalaryData(100) #Quản lý tối đa lương 100 người