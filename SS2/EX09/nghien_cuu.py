"""Nghiên cứu cách đo thời gian đáng tin trong Python trên report_fast với 50.000 đơn."""
import statistics
import time
import timeit
from bao_cao_ca import make_big_orders, report_fast


def main():
    orders = make_big_orders(50000)

    # 1. Đo 20 lần riêng lẻ bằng time.perf_counter (đơn vị ms)
    perf_ms = []
    for _ in range(20):
        start = time.perf_counter()
        report_fast(orders, 3)
        end = time.perf_counter()
        perf_ms.append((end - start) * 1000)

    print("20 lần perf_counter (ms):")
    print(f"  Nhỏ nhất: {min(perf_ms):.2f} ms")
    print(f"  Lớn nhất: {max(perf_ms):.2f} ms")
    print(f"  Trung vị: {statistics.median(perf_ms):.2f} ms")

    # 2. Đo bằng timeit.repeat(repeat=5, number=10), quy đổi về ms cho mỗi lần gọi
    repeat_totals = timeit.repeat(lambda: report_fast(orders, 3), repeat=5, number=10)
    repeat_ms = [total / 10 * 1000 for total in repeat_totals]

    print("timeit.repeat(repeat=5, number=10) (ms/lần):")
    print(f"  Nhỏ nhất: {min(repeat_ms):.2f} ms")
    print(f"  Lớn nhất: {max(repeat_ms):.2f} ms")
    print(f"  Trung vị: {statistics.median(repeat_ms):.2f} ms")


if __name__ == "__main__":
    main()
