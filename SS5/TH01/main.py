"""Chương trình menu dòng lệnh thẻ thành viên Highlands Coffee. Chạy: python main.py"""
from tich_diem import make_bills, money, total_points, count_big, largest, add_bill, tier


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== HIGHLANDS COFFEE - THẺ THÀNH VIÊN =====")
    print("1. Xem lịch sử và điểm")
    print("2. Thêm hóa đơn")
    print("3. Đếm hóa đơn lớn")
    print("4. Hóa đơn lớn nhất")
    print("5. Thoát")


def show_history(bills):
    """Chức năng 1: mỗi hóa đơn một dòng có số thứ tự, rồi "Điểm: <p> - Hạng: <hạng>"; rỗng in "Chưa có hóa đơn nào."."""
    if not bills:
        print("Chưa có hóa đơn nào.")
        return
    for index, bill in enumerate(bills, 1):
        print(f"{index}. {money(bill)}")
    points = total_points(bills)
    print(f"Điểm: {points} - Hạng: {tier(points)}")


def count_menu(bills):
    """Chức năng 3: hỏi ngưỡng (số nguyên dương), in "Có <k> hóa đơn từ <ngưỡng> trở lên."."""
    raw_threshold = input("Ngưỡng (đồng): ").strip()
    if not (raw_threshold.isascii() and raw_threshold.isdigit()) or int(raw_threshold) == 0:
        print("Lỗi: Ngưỡng phải là số nguyên dương")
        return
    threshold = int(raw_threshold)
    count = count_big(bills, threshold)
    print(f"Có {count} hóa đơn từ {money(threshold)} trở lên.")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    bills = make_bills()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        match choice:
            case "1":
                show_history(bills)
            case "2":
                amount_text = input("Số tiền hóa đơn (đồng): ")
                try:
                    amount = add_bill(bills, amount_text)
                except ValueError as error:
                    print(f"Lỗi: {error}")
                else:
                    points = total_points(bills)
                    print(f"Đã thêm hóa đơn {money(amount)}. Điểm mới: {points}.")
            case "3":
                count_menu(bills)
            case "4":
                biggest = largest(bills)
                if biggest is None:
                    print("Chưa có hóa đơn nào.")
                else:
                    print(f"Hóa đơn lớn nhất: {money(biggest)}")
            case "5":
                print("Cảm ơn quý khách. Hẹn gặp lại!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
