# Phân tích và thiết kế: lịch sử ví ZaloPay

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem số dư và khoản chi lớn nhất | Không nhập | In "Số dư: <tiền> (tính bằng <đệ quy/vòng lặp>, <n> giao dịch)" và khoản chi lớn nhất (nếu <= 500 GD) | Bẫy 1 (> 500 GD): dùng vòng lặp, không gọi largest_spend; Bẫy 3 (không có CHI): không có khoản chi (bằng nhau lấy khoản trước) |
| 2. Nạp hoặc chi | Loại NAP/CHI, số tiền (str) | "Đã ghi ZPxxx. Số dư: <tiền>" (chi đúng bằng số dư vẫn được) | Bẫy 4 (sai loại, số <= 0/lẻ/chữ, chi quá số dư): "Lỗi: <thông báo>", lịch sử giữ nguyên |
| 3. Nạp lịch sử dài | Không nhập | "Đã nạp lịch sử 20006 giao dịch." | Sau khi nạp, chức năng 1 tự chuyển sang vòng lặp |
| 4. Đo đệ quy và vòng lặp | Không nhập | Bảng đo n = 200, 400, 800 và kết quả thử 5.000 giao dịch | 5.000 giao dịch: "Đệ quy với 5000 giao dịch: gặp RecursionError" |
| Menu chính | Lựa chọn 1-5 (str) | 1-4 chạy chức năng; 5 in "Đã đăng xuất ví. Tạm biệt!" và thoát | Bẫy 5 (nhập sai): "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5." |

## 2. Luồng chương trình

```text
txs = make_txs()
lặp vô hạn:
    in menu chính
    nhập lựa chọn choice
    match choice:
        case "1": gọi summary(txs)
        case "2": nhập loại và số tiền, gọi add_tx() rồi in mã và số dư (lỗi in "Lỗi: ...")
        case "3": gán txs = make_txs() + make_big_txs(20000) và in số giao dịch
        case "4": gọi benchmark_menu()
        case "5": in "Đã đăng xuất ví. Tạm biệt!" rồi thoát
        case _: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
```

## 3. Call stack của net_rec

Hình call stack với 3 giao dịch (ZP001 NAP 500000, ZP002 CHI 45000, ZP003 CHI 120000):

```text
net_rec(txs, 0)         -> đợi 500000 + net_rec(txs, 1)    = 335000
  └── net_rec(txs, 1)   -> đợi -45000 + net_rec(txs, 2)    = -165000
        └── net_rec(txs, 2) -> đợi -120000 + net_rec(txs, 3) = -120000
              └── net_rec(txs, 3) -> cơ sở i == 3, trả 0
```

Số khung cùng lúc với n giao dịch, bộ nhớ phụ: có n + 1 khung trên call stack cùng lúc, bộ nhớ phụ O(n).

sys.getrecursionlimit() trên máy của bạn: 1000. Do đó 5.000 giao dịch vượt quá giới hạn 1.000 tầng nên gây RecursionError.

## 4. Đệ quy và vòng lặp

Phiên bản Python, máy đo: Python 3.12.10, Intel64 Family 6 Model 142 Stepping 10, GenuineIntel.

| n | Đệ quy (ms) | Vòng lặp (ms) |
|---|---|---|
| 200 | 0.286 | 0.083 |
| 400 | 0.276 | 0.078 |
| 800 | 0.676 | 0.197 |

| Tiêu chí | Đệ quy | Vòng lặp |
|---|---|---|
| Thời gian | O(n) (chậm hơn ~3 lần do chi phí gọi hàm) | O(n) (nhanh hơn) |
| Bộ nhớ phụ | O(n) (ngăn xếp lời gọi) | O(1) (chỉ dùng biến tổng) |
| An toàn với lịch sử dài | Dễ lỗi RecursionError khi > 1.000 | Chạy an toàn với hàng trăm nghìn giao dịch |

Vì sao không tăng giới hạn đệ quy: vì bộ nhớ stack vẫn tốn O(n), nếu lịch sử rất dài (hàng chục nghìn đến trăm nghìn giao dịch) vẫn có nguy cơ tràn stack làm sập chương trình và tốc độ vẫn chậm hơn vòng lặp.
