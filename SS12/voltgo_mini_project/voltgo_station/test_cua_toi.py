"""Phần 1 (AI-0): bộ test tự viết cho ctdl.py và lich_sac.py (tập trung các trường hợp biên)."""
from ctdl import LinkedQueue, LinkedStack  # nhập hai lớp cấu trúc dữ liệu cần kiểm thử
from lich_sac import LichSac               # nhập lớp quản lý lịch sạc cần kiểm thử


def kiem_tra_loi(loai_loi, thong_bao, ham):
    """Kiểm tra ngoại lệ bằng try/except theo ràng buộc C-06."""
    try:                                                                # chạy hàm dự kiến sẽ phát sinh lỗi
        ham()                                                           # gọi hàm truyền vào
    except loai_loi as err:                                             # bắt đúng loại ngoại lệ mong đợi
        assert str(err) == thong_bao, f"Sai thông báo: {err}"           # kiểm tra nội dung thông báo khớp từng chữ
        return                                                          # đạt điều kiện thì thoát hàm kiểm tra
    raise AssertionError(f"Phải báo {loai_loi.__name__}('{thong_bao}')")  # không phát sinh lỗi thì báo thất bại


def test_queue_rong_va_mot_phan_tu():
    q = LinkedQueue()                                                   # tạo một hàng đợi rỗng mới
    assert q.is_empty() and q.size() == 0 and q.to_list() == []         # xác nhận hàng mới rỗng hoàn toàn
    kiem_tra_loi(IndexError, "hàng đợi rỗng", q.dequeue)                # thử lấy đầu khi hàng rỗng phải báo IndexError
    kiem_tra_loi(IndexError, "hàng đợi rỗng", q.peek)                   # thử xem đầu khi hàng rỗng phải báo IndexError

    q.enqueue("X1")                                                     # thêm phần tử đầu tiên vào hàng đợi
    assert not q.is_empty() and q.size() == 1 and q.peek() == "X1"      # hàng phải có 1 phần tử và xem đầu không lấy ra
    assert q.head is q.tail and q.to_list() == ["X1"]                   # một phần tử thì head và tail cùng trỏ một node

    assert q.dequeue() == "X1"                                          # lấy phần tử duy nhất ra khỏi hàng đợi
    assert q.is_empty() and q.size() == 0 and q.head is None and q.tail is None  # lấy hết phải đưa cả head và tail về None
    q.enqueue("X2")                                                     # thêm lại phần tử mới sau khi hàng đã từng rỗng
    assert q.size() == 1 and q.peek() == "X2" and q.dequeue() == "X2"   # kiểm tra nối lại đúng và lấy ra bình thường


def test_queue_roi_hang_cac_vi_tri():
    q_rong = LinkedQueue()                                              # tạo hàng đợi rỗng
    assert q_rong.roi_hang("A") is False and q_rong.size() == 0         # rời hàng trên hàng rỗng phải trả False

    q1 = LinkedQueue()                                                  # tạo hàng đợi mới chỉ có 1 phần tử
    q1.enqueue("A")                                                     # thêm phần tử duy nhất A
    assert q1.roi_hang("A") is True                                     # xóa phần tử duy nhất phải trả True
    assert q1.is_empty() and q1.size() == 0 and q1.head is None and q1.tail is None  # sau khi xóa hết head và tail đều là None
    q1.enqueue("B")                                                     # thêm lại B vào hàng vừa xóa rỗng
    assert q1.to_list() == ["B"] and q1.dequeue() == "B"                # kiểm tra B nối đúng và lấy ra được

    q = LinkedQueue()                                                   # tạo hàng đợi nhiều phần tử
    for x in ["A", "B", "C", "D"]:                                      # thêm lần lượt 4 phần tử A, B, C, D
        q.enqueue(x)                                                    # đưa từng phần tử vào cuối hàng
    assert q.roi_hang("Z") is False and q.size() == 4                   # xóa giá trị không có trả False và giữ nguyên size
    assert q.roi_hang("A") is True and q.to_list() == ["B", "C", "D"] and q.size() == 3  # xóa trúng phần tử đầu (head)
    assert q.roi_hang("C") is True and q.to_list() == ["B", "D"] and q.size() == 2       # xóa trúng phần tử giữa
    assert q.roi_hang("D") is True and q.to_list() == ["B"] and q.tail.value == "B" and q.size() == 1  # xóa trúng cuối phải lùi tail
    q.enqueue("E")                                                      # thêm E sau khi đã xóa tail cũ
    assert q.to_list() == ["B", "E"] and q.dequeue() == "B" and q.dequeue() == "E"  # kiểm tra tail mới nối đúng tới E


def test_queue_roi_hang_trung_lap():
    q = LinkedQueue()                                                   # tạo hàng đợi có giá trị lặp
    for x in ["A", "B", "A"]:                                           # thêm A, B rồi lại A
        q.enqueue(x)                                                    # đưa từng phần tử vào cuối hàng
    assert q.roi_hang("A") is True                                      # gọi roi_hang với giá trị A
    assert q.to_list() == ["B", "A"] and q.size() == 2 and q.tail.value == "A"  # chỉ xóa node A đầu tiên, giữ node A ở cuối


def test_stack_rong_mot_phan_tu_va_clear():
    s = LinkedStack()                                                   # tạo ngăn xếp rỗng mới
    assert s.is_empty() and s.size() == 0                               # kiểm tra trạng thái rỗng ban đầu
    kiem_tra_loi(IndexError, "ngăn xếp rỗng", s.pop)                    # pop khi rỗng phải báo IndexError
    kiem_tra_loi(IndexError, "ngăn xếp rỗng", s.peek)                   # peek khi rỗng phải báo IndexError

    s.push(10)                                                          # đẩy 1 phần tử vào đỉnh
    assert not s.is_empty() and s.size() == 1 and s.peek() == 10        # kiểm tra size và đỉnh ngăn xếp
    assert s.pop() == 10 and s.is_empty() and s.size() == 0             # pop xong ngăn xếp phải rỗng trở lại

    for x in [1, 2, 3]:                                                 # đẩy liên tiếp 1, 2, 3 lên ngăn xếp
        s.push(x)                                                       # đưa từng số lên đỉnh
    assert s.size() == 3 and s.peek() == 3                              # số đẩy sau cùng là 3 phải nằm ở đỉnh
    s.clear()                                                           # xóa sạch toàn bộ ngăn xếp
    assert s.is_empty() and s.size() == 0 and s.head is None            # sau clear phải rỗng hoàn toàn
    kiem_tra_loi(IndexError, "ngăn xếp rỗng", s.pop)                    # pop sau clear vẫn báo lỗi rỗng
    s.push(99)                                                          # đẩy phần tử mới sau khi clear
    assert s.size() == 1 and s.pop() == 99                              # kiểm tra hoạt động bình thường trở lại


def test_lich_sac_rong_va_trung_lap():
    lich = LichSac()                                                    # tạo lịch sạc mới
    assert lich.hoan_tac() is None                                      # hoàn tác khi chưa làm gì phải trả None
    assert lich.lam_lai() is None                                       # làm lại khi chưa hoàn tác phải trả None
    assert lich.huy_lich("51K-111.11") is False                         # hủy xe không có phải trả False

    lich.dat_lich("51K-111.11")                                         # đặt lịch xe thứ nhất
    lich.dat_lich("51K-222.22")                                         # đặt lịch xe thứ hai
    assert lich.hoan_tac() == "51K-222.22"                              # hoàn tác đặt xe thứ hai (đẩy sang _lam_lai)
    kiem_tra_loi(ValueError, "Xe đã có lịch sạc", lambda: lich.dat_lich("51K-111.11"))  # đặt trùng báo lỗi và không xóa _lam_lai
    assert lich.lam_lai() == "51K-222.22" and lich.ds_lich == ["51K-111.11", "51K-222.22"]  # vẫn làm lại được xe thứ hai

    assert lich.hoan_tac() == "51K-222.22"                              # hoàn tác lại lần nữa để _lam_lai có phần tử
    assert lich.huy_lich("51K-999.99") is False                         # hủy xe không tồn tại thất bại không được xóa _lam_lai
    assert lich.lam_lai() == "51K-222.22"                               # vẫn làm lại được thao tác trước đó


def test_lich_sac_hoan_tac_lam_lai_nhieu_buoc_va_xoa_lam_lai():
    lich = LichSac()                                                    # tạo lịch sạc mới
    lich.dat_lich("51K-111.11")                                         # thêm xe 1
    lich.dat_lich("51K-222.22")                                         # thêm xe 2
    lich.dat_lich("51K-333.33")                                         # thêm xe 3
    assert lich.huy_lich("51K-222.22") is True                          # hủy xe ở vị trí giữa
    assert lich.huy_lich("51K-333.33") is True                          # hủy xe ở vị trí cuối
    assert lich.ds_lich == ["51K-111.11"]                               # chỉ còn lại xe 1

    assert lich.hoan_tac() == "51K-333.33" and lich.ds_lich == ["51K-111.11", "51K-333.33"]  # hoàn tác hủy xe 3
    assert lich.hoan_tac() == "51K-222.22" and lich.ds_lich == ["51K-111.11", "51K-222.22", "51K-333.33"]  # hoàn tác hủy xe 2 về đúng giữa
    assert lich.lam_lai() == "51K-222.22" and lich.ds_lich == ["51K-111.11", "51K-333.33"]  # làm lại hủy xe 2
    assert lich.lam_lai() == "51K-333.33" and lich.ds_lich == ["51K-111.11"]  # làm lại hủy xe 3
    assert lich.lam_lai() is None                                       # hết thao tác làm lại phải trả None

    lich.dat_lich("51K-222.22")                                         # đặt lại xe đã hủy trước đó thành công
    assert lich.hoan_tac() == "51K-222.22"                              # hoàn tác để đưa vào _lam_lai
    lich.dat_lich("51K-444.44")                                         # đặt xe mới thành công sau hoàn tác
    assert lich.lam_lai() is None                                       # thao tác mới thành công phải xóa sạch _lam_lai

    assert lich.hoan_tac() == "51K-444.44"                              # hoàn tác đặt xe 4 để nạp lại _lam_lai
    assert lich.huy_lich("51K-111.11") is True                          # hủy thành công sau hoàn tác cũng phải xóa _lam_lai
    assert lich.lam_lai() is None and lich.ds_lich == []                # không còn gì để làm lại và lịch trống
