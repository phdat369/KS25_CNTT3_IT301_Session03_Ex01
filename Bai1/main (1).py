"""Chương trình menu dòng lệnh cho bưu cục GHTK. Chạy: python main.py"""
from don_hang import make_orders, money, format_order, total_cod, find_order, add_order, count_by_district


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== BƯU CỤC GHTK - ĐƠN GIAO TRONG NGÀY =====")
    print("1. Xem danh sách đơn và tổng tiền thu hộ")
    print("2. Thêm đơn mới")
    print("3. Tra cứu đơn theo mã")
    print("4. Đếm đơn theo quận")
    print("5. Thoát")


def show_orders(orders):
    """Chức năng 1: in danh sách có số thứ tự và dòng tổng; danh sách rỗng in "Danh sách đơn đang trống."."""
    print("\n===== DANH SÁCH ĐƠN HÀNG =====")
    if not orders:
        print("Danh sách đơn đang trống.")
        return
    for index, order in enumerate(orders, start=1):
        print(f"{index}. {format_order(order)}")
    total = total_cod(orders)
    print(f"Tổng tiền thu hộ: {money(total)}")


def add_menu(orders):
    """Chức năng 2: hỏi mã, người nhận, quận, tiền thu hộ; in kết quả hoặc "Lỗi: <thông báo>"."""
    print("\n===== THÊM ĐƠN MỚI =====")
    code = input("Nhập mã đơn: ")
    recipient = input("Nhập tên người nhận: ")
    district = input("Nhập quận: ")
    cod_text = input("Nhập tiền thu hộ: ")

    try:
        new_order = add_order(
            orders,
            code,
            recipient,
            district,
            cod_text
        )
        print("Thêm đơn hàng thành công!")
        print(format_order(new_order))
    except ValueError as error:
        print(f"Lỗi: {error}")


def find_menu(orders):
    """Chức năng 3: hỏi mã đơn, in đơn tìm thấy hoặc thông báo không tìm thấy, kèm số mã đã so sánh."""
    print("\n===== TRA CỨU ĐƠN HÀNG =====")
    code = input("Nhập mã đơn cần tìm: ")
    order, comparisons = find_order(orders, code)
    if order is not None:
        print("Tìm thấy đơn hàng:")
        print(format_order(order))
    else:
        normalized_code = code.strip().upper()
        print(f"Không tìm thấy đơn hàng có mã {normalized_code}.")
    print(f"Số mã đã so sánh: {comparisons}")


def district_menu(orders):
    """Chức năng 4: hỏi tên quận, in số đơn; tên trống in "Lỗi: Quận không được để trống"."""
    print("\n===== ĐẾM ĐƠN THEO QUẬN =====")
    district = input("Nhập tên quận: ")
    if not district.strip():
        print("Lỗi: Quận không được để trống")
        return
    count = count_by_district(orders, district)
    print(f"Số đơn tại quận {district.strip()}: {count}")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5, gọi chức năng tương ứng; lựa chọn sai in thông báo và hỏi lại."""
    orders = make_orders()
    while True:
        show_menu()
        choice = input("Nhập lựa chọn của bạn: ").strip()

        if choice == "1":
            show_orders(orders)

        elif choice == "2":
            add_menu(orders)

        elif choice == "3":
            find_menu(orders)

        elif choice == "4":
            district_menu(orders)

        elif choice == "5":
            print("Đã đóng sổ đơn hàng. Hẹn gặp lại!")
            break

        else:
            print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 5.")


if __name__ == "__main__":
    main()
