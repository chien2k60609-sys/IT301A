"""Phần 2 (AI-1): điều phối hai hàng chờ (ưu tiên, thường) của một trạm sạc."""
from collections import deque
from ctdl import LinkedQueue

NGUONG_UU_TIEN = 20             # pin dưới mức này (%) vào hàng ưu tiên
TOI_DA_UU_TIEN_LIEN_TIEP = 3    # sau 3 xe ưu tiên liên tiếp phải gọi 1 xe thường (nếu có)
SO_XE_GAN_DAY = 5


def chuan_hoa_bien_so(text):
    """Có sẵn. Bỏ khoảng trắng hai đầu, viết hoa. Hợp lệ khi có dạng 2 chữ số, 1 chữ cái, dấu -,
    3 chữ số, dấu ., 2 chữ số (ví dụ 51K-123.45). Sai báo ValueError("Biển số không hợp lệ")."""
    bs = text.strip().upper()
    ok = (len(bs) == 10 and bs[:2].isdigit() and bs[2].isalpha() and bs[2].isascii() and bs[3] == "-"
          and bs[4:7].isdigit() and bs[7] == "." and bs[8:].isdigit())
    if not ok:
        raise ValueError("Biển số không hợp lệ")
    return bs


class TramSac:
    def __init__(self):
        self.hang_uu_tien = LinkedQueue()
        self.hang_thuong = LinkedQueue()
        self._lien_tiep = 0                          # số xe ưu tiên vừa gọi liên tiếp
        self.gan_day = deque(maxlen=SO_XE_GAN_DAY)   # các xe vừa gọi, mới nhất ở cuối

    def _co_xe(self, hang, bien_so):
        """Kiểm tra bien_so có trong hàng liên kết hang hay không."""
        current = hang.head                 # bắt đầu kiểm tra từ node đầu hàng
        while current is not None:          # duyệt qua từng node trong hàng
            if current.value == bien_so:    # nếu biển số tại node trùng với biển số cần tìm
                return True                 # báo đã có trong hàng
            current = current.next          # chuyển sang node tiếp theo
        return False                        # duyệt hết hàng không gặp nên trả False

    def xe_den(self, bien_so_text, pin_text):
        """Xếp xe vào hàng. Biển số chuẩn hoá bằng chuan_hoa_bien_so. Pin là số nguyên 0-100
        (sai báo ValueError("Pin phải là số nguyên từ 0 đến 100")). Xe đã có trong một trong hai hàng
        báo ValueError("Xe đã có trong hàng chờ"). Pin < NGUONG_UU_TIEN vào hàng ưu tiên.
        Trả về ("uu_tien" hoặc "thuong", biển số đã chuẩn hoá)."""
        bien_so = chuan_hoa_bien_so(bien_so_text)                                       # chuẩn hóa và kiểm tra định dạng biển số
        pin_str = str(pin_text).strip()                                                 # xóa khoảng trắng hai đầu chuỗi phần trăm pin
        if not (pin_str.isascii() and pin_str.isdigit()):                               # kiểm tra chuỗi pin có phải các chữ số nguyên không âm
            raise ValueError("Pin phải là số nguyên từ 0 đến 100")                      # không phải số nguyên thì báo lỗi
        pin = int(pin_str)                                                              # chuyển chuỗi pin sang số nguyên
        if pin < 0 or pin > 100:                                                        # kiểm tra phần trăm pin nằm ngoài 0..100
            raise ValueError("Pin phải là số nguyên từ 0 đến 100")                      # báo lỗi ngoài khoảng
        if self._co_xe(self.hang_uu_tien, bien_so) or self._co_xe(self.hang_thuong, bien_so):  # kiểm tra trùng ở cả hai hàng chờ
            raise ValueError("Xe đã có trong hàng chờ")                                 # xe đang chờ thì không xếp thêm
        if pin < NGUONG_UU_TIEN:                                                        # pin dưới 20% vào hàng ưu tiên
            self.hang_uu_tien.enqueue(bien_so)                                          # đưa xe vào cuối hàng ưu tiên
            return "uu_tien", bien_so                                                   # trả về loại hàng ưu tiên và biển số
        self.hang_thuong.enqueue(bien_so)                                               # pin từ 20% trở lên đưa vào cuối hàng thường
        return "thuong", bien_so                                                        # trả về loại hàng thường và biển số

    def goi_xe(self):
        """Gọi xe tiếp theo vào trụ sạc, trả về biển số; hai hàng đều rỗng trả None.
        Hàng ưu tiên trước, trừ khi đã gọi TOI_DA_UU_TIEN_LIEN_TIEP xe ưu tiên liên tiếp và hàng thường có xe.
        Gọi một xe thường thì đếm liên tiếp về 0. Xe được gọi thêm vào gan_day."""
        if self.hang_uu_tien.is_empty() and self.hang_thuong.is_empty():                # nếu cả hai hàng đều trống
            return None                                                                 # không có xe để gọi
        if self._lien_tiep >= TOI_DA_UU_TIEN_LIEN_TIEP and not self.hang_thuong.is_empty():  # đã gọi đủ 3 xe ưu tiên liên tiếp và hàng thường còn xe
            bien_so = self.hang_thuong.dequeue()                                        # gọi 1 xe ở đầu hàng thường để tránh xe thường chờ mãi
            self._lien_tiep = 0                                                         # đặt lại biến đếm xe ưu tiên liên tiếp về 0
        elif not self.hang_uu_tien.is_empty():                                          # còn xe ở hàng ưu tiên thì ưu tiên gọi trước
            bien_so = self.hang_uu_tien.dequeue()                                       # lấy xe đầu hàng ưu tiên
            self._lien_tiep += 1                                                        # tăng số xe ưu tiên gọi liên tiếp lên 1
        else:                                                                           # hàng ưu tiên hết nên gọi xe ở hàng thường
            bien_so = self.hang_thuong.dequeue()                                        # lấy xe đầu hàng thường
            self._lien_tiep = 0                                                         # đặt lại biến đếm về 0
        self.gan_day.append(bien_so)                                                    # lưu xe vừa gọi vào cuối deque gan_day (tối đa 5 xe)
        return bien_so                                                                  # trả về biển số xe được gọi

    def roi_hang(self, bien_so_text):
        """Xe rời hàng chờ (tìm ở hàng ưu tiên trước, rồi hàng thường). Trả True/False.
        Biển số sai định dạng báo ValueError("Biển số không hợp lệ")."""
        bien_so = chuan_hoa_bien_so(bien_so_text)                                       # chuẩn hóa biển số (sai định dạng tự báo ValueError)
        if self.hang_uu_tien.roi_hang(bien_so):                                         # thử xóa ở hàng ưu tiên trước
            return True                                                                 # thấy và xóa thành công thì trả True
        return self.hang_thuong.roi_hang(bien_so)                                       # không có ở ưu tiên thì tìm xóa tiếp ở hàng thường

    def so_xe_cho(self):
        """Trả về (số xe hàng ưu tiên, số xe hàng thường)."""
        return self.hang_uu_tien.size(), self.hang_thuong.size()                        # trả về bộ số lượng của cả hai hàng
