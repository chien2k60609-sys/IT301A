"""Phần 2 (AI-1): đo thời gian lấy hết n phần tử bằng ba cách cài hàng đợi."""
import timeit
from collections import deque
from ctdl import LinkedQueue


def do_goi_het(cac_n):
    """Với từng n: dựng sẵn (không tính giờ) list, LinkedQueue, deque có n phần tử; đo (ms) việc lấy hết
    từ đầu bằng pop(0), dequeue(), popleft() (mỗi cách đo 1 lần bằng timeit, number=1).
    Trả về list bộ (n, ms_list, ms_linked, ms_deque), mỗi số làm tròn 1 chữ số thập phân."""
    ket_qua = []                                        # danh sách chứa bảng kết quả theo từng cỡ dữ liệu n
    for n in cac_n:                                     # xét lần lượt từng giá trị n trong cac_n
        ds_list = list(range(n))                        # dựng sẵn list có n phần tử ở ngoài phần tính giờ

        def rut_list():                                 # hàm con thực hiện lấy hết phần tử của list từ đầu
            while ds_list:                              # lặp khi list vẫn còn phần tử
                ds_list.pop(0)                          # lấy ở chỉ số 0 (tốn O(n) mỗi lần)

        ms_list = timeit.timeit(rut_list, number=1) * 1000  # đo 1 lần bằng timeit rồi đổi từ giây sang mili-giây

        hang_lk = LinkedQueue()                         # dựng sẵn LinkedQueue rỗng trước khi đo
        i = 0                                           # biến đếm từ 0 đến n - 1
        while i < n:                                    # nạp đủ n phần tử vào LinkedQueue
            hang_lk.enqueue(i)                          # thêm vào cuối hàng đợi
            i += 1                                      # tăng biến đếm

        def rut_linked():                               # hàm con lấy hết phần tử trong LinkedQueue
            while not hang_lk.is_empty():               # lặp khi hàng đợi liên kết chưa rỗng
                hang_lk.dequeue()                       # lấy ở đầu hàng (O(1))

        ms_linked = timeit.timeit(rut_linked, number=1) * 1000  # đo thời gian LinkedQueue theo mili-giây

        hang_deque = deque(range(n))                    # dựng sẵn deque có n phần tử ở ngoài phần tính giờ

        def rut_deque():                                # hàm con lấy hết phần tử trong deque
            while hang_deque:                           # lặp khi deque chưa rỗng
                hang_deque.popleft()                    # lấy ở đầu trái (O(1))

        ms_deque = timeit.timeit(rut_deque, number=1) * 1000    # đo thời gian deque theo mili-giây

        ket_qua.append((n, round(ms_list, 1), round(ms_linked, 1), round(ms_deque, 1)))  # làm tròn 1 chữ số thập phân và lưu kết quả
    return ket_qua                                      # trả về danh sách các bộ số đo
