available_seats = 50
flight_revenue = 0.0

BASE_PRICE = 2000.0
MAX_SEATS = 50


def calculate_ticket_cost(ticket_quantity, ticket_class):
    """
    Tính tổng chi phí đặt vé.

    Args:
        ticket_quantity (int): Số lượng vé cần mua.
        ticket_class (int): 1 = Economy, 2 = Business.

    Returns:
        float: Tổng tiền cuối cùng sau khi cộng phí dịch vụ.
    """
    if ticket_class == 1:
        ticket_price = BASE_PRICE
    else:
        ticket_price = BASE_PRICE * 1.5

    subtotal = ticket_quantity * ticket_price
    service_fee = subtotal * 0.05

    return subtotal + service_fee


def book_tickets(ticket_quantity, total_cost):
    """
    Xử lý đặt vé và cập nhật dữ liệu chuyến bay.

    Args:
        ticket_quantity (int): Số lượng vé.
        total_cost (float): Tổng tiền thanh toán.

    Returns:
        bool: True nếu đặt vé thành công.
    """
    global available_seats
    global flight_revenue

    if ticket_quantity > available_seats:
        print(
            f"Rất tiếc, chuyến bay chỉ còn "
            f"{available_seats} chỗ trống."
        )
        return False

    available_seats -= ticket_quantity
    flight_revenue += total_cost
    return True


def cancel_tickets(ticket_quantity):
    """
    Hủy vé và hoàn tiền.

    Args:
        ticket_quantity (int): Số lượng vé cần hủy.

    Returns:
        float | None: Số tiền hoàn lại hoặc None nếu lỗi.
    """
    global available_seats
    global flight_revenue

    if available_seats + ticket_quantity > MAX_SEATS:
        print("Lỗi: Số lượng vé hủy vượt quá số vé đã bán ra.")
        return None

    refund_amount = ticket_quantity * BASE_PRICE * 0.8

    available_seats += ticket_quantity
    flight_revenue -= refund_amount

    return refund_amount


def print_flight_report():
    """
    In báo cáo tình trạng chuyến bay.

    Báo cáo bao gồm:
    - Sức chứa tối đa.
    - Ghế đã đặt.
    - Ghế trống.
    - Tổng doanh thu hiện tại.

    Returns:
        None
    """
    booked_seats = MAX_SEATS - available_seats

    print("\n--- TÌNH TRẠNG CHUYẾN BAY VN2026 ---")
    print(f"Sức chứa tối đa: {MAX_SEATS}")
    print(f"Ghế đã đặt: {booked_seats}")
    print(f"Ghế trống: {available_seats}")
    print(f"Tổng doanh thu hiện tại: ${flight_revenue}")


def main():
    while True:
        print("\n============= SKYBOOKING SYSTEM =============")
        print("Chuyến bay: VN2026 | Khởi hành: Hà Nội")
        print("1. Đặt vé máy bay")
        print("2. Hủy vé & Hoàn tiền")
        print("3. Xem tình trạng chuyến bay")
        print("4. Đóng hệ thống")
        print("=============================================")

        choice = input("Chọn chức năng (1-4): ")

        if choice == "1":
            print("\n--- ĐẶT VÉ MÁY BAY ---")

            try:
                ticket_quantity = int(input("Nhập số lượng vé: "))

                if ticket_quantity <= 0:
                    print("Số lượng vé phải lớn hơn 0.")
                    continue

                ticket_class = int(
                    input("Chọn hạng vé (1: Economy, 2: Business): ")
                )

                if ticket_class not in [1, 2]:
                    print("Hạng vé không hợp lệ.")
                    continue

                if ticket_quantity > available_seats:
                    print(
                        f"Rất tiếc, chuyến bay chỉ còn "
                        f"{available_seats} chỗ trống."
                    )
                    continue

                total_cost = calculate_ticket_cost(
                    ticket_quantity,
                    ticket_class
                )

                if ticket_class == 1:
                    ticket_price = BASE_PRICE
                    class_name = "Economy"
                else:
                    ticket_price = BASE_PRICE * 1.5
                    class_name = "Business"

                subtotal = ticket_quantity * ticket_price
                service_fee = subtotal * 0.05

                if book_tickets(ticket_quantity, total_cost):
                    print("-> Xác nhận đặt chỗ:")
                    print(
                        f"Số lượng: {ticket_quantity} | "
                        f"Hạng: {class_name}"
                    )
                    print(f"Tạm tính: ${subtotal}")
                    print(f"Phí dịch vụ (5%): ${service_fee}")
                    print(f"Tổng thanh toán: ${total_cost}")
                    print(
                        f"Đặt vé thành công! "
                        f"Ghế trống còn lại: {available_seats}"
                    )

            except ValueError:
                print("Vui lòng nhập đúng kiểu dữ liệu.")

        elif choice == "2":
            print("\n--- HỦY VÉ & HOÀN TIỀN ---")

            try:
                ticket_quantity = int(
                    input("Nhập số lượng vé muốn hủy: ")
                )

                if ticket_quantity <= 0:
                    print("Số lượng vé phải lớn hơn 0.")
                    continue

                refund_amount = cancel_tickets(ticket_quantity)

                if refund_amount is not None:
                    print(
                        f"Hủy vé thành công. "
                        f"Hệ thống đã hoàn lại: "
                        f"${refund_amount} (80% giá cơ bản)."
                    )
                    print(
                        f"Ghế trống hiện tại: "
                        f"{available_seats}"
                    )

            except ValueError:
                print("Vui lòng nhập đúng kiểu dữ liệu.")

        elif choice == "3":
            print_flight_report()

        elif choice == "4":
            print("Đóng hệ thống thành công.")
            break

        else:
            print("Lựa chọn không hợp lệ.")


if __name__ == "__main__":
    main()
