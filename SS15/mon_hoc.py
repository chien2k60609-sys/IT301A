"""Bài tập tự cài đặt bảng băm lưu danh sách môn học và tìm kiếm nhanh theo mã môn, tên môn, học kỳ."""


class MonHoc:
    """Lưu thông tin một môn học gồm mã môn học, tên môn học và học kỳ."""

    def __init__(self, ma_mon, ten_mon, hoc_ky):
        self.ma_mon = ma_mon.strip()        # mã môn học (ví dụ: IT301)
        self.ten_mon = ten_mon.strip()      # tên môn học
        self.hoc_ky = str(hoc_ky).strip()   # học kỳ (ví dụ: HK1, HK2)

    def __str__(self):
        return f"{self.ma_mon} | {self.ten_mon} | {self.hoc_ky}"


class BangBam:
    """Bảng băm xử lý đụng độ bằng nối kết (chaining), lưu cặp (khóa chuẩn hóa, MonHoc)."""

    def __init__(self, capacity=17):
        self._capacity = capacity
        self._buckets = [[] for _ in range(capacity)]
        self._size = 0

    def _chuan_hoa(self, key):
        """Chuẩn hóa khóa về chữ thường, bỏ khoảng trắng hai đầu để tìm kiếm không phân biệt hoa thường."""
        return str(key).strip().lower()

    def _index(self, key):
        """Tính chỉ số bucket từ khóa bằng hàm băm đa thức (cơ số 31)."""
        value = 0
        for ch in self._chuan_hoa(key):
            value = value * 31 + ord(ch)
        return value % self._capacity

    def put(self, key, mon_hoc):
        """Thêm mới hoặc cập nhật môn học theo mã môn vào bucket ứng với key."""
        khoa = self._chuan_hoa(key)
        bucket = self._buckets[self._index(khoa)]
        ma_chuan = self._chuan_hoa(mon_hoc.ma_mon)
        for i in range(len(bucket)):
            _, mon_cu = bucket[i]
            if self._chuan_hoa(mon_cu.ma_mon) == ma_chuan:
                bucket[i] = (khoa, mon_hoc)
                return
        bucket.append((khoa, mon_hoc))
        self._size += 1

    def remove(self, key, ma_mon):
        """Xóa môn học có mã ma_mon khỏi bucket của key (dùng khi cập nhật lại thông tin)."""
        khoa = self._chuan_hoa(key)
        bucket = self._buckets[self._index(khoa)]
        ma_chuan = self._chuan_hoa(ma_mon)
        for i in range(len(bucket)):
            k, mon = bucket[i]
            if k == khoa and self._chuan_hoa(mon.ma_mon) == ma_chuan:
                bucket.pop(i)
                self._size -= 1
                return True
        return False

    def get_all(self, key):
        """Trả về list tất cả môn học khớp chính xác với key trong O(1) trung bình."""
        khoa = self._chuan_hoa(key)
        bucket = self._buckets[self._index(khoa)]
        ket_qua = []
        for k, mon in bucket:
            if k == khoa:
                ket_qua.append(mon)
        return ket_qua


class BangBamMonHoc:
    """Quản lý danh sách môn học với 3 bảng băm giúp tìm kiếm nhanh theo mã môn, tên môn và học kỳ."""

    def __init__(self, capacity=17):
        self._theo_ma = BangBam(capacity)
        self._theo_ten = BangBam(capacity)
        self._theo_hoc_ky = BangBam(capacity)

    def them_mon(self, mon_hoc):
        """Thêm môn học vào cả 3 bảng băm; nếu trùng mã môn thì cập nhật lại ở cả 3 bảng."""
        mon_cu = self.tim_theo_ma(mon_hoc.ma_mon)
        if mon_cu is not None:
            self._theo_ten.remove(mon_cu.ten_mon, mon_cu.ma_mon)
            self._theo_hoc_ky.remove(mon_cu.hoc_ky, mon_cu.ma_mon)
        self._theo_ma.put(mon_hoc.ma_mon, mon_hoc)
        self._theo_ten.put(mon_hoc.ten_mon, mon_hoc)
        self._theo_hoc_ky.put(mon_hoc.hoc_ky, mon_hoc)

    def tim_theo_ma(self, ma_mon):
        """Tìm nhanh 1 môn học theo mã môn (trả về MonHoc hoặc None)."""
        ket_qua = self._theo_ma.get_all(ma_mon)
        if ket_qua:
            return ket_qua[0]
        return None

    def tim_theo_ten(self, ten_mon):
        """Tìm nhanh danh sách môn học theo tên môn (có thể nhiều môn trùng tên)."""
        return self._theo_ten.get_all(ten_mon)

    def tim_theo_hoc_ky(self, hoc_ky):
        """Tìm nhanh danh sách môn học thuộc một học kỳ."""
        return self._theo_hoc_ky.get_all(hoc_ky)


if __name__ == "__main__":
    ds_mon = [
        MonHoc("IT101", "Nhập môn Lập trình", "HK1"),
        MonHoc("MA101", "Giải tích 1", "HK1"),
        MonHoc("IT201", "Lập trình hướng đối tượng", "HK2"),
        MonHoc("IT301", "Cấu trúc dữ liệu và giải thuật", "HK3"),
        MonHoc("IT302", "Cấu trúc dữ liệu và giải thuật", "HK4"),
        MonHoc("DB202", "Cơ sở dữ liệu", "HK2"),
    ]

    bang_mon = BangBamMonHoc()
    for mon in ds_mon:
        bang_mon.them_mon(mon)

    # 1. Tìm kiếm theo mã môn học
    print("=== Tìm theo mã môn: it301 ===")
    mon_tim = bang_mon.tim_theo_ma(" it301 ")
    assert mon_tim is not None and mon_tim.ma_mon == "IT301"
    print(mon_tim)
    assert bang_mon.tim_theo_ma("IT999") is None
    print("Tìm mã IT999:", bang_mon.tim_theo_ma("IT999"))

    # 2. Tìm kiếm theo tên môn học
    print("\n=== Tìm theo tên môn: Cấu trúc dữ liệu và giải thuật ===")
    theo_ten = bang_mon.tim_theo_ten("cấu trúc dữ liệu và giải thuật")
    assert [m.ma_mon for m in theo_ten] == ["IT301", "IT302"]
    for mon in theo_ten:
        print(mon)
    assert bang_mon.tim_theo_ten("Không tồn tại") == []

    # 3. Tìm kiếm theo học kỳ
    print("\n=== Tìm theo học kỳ: HK2 ===")
    theo_ky = bang_mon.tim_theo_hoc_ky("hk2")
    assert [m.ma_mon for m in theo_ky] == ["IT201", "DB202"]
    for mon in theo_ky:
        print(mon)
    assert bang_mon.tim_theo_hoc_ky("HK9") == []

    # 4. Cập nhật môn học trùng mã sang tên và học kỳ mới
    bang_mon.them_mon(MonHoc("DB202", "Hệ quản trị CSDL", "HK4"))
    assert bang_mon.tim_theo_ma("DB202").hoc_ky == "HK4"
    assert [m.ma_mon for m in bang_mon.tim_theo_hoc_ky("HK2")] == ["IT201"]
    assert [m.ma_mon for m in bang_mon.tim_theo_hoc_ky("HK4")] == ["IT302", "DB202"]
    print("\nCập nhật DB202 sang HK4:", bang_mon.tim_theo_ma("DB202"))
    print("Tất cả kiểm tra đều đạt!")
