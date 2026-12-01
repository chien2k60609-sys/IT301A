"""Báo cáo khách hàng thân thiết của gian hàng Shopee. Hàm loyal_customers do trợ lý AI viết."""


def loyal_customers(buyers, min_orders):
    """Trả về list mã khách có từ min_orders đơn trở lên, xếp tăng dần theo mã."""
    # Chuẩn hóa vào list mới (không sửa buyers), giữ cách đếm bằng count(), rồi sắp xếp tăng dần.
    # Độ phức tạp thật: O(n^2) thời gian, O(n) bộ nhớ phụ.
    normalized = [b.strip().upper() for b in buyers]
    result = []
    for code in normalized:
        if code not in result and normalized.count(code) >= min_orders:
            result.append(code)
    result.sort()
    return result


def loyal_customers_fast(buyers, min_orders):
    """Giải pháp thứ hai do bạn đề xuất: cùng kết quả với loyal_customers nhưng nhanh hơn khi danh sách dài."""
    if not buyers:
        return []
    # Chuẩn hóa vào list mới và sắp xếp tăng dần: O(n log n) thời gian, O(n) bộ nhớ phụ
    sorted_buyers = sorted(b.strip().upper() for b in buyers)
    result = []
    current_code = sorted_buyers[0]
    count = 0
    # Duyệt một lượt O(n) để đếm nhóm mã giống nhau đứng cạnh nhau
    for code in sorted_buyers:
        if code == current_code:
            count += 1
        else:
            if count >= min_orders:
                result.append(current_code)
            current_code = code
            count = 1
    if count >= min_orders:
        result.append(current_code)
    return result


if __name__ == "__main__":
    test_cases = [
        (["KH01", "KH01", "KH02"], 2),
        (["KH03", "kh03 ", " kh03"], 2),
        (["kh01 ", "kh01 ", "kh01 "], 2),
        (["KH09", "KH09", "KH09", "KH02", "KH02", "KH02"], 2),
        (["KH03", "KH01", "kh03 ", "KH02", " kh01", "KH03"], 2),
    ]
    for idx, (sample_buyers, threshold) in enumerate(test_cases, 1):
        print(f"Bộ {idx} - hàm 1:", loyal_customers(sample_buyers, threshold), "| hàm 2:", loyal_customers_fast(sample_buyers, threshold))

    big_buyers = [f"KH{i % 25000:05d}" for i in range(50000)]
    print("Bộ 6 (50.000 đơn) - hàm 2 số khách:", len(loyal_customers_fast(big_buyers, 2)))
