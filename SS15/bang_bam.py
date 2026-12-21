class NhanVien:
    def __init__(self, id, name, department):
        self._id = id
        self._name = name
        self._department = department

class HashTableNhanVien:
    def __init__(self, capacity = 10):
        self._capacity = capacity
        self._buckets = [[] for _ in range(capacity)]
        self._size = 0

    def _index(self, key):
        value = 0
        for ch in key:
            value = value * 31 + ord(ch)
        return value % self._capacity

    def put_id(self, value: NhanVien):
        bucket = self._buckets[self._index(value._id)]
        for item in bucket:
            if item._id == value._id:
                item = value
                return
        bucket.append(value)
        self._size += 1

    def get_id(self, id):
        bucket = self._buckets[self._index(id)]

        for item in bucket:
            if item._id == id:
                return item
        return None

    def put_name(self, value: NhanVien):
        bucket = self._buckets[self._index(value._name)]

        for item in bucket:
            if item._id == value._id:
                item = value
                return
        bucket.append(value)
        self._size += 1

    def get_name(self, name):
        bucket = self._buckets[self._index(name)]

        found = []
        for item in bucket:
            if item._name == name:
                found.append(item)
        return found

    def put_department(self, value: NhanVien):
        bucket = self._buckets[self._index(value._department)]

        for item in bucket:
            if item._id == value._id:
                item = value
                return
        bucket.append(value)

    def get_department(self, department):
        bucket = self._buckets[self._index(department)]

        found1 = []
        for item in bucket:
            if item._department == department:
                found1.append(item)
        return found1

#Test:
nv1 = NhanVien("nv01","Nguyễn Vinh Quang","Kế toán")
nv2 = NhanVien("nv02","Trần Văn Chiến","Kế toán")
nv3 = NhanVien("nv03","Nguyễn Vinh Quang","Giám đốc")
nv4 = NhanVien("nv04","Lê Đức Mạnh","Nhân sự")
nv5 = NhanVien("nv05","Ngô Bá Quế","Nhân sự")
nv6 = NhanVien("nv06","Lại Tiến Nam","Kế toán")

list1 = HashTableNhanVien()
list1.put_id(nv1)
list1.put_id(nv2)
list1.put_id(nv3)
list1.put_id(nv4)
list1.put_id(nv5)
list1.put_id(nv6)

id = "nv04"
rs1 = list1.get_id(id)

if rs1 is not None:
    print(f"Tìm thấy nhân viên: Mã nhân viên {rs1._id} - Họ tên: {rs1._name} - Phòng ban: {rs1._department}")
else:
    print(f"Không tìm thấy nhân viên có mã {id}")


list2 = HashTableNhanVien()
list2.put_department(nv1)
list2.put_department(nv2)
list2.put_department(nv3)
list2.put_department(nv4)
list2.put_department(nv5)
list2.put_department(nv6)

depart = "Kế toán"
rs2 = list2.get_department(depart)

if len(rs2)>0:
    print(f"Có tất cả {len(rs2)} nhân viên ở phòng {depart}")
    for nv in rs2:
        print(f"Tìm thấy nhân viên: Mã nhân viên {nv._id} - Họ tên: {nv._name} - Phòng ban: {nv._department}")
else:
    print(f"Không tìm thấy nhân viên nào ở phòng ban {depart}")