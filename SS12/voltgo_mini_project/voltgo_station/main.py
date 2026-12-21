"""Phần 2 (AI-1): chương trình menu VoltGo. Chạy: python main.py"""
from tram_sac import TramSac, chuan_hoa_bien_so
from lich_sac import LichSac
from tien_sac import tien_sac, dinh_dang_tien
from do_hieu_nang import do_goi_het

MENU = """===== VOLTGO - QUẢN LÝ TRẠM SẠC =====
1. Xe đến trạm
2. Gọi xe vào trụ sạc
3. Xe rời hàng chờ
4. Xem hàng chờ
5. Đặt lịch sạc
6. Huỷ lịch sạc
7. Hoàn tác lịch
8. Làm lại lịch
9. Tính tiền sạc
10. Đo hiệu năng hàng đợi
0. Thoát"""


def noi(ds):
    """Nối list biển số thành chuỗi, rỗng thì "trống"."""
    return ", ".join(ds) if ds else "trống"


def main():
    """Vòng lặp menu: in MENU một lần, sau đó mỗi lượt hỏi "Chọn chức năng (0-10): ",
    làm chức năng tương ứng, in một dòng trống. Thông báo đúng từng chữ như mục 3.2 của tài liệu SRS.
    Không dừng vì lỗi ở bất kỳ thao tác nào."""
    tram = TramSac()                                                    # khởi tạo trạm sạc quản lý 2 hàng chờ
    lich = LichSac()                                                    # khởi tạo sổ lịch sạc có Hoàn tác/Làm lại
    print(MENU)                                                         # in menu chính đúng 1 lần khi mở chương trình
    while True:                                                         # lặp menu cho tới khi người dùng chọn 0
        choice = input("Chọn chức năng (0-10): ").strip()               # đọc lựa chọn chức năng từ bàn phím
        if choice == "1":                                               # chức năng 1: xe đến trạm
            bien_so_text = input("Biển số: ")                           # nhập biển số xe
            pin_text = input("Phần trăm pin: ")                         # nhập phần trăm pin
            try:                                                        # thử xếp xe vào hàng chờ
                loai, bien_so = tram.xe_den(bien_so_text, pin_text)     # chuẩn hóa, kiểm tra và xếp hàng
                if loai == "uu_tien":                                   # nếu pin < 20% được vào hàng ưu tiên
                    print(f"Đã xếp {bien_so} vào hàng ưu tiên.")        # thông báo đã xếp vào hàng ưu tiên
                else:                                                   # ngược lại pin >= 20% vào hàng thường
                    print(f"Đã xếp {bien_so} vào hàng thường.")         # thông báo đã xếp vào hàng thường
            except ValueError as error:                                 # bắt lỗi biển số sai, pin sai hoặc trùng xe
                print(f"Lỗi: {error}")                                  # in thông báo lỗi theo đúng định dạng đề
        elif choice == "2":                                             # chức năng 2: gọi xe vào trụ sạc
            bien_so = tram.goi_xe()                                     # gọi xe tiếp theo theo quy tắc ưu tiên/thường
            if bien_so is None:                                         # nếu cả hai hàng đều không có xe
                print("Không có xe đang chờ.")                          # thông báo không có xe
            else:                                                       # nếu gọi được xe
                print(f"Mời xe {bien_so} vào trụ sạc.")                 # mời xe vào trụ sạc
        elif choice == "3":                                             # chức năng 3: xe rời hàng chờ
            bien_so_text = input("Biển số: ")                           # nhập biển số xe muốn rời hàng
            try:                                                        # thử kiểm tra định dạng và xóa khỏi hàng
                if tram.roi_hang(bien_so_text):                         # tìm thấy và xóa xe thành công
                    print(f"Xe {chuan_hoa_bien_so(bien_so_text)} đã rời hàng chờ.")  # thông báo xe đã rời hàng
                else:                                                   # không thấy xe trong cả hai hàng
                    print("Lỗi: Không tìm thấy xe trong hàng chờ")      # báo lỗi không tìm thấy xe
            except ValueError as error:                                 # bắt lỗi biển số sai định dạng
                print(f"Lỗi: {error}")                                  # in thông báo lỗi
        elif choice == "4":                                             # chức năng 4: xem hàng chờ
            uu_tien = tram.hang_uu_tien.to_list()                       # lấy danh sách biển số đang chờ ưu tiên
            thuong = tram.hang_thuong.to_list()                         # lấy danh sách biển số đang chờ thường
            gan_day = list(tram.gan_day)                                # lấy tối đa 5 xe vừa gọi (cũ trước, mới sau)
            print(f"Ưu tiên ({len(uu_tien)}): {noi(uu_tien)}")          # in hàng ưu tiên kèm số lượng
            print(f"Thường ({len(thuong)}): {noi(thuong)}")             # in hàng thường kèm số lượng
            print(f"Vừa gọi: {noi(gan_day)}")                           # in danh sách các xe vừa được gọi
        elif choice == "5":                                             # chức năng 5: đặt lịch sạc
            bien_so_text = input("Biển số: ")                           # nhập biển số cần đặt lịch
            try:                                                        # thử chuẩn hóa và đặt lịch
                bien_so = chuan_hoa_bien_so(bien_so_text)               # chuẩn hóa và kiểm tra dạng biển số
                lich.dat_lich(bien_so)                                  # đặt lịch vào cuối danh sách
                print(f"Đã đặt lịch cho {bien_so}.")                    # thông báo đặt lịch thành công
                print(f"Lịch sạc: {noi(lich.ds_lich)}")                 # in lịch sạc hiện tại (chỉ khi không lỗi)
            except ValueError as error:                                 # bắt lỗi biển số sai hoặc xe đã có lịch
                print(f"Lỗi: {error}")                                  # in lỗi và không in dòng Lịch sạc
        elif choice == "6":                                             # chức năng 6: hủy lịch sạc
            bien_so_text = input("Biển số: ")                           # nhập biển số cần hủy lịch
            try:                                                        # thử chuẩn hóa và hủy lịch
                bien_so = chuan_hoa_bien_so(bien_so_text)               # kiểm tra dạng biển số trước
                if lich.huy_lich(bien_so):                              # nếu có lịch và hủy thành công
                    print(f"Đã huỷ lịch của {bien_so}.")                # thông báo đã hủy lịch
                else:                                                   # nếu xe chưa có trong lịch sạc
                    print("Lỗi: Không có lịch của xe này")              # báo lỗi không có lịch
                print(f"Lịch sạc: {noi(lich.ds_lich)}")                 # in lại lịch sạc sau khi xử lý
            except ValueError as error:                                 # bắt lỗi biển số không hợp lệ
                print(f"Lỗi: {error}")                                  # in lỗi và không in dòng Lịch sạc
        elif choice == "7":                                             # chức năng 7: hoàn tác lịch
            bien_so = lich.hoan_tac()                                   # thực hiện hoàn tác thao tác gần nhất
            if bien_so is None:                                         # nếu lịch sử trống
                print("Không có thao tác để hoàn tác.")                 # thông báo không có gì để hoàn tác
            else:                                                       # nếu hoàn tác thành công
                print(f"Đã hoàn tác thao tác của {bien_so}.")           # thông báo biển số vừa hoàn tác
            print(f"Lịch sạc: {noi(lich.ds_lich)}")                     # luôn in lịch sạc hiện tại
        elif choice == "8":                                             # chức năng 8: làm lại lịch
            bien_so = lich.lam_lai()                                    # thực hiện làm lại thao tác vừa hoàn tác
            if bien_so is None:                                         # nếu ngăn xếp làm lại trống
                print("Không có thao tác để làm lại.")                  # thông báo không có gì để làm lại
            else:                                                       # nếu làm lại thành công
                print(f"Đã làm lại thao tác của {bien_so}.")            # thông báo biển số vừa làm lại
            print(f"Lịch sạc: {noi(lich.ds_lich)}")                     # luôn in lịch sạc hiện tại
        elif choice == "9":                                             # chức năng 9: tính tiền sạc
            kwh_text = input("Số kWh: ").strip()                        # nhập số kWh và bỏ khoảng trắng hai đầu
            if not (kwh_text.isascii() and kwh_text.isdigit()) or not (1 <= int(kwh_text) <= 200):  # kiểm tra số nguyên 1..200
                print("Lỗi: Số kWh phải là số nguyên từ 1 đến 200")     # báo lỗi khi nhập chữ, âm, 0 hoặc > 200
            else:                                                       # dữ liệu hợp lệ
                kwh = int(kwh_text)                                     # chuyển số kWh sang số nguyên
                print(f"Tiền sạc {kwh} kWh: {dinh_dang_tien(tien_sac(kwh))}")  # tính bằng đệ quy và in tiền định dạng
        elif choice == "10":                                            # chức năng 10: đo hiệu năng hàng đợi
            print("n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)")  # in tiêu đề bảng 4 cột
            for n, ms_list, ms_linked, ms_deque in do_goi_het((20000, 40000, 80000)):  # chạy đo với 3 mức n
                print(f"{n} | {ms_list} | {ms_linked} | {ms_deque}")     # in kết quả từng mức n theo đúng mẫu
        elif choice == "0":                                             # chức năng 0: thoát chương trình
            print("Tạm biệt!")                                          # in lời chào tạm biệt
            break                                                       # thoát khỏi vòng lặp while True
        else:                                                           # mọi lựa chọn khác ngoài 0..10
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 0 đến 10.")  # báo lựa chọn không hợp lệ
        print()                                                         # in một dòng trống sau mỗi lượt theo SRS


if __name__ == "__main__":
    main()
