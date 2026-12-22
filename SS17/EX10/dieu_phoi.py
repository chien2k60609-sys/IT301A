"""Thứ tự lấy hàng cho kho Lazada theo mức ưu tiên và giờ đặt."""

LABELS = ["Hỏa tốc", "Nhanh", "Tiêu chuẩn"]
_RANK_MAP = {label.lower(): idx for idx, label in enumerate(LABELS)}


def priority_rank(label):
    """Hạng của mức ưu tiên (0 = Hỏa tốc, 1 = Nhanh, 2 = Tiêu chuẩn), không phân biệt hoa thường và khoảng trắng; sai thì -1."""
    if not isinstance(label, str):
        return -1
    return _RANK_MAP.get(label.strip().lower(), -1)


def time_to_minutes(text):
    """Đổi "HH:MM" (00:00 đến 23:59) ra số phút từ 0 giờ; sai dạng thì -1."""
    if not isinstance(text, str) or len(text) != 5 or text[2] != ":":
        return -1
    hour_str, minute_str = text[:2], text[3:]
    if not (hour_str.isdigit() and minute_str.isdigit()):
        return -1
    hour, minute = int(hour_str), int(minute_str)
    if 0 <= hour <= 23 and 0 <= minute <= 59:
        return hour * 60 + minute
    return -1


def _insertion_sort(items):
    """Sắp xếp tại chỗ danh sách (key, line) theo key tăng dần.
    Chọn Insertion sort vì dữ liệu kho Lazada gần xếp xong (O(n) trong trường hợp tốt nhất),
    chỉ vài đơn Hỏa tốc mới thêm ở cuối sẽ được dịch thẳng lên đầu rất nhanh.
    """
    for i in range(1, len(items)):
        current = items[i]
        current_key = current[0]
        j = i - 1
        while j >= 0 and items[j][0] > current_key:
            items[j + 1] = items[j]
            j -= 1
        items[j + 1] = current


def dispatch_order(orders):
    """Các dòng thứ tự lấy hàng: đơn hợp lệ đã xếp, rồi các dòng "Bỏ qua ..." theo thứ tự nhận."""
    if not orders:
        return ["Không có đơn"]

    valid = []
    skipped = []

    for code, label, time_text in orders:
        rank = priority_rank(label)
        if rank == -1:
            skipped.append(f"Bỏ qua {code}: mức ưu tiên '{label}' không hợp lệ")
            continue

        minutes = time_to_minutes(time_text)
        if minutes == -1:
            skipped.append(f"Bỏ qua {code}: giờ '{time_text}' không hợp lệ")
            continue

        # Tuple khóa (rank, minutes, code) giúp so sánh đủ 3 quy tắc chỉ bằng 1 phép toán
        key = (rank, minutes, code)
        line = f"{code} | {LABELS[rank]} | {time_text}"
        valid.append((key, line))

    _insertion_sort(valid)

    return [line for _, line in valid] + skipped


if __name__ == "__main__":
    orders = [("LZ1001", "Tiêu chuẩn", "08:05"), ("LZ1002", "Nhanh", "08:20"),
              ("LZ1003", " hỏa tốc ", "08:40"), ("LZ1004", "Nhanh", "07:55"),
              ("LZ1005", "Siêu tốc", "08:00"), ("LZ1006", "Hỏa tốc", "08:40"),
              ("LZ1007", "Nhanh", "25:10"), ("LZ0999", "Hỏa tốc", "08:40")]
    for line in dispatch_order(orders):
        print(line)
    print(dispatch_order([]))