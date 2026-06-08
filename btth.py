def show_orders(orders_list):
    if not orders_list:
        print("Hệ thống hiện chưa có đơn hàng nào!")
        return

    print("\n--- DANH SÁCH ĐƠN HÀNG ĐẠI LÝ ---")
    print(f"{'MÃ ĐƠN':<10} | {'TÊN ĐẠI LÝ':<25} | {'GIÁ TRỊ (VND)':<15} | {'TRẠNG THÁI'}")
    print("-" * 70)
    for order in orders_list:
        print(f"{order['id']:<10} | {order['name']:<25} | {order['price']:<15} | {order['status']}")

def create_order(orders_list):
    print("\n--- TẠO MỚI ĐƠN HÀNG ---")
    order_id = input("Nhập mã đơn hàng: ").strip()
    if not order_id:
        print("[Lỗi]: Mã đơn hàng không được để trống!")
        return

    for order in orders_list:
        if order["id"].upper() == order_id.upper():
            print("[Lỗi]: Mã đơn hàng này đã tồn tại trong hệ thống! (ERR-01)")
            return

    agent_name = input("Nhập tên đại lý: ").strip()
    if not agent_name:
        print("[Lỗi]: Tên đại lý không được để trống!")
        return

    try:
        price = int(input("Nhập giá trị đơn hàng (VND): "))
        if price <= 0:
            print("[Lỗi]: Giá trị đơn hàng phải là số tiền lớn hơn 0! (ERR-02)")
            return
    except ValueError:
        print("[Lỗi]: Giá trị đơn hàng phải là số nguyên hợp lệ!")
        return

    new_order = {
        "id": order_id,
        "name": agent_name,
        "price": price,
        "status": "Unpaid"
    }
    orders_list.append(new_order)
    print(f"[Thành công]: Đơn hàng {order_id} đã được tạo thành công!")

def update_payment_status(orders_list):
    print("\n--- CẬP NHẬT TRẠNG THÁI THANH TOÁN ---")
    order_id = input("Nhập mã đơn hàng cần cập nhật: ").strip()
    if not order_id:
        print("[Lỗi]: Mã đơn hàng không được để trống!")
        return

    found_order = None
    for order in orders_list:
        if order["id"].upper() == order_id.upper():
            found_order = order
            break

    if found_order is None:
        print(f"[Lỗi]: Không tìm thấy đơn hàng nào có mã {order_id}! (ERR-03)")
        return

    if found_order["status"] == "Paid":
        print("[Lỗi]: Đơn hàng này đã được thanh toán trước đó! (ERR-04)")
    else:
        print(f"Tìm thấy đơn hàng của: {found_order["name"]} (Giá trị: {found_order["price"]})")
        found_order["status"] = "Paid"
        print(f"[Thành công]: Đơn hàng {found_order["id"]} đã được cập nhật trạng thái ĐÃ THANH TOÁN!")

def calculate_financials(orders_list):
    print("\n--- BÁO CÁO TÀI CHÍNH DOANH NGHIỆP ---")
    total_revenue = 0
    for order in orders_list:
        if order["status"] == "Paid":
            total_revenue += order["price"]

    if total_revenue >= 100000000:
        discount_percentage = 5
    else:
        discount_percentage = 0

    discount_amount = int(total_revenue * (discount_percentage / 100))
    return total_revenue, discount_percentage, discount_amount

def main():
    orders = [
        {'id': 'HD01', 'name': 'Dai ly Hoang Long', 'price': 45000000, 'status': 'Paid'},
        {'id': 'HD02', 'name': 'Tap hoa Minh Thu', 'price': 15000000, 'status': 'Unpaid'}
    ]

    while True:
        print("\n" + "="*50)
        print("   QUẢN LÝ ĐƠN HÀNG - AGENT ORDER")
        print("="*50)
        print("1. Xem danh sách đơn hàng hiện có")
        print("2. Tạo mới đơn hàng đại lý")
        print("3. Cập nhật trạng thái thanh toán")
        print("4. Tính tổng doanh thu & Chiết khấu")
        print("5. Thoát chương trình")
        print("="*50)

        try:
            choice = int(input("Chọn chức năng (1-5): "))

            if choice == 1:
                show_orders(orders)
            elif choice == 2:
                create_order(orders)
            elif choice == 3:
                update_payment_status(orders)
            elif choice == 4:
                revenue, discount_rate, discount_money = calculate_financials(orders)
                print(f"+ Tổng doanh thu thực tế (Đã thanh toán): {revenue:,} VND")
                print(f"+ Tỷ lệ chiết khấu áp dụng: {discount_rate}%")
                print(f"+ Số tiền chiết khấu đại lý nhận lại: {discount_money} VND")
            elif choice == 5:
                print("Cảm ơn bạn đã sử dụng phần mềm!")
                break
            else:
                print("[Lỗi]: Lựa chọn không hợp lệ. Vui lòng nhập số từ 1 đến 5! (ERR-05)")
        except ValueError:
            print("[Lỗi]: Lựa chọn không hợp lệ. Vui lòng nhập số từ 1 đến 5! (ERR-05)")

if __name__ == "__main__":
    main()