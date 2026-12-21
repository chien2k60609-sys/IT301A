"""Kiểm tra tài khoản nhận tiền với danh sách cảnh báo lừa đảo của VietinBank."""
import timeit


def make_blacklist():
    """Có sẵn. Danh sách tài khoản cảnh báo mẫu (có số viết kèm dấu cách, dấu gạch)."""
    return ["1903 5566 7788", "0071000123456", "108-869-123-456", "19035566778899", "123456789", "9704 1234 5678"]


def money(amount):
    """Có sẵn. Số tiền có dấu chấm ngăn cách hàng nghìn."""
    return f"{amount:,}".replace(",", ".")


def normalize_account(text):
    """Bỏ dấu cách, dấu gạch; hợp lệ khi gồm 9 đến 14 chữ số."""
    # Bước 1: Bỏ khoảng trắng và dấu gạch ngang
    cleaned = text.replace(" ", "").replace("-", "")

    # Bước 2: Kiểm tra chỉ gồm chữ số và độ dài từ 9 đến 14
    if not cleaned.isdigit() or len(cleaned) < 9 or len(cleaned) > 14:
        raise ValueError("Số tài khoản phải gồm 9 đến 14 chữ số")

    return cleaned


def build_index(accounts):
    """Set các số tài khoản đã chuẩn hóa (tạo một lần, tra nhiều lần)."""
    index = set()
    for acc in accounts:
        cleaned = normalize_account(acc)
        index.add(cleaned)
    return index


def check_transfer(index, account_text, amount_text):
    """Dòng kết quả kiểm tra một giao dịch."""
    # Chuẩn hóa tài khoản nhận
    account = normalize_account(account_text)

    # Kiểm tra số tiền: phải là số nguyên từ 10000 trở lên
    amt_str = amount_text.strip()
    if not amt_str.isdigit():
        raise ValueError("Số tiền phải là số nguyên từ 10000 trở lên")

    amount = int(amt_str)
    if amount < 10000:
        raise ValueError("Số tiền phải là số nguyên từ 10000 trở lên")

    # Tra cứu nhanh O(1) trên set index
    if account in index:
        return f"CHẶN: tài khoản {account} nằm trong danh sách cảnh báo"
    else:
        return f"Cho phép chuyển {money(amount)}đ tới {account}"


def add_to_blacklist(index, account_text):
    """Thêm tài khoản cảnh báo; trả số đã chuẩn hóa."""
    account = normalize_account(account_text)

    # Chặn thêm trùng
    if account in index:
        raise ValueError("Tài khoản đã có trong danh sách cảnh báo")

    index.add(account)
    return account


def screen_batch(index, batch_text):
    """Kiểm tra một lô số tài khoản cách nhau dấu phẩy; trả (số bị chặn, tổng số, list số bị chặn theo thứ tự)."""
    parts = batch_text.split(",")
    blocked_list = []
    total = 0

    for part in parts:
        account = normalize_account(part)
        total = total + 1
        if account in index:
            blocked_list.append(account)

    return (len(blocked_list), total, blocked_list)


def bench(sizes, queries=2000):
    """Mỗi n: (n, ms tra queries lần bằng `in` trên list, ms tra bằng `in` trên set). Dữ liệu dựng ngoài phần tính giờ."""
    results = []

    for n in sizes:
        # Dựng dữ liệu ở ngoài phần tính giờ
        data_list = [str(100000000 + i) for i in range(n)]
        data_set = set(data_list)
        query_items = [str(200000000 + i) for i in range(queries)]

        # Hàm tra trên list
        def run_list():
            for q in query_items:
                _ = q in data_list

        # Hàm tra trên set
        def run_set():
            for q in query_items:
                _ = q in data_set

        # Đo bằng timeit (đổi từ giây sang mili-giây)
        list_ms = timeit.timeit(run_list, number=1) * 1000
        set_ms = timeit.timeit(run_set, number=1) * 1000

        results.append((n, list_ms, set_ms))

    return results
