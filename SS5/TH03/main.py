"""Chương trình menu dòng lệnh kiểm tra mã vận đơn J&T Express. Chạy: python main.py"""
from van_don import make_parcels, normalize, is_valid, check_digit, invalid_codes, receive


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== J&T EXPRESS - BƯU CỤC THỦ ĐỨC =====")
    print("1. Kiểm tra mã vận đơn")
    print("2. Nhận đơn")
    print("3. Kiểm tra lô mã của đối tác")
    print("4. Xem đơn đã nhận")
    print("5. Thoát")


def check_menu():
    """Chức năng 1, menu phụ: 1 kiểm tra một mã; 2 tính chữ số kiểm tra cho 9 chữ số đầu."""
    print("1. Kiểm tra một mã  2. Tính chữ số kiểm tra")
    sub_choice = input("Chọn: ").strip()
    match sub_choice:
        case "1":
            raw_code = input("Mã vận đơn: ")
            try:
                code = normalize(raw_code)
            except ValueError as error:
                print(f"Lỗi: {error}")
                return
            if is_valid(code):
                print(f"Mã {code} hợp lệ.")
            else:
                print(f"Mã {code} sai chữ số kiểm tra.")
        case "2":
            body = input("9 chữ số đầu: ").strip()
            if len(body) != 9 or not (body.isascii() and body.isdigit()):
                print("Lỗi: Cần đúng 9 chữ số")
                return
            digit = check_digit(body)
            print(f"Mã đầy đủ: JT{body}{digit}")
        case _:
            print("Lựa chọn không hợp lệ.")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    parcels = make_parcels()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        match choice:
            case "1":
                check_menu()
            case "2":
                code_text = input("Mã vận đơn: ")
                name = input("Người nhận: ")
                try:
                    parcel = receive(parcels, code_text, name)
                except ValueError as error:
                    print(f"Lỗi: {error}")
                else:
                    print(f"Đã nhận {parcel[0]} cho {parcel[1]}. Có {len(parcels)} đơn.")
            case "3":
                raw_batch = input("Nhập các mã (cách nhau bởi dấu phẩy): ")
                if not raw_batch.strip():
                    codes = []
                else:
                    codes = [item.strip() for item in raw_batch.split(",")]
                bad_list = invalid_codes(codes)
                valid_count = len(codes) - len(bad_list)
                print(f"Hợp lệ {valid_count}/{len(codes)} mã.")
                if bad_list:
                    print(f"Mã sai: {', '.join(bad_list)}")
            case "4":
                if not parcels:
                    print("Chưa có đơn nào.")
                else:
                    for index, parcel in enumerate(parcels, 1):
                        print(f"{index}. {parcel[0]} | {parcel[1]}")
            case "5":
                print("Đã đóng ca nhận hàng. Tạm biệt!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
