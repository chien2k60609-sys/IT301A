"""Đối soát cuối ngày giữa nhật ký chuyến đi và nhật ký thanh toán của Xanh SM."""


def normalize(code):
    """Có sẵn. Mã chuyến chuẩn: bỏ khoảng trắng hai đầu, chữ in hoa."""
    return code.strip().upper()


def reconcile(trips, payments):
    """Trả dict ba danh sách: "chua_thanh_toan", "khong_co_chuyen", "thanh_toan_trung"."""
    trip_set = set()            # set để tra cứu O(1) mã có trong trips không và tránh lặp
    trip_list = []              # list giữ đúng thứ tự xuất hiện lần đầu trong trips
    for raw_code in trips:
        code = normalize(raw_code)
        if code not in trip_set:  # kiểm tra trùng trong O(1)
            trip_set.add(code)
            trip_list.append(code)

    payment_counts = {}         # dict vừa đếm số lần thanh toán (O(1)) vừa giữ thứ tự xuất hiện đầu trong payments
    for raw_code, _ in payments:
        code = normalize(raw_code)
        payment_counts[code] = payment_counts.get(code, 0) + 1

    chua_thanh_toan = []
    for code in trip_list:
        if code not in payment_counts:  # tra cứu O(1) trên dict
            chua_thanh_toan.append(code)

    khong_co_chuyen = []
    thanh_toan_trung = []
    for code, count in payment_counts.items():
        if code not in trip_set:        # tra cứu O(1) trên set
            khong_co_chuyen.append(code)
        if count >= 2:
            thanh_toan_trung.append(code)

    return {
        "chua_thanh_toan": chua_thanh_toan,
        "khong_co_chuyen": khong_co_chuyen,
        "thanh_toan_trung": thanh_toan_trung,
    }


def report(result):
    """Các dòng báo cáo đối soát (list chuỗi)."""
    sections = [
        ("chua_thanh_toan", "Chưa thanh toán"),
        ("khong_co_chuyen", "Thanh toán không có chuyến"),
        ("thanh_toan_trung", "Thanh toán trùng"),
    ]
    lines = []
    for key, label in sections:
        codes = result[key]
        detail = ", ".join(codes) if codes else "không có"
        lines.append(f"{label} ({len(codes)}): {detail}")
    return lines


if __name__ == "__main__":
    trips = ["CX0001", "CX0002", "cx0003 ", "CX0004", "CX0002", "CX0005"]
    payments = [("CX0001", 125000), ("CX0003", 48000), ("CX0009", 61000), ("cx0001", 125000),
                ("CX0005", 230000), ("CX0001", 125000), ("CX0009", 61000)]
    for line in report(reconcile(trips, payments)):
        print(line)
    big_trips = ["CX%06d" % i for i in range(200000)]
    big_payments = [("CX%06d" % i, 50000) for i in range(1000, 201000)]
    big = reconcile(big_trips, big_payments)
    print("Ngày lớn:", len(big["chua_thanh_toan"]), len(big["khong_co_chuyen"]), len(big["thanh_toan_trung"]))
