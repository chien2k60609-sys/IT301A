"""Chương trình menu dòng lệnh bán hàng Phúc Long. Chạy: python main.py"""
from ban_hang import make_menu, money, sell, shift_report, best_sellers


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== PHÚC LONG - QUẦY BÁN =====")
    print("1. Xem thực đơn")
    print("2. Bán món")
    print("3. Thống kê ca")
    print("4. Món bán chạy nhất")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    menu = make_menu()
    sales = {}

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            # In toàn bộ thực đơn
            for code in menu:
                name = menu[code][0]
                price = menu[code][1]
                print(f"{code} | {name} | {money(price)}đ")

        elif choice == "2":
            # Nhập thông tin bán món
            code_text = input("Mã món: ")
            qty_text = input("Số ly: ")
            try:
                name, total_qty = sell(menu, sales, code_text, qty_text)
                print(f"Đã bán {name}. Trong ca: {total_qty} ly")
            except ValueError as err:
                print(f"Lỗi: {err}")

        elif choice == "3":
            # In thống kê ca
            lines = shift_report(menu, sales)
            for line in lines:
                print(line)

        elif choice == "4":
            # In món bán chạy nhất
            try:
                best_list, max_qty = best_sellers(menu, sales)
                names_str = ", ".join(best_list)
                print(f"Bán chạy nhất: {names_str} ({max_qty} ly)")
            except ValueError as err:
                print(f"Lỗi: {err}")

        elif choice == "5":
            # Thoát chương trình
            print("Đã chốt ca. Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
