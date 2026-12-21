"""Phần 1 (AI-0): lịch sạc trong ngày có Hoàn tác và Làm lại."""
from ctdl import LinkedStack


class LichSac:
    def __init__(self):
        self.ds_lich = []              # biển số theo thứ tự lượt sạc
        self._lich_su = LinkedStack()  # thao tác đã làm, gần nhất ở đỉnh
        self._lam_lai = LinkedStack()  # thao tác vừa hoàn tác, chờ làm lại

    def dat_lich(self, bien_so):
        """Thêm bien_so vào cuối danh sách, ghi ("dat", bien_so).
        Đã có trong danh sách thì báo ValueError("Xe đã có lịch sạc"), không ghi gì."""
        if bien_so in self.ds_lich:                     # kiểm tra xe đã có trong lịch sạc chưa
            raise ValueError("Xe đã có lịch sạc")       # trùng thì báo lỗi và không thay đổi lịch sử
        self.ds_lich.append(bien_so)                    # thêm biển số mới vào cuối lịch sạc
        self._lich_su.push(("dat", bien_so))            # lưu thao tác đặt vào ngăn xếp lịch sử để hoàn tác
        self._lam_lai.clear()                           # có thao tác mới thành công nên xóa sạch ngăn xếp làm lại

    def huy_lich(self, bien_so):
        """Bỏ bien_so khỏi danh sách, ghi ("huy", bien_so, vi_tri), trả True. Không có thì trả False."""
        if bien_so not in self.ds_lich:                 # kiểm tra biển số có nằm trong lịch sạc không
            return False                                # không tìm thấy thì trả False, không ghi lịch sử
        vi_tri = self.ds_lich.index(bien_so)            # tìm vị trí hiện tại của biển số để hoàn tác chèn lại đúng chỗ
        self.ds_lich.pop(vi_tri)                        # xóa biển số khỏi danh sách lịch sạc
        self._lich_su.push(("huy", bien_so, vi_tri))    # lưu thao tác hủy kèm vị trí vào ngăn xếp lịch sử
        self._lam_lai.clear()                           # thao tác mới thành công làm mất các bước chờ làm lại
        return True                                     # trả về True báo hủy lịch thành công

    def hoan_tac(self):
        """Bỏ thao tác gần nhất, đưa danh sách về trước thao tác đó, đẩy thao tác vào _lam_lai, trả biển số.
        Không có thì trả None."""
        if self._lich_su.is_empty():                    # nếu chưa có thao tác nào để hoàn tác
            return None                                 # trả về None
        thao_tac = self._lich_su.pop()                  # lấy thao tác gần nhất trên đỉnh ngăn xếp lịch sử
        self._lam_lai.push(thao_tac)                    # đẩy thao tác vừa hoàn tác sang ngăn xếp làm lại
        if thao_tac[0] == "dat":                        # nếu thao tác gần nhất là đặt lịch
            self.ds_lich.pop()                          # hoàn tác bằng cách xóa phần tử mới thêm ở cuối
            return thao_tac[1]                          # trả về biển số vừa hoàn tác
        self.ds_lich.insert(thao_tac[2], thao_tac[1])   # nếu là hủy lịch thì chèn lại biển số vào đúng vị trí cũ
        return thao_tac[1]                              # trả về biển số vừa khôi phục

    def lam_lai(self):
        """Làm lại thao tác ở đỉnh _lam_lai, ghi lại vào _lich_su, trả biển số. Không có thì trả None."""
        if self._lam_lai.is_empty():                    # nếu không có thao tác nào đang chờ làm lại
            return None                                 # trả về None
        thao_tac = self._lam_lai.pop()                  # lấy thao tác trên đỉnh ngăn xếp làm lại
        self._lich_su.push(thao_tac)                    # ghi ngược thao tác đó trở lại ngăn xếp lịch sử
        if thao_tac[0] == "dat":                        # nếu là thao tác đặt lịch
            self.ds_lich.append(thao_tac[1])            # làm lại bằng cách thêm biển số vào cuối danh sách
            return thao_tac[1]                          # trả về biển số vừa làm lại
        self.ds_lich.pop(thao_tac[2])                   # nếu là thao tác hủy lịch thì xóa lại đúng tại vị trí cũ
        return thao_tac[1]                              # trả về biển số vừa hủy lại
