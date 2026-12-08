"""Chương trình menu dòng lệnh sơ đồ ghế CGV. Chạy: python main.py"""
from ghe_cgv import make_sample_hall, render, book, cancel, free_count, find_block


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== CGV VINCOM BÀ TRIỆU - PHÒNG 3 =====")
    print("1. Xem sơ đồ ghế")
    print("2. Đặt ghế")
    print("3. Hủy ghế")
    print("4. Tìm ghế ngồi cùng nhau")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    hall = make_sample_hall()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        match choice:
            case "1":
                print(render(hall))
                free, total = free_count(hall)
                print(f"Còn trống {free}/{total} ghế")
            case "2":
                seat_text = input("Ghế (ví dụ C5): ")
                try:
                    seat = book(hall, seat_text)
                except ValueError as error:
                    print(f"Lỗi: {error}")
                else:
                    print(f"Đã đặt ghế {seat}.")
            case "3":
                seat_text = input("Ghế (ví dụ C5): ")
                try:
                    seat = cancel(hall, seat_text)
                except ValueError as error:
                    print(f"Lỗi: {error}")
                else:
                    print(f"Đã hủy ghế {seat}.")
            case "4":
                raw_k = input("Số người: ").strip()
                if not (raw_k.isascii() and raw_k.isdigit()) or not (1 <= int(raw_k) <= 10):
                    print("Lỗi: Số người phải là số nguyên từ 1 đến 10")
                else:
                    block = find_block(hall, int(raw_k))
                    if block is None:
                        print("Không còn đủ ghế liền nhau.")
                    else:
                        print(f"Gợi ý: {block[0]} đến {block[1]}")
            case "5":
                print("Chúc quý khách xem phim vui vẻ!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
