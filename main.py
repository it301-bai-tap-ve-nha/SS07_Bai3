"""Chương trình menu dòng lệnh đơn thuốc online Pharmacity. Chạy: python main.py"""
from don_thuoc import make_orders, money, add_order, cancel_order, drop_cancelled, merge_duplicates, reverse_in_place


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== PHARMACITY - ĐƠN ONLINE TRONG NGÀY =====")
    print("1. Xem danh sách đơn")
    print("2. Nhận đơn")
    print("3. Hủy đơn")
    print("4. Dọn danh sách")
    print("5. Thoát")


def show_orders(orders):
    """Chức năng 1: "<i>. <mã> | <trạng thái> | <tiền>" từng đơn, rồi "Tổng: <n> đơn"; rỗng in "Chưa có đơn nào."."""
    if not orders:
        print("Chưa có đơn nào.")
        return

    for idx, order in enumerate(orders, start=1):
        print(f"{idx}. {order[0]} | {order[1]} | {money(order[2])}")
    print(f"Tổng: {len(orders)} đơn")


def clean_menu(orders):
    """Chức năng 4, menu phụ: 1 bỏ đơn hủy, 2 gộp đơn trùng liền nhau, 3 đảo thứ tự (mới nhất lên đầu)."""
    print("1. Bỏ đơn hủy  2. Gộp đơn trùng liền nhau  3. Đảo thứ tự")
    sub_choice = input("Chọn thao tác: ").strip()
    match sub_choice:
        case "1":
            removed_count = drop_cancelled(orders)
            print(f"Đã bỏ {removed_count} đơn hủy. Còn {len(orders)} đơn.")
        case "2":
            merged_count = merge_duplicates(orders)
            print(f"Đã gộp {merged_count} đơn trùng. Còn {len(orders)} đơn.")
        case "3":
            reverse_in_place(orders)
            print("Đã đảo thứ tự danh sách.")
        case _:
            print("Lựa chọn không hợp lệ.")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    orders = make_orders()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        match choice:
            case "1":
                show_orders(orders)
            case "2":
                raw_code = input("Mã đơn: ")
                raw_amount = input("Số tiền: ")
                try:
                    new_order = add_order(orders, raw_code, raw_amount)
                    print(f"Đã nhận đơn {new_order[0]} ({money(new_order[2])}). Hiện có {len(orders)} đơn.")
                except ValueError as error:
                    print(f"Lỗi: {error}")
            case "3":
                raw_code = input("Mã đơn: ")
                try:
                    cancelled_count = cancel_order(orders, raw_code)
                    print(f"Đã hủy {cancelled_count} đơn.")
                except ValueError as error:
                    print(f"Lỗi: {error}")
            case "4":
                clean_menu(orders)
            case "5":
                print("Đã chốt danh sách đơn. Tạm biệt!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()