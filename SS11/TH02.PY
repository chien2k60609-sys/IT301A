class CongViec:
    def __init__(self, ma_cv, ten_cv, ngay_thuc_hien, trang_thai):
        self.ma_cv = ma_cv
        self.ten_cv = ten_cv
        self.ngay_thuc_hien = ngay_thuc_hien
        self.trang_thai = trang_thai

    def __str__(self):
        return f"| {self.ma_cv:<10} | {self.ten_cv:<25} | {self.ngay_thuc_hien:<15} | {self.trang_thai:<15} |"


class CongViecStack:
    def __init__(self):
        self._items = []

    def is_empty(self):
        return len(self._items) == 0

    # Thêm mới vào đỉnh Stack
    def push(self, cv):
        self._items.append(cv)

    # Lấy và loại bỏ phần tử ở đỉnh Stack
    def pop(self):
        if self.is_empty():
            return None
        return self._items.pop()

    # Lấy nhưng không loại bỏ phần tử ở đỉnh Stack
    def peek(self):
        if self.is_empty():
            return None
        return self._items[-1]


def in_tieu_de_bang():
    print("-" * 78)
    print(f"| {'Mã CV':<10} | {'Tên công việc':<25} | {'Ngày thực hiện':<15} | {'Trạng thái':<15} |")
    print("-" * 78)


# 1. Thêm mới 1 công việc
def them_cong_viec(stack):
    ma = input("Nhập mã công việc: ").strip()
    ten = input("Nhập tên công việc: ").strip()
    ngay = input("Nhập ngày thực hiện (dd/mm/yyyy): ").strip()
    trang_thai = input("Nhập trạng thái (Chưa làm / Đang làm / Hoàn thành): ").strip()

    stack.push(CongViec(ma, ten, ngay, trang_thai))
    print("=> Thêm công việc thành công!")


# 2. Hiển thị tất cả công việc (dùng Stack tạm để giữ nguyên thứ tự)
def hien_thi_tat_ca(stack):
    if stack.is_empty():
        print("Danh sách công việc đang trống!")
        return

    temp = CongViecStack()
    in_tieu_de_bang()
    while not stack.is_empty():
        cv = stack.pop()
        print(cv)
        temp.push(cv)
    print("-" * 78)

    # Đưa dữ liệu trả lại Stack chính
    while not temp.is_empty():
        stack.push(temp.pop())


# 3. Tìm kiếm công việc theo mã công việc
def tim_kiem_theo_ma(stack):
    if stack.is_empty():
        print("Danh sách công việc đang trống!")
        return

    ma_can_tim = input("Nhập mã công việc cần tìm: ").strip().lower()
    temp = CongViecStack()
    tim_thay = False

    while not stack.is_empty():
        cv = stack.pop()
        if cv.ma_cv.lower() == ma_can_tim:
            if not tim_thay:
                in_tieu_de_bang()
            print(cv)
            tim_thay = True
        temp.push(cv)

    while not temp.is_empty():
        stack.push(temp.pop())

    if tim_thay:
        print("-" * 78)
    else:
        print(f"Không tìm thấy công việc có mã: {ma_can_tim}")


# 4. Tìm kiếm công việc theo tên công việc
def tim_kiem_theo_ten(stack):
    if stack.is_empty():
        print("Danh sách công việc đang trống!")
        return

    ten_can_tim = input("Nhập tên công việc cần tìm: ").strip().lower()
    temp = CongViecStack()
    tim_thay = False

    while not stack.is_empty():
        cv = stack.pop()
        if ten_can_tim in cv.ten_cv.lower():
            if not tim_thay:
                in_tieu_de_bang()
            print(cv)
            tim_thay = True
        temp.push(cv)

    while not temp.is_empty():
        stack.push(temp.pop())

    if tim_thay:
        print("-" * 78)
    else:
        print(f"Không tìm thấy công việc nào chứa tên: {ten_can_tim}")


# 5. Cập nhật thông tin công việc theo mã
def cap_nhat_cong_viec(stack):
    if stack.is_empty():
        print("Danh sách công việc đang trống!")
        return

    ma_can_sua = input("Nhập mã công việc cần cập nhật: ").strip().lower()
    temp = CongViecStack()
    tim_thay = False

    while not stack.is_empty():
        cv = stack.pop()
        if cv.ma_cv.lower() == ma_can_sua:
            print("Thông tin hiện tại:", cv)
            ten_moi = input("Nhập tên mới (Enter để giữ nguyên): ").strip()
            if ten_moi:
                cv.ten_cv = ten_moi

            ngay_moi = input("Nhập ngày thực hiện mới (Enter để giữ nguyên): ").strip()
            if ngay_moi:
                cv.ngay_thuc_hien = ngay_moi

            trang_thai_moi = input("Nhập trạng thái mới (Enter để giữ nguyên): ").strip()
            if trang_thai_moi:
                cv.trang_thai = trang_thai_moi

            tim_thay = True
            print("=> Cập nhật thành công!")
        temp.push(cv)

    while not temp.is_empty():
        stack.push(temp.pop())

    if not tim_thay:
        print(f"Không tìm thấy công việc có mã: {ma_can_sua}")


def main():
    stack = CongViecStack()
    while True:
        print("\n--------------- QUẢN LÝ CÔNG VIỆC -----------------")
        print("1. Thêm mới 1 công việc")
        print("2. Hiển thị tất cả công việc")
        print("3. Tìm kiếm công việc theo mã công việc")
        print("4. Tìm kiếm công việc theo tên công việc")
        print("5. Cập nhật thông tin công việc")
        print("6. Thoát.")

        choice = input("Chọn chức năng (1-6): ").strip()

        if choice == "1":
            them_cong_viec(stack)
        elif choice == "2":
            hien_thi_tat_ca(stack)
        elif choice == "3":
            tim_kiem_theo_ma(stack)
        elif choice == "4":
            tim_kiem_theo_ten(stack)
        elif choice == "5":
            cap_nhat_cong_viec(stack)
        elif choice == "6":
            print("Đã thoát chương trình.")
            break
        else:
            print("Lựa chọn không hợp lệ! Vui lòng chọn từ 1 đến 6.")


if __name__ == "__main__":
    main()
