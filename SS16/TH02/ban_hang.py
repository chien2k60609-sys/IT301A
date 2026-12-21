"""Bán hàng và thống kê món trong ca của quầy Phúc Long."""


def make_menu():
    """Có sẵn. Mã món -> (tên món, giá đồng)."""
    return {"TS01": ("Trà sữa Phúc Long", 55000), "TD02": ("Trà đào", 50000),
            "CF03": ("Cà phê sữa", 45000), "TV04": ("Trà vải", 50000), "MT05": ("Matcha đá xay", 65000)}


def money(amount):
    """Có sẵn. Số tiền có dấu chấm ngăn cách hàng nghìn."""
    return f"{amount:,}".replace(",", ".")


def sell(menu, sales, code_text, qty_text):
    """Ghi một lần bán; trả (tên món, tổng số ly của món trong ca)."""
    # Bước 1: Bỏ khoảng trắng thừa và chuyển mã món sang chữ in hoa
    code = code_text.strip().upper()

    # Bước 2: Kiểm tra mã món có trong thực đơn (bảng băm menu) không
    if code not in menu:
        raise ValueError("Không có món " + code)

    # Bước 3: Kiểm tra số ly nhập vào có phải là số nguyên không
    qty_text = qty_text.strip()
    if not qty_text.isdigit():
        raise ValueError("Số ly phải từ 1 đến 20")

    qty = int(qty_text)
    if qty < 1 or qty > 20:
        raise ValueError("Số ly phải từ 1 đến 20")

    # Bước 4: Cộng dồn số ly vào dict sales (mẫu đếm tần suất)
    if code in sales:
        sales[code] = sales[code] + qty
    else:
        sales[code] = qty

    # Bước 5: Lấy tên món và trả về kết quả
    item_info = menu[code]
    item_name = item_info[0]
    return (item_name, sales[code])


def shift_report(menu, sales):
    """Các dòng thống kê: mỗi món đã bán (theo thứ tự thực đơn) và dòng tổng doanh thu."""
    result = []
    total_money = 0

    # Duyệt từng món theo đúng thứ tự trong thực đơn
    for code in menu:
        if code in sales:
            item_info = menu[code]
            name = item_info[0]
            price = item_info[1]
            qty = sales[code]
            revenue = qty * price
            total_money = total_money + revenue

            line = f"{name}: {qty} ly, {money(revenue)}đ"
            result.append(line)

    # Thêm dòng tổng doanh thu ở cuối cùng
    result.append(f"Tổng doanh thu: {money(total_money)}đ")
    return result


def best_sellers(menu, sales):
    """Tên các món bán nhiều ly nhất (bằng nhau thì liệt kê hết, theo thứ tự thực đơn) và số ly."""
    # Nếu ca chưa bán được món nào thì báo lỗi
    if len(sales) == 0:
        raise ValueError("Ca này chưa bán món nào")

    # Tìm số ly cao nhất
    max_qty = 0
    for code in sales:
        if sales[code] > max_qty:
            max_qty = sales[code]

    # Tìm tất cả các món có số ly bằng max_qty (theo thứ tự thực đơn)
    best_list = []
    for code in menu:
        if code in sales and sales[code] == max_qty:
            name = menu[code][0]
            best_list.append(name)

    return (best_list, max_qty)
