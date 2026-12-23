"""Hàng chờ pha chế của The Coffee House: xếp theo giờ đặt, phục vụ đơn sớm nhất, đo hai cách xếp."""
import random
import sys
import timeit


def make_orders():
    """Có sẵn. Dữ liệu mẫu: list đơn (mã, giờ đặt HH:MM, món) theo thứ tự máy nhận đơn."""
    return [("CH101", "08:05", "Cà phê sữa đá"), ("CH102", "08:07", "Trà đào"), ("CH104", "08:06", "Bạc xỉu"),
            ("CH103", "08:07", "Latte"), ("CH105", "08:10", "Cold brew")]


def check_time(text):
    """Giờ HH:MM từ 07:00 đến 22:00; trả chuỗi đã bỏ khoảng trắng."""
    raw = text.strip()
    if len(raw) != 5 or raw[2] != ":":
        raise ValueError("Giờ đặt phải có dạng HH:MM từ 07:00 đến 22:00")
    hour_str, minute_str = raw[:2], raw[3:]
    if not hour_str.isdigit() or not minute_str.isdigit():
        raise ValueError("Giờ đặt phải có dạng HH:MM từ 07:00 đến 22:00")
    hour, minute = int(hour_str), int(minute_str)
    if hour < 7 or hour > 22 or minute < 0 or minute > 59:
        raise ValueError("Giờ đặt phải có dạng HH:MM từ 07:00 đến 22:00")
    if hour == 22 and minute > 0:
        raise ValueError("Giờ đặt phải có dạng HH:MM từ 07:00 đến 22:00")
    return raw


def add_order(orders, code, time_text, drink):
    """Nhận đơn mới vào cuối; mã CH + 3 chữ số, không trùng; trả mã."""
    clean_code = code.strip().upper()
    if len(clean_code) != 5 or not clean_code.startswith("CH") or not clean_code[2:].isdigit():
        raise ValueError("Mã đơn phải có dạng CH và 3 chữ số")
    for existing in orders:
        if existing[0].strip().upper() == clean_code:
            raise ValueError(f"Mã đơn đã có: {clean_code}")
    clean_time = check_time(time_text)
    clean_drink = drink.strip()
    if not clean_drink:
        raise ValueError("Tên món không được để trống")
    orders.append((clean_code, clean_time, clean_drink))
    return clean_code


def _order_key(order):
    """Khóa so sánh đơn: (giờ đặt HH:MM tăng dần, mã đơn tăng dần)."""
    return (order[1], order[0])


def insertion_view(orders):
    """List MỚI theo giờ đặt tăng dần, cùng giờ theo mã; Insertion sort; không sửa orders."""
    result = list(orders)
    for i in range(1, len(result)):
        current = result[i]
        current_key = _order_key(current)
        j = i - 1
        while j >= 0 and _order_key(result[j]) > current_key:
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = current
    return result


def selection_view(orders):
    """Cùng kết quả với insertion_view nhưng bằng Selection sort (để đo so sánh)."""
    result = list(orders)
    n = len(result)
    for i in range(n - 1):
        min_idx = i
        min_key = _order_key(result[i])
        for j in range(i + 1, n):
            cur_key = _order_key(result[j])
            if cur_key < min_key:
                min_idx = j
                min_key = cur_key
        if min_idx != i:
            result[i], result[min_idx] = result[min_idx], result[i]
    return result


def serve(orders):
    """Lấy ra đơn sớm nhất (theo insertion_view) khỏi hàng chờ; trả đơn đó."""
    if not orders:
        raise ValueError("Không có đơn chờ")
    earliest = insertion_view(orders)[0]
    orders.remove(earliest)
    return earliest


def bench(size):
    """(size, ms Insertion, ms Selection, số byte của list chép) trên hàng chờ gần xếp xong: đã xếp rồi chen 5 đơn muộn ở đầu."""
    rng = random.Random(42)
    base = []
    start_minutes = 7 * 60
    for idx in range(size):
        total_min = start_minutes + (idx * 900) // max(1, size)
        time_str = f"{total_min // 60:02d}:{total_min % 60:02d}"
        base.append((f"CH{idx:04d}", time_str, "Cà phê sữa đá"))

    # Chen 5 đơn muộn ở đầu để tạo danh sách gần xếp xong
    late_count = min(5, size)
    for k in range(late_count):
        swap_idx = rng.randint(size // 2, size - 1)
        base[k], base[swap_idx] = base[swap_idx], base[k]

    copied = list(base)
    mem_bytes = sys.getsizeof(copied)

    ins_ms = timeit.timeit(lambda: insertion_view(base), number=1) * 1000
    sel_ms = timeit.timeit(lambda: selection_view(base), number=1) * 1000

    return (size, ins_ms, sel_ms, mem_bytes)
