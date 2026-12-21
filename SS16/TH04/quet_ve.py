"""Quét vé vào phòng chiếu Lotte Cinema: chặn vé quét hai lần, vé lạ, thống kê khách đã vào."""


def make_show():
    """Có sẵn. Vé của suất chiếu mẫu: mã vé -> ghế, theo thứ tự bán."""
    return {"LT1001": "F07", "LT1002": "F08", "LT1003": "G01", "LT1004": "G02",
            "LT1005": "H10", "LT1006": "H11", "LT1007": "A01", "LT1008": "A02"}


def scan(tickets, scanned, code_text):
    """Quét một vé; trả ghế. scanned là set mã vé đã quét."""
    # Bước 1: Bỏ khoảng trắng thừa và đổi sang chữ in hoa
    code = code_text.strip().upper()

    # Bước 2: Kiểm tra vé có thuộc suất chiếu không (O(1) với dict)
    if code not in tickets:
        raise ValueError("Vé không thuộc suất chiếu này: " + code)

    # Bước 3: Kiểm tra vé đã được quét trước đó chưa (O(1) với set)
    if code in scanned:
        seat = tickets[code]
        raise ValueError(f"Vé {code} đã quét, ghế {seat}")

    # Bước 4: Ghi nhận vé đã quét vào set và trả về ghế
    scanned.add(code)
    return tickets[code]


def refund(tickets, scanned, code_text):
    """Hoàn vé chưa quét; trả ghế được trả lại."""
    # Bước 1: Bỏ khoảng trắng thừa và đổi sang chữ in hoa
    code = code_text.strip().upper()

    # Bước 2: Kiểm tra vé có thuộc suất chiếu không
    if code not in tickets:
        raise ValueError("Vé không thuộc suất chiếu này: " + code)

    # Bước 3: Nếu vé đã quét thì không được hoàn
    if code in scanned:
        raise ValueError("Vé đã quét, không hoàn được")

    # Bước 4: Xóa vé khỏi suất chiếu và trả về ghế được mở bán lại
    seat = tickets.pop(code)
    return seat


def arrived_line(tickets, scanned):
    """Dòng "Đã vào k/n khách"."""
    arrived_count = len(scanned)
    total_tickets = len(tickets)
    return f"Đã vào {arrived_count}/{total_tickets} khách"


def not_arrived(tickets, scanned):
    """List "mã (ghế)" của vé chưa quét, theo thứ tự bán."""
    result = []
    # Duyệt dict tickets theo đúng thứ tự bán
    for code in tickets:
        if code not in scanned:
            seat = tickets[code]
            result.append(f"{code} ({seat})")
    return result
