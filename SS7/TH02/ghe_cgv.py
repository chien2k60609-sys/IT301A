"""Nghiệp vụ sơ đồ ghế một phòng chiếu CGV Vincom Bà Triệu.

Phòng chiếu là list các hàng; mỗi hàng là list các ô "." (trống) hoặc "X" (đã đặt). Hàng đặt tên A, B, C...; ghế đánh số từ 1.
"""

BOOKED = ["A3", "A4", "C5", "C6", "C7", "E1"]


def make_hall(rows, cols):
    """Phòng chiếu rows hàng, cols ghế mỗi hàng, mọi ghế trống; mỗi hàng là một list riêng.
    rows từ 1 đến 26, cols từ 1 đến 30, sai báo ValueError("Kích thước phòng không hợp lệ")."""
    valid_types = (
        isinstance(rows, int) and not isinstance(rows, bool)
        and isinstance(cols, int) and not isinstance(cols, bool)
    )
    if not valid_types or not (1 <= rows <= 26 and 1 <= cols <= 30):
        raise ValueError("Kích thước phòng không hợp lệ")
    return [["." for _ in range(cols)] for _ in range(rows)]


def make_sample_hall():
    """Có sẵn. Phòng 5 hàng x 10 ghế với các ghế trong BOOKED đã đặt."""
    hall = make_hall(5, 10)
    for seat in BOOKED:
        book(hall, seat)
    return hall


def render(hall):
    """Có sẵn. Chuỗi nhiều dòng vẽ sơ đồ, ví dụ "A  . . X X . . . . . .", dòng cuối là màn hình."""
    lines = [f"{chr(65 + r)}  " + " ".join(row) for r, row in enumerate(hall)]
    return "\n".join(lines + ["   " + "MÀN HÌNH".center(2 * len(hall[0]) - 1, "=")])


def parse_seat(hall, text):
    """Đổi "C5" (chữ thường được) thành bộ (chỉ số hàng, chỉ số ghế) tính từ 0. Sai dạng (một chữ cái rồi số nguyên)
    báo ValueError("Ghế không hợp lệ"); hàng hoặc số ghế ngoài phòng báo ValueError("Ghế ngoài phòng chiếu")."""
    cleaned = text.strip().upper()
    if len(cleaned) < 2 or not ("A" <= cleaned[0] <= "Z") or not (cleaned[1:].isascii() and cleaned[1:].isdigit()):
        raise ValueError("Ghế không hợp lệ")
    row = ord(cleaned[0]) - ord("A")
    col = int(cleaned[1:]) - 1
    if not (0 <= row < len(hall) and 0 <= col < len(hall[0])):
        raise ValueError("Ghế ngoài phòng chiếu")
    return row, col


def book(hall, text):
    """Đặt ghế; ghế đã đặt báo ValueError("Ghế <GHẾ> đã có người đặt"). Trả về tên ghế chuẩn ("C5")."""
    row, col = parse_seat(hall, text)
    seat_name = f"{chr(65 + row)}{col + 1}"
    if hall[row][col] == "X":
        raise ValueError(f"Ghế {seat_name} đã có người đặt")
    hall[row][col] = "X"
    return seat_name


def cancel(hall, text):
    """Hủy đặt ghế; ghế đang trống báo ValueError("Ghế <GHẾ> chưa được đặt"). Trả về tên ghế chuẩn."""
    row, col = parse_seat(hall, text)
    seat_name = f"{chr(65 + row)}{col + 1}"
    if hall[row][col] == ".":
        raise ValueError(f"Ghế {seat_name} chưa được đặt")
    hall[row][col] = "."
    return seat_name


def free_count(hall):
    """(số ghế trống, tổng số ghế)."""
    free = 0
    total = 0
    for row in hall:
        for seat in row:
            total += 1
            if seat == ".":
                free += 1
    return free, total


def find_block(hall, k):
    """Tên ghế đầu và ghế cuối của k ghế trống liền nhau đầu tiên (xét hàng A trước, trong hàng từ trái sang phải),
    ví dụ ("A5", "A7"); không có trả None. Mỗi hàng duyệt một lượt."""
    if k <= 0:
        return None
    for r, row in enumerate(hall):
        streak = 0
        # Duyệt mỗi hàng đúng 1 lượt, đếm số ghế trống liền kề
        for c, seat in enumerate(row):
            if seat == ".":
                streak += 1
                if streak == k:
                    start_col = c - k + 1
                    row_letter = chr(65 + r)
                    return f"{row_letter}{start_col + 1}", f"{row_letter}{c + 1}"
            else:
                streak = 0
    return None
