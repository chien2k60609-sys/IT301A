"""Phần 1 (AI-0): bộ test tự viết cho ctdl.py và lich_sac.py (tập trung các trường hợp biên)."""
from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac


def kiem_tra_loi(loai_loi, thong_bao, ham):
    """Kiểm tra ngoại lệ bằng try/except theo ràng buộc C-06."""
    try:
        ham()
    except loai_loi as err:
        assert str(err) == thong_bao, f"Sai thông báo: {err}"
        return
    raise AssertionError(f"Phải báo {loai_loi.__name__}('{thong_bao}')")


def test_queue_rong_va_mot_phan_tu():
    q = LinkedQueue()
    assert q.is_empty() and q.size() == 0 and q.to_list() == []
    kiem_tra_loi(IndexError, "hàng đợi rỗng", q.dequeue)
    kiem_tra_loi(IndexError, "hàng đợi rỗng", q.peek)

    q.enqueue("X1")
    assert not q.is_empty() and q.size() == 1 and q.peek() == "X1"
    assert q.head is q.tail and q.to_list() == ["X1"]

    # Lấy hết phần tử duy nhất rồi thêm lại
    assert q.dequeue() == "X1"
    assert q.is_empty() and q.size() == 0 and q.head is None and q.tail is None
    q.enqueue("X2")
    assert q.size() == 1 and q.peek() == "X2" and q.dequeue() == "X2"


def test_queue_roi_hang_cac_vi_tri():
    # Rỗng và không tồn tại
    q_rong = LinkedQueue()
    assert q_rong.roi_hang("A") is False and q_rong.size() == 0

    # Một phần tử duy nhất: xoá xong phải thêm mới được
    q1 = LinkedQueue()
    q1.enqueue("A")
    assert q1.roi_hang("A") is True
    assert q1.is_empty() and q1.size() == 0 and q1.head is None and q1.tail is None
    q1.enqueue("B")
    assert q1.to_list() == ["B"] and q1.dequeue() == "B"

    # Xoá đầu, giữa, cuối và kiểm tra tail sau khi xoá cuối
    q = LinkedQueue()
    for x in ["A", "B", "C", "D"]:
        q.enqueue(x)
    assert q.roi_hang("Z") is False and q.size() == 4
    assert q.roi_hang("A") is True and q.to_list() == ["B", "C", "D"] and q.size() == 3
    assert q.roi_hang("C") is True and q.to_list() == ["B", "D"] and q.size() == 2
    assert q.roi_hang("D") is True and q.to_list() == ["B"] and q.tail.value == "B" and q.size() == 1
    q.enqueue("E")
    assert q.to_list() == ["B", "E"] and q.dequeue() == "B" and q.dequeue() == "E"


def test_queue_roi_hang_trung_lap():
    q = LinkedQueue()
    for x in ["A", "B", "A"]:
        q.enqueue(x)
    # Chỉ bỏ node đầu tiên có giá trị A
    assert q.roi_hang("A") is True
    assert q.to_list() == ["B", "A"] and q.size() == 2 and q.tail.value == "A"


def test_stack_rong_mot_phan_tu_va_clear():
    s = LinkedStack()
    assert s.is_empty() and s.size() == 0
    kiem_tra_loi(IndexError, "ngăn xếp rỗng", s.pop)
    kiem_tra_loi(IndexError, "ngăn xếp rỗng", s.peek)

    s.push(10)
    assert not s.is_empty() and s.size() == 1 and s.peek() == 10
    assert s.pop() == 10 and s.is_empty() and s.size() == 0

    for x in [1, 2, 3]:
        s.push(x)
    assert s.size() == 3 and s.peek() == 3
    s.clear()
    assert s.is_empty() and s.size() == 0 and s.head is None
    kiem_tra_loi(IndexError, "ngăn xếp rỗng", s.pop)
    s.push(99)
    assert s.size() == 1 and s.pop() == 99


def test_lich_sac_rong_va_trung_lap():
    lich = LichSac()
    assert lich.hoan_tac() is None
    assert lich.lam_lai() is None
    assert lich.huy_lich("51K-111.11") is False

    lich.dat_lich("51K-111.11")
    lich.dat_lich("51K-222.22")
    assert lich.hoan_tac() == "51K-222.22"
    # Đặt trùng khi _lam_lai đang có thao tác phải báo lỗi và không xoá _lam_lai
    kiem_tra_loi(ValueError, "Xe đã có lịch sạc", lambda: lich.dat_lich("51K-111.11"))
    assert lich.lam_lai() == "51K-222.22" and lich.ds_lich == ["51K-111.11", "51K-222.22"]

    # Huỷ không có cũng không được làm mất _lam_lai
    assert lich.hoan_tac() == "51K-222.22"
    assert lich.huy_lich("51K-999.99") is False
    assert lich.lam_lai() == "51K-222.22"


def test_lich_sac_hoan_tac_lam_lai_nhieu_buoc_va_xoa_lam_lai():
    lich = LichSac()
    lich.dat_lich("51K-111.11")
    lich.dat_lich("51K-222.22")
    lich.dat_lich("51K-333.33")
    # Huỷ ở giữa và ở cuối
    assert lich.huy_lich("51K-222.22") is True
    assert lich.huy_lich("51K-333.33") is True
    assert lich.ds_lich == ["51K-111.11"]

    # Hoàn tác liên tiếp 2 lần rồi làm lại liên tiếp 2 lần
    assert lich.hoan_tac() == "51K-333.33" and lich.ds_lich == ["51K-111.11", "51K-333.33"]
    assert lich.hoan_tac() == "51K-222.22" and lich.ds_lich == ["51K-111.11", "51K-222.22", "51K-333.33"]
    assert lich.lam_lai() == "51K-222.22" and lich.ds_lich == ["51K-111.11", "51K-333.33"]
    assert lich.lam_lai() == "51K-333.33" and lich.ds_lich == ["51K-111.11"]
    assert lich.lam_lai() is None

    # Đặt lại xe đã huỷ và thao tác mới sau hoàn tác làm mất _lam_lai
    lich.dat_lich("51K-222.22")
    assert lich.hoan_tac() == "51K-222.22"
    lich.dat_lich("51K-444.44")
    assert lich.lam_lai() is None

    assert lich.hoan_tac() == "51K-444.44"
    assert lich.huy_lich("51K-111.11") is True
    assert lich.lam_lai() is None and lich.ds_lich == []
