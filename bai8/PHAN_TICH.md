# Phân tích lỗi: xem lịch sử đơn hàng theo trang

# 1. Công thức số trang

Số đơn n_orders // size Số trang đúng
6 2 2
7 2 3
0 0 0

Công thức làm tròn lên:
(n_orders + size - 1) // size

Ví dụ: (7 + 3 - 1) // 3 = 3 trang.

# 2. start của trang 1 và công thức đúng

Mã cũ sử dụng:
start = page \* size

Với trang 1, start = 1 \* 3 = 3.

Do đó, chương trình bỏ qua 3 đơn mới nhất.

Công thức đúng:
start = (page - 1) \* size

# 3. Vì sao trang 0 hiện đơn; điều kiện cần kiểm tra

Trang 0 hiện ba đơn vì mã cũ tính start = 0 \* 3 = 0, khiến chương trình lấy ngay ba đơn đầu tiên trong danh sách đã đảo ngược.

Cần kiểm tra trang hợp lệ trước khi lấy dữ liệu:
if page <= 0 or size <= 0: return []if page > total_pages(len(orders), size): return []

# 4. Bộ nhớ phụ của orders[::-1]

Với khách có 50.000 đơn, orders[::-1] tạo một list mới chứa 50.000 phần tử.

Vì vậy:

- Bộ nhớ phụ: O(n).
- Nguyên nhân: Sao chép toàn bộ danh sách trước khi lấy từng trang.

# 5. Vị trí đơn mới nhất của trang page; chạy tay trang 2

Đơn mới nhất của trang page nằm tại vị trí:
i = len(orders) - 1 - (page - 1) \* size

Với 7 đơn, trang 2, mỗi trang 3 đơn:

- Đơn mới nhất của trang 2 là DH8004.
- Các đơn tiếp theo là DH8003, DH8002.
  Lượt i Đơn thêm vào kết quả
  1 3 DH8004
  2 2 DH8003
  3 1 DH8002

Kết quả:
['DH8004', 'DH8003', 'DH8002']

# 6. Bảng độ phức tạp

    Thời gian	Bộ nhớ phụ

Trước khi sửa O(n) O(n)
Sau khi sửa O(size) O(size)

Giải thích:

- Trước khi sửa: Đảo ngược toàn bộ danh sách rồi mới lấy các đơn của trang.
- Sau khi sửa: Chỉ duyệt và tạo list chứa đúng các đơn thuộc trang cần xem.
