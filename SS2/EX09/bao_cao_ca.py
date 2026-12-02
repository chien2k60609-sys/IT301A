"""Nghiệp vụ sổ đơn trong ca và báo cáo cuối ca của cửa hàng The Coffee House Hồ Con Rùa.

Mỗi đơn là một list: [mã đơn, tên món, số ly]. Sổ xếp theo thời gian, cũ trước mới sau.
"""
import timeit

DRINKS = ["Cà phê sữa đá", "Trà đào cam sả", "Bạc xỉu", "Trà sữa oolong", "Cold brew"]
SAMPLE_ORDERS = [
    ["TCH0001", "Bạc xỉu", 2], ["TCH0002", "Trà đào cam sả", 1], ["TCH0003", "Cà phê sữa đá", 3],
    ["TCH0004", "Bạc xỉu", 1], ["TCH0005", "Trà đào cam sả", 3], ["TCH0006", "Cold brew", 1],
]


def make_orders():
    """Có sẵn. Trả về bản sao sổ đơn mẫu."""
    return [o[:] for o in SAMPLE_ORDERS]


def make_big_orders(n):
    """Có sẵn. Sổ giả lập n đơn với 30 món khác nhau."""
    return [[f"TCH{k + 1:04d}", f"Món {(k * 7) % 30}", 1 + k % 4] for k in range(n)]


def report_slow(orders, top):
    """Có sẵn. Bản cũ đang chạy, KHÔNG sửa. Trả về bộ (tổng số ly, số món khác nhau, món bán nhiều ly nhất
    (bằng nhau lấy món xuất hiện trước trong sổ; sổ rỗng là None), số ly của món đó, list mã của top đơn gần nhất, mới nhất trước)."""
    drinks = []
    for order in orders:
        if order[1] not in drinks:
            drinks = drinks + [order[1]]
    best, best_cups = None, 0
    for drink in drinks:
        cups = 0
        for order in orders:
            if order[1] == drink:
                cups += order[2]
        if cups > best_cups:
            best, best_cups = drink, cups
    total = 0
    for order in orders:
        total += order[2]
    recent = []
    for order in orders:
        recent.insert(0, order[0])
    while len(recent) > top:
        recent.pop()
    return total, len(drinks), best, best_cups, recent


def report_fast(orders, top):
    """Cùng kết quả với report_slow cho mọi sổ và mọi top >= 0; 200.000 đơn trong 2 giây; không sửa orders.
    Không gọi report_slow; không dùng insert(0, ...), pop(0), nối list bằng + trong vòng lặp; không dùng dict, set."""
    if not orders:
        return 0, 0, None, 0, []

    total = 0
    pairs = []
    # Duyệt 1 lượt O(n) tính tổng ly và thu thập (tên món, vị trí đầu tiên, số ly)
    for idx, order in enumerate(orders):
        total += order[2]
        pairs.append((order[1], idx, order[2]))

    # Sắp xếp O(n log n) để gom cùng món lại cạnh nhau; không dùng dict/set
    pairs.sort()

    drink_count = 0
    best = None
    best_cups = 0
    best_first_pos = len(orders)

    current_drink = pairs[0][0]
    current_first_pos = pairs[0][1]
    current_cups = 0

    for drink_name, pos, cups in pairs:
        if drink_name == current_drink:
            current_cups += cups
        else:
            drink_count += 1
            if current_cups > best_cups or (current_cups == best_cups and current_cups > 0 and current_first_pos < best_first_pos):
                best = current_drink
                best_cups = current_cups
                best_first_pos = current_first_pos
            current_drink = drink_name
            current_first_pos = pos
            current_cups = cups

    drink_count += 1
    if current_cups > best_cups or (current_cups == best_cups and current_cups > 0 and current_first_pos < best_first_pos):
        best = current_drink
        best_cups = current_cups
        best_first_pos = current_first_pos

    # Lấy tối đa top mã đơn cuối theo thứ tự mới nhất trước: O(top), không chèn đầu list
    recent = []
    if top > 0:
        limit = min(top, len(orders))
        for idx in range(len(orders) - 1, len(orders) - 1 - limit, -1):
            recent.append(orders[idx][0])

    return total, drink_count, best, best_cups, recent


def next_code(orders):
    """Mã đơn tiếp theo: "TCH" + số thứ tự 4 chữ số, số thứ tự = số đơn hiện có + 1."""
    return f"TCH{len(orders) + 1:04d}"


def add_order(orders, drink_text, cups_text):
    """Ghi đơn mới vào cuối sổ, trả về đơn. drink_text là số thứ tự món trong DRINKS (1-5).
    Lỗi (sổ giữ nguyên): "Món phải là số từ 1 đến 5", "Số ly phải là số nguyên từ 1 đến 20"."""
    cleaned_drink = drink_text.strip()
    if not (cleaned_drink.isascii() and cleaned_drink.isdigit()):
        raise ValueError("Món phải là số từ 1 đến 5")
    drink_idx = int(cleaned_drink)
    if not (1 <= drink_idx <= len(DRINKS)):
        raise ValueError("Món phải là số từ 1 đến 5")

    cleaned_cups = cups_text.strip()
    if not (cleaned_cups.isascii() and cleaned_cups.isdigit()):
        raise ValueError("Số ly phải là số nguyên từ 1 đến 20")
    cups = int(cleaned_cups)
    if not (1 <= cups <= 20):
        raise ValueError("Số ly phải là số nguyên từ 1 đến 20")

    new_order = [next_code(orders), DRINKS[drink_idx - 1], cups]
    orders.append(new_order)
    return new_order


def find_order(orders, code):
    """Đơn có mã code (không phân biệt hoa thường) hoặc None."""
    target = code.strip().upper()
    for order in orders:
        if order[0].upper() == target:
            return order
    return None


def benchmark(sizes, number=1):
    """Với từng n trong sizes, trên make_big_orders(n) và top = 3: đo bằng timeit một lần report_slow và report_fast (ms).
    Trả về list bộ (n, ms bản cũ, ms bản mới)."""
    rows = []
    for n in sizes:
        sample = make_big_orders(n)
        slow_sec = timeit.timeit(lambda: report_slow(sample, 3), number=number) / number
        fast_sec = timeit.timeit(lambda: report_fast(sample, 3), number=number) / number
        rows.append((n, slow_sec * 1000, fast_sec * 1000))
    return rows
