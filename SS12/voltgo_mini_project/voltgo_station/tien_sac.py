"""Phần 2 (AI-1): tính tiền sạc theo bậc, bằng đệ quy."""

# Mỗi bậc: (số kWh của bậc, đơn giá đồng/kWh); bậc cuối không giới hạn (None).
BANG_GIA = [(10, 3500), (20, 4000), (None, 4500)]


def tien_sac(kwh, bang_gia=BANG_GIA):
    """Tiền sạc kwh (số nguyên >= 0) theo bảng giá bậc thang, tính bằng đệ quy trên bang_gia.
    Không dùng for, while, comprehension, sum(), map(), reduce().
    Ví dụ: tien_sac(35) = 10*3500 + 20*4000 + 5*4500 = 137500; tien_sac(0) = 0."""
    if kwh <= 0 or not bang_gia:                                            # trường hợp cơ sở: không còn điện hoặc hết bậc giá
        return 0                                                            # trả về 0 đồng
    gioi_han, don_gia = bang_gia[0]                                         # lấy mức kWh tối đa và đơn giá của bậc đầu tiên
    if gioi_han is None or kwh <= gioi_han:                                 # nếu là bậc cuối (không giới hạn) hoặc kWh nằm gọn trong bậc này
        return kwh * don_gia                                                # tính hết số kWh hiện tại theo đơn giá của bậc
    return gioi_han * don_gia + tien_sac(kwh - gioi_han, bang_gia[1:])      # tính trọn bậc đầu rồi đệ quy tính phần kWh còn dư ở các bậc sau


def dinh_dang_tien(so_tien):
    """Có sẵn. 137500 -> "137.500đ"."""
    return f"{so_tien:,}".replace(",", ".") + "đ"
