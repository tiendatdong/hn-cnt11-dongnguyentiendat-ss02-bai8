
def total_pages(n_orders, size):
    # Tính số trang, làm tròn lên bằng phép chia số nguyên
    if n_orders == 0:
        return 0

    return (n_orders + size - 1) // size


def get_page(orders, page, size):
    # Kiểm tra số trang và kích thước trang
    if page <= 0 or size <= 0:
        return []

    # Kiểm tra trang có tồn tại không
    if page > total_pages(len(orders), size):
        return []

    result = []

    # Vị trí đơn mới nhất của trang trong danh sách gốc
    start = len(orders) - page * size

    # Lấy đúng các đơn thuộc trang, theo thứ tự mới nhất trước
    for i in range(start + size - 1, start - 1, -1):
        if 0 <= i < len(orders):
            result.append(orders[i])

    return result


orders = [
    "DH8001", "DH8002", "DH8003",
    "DH8004", "DH8005", "DH8006", "DH8007"
]

print("Số trang (3 đơn mỗi trang):", total_pages(len(orders), 3))
print("Trang 1:", get_page(orders, 1, 3))
print("Trang 2:", get_page(orders, 2, 3))
print("Trang 3:", get_page(orders, 3, 3))
print("Trang 0:", get_page(orders, 0, 3))
print("Trang 4:", get_page(orders, 4, 3))
print("Số trang của 6 đơn:", total_pages(6, 3), "| của 0 đơn:", total_pages(0, 3))
