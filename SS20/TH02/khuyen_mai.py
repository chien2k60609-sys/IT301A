"""Bảng giá khuyến mãi cuối tuần của Co.opmart: xếp giá tăng dần bằng Merge sort tự viết trên list mới."""


def make_items():
    """Có sẵn. Dữ liệu mẫu: list các cặp (tên sản phẩm, giá khuyến mãi đồng) theo thứ tự ngành hàng gửi lên."""
    return [("Sữa tươi 1L", 32000), ("Gạo ST25 5kg", 165000), ("Nước mắm 500ml", 39000),
            ("Dầu ăn 1L", 52000), ("Mì gói thùng", 105000), ("Bánh quy", 39000)]


def check_price(text):
    """Giá là số nguyên từ 1000 đến 5000000; sai thì ValueError."""
    raw = str(text).strip()
    if not raw or not raw.isdigit():
        raise ValueError("Giá phải là số nguyên từ 1000 đến 5000000")
    price = int(raw)
    if price < 1000 or price > 5000000:
        raise ValueError("Giá phải là số nguyên từ 1000 đến 5000000")
    return price


def find_index(items, name):
    """Vị trí sản phẩm có tên name (không phân biệt hoa thường, bỏ khoảng trắng hai đầu); không có thì -1."""
    target = name.strip().lower()
    for i, (item_name, _) in enumerate(items):
        if item_name.strip().lower() == target:
            return i
    return -1


def add_item(items, name, price_text):
    """Thêm sản phẩm vào cuối; trả tên đã bỏ khoảng trắng."""
    clean_name = name.strip()
    if not clean_name:
        raise ValueError("Tên sản phẩm không được để trống")
    if find_index(items, clean_name) != -1:
        raise ValueError(f"Sản phẩm đã có: {clean_name}")
    price = check_price(price_text)
    items.append((clean_name, price))
    return clean_name


def update_price(items, name, price_text):
    """Đổi giá sản phẩm đã có; trả (tên, giá cũ, giá mới)."""
    clean_name = name.strip()
    idx = find_index(items, clean_name)
    if idx == -1:
        raise ValueError(f"Không có sản phẩm {clean_name}")
    new_price = check_price(price_text)
    old_name, old_price = items[idx]
    items[idx] = (old_name, new_price)
    return (old_name, old_price, new_price)


def comes_first(x, y):
    """True nếu x đứng trước hoặc ngang y: giá nhỏ hơn, cùng giá thì tên nhỏ hơn hoặc bằng."""
    if x[1] < y[1]:
        return True
    if x[1] == y[1]:
        return x[0] <= y[0]
    return False


def merge_sort_items(items):
    """List MỚI xếp giá tăng dần, cùng giá theo tên; Merge sort tự viết (cắt tại len // 2); không sửa items."""
    if len(items) <= 1:
        return list(items)
    mid = len(items) // 2
    left = merge_sort_items(items[:mid])
    right = merge_sort_items(items[mid:])
    result = []
    i = 0
    j = 0
    while i < len(left) and j < len(right):
        if comes_first(left[i], right[j]):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def cheapest(items, k_text):
    """k sản phẩm rẻ nhất (k từ 1 đến số sản phẩm), theo thứ tự tăng dần."""
    n = len(items)
    raw = str(k_text).strip()
    if not raw or not raw.isdigit():
        raise ValueError(f"Số sản phẩm phải từ 1 đến {n}")
    k = int(raw)
    if k < 1 or k > n:
        raise ValueError(f"Số sản phẩm phải từ 1 đến {n}")
    return merge_sort_items(items)[:k]
