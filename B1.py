cart_items = [
    {
        "id": "P001", 
        "name": "Dien thoai iPhone 15",
        "number": 1,
        "price": 25000000
    },
    {
        "id": "P002",
        "name": "Op lung Silicon", 
        "number": 2, 
        "price": 150000
    }
]

while True:
    print(""" 
=========================================================
            SHOPEE CART MANAGEMENT SYSTEM
=========================================================
1. Xem chi tiết giỏ hàng & Tính tổng tiền
2. Thêm sản phẩm mới / Cộng dồn số lượng
3. Cập nhật số lượng của một sản phẩm
4. Xóa sản phẩm khỏi giỏ hàng
5. Thoát chương trình
=========================================================
    """)
    choice = input("Mời bạn chọn chức năng (1-5): ")

    match choice:
        case "1":
            print("--- CHI TIẾT GIỎ HÀNG ---")
            print(f"{'STT':<5}  |{'Mã SP':<10} | {'Tên sản phẩm':<20} | {'SL':<3} | {'Đơn giá':<20} | {'Thành tiền':<20}")
            total_pay = 0
            total_qly = 0
            for index, value in enumerate(cart_items, start=1):
                item_total = value.get("number") * value.get("price")
                print(f"{index:<5} | {value.get('id'):<10} | {value.get('name'):<20} | {value.get('number'):<3} | {value.get('price'):<20} | {item_total:<20}")
                total_pay += item_total
                total_qly += value.get("number")
            print(f"=> Tổng số lượng sản phẩm trong giỏ: {total_qly}")
            print(f"=> Tổng tiền Thanh toán: {total_pay}")
            
        case "2":
            while True:
                input_id = input("Nhập id sp: ").strip().upper() 
                if len(input_id) == 0:
                    print("ID không được bỏ trống!")
                else:
                    break
                    
            while True:
                input_name = input("Nhập tên sp: ").strip()
                if len(input_name) == 0:
                    print("Tên sp không được bỏ trống!")
                else:
                    break

            while True:
                input_qly = input("Nhập số lượng: ")
                if not input_qly.isdigit():
                    print("Nhập sai! Số lượng phải là số nguyên dương. Nhập lại.")                
                else:
                    input_qly = int(input_qly)
                    if input_qly <= 0:
                        print("Số lượng phải lớn hơn 0! Nhập lại.")
                    else:
                        break

            while True:
                input_price = input("Nhập đơn giá: ")
                if not input_price.isdigit():
                    print("Nhập sai! Đơn giá phải là số nguyên. Nhập lại.")                
                else:
                    input_price = int(input_price)
                    if input_price < 0:
                        print("Đơn giá không được nhỏ hơn 0! Nhập lại.")
                    else:
                        break
            
            flag = False
            for index, value in enumerate(cart_items):
                if input_id == value.get("id"):
                    cart_items[index]['number'] += input_qly 
                    print("Sản phẩm đã tồn tại. Đã cộng dồn số lượng thành công!")
                    flag = True
                    break
            
            if not flag:
                new_product = {
                    "id": input_id,
                    "name": input_name,
                    "number": input_qly,
                    "price": input_price
                }
                cart_items.append(new_product)
                print("Thêm sản phẩm mới thành công!")
                
        case "3":
            update_id = input("Nhập id sp cần cập nhật: ").strip().upper()
            
            flag = False
            for index, value in enumerate(cart_items):
                if update_id == value.get("id"):
                    while True:
                        new_qly = input("Nhập số lượng mới: ")
                        if not new_qly.isdigit():
                            print("Nhập sai! Số lượng phải là số nguyên dương. Nhập lại.")                
                        else:
                            new_qly = int(new_qly)
                            if new_qly <= 0:
                                print("Số lượng phải lớn hơn 0! Nhập lại.")
                            else:
                                break
                    
                    cart_items[index]['number'] = new_qly 
                    print("Cập nhật số lượng thành công!")
                    flag = True
                    break
            
            if not flag:
                print("Mã sản phẩm không tồn tại trong giỏ hàng.")
                
        case "4":
            del_id = input("Nhập id muốn xóa: ").strip().upper()
            flag = False
            for index, value in enumerate(cart_items):
                if del_id == value.get("id"):
                    del cart_items[index]
                    print("Đã xóa sản phẩm khỏi giỏ hàng!")
                    flag = True
                    break

            if not flag:
                print("Mã sản phẩm không tồn tại trong giỏ hàng.")
                
        case "5":
            print("Thoát chương trình! Cảm ơn bạn đã sử dụng hệ thống.")
            break
            
        case _:
            print("Lựa chọn không hợp lệ! Vui lòng chọn lại từ 1 đến 5.")