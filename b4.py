product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7
    }
]

while True:
    # Hiển thị menu chính và các lựa chọn đầu vào
    print("\n===== HỆ THỐNG VẬN HÀNH CỬA HÀNG YODY =====")
    print("1. Hiển thị danh sách sản phẩm và cảnh báo tồn kho")
    print("2. Bán sản phẩm cho khách hàng")
    print("3. Nhập thêm hàng vào kho")
    print("4. Xem báo cáo doanh thu")
    print("5. Thoát chương trình")

    # Input: người dùng nhập lựa chọn chức năng
    choice = input("Nhập lựa chọn của bạn: ").strip()

    if choice == "1":
        if len(product_list) == 0:
            # Output: thông báo khi không có sản phẩm
            print("Danh sách sản phẩm hiện đang trống.")
        else:
            # Output: hiển thị danh sách sản phẩm
            print("Danh sách sản phẩm hiện tại:")
            for index, p in enumerate(product_list, start=1):
                # Tính trạng thái tồn kho
                if p["quantity"] == 0:
                    status = "Hết hàng"
                elif p["quantity"] <= 5:
                    status = "Sắp hết hàng"
                else:
                    status = "Còn hàng"

                print(f"{index}. Mã SP: {p['product_id']} | Tên: {p['product_name']} | "
                      f"Giá: {p['price']} | Tồn kho: {p['quantity']} | "
                      f"Đã bán: {p['sold']} | Trạng thái: {status}")

    elif choice == "2":
        # Input: Nhập mã sản phẩm cần bán
        product_id = input("Nhập mã sản phẩm khách muốn mua: ").strip().upper()

        found_product = False
        for p in product_list:
            if p["product_id"] == product_id:
                found_product = p
                break

        if not found_product:                        
            # Output: thông báo khi không tìm thấy sản phẩm
            print("Không tìm thấy sản phẩm cần bán.")
        else:
            # Input: số lượng khách muốn mua
            qty_input = input("Nhập số lượng khách mua: ").strip()

            if not qty_input.isdigit() or int(qty_input) == 0:  
                # Output: thông báo số lượng không hợp lệ
                print("Số lượng mua không hợp lệ.")
            elif int(qty_input) > found_product["quantity"]:     
                # Output: thông báo tồn kho không đủ
                print("Số lượng trong kho không đủ để bán.")
            else:
                qty = int(qty_input)
                found_product["quantity"] -= qty
                found_product["sold"]     += qty
                total = found_product["price"] * qty
                # Output: thông báo bán thành công và tổng tiền
                print(f"Bán thành công! Khách cần thanh toán: {total} VNĐ")

    elif choice == "3":
        # Input: Nhập mã sản phẩm cần nhập hàng
        product_id = input("Nhập mã sản phẩm cần nhập thêm: ").strip().upper()

        found_product = False
        for p in product_list:
            if p["product_id"] == product_id:
                found_product = p
                break

        if not found_product:                        
            # Output: thông báo khi không tìm thấy sản phẩm để nhập
            print("Không tìm thấy sản phẩm cần nhập kho.")
        else:
            # Input: số lượng nhập thêm vào kho
            qty_input = input("Nhập số lượng nhập thêm: ").strip()

            if not qty_input.isdigit() or int(qty_input) == 0:  
                # Output: thông báo số lượng nhập không hợp lệ
                print("Số lượng nhập kho không hợp lệ.")
            else:
                qty = int(qty_input)
                found_product["quantity"] += qty
                # Output: thông báo nhập kho thành công
                print("Nhập kho thành công!")
    elif choice == "4":
        total_sold = 0
        for p in product_list:
            total_sold += p["sold"]

        if total_sold == 0:
            # Output: thông báo khi chưa có doanh thu
            print("Chưa có doanh thu phát sinh.")
        else:
            # Output: hiển thị báo cáo doanh thu
            print("===== BÁO CÁO DOANH THU CỬA HÀNG YODY =====")
            total_revenue = 0
            best_seller = product_list[0]  

            for index, p in enumerate(product_list, start=1):
                revenue = p["price"] * p["sold"]
                total_revenue += revenue
                print(f"{index}. {p['product_name']} | Đã bán: {p['sold']} | Doanh thu: {revenue}")

                if p["sold"] > best_seller["sold"]:
                    best_seller = p

            print(f"\nTổng doanh thu: {total_revenue}")
            print(f"Sản phẩm bán chạy nhất: {best_seller['product_name']}")
    else:
        # Output: thông báo lựa chọn không hợp lệ
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")



