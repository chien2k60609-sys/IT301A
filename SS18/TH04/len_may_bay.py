
"""Thứ tự lên máy bay của Vietjet Air: theo nhóm ưu tiên, rồi hàng ghế từ cuối máy bay lên."""

GROUPS = ["Hỗ trợ đặc biệt", "SkyBoss", "Thường"]


def parse_seat(text):
    """Ghế dạng <hàng 1-40><chữ A-F>, ví dụ 31F; trả (hàng, chữ); sai thì ValueError."""
    raw = text.strip().upper()
    if len(raw) < 2:
        raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")
    row_str = raw[:-1]
    letter = raw[-1]
    if not row_str.isdigit() or letter not in ("A", "B", "C", "D", "E", "F"):
        raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")
    row = int(row_str)
    if row < 1 or row > 40:
        raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")
    return row, letter


def group_rank(name):
    """Hạng của nhóm (0, 1, 2), không phân biệt hoa thường; sai thì ValueError."""
    target = name.strip().lower()
    for rank, group_name in enumerate(GROUPS):
        if group_name.lower() == target:
            return rank
    raise ValueError("Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường")


def make_passengers():
    """Có sẵn. Dữ liệu mẫu: list hành khách [mã vé, nhóm, ghế] theo thứ tự check-in."""
    return [["VJ1001", "Thường", "12C"], ["VJ1002", "SkyBoss", "2A"], ["VJ1003", "Thường", "31F"],
            ["VJ1004", "Hỗ trợ đặc biệt", "18B"], ["VJ1005", "Thường", "31A"], ["VJ1006", "SkyBoss", "1C"]]


def check_in(passengers, ticket, group, seat):
    """Thêm hành khách; trả mã vé đã viết hoa."""
    clean_ticket = ticket.strip().upper()
    if len(clean_ticket) != 6 or not clean_ticket.startswith("VJ") or not clean_ticket[2:].isdigit():
        raise ValueError("Mã vé phải có dạng VJ và 4 chữ số")

    for existing in passengers:
        if existing[0].strip().upper() == clean_ticket:
            raise ValueError(f"Hành khách đã check-in: {clean_ticket}")

    rank = group_rank(group)
    canonical_group = GROUPS[rank]

    row, letter = parse_seat(seat)
    canonical_seat = f"{row}{letter}"

    for existing in passengers:
        if existing[2].strip().upper() == canonical_seat:
            raise ValueError(f"Ghế {canonical_seat} đã có người")

    passengers.append([clean_ticket, canonical_group, canonical_seat])
    return clean_ticket


def _sort_key(passenger):
    """Khóa so sánh: (hạng nhóm tăng, hàng ghế giảm, chữ ghế tăng)."""
    rank = group_rank(passenger[1])
    row, letter = parse_seat(passenger[2])
    return (rank, -row, letter)


def boarding_order(passengers):
    """List MỚI theo thứ tự lên máy bay; Insertion sort, không sửa passengers."""
    result = [p[:] for p in passengers]
    for i in range(1, len(result)):
        current = result[i]
        current_key = _sort_key(current)
        j = i - 1
        while j >= 0 and _sort_key(result[j]) > current_key:
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = current
    return result


def board(passengers, k_text):
    """Mời k khách đầu theo thứ tự lên máy bay (k từ 1 đến số khách đang chờ); xóa họ khỏi danh sách; trả list mã vé."""
    n = len(passengers)
    raw = k_text.strip()
    try:
        k = int(raw)
    except ValueError:
        raise ValueError(f"Số khách phải từ 1 đến {n}")
    if k < 1 or k > n:
        raise ValueError(f"Số khách phải từ 1 đến {n}")

    ordered = boarding_order(passengers)
    invited = [p[0] for p in ordered[:k]]
    invited_set = set(invited)

    remaining = [p for p in passengers if p[0] not in invited_set]
    passengers[:] = remaining
    return invited
